# GOLD STANDARD: Google Stitch UI Design Loop

## 1. MCP 配置與額度防呆紅線
- `~/.gemini/config/mcp_config.json` 100% 使用 `"serverUrl": "https://stitch.googleapis.com/mcp"` 與 `"X-Goog-Api-Key"` 標頭（使用 `Bearer` 或錯誤欄位次數 = 0）。
- 超長 `DESIGN.md`（> 10 KB）100% 透過 `python upload_to_stitch.py DESIGN.md` 傳送（MCP Payload 截斷次數 = 0）。
- 每日 Credits 消耗控制在 400 點以內，每次視覺探索精準產出 1 套主方案 + 2 套對比變體（`2560px` 寬、`>= 5000px` 高）。

## 2. 5 章節 `DESIGN.md` 與 1:1 實作紅線
- `DESIGN.md` 必備 5 大章節：(1) Visual Theme & Atmosphere、(2) Color Palette & Roles（含主底色、文字色、唯一信號強調色）、(3) Typography & Tabular Nums、(4) Borders, Corners & 1px Structural Gridlines、(5) Component & Dark Mode Rules，並已提交至 Git 追蹤。
- 零歷史新視窗加頁或中英雙語切換時，100% 對齊 `DESIGN.md`（撐破 `1px` 網格次數 = 0，退回廉價藍紫漸層次數 = 0）。
- **UDL 與 Zero-Build 相容紅線**：搭配 `neurodiverse-ui-generator` 或 `pm-boundary-governance` 時，`DESIGN.md` 必備第 6 章彈性容器規範（`min-height` 取代固定 `height`），確保切換 `tier-severe`（`>=23px`）或「繁中／EN」時撐破 `1px` 網格次數 = 0。
- **429 與省點數降級紅線**：局部微調（`typeset`/`layout`/`quieter`/`harden`/`polish`）消耗 Stitch Credits 點數 = 0（100% 由本機 `impeccable` 執行）。
- 交付前 100% 完成內建 Chrome `1440x900` 實機預覽、暗黑模式切換與組件對齊自查；台灣繁體中文輸出比率 100%。
