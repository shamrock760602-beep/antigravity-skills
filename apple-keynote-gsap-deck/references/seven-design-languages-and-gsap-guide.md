# 7+1 種視覺設計語言 CSS Tokens 與分階段檢查指南

## 一、7 種設計語言 `[data-deck-style]` CSS Tokens（+1 為學術 CLT 極簡模式）

```css
/* 1. Apple Keynote 曜石毛玻璃 */
[data-deck-style="apple"] {
  --bg-stage: #000000; --surface-card: rgba(28, 28, 32, 0.72); --border-card: rgba(255, 255, 255, 0.12);
  --text-main: #f5f5f7; --text-muted: #86868b; --accent-primary: #2997ff; --accent-secondary: #bf5af2; --accent-gold: #ff9f0a;
  --card-radius: 20px; --card-shadow: 0 20px 50px rgba(0, 0, 0, 0.65); --font-heading: "Inter", "Noto Sans TC", sans-serif;
}
/* 2. 賽博龐克 HUD */
[data-deck-style="cyberpunk"] {
  --bg-stage: #030508; --surface-card: rgba(6, 18, 28, 0.82); --border-card: #00f3ff;
  --text-main: #e8fcff; --text-muted: #64b5f6; --accent-primary: #00f3ff; --accent-secondary: #ff5500;
  --card-radius: 2px; --card-shadow: 0 0 24px rgba(0, 243, 255, 0.22); --font-heading: "JetBrains Mono", "Noto Sans TC", monospace;
}
/* 3. 瑞士國際主義網格 (AERA/ECER 國際研討會首選) */
[data-deck-style="swiss"] {
  --bg-stage: #f4f0e6; --surface-card: #ffffff; --border-card: #0d0e11;
  --text-main: #0d0e11; --text-muted: #4a4b50; --accent-primary: #ff2a00; --accent-secondary: #0d0e11;
  --card-radius: 0px; --card-shadow: none; --font-heading: "Inter", "Helvetica Neue", "Noto Sans TC", sans-serif;
}
/* 4. 包浩斯幾何 */
[data-deck-style="bauhaus"] {
  --bg-stage: #f6f3ea; --surface-card: #ffffff; --border-card: #111111;
  --text-main: #111111; --text-muted: #3d405b; --accent-primary: #e63946; --accent-secondary: #ffb703; --accent-tertiary: #1d3557;
  --card-radius: 0px; --card-shadow: 6px 6px 0px #111111; --font-heading: "Noto Sans TC", sans-serif;
}
/* 5. 復古雜誌／標楷體人文書卷 */
[data-deck-style="biaokai-vintage"] {
  --bg-stage: #F8F5EE; --surface-card: #EFE9DC; --border-card: #8C7A6B;
  --text-main: #24211E; --text-muted: #5A534A; --accent-primary: #B83B2B; --accent-secondary: #2B6E62;
  --card-radius: 12px; --card-shadow: 0 6px 24px rgba(36, 33, 30, 0.07); --font-heading: "標楷體", "DFKai-SB", "BiauKai", "Playfair Display", serif;
}
/* 6. 艾米手繪筆記 (生活比喻破冰首選) */
[data-deck-style="sketch"] {
  --bg-stage: #fbf7ee; --surface-card: #ffffff; --border-card: #44403c;
  --text-main: #292524; --text-muted: #57534e; --accent-primary: #f59e0b; --accent-secondary: #38bdf8;
  --card-radius: 255px 15px 225px 15px / 15px 225px 15px 255px; --card-shadow: 4px 5px 0px rgba(41, 37, 36, 0.85);
  --font-heading: "Gaegu", "Caveat", "Noto Sans TC", cursive;
}
/* 7. 普普藝術 */
[data-deck-style="pop-art"] {
  --bg-stage: #ffbe0b; --surface-card: #ffffff; --border-card: #000000;
  --text-main: #000000; --text-muted: #222222; --accent-primary: #ff006e; --accent-secondary: #3a86ff;
  --card-radius: 14px; --card-shadow: 7px 7px 0px #000000; --font-heading: "Noto Sans TC", sans-serif;
}
```

## 二、分階段編排與交付自我檢查清單
1. **分階段時間軸切分**：`Phase 1 (骨架與遮罩揭示)` ➔ `Phase 2 (核心組件展開與矩陣點亮)` ➔ `Phase 3 (數據跳動與標題定格 + Idle 呼吸微動態)`。
2. **自我檢查清單**：
   - 畫布維持嚴格 `16:9`（`1920x1080` 座標系），無切邊或水平捲軸。
   - SVG 描邊（`stroke-dasharray`/`stroke-dashoffset`）依區間 Stagger 交錯觸發，勿全數同時出現。
   - 全面採用非線性物理緩動（`easeOutBack`、`easeInOutCubic`、`power4.out`、`expo.out`），禁用呆板 `linear` 位移。
