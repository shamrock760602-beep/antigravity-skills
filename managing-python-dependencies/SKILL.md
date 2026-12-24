---
name: managing-python-dependencies
description: "Enforces strict Python dependency management rules. Prevents global pip install and uses project-specific tooling (uv, poetry, pipenv, or venv+pip). Probes environment only when installing missing packages. Do NOT use for creating Windows launch.bat wrappers (use universal-launcher) or non-Python projects."
---
# Python 相依套件管理規範（Level 5 Dependency Governance）
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：遇 `ModuleNotFoundError`／`ImportError` 或要求安裝／初始化 Python 套件時觸發；排程巡檢若相依環境一致且維持 0 全域污染，僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 或鎖定檔衝突始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 與 `./references/dependency-manager-matrix.md`。必備輸入：執行環境類型（本機 Shell 或 Jupyter Notebook）、目標套件清單與工作區根目錄；缺參立即停止提單確認。
## 3. [Execution SOP] 標準執行程序
1. **按需探測與執行通道路由**：僅於實際需要安裝套件時進行環境探測（寫程式或建 Notebook 前維持 0 次主動探測）；Windows 一律呼叫 `python`。
2. **Notebook 內嵌處理**：於 Notebook 環境中，一律在儲存格內以 `import <pkg>` 或 `%pip list` 檢查，並以 `%pip install <pkg>` 安裝。
3. **本機 Shell 單次合併探測**：依 `./references/dependency-manager-matrix.md` 執行單一合併指令同時盤點鎖定檔（`uv.lock`、`poetry.lock`、`Pipfile.lock`、`environment.yml`、`requirements.txt`、`pyproject.toml`）與套件可用性。
4. **依優先序使用專案管理工具**：嚴格依序 1–5 選用 `uv` ➔ `Poetry` ➔ `Pipenv` ➔ `Conda` ➔ `.venv + pip`（呼叫明確虛擬環境執行檔如 `.\.venv\Scripts\pip.exe` 或 `.venv/bin/pip`），維持 0 次全域 `pip install` 與 0 次覆寫既有工具。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或提交環境設定報告／腳本前，執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出路徑>" --mode code`。
- 若 `EXIT_CODE=2` 自動退回修正（上限 3 次）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。
## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：偵測到的專案管理工具與 Python 執行檔路徑、安裝／同步之套件清單、鎖定檔更新狀態）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如執行主程式或提交鎖定檔）。
