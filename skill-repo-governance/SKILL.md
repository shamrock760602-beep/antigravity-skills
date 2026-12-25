---
name: skill-repo-governance
description: "本機 Antigravity 技能庫（~/.gemini/config/skills/）健康檢查與倉庫治理工具：執行斷鏈掃描、零幽靈引用稽核、SKILL.md 職責解耦重構，以及提交推送至私人 GitHub 備份倉庫。不適用於技能庫目錄以外的一般應用程式 Git 版本操作。"
---

# Skill Repository Governance & Safe Backup

## 1. Semantic & Path Integrity Audit (Zero Ghost References)
- Verify valid YAML frontmatter (`name`, `description`) and relative `./references/*.md` paths.
- Scan all remaining custom skills for dangling mentions of deleted/moved skill names.
- Use **capability-based descriptions** (e.g., "lightweight Serverless API") instead of hardcoding external plugins.
- Always write full absolute script paths (e.g., `C:\Users\User\.gemini\config\skills\...\script.py`) so workflows run cleanly from external project folders.

## 2. Pre-Commit Quality Gate (All-Green Required)
- Run `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\tests\test_v21_gate.py"` (`EXIT_CODE=0`).
- If a policy test fails, inspect `git log`/`git diff` first to distinguish accidental deletion from intentional slimming; never fabricate journal AI policies.

## 3. Secret Scan & Private GitHub Sync
- Scan git history for leaked secrets (`AIza`, `ghp_`, `sk-`, `PRIVATE KEY`) and personal/research files (`.env`, `.pdf`, `.docx`, audio).
- Ensure `.gitignore` covers `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.env`, `*.tmp`, `output.txt`, `Thumbs.db`.
- Push only via `gh` keyring / SSH (never embed plaintext tokens in remote URLs) to the `PRIVATE` backup repo (`origin/master` + tags).
