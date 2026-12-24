---
name: local-pdf-to-markdown
description: "使用本機全域離線工具 `pdf2md`（uv + Python 3.11.18，整合 PyMuPDF4LLM 與 Docling 雙引擎）將 PDF、DOCX、PPTX、XLSX、HTML 安全轉換為 Markdown。當使用者要求「PDF 轉 Markdown」、「離線轉檔」、「掃描檔 OCR 轉 MD」、「批次轉文件為 Markdown」或「安全不外流讀取 PDF 內容」時觸發。不適用於線上文獻檢索下載（改用 taiwan-academic-pdf-retrieval）或學術內容精讀與寫作。"
---

# Local PDF to Markdown (`pdf2md`)

本機已建置 100% 離線文件轉 Markdown 全域指令 `pdf2md`（安裝於 `C:\Users\User\.local\bin\pdf2md.exe`，原始碼位於 `C:\Users\User\tools\pdf2md\`，由 `uv` 鎖定於獨立 Python 3.11.18 環境執行，不依賴任何外部雲端 API）。

## 1. 觸發時機
- 使用者要求將本機 PDF、Word（`.docx`）、簡報（`.pptx`）、試算表（`.xlsx`）或網頁（`.html`/`.htm`）轉成 `.md` 檔案。
- 使用者需要讀取長篇／複雜排版 PDF 內容，且強調**資料不可上傳第三方雲端 API（資安／機密文件）**。

## 2. 執行指令規範
於 PowerShell 或 CMD 直接呼叫全域指令 `pdf2md`：

```powershell
# 預設智慧模式（原生數位 PDF 用 PyMuPDF4LLM 秒轉；字數過少/掃描檔自動切換 Docling OCR）+ 強制離線
pdf2md "<輸入檔案或資料夾路徑>" --offline

# 強制純演算法極速模式（僅限文字可複製之原生 PDF，零 AI 模型）
pdf2md "<輸入檔案.pdf>" -e pymupdf

# 強制 Docling 深度解析（掃描檔 OCR、複雜表格、DOCX/PPTX/XLSX/HTML）
pdf2md "<輸入檔案>" -e docling --offline

# 資料夾批次遞迴轉換並指定輸出目錄（保留相對子目錄結構）
pdf2md "<輸入資料夾>" -r -o "<輸出資料夾>" --offline
```

## 3. 參數說明與資安守則
- `--offline`：強制設定 `HF_HUB_OFFLINE=1` 與 `TRANSFORMERS_OFFLINE=1`，禁止 `Docling` 發出任何 HuggingFace 網路請求（模型權重已快取於 `C:\Users\User\.cache\huggingface\hub`）。
- `-e {auto,pymupdf,docling}`：引擎選擇，預設 `auto`。
- `-o <路徑>`：指定輸出 `.md` 檔名或輸出資料夾；未指定時預設輸出至原檔案同目錄（同名 `.md`）。
- `-r` / `--recursive`：輸入為資料夾時遞迴搜尋子資料夾。
- **系統相容性提醒**：本機系統預設為 Python 3.15.1 且無 NVIDIA CUDA GPU；切勿改用系統全域 `python` 執行，一律呼叫 `pdf2md`（已綁定 Python 3.11.18 隔離環境）以確保 PyTorch / ONNX / PyMuPDF 穩定運行。
