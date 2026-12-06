---
name: taiwan-sped-exam-and-coursework
description: "中等特教教檢/教甄、博士資格考與作業修訂引擎（《特教法》、CRPD、108 課綱）。當要求準備或批改「特教教檢/教甄申論題」、「黃金四段論」、「15 分鐘無生試教板書腳本」、「口試危機應變」、「博士資格考」或「特教作業修訂」時觸發。"
---
# 臺灣中等特教教檢・教甄・博士資格考與作業整合修訂引擎
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求批改或撰寫特教作業修訂、教檢／教甄申論題、15 分鐘單人板書試教腳本、口試危機應變或博士資格考時啟動；排程巡檢通過僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md` 鎖定助理教授視角與四大任務格式。必備參數：任務類型（作業修訂／教甄筆試／板書試教／口試／博士資格考）、題目或原稿內容、目標教育階段或學制（國中／普高／技高／研究所）；缺參即停機提單確認。
## 3. [Execution SOP] 標準執行程序
1. **大學／研究所作業修訂**：以跨學科理論（Bourdieu、Foucault、CLT、SDT、Bronfenbrenner）對接臺灣特教法制（IEP/ISP、特推會、鑑輔會、108 特需課綱），產出三欄式修訂（`【原稿片段】` ➔ `【診斷】` ➔ `【助理教授級修訂示範】`）。
2. **國高中特教教甄實戰**：
   - **筆試申論（黃金四段論）**：（1）《特教法》第 1/23 條或 CRPD 第 24 條破題 ➔（2）CLT/EF/ToM/ABC 成因 ➔（3）三層次策略（物理環境、教學科技 STT、心理行為 PBS/DRA/SD-AUT）➔（4）IEP 期中檢討、Co-teaching、社會效度與介入忠誠度。
   - **10–15 分鐘單人板書試教**：左／中／右板書配置 ＋ 引起動機（2m）➔ UDL 發展與個別化提示（8m：ASD 視覺／LD 語音／ADHD 任務分割）➔ 自我檢核（2m）。
   - **口試矩陣**：危機應變（24h 通報＋三級輔導）、普特／親師衝突（FBA）、政策時事（認知義肢）。
3. **博士班資格考**：鋪陳歷時性典範（PL 94-142 ➔ IDEA ➔ CRPD）、本體／認識論批判，以及高階研究設計（HLM、多基線、多元個案或混合方法 Joint Display）。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
1. 執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔案>" --mode academic`，確認 `EXIT_CODE=0`（`EXIT_CODE=2` 自動退回重寫）。
2. 輸出 `.handoff_state.json`，由零歷史記憶 `skill-independent-auditor` 比對 `GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次迴圈）。
## 5. [Human Decision Payload] 人類決策交付物
- 提供 clickable `[檔案名稱](file:///...)` 連結、重點診斷與 `gate_report.json` 摘要（≤ 3 點），以及模擬口試追問或擴寫試教教案之建議選項。
