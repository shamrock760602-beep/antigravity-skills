# GOLD STANDARD: ML Best Practices

## 1. 資料衛生與防洩漏紅線
- Train/Validation/Test 切分 100% 發生於任何縮放器（Scaler）或編碼器（Encoder）擬合之前（洩漏次數 = 0）。
- 時序資料 100% 採時序切分；群組資料已完成群組洩漏檢查與聚合。
- 遺漏值已量化並優先採脈絡插補或遺漏旗標保留。

## 2. 評估與敘事紅線
- 每個程式碼儲存格皆附帶 Markdown 詮釋儲存格，且結尾附完整結論。
- 對應任務檢核項目（如 Silhouette/PCA、Stationarity、Confusion Matrix、Bootstrapped 95% CI、Slice Error Analysis、SHAP/LIME）達成率 100%。
- 台灣繁體中文輸出比率 100%。
