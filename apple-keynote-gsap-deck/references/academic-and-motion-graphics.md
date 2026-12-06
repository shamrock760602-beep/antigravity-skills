# 國際研討會學術簡報、Marp 與純代碼 Motion Graphics 動畫規範

整合國際研討會（AERA / ECER / EARLI / ICSEI）演講架構（BLUF 結論先行、CLT 認知降載、Marp）、三大理論動態圖形轉化，以及純代碼 SVG 極坐標齒輪與 Canvas 60FPS 賽博機械花卉（`../examples/cyber_lotus.html`、`../examples/OPEN01.html`）規格。

---

## 壹、 倒金字塔簡報架構（BLUF）與 CLT 認知負荷準則

1. **雙軌發表骨架（`[結論先行 BLUF (10%)] ➔ [核心機制與質性證據 (65%)] ➔ [理論對話與反身性反思 (25%)]`）**：
   - **結論先行（60–90 秒）**：直擊核心主張與本體論翻轉。
   - **核心機制與證據**：1 頁交代取樣、田野時空邊界、反身性與信實度；採兩層主題架構展示微命題、深厚描述與**反面例證（Negative Cases）**。
   - **理論對話與田野微觀政治**：對話 Bourdieu / Foucault / SDT / CLT / Neurodiversity，追問雙重角色權力不對等與演算法規訓風險，揭示 Limitations 與思辨提問。
2. **CLT 視覺降載鐵則（最小化外在負荷、最大化生發負荷）**：
   - **觀點句標題（Assertion-Evidence）**：禁「質性訪談結果分析」，改為「【發現】AI 轉錄有效卸載低階書寫負擔，但高階後設認知需透過師生協商誘發」。
   - **文字極簡與 Mayer 原則**：每頁 1 核心觀念、文字 ≤ 30–50 字；所有動態效果僅用於**視線引導（Signaling）**與**分步揭示（Segmenting）**。
3. **「生活比喻 ➔ 理論延伸 ➔ 主題扣回」動態圖形轉化庫**：
   - *Bourdieu 文化資本與慣習*：手搖飲點餐默會流暢 vs. 焦慮 ➔ Phase 1 (`0–3s`) 場域座標網格 ➔ Phase 2 (`3–7s`) 流線與折線軌跡 ➔ Phase 3 (`7–10s`) 文化資本權重標籤。
   - *自閉症 WCC*：葉脈微距 vs. 森林全景 ➔ Phase 1 (`0–4s`) `stroke-dasharray` 描繪葉脈 ➔ Phase 2 (`4–8s`) `easeInOutCubic` 展開森林拓撲 ➔ Phase 3 (`8–10s`) 標註統合鷹架。
   - *EF 工作記憶 vs. 認知卸載*：RAM 256MB 當機 vs. 便條紙 ➔ 極坐標 `createGearPath` 行星齒輪從高負載紅光卡頓切換至 VF-AI 三層差速運轉（`easeOutBack`）。
4. **標準交付套件**：（1）倒金字塔論證與時間軸節奏表、（2）Marp Markdown 簡報碼、（3）GSAP × Motion Graphics 單一 HTML（16:9 + Scrubber + 離線 Fallback）、（4）逐頁講稿（含拋磚點／反身性追問）、（5）3 題口委 Q&A 攻防備忘錄。

---

## 貳、 賽博龐克純代碼 Motion Graphics 規範（零外部圖檔、16:9 舞台）

### 1. 模組 A：10 秒 SVG 賽博機械蓮花 (`cyber_lotus.html`)
- **色票**：極黑底 `#030508` ＋ 電光青 `#00f3ff` 主結構 ＋ 螢光橙 `#ff5500`/`#ff8800` 電路導管；雙層 `<feGaussianBlur>`（`stdDeviation="8"` + `"24"`）發光濾鏡。
- **三階段時序**：
  - **Phase 1 (`0.0s–4.0s`) 向量描邊 (`stroke-dashoffset`)**：`0–2.0s` 410px 刻度環與十字導線 ➔ `0.2–2.4s` 底座與能量管線 ➔ `0.8–3.3s` 中央齒輪 ➔ `1.0–3.9s` 內/中/外花瓣交錯描繪 ➔ `2.2–3.8s` 節點鉚釘與半透明裝甲面。
  - **Phase 2 (`4.0s–8.0s`) 機械綻放 (`easeOutBack`)**：外瓣 `4.0–6.8s` ($\pm 78^\circ$)、中瓣 `4.35–7.2s` ($\pm 64^\circ$)、內瓣 `4.7–7.6s` ($\pm 48^\circ$ + Y 下沉)；主齒輪 $34^\circ/\text{s}$、內棘輪 $-58^\circ/\text{s}$、行星架 $22^\circ/\text{s}$、3 顆小行星輪 $-110^\circ/\text{s}$ ＋ 六芒能量場與兩道 Bloom Waves。
  - **Phase 3 (`8.0s–10.0s`) 標題浮入與呼吸微動態**：標題由 `Y + 42px` 滑入（`easeOutCubic`），結束後維持 $\pm 1.2^\circ$ 正弦呼吸。

### 2. 模組 B：30 秒 60FPS Canvas 四幕 Match-Cut 展演 (`OPEN01.html`)
- **Ch1 (`0–8s`) 包浩斯幾何 × 瑞士漢字排版**：網格展開 ➔ 朱紅斜切塊與三原色圓盤 ➔ 巨型動能漢字與跑馬燈 ➔ 機械之眼瞳孔擴張為黑洞 Match-Cut。
- **Ch2 (`8–16s`) 賽博全息 × 3D 二十面體**：極坐標星圖 ＋ 4 層刻度環 ＋ `rotate3D` 二十面體透視投影 ＋ 頻譜與雷達面板。
- **Ch3 (`16–24s`) 流體有機變形**：正弦諧波 Metaball Fluid Blob 與星海軌跡。
- **Ch4 (`24–30s`) 多維超聚合**：前三章元素向中心聚合爆發主標，內建 Web Audio API 環境合成音軌與 `tabular-nums` HUD Scrubber。

### 3. 必備數學函數庫（極坐標齒輪 ＆ 物理緩動）
```javascript
function createGearPath(outerR, innerR, teeth) {
  let d = ""; const step = (Math.PI * 2) / teeth;
  for (let i = 0; i < teeth; i++) {
    const a0 = i * step, a1 = a0 + step * 0.18, a2 = a0 + step * 0.32, a3 = a0 + step * 0.68, a4 = a0 + step * 0.82;
    const p = (r, a) => `${(r * Math.cos(a)).toFixed(2)},${(r * Math.sin(a)).toFixed(2)}`;
    d += (i === 0 ? `M ${p(innerR, a0)} ` : `L ${p(innerR, a0)} `) + `L ${p(innerR, a1)} L ${p(outerR, a2)} L ${p(outerR, a3)} L ${p(innerR, a4)} `;
  }
  return d + "Z";
}
const clamp = (v, min = 0, max = 1) => Math.max(min, Math.min(max, v));
const lerp = (a, b, t) => a + (b - a) * t;
const norm = (t, start, end) => clamp((t - start) / (end - start), 0, 1);
const easeOutCubic = (x) => 1 - Math.pow(1 - x, 3);
const easeInOutCubic = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeOutExpo = (x) => (x === 1 ? 1 : 1 - Math.pow(2, -10 * x));
const easeOutBack = (x) => { const c1 = 1.45, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
```
