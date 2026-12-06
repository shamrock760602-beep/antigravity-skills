# GOLD_STANDARD: PM 標楷體人文質感網頁框架與視覺化系統

## 1. PM 五階段框架與排版幾何紅線
- **三原型切換支援**：`企業品牌官網`（Slogan 放大＋低層級導航）、`質感電商轉換`（高對比 CTA）、`學術內容知識庫`（最佳行寬 `60ch–72ch`＋標籤檢索）。
- **12 欄 RWD 網格與三層資訊階層**：`max-width: 1280px; gap: 24px`，嚴格區分 `L1 核心焦點 ➔ L2 結構引導 ➔ L3 輔助細節`，桌面區塊上下留白 `64px–96px`。
- **無障礙與品質規範**：文字對比度符合 WCAG AA（`> 4.5:1`）、支援 `prefers-reduced-motion`、語意化 HTML5，重要文字壓覆圖面數 = 0。

## 2. 標楷體光學排版、4 層微渲染與 60-30-10 配色
- **字體堆疊與抗鋸齒**：必含 `--font-biaokai`（`"標楷體", "DFKai-SB", "BiauKai"...`）、`--font-sans-ui`、`--font-mono-data`；標題 `font-weight: 600`、`letter-spacing: 0.05em–0.08em`、內文 `line-height: 1.85–2.0`。
- **4 層微渲染**：（1）徑向 `radial-gradient` Ambient Mesh Glow、（2）SVG `feTurbulence` 宣紙噪點（`opacity: 0.025–0.04`）、（3）`backdrop-filter: blur(12px) saturate(140%)` 毛玻璃、（4）雙層空氣感柔和陰影。
- **60-30-10 與相對深色模式**：定義 `--color-dominant-60`、`--color-secondary-30`、`--color-accent-10`；深色模式一律採 `#16181D`–`#1E2229` 相對深灰底配 `#E6E2D8` 溫潤灰白字（純黑 `#000000` 與純白 `#FFFFFF` 使用數 = 0）。

## 3. 視覺化要素、Motion Graphics 與機械門禁
- **必備模組**：F/Z 視線動線切換（`layout-f-pattern`／`layout-z-pattern`＋軌跡覆蓋層）、原生 `<svg>` 資訊圖表、Parallax 滾動視差、`#uiConfigurator` 全局調校面板（含 CSS Tokens 與 PRD JSON/MD 匯出），以及 16:9 動態圖形舞台（`createGearPath`、`.npu-core-cell`、0–10s HUD Scrubber）。
- **機械門禁通過標準**：`verify_web_framework.py` 回傳 `PASS` 且 `EXIT_CODE=0`；`check_quality_gate.py --mode udl` 回傳 `EXIT_CODE=0`。
