# GOLD STANDARD: PM Boundary Governance

## 1. 檔案結構與體積紅線
- `public/index.html` 體積維持 5–21 KB；根目錄與 `public/` 雙胞胎 `index.html` 數量 = 0。
- `firebase.json` 唯一指定 `"public": "public"`；`public/data/*.json` JSON 語法錯誤數 = 0。
- `GEMINI.md`、`VERSION`、`VERSION_HISTORY.md` 與 `系統管理者功能架構介紹書.md` 全數齊備。

## 2. 安全與版控紅線
- `firestore.rules` 100% 經 `firestore-rules-author` 撰寫並通過 `firebase-security-rules-auditor` 審查。
- 每次重大改版前皆已執行 `version_manager.py pre-backup`。
- 台灣繁體中文輸出比率 100%。
