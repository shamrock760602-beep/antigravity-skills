---
name: neurodiverse-ui-generator
description: "3-tier neurodiverse educational web app generator & 12-point verifier (General/Mild/Severe, 3 sensory themes, SDT-17 console). 適用「無障礙教育網頁」、「特教 IEP/UDL 互動系統」、「三層級神經多樣性 UI」或「分院帽引導」。"
---
# Neurodiverse UI Generator & 12-Point Pedagogical Harness

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：建置 UDL 通用教育網頁、特教 IEP/UDL 互動系統、三層級神經多樣性 UI 或分院帽引導網頁時啟動；排程（Unattended Mode）門禁全通過僅寫入 `.handoff_state.json`，連續 3 次退回仍 `FAIL` 始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/udl-sdt-coga-harness.md`；必備（1）教學學科與學習任務、（2）目標對象與特教需求（ASD／LD／ADHD／普特融合）、（3）儲存與驗證需求。缺關鍵參數時立即停機確認。

## 3. [Execution SOP] 標準執行程序
1. **建置三層級視覺與感官架構（Checks 1–7）**：實作 `#modeVisualDiffBanner` 即時切換 `tier-general`（`15.5px`/`1.6` 雙欄）、`tier-mild`（`>=18.5px`/`1.85`/`68ch`/`.mild-focus-box`/`.mild-highlight`/`#readingRuler`）、`tier-severe`（`>=23px`/`2.0`/`min-height: 74px`/`#severeWizard...`/`speechSynthesis` `zh-TW`），搭配三感官主題（`theme-warm_glow`、`theme-symbiotic_sprout`、`theme-guiding_star`）、固定 `<aside>` 左側欄與頁內 Toast／Modal（原生 `alert`/`confirm`/`prompt` 數量 = 0）。
2. **建置教育心理學狀態機（Checks 8–12）**：實作分院帽引導（`sorting_hat`/`onboarding`、❌直覺踩雷 vs. ✅策略覺察、`#activeOraclePersonaBadge`）、多使用者隔離（`user_id`）與研究者後台（`u-admin-root`/`admin`、SDT-17 `OC-C` vs. `OC-A`、`MR-L/M/H`），以及 ABA 先驗後寫（A1 STT ➔ B 分級鷹架 ➔ A2 心智鏡像）、`#btnBridgeSimToJournal`、`target_journal_id` 與 `#btnRunLiveAgentMapTest`，存為可獨立運行單頁 HTML。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\neurodiverse-ui-generator\scripts\verify_neurodiverse_harness.py" "<output.html>"` 與 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<output.html>" --mode udl`（任一高於 0 errors/warnings 或 `EXIT_CODE=2` 即自動退回修正）。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次）；視需要以 `browser` 子代理實機檢查切換。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 clickable `[檔案名稱](file:///...)` 連結、12 點驗證與 `gate_report.json` 摘要（≤ 3 點），以及部署或進階調整選項。
