---
name: workflow-tw-sped-research
description: "台灣特殊教育學術研究與論文發表戰隊 (v3.0 精簡版)。支援文獻檢索與離線轉檔、質性編碼 (Track A)、單一受試者統計 (Track B)、三層研究員精讀 (Track C)、嚴格證據鎖定、五專家會診、助理教授寫作、台灣期刊 AI 政策檢核、紅字審稿、獨立門禁與評述簡報產出。當收到研究定題、論文 PDF 精讀綜述、訪談逐字稿分析、投稿撰寫或期刊審稿修訂任務時觸發。不適用於單一原子步驟（如純 PDF 轉檔、單篇精讀或純改稿，請直接呼叫對應單一 Skill）。"
---
# workflow-tw-sped-research (v3.0 精簡治理與證據優先版)

## 1. [Trigger & Input Contract] 觸發與資安紅線
- **觸發**：提供研究主題、文獻 PDF、逐字稿、SSD 數據或外審意見即啟動；排程（`Unattended Mode`）僅寫日誌，退件達上限始通報。
- **資料保護紅線**：未去識別之訪談稿、IEP 或學生個資嚴禁送入雲端模型與公開知識庫，須先於本機去識別化。
- **AI 政策強制檢核**：凡涉及台灣期刊投稿規範或 AI 使用揭露聲明時，**必須讀取並查詢 `./references/tw-journal-ai-policies.json`**（建議以 Python 依期刊名稱單筆查詢）。

## 2. [Execution SOP] 連續六步路由管線（Step 0 ～ Step 6）
```mermaid
flowchart LR
    In(["原始 PDF / 逐字稿 / 數據"]) --> S0["Step 0: taiwan-academic-pdf-retrieval -> local-pdf-to-markdown"]
    S0 --> S1{"Step 1: 軌道分診"}
    S1 -->|"Step 2A 質性"| TA["qualitative-data-analysis-tw"]
    S1 -->|"Step 2B SSD"| TB["單一受試者量化分析 (IOA/PND/Tau-U)"]
    S1 -->|"Step 2C 精讀"| TC["close-reading-edu-tw (mode: pipeline) -> BATTLEFIELD_CARD JSON"]
    TA & TB & TC --> S3["Step 3: academic-strict-grounding -> Evidence_Ledger.json"]
    S3 --> S4{"Step 4: 需五專家會診？"}
    S4 -->|"複雜討論"| Exp["get-more-perspectives"]
    S4 -->|"Fast-Track"| S5
    Exp --> S5["Step 5: match-my-writing-style"]
    S5 --> S6{"Step 6: 機械門禁 + tw-journal-ai-policies.json"}
    S6 -->|"FAIL 上限2次"| S5
    S6 -->|"PASS"| Audit["終審交付: taiwan-edu-journal-reviewer + skill-independent-auditor / 選用: academic-borderless-critique-deck"]
```

## 3. [Governance & Quality Gate] 品質門禁與交接契約
1. **Step 0–3（入庫與證據鎖定）**：`Step 2C` 須產出 `BATTLEFIELD_CARD` JSON 寫入 `ledger_tc.json["battlefield_cards[]"]`；必須先完成 `Step 3`（`Evidence_Ledger.json`），才可進入 `Step 4` 會診與 `Step 5` 寫作。
2. **Step 6（完整腳本路徑與局部修補）**：執行下列完整路徑指令（避免於外部研究資料夾找不到腳本），退回時僅針對標示段落局部修補（累計上限 `2` 次），逾限轉人工裁決：
   `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<目標檔>" --mode academic --require-ai-gate --handoff "<.handoff_state.json>" --report gate_report.json`
3. **終審與選用簡報分支**：由 `taiwan-edu-journal-reviewer` 與 `skill-independent-auditor` 核對後產出 `YYYY-MM-DD-內容修改摘要.<ext>`（嚴禁覆寫原檔）；若需產出研討會或評述簡報，選用呼叫 `academic-borderless-critique-deck`。
