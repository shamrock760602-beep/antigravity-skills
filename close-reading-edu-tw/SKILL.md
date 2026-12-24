---
name: close-reading-edu-tw
description: "SSCI 期刊三層研究員精讀（L1字面防裝懂／L2段落與圖表戰術T1-T5／L3戰場定位BATTLEFIELD_CARD）、IMRaD 雙軌猜測、樂詞網辨析、PDF 四色標註、引文核對與倒金字塔導讀(.pptx)。當要求「閱讀/精讀文獻期刊」、「三層精讀/拆解段落戰術」、「典範轉移」、「IMRaD 文章猜測」、「中英對照翻譯」、「PDF 標註/引文核對」或「研討會/研究所導讀簡報」時觸發。不適用於純離線 PDF 轉檔（改用 local-pdf-to-markdown）或紅字投稿審稿（改用 taiwan-edu-journal-reviewer）。"
---
# 國際期刊三層研究員精讀、戰術解剖與動態導讀系統

## 1. [Input Contract & Execution Modes] 執行模式與漸進載入
- **雙執行模式與逃生門（防 Track C 死鎖）**：
  - `mode: study`（單篇預設）：產出 **L1 結構化筆記後暫停輸出 L2／L3**，請使用者以自己的 3 句話（RQ／方法流程／主要發現）回覆驗證，通過或糾偏後再展開 L2／L3；若使用者回覆 `skip` 或於指令附帶 `--no-gate`，立即略過關卡並放行輸出 L2／L3。
  - `mode: pipeline`（批次／`workflow-tw-sped-research` Track C／排程）：跳過互動阻斷，一次產出 L1–L3 完整精讀報告與 `BATTLEFIELD_CARD` JSON。
- **漸進式載入**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/imrad-intervention-and-rubric.md`；進入 L2 時按需讀取 `./references/tactical-blueprint-protocol.md`。

## 2. [Execution SOP] 三層精讀與輔助腳本
1. **Layer 1（字面與證據錨定）**：產出 RQs＋台灣 Critical Case＋10 句 BLUF、樂詞網三維辨析、IMRaD 四色雙軌猜測與三欄精譯對照；`mode: study`（未指定 `--no-gate`）於此暫停執行 3 句驗證關卡。
2. **Layer 2（邏輯骨架與審稿防禦戰術）**：讀取 `./references/tactical-blueprint-protocol.md`，精選 3–5 個高槓桿佈局節點，依 `T1–T5`、中英文語種分流與「第 5 欄 `[Slot]` 嚴禁雙引號」防誤報規則產出戰術解剖表。
3. **Layer 3（學術戰場定位卡）**：輸出固定 `BATTLEFIELD_CARD` **JSON** 區塊（鍵名 1:1 對齊 `ledger_tc.json["battlefield_cards[]"]`）。
4. **PDF 四色標註與引文核對（提供 PDF 時選用）**：
   - `python "C:\Users\User\.gemini\config\skills\close-reading-edu-tw\scripts\annotate_pdf.py" "<paper.pdf>" "<annotations.json>" "<output_annotated.pdf>"`（🟨 `claim`/🟩 `method`/🟦 `evidence`/🟥 `limit`）
   - 英文 PDF 執行：`python "C:\Users\User\.gemini\config\skills\close-reading-edu-tw\scripts\verify_quotes.py" --offset <差值> "<paper.pdf>" "<card_or_bilingual.md>"`（中文 PDF 標註 `zh-TW_paper: skip_english_verify_quotes`）。
5. **倒金字塔動態簡報（`.pptx`，選用）**：將 `C:\Users\User\.gemini\config\skills\close-reading-edu-tw\scripts` 加入 `sys.path` 匯入 `pptx_commercial_engine as eng`（`academic_glass_light` 或 `cosmos_nebula`），套用漸進揭露動畫與三段式講稿，存檔並附 `[檔案名稱](file:///...)` 連結。
