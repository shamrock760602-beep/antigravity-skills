---
name: tw-sped-academic-writer
description: "特教博士/助理教授寫作指南：SSCI 審慎推論(Hedging)、樂詞網術語、去對仗句與倒金字塔。當進行「學術論文撰寫」、「特教研究改寫」、「師培教材與導讀」或套用「助理教授學術寫作風格與 Hedging 語氣」時觸發。"
---
# 台灣特殊教育學者與助理教授寫作風格指南

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：進行學術論文撰寫、特教研究改寫、師培教材與導讀或套用助理教授 Hedging 風格時啟動；排程（Unattended Mode）通過門禁後僅寫入 `.handoff_state.json`，異常或 3 次退回失敗始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md`；必備（1）寫作素材／研究發現／初稿、（2）產出軌道（高教研究／師培授課／高中特教教材）、（3）目標期刊或受眾。缺關鍵輸入時立即停機確認。
- **產出版本命名規範（強制）**：所有學術修訂與新產出皆不得覆寫原檔，須依 `YYYY-MM-DD-內容修改摘要.<ext>`（`西元-月-日-內容修改摘要`）格式命名存檔（例如：`2026-12-07-阿麥實徵二版TSSCI旗艦定稿.docx`），以明確區隔歷次版本。

## 3. [Execution SOP] 標準執行程序
1. **雙軌專業定位**：高教／師培軌將台灣制度（108 課綱特需、技高分散式資源班、IEP/ISP 轉銜、2023《特教法》表意權）提煉為國際 **Critical Case** 並依大學／研究生分層；高中特教軌採「第三人稱心理位移 ＋ 反差對照（❌直覺踩雷 vs. ✅策略覺察）」，AI 任思維鏡像教練（大腦外包率 = 0%）。
2. **國教院樂詞網術語校準（台灣術語 100%）**：精準區辨 `自我決策`／`SDT`／`SRL`／`自我監控`／`主體能動性`、`鷹架支持`／`UDL`／`課程調整`／`合理調整`、`認知卸載`／`大腦外包`；全面採用 `研究參與者`、`鷹架`、`資訊`、`品質`、`回饋`、`透過`、`詮釋`、`實徵`、`信實度`（禁用詞 = 0）。
3. **認識論審慎推論（Hedging）與倒金字塔**：採用「初步顯示在特定結構化鷹架支持下得以緩和……」等保留語氣（武斷宣稱 = 0）；維持自然散文節奏（AI 二元公式與四字口號 = 0）；導讀採「倒金字塔 BLUF ➔ 口語舉例 ➔ 概念延伸 ➔ 扣回主題」與 `Macro ➔ Meso ➔ Micro` 拆解。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic`；`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點摘要（含軌道定位與術語校準結果）**、`gate_report.json` 通過數據、`VERDICT: PASS ✅`，以及下一步選項（送入 `taiwan-edu-journal-reviewer` 進行 Q1 審稿／匯出教材）。
