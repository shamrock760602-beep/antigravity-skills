---
name: qualitative-data-analysis-tw
description: "台灣質性資料分析與 CAQDAS 節點設計：張芬芬五階梯、潘淑滿社會空間飽和、Gioia 結構、MR-L/M/H 與 TA/CA 辨析。當要求「資料分析」、「質性編碼/譯碼」、「設計 CAQDAS 節點」、「逐字稿分析」、「主題分析/內容分析」或分析田野筆記時觸發。"
---
# 質性研究資料分析與 CAQDAS 節點設計：TSSCI × SSCI Q1–Q2 雙軌系統

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求質性資料分析、編碼／譯碼、CAQDAS 節點設計、逐字稿分析、主題／內容分析或分析實地筆記時啟動；排程（Unattended Mode）通過門禁後僅寫入 `.handoff_state.json`，異常或 3 次退回失敗始通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工前以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/methodology_and_node_guide.md`；必備（1）帶時間軸引用碼之逐字稿（如 `[P01-訪02-05:12]`）或實地筆記、（2）RQs 與理論框架、（3）分析取向（CA/TA/GT）。缺關鍵輸入時立即停機並提出單／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **四大方法論準則**：(a) 對齊**張芬芬五階梯 × Gioia**（文字化 ➔ 1st/2nd-Order 概念化 ➔ Aggregate 命題化 ➔ 圖表化 ➔ 理論化）；(b) 嚴謹區辨 CA（外顯計次）vs. 模版式混合 TA（意義組型）vs. GT；(c) 限兩層主題樹（3–5 主軸微命題 ➔ 次主題 ➔ In-vivo 原話，內建 `MR-L/M/H` 與 `SDT-17` 節點）；(d) 100% 採用台灣術語（研究參與者、實地筆記、譯碼／編碼、反面例證、深厚描述、信實度）。
2. **三步執行流程**：**Step 1** 典範診斷與 Miller & Crabtree 四模式路由；**Step 2** 建置四模組 CAQDAS 節點樹（A 文件變項、B 兩層實質樹＋定義＋索引、C 肢體停頓與隱喻、D 反面例證 `Ver_5.1.2 (-)` 與反身性）；**Step 3** 輸出 Gioia 對照表、張芬芬 `+/-` 命題檢核表與潘淑滿社會空間飽和矩陣（可選匯出 `.docx`/`.xlsx` 並附 `[檔案名稱](file:///...)` 連結）。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔後執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<產出檔>" --mode academic`；`EXIT_CODE=2` 強制內部重寫至 `EXIT_CODE=0`。
- 輸出 `.handoff_state.json` 並以 `invoke_subagent`（`skill-independent-auditor`）比對 `./references/GOLD_STANDARD.md`、產出檔與 `gate_report.json`（上限 3 次）。

## 5. [Human Decision Payload] 人類決策交付物
- 交付 **≤ 3 點摘要（含編碼樹主題數與飽和狀態）**、`gate_report.json` 通過數據、`VERDICT: PASS ✅`，以及下一步選項（匯出譯碼手冊／轉入 `tw-sped-academic-writer` 撰寫結果章節）。
