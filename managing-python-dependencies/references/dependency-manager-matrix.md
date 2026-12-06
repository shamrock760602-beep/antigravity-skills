# Python 相依套件管理工具優先序與指令矩陣

## 1. 本機 Shell 單次合併探測指令（PowerShell / Windows）
```powershell
Get-ChildItem uv.lock, poetry.lock, Pipfile.lock, environment.yml, requirements.txt, pyproject.toml -ErrorAction SilentlyContinue | Select-Object Name
python -c "import sys, importlib.util; print(sys.executable); [print(p, bool(importlib.util.find_spec(p))) for p in ['pyspark', 'google.cloud.bigquery']]"
```

## 2. 相依管理工具優先序（Priority Order 1–5）

| Priority | Signal | Tool | Install / Setup Command |
| :--- | :--- | :--- | :--- |
| 1 | `uv.lock` or `[tool.uv]` in `pyproject.toml` | **uv** | `uv add <pkg>` / `uv sync` |
| 2 | `[tool.poetry]` in `pyproject.toml` | **Poetry** | `poetry add <pkg>` / `poetry install` |
| 3 | `Pipfile` | **Pipenv** | `pipenv install <pkg>` / `pipenv install` |
| 4 | `environment.yml` | **Conda** | `conda install <pkg>` / `conda env create -f environment.yml` |
| 5 | `requirements.txt` or none of the above | **venv + pip** | 見下方各平台明確執行檔指令 |

## 3. 預設 `venv + pip + requirements.txt` 明確執行檔指令
一律直接呼叫虛擬環境內的執行檔，確保不依賴 Shell `activate`：
- **Windows (PowerShell)**：
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\pip.exe install <package>
  .\.venv\Scripts\pip.exe freeze > requirements.txt
  # 安裝既有清單：.\.venv\Scripts\pip.exe install -r requirements.txt
  ```
- **Linux / macOS**：
  ```bash
  python -m venv .venv
  .venv/bin/pip install <package>
  .venv/bin/pip freeze > requirements.txt
  ```
