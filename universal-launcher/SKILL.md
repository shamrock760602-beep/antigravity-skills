---
name: universal-launcher
description: "萬用專案啟動器（Universal Project Launcher）：自動完成目標專案確認、基礎安全掃描、建立 Python .venv 虛擬環境與安裝依賴，並生成 UTF-8（無 BOM）+ CRLF + chcp 65001 防亂碼之 launch.bat 啟動捷徑與驗證回報。當要求「建立 launch.bat」、「一鍵啟動專案」、「修復 .bat 啟動失敗或終端機亂碼」或「自動配置 .venv 啟動器」時觸發。不適用於純 Python 套件依賴管理（改用 managing-python-dependencies）或非 Windows .bat 專案。"
---

# Universal Project Launcher（萬用專案啟動器）

本 Skill 專為 Windows 環境設計，負責將 Python / 全端專案的環境建置與啟動流程標準化，並從根本解決 CMD／PowerShell 終端機中文亂碼與 `.bat` 啟動失敗問題。

## 執行流程（Execution SOP）

### 1. 確認目標專案
- 確認目標專案根目錄（例如 `C:\Users\User\.gemini\antigravity\scratch\<project>`）。
- 檢查專案進入點與架構類型：
  - `requirements.txt`、`pyproject.toml` 或 `uv.lock`
  - 主程式進入點（例如 `app.py`、`main.py`、`server.py`、Streamlit / FastAPI / Gradio / Flask 等）
- 若缺少目標專案路徑或有多個可能進入點，立即向使用者確認，不可臆測。

### 2. 基礎安全掃描
在建立環境或執行任何安裝腳本前，先進行唯讀靜態檢查：
- 檢查 `requirements.txt` / `pyproject.toml` 是否有異常套件名稱、未鎖定來源的可疑 Git/HTTP URL。
- 掃描專案 `.py`、`.bat`、`.ps1`、`.cmd` 是否包含高風險模式（如未經確認的遠端下載執行 `Invoke-Expression` / `curl | bash`、可疑混淆編碼、硬編碼密鑰或破壞性刪除指令）。
- 若發現高風險項目，立即暫停並條列檔案路徑與行號回報使用者確認。

### 3. 建立 `.venv` 與安裝依賴
- 優先使用專案內建工具（`uv venv` / `python -m venv .venv`）於專案根目錄建立 `.venv`。
- 安裝依賴（嚴禁安裝至全域 Python）：
  - 若有 `uv`：`uv pip install --python .venv\Scripts\python.exe -r requirements.txt`（或 `uv sync`）
  - 否則：`.\.venv\Scripts\python.exe -m pip install -r requirements.txt`
- 驗證核心套件與進入點模組可正常匯入。

### 4. 生成防亂碼 `launch.bat`
於專案根目錄寫入 `launch.bat`，**強制遵守以下編碼與格式規範**：
- **檔案編碼**：**UTF-8（無 BOM）**（CMD 若讀到 UTF-8 BOM 常將檔頭 `EF BB BF` 誤判為無效指令導致啟動失敗）。
- **換行符號**：**CRLF（`\r\n`）**（避免 LF 導致 CMD 標籤跳轉或中文行錯位）。
- **終端機字碼頁**：開頭執行 `@echo off` 與 `chcp 65001 >nul` 切換為 UTF-8，並設定 `PYTHONUTF8=1` 與 `PYTHONIOENCODING=utf-8`。
- **路徑安全**：使用 `"%~dp0"` 切換至腳本所在目錄，所有路徑以雙引號包覆，避免空白字元路徑斷裂；結束或異常時加上 `pause` 保留錯誤訊息。

標準範本結構：
```bat
@echo off
chcp 65001 >nul
setlocal EnableExtensions
cd /d "%~dp0"

set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

if not exist ".venv\Scripts\python.exe" (
    echo [錯誤] 找不到虛擬環境 .venv\Scripts\python.exe，請先建立環境。
    pause
    exit /b 1
)

echo [啟動中] 正在啟動專案...
".venv\Scripts\python.exe" main.py
if errorlevel 1 (
    echo.
    echo [異常] 程式已停止，錯誤碼：%errorlevel%
    pause
    exit /b %errorlevel%
)
pause
```

### 5. 驗證與回報
- 驗證 `launch.bat` 實際位元組檔頭不含 UTF-8 BOM（前 3 bytes 不為 `0xEF 0xBB 0xBF`）且換行符為 CRLF。
- 執行語法／乾跑或啟動測試，確認終端機中文輸出無亂碼且 `.venv\Scripts\python.exe` 可正確調用。
- 回報產出檔案路徑、安全掃描結果、套件安裝摘要與測試結果。
