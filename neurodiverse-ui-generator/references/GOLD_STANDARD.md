# GOLD_STANDARD: 3-Tier Neurodiverse Educational Web App (12-Point Harness)

## 1. 分化視覺與感官 UI 紅線（Checks 1–7）
1. **三層級 DOM 幾何與 `#modeVisualDiffBanner` 即時指示器**：
   - `tier-general`：字級 `15.5px`、行高 `1.6`，雙欄展開式工作區。
   - `tier-mild`：字級 `>= 18.5px`、行高 `1.85`、行寬 `68ch`、單步驟漸進揭露、`.mild-focus-box`、`.mild-highlight`（補償 WCC）與滑鼠追蹤 `#readingRuler`。
   - `tier-severe`：字級 `>= 23px`、行高 `2.0`、觸控目標 `min-height: 74px`、單任務圖示精靈（`#severeWizard...`）與 Web Speech API（`speechSynthesis`, `zh-TW`）自動朗讀。
2. **三種感官主題色票**：完整實作 `theme-warm_glow`、`theme-symbiotic_sprout`、`theme-guiding_star`。
3. **零原生阻斷對話框與固定側欄**：`window.alert`／`window.confirm`／`window.prompt` 使用次數 = 0；全程採用頁面內建 Toast／Modal 與固定 `<aside>` 左側導航欄。

## 2. 教育心理學與多代理狀態機紅線（Checks 8–12）
1. **分院帽引導（`sorting_hat` / `onboarding`）**：第三人稱 NPC 對比困境（❌直覺踩雷 vs. ✅策略覺察）安全引發認知衝突，並將 AI 角色狀態綁定至 `#activeOraclePersonaBadge`。
2. **多使用者隔離與研究者後台（`user_id` / `u-admin-root` / `admin`）**：資料依使用者隔離，後台內建 **SDT-17 檢核表**（`OC-C` vs. `OC-A`）與 **三層級後設認知修訂編碼（`MR-L / MR-M / MR-H`）**。
3. **ABA 先驗後寫與 6-Agent 自我測試**：串接寫前語音卸載（A1）➔ 學生擔任總教練驗證 AI 分級鷹架（B）➔ 心智鏡像所有權檢核（A2），綁定 `#btnBridgeSimToJournal`、`target_journal_id` 與 `#btnRunLiveAgentMapTest`。

## 3. 機械門禁通過標準
- `verify_neurodiverse_harness.py` 輸出 `0 errors, 0 warnings`（`EXIT_CODE=0`）。
- `check_quality_gate.py --mode udl` 輸出 `EXIT_CODE=0`（100% 台灣繁體中文，禁用詞 = 0）。
