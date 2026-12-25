# 🎒 Antigravity 技能工具箱使用手冊（v5.3.1 國中生也能看懂版）

歡迎來到這套 **AI 技能工具箱（`antigravity-skills`）**！

你可以把它想像成**玩 RPG 遊戲的冒險小隊**：
如果什麼事都叫 AI「自由發揮」，它有時會忘記步驟、講錯術語、甚至亂改檔案。
所以我們把複雜任務用 **「工作分析法（Task Analysis）」** 拆成一小步、一小步，做成 **2 位總管隊長（Workflows）＋ 14 位專長隊員（Skills）**，需要哪一招就叫哪一位上場！

> **版號與隱私提醒**：目前正式版本為 **`v5.3.1-level5-hardened`**（早期倉庫頁首若仍顯示 `v3.0` / `Private backup`，請依 Git Tag 與本手冊為準）。若你打算 Fork 本倉庫並放進個人寫作範例或本機路徑，**請先將你的倉庫設為 Private（私人）**。

---

## 1. 先認識你的小隊（2 位隊長 ＋ 14 位隊員）

### 👑 2 位總管隊長（遇到大任務，叫他們帶隊）
| 隊長名稱 | 一句話介紹 | 什麼時候叫他？ |
| :--- | :--- | :--- |
| `workflow-tw-sped-research` | **特教學術研究隊長** | 要從「找論文」一路做到「精讀、分析、寫稿、審稿」整套大作業時 |
| `workflow-pstack-dev` | **軟體開發隊長** | 要從零做出一個網頁或小工具，而且希望安全、有備份、不會做壞時 |

### 🧰 14 位專長隊員（小任務直接點名單一隊員）

#### A. 讀書與研究組（9 位）
| 隊員名稱 | 國中生白話版介紹 | 適合哪一小步？ |
| :--- | :--- | :--- |
| `taiwan-academic-pdf-retrieval` | **圖書館小幫手** | 上網找論文 PDF、檢查檔案有沒有壞掉、刪掉重複的檔案 |
| `local-pdf-to-markdown` | **離線翻譯機** | 把 PDF / Word / PPT 安全轉成純文字筆記（檔案不外傳） |
| `close-reading-edu-tw` | **重點讀書達人** | 幫你把一篇英文或中文論文拆成三層重點，還會做導讀簡報 |
| `qualitative-data-analysis-tw` | **訪談整理大師** | 把一堆聊天逐字稿分類貼標籤，找出大家真正在意的主題 |
| `academic-strict-grounding` | **查證糾察隊** | 盯著 AI **不准瞎掰**，每一句話都要附頁碼和原文出處 |
| `get-more-perspectives` | **五人智囊團** | 派 5 位不同立場的專家幫你挑毛病，看你的想法有沒有漏洞 |
| `match-my-writing-style` | **專屬潤稿教練** | 把草稿改寫成穩重、不誇大、道地台灣繁體中文的學術語氣 |
| `taiwan-edu-journal-reviewer` | **嚴格紅字老師** | 用四色標記抓出文章結構問題與 AI 罐頭語氣，給修改示範 |
| `academic-borderless-critique-deck` | **簡報美編小哥** | 把已經查證過的評析筆記＋原圖，做成清爽的淡藍色 16:9 簡報 |

#### B. 寫程式與系統管家組（5 位）
| 隊員名稱 | 國中生白話版介紹 | 適合哪一小步？ |
| :--- | :--- | :--- |
| `pm-boundary-governance` | **工地監工** | 幫網頁專案分好資料夾、做好備份與版號，避免把整個網站改壞 |
| `managing-python-dependencies` | **工具盒整理師** | 安裝 Python 套件時放進專屬盒子（虛擬環境），不弄亂電腦 |
| `universal-launcher` | **一鍵啟動按鈕（僅限 Windows）** | 幫專案做出不會變亂碼的 `launch.bat`，點兩下就能開起來 |
| `skill-independent-auditor` | **獨立黑臉裁判** | 先跑機械腳本檢查，再切斷記憶重新驗收成品；不合格最多退回 3 次，**第 3 次仍未過就交給人類決定** |
| `skill-repo-governance` | **倉庫管理員** | 定期檢查所有 Skill 有沒有斷掉的連結、安全掃描並備份到 GitHub |

---

## 2. 怎麼用？（工作分析法：把大任務拆成小步驟）

### 情境一：我要做一份「論文報告／學術研究」（完整分支流程）
```mermaid
flowchart LR
    S0["0. 找論文＋離線轉檔"] --> S1{"1. 任務分流"}
    S1 -->|"質性 Track A"| TA["qualitative-data-analysis-tw"]
    S1 -->|"單一受試者 Track B"| TB["SSD 統計檢核"]
    S1 -->|"精讀 Track C"| TC["close-reading-edu-tw"]
    TA --> S3["3. 查證鎖定"]
    TB --> S3
    TC --> S3
    S3 --> S4["4. 需挑錯？五人智囊團"]
    S4 --> S5["5. 寫稿潤色"]
    S5 --> S6["6. 紅字審稿＋黑臉裁判"]
    S6 -.->|"選用"| Deck["淡藍色 16:9 簡報"]
```
- **你只要做其中一步**：直接點名隊員，例如：
  - 「幫我把這份 PDF **離線轉成 Markdown**」（`local-pdf-to-markdown`）
  - 「請用**三層精讀**拆解這篇論文」（`close-reading-edu-tw`）
  - 「幫我整理訪談逐字稿並設計編碼」（`qualitative-data-analysis-tw`）
  - 「請用五位專家幫我想清楚這個論點有沒有漏洞」（`get-more-perspectives`）
  - 「請幫我**嚴格查證**，沒寫的就說沒提到」（`academic-strict-grounding`）
  - 「把已經查證好的評析筆記做成淡藍色簡報」（`academic-borderless-critique-deck`）
- **你要做整套大專案**：直接叫隊長 `workflow-tw-sped-research`，它就會依序把上面各軌道隊員派上場！

### 情境二：我要做一個「網頁或小工具」
```mermaid
flowchart LR
    W1["1. 問清楚需求"] --> W2["2. 分資料夾＋備份"]
    W2 --> W3["3. 裝好專屬套件"]
    W3 --> W4["4. 寫程式＋測試"]
    W4 --> W5["5. 做一鍵啟動檔"]
    W5 --> W6["6. 黑臉裁判驗收"]
```
- **小提醒**：如果只是改一行錯字，不用叫整支開發戰隊，直接請 AI 改就好——每顆 Skill 都已經寫好「**什麼時候不要叫我**」的規則，避免小題大作！

### 3 句萬用開口公式
1. **明確說出目標**：「我要把 `A.pdf` 轉成 `.md` 筆記。」
2. **補上限制條件**：「不要上傳雲端、保留頁碼。」
3. **不想被誤判時直接點名**：「請用 `get-more-perspectives` 幫我挑這個企劃的漏洞。」

---

## 3. 用了有什麼成效？（前後比一比）

| 比較項目 | 沒有用 Skills 的時候 | 用了這套 v5.3.1 以後 |
| :--- | :--- | :--- |
| **準確度（防瞎掰）** | AI 偶爾會自己腦補數據或來源 | 強制先查證再下結論，沒有寫的就明講「未提及」 |
| **安全感（防弄壞）** | 指令可能一次動到整個資料夾 | 搭配 OS Sandbox 與 `Auto` 權限，高危操作會先攔截 |
| **挑對工具的速度** | AI 容易亂叫錯工具，浪費額度 | **16/16 皆具負向防誤觸描述**，小事不亂喊大隊長 |
| **連結健康度** | 常留著已刪除的舊工具名稱 | **0 幽靈引用、0 失效路徑**，每次啟動乾淨不卡頓 |
| **品質把關** | 寫完自己說「很棒」就交差 | `test_v21_gate.py` 機械檢查（6/6 通過）＋黑臉裁判複審 |
| **回頭救檔能力** | 改壞很難救回來 | 全部交給 Git 版控，隨時可以比對差異或一鍵還原 |

---

## 3.5 適用邊界與誠實限制（開始用之前先知道）

為了不吹牛、讓你用得安心，這套工具箱目前有 **5 個明確邊界**：

1. **擅長領域偏重「文獻精讀、法制評析與質性研究」**：目前**尚未內建**通用量化統計檢定（如 ANOVA / HLM / G*Power 腳本）、完整 PRISMA 系統性回顧自動化、以及全自動 DOI 交叉校核工具。
2. **找論文 PDF 不會硬闖付費牆**：`taiwan-academic-pdf-retrieval` 只透過合法開放取用（OA）或使用者已授權之校園代理介面下載；遇 SSO 登入或驗證碼會**暫停交給本人操作**，不繞過、不破解。
3. **質性編碼是「輔助」，不能取代研究者自己思考**：`qualitative-data-analysis-tw` 用來協助初階整理、備忘錄與核對編碼架構，最終的詮釋、理論飽和與反身性仍由研究者本人負責。
4. **黑臉裁判結合「外部程式檢查＋人類兜底」**：`skill-independent-auditor` 不是只靠 AI 自己評分，而是先跑確定性腳本 `check_quality_gate.py`（`EXIT_CODE=0` 才放行）；若連續退回 **3 次仍未通過**，會強制暫停並交回人類拍板。
5. **部分工具僅限 Windows**：`universal-launcher` 專為 Windows 產生 `.bat` 啟動檔；macOS / Linux 使用者請改用原生 Shell 腳本。

---

## 4. 可以怎麼個性化？（打造成你的專屬工具箱）

這套工具箱就像你的樂高積木，可以隨時調整：

1. **改寫成你的說話風格**：
   打開 `match-my-writing-style/SKILL.md`，把你常用／禁用的詞彙、你喜歡的語氣或排版方式填進去，AI 就會照你的習慣寫。
2. **替隊員加上「不要叫我」的邊界**：
   每顆 `SKILL.md` 最上面的 `description` 就像名牌。寫清楚「**適合做什麼**」和「**不適用於什麼**」，AI 選工具會更準、更省 Token。
3. **用不到的隊員先收到箱子裡**：
   暫時不用的 Skill，直接整個資料夾搬到 `~/.gemini/` **外面**的備份資料夾（例如 `Backups/`），不要留著佔版面；需要時再搬回來就好。
4. **新增你自己的新隊員**：
   只要遇到「每次都要跟 AI 重複講好幾遍」的事（例如整理週記、出考卷、寫實驗紀錄），就把它寫成一個新資料夾＋`SKILL.md`（開頭放 `name` 與 `description`），就能變成你的第 17 位專長隊員！
5. **換個領域也能套用**：
   只要換掉裡面的「術語對照表」和「範例檔（`GOLD_STANDARD.md`）」，就能把同一套「找資料 ➔ 整理 ➔ 查證 ➔ 寫作 ➔ 驗收」的工作流，改造成高中科展、社團企劃、或是任何你常做的工作。

---

## 5. 本版更新紀錄（`v5.3.1-level5-hardened`）

- ✅ **回應 GitHub 外部初審回饋（`v5.3.1`）**：
  - 補齊情境一完整分支 Mermaid 流程圖（完整串接 `qualitative-data-analysis-tw`、`get-more-perspectives` 與選用 `academic-borderless-critique-deck`）。
  - 新增 **§3.5 適用邊界與誠實限制**（研究典範邊界、付費牆合規、質性研究者主體性、機械門禁＋3 次失敗交回人類、Windows `.bat` 平台限制）。
  - 將本機清理日誌 `.cleaned_symlinks_log.txt` 與 `.datacloud_skills_manifest` 列入 `.gitignore` 並已自 Git 追蹤移除（保留本機檔案）。
- ✅ **跨環境基準線校準與微創邊界收斂（`v5.3.1`）**：
  - `match-my-writing-style`：剝離混入的高中特教教材規則、擴充 YAML 負向邊界（排除 UDL 學習單、無障礙簡報 `.pptx` 及互動式 HTML/Web App 開發），並補上正式機構名稱「臺北市聖類思實驗教育機構」（簡稱「臺北市聖類思」）。
  - `qualitative-data-analysis-tw`：YAML 負向邊界補齊「原始影音轉錄與 ASR 口語正規化」，並新增去耦合「前置輸入檢核」條目，不寫死依賴已移除之 Skill。
  - **門禁驗證**：全庫幽靈引用掃描 0 命中、`test_v21_gate.py` 6/6 全數通過（`EXIT_CODE=0`）。
- ✅ **前版 `v5.3.0` 重點**：新增國中生友善 `README.md`、16/16 負向防誤觸描述（`b295dbc`）、零幽靈引用清理（`bcf17f5`）、`test_v21_gate.py` 6/6 全數通過（`EXIT=0`）。

---

## 6. 日常備份 3 行指令

```powershell
# 1. 先跑品質檢查
python "$HOME\.gemini\config\skills\skill-independent-auditor\scripts\tests\test_v21_gate.py"

# 2. 提交變更
git -C "$HOME\.gemini\config\skills" add -A
git -C "$HOME\.gemini\config\skills" commit -m "docs: update skills guide"

# 3. 推上 GitHub（私密備份庫）
git -C "$HOME\.gemini\config\skills" push origin master --tags
```
