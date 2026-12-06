---
name: apple-keynote-gsap-deck
description: "Apple Keynote 與國際研討會 GSAP 互動簡報/Marp 生成器，支援 7+1 種風格切換、學術認知降載(CLT)、純程式碼 Motion Graphics 與單頁 16:9 HTML 動態簡報。當要求「Apple Keynote 簡報」、「GSAP 互動簡報」、「Marp 學術簡報」、「7+1 風格切換」或「賽博蓮花/動態圖形 Motion Graphics」時觸發。"
---
# Apple Keynote GSAP Deck & 7+1 Interactive Presentation Engine
## 1. [Trigger & Schedule] 觸發與排程介面
- **手動／排程觸發**：要求建立 Apple Keynote／GSAP／Marp 簡報、7+1 風格切換或 Motion Graphics 時啟動；排程巡檢通過僅寫入 `.handoff_state.json`，連續 3 次 `FAIL` 始通報人類。
## 2. [Input Contract] 輸入契約與黃金範本
- **參數與範本**：開工先 `read_file` `./references/GOLD_STANDARD.md`、`./references/seven-design-languages-and-gsap-guide.md`；學術與機械動畫加讀 `./references/academic-and-motion-graphics.md`（範本 `./examples/motion-graphics-and-gsap-handout.html`、`./examples/cyber_lotus.html`）。必備：主題受眾、預設視覺語言（01–07 或 +1 CLT）、環境（GSAP 3 CDN 或離線原生 JS）；缺參即停機提單確認。
## 3. [Execution SOP] 標準執行程序
1. **規劃三要素**：鎖定 7+1 視覺風格、技術框架（HTML5 + SVG/Canvas + GSAP 3.12.5 CDN 或離線原生 JS Timeline）與 `-0.35s` 至 `-0.80s` 緊湊時間流。
2. **建置五大 GSAP 發表會機制**：
   - `slideTimelines[]` 獨立時間軸（換頁暫停前頁並 `restart()` 目標頁）＋ `#shared-continuum-beam` 與 `morphSharedBackdrop(slideIndex)` 跨頁轉場。
   - Clip-Path 遮罩裁切揭示（`inset(100% 0% 0% 0%) -> inset(0%)`、`power4.out`、`scale: 1.16 -> 1`）。
   - 1D 交錯（`0.14–0.20`）與 2D 矩陣中心擴散（`grid: [4, 8], from: 'center'`、`back.out(1.8)`）。
   - 物理緩動分級（`power4.out` / `power2.inOut` / `back.out(1.6)` / `expo.out`）＋ `tabular-nums` 等寬計數器。
3. **建置 16:9 舞台與 HUD 控制列**：實作 `aspect-ratio: 16 / 9` 舞台、7+1 Style Switcher（含 `+1` 單頁 `<= 50` 字 CLT 極簡）、`←/→`、`Space`、`R`、`F`、Timeline Scrubber（`tl.pause()`）與 `0.75x / 1.0x / 1.5x` 倍速。
## 4. [Independent Audit Gate] 獨立退回檢查迴圈
1. 執行 `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<output.html>" --mode udl`（`EXIT_CODE=2` 自動退回修正）。
2. 輸出 `.handoff_state.json`，交由零歷史記憶 `skill-independent-auditor` 比對 `GOLD_STANDARD.md`、成品與 `gate_report.json`（上限 3 次），並視需要以 `browser` 實機驗收。
## 5. [Human Decision Payload] 人類決策交付物
- 提供 clickable `[檔案名稱](file:///...)` 連結、`gate_report.json` 通過摘要（≤ 3 點），以及切換預設風格或匯出補充講稿之選項。
