---
name: workflow-tw-sped-research
description: 台灣特殊教育學術研究、質性分析與期刊論文寫作標準團隊流程（整合 Paper Finder、Dataset Curator、Citation Checker 與獨立黑臉審稿迴圈）。
---
# 台灣特教學術研究與期刊發表團隊流程（Level 5）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：提供研究主題、文獻 PDF 或訪談音檔即啟動；`Unattended Mode` 定時巡檢草稿與文獻連結，正常僅寫日誌，退件逾 3 次才通報。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：須具研究主題／文獻與目標期刊（缺漏即停機確認）；開工 100% 讀取 `./references/GOLD_STANDARD.md`（拿上一章當底稿次數 = 0），工具路徑見 `./references/scientific-tools.md`。
## 3. [Execution SOP] 標準執行程序
```mermaid
graph TD
    Start([主題 / 文獻 / 音檔]) -->|補全文| S0[paper-finder] --> S1C
    Start -->|音檔| S1A[taiwan-audio-transcriber] --> S1B[qualitative-data-analysis-tw]
    Start -->|文獻| S1C[close-reading-edu-tw]
    Start -->|多篇數據| S1D[dataset-curator]
    S1B & S1C & S1D --> S2[get-more-perspectives] --> S3[academic-strict-grounding] --> S4[tw-sped-academic-writer]
    S4 --> Gate{check_quality_gate.py --mode academic}
    Gate -->|EXIT_CODE=2| S4
    Gate -->|EXIT_CODE=0| Audit[citation-checker + taiwan-edu-journal-reviewer]
    Audit -->|FAIL 上限3次| S4
    Audit -->|PASS| End([輸出定稿])
```
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- **機械門禁**：執行 `check_quality_gate.py --mode academic`（每段 ≥ 200 字、台灣用語 100%、AI 套話 = 0），輸出 `gate_report.json`。
- **雙樞驗收**：輸出 `.handoff_state.json`，由零歷史 `citation-checker` 與 `taiwan-edu-journal-reviewer` 對照 `GOLD_STANDARD.md` 複審（上限 3 次）。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點）、`gate_report.json` 與引用查核數據、`VERDICT: PASS ✅` 結論及匯出 Word／投稿選項。
