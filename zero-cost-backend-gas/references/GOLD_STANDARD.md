# GOLD STANDARD: Zero-Cost Backend (GAS)

## 1. 程式與 CORS 紅線
- 前端 `fetch()` 100% 使用 `Content-Type: text/plain;charset=utf-8`（`application/json` 觸發預檢失敗次數 = 0）。
- `Code.gs` 具備 Email 格式驗證、JSON 回應包裝與 `Sent = "YES"` 防重複派送機制。
- 試算表具備完整 `Subscribers`（5 欄）與 `Issues`（5 欄）結構。

## 2. 部署與額度紅線
- 每次更新 `Code.gs` 後皆已建立新部署版本；免費帳號 `MailApp` 每日寄信量嚴格控制在 100 封內。
- 台灣繁體中文輸出比率 100%；`check_quality_gate.py --mode code` 回傳 `EXIT_CODE=0`。
