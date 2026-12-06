# Notebook 執行細節、BigFrames 規範與禁止變通清單

## 1. 失敗處理與重試邊界
- **暫時性錯誤**（Timeout、`DEADLINE_EXCEEDED`、`UNAVAILABLE`、Kernel restart、Rate limit）：僅當該儲存格具備冪等性（無 `INSERT`/DDL/寫入變更）時，原封不動重試**一次**。
- **決定性錯誤**（`SyntaxError`、`NameError`、`ModuleNotFoundError`、`PERMISSION_DENIED`、`NotFound`）：直接跳過重試並進入診斷。
- **自主修復 vs. 停機回報**：語法／邏輯錯誤與缺套件（依 `managing-python-dependencies`）由 Agent 自主修復；遇 IAM／權限錯誤、找不到資料表／Bucket／模型或 Runtime／Java 版本不符時，**立即停止、診斷回報並等待人類處理**。

## 2. 7 項禁止變通行為 (Zero Prohibited Workarounds)
1. 合成假資料（`createDataFrame` / `pd.DataFrame` 替代真實查詢）次數 = 0。
2. 替換為假模型（Dummy models）次數 = 0。
3. 擅自改用本機 Spark 或本機檔案替代雲端資料源次數 = 0。
4. 降級執行環境次數 = 0。
5. 改寫原定儲存格分析意圖次數 = 0。
6. 未經授權靜默加上 `LIMIT` 或抽樣次數 = 0。
7. 保留被註解掉的失敗程式碼列次數 = 0。

## 3. BigQuery (`%%bqsql`) 與 BigFrames 細則
- 查詢語法：一律使用 `%%bqsql <df_name>` 並搭配 `import bigframes; import bigframes.pandas as bpd; %load_ext bigframes`（需 `bigframes >= 2.38.0`，使用頂層擴充套件而非 `bigframes.magics` 子模組）。
- 儲存格分離：`%%bqsql` 儲存格僅放 SQL，Python 邏輯寫於後續儲存格；全程使用 BigFrames 取代 `google.cloud.bigquery` 與 `pandas.read_gbq`。
- 探索與建模：優先使用 `df.col.str.*` / `dt.*` 存取器（`.map()`/`.apply()` 中不放 lambda）；建模使用 `bigframes.ml` 或 BQML SQL，並以 `model.to_gbq()` / `bpd.read_gbq_model()` 持久化；僅於繪圖必要時先聚合／抽樣後再呼叫 `.to_pandas()`。

## 4. 繪圖、清理與結尾摘要規範
- 圖表須具明確區分色彩與清晰標籤尺寸（0 重疊標籤）；分群採 2D PCA，折線圖僅用於連續序列；僅清理任務相關欄位，維持既有欄位完整。
- 結尾 Markdown 摘要儲存格（0 程式碼區塊）僅限三段：`### Q&A`（無提問則略過）、`### Data Analysis Key Findings`（條列實測數字）、`### Insights or Next Steps`（1–2 點精簡建議）。
