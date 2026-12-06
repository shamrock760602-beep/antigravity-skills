---
name: mei-otter-avatar-art
description: "海獺 Mei Q 版虛擬化身五大主題（海洋生物遨遊/星河海獺/鳥羽日常/博學書房/和風青海波）、五畫風與跨比例文件美化。當要求加入「海獺 Mei/メイ」、「海洋生物遨遊」、「星河海獺」或設計「Word(.docx)/PPTX(16:9,4:3)/PDF 邊框與提示框插圖」時觸發。"
---
# Mei Otter Avatar Art（五大主題 × 五大畫風 × 四比例整合系統）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求加入海獺 Mei 插圖、5 大主題視覺或 `.docx`/`.pptx`/`.pdf` 邊框與提示框時啟動；排程批次產出通過僅寫入 `.handoff_state.json`，連續 3 次失敗始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md`；生圖前讀 `./references/art-style-modules.md`，嵌入文件前讀 `./references/document-integration-snippets.md`。必備：主題（`ocean_voyage`/`starry_galaxy`/`toba_daily`/`academic_salon`/`sakura_wagashi`）、畫風與比例（`16:9`/`4:3`/`A4`/`1:1`）、載體（`.pptx`/`.docx`/`.pdf`/純插圖）；缺參即停機提單確認。
## 3. [Execution SOP] 標準執行程序
1. **鎖定 Mei 生物學與主題畫風**：
   - 100% 採用阿拉斯加海獺（`Enhydra lutris`）特徵：奶油銀白臉頰 `#F8F4EC`、可可深棕軀幹 `#6B4C3B`、黑色菱形鼻頭帶淡粉白小咬痕、仰漂姿態。
   - 依主題搭配 5 大畫風（`watercolor_storybook` / `flat_vector_kawaii` / `luminous_fantasy` / `ukiyo_woodblock` / `pastel_chalk_pop`）呼叫 `invoke_subagent`（`image-generator`）。
2. **生成 300 DPI 圖框與徽章資產**：執行 `python "C:\Users\User\.gemini\config\skills\mei-otter-avatar-art\scripts\generate_mei_borders.py" --theme <theme> --ratio <ratio> --out-dir "<out_dir>"`。
3. **跨比例文件與簡報整合**：於 Python 將 `scripts/` 加入 `sys.path` 匯入 `generate_mei_borders as mei`：
   - **PPTX (`16:9` / `4:3`)**：`mei.configure_mei_deck` ＋ `mei.apply_mei_slide_frame`（OpenXML 全幅保護遮罩）。
   - **Word (`.docx`)**：`mei.apply_mei_theme_border` ＋ `mei.add_mei_theme_callout`（左欄 `1.15"` 徽章、右欄 `5.35"` 內文、`w:cantSplit`）。
   - **PDF (`.pdf`)**：`@page` 嵌入對應比例之 Base64 邊框背景，存檔至工作區或 Artifact 目錄。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
1. 執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔案或說明檔>" --mode udl`（`EXIT_CODE=2` 自動退回修正）。
2. 輸出 `.handoff_state.json`，交由零歷史記憶 `skill-independent-auditor` 比對 `GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次迴圈）。
## 5. [Human Decision Payload] 人類決策交付物
- 提供 clickable `[檔案名稱](file:///...)` 連結、主題／比例／門禁摘要（≤ 3 點），以及加產其他比例或替換主題之確認選項。
