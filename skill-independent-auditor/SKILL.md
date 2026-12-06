---
name: skill-independent-auditor
description: Level 5 獨立黑臉驗收官與機械門禁（Clean-Room Auditor & Quality Gate）。在完全切斷生產對話記憶下，僅比對 GOLD_STANDARD、新成品與 gate_report.json，執行退回迴圈（最多 3 次）。
---

# 獨立黑臉驗收官（Level 5 Clean-Room Auditor）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／流程觸發**：任何 Skill 產出成品並通過 `check_quality_gate.py` 後，由主控以 `invoke_subagent`（零歷史記憶）喚起本 Skill 執行終審。
- **排程觸發（Unattended Mode）**：定時巡檢時若 `gate_report.json` 全綠燈且無結構落差，僅寫入 `.handoff_state.json` 日誌不打擾人類；僅在連續 3 次退回仍 `FAIL` 或網站異常時輸出待拍板通報。

## 2. [Input Contract] 輸入契約（僅限 3 樣檔案）
1. `references/GOLD_STANDARD.md`（或指定黃金範本路徑）
2. `新成品檔案路徑`
3. `gate_report.json`（由 `scripts/check_quality_gate.py` 產出）
- 若缺任一檔案，立即回報 `VERDICT: FAIL ❌` 並要求補齊（缺件放行次數 = 0）。

## 3. [Execution SOP] 標準執行程序
1. **機械門禁預檢**：執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<成品路徑>" --mode <academic|udl|code|general>`，確認 `EXIT_CODE=0` 且輸出 `gate_report.json`。
2. **切斷歷史黑臉比對**：由全新 `invoke_subagent` 僅讀取上述 3 樣檔案，逐條比對結構完整度、量化紅線（字數、文獻數、對比度、台灣用語）、是否發生「傳話遊戲縮水」或「AI 空泛套話」。
3. **狀態交接輸出**：更新 `.handoff_state.json`（含 `acceptance_passed` 布林值與 `pending` 清單）。

## 4. [Independent Audit Gate] 退回迴圈規則
- 只要任一項未達標，輸出 `VERDICT: FAIL ❌` 與具體 `[REJECT_REASON]`，退回生產端重寫（**上限 3 次迴圈，不打擾人類**）。
- 全數達標始得輸出 `VERDICT: PASS ✅` 並設定 `"acceptance_passed": true`。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確的下一步拍板選項（如部署或定稿）。
