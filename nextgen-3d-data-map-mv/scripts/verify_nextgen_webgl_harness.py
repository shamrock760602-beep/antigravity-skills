#!/usr/bin/env python3
"""
10-Point Verification Harness for NEXT GEN 3D WebGL Data Map & Beat-Synced Procedural MV.
Usage:
    python verify_nextgen_webgl_harness.py <path_to_html>
"""

import os
import re
import sys
from pathlib import Path


def check_html(filepath: str) -> int:
    path = Path(filepath)
    if not path.is_file():
        print(f"[ERROR] File not found: {filepath}")
        return 2

    html = path.read_text(encoding="utf-8", errors="replace")
    errors = []
    warnings = []

    def require(condition: bool, check_id: str, title: str, detail: str) -> None:
        if condition:
            print(f"[PASS] {check_id}: {title}")
        else:
            print(f"[FAIL] {check_id}: {title} -> {detail}")
            errors.append(f"{check_id}: {title} ({detail})")

    # Check 1: Raw WebGL Context & 4 Shader Stages (Terrain, Line, Point, Stem)
    has_webgl = bool(re.search(r"getContext\(['\"]webgl2?['\"]", html))
    has_shaders = all(
        token in html
        for token in ["VS_TER", "FS_TER", "VS_LINE", "FS_FLAT", "VS_PT", "FS_PT", "VS_STEM", "FS_STEM"]
    )
    has_discard = "discard" in html and "smoothstep" in html
    require(
        has_webgl and has_shaders and has_discard,
        "Check 1",
        "Raw WebGL Context & 4-Shader Pipeline",
        "Must initialize native WebGL context and define VS_TER/FS_TER, VS_LINE/FS_FLAT, VS_PT/FS_PT, VS_STEM/FS_STEM with smoothstep & discard.",
    )

    # Check 2: Vertical Slice Interpolation & Vertex Stagger Delay
    has_slice_z = ("aZ0" in html and "aZ1" in html) or ("sliceZ" in html)
    has_delay = "aD" in html and "uT" in html
    require(
        has_slice_z and has_delay,
        "Check 2",
        "Vertical Slice Z-Interpolation & Wave Delay",
        "Must contain vertical slice height attributes (aZ0/aZ1) and per-vertex stagger delay (aD) driven by uT.",
    )

    # Check 3: PR Spectrum Color Mapping (4-stop continuous gradient)
    has_pr_fn = "prToRgb" in html or "prColor" in html or ("40" in html and "75" in html and "90" in html)
    has_colors = ("00e5ff" in html.lower() or "0.90" in html) and ("ff3d00" in html.lower() or "0.24" in html)
    require(
        has_pr_fn and has_colors,
        "Check 3",
        "PR Threshold 4-Segment Spectrum Mapping",
        "Must map PR 0-100 across cyan -> purple -> magenta -> coral-red color stops.",
    )

    # Check 4: Camera Matrix, YAW0=55 deg, Cubic Ease, Top-Down & Slice Isolation
    has_yaw0 = "YAW0" in html and "55" in html
    has_ease = "function ease" in html or "easeCubic" in html
    has_top_isolation = ("topDown" in html or "btnTopDown" in html) and ("isolatedSlice" in html or "sliceBack" in html)
    require(
        has_yaw0 and has_ease and has_top_isolation,
        "Check 4",
        "4x4 Camera Matrix, YAW0=55, Cubic Tween & Slice Isolation",
        "Must define YAW0 (55 deg), cubic ease(), top-down view toggle, and slice isolation focus.",
    )

    # Check 5: Multi-Dimension Category Tabs & Slice Stats (N & Median PR)
    tab_count = len(re.findall(r"data-dim=|data-mode=|class=['\"][^'\"]*dim-tab", html))
    has_pr_stats = ("PR " in html or "中位數" in html) and ("人" in html or "pts" in html)
    require(
        tab_count >= 5 and has_pr_stats,
        "Check 5",
        "Multi-Dimension Category Tabs & Slice Metadata",
        f"Expected >= 5 dimension tabs and N/median-PR labels (found {tab_count} tabs).",
    )

    # Check 6: Interactive Display Settings Panel (Terrain 0x-10x, Point Size, Beam, Spacing, Bloom, Tilt-Shift)
    required_controls = [
        "exag",
        "ptSize",
        "stem",
        "spacing",
        "bloom",
        "tilt",
    ]
    missing_controls = [c for c in required_controls if not re.search(c, html, re.IGNORECASE)]
    require(
        len(missing_controls) == 0,
        "Check 6",
        "Display Settings Panel Controls",
        f"Missing display settings controls matching: {missing_controls}",
    )

    # Check 7: BPM Beat-Synced Procedural MV Controller
    has_bpm = "BPM" in html and ("BEAT_CUE_SHEET" in html or "cueSheet" in html)
    has_mv_ui = ("mvPlay" in html or "btnMvPlay" in html) and ("mvProgress" in html or "beatBar" in html)
    require(
        has_bpm and has_mv_ui,
        "Check 7",
        "BPM Beat-Synced Procedural MV Engine",
        "Must include BPM timing math, BEAT_CUE_SHEET, Beat Bar indicator, and MV playback controls.",
    )

    # Check 8: Bilingual (zh/en) & Dark/Light Theme Switching
    has_i18n = ("lang" in html and "zh" in html and "en" in html) and ("setLang" in html or "toggleLang" in html)
    has_theme = ("theme" in html or "isDark" in html) and ("toggleTheme" in html or "btnTheme" in html)
    require(
        has_i18n and has_theme,
        "Check 8",
        "Bilingual (zh/en) & Dark/Light Mode",
        "Must support bilingual zh/en toggle and dark/light theme switching.",
    )

    # Check 9: Typography & Tabular Numerals
    has_tabular = "tabular-nums" in html
    has_bebas = "Bebas Neue" in html
    require(
        has_tabular and has_bebas,
        "Check 9",
        "Bebas Neue Display Font & Tabular Numerals",
        "Must apply 'Bebas Neue' display typography and 'font-variant-numeric: tabular-nums'.",
    )

    # Check 10: Zero Blocking Dialogs
    has_blocking = bool(re.search(r"\b(alert|confirm|prompt)\s*\(", html))
    require(
        not has_blocking,
        "Check 10",
        "Zero Blocking Browser Dialogs",
        "Must never use blocking alert(), confirm(), or prompt() calls.",
    )

    print("-" * 60)
    if not errors and not warnings:
        print("ALL 10 CHECKS PASSED (0 errors, 0 warnings)")
        return 0
    print(f"SUMMARY: {len(errors)} errors, {len(warnings)} warnings")
    return 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_nextgen_webgl_harness.py <path_to_html>")
        sys.exit(2)
    sys.exit(check_html(sys.argv[1]))
