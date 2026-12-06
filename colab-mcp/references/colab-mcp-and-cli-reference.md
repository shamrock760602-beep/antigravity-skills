# Google Colab MCP Server 與 CLI 詳細參考手冊

## 1. 模式選擇與 OAuth / MCP 設定排錯
1. **首選通道 — 官方託管 Colab MCP Server（Gen 3，跨平台支援 Windows / macOS / Linux）**：
   - 端點為 `https://colaboratory.googleapis.com/mcp`（共 10 個工具）。
   - Google 遠端 MCP 須於 `mcp_config.json` 設定 `oauth.clientId`、`oauth.clientSecret` 與 `headers["x-goog-user-project"]`，並於 Antigravity UI（**MCP Servers** 面板）點擊 **Authenticate** 完成授權。
   - **GCP Console 必備項目**：
     1. 啟用 `colaboratory.googleapis.com`（Colab API），帳號具備 `roles/mcp.toolUser` IAM 角色。
     2. 設定 OAuth 同意畫面：Scope 設為 `https://www.googleapis.com/auth/colaboratory`；測試模式（Testing）須將帳號手動加入「測試使用者（Test users）」。
     3. 建立「網頁應用程式」類型 OAuth 用戶端 ID，Authorized Redirect URI 設為 `https://antigravity.google/oauth-callback`。
   - 認證一律使用上述 OAuth 流程（預設 `gcloud auth application-default login` ADC token 因缺少 `colaboratory` scope 會回傳 `403`）。
2. **備選通道 — Colab CLI（Gen 2，僅限 macOS / Linux 終端機）**：
   - 適用於未設定遠端 MCP 之 macOS / Linux 環境（`googlecolab/google-colab-cli`）；Windows 環境一律使用官方託管 MCP Server。
   - 若使用者想直接在 Colab 網頁環境內操作，可提示於 Colab 終端機執行內建 `agy`。

## 2. 官方 Colab MCP Server 工具總覽（10 Tools）

| 工具名稱 | 分類 | 用途說明 |
| :--- | :--- | :--- |
| `get_subscription` | 帳戶 | 查詢目前帳號訂閱方案與可用狀態 |
| `list_runtime_specs` | 規格 | 列出可申請的 Runtime 硬體規格（CPU / GPU / TPU） |
| `list_runtimes` | Runtime | 列出目前已啟動的 Runtime（優先重用，避免重複開機） |
| `get_runtime` | Runtime | 取得特定 Runtime 的詳細狀態 |
| `create_runtime` | Runtime | 建立新的 Colab Runtime 並等待至就緒狀態 |
| `delete_runtime` | Runtime | **關閉並釋放 Runtime（任務結束必呼叫）** |
| `list_sessions` | Session | 列出 Runtime 上現有的 Jupyter kernel sessions |
| `create_session` | Session | 在指定 Runtime 上開啟 Jupyter kernel session |
| `execute_code` | 執行 | 於 Jupyter kernel 中執行 Python 程式碼 |
| `delete_session` | Session | 關閉 Jupyter kernel session |

## 3. `FAILED_PRECONDITION` 處理策略
- 若 `create_runtime` 申請 GPU 回傳 `FAILED_PRECONDITION`，先以 `list_runtimes` 確認無殘留機器。
- 引導使用者至 Colab 網頁版檢查 **Compute Units（CU）餘額**、網頁端是否有殘留工作階段，或手動連線一次 GPU 確認條款與即時錯誤訊息。
- 若僅需驗證環境或無需 GPU，詢問使用者是否改開標準 CPU Runtime（`VARIANT_CPU` / `NONE` / `SHAPE_STANDARD`）。

## 4. Colab CLI 快速指令參考（僅限 macOS / Linux）
- **單次腳本（跑完自動釋放 VM）**：
  ```bash
  colab run --gpu T4 train.py
  ```
- **多步驟持久化 Session**：
  ```bash
  colab new --gpu T4
  colab install transformers datasets peft trl
  colab exec -f finetune_run.py
  colab stop -s <session_name>
  ```

## 5. 合規與安全邊界
- 嚴格遵守 Google Colab 服務條款：僅用於合法運算與模型開發，維持 0 項違規行為（如架設 SSH shell／遠端桌面、繞過 Notebook UI、訓練西洋棋或分散式運算 worker）。
- 憑證安全：遠端執行程式碼與 log 中明文列印 API Key、OAuth Token 或 `.env` 機密資訊數量 = 0。
