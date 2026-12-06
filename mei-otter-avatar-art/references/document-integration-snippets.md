# Mei Otter Avatar Art: Cross-Format & Multi-Ratio (16:9 / 4:3 / A4) Integration Guide

當呼叫 `generate_mei_borders.py` 或嵌入 `.pptx` / `.docx` / `.pdf` 時使用本文件；若需繪圖提示詞與色票細節請改讀 `./art-style-modules.md`。

---

## 1. PowerPoint (`.pptx`) 16:9 與 4:3 雙比例引擎呼叫範例

將 `C:\Users\User\.gemini\config\skills\mei-otter-avatar-art\scripts` 加入 `sys.path` 匯入 `generate_mei_borders as mei`（主題：`ocean_voyage` | `starry_galaxy` | `toba_daily` | `academic_salon` | `sakura_wagashi`）：

```python
import sys
sys.path.insert(0, r"C:\Users\User\.gemini\config\skills\mei-otter-avatar-art\scripts")
import generate_mei_borders as mei

prs, geom, colors = mei.configure_mei_deck(aspect_ratio="16:9", theme_key="ocean_voyage")  # 或 "4:3"
slide = prs.slides.add_slide(prs.slide_layouts[6])
mei.apply_mei_slide_frame(slide, frame_png_path, geom, colors, scrim_alpha_val=6000)
# 滿版出血插圖（mode: "full" | "left" | "right"）：
mei.add_mei_bleed_image(slide, img_path, cropped_out_png, geom, mode="right")
```

- **版面座標（`geom`）**：`16:9`（`13.333x7.5 in`，`MARGIN_X=0.8`，三欄寬 `3.6"`）；`4:3`（`10.0x7.5 in`，`MARGIN_X=0.6`，三欄寬 `2.7"`）。
- **色票字典（`mei.THEME_PALETTES[theme_key]`）**：含 `primary_hex`, `secondary_hex`, `accent_hex`, `bg_hex`, `primary_rgb`, `secondary_rgb`, `accent_rgb`, `bg_rgb`, `tint_rgb`, `text_dark_rgb`。

---

## 2. Word (`.docx`) 多主題邊框與 Mei 助教提示框呼叫範例

```python
import docx
doc = docx.Document()
mei.apply_mei_theme_border(doc, theme_key="academic_salon")  # 雙線邊框 + 1.0" 邊界
mei.add_mei_theme_callout(doc, badge_png_path, title_text, body_text, theme_key="academic_salon")
# 左欄 1.15" 放 0.85" 徽章、右欄 5.35" 放內文，自動設 w:cantSplit 防跨頁斷裂
```

---

## 3. PDF (`.pdf`) A4 直向、16:9 與 4:3 `@page` 邊框背景設定

- **A4 直向講義（配 `mei_border_<theme>_a4.png`）**：
  `@page { size: A4; margin: 25mm 22mm; background: var(--bg) url("data:image/png;base64,...") no-repeat center center / 100% 100%; }`
- **16:9 寬螢幕 PDF（配 `mei_frame_<theme>_16x9.png`）**：
  `@page { size: 338.67mm 190.5mm; margin: 0; background: var(--bg) url("data:image/png;base64,...") no-repeat center center / 100% 100%; @bottom-right { content: none; } }`
- **4:3 平板講義 PDF（配 `mei_frame_<theme>_4x3.png`）**：
  `@page { size: 254mm 190.5mm; margin: 0; background: var(--bg) url("data:image/png;base64,...") no-repeat center center / 100% 100%; @bottom-right { content: none; } }`
