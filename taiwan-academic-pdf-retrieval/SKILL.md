---
name: taiwan-academic-pdf-retrieval
description: >-
  Use when retrieving, verifying, deduplicating, and archiving Chinese or English
  academic journal PDFs across OpenAlex, ERIC, UTaipei Library proxy (Airiti,
  EBSCOhost ERC, Taylor & Francis, SAGE), NCL PerioPath, TERIC, and institutional
  repositories, or when organizing scattered local literature into a manifest. Do
  NOT use for offline conversion of existing local PDFs (use local-pdf-to-markdown)
  or literature close reading.
---

# Taiwan Academic PDF Retrieval & Verification

本技能規範台灣中／英文學術文獻跨資料庫檢索、北市大（UTaipei）校外連線代理下載、`%PDF-` 實體檔頭機械驗證、本機多目錄去重與單一真相來源同步；通過驗證之 PDF 可直接交由 `local-pdf-to-markdown` 進行離線安全轉檔。

## 1. Local-First Scan & Safe Deduplication（本機先行與安全去重）
1. 發動網路下載前，先掃描 `Desktop`、`Downloads`、`Documents`、`.user_uploaded/` 與 `downloads/`，比對既藏文獻。
2. **機械驗證**：所有候選檔案須檢查檔頭 `b"%PDF-"` 與檔案大小 `> 20 KB`；若為無副檔名之有效 PDF（如 `pdf`、`pdf_1`），自動補齊 `.pdf` 副檔名。
3. **安全去重**：計算 SHA256 雜湊值；僅對 **100% 位元組相同** 之重複 PDF 執行刪除，不同檔案大小或版本者必須先列出清單交由使用者確認後再處理。

## 2. Retrieval Routing Hierarchy（跨庫檢索分級路由）
- **英文文獻**：OpenAlex OA / ERIC 全文直連 ➔ 臺北市立大學電子資源代理（`eresources.utaipei.edu.tw`：Taylor & Francis、SAGE、EBSCOhost ERC）。
- **中文文獻**：華藝北市大代理網域（`www-airitilibrary-com.eresources.utaipei.edu.tw`）➔ 國圖期刊網（`tpl.ncl.edu.tw`）OA 連結 ➔ 國教院 **TERIC**、高教知識庫（`ericdata.com`）、各校機構典藏與學報 OA。
- **門禁與無授權處置**：遇北市大 SSO 登入、額度限制（`402`）或人工驗證時立即暫停保留同一分頁請使用者協助；確認無數位授權或僅串流唯讀（如《植根雜誌》、《初等教育學刊》早期期數、`ERICdata showpdffile`）者標記為 `NDDS / 紙本調閱`。

## 3. Browser Download Integrity Check（瀏覽器下載完整性門禁）
- **嚴禁使用「另存網頁」**：必須明確點擊「下載全文 / Download PDF」按鈕並確認 `download.saveAs(...)` 之 `filePath` 非 `null`，且實體檔案通過 `%PDF-` 驗證方可計入已取得。

## 4. Windows PowerShell 5.1 & Downstream Handoff
- 批次核對與 Unicode 路徑腳本一律寫入 `scratch/*.py` 執行；驗證完成後同步歸檔至桌面專案、`downloads/` 與 `literature_manifest.csv`，並可無縫接軌 `local-pdf-to-markdown`（`pdf2md`）萃取全文進入 `close-reading-edu-tw`。
