# GEMINI.md 專案安全帶範本

> 將本範本複製為專案根目錄的 `GEMINI.md`，並依實際專案填入參數，防止 Agent 在多次迭代後破壞既有架構。

## 1. 專案基本資訊與版本控管
- **專案名稱**：`<project-name>`
- **目前版本**：`VERSION` 檔案為準（每次修改前必跑 `pre-backup`；完成驗證後執行 `release` 更新版號、`VERSION_HISTORY.md` 與 Git Tag）
- **Firebase Project ID**：`<your-firebase-project-id>`
- **唯一真實部署目錄**：`public/`（嚴禁於專案根目錄另放雙胞胎 `index.html`）
- **部署指令**：`firebase deploy --only hosting`（若有修改規則則先審查再部署 `firestore:rules`）

## 2. 本機預覽與 CORS 規範
- 因採用 ES Modules（`<script type="module">`）與 `fetch('./data/*.json')`，**嚴禁直接雙擊 `public/index.html`（`file://` 會被瀏覽器 CORS 阻擋）**。
- 本機預覽一律使用本地伺服器：
  ```powershell
  python -m http.server 8000 -d public
  # 或
  firebase serve --only hosting
  ```

## 3. 架構紅線（Hard Boundaries）
1. **輕量骨架與資料分離**：`public/index.html` 控制於 5–21 KB（純語意化骨架）；所有文本、題庫與結構化資料必須抽離至 `public/data/*.json` 或 Firestore Collection，嚴禁硬編碼進 HTML。
2. **改版先備份**：修改任何程式碼或設定前，必須先執行 `version_manager.py pre-backup`（存至 `../backups/<project-name>/`），禁止另開 `*_v2`、`*_tmp` 資料夾。
3. **安全規則委派**：修改 `firestore.rules` 必須遵守權限最小化原則（驗證 `request.auth != null` 與欄位型別／長度限制），並透過 `firestore-rules-author` 撰寫。
4. **同步白話說明書**：每次 `minor` / `major` 功能更新後，同步更新《`系統管理者功能架構介紹書.md`》。

## 4. 標準 `firebase.json` 防快取設定（避免更新 JSON 後前端讀到舊快取）
```json
{
  "hosting": {
    "public": "public",
    "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
    "headers": [
      {
        "source": "/@(data|js|css)/**",
        "headers": [
          { "key": "Cache-Control", "value": "no-cache, must-revalidate" }
        ]
      }
    ]
  }
}
```
