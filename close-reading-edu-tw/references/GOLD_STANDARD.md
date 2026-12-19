# 黃金範本基準：SSCI 期刊三層研究員精讀與動態導讀（GOLD_STANDARD）

## 1. 三層研究員精讀架構（收斂不疊加）
- **Layer 1：字面與證據錨定（防裝懂基礎）**
  - **核心拆解**：產出 3–5 組 RQs、台灣 Critical Case 定位與 10 句話 BLUF 摘要；**樂詞網三維辨析表**（母理論譜系 × 國教院／2023《特教法》標準譯名 × 橫向易混淆邊界）；**IMRaD 四色雙軌文章猜測**（🟨`I`/🟦`L`/🟩`M`/🟥`R/D`，區分「🌱 師資生軌」與「🔬 碩博士軌」）；以及三欄精譯對照表（IMRaD 標籤｜台灣繁中精譯｜英文原文關鍵句與粗體構念）。
  - **防裝懂關卡時序與逃生門（僅 `mode: study` 啟用）**：產出上述 L1 結構化筆記後**暫停輸出 L2／L3**，請使用者用自己的 3 句話（RQ／方法流程／主要發現）回覆驗證，確認或糾偏後再解鎖展開 L2／L3；若使用者輸入 `skip`、指定 `--no-gate` 或為 `mode: pipeline`，則立即放行直出 L2／L3。
- **Layer 2：邏輯骨架與審稿防禦戰術（按需讀取 `tactical-blueprint-protocol.md`）**
  - 依 `./references/tactical-blueprint-protocol.md` 精選 **3–5 個高槓桿佈局節點**，套用封閉式標籤 `T1–T5`，遵守「僅第 3 欄使用雙引號短引、第 5 欄 `[Slot]` 嚴禁雙引號改用反引號」與「中／英文分流」規範。
- **Layer 3：學術戰場定位卡（`BATTLEFIELD_CARD` JSON — 1:1 對齊 `ledger_tc.json`）**
  - 將典範轉移三代譜系與對話關係收斂為文末固定 **JSON 區塊**（鍵名 1:1 相容 `ledger_tc.json["battlefield_cards[]"]`）：
```json
{
  "citekey": "<AuthorYearKeyword>",
  "paradigm_generation": "<第一代醫療缺陷 | 第二代策略訓練 | 第三代社會文化/CRPD | 跨代整合>",
  "standing_on_shoulders": [
    { "target": "<Author (Year) 或學派>", "mechanism": "<承接其理論／工具／方法>" }
  ],
  "challenging_or_revising": [
    { "target": "<Author (Year) 或主流假設>", "claim": "<指出其盲點或反證>" }
  ],
  "exploitable_gaps": [
    {
      "dimension": "<延伸 | 細緻化 | 修正挑戰>",
      "gap_statement": "<具體情境、對象（如台灣特教現場）、變項或方法學破口>",
      "evidence_anchor": "<Discussion/Limitation P# (p. N)>"
    }
  ]
}
```

## 2. 腳本與量化紅線
- **引文與錨點零編造**：逐字引文與 L2 短引 100% 源自原文且附 `(Author, Year, p. N)`；英文 PDF 須通過 `verify_quotes.py` 核對（`[Slot]` 範本零誤報），中文 PDF 標註 `zh-TW_paper: skip_english_verify_quotes` 並核對頁碼。
- **台灣繁體中文基準**：禁用詞匹配次數 = 0。
