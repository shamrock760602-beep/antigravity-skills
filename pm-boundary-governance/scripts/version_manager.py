#!/usr/bin/env python3
"""
Project Boundary Version Manager (Zero-dependency)
- pre-backup: Pack current project into ../backups/<project-name>/ (keeps latest 10 pre-backups).
- release <patch|minor|major> "<note>":
    1. Validate JSON syntax in public/data/*.json & data/*.json
    2. Guard against twin index.html (both root/index.html and public/index.html)
    3. Bump VERSION, append VERSION_HISTORY.md, save permanent release zip, create Git tag.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
import zipfile
from pathlib import Path

EXCLUDE_DIRS = {
    ".git",
    ".firebase",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "backups",
    "_backups",
}

MAX_PRE_BACKUPS = 10


def get_project_root() -> Path:
    cwd = Path.cwd().resolve()
    if (cwd / "scripts").exists() or (cwd / "GEMINI.md").exists() or (cwd / "firebase.json").exists():
        return cwd
    return Path(__file__).resolve().parent.parent


def get_project_backup_dir(project_root: Path) -> Path:
    return project_root.parent / "backups" / project_root.name


def read_version(version_file: Path) -> tuple[int, int, int]:
    if not version_file.exists():
        return (0, 0, 0)
    raw = version_file.read_text(encoding="utf-8").strip().lstrip("v")
    parts = raw.split(".")
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise ValueError(f"Invalid VERSION format: {raw!r} (expected MAJOR.MINOR.PATCH)")
    return (int(parts[0]), int(parts[1]), int(parts[2]))


def create_zip(project_root: Path, dest_zip: Path) -> int:
    dest_zip.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with zipfile.ZipFile(dest_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in project_root.rglob("*"):
            rel_parts = path.relative_to(project_root).parts
            if any(part in EXCLUDE_DIRS for part in rel_parts):
                continue
            if path.is_file():
                zf.write(path, arcname=str(path.relative_to(project_root)))
                count += 1
    return count


def prune_pre_backups(backup_dir: Path, project_name: str) -> int:
    pre_zips = sorted(
        backup_dir.glob(f"{project_name}_pre_*.zip"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    removed = 0
    for old_zip in pre_zips[MAX_PRE_BACKUPS:]:
        old_zip.unlink(missing_ok=True)
        removed += 1
    return removed


def validate_release_guards(project_root: Path) -> list[str]:
    errors: list[str] = []

    # 1. Check twin index.html
    root_index = project_root / "index.html"
    public_index = project_root / "public" / "index.html"
    if root_index.exists() and public_index.exists():
        errors.append(
            "Duplicate twin index.html detected: both root 'index.html' and 'public/index.html' exist. "
            "Keep only one canonical deployment entrypoint."
        )

    # 2. Validate JSON syntax in public/data/*.json and data/*.json
    for data_dir in (project_root / "public" / "data", project_root / "data"):
        if data_dir.exists():
            for json_file in sorted(data_dir.glob("*.json")):
                try:
                    with json_file.open("r", encoding="utf-8") as f:
                        json.load(f)
                except Exception as exc:
                    errors.append(f"Invalid JSON in {json_file.relative_to(project_root)}: {exc}")

    return errors


def cmd_pre_backup(project_root: Path) -> int:
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = get_project_backup_dir(project_root)
    dest_zip = backup_dir / f"{project_root.name}_pre_{ts}.zip"
    count = create_zip(project_root, dest_zip)
    pruned = prune_pre_backups(backup_dir, project_root.name)
    msg = f"[pre-backup] Archived {count} files -> {dest_zip}"
    if pruned:
        msg += f" (pruned {pruned} old pre-backup(s), keeping latest {MAX_PRE_BACKUPS})"
    print(msg)
    return 0


def cmd_release(project_root: Path, bump: str, note: str) -> int:
    errors = validate_release_guards(project_root)
    if errors:
        print("[release] BLOCKED by pre-release guard:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    version_file = project_root / "VERSION"
    history_file = project_root / "VERSION_HISTORY.md"
    major, minor, patch = read_version(version_file)

    if bump == "major":
        major, minor, patch = major + 1, 0, 0
    elif bump == "minor":
        minor, patch = minor + 1, 0
    elif bump == "patch":
        patch += 1
    else:
        raise ValueError(f"Unknown bump type: {bump}")

    new_ver = f"{major}.{minor}.{patch}"
    tag_name = f"v{new_ver}"
    today = dt.datetime.now().strftime("%Y-%m-%d %H:%M")

    version_file.write_text(f"{new_ver}\n", encoding="utf-8")

    if not history_file.exists():
        history_file.write_text("# 版本演進紀錄 (Version History)\n\n", encoding="utf-8")
    with history_file.open("a", encoding="utf-8") as f:
        f.write(f"## {tag_name} ({today})\n- {note}\n\n")

    backup_dir = get_project_backup_dir(project_root)
    dest_zip = backup_dir / f"{project_root.name}_{tag_name}.zip"
    count = create_zip(project_root, dest_zip)
    print(f"[release] Updated VERSION -> {tag_name}, archived {count} files -> {dest_zip}")

    if (project_root / ".git").exists():
        try:
            subprocess.run(["git", "add", "-A"], cwd=project_root, check=True)
            subprocess.run(
                ["git", "commit", "-m", f"release({tag_name}): {note}"],
                cwd=project_root,
                check=False,
            )
            subprocess.run(
                ["git", "tag", "-a", tag_name, "-m", note],
                cwd=project_root,
                check=True,
            )
            print(f"[release] Created Git tag {tag_name}")
        except subprocess.CalledProcessError as exc:
            print(f"[release] Warning: Git tag step failed ({exc})", file=sys.stderr)
    else:
        print("[release] Note: .git not initialized; skipped Git tag.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Project Boundary Version Manager")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("pre-backup", help="Create pre-edit zip backup in ../backups/<project>/")

    rel = sub.add_parser("release", help="Validate, bump version, archive release, and tag Git")
    rel.add_argument("bump", choices=["patch", "minor", "major"])
    rel.add_argument("note", help="Short summary of changes")

    args = parser.parse_args()
    root = get_project_root()

    if args.command == "pre-backup":
        return cmd_pre_backup(root)
    if args.command == "release":
        return cmd_release(root, args.bump, args.note)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
