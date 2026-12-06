---
name: stitch-ui-design-loop
description: "Google Stitch 設計師級 UI 雙軌工程迴圈：結合 Stitch MCP (18 tools) 與 6 大核心 Skills（enhance-prompt / generate-design / design-md / react-components / extract-design-md / code-to-design），產出 2560px 商業主稿+2變體、鎖定 5 章節 DESIGN.md 進 Git，並以零歷史對話與內建瀏覽器 1440x900 自查實作 1:1 前端介面。"
---
# Google Stitch 設計師級 UI 雙軌工程迴圈（Level 5）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：設計設計師級網頁、生成視覺變體、從源碼／網址抽取 `DESIGN.md` 或推回畫布改版時啟動；排程巡檢對齊 100% 僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md`。必備輸入：專案軌道（軌道 1 新建／軌道 2 翻新）、視覺風格或參考 URL、技術棧（React+Vite 或 Zero-Build HTML）；缺參立即停機提單確認（每日額度 400 Credits，預設 1 主稿 + 2 變體）。
## 3. [Execution SOP] 標準執行程序
1. **軌道 1 — 從零新建（4 步正向迴圈）**：`enhance-prompt` 擴寫專業視覺結構 ➔ `generate-design` 產出 `2560px` 長頁（1 主方案 + 2 變體）供人類選定 ➔ `design-md` 導出 5 章節 `DESIGN.md` 鎖入 Git ➔ `react-components`（或模組化 HTML）下載本地圖並實作程式碼。
2. **軌道 2 — 舊專案翻新（2 步接管）**：`extract-design-md` 掃描源碼或參考 URL 抽出 `DESIGN.md` ➔ `code-to-design` 將舊頁推回畫布出變體（`DESIGN.md` > 10 KB 一律改跑 `python upload_to_stitch.py DESIGN.md` 直傳 API，MCP Payload 截斷次數 = 0）。
3. **零歷史接棒與 `1440x900` 自查**：後續加頁或「繁中／EN」切換時，開全新零歷史視窗僅讀取 `DESIGN.md`（撐破 `1px` 網格次數 = 0），並以內建 Chrome 實測 `1440x900`、暗黑模式與互動試音自查（人工手改樣式行數 = 0）。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔前執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<DESIGN.md或前端程式碼路徑>" --mode code`，`EXIT_CODE=2` 自動退回（上限 3 次）；通過後經 `.handoff_state.json` 交由零歷史 `skill-independent-auditor` 終審。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：畫布 3 方案尺寸與選定變體、`DESIGN.md` 5 章節鎖定狀態、`1440x900` 實機對照結果）、`gate_report.json` 數據、`VERDICT: PASS ✅` 結論及下一步拍板選項。
