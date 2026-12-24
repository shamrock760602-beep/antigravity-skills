---
name: pm-boundary-governance
description: "PM 邊界管理與專案治理：導入 Firebase Firestore 雲端資料庫、資料與介面分離（輕量 1–21 KB HTML + public/data/*.json）、GEMINI.md 專案安全帶、version_manager.py 自動 pre-backup 與 Git Tag 版控，以及 Firebase Auth 權限邊界。當規劃新網頁專案、重構肥厚單頁 HTML、執行改版前備份與發版，或進行 PM 專案邊界審查時觸發。不適用於純靜態單次腳本或無需版控／Firebase 之小型檔案處理。"
---

# PM 邊界管理與專案治理（Level 5 Boundary Governance）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動觸發**：規劃新網頁專案、重構肥厚單頁 HTML（> 21 KB）、執行改版前備份／發版或進行 PM 專案邊界審查時觸發（0 元表單／電子報需求則評估輕量 Serverless API，如 Apps Script 或 Cloud Functions）。
- **排程觸發（Unattended Mode）**：定時巡檢專案邊界時，若無雙胞胎 `index.html`、`public/data/*.json` 語法正確且版號一致，僅寫入 `.handoff_state.json` 日誌；僅在連續 3 次退回仍 `FAIL` 或偵測到未授權規則異動時通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- 開工前必須以 `read_file` 讀取 `./references/GOLD_STANDARD.md`，並依需求載入 `./references/GEMINI_TEMPLATE.md` 與 `./references/ADMIN_GUIDE_TEMPLATE.md`。
- 必備輸入：專案根目錄路徑、資料持久化需求（靜態 JSON／Firebase Firestore／Firebase Auth）與目標動作（初始化／重構／發版）。若缺關鍵參數，立即停止並提出單選／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **邊界 1 — 雲端資料庫與規則委派**：凡涉跨裝置作答、即時多人投票或動態題庫，導入 Firebase Firestore（Spark 免費額度）；撰寫／修改 `firestore.rules` 強制委派 `firestore-rules-author` subagent 並以 `firebase-security-rules-auditor` 審查（實作參考 `C:\Users\User\.gemini\config\plugins\firebase\skills\firebase_firestore\SKILL.md`）。
2. **邊界 2 — 輕量 Zero-Build 目錄與安全帶**：建立 `GEMINI.md`、`VERSION`、`VERSION_HISTORY.md`、`系統管理者功能架構介紹書.md`、`.firebaserc`、`firebase.json`（唯一指定 `"public": "public"` 含 no-cache 標頭），並將頁面拆分為 `public/index.html`（5–21 KB）＋ `public/data/*.json` ＋ `css/` ＋ `js/`；本機預覽一律使用 `python -m http.server 8000 -d public` 或 `firebase serve`（0 次 `file://` 直接開檔）。
3. **邊界 3 — Auth 權限分流與自動備份發版**：需區分教師／學生權限時導入 `firebase-auth-basics` 並於 Rules 驗證 `request.auth != null`；改版前必跑 `version_manager.py pre-backup`（保留最新 10 份），發版執行 `version_manager.py release minor "異動摘要"`（自動檢查 JSON 語法與雙胞胎 `index.html`）。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或發版前，依序執行專案版控驗證與機械門禁檢查：
  `python "C:\Users\User\.gemini\config\skills\pm-boundary-governance\scripts\version_manager.py" pre-backup`
  `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<檢查目標路徑>" --mode code`
- 若 `EXIT_CODE=2`，系統自動退回修正（上限 3 次迴圈）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor`（`invoke_subagent`）執行終審，獲 `VERDICT: PASS ✅` 方可結案。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：`public/index.html` 體積與資料分離狀態、Firestore/Auth 安全審查結果、備份快照與 SemVer 版號）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如執行 `release` 上 Tag 或部署 Firebase Hosting）。
