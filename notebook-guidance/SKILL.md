---
name: notebook-guidance
description: "Best practices for Jupyter notebooks with BigQuery (%%bqsql magic), data exploration, cleaning, and visualization. Use when creating, editing, or validating .ipynb notebooks or analyzing BigQuery data interactively."
---
# Jupyter Notebook 與 BigQuery 互動分析規範（Level 5）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：建立、編輯、驗證 `.ipynb` 或以 `%%bqsql`／BigFrames 進行 BigQuery 探索、清理與視覺化時觸發；排程巡檢若全部儲存格執行成功且 0 項違規變通寫法，僅寫入 `.handoff_state.json`，連續 3 次 `FAIL`、Kernel 遺失或 IAM 權限錯誤始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 與 `./references/notebook-execution-rules.md`。必備輸入：分析目標、BigQuery 目標資料表與執行環境（Local Python：`BigFrames`/`BigQuery`/`ManagedSparkSession`；或 Remote Spark）；Kernel 待確認或遇 `"no active kernel"` 時立即停止請使用者確認。
## 3. [Execution SOP] 標準執行程序
1. **儲存格內探索與條件式執行**：所有 Schema 檢查、預覽、套件檢查與模型測試皆於 Notebook 儲存格內執行（0 次預先 Shell 探測或外部 SQL）；若具 `execute_cell` 工具，嚴格執行 **GENERATE ONE CELL ➔ EXECUTE CELL ➔ VALIDATE OUTPUT** 並以 `replace_cell` 原地修復至 0 失敗儲存格；若缺少 `execute_cell` 工具，產出完整 `.ipynb` 並請使用者回傳執行結果。
2. **Kernel 與套件管理**：Local Kernel 依循 `managing-python-dependencies`（`.venv` + `ipykernel`）；Remote Kernel 先行 `import <pkg>` / `%pip list`，缺套件時僅於第一格以 `%pip install <pkg>` 安裝。
3. **敘事結構與視覺化**：遵循 `Title & Objective (MD)` ➔ `Section Header (MD)` ➔ `Data/%%bqsql` ➔ `Verification (.head()/.dtypes)` ➔ `Inline Visualization`（每格單一邏輯轉換／圖表）；結尾附純 Markdown 摘要格（僅含 `### Q&A`、`### Data Analysis Key Findings`、`### Insights or Next Steps`）。
4. **BigQuery (`%%bqsql`)、BigFrames 與錯誤處置**：一律以 `%%bqsql <df_name>` 查詢並載入 `bigframes >= 2.38.0`（`%load_ext bigframes`），以 `bigframes.ml` / BQML SQL 訓練，繪圖前先聚合再 `.to_pandas()`；ML 任務同步套用 `ml-best-practices`；依 `./references/notebook-execution-rules.md` 執行失敗處置並維持 0 項違規變通行為。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或交件前，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<notebook_or_report_path>" --mode code`。
- 若 `EXIT_CODE=2` 自動退回修正（上限 3 次）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：Kernel 與查詢驗證狀態、關鍵量化分析發現、視覺化與模型持久化結果）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如匯出報告或排程化 Notebook）。
