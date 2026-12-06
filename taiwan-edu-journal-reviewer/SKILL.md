---
name: taiwan-edu-journal-reviewer
description: "SSCI Q1-Q2/TSSCI 紅字審稿、AI 痕跡四色診斷與四階修補證據鏈系統。當要求「期刊審稿」、「檢查 AI 痕跡」、「四色標註缺失」、「魔鬼代言人抓本體/認識/方法論漏洞」、「紅字改寫」或「匯出紅字修訂對照 Word 檔」時觸發。"
---
# SSCI Q1–Q2 & TSSCI 編輯主委紅字審稿、AI 痕跡四色診斷與四階修補系統

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求期刊審稿、檢查 AI 痕跡、四色標註缺失、魔鬼代言人抓漏洞、紅字改寫或匯出紅字修訂 `.docx` 時啟動；排程（Unattended Mode）通過門禁後僅寫入 `.handoff_state.json`，異常或 3 次退回失敗始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/ai-trace-and-q1-review-rubric.md`；必備（1）待審稿件全文或章節、（2）目標期刊等級（SSCI Q1–Q2 / TSSCI）、（3）是否匯出紅字 `.docx`。缺關鍵輸入時立即停機確認。

## 3. [Execution SOP] 標準執行程序
1. **四維嚴謹度與四色缺失分級（細則依 `GOLD_STANDARD.md`）**：檢核本體論（能力—表現差異論＋Critical Case）、認識論（Hedging 保留語氣＋反身性＋認識論防消音）、方法論（CA vs. 混合 TA、五階梯×Gioia、1–2 例反面例證；量化含 G*Power／效果量／95% CI）與台灣 Macro/Meso/Micro 三層脈絡，依 🔴致命／🟡AI 公式口號／🔵空洞過渡與禁用詞／🟢定稿分級。
2. **五步審稿與 `.docx` 匯出**：依序完成 (1) 主委總評與落點、(2) 魔鬼代言人四維狙擊、(3) 逐段四色診斷 ＋ 四階修補證據鏈、(4) TSSCI/SSCI 雙版 `<span style="color:#C00000;">` 紅字改寫、(5) 3–5 題尖銳答辯；匯出 `.docx` 時將 `C:\Users\User\.gemini\config\skills\taiwan-edu-journal-reviewer\scripts` 加入 `sys.path` 匯入 `export_redline_review_docx`（呼叫 `add_redline_comparison_table`、`RED_PRIMARY`、`set_cell_shading`），存檔並附 `[檔案名稱](file:///...)` 連結。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic`；`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點摘要（含期刊落點與紅黃藍燈統計）**、`gate_report.json` 通過數據、`VERDICT: PASS ✅`，以及下一步選項（匯出紅字對照 Word 檔／套用紅字改寫定稿）。
