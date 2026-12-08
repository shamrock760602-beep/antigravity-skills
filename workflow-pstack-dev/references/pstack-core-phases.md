# PStack 五大核心工程階段參考手冊 (Core Phases)

本手冊內化自 PStack 工程方法論五大階段，供 `workflow-pstack-dev` 按需讀取執行，無需依賴外部獨立子技能。

## 階段一：需求詰問（Interrogate）
1. **邊界與成功定義**：明確界定核心功能（Must-Have）與不做的範圍（Out-of-Scope）；定義可量化的驗收標準。
2. **資料與安全盤點**：確認是否涉及生產資料庫、認證邊界（Firebase Auth / OAuth）或不可逆操作；若有，必須先觸發 `accidental-data-loss-prevention` 停機確認。
3. **缺參停機**：若專案路徑、技術棧或部署目標不明確，立即以單選／多選向使用者確認，禁止自行猜測假設。

## 階段二：邊界架構（Architect）
1. **資料與介面分離**：搭配 `pm-boundary-governance`，維持前端輕量（靜態資料抽離至 `public/data/*.json` 或 Firestore），禁止在 HTML/JS 中硬編碼機密或巨型靜態資料。
2. **最小變更原則**：明確列出預計新增／修改／刪除的檔案清單與介面契約（API / Schema / Component Props），優先複用現有模組與工具函式。
3. **免費無伺服器選項**：若為純靜態網頁表單／報名系統，優先評估 `zero-cost-backend-gas`（Google Apps Script + Sheets）。

## 階段三：測試驅動實作（TDD & Safe Implementation）
1. **紅燈 ➔ 綠燈 ➔ 重構**：先撰寫針對核心商業邏輯與邊界條件的失敗測試，實作最小可通過程式碼，確認全數綠燈後再進行局部重構。
2. **乾淨程式碼守則**：消除重複邏輯、保持函式單一職責與淺層巢狀、不吞掉錯誤、不留下無意義註解或未處理之 `TODO/FIXME`。
3. **資料防損紅線**：所有結構性刪除（`DROP` / `TRUNCATE` / 批次 `rm` / 正式環境資料覆寫）均需通過 `accidental-data-loss-prevention` 二次確認。

## 階段四：爆炸半徑評估（Blast Radius）
1. **相依衝擊掃描**：修改共用元件、設定檔、資料庫 Schema 或 API 契約前，必須搜尋所有呼叫端（Call Sites）並驗證向下相容性。
2. **回歸測試覆蓋**：不得只跑單一新測試；須執行受影響模組的完整測試套件與靜態型別／語法檢查。

## 階段五：實證驗收（Show Me Your Work & E2E）
1. **零推測報告**：僅陳述在終端機輸出、測試結果或瀏覽器截圖中**實際觀察到**的通過案例、Exit Code 與檔案路徑。
2. **機械門禁與雙樞**：執行 `check_quality_gate.py --mode code --report gate_report.json` 及 `run_e2e.py`（若有），並交由零歷史 `skill-independent-auditor` 複審取得 `VERDICT: PASS ✅`。
