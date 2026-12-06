# GOLD STANDARD: Google Colab MCP

## 1. 執行與生命週期紅線
- 每次新 `execute_code` 呼叫皆傳入全新 UUID `executionId`；遇 `DEADLINE_EXCEEDED` 時 100% 重用原 `session` 與 `executionId` 重新掛載。
- 長任務具備增量 Checkpoint 存檔機制，且圖表／大量輸出皆落盤為檔案後於 `stdout` 輸出摘要。
- 任務結束時殘留未關閉之無主 Session / Runtime 數量 = 0（除非人類明確要求保留並已收到 CU 消耗提醒）。

## 2. 安全與合規紅線
- Log 與遠端腳本中明文機密／Token 數量 = 0。
- 台灣繁體中文輸出比率 100%。
