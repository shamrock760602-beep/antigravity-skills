---
name: schema-mapping
description: "Analyzes, maps, and documents schema transformations between source and target databases/data warehouses. Produces a high-fidelity Mapping Manifesto for multi-table ETL/ELT pipelines before writing transformation code."
---
# 語意化 Schema 對應規劃（Level 5 Mapping Manifesto）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：建立多資料表 ETL/ELT 管線前分析來源與目標 Schema 並產出 Mapping Manifesto 時觸發；排程巡檢若全部欄位具已驗證來源且 0 個 `NOT NULL` 缺口，僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 或偵測到缺漏必填欄位始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 與 `./references/mapping-manifesto-template.md`。必備輸入：`SOURCE_SCHEMAS`、`TARGET_SCHEMAS`、`BUSINESS_CONTEXT`、`TARGET_PLATFORM`（BigQuery / Snowflake / Postgres / Spark / Beam）；選填：`KNOWLEDGE_GRAPH`；缺參立即停止提單確認。
## 3. [Execution SOP] 標準執行程序（逐表循序執行）
對每一張目標資料表依序完成步驟 1–6 後再處理下一張（嚴格逐表對應，維持 100% 真實欄位驗證）：
1. **語意與術語轉譯**：消歧同義詞（`client_id` ↔ `customer_num`）、對齊 ISO／UUID 標準並驗證商業用途。
2. **確立主表（Anchor Table）**：識別主要來源 Anchor Table 與維度查找表，優先採用結構化欄位取代泛型 EAV 鍵值表。
3. **主動抽樣驗證**：遇型別／格式模糊時，以 `SELECT ... LIMIT 10` 或 `COUNT(DISTINCT ...)` 抽樣驗證（或請使用者執行）。
4. **欄位級缺口與潔淨度分析**：將每個目標欄位分類為 `Direct`、`Derived`、`Joined`、`Aggregated` 或 `Gap`；`NOT NULL` / `REQUIRED` 缺口一律推導、生成唯一鍵或填入合法有效預設值（如 `'UNKNOWN'`/`0`），並套用統一潔淨規則（正規化空值字串、去空白、大小寫一致、ISO-8601 時序驗證 `start_time <= end_time` 與型別轉型防護）。
5. **關聯與 Join 規模規劃**：標註 Join Keys、規模（Large-to-Large vs. Large-to-Small Broadcast）、多對多重複風險、型別差異及 `KNOWLEDGE_GRAPH` 邊界驗證。
6. **產出 Manifesto 並待核准**：依 `./references/mapping-manifesto-template.md` 輸出，取得使用者核准後方可進入 ETL 程式碼撰寫。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或提交 Manifesto 前，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<manifesto_path>" --mode general`。
- 若 `EXIT_CODE=2` 自動退回重寫（上限 3 次）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：Anchor Table 與 Join 策略、Gap 與潔淨規則覆蓋率、笛卡兒積／重複防護措施）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如核准 Manifesto 開始撰寫 ETL 程式碼或補充抽樣確認）。
