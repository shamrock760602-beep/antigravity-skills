---
name: workflow-pstack-dev
description: "PStack 嚴謹軟體工程開發與架構治理流程（需求詰問、邊界架構、測試驅動開發、資料防損與爆炸半徑驗收）。不適用於單行小修改、純文件潤飾或非軟體開發之學術寫作任務。"
---
# PStack 嚴謹軟體開發團隊流程（Level 5）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：收到開發、重構或部署需求即啟動 4 階段流水線；`Unattended Mode` 定時執行回歸與 E2E 巡檢，綠燈僅寫日誌，退件逾 3 次才通報。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：須具專案路徑、驗收標準與部署環境（缺漏即依 `references/pstack-core-phases.md` 階段一停機確認）；開工 100% 對齊 `./references/GOLD_STANDARD.md`（複製舊版技術債次數 = 0）。
- **按需載入**：執行工程五階段檢核時，讀取 `references/pstack-core-phases.md`；實作 HTML/CSS/前端互動元件前執行 `modern-web-guidance search "<2-5字英文>"` ➔ `retrieve`，重構既有專案時先跑 `modern-web-guidance legacy-scan <path> --json`（備援 `npx.cmd --offline modern-web-guidance` 或略過不卡關；純後端與局部 Patch 免跑）。

## 3. [Execution SOP] 標準執行程序
```mermaid
graph LR
    A["1. 需求詰問與防損 (pstack-core-phases + 全域資料防損紅線)"] --> B["2. 邊界架構 (pm-boundary-governance)"]
    B --> C["3. 前端 (內建 stitch::* 或現代前端框架) / 後端 (pstack-core-phases TDD + 輕量 Serverless API)"]
    C --> Gate{"check_quality_gate.py --mode code + E2E"}
    Gate -->|"EXIT_CODE=2"| C
    Gate -->|"EXIT_CODE=0"| D["4. 爆炸半徑與實證驗收 (pstack-core-phases + skill-independent-auditor)"]
    D -->|"FAIL 上限3次"| C
    D -->|"PASS"| End(["安全交付"])
```

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- **機械門禁**：執行專案測試、`run_e2e.py` 及 `check_quality_gate.py --mode code --report gate_report.json`，`EXIT_CODE=2` 自動退回。
- **雙樞驗收**：輸出 `.handoff_state.json`，由零歷史 `skill-independent-auditor` 比對 `GOLD_STANDARD.md`、變更清單與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點）、測試與爆炸半徑實證數據、`VERDICT: PASS ✅` 結論及部署／合併拍板選項。
