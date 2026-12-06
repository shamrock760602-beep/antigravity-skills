# GOLD STANDARD: Skill Repair

## 1. 修復與註冊紅線
- `manifest.json` 100% 通過 JSON 語法解析，目標 `Skill ID` 狀態為 `"status": "installed"`、`"disabled": false`、`"error": null`。
- 目標 `SKILL.md` 具備合法 YAML frontmatter（`name`、`description` 齊備）且行數與引用路徑皆有效。
- 未受影響之其他 Skill 註冊項目異動數 = 0。

## 2. 品質紅線
- 台灣繁體中文輸出比率 100%；`check_quality_gate.py --mode code` 回傳 `EXIT_CODE=0`。
