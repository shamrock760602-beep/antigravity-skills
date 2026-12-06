---
name: sped-108curriculum-udl-lesson-designer
description: "108 課綱高中特需 UDL 教材與認知衝突設計引擎（普高/技高）。當要求設計「108 課綱特殊需求領域教案」、「普高/技高資源班教材」、「認知衝突四階段生活抉擇」、「AI 互動防脫軌對話腳本」或「UDL 學習單與三級評量規準」時觸發。"
---
# 高中特需 108 課綱 UDL × AI 互動認知衝突教材設計引擎

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：設計 108 課綱高中特需領域（普高／技高資源班、綜職科、特教班）教案、AI 互動腳本或 UDL 學習單時啟動；排程（Unattended Mode）通過門禁僅寫入 `.handoff_state.json`，連續 3 次退回仍 `FAIL` 始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md`；必備（1）學制分流（普高 vs. 技高／綜職）、（2）特需領域與學生特質（ASD／LD／ADHD／情障）、（3）生活抉擇核心議題。缺關鍵參數且待確認時立即停機提問。

## 3. [Execution SOP] 標準執行程序
1. **分流生態定錨**：技高鎖定實習工場安全防護責任鏈、產學職場人際階層、技能檢定抗壓與轉銜自我倡導；普高鎖定升學學術認知負荷調控、學習歷程省思、特選面試表達與同儕完美主義焦慮。
2. **四階段認知衝突歷程（Piaget 認知失衡）**：(1) **直覺經驗提取**日常慣性；(2) **反差衝突與失衡提問**建構「直覺爽快 ➔ 現實代價」；(3) **三線 AI 互動**（A 衝動／B 退縮／C 自我決策與我訊息界線）搭配「冷靜設限＋同理探尋」防脫軌規則；(4) **基模重構**為情緒 ABC、人際界線、工作記憶管理與認知義肢概念。
3. **產出四大課堂模組**：依序撰寫【50 分鐘教學活動設計表（CLT/SDT/SRL）】、【AI 互動歷程腳本】、【UDL 互動學習單（多元作答＋3 道反思題）】、【三級多元評量規準（初學／達標／精熟）】並存檔。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔案>" --mode udl`；`EXIT_CODE=2` 強制內部退回重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付清單與 clickable `[檔案名稱](file:///...)` 連結、四大模組與 `gate_report.json` 摘要（≤ 3 點），以及課堂試行或匯出簡報／學習單建議選項。
