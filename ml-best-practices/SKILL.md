---
name: ml-best-practices
description: "Mandatory machine learning and data analysis best practices for clustering, classification, regression, time series forecasting, and statistical testing. Directs analysis steps while deferring SQL to BigQuery."
---
# 機器學習與資料分析最佳實踐（Level 5 ML Governance）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：執行分群（Clustering）、分類、迴歸、時間序列預測、EDA 或模型比較時觸發；排程巡檢若指標正常且 0 資料洩漏風險，僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 或指標退化始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 與 `./references/task-checklists.md`。必備輸入：任務類型（Clustering / Time Series / EDA / Classification / Regression / Model Comparison）、資料集來源（SQL 交由 BigQuery）與評估指標；缺參立即停止提單確認。
## 3. [Execution SOP] 標準執行程序
1. **敘事結構與資料理解**：每一個程式碼儲存格後緊接 Markdown 解析儲存格詮釋結果，結尾附完整 Markdown 結論；先檢視 Schema／欄位描述並量化異常列與遺漏目標值（僅於具明確依據時剔除）。
2. **遺漏值保留與嚴格特徵工程順序**：先分析 NULL／遺漏頻率並優先採脈絡插補或遺漏旗標；**100% 於擬合縮放器或編碼器前完成 train/val/test 切分**（偏好既有數值編碼、序數編碼、低基數 One-Hot 與標準化）。
3. **防護資料洩漏**：偵測群組洩漏並適當聚合；時間序列資料一律採時序先後順序切分（Chronological Split）。
4. **任務專屬檢核清單**：依 `./references/task-checklists.md` 執行對應任務之必要分析、基線設定、信賴區間（Bootstrapped 95% CIs）、切片誤差分析（Slice-Based Error Analysis）與可解釋性（SHAP/LIME）。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或交付分析程式碼／Notebook 前，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<成品路徑>" --mode code`。
- 若 `EXIT_CODE=2` 自動退回重寫（上限 3 次）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：資料遺漏與切分防護確認、關鍵模型評估指標與 95% CI、核心洞察與解釋性結論）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如部署模型或調整特徵工程）。
