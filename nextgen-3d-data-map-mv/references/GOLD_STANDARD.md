# GOLD STANDARD: NextGen 3D Data Map & Beat-Synced MV

## 1. 架構與隱私紅線
- 外部 3D 函式庫（Three.js / Mapbox / D3.js）依賴數量 = 0；影片生成 AI 依賴數量 = 0。
- 真實個人座標記錄與暴露數量 = 0（100% 經 Density-Weighted Spatial Jittering 脫敏）。
- WebGL 四大著色器套件、PR 四段連續光譜與 ≥ 5 維度垂直切片互動介面完整運作。

## 2. 編舞與驗收紅線
- 螢幕文字停留速率維持每秒 ≤ 6 個繁體中文字，數值全面套用 `tabular-nums`。
- `verify_nextgen_webgl_harness.py` 驗收錯誤數 = 0，且 `check_quality_gate.py --mode code` 回傳 `EXIT_CODE=0`。
