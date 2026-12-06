---
name: udl-visual-learning-support
description: "高中特需/雙殊(2E)教材引擎：Pillow 毛玻璃/HUD(.pptx)、OpenXML 漸進動畫、心理位移反差與三幕劇學習單(.docx)。當要求建立「商用級動態視覺教學簡報(.pptx)」、「特務 HUD/學術毛玻璃簡報」、「OpenXML 漸進揭露動畫」、「心理位移反差教材」或「三幕劇選牌學習單(.docx)」時觸發。"
---
# 108 特需 × UDL × 商用級動態視覺簡報與教材引擎

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：產製商用級動態視覺簡報（`.pptx`）、心理位移反差教材或三幕劇學習單（`.docx`）時啟動；排程（Unattended Mode）通過門禁僅寫入 `.handoff_state.json`，連續 3 次退回仍 `FAIL` 始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/visual-art-and-udl-matrix.md`；必備（1）教材主題與對象（普高／技高特教或 2E 生）、（2）視覺風格（`tactical_hud_dark`／`ocean_breeze`／`academic_glass_light`／`cosmos_nebula`）、（3）格式需求（`.pptx`／`.docx`／全套）。缺關鍵參數時立即停機確認。

## 3. [Execution SOP] 標準執行程序
1. **心理位移與三幕劇設計**：建立第三人稱平行宇宙反差（❌直覺爽快 ➔ 💥3 天後崩潰 vs. ✅策略覺察 ➔ 🌟掌控權），設計「A/B 選項＋盲點＋反問」AI 思維鏡像教練由學生挑錯，串接 `第一幕（🔍訊號覺察） ➔ 第二幕（🃏策略選牌） ➔ 第三幕（📊後果與原理）`。
2. **簡報與學習單程式化產製**：將 `C:\Users\User\.gemini\config\skills\udl-visual-learning-support\scripts` 加入 `sys.path` 匯入 `pptx_commercial_engine as eng`，呼叫 `render_glassmorphism_slide_backdrop`、`set_slide_backdrop`（300 DPI，客製母圖以 `image-generator` 上限 3–4 張）、`inject_slide_transition`、`inject_progressive_disclosure`（先 ❌ 後 ✅）、`style_run`、`style_paragraph` 與 `apply_shape_depth`（`Inter`+`Liberation Mono`+`Noto Sans CJK TC`，行距 `1.42`，負空間 `>= 35%`）。
3. **產出與存檔**：輸出 IEP 藍圖與三階層尺規表、Mermaid 決策圖、反差講義與 AI 腳本、`.docx` 學習單 ＋ `.pptx` 簡報至工作區或 Artifact 目錄。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\udl-visual-learning-support\scripts\pptx_commercial_engine.py" --self-test` 與 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<文字講義路徑>" --mode udl`（任一 `EXIT_CODE=2` 自動退回修正）。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 `.pptx` / `.docx` / 講義 clickable `[檔案名稱](file:///...)` 連結、自測與門禁數據，以及視覺微調或課堂試教確認選項。
