# GOLD STANDARD: Python Dependency Management

## 1. 環境隔離與探測紅線
- 全域 `pip install` 執行次數 = 0；Windows 呼叫 `python3` 次數 = 0。
- 撰寫程式碼或建置 Notebook 前主動探測環境次數 = 0（僅於缺套件時單次合併探測）。
- 100% 遵循專案既有鎖定檔與優先序 1–5（`uv` ➔ `Poetry` ➔ `Pipenv` ➔ `Conda` ➔ `.venv + pip`）。

## 2. 可重現性與交付紅線
- 使用 `.venv` 時一律呼叫明確執行檔路徑（`.\.venv\Scripts\pip.exe` 或 `.venv/bin/pip`）並同步更新 `requirements.txt` 或對應鎖定檔。
- 台灣繁體中文輸出比率 100%。
