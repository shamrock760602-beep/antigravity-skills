#!/usr/bin/env python3
"""
Level 5 Mechanical Quality Gate (check_quality_gate.py)
Checks Taiwan Traditional Chinese compliance, anti-fluff metrics, and structural gates.
Returns EXIT_CODE=0 on PASS, EXIT_CODE=2 on FAIL (auto-reject hook compatible).
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime

BANNED_MAINLAND_TERMS = [
    "代碼", "視頻", "軟件", "硬件", "信息", "數據庫", "網絡", "服務器",
    "內存", "優化", "項目", "默認", "調用", "反饋", "交互式", "高質量",
    "賦能", "抓手", "閉環", "落地", "打通", "痛點", "底層邏輯",
    "用戶", "打印", "屏幕", "鼠標", "文件夾", "鏈接", "接口"
]

# Context-aware exclusions (words that are legitimate in technical identifiers or quoted prompts)
TECHNICAL_WHITELIST_PATTERNS = [
    r"`[^`]+`",           # inline code
    r"```[\s\S]*?```",    # fenced code blocks
    r"https?://\S+",      # URLs
    r"[A-Za-z0-9_]+\.[a-z]{2,4}",  # filenames
]

AI_CLICHE_PATTERNS = [
    r"不是.{1,15}而是",
    r"總而言之",
    r"綜上所述",
    r"不可否認的是",
    r"值得注意的[是]",
    r"在當今數位時代",
]


def strip_code_and_urls(text: str) -> str:
    cleaned = text
    for pat in TECHNICAL_WHITELIST_PATTERNS:
        cleaned = re.sub(pat, " ", cleaned)
    return cleaned


def run_gate(target_path: str, mode: str, report_path: str) -> int:
    if not os.path.isfile(target_path):
        print(f"[FAIL] Target file not found: {target_path}", file=sys.stderr)
        return 2

    with open(target_path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()

    prose = strip_code_and_urls(raw)
    failures = []
    warnings = []

    # 1. Mainland term check (zero tolerance in prose)
    found_terms = []
    for term in BANNED_MAINLAND_TERMS:
        if term in prose:
            found_terms.append(term)
    if found_terms:
        failures.append(f"偵測到非台灣慣用詞彙 ({len(found_terms)} 項): {', '.join(found_terms)}")

    # 2. AI cliche check (academic / udl modes)
    cliches = []
    for pat in AI_CLICHE_PATTERNS:
        matches = re.findall(pat, prose)
        if matches:
            cliches.extend(matches)
    if mode in ("academic", "udl") and cliches:
        failures.append(f"偵測到 AI 公式化套話 ({len(cliches)} 處): {', '.join(set(cliches))}")
    elif cliches:
        warnings.append(f"建議改寫之套話 ({len(cliches)} 處): {', '.join(set(cliches))}")

    # 3. Mode-specific quantitative checks
    char_count = len(re.sub(r"\s+", "", prose))
    if mode == "academic":
        if char_count < 200:
            failures.append(f"學術正文內容量不足: 目前 {char_count} 字，規定 ≥ 200 字")
        citations = re.findall(r"\([^)]*(?:19|20)\d{2}[^)]*\)|（[^）]*(?:19|20)\d{2}[^）]*）", raw)
        if len(citations) < 1:
            warnings.append("未偵測到附年份之文內引註 (建議 ≥ 3 筆)")

    if mode == "udl":
        if "alert(" in raw or "confirm(" in raw or "prompt(" in raw:
            failures.append("偵測到阻塞式原生對話框 (alert/confirm/prompt)，違反神經多樣性友善規範")

    if mode == "code":
        if "TODO" in raw or "FIXME" in raw:
            warnings.append("程式碼內含未處理之 TODO / FIXME 標記")

    passed = len(failures) == 0
    report = {
        "target_file": os.path.abspath(target_path),
        "mode": mode,
        "timestamp": datetime.now().isoformat(),
        "passed": passed,
        "exit_code": 0 if passed else 2,
        "metrics": {
            "prose_chars": char_count,
            "banned_terms_count": len(found_terms),
            "ai_cliches_count": len(cliches),
        },
        "failures": failures,
        "warnings": warnings,
    }

    with open(report_path, "w", encoding="utf-8") as rf:
        json.dump(report, rf, ensure_ascii=False, indent=2)

    if passed:
        print(f"[PASS] Quality Gate 0 failures ({len(warnings)} warnings). Report: {report_path}")
        return 0
    else:
        print(f"[FAIL] Quality Gate 攔截 ({len(failures)} failures):", file=sys.stderr)
        for err in failures:
            print(f"  - {err}", file=sys.stderr)
        return 2


def main():
    parser = argparse.ArgumentParser(description="Level 5 Mechanical Quality Gate")
    parser.add_argument("target", help="Path to the generated artifact to check")
    parser.add_argument("--mode", choices=["general", "academic", "udl", "code"], default="general")
    parser.add_argument("--report", default="gate_report.json", help="Output path for gate_report.json")
    args = parser.parse_args()
    sys.exit(run_gate(args.target, args.mode, args.report))


if __name__ == "__main__":
    main()
