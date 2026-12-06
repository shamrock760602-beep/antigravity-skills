---
name: stitch-ui-design-loop
description: "Google Stitch 設計師級 UI 雙軌工程迴圈（含本機 Impeccable 自動降級與 UDL/Zero-Build 轉接）：結合 Stitch MCP 與 6 大核心技能產出 2560px 主稿+2變體、鎖定 5+1 章節 DESIGN.md 進 Git，並以零歷史對話與 1440x900 自查實作 1:1 前端介面。"
---
# Google Stitch 設計師級 UI 雙軌工程迴圈（Level 5 總督版）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：從零設計網頁、生成畫布變體、從源碼／網址抽取 `DESIGN.md` 或推回畫布改版時啟動；若僅為局部排版／文案／降噪微調，或排程（Unattended Mode）巡檢，100% 自動轉交本機 `impeccable`（0 Credits 消耗）。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md`。必備：軌道（1 新建／2 翻新）、風格或參考 URL、技術棧（Zero-Build 5–21KB HTML 或 React+Vite）；缺參即停機提單確認（繞過本總督直接裸呼叫官方技能次數 = 0）。
## 3. [Execution SOP] 標準執行程序
1. **額度守門與 429 自動降級**：呼叫 Stitch MCP 前先確認任務需雲端畫布；若遇網路節點受限、`HTTP 429` 限流或每日 400 Credits 餘額不足，立即無縫降級由本機 `impeccable` + `pm-biaokai-web-framework` 本地生成 `DESIGN.md`（中斷任務次數 = 0）。
2. **軌道 1（新建 4 步）& 軌道 2（翻新 2 步）**：軌道 1 依序執行 `enhance-prompt` ➔ `generate-design`（`2560px` 1 主稿 + 2 變體）➔ `design-md`（鎖入 Git）➔ 實作程式碼；軌道 2 執行 `extract-design-md` ➔ `code-to-design`（`DESIGN.md` > 10 KB 一律跑 `python upload_to_stitch.py DESIGN.md`，MCP 截斷次數 = 0）。
3. **UDL 彈性網格與 Zero-Build 雙軌適配**：若專案屬特教 UDL 或 `pm-boundary-governance`，於 `DESIGN.md` 強制附加「第 6 章：UDL 3 層級字體（`15.5px`/`18.5px`/`23px`）彈性網格與 Zero-Build（`public/index.html` 5–21KB + `data/*.json`）轉接規範」，將 React 樣式無損轉為語意化 HTML/CSS Tokens。
4. **零歷史加頁與 `1440x900` 自查**：開全新零歷史視窗僅讀 `DESIGN.md` 擴充頁面與「繁中／EN」切換，並以內建 Chrome 實測 `1440x900`、暗黑模式與互動對齊（手改樣式行數 = 0）。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔前執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<DESIGN.md或前端路徑>" --mode code`（特教案加跑 `verify_neurodiverse_harness.py`），`EXIT_CODE=2` 自動退回；通過後寫出 `.handoff_state.json` 交零歷史 `skill-independent-auditor` 終審。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：畫布變體或降級狀態、`DESIGN.md` 5+1 章節鎖定、`1440x900` 對照結果）、`gate_report.json` 數據、`VERDICT: PASS ✅` 結論及下一步拍板選項。
