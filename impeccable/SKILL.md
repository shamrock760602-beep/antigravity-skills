---
name: impeccable
description: "Design, redesign, critique, audit, polish, or animate frontend UIs (web, dashboards, product components, mobile screens) and design systems (DESIGN.md/tokens). Covers UX, typography, color, motion, and accessibility. Not for backend-only tasks."
---
# Impeccable 前端設計與視覺稽核（Level 5 Craft Engine）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：前端 UI 設計、重設計、`critique`、`audit`、`polish`、`animate` 或建立 `DESIGN.md`／Tokens 時觸發；排程巡檢通過僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 或偵測到 `CONTEXT_STALE` 重大漂移始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 與 `./references/commands-and-modes.md`。必備輸入：目標路徑（`--target <path>`）、表面模式（`Persuade`/`Operate`/`Read`/`Experience`）與指令意圖；缺參或雙指令適用時立即停止提單確認。
## 3. [Execution SOP] 標準執行程序
1. **專案上下文與設計系統載入**：於專案根目錄執行 `<skill-base-dir>/scripts/impeccable context --target <path>`（Windows 用 `impeccable.cmd`）；當 Stitch MCP 遇 `HTTP 429` 或任務僅需局部微調（省 400 Credits）時，由本機 `impeccable` 直接主導生成或讀取 `DESIGN.md`；全新大改版且無 `DESIGN.md` 時先呼叫 `stitch-ui-design-loop`。
2. **漸進載入 Playbook 與 Craft Floor**：依 `./references/commands-and-modes.md` 路由至 `reference/<command>.md`（新介面載入 `reference/new-work.md` 及 `new-work-world.md` / `new-work-comp.md`；評析載入 `reference/critique-rubric.md`）；編輯 UI 前必先讀取 `reference/craft-floor.md`。
3. **設計與重設計原則**：嚴格遵守簡報美學、保留微調既有身分與文案、重設計則替換 `DESIGN.md`、裝飾僅採中性幾何符號（0 軍事／仇恨象徵），並依模式尺度實作；特教 UDL 專案收尾優先執行 `quieter`（降低視覺雜訊與過度感官刺激）與 `harden`（i18n 雙語防破版與邊界防呆）。
4. **實機截圖驗證**：以 `impeccable shot <page>` 檢視實際出貨尺寸畫面，集中批次修正後重檢；僅於使用者要求時修復 `CONTEXT_STALE` 漂移（標記 `auto` 者除外）。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或交件前，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<成品路徑>" --mode code`。
- 若 `EXIT_CODE=2` 自動退回重寫（上限 3 次）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：表面模式與 Playbook、核心視覺／UX 改動、截圖實測結果）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如套用下一頁面或執行 `/impeccable polish`）。
