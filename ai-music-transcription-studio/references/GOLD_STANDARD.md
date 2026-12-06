# GOLD STANDARD: AI Music Transcription Studio

## 1. 架構與隱私紅線
- 瀏覽器本地解碼優先，第三方追蹤腳本數量 = 0。
- 後端白名單檢查涵蓋所有上傳音訊副檔名與模型名稱，`shell=False`。
- 單頁 Canvas 匯出受像素上限保護且呼叫 `URL.revokeObjectURL`。

## 2. 音樂邏輯與匯出量化標準
- 4 聲部結構完整，時值合併後「全八分音符切碎」段落數 = 0。
- `difficultyLevel`（`Lv.1`–`Lv.5`）與自動指法（`1–5`）完整對應。
- SMF Format 1 MIDI 具備 `TPQN=480` 且同時間戳 Note Off 排序於 Note On 之前。
- MusicXML 4.0 通過 `<staves>2</staves>`、`<backup>` 對齊與標準 `<kind>` 驗證。
