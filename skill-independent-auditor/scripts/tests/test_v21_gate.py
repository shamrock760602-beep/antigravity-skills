import json
import subprocess
import sys
import tempfile
from pathlib import Path

GATE_SCRIPT = r"C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py"

VALID_ACADEMIC_MD = (
    "# 特殊教育研究測試文稿\n\n"
    "本研究旨在探討臺灣國小資源班教師於融合教育情境中實施通用學習設計之實務經驗與挑戰。"
    "依據《特殊教育法》相關規範與身心障礙者權利公約精神，研究團隊針對十二位教師進行半結構式訪談，"
    "並透過逐字稿編碼與三角檢證確認主題架構之可信度（王小明，2024）。研究結果顯示，"
    "跨專業團隊協作與行政支持為影響介入忠實度之關鍵因素，建議未來師資培育課程強化差異化教學鷹架之演練，"
    "以提升身心障礙學生於普通班課堂之參與品質與學習成效。"
)


def run_cli(args):
    return subprocess.run(
        [sys.executable, GATE_SCRIPT, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def main():
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)

        # 1. mode=udl / mode=code 回歸測試
        udl_file = tmp_dir / "sample_udl.html"
        udl_file.write_text("<div>身心障礙學生友善介面</div>", encoding="utf-8")
        udl_report = tmp_dir / "udl_report.json"
        r1a = run_cli([str(udl_file), "--mode", "udl", "--report", str(udl_report)])
        assert r1a.returncode == 0, f"Test 1a (udl) failed: {r1a.stderr}"

        code_file = tmp_dir / "sample_code.py"
        code_file.write_text("def add(a, b):\n    return a + b\n", encoding="utf-8")
        code_report = tmp_dir / "code_report.json"
        r1b = run_cli([str(code_file), "--mode", "code", "--report", str(code_report)])
        assert r1b.returncode == 0, f"Test 1b (code) failed: {r1b.stderr}"
        print("[PASS] Test 1: mode=udl / mode=code 回歸測試通過 (EXIT_CODE=0)")

        # 2. mode=academic 單篇模式（無 --require-ai-gate 且無 .handoff_state.json）
        single_dir = tmp_dir / "single"
        single_dir.mkdir()
        acad_file = single_dir / "manuscript.md"
        acad_file.write_text(VALID_ACADEMIC_MD, encoding="utf-8")
        single_report = single_dir / "report.json"
        r2 = run_cli([str(acad_file), "--mode", "academic", "--report", str(single_report)])
        assert r2.returncode == 0, f"Test 2 failed: {r2.stderr}"
        rep2 = json.loads(single_report.read_text(encoding="utf-8"))
        assert not any(b["rule_type"].startswith("AI_GATE_") for b in rep2["hard_blockers"])
        print("[PASS] Test 2: mode=academic 單篇模式不誤報 AI_GATE_001 (EXIT_CODE=0)")

        # 3a. mode=academic --require-ai-gate 缺檔
        req_report = single_dir / "req_report.json"
        r3a = run_cli([str(acad_file), "--mode", "academic", "--require-ai-gate", "--report", str(req_report)])
        assert r3a.returncode == 2, f"Test 3a expected 2, got {r3a.returncode}"
        rep3a = json.loads(req_report.read_text(encoding="utf-8"))
        assert any(b["rule_type"] == "AI_GATE_001" and b["paragraph_id"] == "GLOBAL" for b in rep3a["hard_blockers"])

        # 3b. ai_usage_ledger 缺少 human_verification_action
        missing_hv = tmp_dir / "missing_hv.json"
        missing_hv.write_text(
            json.dumps({
                "workflow_version": "2.1",
                "target_journal": "tw_tssci_default",
                "ai_usage_ledger": [
                    {
                        "step": "Step 0",
                        "skill_or_tool": "taiwan-audio-transcriber",
                        "task_category": "transcription",
                        "description": "本機轉錄",
                        "human_verification_action": "",
                    }
                ],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        r3b = run_cli([
            str(acad_file), "--mode", "academic", "--require-ai-gate",
            "--handoff", str(missing_hv), "--report", str(req_report),
        ])
        assert r3b.returncode == 2, f"Test 3b expected 2, got {r3b.returncode}"
        rep3b = json.loads(req_report.read_text(encoding="utf-8"))
        assert any(b["rule_type"] == "AI_GATE_005" and b["paragraph_id"] == "GLOBAL" for b in rep3b["hard_blockers"])
        print("[PASS] Test 3: 缺檔 (AI_GATE_001) 與缺人類查證 (AI_GATE_005) 皆寫入 GLOBAL hard_blockers 並回傳 EXIT_CODE=2")

        # 4. 違反目標期刊禁止項目（臺灣教育社會學研究禁止 image_generation）
        img_violation = tmp_dir / "img_violation.json"
        img_violation.write_text(
            json.dumps({
                "workflow_version": "2.1",
                "target_journal": "臺灣教育社會學研究",
                "ai_usage_ledger": [
                    {
                        "step": "Step 5",
                        "skill_or_tool": "image-generator",
                        "task_category": "image_generation",
                        "description": "生成研究圖表",
                        "human_verification_action": "作者已檢視圖片",
                    }
                ],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        img_report = tmp_dir / "img_report.json"
        r4 = run_cli([
            str(acad_file), "--mode", "academic", "--require-ai-gate",
            "--handoff", str(img_violation), "--report", str(img_report),
        ])
        assert r4.returncode == 2, f"Test 4 expected 2, got {r4.returncode}"
        rep4 = json.loads(img_report.read_text(encoding="utf-8"))
        assert any(b["rule_type"] == "AI_GATE_004" and b["paragraph_id"] == "GLOBAL" for b in rep4["hard_blockers"])
        print("[PASS] Test 4: 違反期刊禁止項目 (image_generation on 臺灣教育社會學研究) 正確攔截 (AI_GATE_004, EXIT_CODE=2)")

        # 5. 合法完整 .handoff_state.json 通過（含查無條款期刊 fallback 測試）
        valid_handoff = tmp_dir / "valid_handoff.json"
        valid_handoff.write_text(
            json.dumps({
                "workflow_version": "2.1",
                "target_journal": "教育科學研究期刊",
                "ai_usage_ledger": [
                    {
                        "step": "Step 0",
                        "skill_or_tool": "taiwan-audio-transcriber",
                        "task_category": "transcription",
                        "description": "本機離線語音初轉逐字稿",
                        "human_verification_action": "作者逐句聽打核對並完成去識別化",
                    }
                ],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        valid_report = tmp_dir / "valid_report.json"
        r5 = run_cli([
            str(acad_file), "--mode", "academic", "--require-ai-gate",
            "--handoff", str(valid_handoff), "--report", str(valid_report),
        ])
        assert r5.returncode == 0, f"Test 5 expected 0, got {r5.returncode}: {r5.stderr}"
        rep5 = json.loads(valid_report.read_text(encoding="utf-8"))
        assert any(w["rule_type"] == "AI_POLICY_FALLBACK" for w in rep5["soft_warnings"])
        print("[PASS] Test 5: 合法完整 .handoff_state.json 通過 AI 門禁且正確觸發無條款期刊保守基準 fallback (EXIT_CODE=0)")

        # 6. 現行收錄 TSSCI 期刊明文規範測試（《教育研究集刊》允許潤稿+人工核定，攔截 data_fabrication）
        sped_ok = tmp_dir / "sped_ok.json"
        sped_ok.write_text(
            json.dumps({
                "workflow_version": "3.0",
                "target_journal": "教育研究集刊",
                "ai_usage_ledger": [
                    {
                        "step": "Step 5",
                        "skill_or_tool": "match-my-writing-style",
                        "task_category": "language_editing",
                        "description": "英文摘要潤稿與詞彙修飾",
                        "human_verification_action": "作者逐句核定並於致謝段揭露工具與日期",
                    }
                ],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        sped_report = tmp_dir / "sped_report.json"
        r6a = run_cli([
            str(acad_file), "--mode", "academic", "--require-ai-gate",
            "--handoff", str(sped_ok), "--report", str(sped_report),
        ])
        assert r6a.returncode == 0, f"Test 6a expected 0, got {r6a.returncode}: {r6a.stderr}"
        rep6a = json.loads(sped_report.read_text(encoding="utf-8"))
        assert not any(w["rule_type"] == "AI_POLICY_FALLBACK" for w in rep6a["soft_warnings"])

        sped_bad = tmp_dir / "sped_bad.json"
        sped_bad.write_text(
            json.dumps({
                "workflow_version": "3.0",
                "target_journal": "教育研究集刊",
                "ai_usage_ledger": [
                    {
                        "step": "Step 5",
                        "skill_or_tool": "llm",
                        "task_category": "data_fabrication",
                        "description": "未經實徵查證自行生成研究數據",
                        "human_verification_action": "作者已讀過",
                    }
                ],
            }, ensure_ascii=False),
            encoding="utf-8",
        )
        r6b = run_cli([
            str(acad_file), "--mode", "academic", "--require-ai-gate",
            "--handoff", str(sped_bad), "--report", str(sped_report),
        ])
        assert r6b.returncode == 2, f"Test 6b expected 2, got {r6b.returncode}"
        rep6b = json.loads(sped_report.read_text(encoding="utf-8"))
        assert any(b["rule_type"] == "AI_GATE_004" and b["paragraph_id"] == "GLOBAL" for b in rep6b["hard_blockers"])
        print("[PASS] Test 6: 現行收錄期刊《教育研究集刊》明文規範驗證通過（潤稿放行 EXIT_CODE=0 / 禁用項目攔截 EXIT_CODE=2）")


if __name__ == "__main__":
    main()
