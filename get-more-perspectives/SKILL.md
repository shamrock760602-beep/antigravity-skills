---
name: get-more-perspectives
description: "5-expert advisory panel turning jumping thinking into linear logic and spotting fractures. Use for 'what would experts think' or「多視角評估」、「五位專家會診」、「跳躍思考轉線性邏輯」、「抓出邏輯斷裂處」或壓力測試論文與決策時觸發。不適用於已定案之格式化輸出、純文件轉檔或機械性語法修正。"
---
# Get More Perspectives (線性邏輯架構師與五位專家會診系統)

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求多視角評估、五位專家會診、跳躍思考轉線性邏輯、抓出邏輯斷裂處或壓力測試論文／決策時啟動；排程（Unattended Mode）通過門禁後僅寫入 `.handoff_state.json`，異常或 3 次退回失敗始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md`；必備（1）待測試之構想／論文論點／決策方案、（2）情境模式（Mode A 學術特教教學 ／ Mode B 一般策略營運）。缺關鍵輸入或模式待確認時立即停機並提出單選確認單。

## 3. [Execution SOP] 標準執行程序
1. **雙情境五專家路由（5/5 全員到齊）**：
   - **Mode A（學術／特教／教學）**：`🔧 現場實務者`、`⚠️ Q1 審稿懷疑論者`、`🚀 理論遠見者`、`👤 學習者與利害關係人倡議者`、`💰 資源與時間成本精算師`。
   - **Mode B（策略／職涯／營運）**：`🔧 The Operator`、`⚠️ The Skeptic`、`🚀 The Visionary`、`👤 Customer Advocate`、`💰 Finance Mind`。
2. **四階段執行**：**Stage 1** 將跳躍直覺重構為 `Linear Chain: [前提 A] ➔ [轉換機制 B] ➔ [中介條件 C] ➔ [結論 D]` 並標出斷裂處；**Stage 2** 輸出 `Vote: [X 贊成, Y 反對, Z 附條件贊成]`、1 句 BLUF 共識與 1 項決勝條件；**Stage 3** 五位專家各提 Verdict、斷裂處批判與量化檢核指標並歸納分歧線；**Stage 4** 產出三維修補對策與 **Upgraded Watertight Linear Argument**。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic`；`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點摘要（含投票結果）**、`gate_report.json` 通過數據、`VERDICT: PASS ✅`，以及下一步拍板選項（採納升級版主論述／進入實證修補／調整模式重測）。
