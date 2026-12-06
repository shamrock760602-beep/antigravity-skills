---
name: nextgen-3d-data-map-mv
description: "零依賴原生 WebGL 3D 地理地形數據地圖、垂直分層切片系統與 BPM 節拍同步程式 MV 生成器（零影片生成 AI）。當要求製作「3D 台灣/區域數據地圖」、「垂直分層切片/空間點雲可視化」、「門檻試算地圖」或「純程式碼 BPM 節拍音樂運鏡動畫 MV」時觸發。"
---

# NEXT GEN 3D 地理數據地圖與節拍同步程式 MV（Level 5）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動觸發**：要求製作 3D 台灣／區域數據地圖、垂直分層切片／空間點雲可視化、門檻試算地圖或純程式碼 BPM 節拍音樂運鏡動畫 MV 時觸發。
- **排程觸發（Unattended Mode）**：自動化重建底圖管線或回歸測試時，若 `verify_nextgen_webgl_harness.py` 與 `check_quality_gate.py` 全數通過，僅寫入 `.handoff_state.json` 日誌；僅在連續 3 次退回仍 `FAIL` 或 WebGL 驗收報錯時通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- 開工前必須以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/webgl-shaders-and-mv-playbook.md`（單檔範本：`./examples/taiwan_3d_slice_map_mv_demo.html`）。
- 必備輸入：地理區域範圍、分類維度清單（≥ 5 維度）、BPM 數值與輸出畫幅（`16:9` 橫式／`9:16` 直式）。若缺關鍵參數，立即停止並提出單選／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **宏觀管線與空間隱私脫敏**：以情境測驗＋二分搜尋演算法（Binary Search）推算個人門檻 PR（0–100）；採 Density-Weighted Spatial Jittering 結合 `twgeojson` 與人口密度網格灑點（維持 0 筆真實座標暴露，達成 k-anonymity）；高程與向量編譯為 `.bin.gz` 並於前端以 `DecompressionStream('gzip')` 解壓為 `Float32Array` 送入 VBO。
2. **原生 WebGL 著色器與垂直切片（0 外部 3D 函式庫）**：實作 `VS_TER`/`FS_TER`（預設 `5x` 高程、`0x–10x` 可調、西北斜射光、`uC`、`uFog`）、`VS_LINE`/`FS_FLAT`、`VS_PT`/`FS_PT`（`gl.POINTS` ＋ `smoothstep` 光暈 ＋ `aD` 延遲）與 `VS_STEM`/`FS_STEM`（`if (vC.a < 0.002) discard;`）；套用 PR 四段光譜（`#00e5ff` ➔ `#7c4dff` ➔ `#ff4081` ➔ `#ff3d00`）與切片孤立聚焦／Tilt-Shift。
3. **微觀 BPM 節拍同步運鏡（0 影片生成 AI）**：依 `60 / BPM` 綁定 `BEAT_CUE_SHEET` 與自寫 `mat4` 相機矩陣（`YAW0 = 55°`＋三次緩動 `ease(t)`），支援 `16:9` / `9:16` 即時重算；螢幕文字維持每秒 ≤ 6 個繁體中文字，採用 `Bebas Neue` + `Noto Sans TC` + `tabular-nums`。
4. **必備互動介面**：建置 ≥ 5 維度 Tabs、`zh`/`en` 與深淺色切換、右側切片清單（顯示 `N` 與中位數 PR）、Display Settings 面板、Beat Bar 與播放控制。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 交付前依序執行 10 點 WebGL 驗收腳本與通用機械門禁（可視需要透過 `invoke_subagent` `TypeName: "browser"` 實機檢查畫面）：
  `python "C:\Users\User\.gemini\config\skills\nextgen-3d-data-map-mv\scripts\verify_nextgen_webgl_harness.py" "<path_to_output.html>"`
  `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<path_to_output.html>" --mode code`
- 若任一腳本回傳 `EXIT_CODE=2` 或非 0 errors，系統自動退回重寫（上限 3 次迴圈）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor` 終審，獲 `VERDICT: PASS ✅` 方可結案。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：空間脫敏與二進制底圖規格、WebGL 著色器與切片維度數、BPM 運鏡與雙畫幅實測結果）、`verify_nextgen_webgl_harness.py` 與 `gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如部署靜態頁或調整 BPM Cue Sheet）。
