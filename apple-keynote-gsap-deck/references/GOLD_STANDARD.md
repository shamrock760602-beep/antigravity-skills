# GOLD_STANDARD: Apple Keynote GSAP 互動簡報與 7+1 風格舞台

## 1. 舞台規格與架構紅線
- **單頁自包含 HTML5**：整合 SVG / Canvas + GSAP 3.12.5 CDN（離線需求時改用內嵌原生 JS Timeline 引擎與系統字體堆疊）。
- **嚴格 16:9 舞台**：使用 `width: min(100vw, 177.778vh); height: min(56.25vw, 100vh);` 或 `aspect-ratio: 16 / 9`，確保投影裁切數 = 0。
- **HUD 互動控制列**：必備頁碼膠囊、`←/→` 換頁、`Space` 播放／暫停、`R` 重播、`F` 全螢幕、Timeline Scrubber（拖曳自動 `tl.pause()`）、倍速切換（`0.75x / 1.0x / 1.5x`）與 Style Switcher。

## 2. 五大 GSAP 發表會級動畫與 7+1 設計語言
1. **Per-Slide Timeline (`slideTimelines[]`)**：換頁時暫停前頁並 `restart()` 目標頁，時間流相對偏移量 `-0.35s` 至 `-0.80s`。
2. **Clip-Path Curtain Reveal**：觀點句主標題與視覺面板採 `inset(100% 0% 0% 0%) -> inset(0% 0% 0% 0%)`（`power4.out`）同步內部 `scale: 1.16 -> 1`。
3. **1D / 2D Grid Stagger**：Bento 卡片 `stagger: 0.14–0.20`；概念矩陣 `stagger: { amount: 0.65, grid: [4, 8], from: 'center' }` 配 `back.out(1.8)`。
4. **物理緩動分級與 `tabular-nums` 計數器**：統計數字從 `0` 補間遞增。
5. **跨頁共享轉場**：`#shared-continuum-beam` 與 `#orb-primary / #orb-secondary / #orb-center` 呼叫 `morphSharedBackdrop(slideIndex)`。
- **7+1 風格切換**：支援 `01 Apple Keynote`、`02 賽博龐克 HUD`、`03 瑞士國際主義`、`04 包浩斯幾何`、`05 復古雜誌／標楷人文`、`06 艾米手繪筆記`、`07 普普藝術`、`+1 學術 CLT 極簡`（BLUF、觀點句標題、單頁 `<= 50` 字）。

## 3. 機械門禁通過標準
- `check_quality_gate.py --mode udl` 回傳 `EXIT_CODE=0`（100% 台灣繁體中文，禁用詞數 = 0）。
