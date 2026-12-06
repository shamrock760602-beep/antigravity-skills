# 四大美術效果與視覺管線差異化路由規範 (Art & Visual Effect Differentiation Matrix)

本手冊統一規範簡報（`.pptx`）、講義／報告（`.docx` / `.pdf`）與無障礙網頁（`.html`）之美術視覺分流，確保不同教學與學術情境具備鮮明且不重複的視覺語言，並消除 API 429 中斷與排版衝突。

---

## 一、 跨情境美術預設與視覺風格總表

| 視覺模組代號 | 適用技能與情境 | 底色與核心色票 | 美術效果與渲染管線差異 | 字型與排版節奏 |
| :--- | :--- | :--- | :--- | :--- |
| **`tactical_hud_dark`**<br>*(特務深色毛玻璃 HUD)* | `udl-visual-learning-support`<br>高中特需領域／雙殊生認知衝突、科學特務三幕劇教材 | 底色 `#0B1120`<br>主光 `#0EA5E9`<br>次光 `#8B5CF6`<br>強調 `#F59E0B` | • Pillow 300 DPI 雙色流體光暈 ＋ 24 等分戰術座標格線與四角瞄準框<br>• 半透明毛玻璃卡片（Alpha 22）＋ 全幅保護遮罩<br>• OpenXML `<p:timing>` 點擊漸進揭露（先揭露 ❌ 踩雷結局，再揭露 ✅ 策略結局） | 主標 `Inter` Bold + `Noto Sans CJK TC`<br>代號 `Liberation Mono` (`spc="180"`)<br>行距 `1.42`、負空間 $\ge 35\%$ |
| **`academic_glass_light`**<br>*(學術淺色暖白毛玻璃)* | `close-reading-edu-tw`<br>國際研討會（AERA/CEC）、大學與研究所 IMRaD 導讀 | 底色 `#F8FAFC`<br>主色 `#1E3A8A`<br>次色 `#0D9488`<br>強調 `#D97706` | • 暖白高雅底色 ＋ 低飽和靛青／琥珀柔光暈<br>• 高清白霧毛玻璃卡片（Alpha 195）＋ 頂部重點色帶<br>• 倒金字塔三段式漸進揭露（🔺結論標題 ➔ 🔸視覺圖表證據 ➔ 🔹生活舉例與方法邊界） | 主標 `Inter` Bold + `Noto Sans CJK TC`<br>引言 `DejaVu Serif` + `Noto Serif CJK TC`<br>行距 `1.42` |
| **`cosmos_nebula`**<br>*(星河極光深邃毛玻璃)* | `close-reading-edu-tw` / `mei-otter-avatar-art`<br>理論建構、典範轉移譜系 | 底色 `#14183E`<br>主光 `#7B5EA7`<br>強調 `#F7C873` | • 午夜星雲深藍底 ＋ 香檳金與星雲紫極光暈染<br>• 可結合 `luminous_fantasy` 奇幻生物發光插圖 | 主標香檳金 `#F7C873`<br>內文星霧白 `#F6F4FB`<br>對比度 WCAG $\ge 4.5:1$ |
| **`mei_5_styles`**<br>*(鳥羽海獺 Mei 五畫風)* | `mei-otter-avatar-art`<br>跨比例（16:9, 4:3, A4, 1:1）圖框、徽章與插圖 | 依五大主題切換（海洋/星河/鳥羽日常/書房/和風） | • `watercolor_storybook`：日系透明水彩繪本手抄紙肌理<br>• `flat_vector_kawaii`：扁平向量貼圖（適合 `.docx` 提示框徽章）<br>• `luminous_fantasy`：星彩發光厚塗<br>• `ukiyo_woodblock`：浮世繪青海波和紙金箔<br>• `pastel_chalk_pop`：低刺激粉彩蠟筆（適合特教學習單） | 16:9 三欄寬 `3.6"`<br>4:3 三欄寬 `2.7"`<br>Word 提示框左欄 `1.15"` 放圓形徽章 |
| **`neurodiverse_3_tiers`**<br>*(神經多樣性三層級 UI)* | `neurodiverse-ui-generator`<br>特教 IEP 與 UDL/SDT 互動網頁系統 | `warm_glow` 暖陽<br>`symbiotic_sprout` 嫩芽<br>`guiding_star` 星辰 | • `tier-general`：`15.5px` 雙欄全展開<br>• `tier-mild`：`18.5px+`、`68ch` 行寬、`.mild-highlight` 語意黃底、`#readingRuler` 閱讀尺規<br>• `tier-severe`：`23px+`、`74px` 巨型按鈕、單步圖卡精靈 ＋ `zh-TW` TTS 語音朗讀 | 無阻斷式彈窗（禁用 `alert/confirm`）<br>左側 `<aside>` 導覽列 ＋ `#modeVisualDiffBanner` |
