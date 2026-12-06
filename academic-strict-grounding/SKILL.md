---
name: academic-strict-grounding
description: "嚴格文本忠實度（Strict Grounding）、認識論謙遜（Epistemic Humility）、證據鏈標註、事實與推論區隔及 APA 第七版學術輸出規範。當進行「長篇學術文獻精讀」、「研究資料分析」、「理論綜述」、「跨文獻比較」、「嚴謹學術研究方法論分析」或要求「100% 基於提供文本、零捏造（捏造率 = 0%）、附原文出處與 APA 7th 格式」時觸發。"
---
# 嚴謹學術研究方法論與文本忠實度分析規範

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：進行長篇文獻精讀、研究資料分析、理論綜述或跨文獻比較時啟動；排程（Unattended Mode）通過門禁且證據鏈覆蓋率 100% 時僅寫入 `.handoff_state.json`，異常或退回達上限始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md`；必備（1）原始文本／逐字稿、（2）分析問題或比較維度、（3）引用格式（頁碼或逐字稿代號）。缺關鍵參數時立即停機並提出單／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **100% 文本忠實度（捏造率 = 0%）**：所有分析、統計、引述、作者、年份、頁碼與 DOI 100% 源自提供文本；文本缺漏資訊一律標示「原文本缺漏此資訊」。
2. **事實與推論分離**：以專屬欄位區隔 `【文本直接陳述的結果（Findings）】` 與 `【學術批判與延伸詮釋（Interpretation）】`。
3. **證據鏈標註**：每項論點與歸納句末附可回溯出處：`(Author, Year, p. N)`、`〔章節，p. N〕` 或 `〔逐字稿編號：「原句」〕`。
4. **台灣繁中與 APA 7th**：開頭附 **≤ 3 點摘要**與比較表（含「原文出處／證據鏈」欄）；100% 採用台灣術語（研究參與者、鷹架、資訊、品質、回饋），首見專有名詞附英文原文；文獻僅收錄文本實有書目，缺欄標註 `〔原文本缺漏此資訊〕`。
5. **五項自檢**：確認零捏造、空白誠實標示、證據鏈 100%、事實／推論分離與 APA 7th 合規後存檔。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic`，`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點核心結論摘要**、`gate_report.json` 通過數據、`VERDICT: PASS ✅`，以及下一步拍板選項（定稿匯入論文／進入期刊審稿／補充文本重跑）。
