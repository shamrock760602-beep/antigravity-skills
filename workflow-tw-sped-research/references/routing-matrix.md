# workflow-tw-sped-research 條件式路由決策矩陣 (Routing Matrix)

## 1. 主軌道分流規則 (Primary Track Triage)
- **Track A (質性與田野軌)**：
  - **觸發特徵**：含訪談錄音／逐字稿／田野筆記，或關鍵字含 `半結構式訪談`、`IEP會議觀察`、`家長經驗`、`教師知覺`。
  - **執行動作**：呼叫 `qualitative-data-analysis-tw`（預設跑基礎主題分析 TA + CAQDAS 四模組節點樹含反面例證）。**完全跳過**單一受試者統計。
- **Track B (特教單一受試者與教學介入軌)**：
  - **觸發特徵**：含學生表現數據、教學實驗紀錄，或關鍵字含 `單一受試者`、`基線期`、`處理期`、`維持期`、`A-B-A`、`多探試`、`介入成效`、`UDL教材應用`。
  - **執行動作**：立即載入 `references/track-b-single-subject-sped.md`，並可橋接 `workflow-sped-udl-material`。**完全跳過** `qualitative-data-analysis-tw`（嚴禁硬套張芬芬或 Gioia）。
- **Track C (精讀與文獻譜系軌)**：
  - **觸發特徵**：純 PDF 文獻群、政策文本，或關鍵字含 `文獻探討`、`系統性回顧`、`典範轉移`、`CRPD`。
  - **執行動作**：呼叫 `local-pdf-to-markdown` + `close-reading-edu-tw`（IMRaD 四色標註 + 樂詞網三維術語表 + `verify_quotes.py`）。
- **Track A + B (混合研究 Mixed Methods 三角檢證)**：
  - **觸發特徵**：同時具備介入量化數據與訪談逐字稿。
  - **執行動作**：先以 Track B 產出介入成效，再以 Track A 處理訪談（僅作為「社會效度 Social Validity」輔證，不掛載重型社會學理論），於 Step 3 `Evidence_Ledger.json` 進行三角檢證。

## 2. 理論濾鏡按需掛載 (`--lens` On-Demand Policy)
Track A 進階理論採「零預設、條件觸發」制：
- `--lens=gioia` (Gioia 雙層概念結構)：僅於建構新理論模型或組織變革研究時掛載。
- `--lens=chang` (張芬芬五階梯)：台灣教育學位論文或 TSSCI 要求交代本土編碼歷程時掛載。
- `--lens=pan` (潘淑滿社會空間飽和矩陣)：涉及跨場域（家庭×學校×社區／醫療）多方利害關係人時掛載。
- `--lens=sdt-ef` (SDT-17 / CLT / EF)：研究問題明確探討自主動機、認知負荷或執行功能時掛載。

## 3. Fast-Track（免專家會診直通車）判準
- **跳過 `get-more-perspectives`**：單篇文獻精讀摘要、撰寫研究工具與介入方案說明、整理初步編碼表或視覺分析數據表。
- **啟動 `get-more-perspectives`**：撰寫「綜合討論 (Discussion)」、跨文獻批判對話 (They Say / I Say)、或研究者口述跳躍想法需轉線性論證時（所有洞見必須綁定 `Evidence_Ledger.json` 中的證據 ID）。
