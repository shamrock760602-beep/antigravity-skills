# AI 音樂轉譜演算法、5 級鋼琴改編與無損匯出規範

## 1. 安全與架構邊界 (Guardrails)
- **Local-First 隱私與零追蹤**：音訊解碼（Web Audio API `decodeAudioData`）、頻譜分離、音高偵測與 MIDI/MusicXML/PDF 匯出優先於瀏覽器本地完成；維持 0 個第三方廣告追蹤碼（如 `fbevents.js`、`bat.js`、`tiktok/analytics`）。
- **後端防護（若含 API）**：上傳音訊強制白名單檢查（`.mp3`, `.wav`, `.flac`, `.m4a`, `.ogg`, `.mid`, `.musicxml`）與檔案大小上限；模型／Provider 限白名單（`demucs`, `basic-pitch`），一律使用參數陣列執行（`shell=False`）。
- **記憶體防護**：高解析度樂譜圖／PDF 匯出須限制單頁 Canvas 像素上限，並於繪製後呼叫 `URL.revokeObjectURL`。

## 2. 音源分離與 4 聲部拆解細節
- **10 軌 Stems 萃取模式**：
  - `auto` / `multi-inst`：10 軌混合（Piano, Guitar, Bass, Strings, Winds, Brass, Sax, Synth, Vocals, Drums）。
  - `lead-vocal`：Mid/Side 中置人聲萃取 ＋ 220–3400 Hz 共振峰濾波。
  - `accompaniment`：側向聲場與低頻根音。
  - `isolate-inst`：依目標樂器套用基頻邊界與泛音遮罩。
- **流行音樂 4 聲部拆解**：
  1. `Voice 1 / Staff 1`（主旋律）：最高音域包絡線與人聲／主奏旋律。
  2. `Voice 2 / Staff 1`（副旋律內聲部）：主旋律下方三度／六度之 `harmonyVoice`（僅保留跨音高變化點或強拍 1、3 支撐音）。
  3. `Voice 3 / Staff 2`（左手低音律動）：預設採單音根音／五度音行進（Monophonic Bass），切至 `chord-mode` 時展開柱式三和弦。
  4. `Voice 4`（節奏律動）：追蹤高頻瞬態（Transient Flux）與鼓點重音。

## 3. 時值合併、5 級改編與自動指法 (`1–5`)
- **時值合併**：正拍（`u % 2 === 0`）與緊鄰反拍同音高且無重音瞬態時，自動合併為四分音符（`units = 2`）或附點四分音符（`units = 3`）；保留反拍跨越拍線之切分音 `♪ ♩ ♪`（`u % 2 === 1 && rem === 2` 維持完整四分音符），確保 0 首整首切碎成八分音符。
- **5 級鋼琴改編 (`difficultyLevel`)**：
  - `Lv.1 初學`：純四分／二分骨幹旋律 ＋ 左手每小節第 1 拍單音根音。
  - `Lv.2 簡單`：四分＋八分主旋律 ＋ 左手第 1、3 拍二分單音根音。
  - `Lv.3 標準（預設）`：四分＋八分混成與切分音 ＋ 左手單音根音與五度經過音。
  - `Lv.4 進階`：加入右手內聲部和聲 ＋ 左手 Root-Fifth-Octave 單音八分分解。
  - `Lv.5 原曲演奏級`：16 分音符裝飾音與多聲部張力完整保留。
- **自動指法**：右手上行優先 `1-2-3-1-2-3-4-5` 穿指、下行 `5-4-3-2-1-3-2-1`，大跨度（≥ 5 半音）切 `1` 與 `4`/`5`，黑鍵優先長指 `2/3/4`；左手根音用 `5`/`4`、五度用 `2`、高八度用 `1`。

## 4. 跨軟體無損匯出規範
- **SMF Format 1 多軌 MIDI（`.mid`）**：`TPQN = 480`；Track 0 寫曲名（`0xFF 0x03`）、速度（`0xFF 0x51`）、拍號（`0xFF 0x58`）；Track 1 右手（含 `CC64` 延音踏板）；Track 2 左手低音。同時間戳事件排序時，Note Off（`0x80` 或 `vel=0`）必須排在 Note On（`0x90 vel>0`）之前，防止同音連彈吞音。
- **MusicXML 4.0（`.musicxml`）**：`score-partwise`（`<divisions>4</divisions>`）；鋼琴大譜表 `<staves>2</staves>`（G2 與 F4 譜號）；先寫 `<staff>1</staff>`（Voice 1/2），再以 `<backup><duration>16</duration></backup>` 退回小節起點寫 `<staff>2</staff>`（Voice 3）；音高與 `<transpose>` 保持單一真實來源；和弦 `<harmony>` 使用標準 `<kind>major</kind>`，並寫入 `<pedal/>` 與 `<fingering>` 標記。
