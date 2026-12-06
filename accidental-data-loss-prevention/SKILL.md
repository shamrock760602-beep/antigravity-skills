---
name: accidental-data-loss-prevention
description: "STOP AND VERIFY before running commands causing irreversible data loss (SQL DROP/TRUNCATE/broad DELETE, Cloud Storage rm targeting production, gcloud project/resource/secret deletion, KMS destruction). Obtain explicit user confirmation first."
---
# 意外資料遺失防護（Level 5 Data Loss Prevention）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：偵測到具備永久性資料毀損風險之指令（`SQL DROP/TRUNCATE/broad DELETE`、正式環境 `Cloud Storage rm`、`gcloud` 專案／資源／Secret 刪除、KMS 金鑰銷毀）時強制觸發；自動排程遇此類指令一律暫停並寫入 `.handoff_state.json`，產出風險報告後通報人類拍板。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 對齊風險評估與確認書格式。必備輸入：`TARGET_COMMAND`、`TARGET_RESOURCE`、`ENVIRONMENT`（`prod`／`staging`／`dev`）；缺任一參數立即停止並提出確認單。
## 3. [Execution SOP] 標準執行程序
1. **強制暫停執行（Halt Execution）**：取得明確授權前將執行狀態維持鎖定，僅進行唯讀盤點（如 `SELECT COUNT(*)` 或 `gcloud ... describe`）。
2. **結構化影響盤點**：彙整受影響資源範圍、預估資料列／檔案數量、可回復性（快照／備份狀態）與執行必要性說明。
3. **請求明確授權（Request Consent）**：向使用者完整呈現「刪除影響範圍」、「執行必要性」與「回滾／備份方案」，並要求明確肯定回覆。
4. **放行與留痕**：僅於對話中取得使用者明確肯定授權後始執行指令，並將核准紀錄寫入 `.handoff_state.json`。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或提交風險評估報告前，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<報告路徑>" --mode general`。
- 若 `EXIT_CODE=2` 自動退回重寫（上限 3 次）；通過後將 `GOLD_STANDARD.md`、報告與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：目標指令、受影響資源量級、備份狀態）、`gate_report.json` 驗證數據、`VERDICT: PASS ✅` 結論，以及明確二選一拍板選項：「核准執行破壞性指令」或「取消並改採安全替代方案」。
