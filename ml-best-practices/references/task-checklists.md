# ML 任務專屬檢核清單 (Task-Specific Checklists)

| Task Type | Required Analysis, Modeling & Evaluation Steps |
| :--- | :--- |
| **Clustering** | 視覺化目標特徵；日期轉時間戳；跨 *k* 值分群並以 **silhouette score** 選取最佳 *k*；以 **PCA** 投影至 2D 繪製依群集標籤與離散特徵著色之散佈圖；以文字剖析各群集分佈特徵。 |
| **Time Series Forecasting** | 繪製目標隨時間變化圖；**時序切分（chronological train/val/test split）**；檢視季節性並檢定**平穩性（stationarity）**；比較 ≥ 2 種調校季節性／平穩性參數之預測模型；繪製 train/val 實際值 vs. 預測值；評估驗證誤差、選定並於 train+val 重訓後預測並繪製 test 集。 |
| **EDA / Anomaly Detection** | 視覺化目標分佈並突顯與量化**離群值（outliers）**；視覺化特徵關係、異常模式與趨勢；綜合歸納發現。 |
| **Classification** | 切分 train/val/test；訓練多種模型；診斷並處理過擬合（正規化）或欠擬合（特徵工程）；評估指標並繪製**混淆矩陣（confusion matrices）**。 |
| **Regression** | 識別群組洩漏；繪製目標分佈；限制高基數類別特徵；訓練多種模型；繪製 train 與 val **實際值 vs. 預測值**；診斷過／欠擬合並評估誤差指標。 |
| **Comparing ML Models** | 依商業成本對齊指標（FP vs. FN）；建立樸素（多數類／平均值）與線性／羅吉斯回歸基線；固定相同切分與 *k*-fold CV（時序資料採時序 CV）；回報準確率以外指標（F1, PR-AUC, MAE, RMSE）與 **bootstrapped 95% CIs**；執行跨子群組**切片誤差分析（slice-based error analysis）**；建議模型前必檢視混淆矩陣、殘差圖、校準曲線、延遲／成本權衡與 **SHAP/LIME** 可解釋性。 |
