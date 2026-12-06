---
name: zero-cost-backend-gas
description: "0 元無伺服器後端串接（Google Apps Script + Google Sheets + MailApp）：將純靜態網頁（Firebase Hosting / GitHub Pages）升級具備表單收件、資料入庫試算表與定時電子報派送能力，含前端 fetch() CORS 防雷寫法。當需要為靜態網頁串接免費表單收件、活動報名或電子報系統時觸發。"
---

# 0 元智慧後端串接（Level 5 GAS + Sheets + MailApp）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動觸發**：為純靜態前端（Firebase Hosting / GitHub Pages）串接 0 元表單收件、活動報名入庫或定時電子報派送時觸發（與 `pm-boundary-governance` 保持單一職責分離）。
- **排程觸發（Unattended Mode）**：執行 `sendWeeklyNewsletter` 定時派報巡檢時，若 `MailApp` 派送無異常且未達每日額度上限，僅寫入 `.handoff_state.json` 日誌；僅在連續 3 次退回仍 `FAIL` 或派報失敗時通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- 開工前必須以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/gas-templates.md`。
- 必備輸入：表單收集欄位清單（預設 `Timestamp | Name | Email | Topic | Status`）、電子報試算表欄位（預設 `IssueDate | Subject | Summary | Link | Sent`）與前端串接目標 URL（`GAS_WEBAPP_URL`）。若缺關鍵參數，立即停止並提出單選／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **建立 Google 試算表結構**：建立 `Subscribers` 與 `Issues` 兩個工作表並對齊標準欄位，開啟「擴充功能 ➔ Apps Script」。
2. **部署標準 `Code.gs`**：自 `./references/gas-templates.md` 載入 `doPost(e)`、`sendWeeklyNewsletter()` 與 `jsonResponse(obj)` 範本，確保 Email 驗證與 `Sent = "YES"` 防重複派送機制完整。
3. **實作前端 `fetch()` CORS 防雷寫法**：依 `./references/gas-templates.md` 設定 `Content-Type: text/plain;charset=utf-8` 呼叫 `GAS_WEBAPP_URL`，避開 `application/json` 引發之 CORS `OPTIONS` 預檢失敗並相容 `302` 轉址。
4. **部署與額度檢核**：點擊「部署 ➔ 新增部署作業 ➔ 網頁應用程式」，執行身分選 **我**、存取權選 **所有人**；每次修改 `Code.gs` 必「建立新版本」；確認免費帳號 `MailApp.sendEmail` 每日上限約 100 封（高併發即時讀寫改用 Firebase Firestore）。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或交付 `Code.gs` 與前端串接程式碼前，執行機械門禁檢查：
  `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<成品路徑>" --mode code`
- 若 `EXIT_CODE=2`，系統自動退回修正（上限 3 次迴圈）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor`（`invoke_subagent`）執行終審，獲 `VERDICT: PASS ✅` 方可結案。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：試算表雙分頁結構、`Code.gs` 部署版本與權限設定、前端 `text/plain` CORS 實測結果）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如填入正式 `GAS_WEBAPP_URL` 或設定 GAS 週期觸發器）。
