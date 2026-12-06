# GOLD_STANDARD: 海獺 Mei Q 版虛擬化身與跨比例文件美化系統

## 1. 角色生物學與視覺錨點（100% 鎖定）
- **物種與原型**：日本三重縣鳥羽水族館阿拉斯加海獺「Mei（メイ，`Enhydra lutris`）」，具備蓬鬆奶油銀白臉頰（`#F8F4EC`）、溫暖可可深棕軀幹（`#6B4C3B`）、**黑色菱形鼻頭帶淡粉白小咬痕**與仰漂姿態（河水獺特徵出現數 = 0）。
- **五大主題色票鎖定**：`ocean_voyage`（`#0A5C75` / `#F28482` / `#F4FBFD`）、`starry_galaxy`（`#14183E` / `#F7C873` / `#7B5EA7`）、`toba_daily`（`#1B4965` / `#E07A5F` / `#FAF6F0`）、`academic_salon`（`#1F3A3D` / `#D49A45` / `#FBF8F1`）、`sakura_wagashi`（`#283845` / `#D86C70` / `#FCF9F5`）。
- **五大美術風格**：`watercolor_storybook`、`flat_vector_kawaii`、`luminous_fantasy`、`ukiyo_woodblock`、`pastel_chalk_pop`。

## 2. 跨比例文件與簡報自動化規範
- **300 DPI 圖框資產**：執行 `generate_mei_borders.py` 產出對應 `--theme` 與 `--ratio`（`16:9` / `4:3` / `A4` / `1:1`）PNG 資產。
- **PowerPoint (`16:9` / `4:3`)**：透過 `configure_mei_deck` 與 `apply_mei_slide_frame` 植入 OpenXML 全幅保護遮罩。
- **Word (`.docx`)**：透過 `apply_mei_theme_border` 與 `add_mei_theme_callout` 建立提示框（左欄 `1.15"` 徽章、右欄 `5.35"` 內文，設定 `w:cantSplit`）。
- **PDF (`.pdf`)**：於 `@page` 嵌入對應比例（`A4`、`338.67mm 190.5mm` 16:9 或 `254mm 190.5mm` 4:3）之 Base64 邊框背景。

## 3. 機械門禁通過標準
- `generate_mei_borders.py` 成功產出指定 PNG 資產（`EXIT_CODE=0`）；文字／文件產出通過 `check_quality_gate.py --mode udl`（`EXIT_CODE=0`）。
