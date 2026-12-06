---
name: skill-repair
description: "Use this to fix and re-install agent skills that have failed installation. Provides the necessary context and permissions to surgically update manifest.json after fixes are applied."
---
# Skill 修復與重新註冊助手（Level 5 Skill Repair）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：修復安裝失敗或驗證錯誤之 Agent Skill 原始檔並更新 `manifest.json` 時觸發；排程巡檢若全數為 `"status": "installed"` 且 JSON/YAML 驗證通過，僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 或偵測到待修復錯誤始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md`。必備輸入：`Skill ID`、`Source Path` / `Installed Path` 與 `Manifest Path`（`manifest.json` 絕對路徑）；缺參立即停止提單確認。
## 3. [Execution SOP] 標準執行程序
1. **分析錯誤訊息**：精準定位該 `Skill ID` 所回報之安裝或驗證錯誤原因。
2. **整體檢視並修復已安裝目錄**：以 `run_command` / `read_file` 一次盤點已安裝目錄內所有檔案（修復損毀之 `SKILL.md` YAML frontmatter、補齊遺失之 `references/` 或 `scripts/`、修正語法錯誤），並以 `edit_file` 或 `write_file` 完成修補。
3. **精準更新 `manifest.json`**：編輯 `Manifest Path`，於 `"skills"` 物件下定位目標 `Skill ID`，設定 `"status": "installed"`、`"disabled": false`、`"error": null`（或移除錯誤欄位）。
4. **語法與結構雙重驗證**：確認 `manifest.json` 為合法 JSON，且 `SKILL.md` 具備合法 YAML frontmatter（`name`、`description` 完整）。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 修復完成後，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<repaired_skill_or_manifest_path>" --mode code`。
- 若 `EXIT_CODE=2` 自動退回修正（上限 3 次）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：`Skill ID` 根本原因、修復檔案清單、`manifest.json` 狀態與 JSON/YAML 驗證結果）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如重新載入 Skill 或進行實測）。
