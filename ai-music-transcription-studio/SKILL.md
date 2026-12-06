---
name: ai-music-transcription-studio
description: "AI 音樂轉譜與音源分離系統：MP3/WAV 轉五線譜/簡譜/TAB/MIDI/MusicXML、Demucs 音源分離、5 級鋼琴改編與互動鋼琴捲軸。當要求「採譜」、「音源分離」、「樂譜轉換」、「鋼琴改編」或「音樂可視化」時觸發。"
---

# AI 音樂轉譜與音源分離系統（Level 5 Studio）

## 1. [Trigger & Schedule] 觸發與排程介面
- **手動觸發**：使用者要求採譜、音源分離、五線譜／簡譜／TAB／MIDI／MusicXML 轉換、5 級鋼琴改編或互動鋼琴捲軸可視化時觸發。
- **排程觸發（Unattended Mode）**：批次轉譜與品質巡檢時，若 `check_quality_gate.py` 全綠燈且 MIDI/MusicXML 驗證通過，僅寫入 `.handoff_state.json` 日誌；僅在連續 3 次退回仍 `FAIL` 或轉譜異常時通報人類。

## 2. [Input Contract] 輸入契約與黃金範本
- 開工前必須以 `read_file` 讀取 `./references/GOLD_STANDARD.md` 與 `./references/transcription-and-export-spec.md`。
- 必備輸入：音訊／樂譜來源格式（`.mp3`, `.wav`, `.flac`, `.m4a`, `.ogg`, `.mid`, `.musicxml`）、目標分離模式（`auto` / `multi-inst` / `lead-vocal` / `accompaniment` / `isolate-inst`）與鋼琴難度（`Lv.1`–`Lv.5`，預設 `Lv.3`）。若缺關鍵參數，立即停止並提出單選／多選確認單。

## 3. [Execution SOP] 標準執行程序
1. **Local-First 安全與記憶體護欄**：優先以 Web Audio API `decodeAudioData` 於瀏覽器本地解碼與演算（0 第三方廣告追蹤碼）；後端若含 API 須強制副檔名與模型白名單（`demucs`、`basic-pitch`）且 `shell=False`；高解析度 Canvas／PDF 匯出限制單頁像素上限並於繪製後呼叫 `URL.revokeObjectURL`。
2. **音源分離與 4 聲部拆解**：依指定模式萃取 10 軌 Stems，並拆解為 Voice 1 主旋律、Voice 2 副旋律（下方三／六度 `harmonyVoice`）、Voice 3 左手單音根／五度低音（`chord-mode` 始展開三和弦）及 Voice 4 瞬態節奏。
3. **時值合併與 5 級鋼琴改編**：正拍（`u % 2 === 0`）與緊鄰反拍同音高無重音瞬態時合併為四分或附點四分音符（保留 `u % 2 === 1 && rem === 2` 切分音，保持 0 首全八分音符切碎），套用 `Lv.1`–`Lv.5` 改編與自動指法（`1–5`）。
4. **互動鋼琴捲軸與無損匯出**：建構含可拖曳 Timeline Scrubber、Lookahead 游標、左右手分色與切換鈕之鋼琴捲軸；依 `transcription-and-export-spec.md` 匯出 SMF Format 1 MIDI（`TPQN=480`、Note Off 優先於同時間戳 Note On）與 MusicXML 4.0（`<divisions>4</divisions>`、`<staves>2</staves>`）。

## 4. [Independent Audit Gate] 獨立退回檢查迴圈
- 存檔或交件前，執行機械門禁檢查：
  `python "C:\Users\User\.gemini\config\skills\skill-independent-auditor\scripts\check_quality_gate.py" "<成品路徑>" --mode code`
- 若 `EXIT_CODE=2`，系統自動退回重寫（上限 3 次迴圈）；通過後將 `GOLD_STANDARD.md`、成品與 `gate_report.json` 透過 `.handoff_state.json` 交由 `skill-independent-auditor`（`invoke_subagent`）執行終審，獲 `VERDICT: PASS ✅` 方可結案。

## 5. [Human Decision Payload] 人類決策交付物
- 摘要（≤ 3 點：音源分離軌道與難度等級、時值合併與指法結果、匯出格式驗證）、`gate_report.json` 通過數據、`VERDICT: PASS ✅` 結論，以及明確下一步拍板選項（如試聽微調或正式發佈）。
