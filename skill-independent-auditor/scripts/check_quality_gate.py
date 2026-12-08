#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Level 5 Mechanical Quality Gate (check_quality_gate.py v2.0 - Compatible Surgical Edition)
Checks Taiwan Traditional Chinese compliance, special education terminology (with quote exemption),
anti-fluff metrics, and mode-specific structural gates (general, academic, udl, code).
Outputs gate_report.json with both legacy fields (passed, failures, warnings) and
surgical patch manifests (hard_blockers, soft_warnings).
Returns EXIT_CODE=0 on PASS, EXIT_CODE=2 on FAIL.
"""
import argparse
import json
import os
import re
import sys
from datetime import datetime
from typing import Any, Dict, List

BANNED_MAINLAND_TERMS: Dict[str, str] = {
    "代碼": "程式碼",
    "視頻": "影片",
    "軟件": "軟體",
    "硬件": "硬體",
    "信息": "資訊",
    "數據庫": "資料庫",
    "網絡": "網路",
    "服務器": "伺服器",
    "內存": "記憶體",
    "優化": "最佳化",
    "項目": "專案",
    "默認": "預設",
    "調用": "呼叫",
    "反饋": "回饋",
    "交互式": "互動式",
    "高質量": "高品質",
    "賦能": "賦權 / 培力",
    "抓手": "切入點 / 關鍵機制",
    "閉環": "完整迴圈",
    "落地": "實踐 / 部署",
    "打通": "串接 / 整合",
    "痛點": "關鍵問題 / 困境",
    "底層邏輯": "核心機制",
    "用戶": "使用者",
    "打印": "列印",
    "屏幕": "螢幕",
    "鼠標": "滑鼠",
    "文件夾": "資料夾",
    "鏈接": "連結",
    "接口": "介面",
}

# 台灣特教法定名詞硬性禁語（排除「智能障礙」，避免誤殺台灣特教法定名稱）
TW_SPED_HARD_FORBIDDEN: Dict[str, str] = {
    "孤獨症": "自閉症",
    "隨班就讀": "融合教育（或普通班接受特殊教育服務）",
    "多動症": "注意力不足過動症 (ADHD)",
    "智障": "智能障礙",
    "殘疾學生": "身心障礙學生",
}

# 易多義誤殺之詞彙（降級為 Soft Warning 提醒人工確認語境）
TW_SPED_SOFT_TERMS: Dict[str, str] = {
    "干預": "若指教學／行為處遇，建議改用「介入」",
    "水平": "若非指物理水平，建議改用「水準」（如基線水準、顯著水準）",
    "質量": "若非指物理質量，建議改用「品質」",
}

TECHNICAL_WHITELIST_PATTERNS = [
    r"`[^`]+`",                      # inline code
    r"```[\s\S]*?```",               # fenced code blocks
    r"https?://\S+",                 # URLs
    r"[A-Za-z0-9_]+\.[a-z]{2,4}",    # filenames
]

AI_CLICHE_PATTERNS: List[Dict[str, str]] = [
    {"pattern": r"不是.{1,15}而是", "reason": "偵測到 AI 高頻對比句式（不是…而是…），請改寫為平實敘事。"},
    {"pattern": r"總而言之", "reason": "偵測到 AI 典型總結套話「總而言之」，請直接切入研究結論。"},
    {"pattern": r"綜上所述", "reason": "偵測到 AI 典型總結套話「綜上所述」，請直接切入實徵證據。"},
    {"pattern": r"不可否認的是", "reason": "違反學術審慎推論 (Hedging) 原則，請刪除「不可否認的是」。"},
    {"pattern": r"值得注意的是", "reason": "違反學術審慎推論 (Hedging) 原則，請刪除「值得注意的是」。"},
    {"pattern": r"在當今數位時代", "reason": "偵測到 AI 空洞時代開場套話。"},
    {"pattern": r"本研究(完美|徹底|成功)解決了", "reason": "過度宣稱貢獻，請改用審慎推論用語。"},
]

PLACEHOLDER_CITATION_PATTERN = re.compile(
    r"(\[(待補|citation needed|Insert .*?|頁碼待查|\?\?)\]|（作者，年份）|\(Author,\s*Year\))",
    re.IGNORECASE,
)


def strip_code_and_urls(text: str) -> str:
    cleaned = text
    for pat in TECHNICAL_WHITELIST_PATTERNS:
        cleaned = re.sub(pat, " ", cleaned)
    return cleaned


def is_quoted_in_text(term: str, text: str) -> bool:
    """檢查詞彙在段落中是否全數被「...」或『...』引號包夾（文獻引述比較豁免）。"""
    unquoted = re.sub(r"[「『][^」』]*[」』]", "", text)
    return term in text and term not in unquoted


def is_prose_paragraph(text: str) -> bool:
    stripped = text.strip()
    if not stripped:
        return False
    if stripped.startswith(("#", "|", ">", "```", "---", "***")):
        return False
    if re.match(r"^(\d+\.|[-*+])\s+", stripped) and len(stripped) < 120:
        return False
    if re.match(r"^(表|圖|Table|Figure)\s*\d+", stripped):
        return False
    return True


def run_gate(target_path: str, mode: str, report_path: str, min_avg_chars: int = 180) -> int:
    if not os.path.isfile(target_path):
        print(f"[FAIL] Target file not found: {target_path}", file=sys.stderr)
        return 2

    with open(target_path, "r", encoding="utf-8", errors="replace") as f:
        raw = f.read()

    # 先對完整原文做段落切分以精準鎖定 paragraph_id，再分段過濾程式碼與 URL
    raw_blocks = [b.strip() for b in re.split(r"\n\s*\n", raw) if b.strip()]

    failures: List[str] = []
    warnings: List[str] = []
    hard_blockers: List[Dict[str, Any]] = []
    soft_warnings: List[Dict[str, Any]] = []

    banned_terms_count = 0
    ai_cliches_count = 0
    prose_lengths: List[int] = []
    in_fenced_code = False

    for idx, block in enumerate(raw_blocks, start=1):
        para_id = f"P{idx:03d}"

        # 追蹤跨段 fenced code block 狀態
        fence_toggles = len(re.findall(r"^```", block, flags=re.MULTILINE))
        if block.startswith("```") and fence_toggles == 1:
            in_fenced_code = not in_fenced_code
            continue
        if in_fenced_code:
            if fence_toggles % 2 == 1:
                in_fenced_code = False
            continue
        if block.startswith("```") and block.endswith("```"):
            continue

        prose_block = strip_code_and_urls(block)

        # 1. 科技與通用大陸用語檢查
        for term, repl in BANNED_MAINLAND_TERMS.items():
            if term in prose_block:
                banned_terms_count += 1
                msg = f"[{para_id}] 偵測到非台灣慣用詞彙「{term}」（建議改為「{repl}」）"
                failures.append(msg)
                hard_blockers.append({
                    "paragraph_id": para_id,
                    "paragraph_index": idx,
                    "rule_type": "TW_TERMINOLOGY_VIOLATION",
                    "offending_text": term,
                    "context_snippet": block[:80] + ("..." if len(block) > 80 else ""),
                    "fix_instruction": f"將 {para_id} 中的「{term}」替換為台灣用語「{repl}」。",
                })

        # 2. 台灣特教專業禁用詞檢查（含引號豁免機制）
        if mode in ("academic", "udl", "general"):
            for term, repl in TW_SPED_HARD_FORBIDDEN.items():
                if term in prose_block:
                    if is_quoted_in_text(term, prose_block):
                        wmsg = f"[{para_id}] 引述比較出現「{term}」（已加引號豁免），請確認為文獻對照語境。"
                        warnings.append(wmsg)
                        soft_warnings.append({
                            "paragraph_id": para_id,
                            "paragraph_index": idx,
                            "rule_type": "QUOTED_SPED_TERM_EXEMPTED",
                            "offending_text": term,
                            "note": wmsg,
                        })
                    else:
                        banned_terms_count += 1
                        msg = f"[{para_id}] 偵測到特教禁用詞彙「{term}」（應改為「{repl}」）"
                        failures.append(msg)
                        hard_blockers.append({
                            "paragraph_id": para_id,
                            "paragraph_index": idx,
                            "rule_type": "TW_SPED_TERMINOLOGY_VIOLATION",
                            "offending_text": term,
                            "context_snippet": block[:80] + ("..." if len(block) > 80 else ""),
                            "fix_instruction": f"將 {para_id} 中的「{term}」替換為台灣特教標準用語「{repl}」。",
                        })

            for term, hint in TW_SPED_SOFT_TERMS.items():
                if term in prose_block:
                    wmsg = f"[{para_id}] 語境提醒「{term}」：{hint}"
                    warnings.append(wmsg)
                    soft_warnings.append({
                        "paragraph_id": para_id,
                        "paragraph_index": idx,
                        "rule_type": "AMBIGUOUS_TERM_CHECK",
                        "offending_text": term,
                        "note": wmsg,
                    })

        # 3. AI 公式化套話檢查
        for pat_info in AI_CLICHE_PATTERNS:
            pat = pat_info["pattern"]
            matches = re.findall(pat, prose_block)
            if matches:
                ai_cliches_count += len(matches)
                sample = matches[0] if isinstance(matches[0], str) else str(matches[0])
                if mode in ("academic", "udl"):
                    msg = f"[{para_id}] 偵測到 AI 公式化套話「{sample}」"
                    failures.append(msg)
                    hard_blockers.append({
                        "paragraph_id": para_id,
                        "paragraph_index": idx,
                        "rule_type": "AI_BOILERPLATE_OR_UNHEDGED_CLAIM",
                        "offending_text": sample,
                        "context_snippet": block[:80] + ("..." if len(block) > 80 else ""),
                        "fix_instruction": f"修改 {para_id} 中的「{sample}」：{pat_info['reason']}",
                    })
                else:
                    wmsg = f"[{para_id}] 建議改寫之套話「{sample}」"
                    warnings.append(wmsg)
                    soft_warnings.append({
                        "paragraph_id": para_id,
                        "paragraph_index": idx,
                        "rule_type": "AI_BOILERPLATE_WARNING",
                        "offending_text": sample,
                        "note": pat_info["reason"],
                    })

        # 4. 空殼佔位引文檢查 (academic)
        if mode == "academic":
            cite_match = PLACEHOLDER_CITATION_PATTERN.search(prose_block)
            if cite_match:
                off = cite_match.group(0)
                msg = f"[{para_id}] 偵測到未綁定真實文獻之佔位符「{off}」"
                failures.append(msg)
                hard_blockers.append({
                    "paragraph_id": para_id,
                    "paragraph_index": idx,
                    "rule_type": "UNGROUNDED_PLACEHOLDER_CITATION",
                    "offending_text": off,
                    "context_snippet": block[:80] + ("..." if len(block) > 80 else ""),
                    "fix_instruction": f"請於 {para_id} 回查 Evidence_Ledger 補上真實 APA 7th 引文或田野時間碼。",
                })

            if is_prose_paragraph(block):
                prose_lengths.append(len(re.sub(r"\s+", "", prose_block)))

        # 5. UDL 阻塞式原生對話框檢查
        if mode == "udl":
            for dlg in ("alert(", "confirm(", "prompt("):
                if dlg in block:
                    msg = f"[{para_id}] 偵測到阻塞式原生對話框 {dlg}，違反神經多樣性友善規範"
                    failures.append(msg)
                    hard_blockers.append({
                        "paragraph_id": para_id,
                        "paragraph_index": idx,
                        "rule_type": "UDL_BLOCKING_DIALOG",
                        "offending_text": dlg,
                        "context_snippet": block[:80] + ("..." if len(block) > 80 else ""),
                        "fix_instruction": f"移除 {para_id} 的 {dlg}，改用非阻塞式 inline toast 或 modal。",
                    })

        # 6. Code 模式 TODO/FIXME 檢查
        if mode == "code":
            if "TODO" in block or "FIXME" in block:
                wmsg = f"[{para_id}] 程式碼內含未處理之 TODO / FIXME 標記"
                warnings.append(wmsg)
                soft_warnings.append({
                    "paragraph_id": para_id,
                    "paragraph_index": idx,
                    "rule_type": "CODE_TODO_FIXME",
                    "note": wmsg,
                })

    # 全文總字數與主體平均字數檢查
    full_prose = strip_code_and_urls(raw)
    char_count = len(re.sub(r"\s+", "", full_prose))
    avg_prose_chars = round(sum(prose_lengths) / len(prose_lengths), 1) if prose_lengths else 0

    if mode == "academic":
        if char_count < 200:
            msg = f"學術正文總內容量不足: 目前 {char_count} 字，規定 ≥ 200 字"
            failures.append(msg)
            hard_blockers.append({
                "paragraph_id": "GLOBAL",
                "paragraph_index": 0,
                "rule_type": "INSUFFICIENT_TOTAL_LENGTH",
                "offending_text": f"{char_count} chars",
                "fix_instruction": "補充實徵證據與文獻論述使全文總字數達 200 字以上。",
            })
        citations = re.findall(r"\([^)]*(?:19|20)\d{2}[^)]*\)|（[^）]*(?:19|20)\d{2}[^）]*）", raw)
        if len(citations) < 1:
            wmsg = "未偵測到附年份之文內引註 (建議 ≥ 3 筆)"
            warnings.append(wmsg)
            soft_warnings.append({"paragraph_id": "GLOBAL", "rule_type": "MISSING_CITATIONS", "note": wmsg})
        if prose_lengths and avg_prose_chars < min_avg_chars:
            wmsg = f"主體論述段落平均字數為 {avg_prose_chars} 字（建議 ≥ {min_avg_chars} 字），可評估是否深化文獻對話。"
            warnings.append(wmsg)
            soft_warnings.append({
                "paragraph_id": "GLOBAL",
                "rule_type": "LOW_AVERAGE_PARAGRAPH_DEPTH",
                "avg_char_count": avg_prose_chars,
                "target_avg": min_avg_chars,
                "note": wmsg,
            })

    passed = len(failures) == 0
    exit_code = 0 if passed else 2

    report = {
        "gate_version": "2.0-compatible-surgical",
        "target_file": os.path.abspath(target_path),
        "mode": mode,
        "timestamp": datetime.now().isoformat(),
        "passed": passed,
        "exit_code": exit_code,
        "metrics": {
            "total_blocks": len(raw_blocks),
            "prose_chars": char_count,
            "prose_paragraphs_evaluated": len(prose_lengths),
            "average_prose_chars": avg_prose_chars,
            "banned_terms_count": banned_terms_count,
            "ai_cliches_count": ai_cliches_count,
            "hard_blocker_count": len(hard_blockers),
            "soft_warning_count": len(soft_warnings),
        },
        "surgical_patch_policy": (
            "Do NOT rewrite the entire document. Only apply targeted diffs to the exact "
            "`paragraph_id` listed in `hard_blockers`. Maximum retry: 2."
            if hard_blockers else "No blocking issues. Ready for independent auditor."
        ),
        "failures": failures,
        "warnings": warnings,
        "hard_blockers": hard_blockers,
        "soft_warnings": soft_warnings,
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
    parser = argparse.ArgumentParser(description="Level 5 Mechanical Quality Gate v2.0")
    parser.add_argument("target", help="Path to the generated artifact to check")
    parser.add_argument("--mode", choices=["general", "academic", "udl", "code"], default="general")
    parser.add_argument("--report", default="gate_report.json", help="Output path for gate_report.json")
    parser.add_argument("--min-avg-chars", type=int, default=180, help="Soft warning threshold for avg prose chars")
    args = parser.parse_args()
    sys.exit(run_gate(args.target, args.mode, args.report, args.min_avg_chars))


if __name__ == "__main__":
    main()
