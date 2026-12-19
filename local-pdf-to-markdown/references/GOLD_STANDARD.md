# GOLD_STANDARD: 本機離線文件轉 Markdown（`pdf2md`）規範基準

## 1. 資安與隔離環境基準
1. **100% 本機離線執行**：執行轉檔一律使用 `--offline` 參數（設定 `HF_HUB_OFFLINE=1` 與 `TRANSFORMERS_OFFLINE=1`），確保機密文獻、訪談逐字稿或研究資料零雲端外流。
2. **專屬環境呼叫**：一律呼叫全域指令 `pdf2md`（綁定獨立 Python 3.11.18 環境），嚴禁改用系統全域 `python` 執行。

## 2. 引擎分流與轉檔品質基準
1. **智慧引擎分流（`auto`）**：文字可複製之原生數位 PDF 由 `pymupdf` 快速轉換；掃描檔、字數過少或複雜表格／Office 檔案（`.docx`、`.pptx`、`.xlsx`、`.html`）自動或指定切換 `-e docling --offline` 深度解析。
2. **輸出結構與編碼**：產出之 `.md` 檔案須採 UTF-8 編碼，完整保留章節標題階層、表格結構與頁碼／段落可追溯性；批次轉檔（`-r -o`）須完整保留相對子目錄結構，不得覆寫原始輸入檔。
3. **工具定位豁免聲明**：本模組屬純 CLI 前處理轉檔工具，產出物為原始素材之 Markdown 複本（非學術論述正文），進入下游精讀或寫作階段時，仍須由 `close-reading-edu-tw`、`academic-strict-grounding` 與 `check_quality_gate.py` 接續執行內容與學術門禁檢核。
