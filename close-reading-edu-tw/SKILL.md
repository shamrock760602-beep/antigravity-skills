---
name: close-reading-edu-tw
description: "SSCI 期刊精讀、典範轉移譜系、IMRaD 文章猜測、樂詞網辨析、PDF 四色標註、引文核對與倒金字塔導讀(.pptx)。當要求「閱讀/精讀文獻期刊」、「典範轉移」、「IMRaD 文章猜測」、「中英對照翻譯」、「PDF 標註/引文核對」或「研討會/研究所導讀簡報」時觸發。"
---
# 國際期刊 IMRaD 精讀、典範轉移譜系與倒金字塔動態導讀系統

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求精讀期刊、典範轉移、IMRaD 文章猜測、中英精譯、PDF 標註／引文核對或產出 `.pptx` 導讀時啟動；排程（Unattended Mode）通過門禁與引文核對後僅寫入 `.handoff_state.json`，異常始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/imrad-intervention-and-rubric.md`；必備（1）目標論文、（2）產出目標、（3）目標受眾（師資生／碩博士生／研討會）。缺關鍵輸入時立即停機並提出單／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **六大精讀模組（細則依 `GOLD_STANDARD.md`）**：產出三代典範轉移譜系與 3–5 組 RQs（含台灣 Critical Case 與 10 句 BLUF）、樂詞網三維辨析表、IMRaD 四色雙軌（🟨`I`/🟦`L`/🟩`M`/🟥`R/D`）文章猜測、四色對照精譯表 ＋ 3 組「They Say / I Say」＋ Macro/Meso/Micro（`MR-L/M/H`）架構，以及 `(Author, Year, p. N)` 零捏造引文檢核。
2. **PDF 四色標註與引文核對（提供 PDF 時執行）**：
   - `uv run "C:\Users\User\.gemini\config\skills\close-reading-edu-tw\scripts\annotate_pdf.py" "<paper.pdf>" "<annotations.json>" "<output_annotated.pdf>"`（🟨 `claim`/🟩 `method`/🟦 `evidence`/🟥 `limit`）
   - `uv run "C:\Users\User\.gemini\config\skills\close-reading-edu-tw\scripts\verify_quotes.py" --offset <差值> "<paper.pdf>" "<card_or_bilingual.md>"`
3. **倒金字塔動態簡報（`.pptx`，選用）**：將 `C:\Users\User\.gemini\config\skills\close-reading-edu-tw\scripts` 加入 `sys.path` 匯入 `pptx_commercial_engine as eng`（預設 `academic_glass_light` 或 `cosmos_nebula`），套用漸進揭露動畫與三段式講稿，存檔並附 `[檔案名稱](file:///...)` 連結。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic` 及 `verify_quotes.py`；`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點摘要**、`gate_report.json` 與腳本驗證數據、`VERDICT: PASS ✅`，以及下一步拍板選項（匯出 `.pptx`／進行 PDF 標註／轉入論文撰寫）。
