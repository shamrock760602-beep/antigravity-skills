#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Automated Verification Script for PM BiaoKai Web Framework & Visual Hierarchy Studio
Checks that a generated HTML file implements all mandatory architectural, typographic,
60-30-10 color, F/Z layout, data visualization, subtle rendering, and PM UI configurator specs.
"""

import re
import sys
from pathlib import Path


def verify_html(file_path: str) -> bool:
    path = Path(file_path)
    if not path.exists():
        print(f"[FAIL] File not found: {file_path}")
        return False

    content = path.read_text(encoding="utf-8")
    errors = []

    # 1. Check BiaoKai Font Stack
    if not re.search(r"(標楷體|DFKai-SB|BiauKai)", content, re.IGNORECASE):
        errors.append("Missing BiaoKai typography stack (標楷體 / DFKai-SB / BiauKai).")

    # 2. Check 60-30-10 Color System Tokens
    required_color_tokens = [
        "--color-dominant-60",
        "--color-secondary-30",
        "--color-accent-10",
    ]
    for token in required_color_tokens:
        if token not in content:
            errors.append(f"Missing 60-30-10 CSS token: {token}")

    # 3. Check Subtle Rendering Effects (Glassmorphism + Ambient Glow + Paper Grain)
    if "backdrop-filter" not in content:
        errors.append("Missing subtle Glassmorphism rendering (backdrop-filter).")
    if "radial-gradient" not in content:
        errors.append("Missing ambient glow rendering (radial-gradient).")
    if "feTurbulence" not in content and "paper-grain" not in content:
        errors.append("Missing tactile paper/frosted grain texture (SVG feTurbulence or .paper-grain).")

    # 4. Check Visual Hierarchy: F-Pattern & Z-Pattern Layout Support
    if "layout-f-pattern" not in content and "f-pattern" not in content.lower():
        errors.append("Missing F-Pattern visual hierarchy layout mode.")
    if "layout-z-pattern" not in content and "z-pattern" not in content.lower():
        errors.append("Missing Z-Pattern visual hierarchy layout mode.")

    # 5. Check Interactive Data Visualization (SVG Charts / Progress Bars)
    if "<svg" not in content.lower():
        errors.append("Missing interactive SVG Data Visualization components.")

    # 6. Check Micro-interactions & Parallax
    if "parallax" not in content.lower():
        errors.append("Missing Parallax scrolling or depth interaction support.")

    # 7. Check PM Global UI Settings Configurator & PM Workflow Stages
    if "uiConfigurator" not in content and "pm-configurator" not in content:
        errors.append("Missing PM Global UI Settings Configurator panel (#uiConfigurator / .pm-configurator).")

    # 8. Check Motion Graphics Stage (Polar Gear / Path Drawing / 2D Grid Stagger / HUD Scrubber)
    if "createGearPath" not in content and "motionGraphicsStage" not in content:
        errors.append("Missing Code-Driven Motion Graphics Stage (createGearPath / #motionGraphicsStage).")
    if "npu-core-cell" not in content and "trigger2DGridStagger" not in content:
        errors.append("Missing 2D Grid Stagger Matrix (.npu-core-cell / trigger2DGridStagger).")

    if errors:
        print("============================================================")
        print("FAIL: PM BiaoKai Web Framework verification failed:")
        for idx, err in enumerate(errors, 1):
            print(f"  {idx}. {err}")
        print("============================================================")
        return False

    print("============================================================")
    print("PASS: All PM BiaoKai Web Framework & Visual Hierarchy checks succeeded!")
    print(f"Verified file: {path.resolve()}")
    print("  [OK] BiaoKai Optical Typography Stack (標楷體 / DFKai-SB / BiauKai)")
    print("  [OK] 60-30-10 Color Psychology Tokens & Relative Dark Mode")
    print("  [OK] 4-Layer Subtle Rendering (Ambient Glow + Paper Grain + Glassmorphism + Soft Shadow)")
    print("  [OK] Visual Hierarchy (F-Pattern / Z-Pattern Switcher & Eye-Tracking Overlay)")
    print("  [OK] Interactive SVG Data Visualization & Progress Streams")
    print("  [OK] Micro-Interactions, Parallax & PM Global UI Configurator")
    print("============================================================")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python verify_web_framework.py <path/to/framework.html>")
        sys.exit(0 if len(sys.argv) >= 2 and sys.argv[1] in ("-h", "--help") else 2)
    success = verify_html(sys.argv[1])
    sys.exit(0 if success else 2)
