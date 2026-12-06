---
name: taiwan-audio-transcriber
description: "台灣錄音轉錄與多情境分析：台語/中英 ASR 校正、符號化時間軸逐字稿與 SDT-17/CLT/EF/WCC/ToM/MR-L-M-H 編碼。當上傳音檔/影片/ASR 草稿或要求「逐字稿生成」、「錄音轉錄」、「語音分析」、「台語校正」時觸發。"
---
# Taiwan Audio Transcriber (台灣語境錄音轉錄與多模組質性編碼系統)

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：上傳音檔／影片／ASR 草稿或要求逐字稿生成、錄音轉錄、語音分析、台語校正時啟動；排程（Unattended Mode）通過門禁後僅寫入 `.handoff_state.json`，異常或 3 次退回失敗始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md`、`./references/taiwan-transcription-rules.md` 與 `./references/analysis-modules.md`（音／影檔直以 `read_file` 解析）；必備（1）音／影／草稿、（2）情境（A 教學／B 演講口試／C 諮商親師／D 質性訪談／E 會議）、（3）參與者與訪次代號。缺關鍵輸入時立即停機確認。

## 3. [Execution SOP] 標準執行程序
1. **台灣語境精準還原**：100% 採用台灣詞彙（資訊／影片／品質／回饋、統測、學習歷程檔案、鑑輔會、分散式資源班、官將首），保留台語漢字與次文化原音並首見註解，同步校正中英 ASR 諧音（`聚癌`➔`GenAI`、`QueerGBT`➔`ChatGPT`、`notebook LN`➔`NotebookLM`、`SISD`➔`SRSD`）。
2. **四部分產出架構**：(1) **BLUF 與情境定錨**（3–5 點摘要、元數據、行動清單）；(2) **五大情境差異化分析**（A 教學 ABA+CLT/EF/WCC/ToM、B 演講 Q&A、C 諮商親師、D 訪談 `SDT-17`+`MR-L/M/H`+反身性、E 會議量化表）；(3) **符號化時間軸逐字稿**（`[參與者代號-訪次-MM:SS]`、`## 第X段`、`**粗體加重**`、`**【動作/停頓】**`、`[???]`，直接對接 `qualitative-data-analysis-tw`）；(4) **助理教授批判檢視與 APA 7th**，以 `write_file` 存檔並附 `[檔案名稱](file:///...)` 連結。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic`；`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點摘要（含總時長與模組歸類）**、`gate_report.json` 通過數據、`VERDICT: PASS ✅`，以及下一步選項（送入 `qualitative-data-analysis-tw` 進行 CAQDAS 編碼／補充時間段重新校正）。
