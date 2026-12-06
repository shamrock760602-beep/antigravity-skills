# Mapping Manifesto 輸出範本與潔淨度規範

## 1. 標準 Mapping Manifesto 輸出格式
```markdown
# Mapping Plan: `album`
* **Anchor Source Table**: `cd`
* **Join Paths & Optimization**:
  * `cd` JOIN `band` ON `cd.artist = band.name` (validate 1:1 / M:1; Large-to-Small broadcast candidate)

### Field Mappings
| Target Field | Source Field / Logic | Mapping Type | Rationale / Transformation Details |
| :--- | :--- | :--- | :--- |
| `album.name` | `cd.name` | Direct | Direct semantic match |
| `album.tracks` | `ARRAY_AGG(track.name)` | Aggregated | Collapses 1:N track IDs via `cd.numbers` |
```

## 2. 欄位潔淨度與實證對齊細則
- **嚴格實證**：僅引用 `SOURCE_SCHEMAS` 已驗證欄位與型別；標記欄位為未對應前須窮舉搜尋所有來源資料表。
- **非空防護**：`Nullable` 缺口可明確設為 `NULL` 或預設值；`NOT NULL` / `REQUIRED` 缺口一律以推導值、唯一 ID 或合法非空預設值（如 `'UNKNOWN'` / `0`）填補，維持 0 筆 `NULL` 寫入 `NOT NULL` 欄位。
- **通用潔淨轉換**：將 `"NULL"` / `"None"` / `"N/A"` / 空白字串正規化為 `NULL`；修剪前後空白；統一編碼大小寫；將時間戳解析為 ISO-8601 / `TIMESTAMP` 並驗證 `start_time <= end_time`；對 `DECIMAL` / `BOOLEAN` 加上安全轉型防護。
- **核准閘門**：取得使用者對 Mapping Manifesto 的明確核准後，始得生成任何 ETL/ELT 轉換程式碼。
