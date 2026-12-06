# Mei Otter Avatar Art: Five Theme Modules & Five Art Style Engines

本參考文件提供鳥羽水族館（Toba Aquarium）22 歲傳奇阿拉斯加海獺「Mei（メイ／小梅）」的完整角色核心提示詞、五大主題模組色票與場景詞，以及五大美術風格提示詞矩陣。

---

## 1. 角色核心特徵提示詞（Character Core Prompt）

在所有 AI 繪圖生成（`image-generator`）提示詞中，必須包含以下角色核心錨點，確保繪出的是鳥羽水族館高齡 22 歲的阿拉斯加海獺 Mei，而非河水獺（River Otter）：

```text
Chibi Q-version 22-year-old Alaskan sea otter Mei from Toba Aquarium (Enhydra lutris), fluffy creamy silver-white face and chubby cheeks, warm dark cocoa-brown body and flippers, round expressive dark eyes with bright catchlights, diamond-shaped black nose with a tiny faint pink scar mark on the tip, short cute white whiskers, floating happily on her back
```

---

## 2. 五大主題模組色票與場景提示詞（Five Theme Modules）

| 主題模組代碼 | 中文名稱 | 主色 (`Primary`) | 次要色 (`Secondary`) | 強調色 (`Accent`) | 金色點綴 (`Gold`) | 淺底色 (`Canvas BG`) | 招牌動作 (`Pose`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ocean_voyage` | 海洋生物遨遊 | `#0A5C75` | `#48B5C4` | `#F28482` | `#F6BD60` | `#F4FBFD` | 雙掌抱扇貝 (`shell`) |
| `starry_galaxy` | 星河海獺 | `#14183E` | `#7B5EA7` | `#F7C873` | `#FFDF94` | `#F6F4FB` | 雙掌抱發光海星 (`star`) |
| `toba_daily` | 鳥羽日常 | `#1B4965` | `#62B6CB` | `#E07A5F` | `#E9C46A` | `#FAF6F0` | 抱臉賣萌 (`cheek_squish`) |
| `academic_salon` | 博學海獺書房 | `#1F3A3D` | `#6B9080` | `#D49A45` | `#E5B869` | `#FBF8F1` | 戴圓框眼鏡抱臉 (`cheek_squish` + `glasses`) |
| `sakura_wagashi` | 和風真珠青海波 | `#283845` | `#7A9A8B` | `#D86C70` | `#EECDA0` | `#FCF9F5` | 雙掌抱真珠扇貝 (`shell`) |

### 各模組場景提示詞片段（Scene Prompts）

1. **`ocean_voyage`（海洋生物遨遊）**：
   - `swimming joyfully in a sunlit coral reef lagoon alongside translucent moon jellyfish (Aurelia aurita), a gentle dugong (Serena), spotted garden eels, pastel sea stars, purple scallop shells, and shimmering water bubbles`
2. **`starry_galaxy`（星河海獺）**：
   - `floating serenely on a cosmic nebula sea reflecting the Milky Way galaxy, holding a glowing golden sea star and crescent moon on her belly, surrounded by golden constellation lines, bioluminescent jellyfish, and stardust bubbles`
3. **`toba_daily`（鳥羽日常與冰塊派對）**：
   - `floating in the crystal-clear polar sea pool at Toba Aquarium surrounded by crushed ice cubes, holding her favorite mini red traffic cone and a purple scallop shell, playful splashes and joyful aquarium atmosphere`
4. **`academic_salon`（博學海獺書房）**：
   - `wearing vintage round gold-rimmed scholar glasses, floating cozily amidst floating antique hardcover books, a magnifying glass, kelp leaf bookmarks, scallop shell notebooks, and warm amber lantern light`
5. **`sakura_wagashi`（和風真珠與青海波）**：
   - `floating gracefully on calm Ise-Shima waves patterned with traditional Japanese Seigaiha wave motifs, holding a lustrous Mikimoto pearl inside a scallop shell, surrounded by floating pink sakura petals and wagashi sweets`

---

## 3. 五大美術風格引擎（Five Art Style Engines）

生成插圖時，將「角色核心特徵 + 主題場景詞 + 美術風格詞」組合，並在結尾加上 `clean composition, text-free: no words, no letters, no numbers, no labels, no watermarks`：

1. **`watercolor_storybook`（日系溫暖水彩繪本風）**：
   - `Japanese warm watercolor storybook illustration, soft transparent watercolor washes on cold-press textured paper, gentle pastel ink outlines, warm healing light`
2. **`flat_vector_kawaii`（現代扁平向量貼圖風）**：
   - `Japanese aquarium official merchandise kawaii flat vector illustration, clean crisp dark outlines, vibrant harmonious cel-shaded color blocks, 2-head chibi mascot proportion`
3. **`luminous_fantasy`（奇幻發光星彩厚塗風）**：
   - `Dreamy bioluminescent fantasy digital painting, soft glowing particle bokeh, rich atmospheric lighting, delicate fluffy fur brushstrokes, magical iridescent highlights`
4. **`ukiyo_woodblock`（現代和風浮世繪版畫風）**：
   - `Modern Japanese Ukiyo-e woodblock print aesthetic, decorative Hokusai-inspired wave linework, subtle washi paper texture, gold leaf accents, mineral pigment palette`
5. **`pastel_chalk_pop`（粉彩蠟筆童趣手繪風）**：
   - `Warm pastel chalk and colored pencil hand-drawn illustration, soft tactile crayon grain, rounded friendly shapes, gentle low-arousal sensory-friendly palette suitable for UDL educational materials`
