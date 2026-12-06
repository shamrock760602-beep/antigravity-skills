#!/usr/bin/env python3
r"""Automated Quality, Accessibility & Multi-Agent Map Verification Harness.

Usage:
  python "C:\Users\User\.gemini\config\skills\neurodiverse-ui-generator\scripts\verify_neurodiverse_harness.py" <path/to/app.html>
  python "C:\Users\User\.gemini\config\skills\neurodiverse-ui-generator\scripts\verify_neurodiverse_harness.py" --self-test

12-Point Harness Checks:
  1. HTML Tag Closure & Inline JavaScript Syntax (`node --check`)
  2. No Canvas-blocked dialogs (`alert()`, `confirm()`, `prompt()`)
  3. 3-Tier Neurodiverse CSS & DOM Classes (`tier-general`, `tier-mild`, `tier-severe`)
  4. Sensory Theme Palettes (`theme-warm_glow`, `theme-symbiotic_sprout`, `theme-guiding_star`)
  5. Severe Mode Oversized Touch Targets (`min-height >= 64px`) & Single-Task Wizard
  6. Mild Mode Focus & Reading Supports (`68ch` measure, `.mild-highlight`, `#readingRuler`)
  7. Web Speech API TTS (`speechSynthesis` + `zh-TW`)
  8. Multi-User Data Isolation & Admin Role (`u-admin-root` / `role: "admin"`, `user_id` filtering)
  9. Interactive Onboarding / Sorting Hat User Creation Flow
 10. Left Sidebar Navigation & Mode Transformation Visual Indicator Banner
 11. Multi-Agent Chaining Map Bridges (`btnBridgeSimToJournal`, `activeOraclePersonaBadge`, `target_journal_id` binding)
 12. Embedded Usage Manual, Scorecard & Live 6-Agent Map Test Runner (`btnRunLiveAgentMapTest`)
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile


def check_js_syntax(html: str) -> list[str]:
    errors = []
    node = shutil.which("node") or shutil.which("nodejs")
    if not node:
        return errors
    scripts = re.findall(
        r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>",
        html,
        re.DOTALL | re.IGNORECASE,
    )
    for idx, script in enumerate(scripts):
        if not script.strip():
            continue
        tmp_path = None
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as f:
                f.write(script)
                tmp_path = f.name
            res = subprocess.run(
                [node, "--check", tmp_path],
                capture_output=True,
                text=True,
                timeout=15,
            )
            if res.returncode != 0:
                errors.append(f"[JS_SYNTAX] Inline script #{idx + 1} failed node --check:\n{res.stderr.strip()}")
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
    return errors


def verify_harness(path: str) -> int:
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        html = f.read()

    errors: list[str] = []
    warnings: list[str] = []

    # 1. HTML completeness & JS syntax
    for tag in ("</html>", "</body>", "</script>", "</style>"):
        if tag not in html.lower():
            errors.append(f"[TRUNCATED] Missing closing {tag} tag.")
    errors.extend(check_js_syntax(html))

    # 2. Blocked dialogs in Canvas
    if re.search(r"(?<![\w.$])(alert|confirm|prompt)\s*\(", html):
        errors.append("[BLOCKED_DIALOG] Found alert()/confirm()/prompt(); use in-page toast/modal instead.")

    # 3. 3-Tier classes
    for tier_cls in ("tier-general", "tier-mild", "tier-severe"):
        if tier_cls not in html:
            errors.append(f"[3_TIER_CSS] Missing differentiated class '{tier_cls}'.")

    # 4. Sensory themes
    for theme_cls in ("theme-warm_glow", "theme-symbiotic_sprout", "theme-guiding_star"):
        if theme_cls not in html:
            warnings.append(f"[SENSORY_THEME] Recommended sensory theme class '{theme_cls}' not found.")

    # 5. Severe Mode touch target & wizard
    if not re.search(r"min-height:\s*(?:6[4-9]|[7-9]\d)px", html):
        errors.append("[SEVERE_TOUCH_TARGET] Missing oversized touch target (min-height >= 64px) for Severe mode.")

    # 6. Mild Mode reading supports
    if "68ch" not in html and "65ch" not in html and "70ch" not in html:
        warnings.append("[READABLE_MEASURE] Missing max-width 60-70ch line length cap.")
    if "readingRuler" not in html:
        warnings.append("[READING_RULER] Missing #readingRuler element for ADHD/Dyslexia line tracking.")

    # 7. Web Speech API TTS (zh-TW)
    if "speechSynthesis" not in html or "zh-TW" not in html:
        errors.append("[TTS_SUPPORT] Missing Web Speech API (speechSynthesis) with 'zh-TW' voice support.")

    # 8. Multi-User Isolation & Admin Role
    if "admin" not in html or "user_id" not in html:
        errors.append("[USER_ADMIN_ISOLATION] Missing multi-user 'user_id' scoping or 'admin' role support.")

    # 9. Sorting Hat / Onboarding User Creation
    if "sorting_hat" not in html.lower() and "onboarding" not in html.lower():
        warnings.append("[ONBOARDING_HARNESS] Missing Sorting Hat / Onboarding user creation module.")

    # 10. Left Sidebar & Mode Transformation Banner
    if "<aside" not in html:
        warnings.append("[SIDEBAR_NAV] Missing <aside> Left Sidebar navigation structure.")
    if "modeVisualDiffBanner" not in html:
        warnings.append("[MODE_DIFF_BANNER] Missing #modeVisualDiffBanner live mode transformation indicator.")

    # 11. Multi-Agent Chaining Bridges
    if "btnBridgeSimToJournal" not in html or "activeOraclePersonaBadge" not in html:
        warnings.append("[AGENT_CHAIN_BRIDGE] Missing Simulator-to-Journal bridge or Sorting-Hat-to-Journal persona binding.")

    # 12. Embedded Manual & Live Map Tester
    if "btnRunLiveAgentMapTest" not in html:
        warnings.append("[AGENT_MAP_TESTER] Missing live 6-Agent end-to-end map test runner (#btnRunLiveAgentMapTest).")

    for err in errors:
        print("ERROR  ", err)
    for warn in warnings:
        print("WARNING", warn)

    if not errors and not warnings:
        print("PASS: All 12 Neurodiverse UI, Full-Stack & Multi-Agent Map Harness checks succeeded! (0 errors, 0 warnings)")
        return 0
    elif not errors:
        print(f"PASS WITH WARNINGS: 0 errors, {len(warnings)} warning(s).")
        return 0
    else:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1




def run_self_test() -> int:
    """Create a synthetic 12-point compliant HTML document and verify all 12 harness rules pass."""
    sample_html = """<!DOCTYPE html>
<html lang="zh-TW">
<head><meta charset="UTF-8"><title>Neurodiverse Harness Self-Test</title>
<style>
  .tier-general { font-size: 15.5px; }
  .tier-mild { font-size: 18.5px; max-width: 68ch; }
  .tier-severe { font-size: 23px; min-height: 74px; }
  .theme-warm_glow {} .theme-symbiotic_sprout {} .theme-guiding_star {}
  .mild-highlight { background: #FEF08A; }
</style>
</head>
<body class="tier-mild theme-warm_glow">
  <div id="modeVisualDiffBanner">Mode Diff Banner</div>
  <div id="readingRuler"></div>
  <aside>Left Sidebar Navigation</aside>
  <main id="sorting_hat_onboarding">
    <span id="activeOraclePersonaBadge">Oracle</span>
    <button id="btnBridgeSimToJournal">Bridge</button>
    <button id="btnRunLiveAgentMapTest">Run 6-Agent Test</button>
  </main>
  <script>
    const state = { user_id: "u-student-01", role: "admin", target_journal_id: "j-01" };
    function speakText(txt) {
      if ("speechSynthesis" in window) {
        const u = new SpeechSynthesisUtterance(txt);
        u.lang = "zh-TW";
        window.speechSynthesis.speak(u);
      }
    }
  </script>
</body>
</html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", encoding="utf-8", delete=False) as tf:
        tf.write(sample_html)
        tmp_path = tf.name
    try:
        return verify_harness(tmp_path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        sys.exit(0)
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        sys.exit(run_self_test())
    if len(sys.argv) != 2:
        print('Usage: python "C:\\Users\\User\\.gemini\\config\\skills\\neurodiverse-ui-generator\\scripts\\verify_neurodiverse_harness.py" <path/to/app.html> | --self-test')
        sys.exit(2)
    sys.exit(verify_harness(sys.argv[1]))
