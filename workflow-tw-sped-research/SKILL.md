---
name: workflow-tw-sped-research
description: 台灣特殊教育學術研究與論文發表戰隊 (v2.0)。支援質性田野 (Track A)、單一受試者與教學介入 (Track B)、文獻精讀譜系 (Track C) 與混合研究之條件式路由。
---
# workflow-tw-sped-research (v2.0 條件式路由與證據優先架構)

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：提供研究主題、論文 PDF、訪談音檔或單一受試者介入數據即啟動；`Unattended Mode` 定時巡檢草稿與文獻連結，正常僅寫日誌，退件逾 2 次才通報。

## 2. [Input Contract & Governance] 輸入契約與 Level 5 憲法
1. **漸進式載入 (Progressive Disclosure)**：啟動時僅根據輸入特徵進行分診，**僅載入對應軌道之 `references/*.md`**，嚴禁一次載入所有理論框架；開工 100% 讀取 `./references/GOLD_STANDARD.md`（工具路徑見 `./references/scientific-tools.md`）。
2. **證據鎖定優先於專家會診 (Grounding-Before-Perspectives)**：必須先執行 `academic-strict-grounding` 鎖定 `Evidence_Ledger.json`，才可進入 `get-more-perspectives`（若為單純摘要或工具描述則走 Fast-Track 跳過會診）。
3. **外科手術局部修補 (Surgical Diff Patch)**：門禁 (`check_quality_gate.py`) 或審稿退回時，僅針對 `gate_report.json` 中標示之 `paragraph_id` (如 `P004`) 局部替換，嚴禁整篇重寫（上限 2 次，未過則觸發 `ESCALATION_TO_HUMAN`）。
4. **交付版控契約**：定稿統一以 `YYYY-MM-DD-內容修改摘要.<ext>` 存檔（禁止覆寫原檔），並確保**全文總字數 `>= 200` 字**（主體論述段落平均建議 `>= 180` 字，不強制單段字數以防灌水）、台灣學術用語 100%、捏造率 0%。

## 3. [Execution SOP] 條件式路由架構圖
```mermaid
flowchart TD
    Input(["原始輸入: 錄音 / PDF / 介入數據"]) --> Ingest["Step 0: 前處理 (taiwan-audio-transcriber / local-pdf-to-markdown / paper-finder)"]
    W2_Bridge(["🔗 戰隊2橋接: workflow-sped-udl-material"]) -.-> TrackB
    Ingest --> Triage{"Step 1: Method_Router 分診\n(讀取 references/routing-matrix.md)"}

    Triage -->|"訪談 / 觀察逐字稿"| TrackA["Track A: 質性研究 (qualitative-data-analysis-tw)\n預設基礎 TA；按需掛載 --lens (Gioia/張芬芬/潘淑滿/SDT)"]
    Triage -->|"基線-處理-維持 / 介入數據"| TrackB["Track B: 單一受試者與教學介入 (SSD)\n(讀取 references/track-b-single-subject-sped.md)"]
    Triage -->|"純 PDF 群 / 政策文獻"| TrackC["Track C: 精讀與典範譜系 (close-reading-edu-tw)"]

    TrackA & TrackB & TrackC --> Ground["Step 3: 證據錨點鎖定 (academic-strict-grounding)\n產出 Evidence_Ledger.json"]
    Ground --> Persp{"Step 4: 需五專家會診？"}
    Persp -->|"複雜討論 / 跨理論對話"| S2["get-more-perspectives (受限於 Evidence_Ledger)"]
    Persp -->|"Fast-Track (摘要/工具描述)"| Writer
    S2 --> Writer["Step 5: 台灣特教學術寫作 (tw-sped-academic-writer)"]

    Writer --> Gate{"Step 6: check_quality_gate.py\n(--mode academic --report gate_report.json)"}
    Gate -->|"EXIT_CODE=2"| Patch["🩹 Surgical Patch (依 paragraph_id 局部修補，上限2次)"]
    Patch --> Gate
    Gate -->|"EXIT_CODE=0"| Audit["Step 7: 雙樞獨立審稿 (citation-checker + taiwan-edu-journal-reviewer)"]
    Audit -->|"FAIL 上限2次"| Patch
    Audit -->|"VERDICT: PASS"| Export(["定稿交付: YYYY-MM-DD-內容修改摘要.docx"])
```

## 4. [On-Demand References] 按需載入參考檔清單
- **分診與 `--lens` 掛載細則**：執行 Step 1 時，請先讀取 `references/routing-matrix.md`。
- **Track B 單一受試者規範**：當路由進入 Track B（或 Mixed Methods）時，請讀取 `references/track-b-single-subject-sped.md`（含 IOA、介入忠實度、階段內／間視覺分析表、PND/Tau-U、社會效度）。
