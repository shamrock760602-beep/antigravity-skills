# GOLD_STANDARD: UDL 商用級動態視覺簡報與三幕劇學習單

## 1. 四大標準產出必備清單
1. **108 課綱特需領域 × IEP 藍圖與三階層評量尺規表**：明確對齊學習表現／內容指標與 IEP 個別化調整。
2. **Mermaid 決策架構圖**：完整呈現三幕劇（訊號覺察 ➔ 策略選牌 ➔ 後果回饋）與心理位移對決路徑。
3. **心理位移反差講義與 AI 思維鏡像腳本**：包含第三人稱平行宇宙對決（❌直覺爽快 ➔ 💥3 天後崩潰 vs. ✅策略覺察 ➔ 🌟掌控權），以及學生擔任「總教練／主審」對 AI 分級鷹架反向挑錯的對話檢核。
4. **三幕劇學習單（`.docx`）＋ 動態視覺簡報（`.pptx`）**：實體檔案存於工作區或 Artifact 目錄並可開啟驗證。

## 2. 視覺工程與 OpenXML 量化紅線
- **四大視覺預設擇一鎖定**：`tactical_hud_dark`（`#0B1120`）、`ocean_breeze`（`#F4FBFD`）、`academic_glass_light`（`#F8FAFC`）或 `cosmos_nebula`（`#14183E`）。
- **字型與留白規格**：透過 `pptx_commercial_engine` 綁定 `Inter` + `Liberation Mono` + `Noto Sans CJK TC`，內文行距 `1.42`，每頁負空間 `>= 35%`。
- **漸進動畫與母圖配額**：每頁對決或概念卡片須套用 `inject_slide_transition` 與 `inject_progressive_disclosure`（先 ❌ 再 ✅）；客製 `image-generator` 母圖總數上限 3–4 張。
- **語文與自我測試**：`pptx_commercial_engine.py --self-test` 須回傳 `EXIT_CODE=0`；100% 台灣繁體中文（zh-TW），禁用詞數 = 0。
