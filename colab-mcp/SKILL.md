---
name: colab-mcp
description: 透過 Google Colab 官方託管 MCP Server（或 Colab CLI）呼叫雲端 GPU/TPU 算力、建立與管理 Colab Runtime/Session 並遠端執行 Python 程式碼。當本機缺乏 CUDA/GPU、使用者要求在 Google Colab 訓練模型、執行資料分析、微調或測試需要雲端算力的程式時觸發此 Skill。
---

# Google Colab MCP 雲端算力操作指南（Level 5）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動觸發**：本機缺乏 CUDA/GPU，或使用者要求於 Google Colab 執行模型訓練、微調、資料分析與雲端算力測試時觸發。
- **排程觸發（Unattended Mode）**：定時巡檢或長時訓練監控時，若任務正常且資源已釋放，僅寫入 `.handoff_state.json` 日誌；僅在連續 3 次退回仍 `FAIL`、配額異常或殘留未釋放 Runtime 時通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- 開工前必須以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/colab-mcp-and-cli-reference.md`。
- 必備輸入：目標 Python 腳本／任務內容、硬體規格需求（CPU / GPU / TPU）、執行通道（官方託管 MCP Server `https://colaboratory.googleapis.com/mcp` 為首選；macOS/Linux 可選 `colab` CLI，Windows 一律使用 MCP Server）。若缺關鍵參數，立即停止並提出單選／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **配額與環境重用**：呼叫 `get_subscription` 與 `list_runtimes`，優先重用既有就緒 Runtime；否則先呼叫 `list_runtime_specs` 再呼叫 `create_runtime`（若遇 `FAILED_PRECONDITION` 依參考文件引導檢查 CU 餘額或改開 CPU Runtime）。
2. **建立並重用 Session**：呼叫 `create_session` 開啟 Jupyter kernel，跨步驟共享變數時一律重用同一 session。
3. **執行程式碼（`execute_code` 嚴格規範）**：每次新執行強制產生全新 UUID 作為 `executionId`；單次逾 600 秒回傳 `DEADLINE_EXCEEDED` 時，必須使用完全相同之 `session` 與 `executionId` 重新呼叫 `execute_code` 掛載（reattach）；圖表與大量數據存為 `.png`/`.csv`/`.json` 並於 `stdout` 印出精簡摘要；長任務強制設計逐批／每 epoch Checkpoint 存檔。
4. **強制清理與合規**：無論成功或錯誤中止，結束前必呼叫 `delete_session` 與 `delete_runtime`（若使用者明確要求保留 Runtime，主動提醒 CU 持續計費）；嚴格遵守 Colab 服務條款並維持 0 筆明文憑證輸出。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 任務完成或輸出執行報告／程式碼前，執行機械門禁檢查：
  `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出路徑>" --mode code`
- 若 `EXIT_CODE=2`，系統自動退回修正（上限 3 次迴圈）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor`（`invoke_subagent`）執行終審，獲 `VERDICT: PASS ✅` 方可結案。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：使用規格與執行結果、檔案／Checkpoint 輸出路徑、Runtime 釋放確認）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如載入權重或進行下一階段微調）。
