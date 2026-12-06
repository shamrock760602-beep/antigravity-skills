---
name: pm-biaokai-web-framework
description: "PM 標楷體人文質感網頁框架：4 層微渲染、F/Z 動線、60-30-10 配色與全局調校面板。當要求「PM 規劃網站框架」、「標楷體質感網頁」、「F/Z 型動線切換」、「60-30-10 配色」或「UI 全局調校面板與 PRD」時觸發。"
---
# PM 標楷體質感網頁框架與視覺化設計系統

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：規劃網站框架、標楷體質感網頁、F/Z 動線切換、60-30-10 配色或全局調校面板時啟動；排程（Unattended Mode）通過 8 項腳本與門禁僅寫入 `.handoff_state.json`，連續 3 次退回仍 `FAIL` 始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/visual-hierarchy-and-pm-guide.md`（範本：`./examples/pm-web-framework-studio.html`）；必備（1）網站原型定位、（2）預設動線（F／Z 型）、（3）主題色票（宣紙朱砂／青瓷松煙／琥珀書院／玄墨夜讀）。缺關鍵參數時立即停機確認。

## 3. [Execution SOP] 標準執行程序
1. **PM 五階段網格與標楷光學排版**：建置 12 欄 RWD（`max-width: 1280px; gap: 24px`）、`L1 ➔ L2 ➔ L3` 階層、桌面 `64px–96px` 留白、WCAG AA（`> 4.5:1`）與 `prefers-reduced-motion`；定義 `--font-biaokai`、`--font-sans-ui`、`--font-mono-data`（`600`、`0.05em–0.08em`、`1.85–2.0`），支援全站標楷／混 Sans-Serif 切換與 4 層微渲染（Mesh Glow、`feTurbulence` 噪點 `0.025–0.04`、`backdrop-filter: blur(12px) saturate(140%)`、雙層柔和陰影）。
2. **四大視覺要素與調校工作台**：實作 F/Z 動線切換 ＋ SVG 視線軌跡層、60-30-10 Token（`--color-dominant-60`/`--color-secondary-30`/`--color-accent-10`＋深色 `#16181D`–`#1E2229` 配 `#E6E2D8`）、SVG 圖表與 Parallax、16:9 動態舞台（`createGearPath`、`.npu-core-cell`、0–10s Scrubber、7+1 設計語言）及 `#uiConfigurator`（匯出 CSS Tokens 與 PRD JSON/MD）；涉及資料庫或跨版時同步載入 `pm-boundary-governance`。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\pm-biaokai-web-framework\scripts\verify_web_framework.py" "<generated.html>"` 與 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<generated.html>" --mode udl`（任一 `EXIT_CODE=2` 自動退回修正）。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次）；視需要以 `browser` 子代理檢查切換與面板。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 clickable `[檔案名稱](file:///...)` 連結、8 項驗證與 `gate_report.json` 摘要（≤ 3 點），以及匯出 PRD 或部署確認選項。
