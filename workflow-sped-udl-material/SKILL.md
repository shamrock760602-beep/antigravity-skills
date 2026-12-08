---
name: workflow-sped-udl-material
description: 台灣 108 課綱特殊教育 UDL（通用學習設計）教案、IEP 目標對齊與多感官互動教材/簡報開發團隊流程。
---
# 108 課綱特教 UDL 教案與互動教材開發流程（Level 5）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：指定學習階段、特教需求與主題即啟動流水線；`Unattended Mode` 定時巡檢 `200 OK`、`localStorage` 與 4 視口，綠燈僅寫日誌，異常才通報。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：須具學習階段（如 `15-22歲`）、障礙／支持需求與載體（缺漏即停機確認）；開工 100% 讀取 `./references/GOLD_STANDARD.md`（拿上一週成品當底稿修改次數 = 0）。

## 3. [Execution SOP] 標準執行程序
```mermaid
graph LR
    A["1. 教案 sped-108curriculum-udl-lesson-designer"] --> B["2. 視覺 udl-visual-learning-support"]
    B --> C{"3. 載體分流"}
    C -->|"網頁互動教材"| D1["stitch-ui-design-loop 鎖定 DESIGN.md + neurodiverse-ui-generator + pm-biaokai-web-framework"]
    C -->|"動態簡報 / HTML5視覺"| D2["apple-keynote-gsap-deck"]
    D1 & D2 --> Gate{"check_quality_gate.py --mode udl --report gate_report.json"}
    Gate -->|"EXIT_CODE=2"| C
    Gate -->|"EXIT_CODE=0"| E["4. 獨立終審 impeccable + skill-independent-auditor"]
    E -->|FAIL 上限3次| C
    E -->|PASS| End(["交付教材"])
```

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- **機械門禁**：執行 `verify_neurodiverse_harness.py`（`0 errors, 0 warnings`）與 `check_quality_gate.py --mode udl --report gate_report.json`（`alert/confirm/prompt` 呼叫次數 = 0、台灣用語 100%）。
- **雙樞驗收**：輸出 `.handoff_state.json`，由零歷史 `impeccable` 與 `skill-independent-auditor` 對照 `GOLD_STANDARD.md` 複審（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點）、12 點無障礙與門禁報告、`VERDICT: PASS ✅` 結論及部署選項。
