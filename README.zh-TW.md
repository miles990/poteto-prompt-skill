# poteto-prompt-skill

[English](README.md) | **繁體中文**

將 **Lauren Tan（[`@poteto`](https://x.com/poteto)）** 公開分享的所有 Prompt 技巧、工程原則與 AI Agent 工作流完整蒐集、分析、去重與蒸餾而成的**跨工具通用 Agent Skill**。

- **資料快照**：截至 `2026-12-09`
- **涵蓋來源**：39 條精選 X 提示詞與串帖（從 174 條一手推文提煉）、8 篇 X 原創長文、10 場深度訪談與演講、官方 `pstack`（v0.15.51+，含 `/no-prose`、`/reframe`、`/sharpen`、24 條工程原則與 14 條避坑清單），以及 Andrew Grove《High Output Management》Agent 管理映射。
- **跨工具通用**：完全不綁定 Cursor 或單一插件；原生相容 **Antigravity、Claude Code、Cursor、Codex、Gemini CLI、OpenCode** 與任何支援 Agent Skills 規格的工具。

---

## 為什麼要做成通用 Skill？

Lauren Tan（SpaceX SI / Grok Bot 核心工程師，前 Cursor、Meta React Compiler 核心成員、Netflix）靠這套方法論讓個人與團隊達到單月數千至上萬個 PR、同時維持極低回滾率（~0.5%）。

本專案遵循她本人最強調的 **`no-prose` 與漸進式披露原則**：
1. **主檔案極度精煉**：[skills/poteto-prompting/SKILL.md](skills/poteto-prompting/SKILL.md) 嚴格控制在 220 行 / 12 KB 以內，載入後不會污染或擠爆上下文視窗。
2. **深度知識按需載入**：7 份結構化參考手冊放在 `skills/poteto-prompting/references/`，只在任務真正需要時由 Agent 按需讀取。
3. **開箱即用全部優點**：不需要背 60 個插件指令；裝好 Skill 後，直接用自然語言對話，Agent 就會自動套用對應模式。

---

## 蒸餾內容一覽（7 大核心模式）

| 模式 | 核心解決的痛點 | 關鍵技法 |
|---|---|---|
| **1. Align First（意圖對齊）** | 需求太雜、怕 AI 理解歪了白幹一小時 | 動手前先用自己的話複述目標（`in-your-own-words`）、5 要素提詞法 + 刻意留白 2 件事、目標/流程分離 |
| **2. Amplify & Reframe（提示詞放大與詞彙槓桿）** | AI 只給敷衍微調，或你「知道想要但說不清」 | 「稍微妄想一點」目標放大（100x / 刪一半程式碼 / 屬性測試 / 形式化不變量）、`/sharpen` 四問加深、`/reframe` 12 個高槓桿工程詞彙 |
| **3. Rigorous Execution（深度編碼 Deepcoding）** | Vibecoding 到後期掉進屎山地獄 | 先用子代理前置高信號上下文、先定資料結構再寫邏輯、用競爭原型做計畫而非空談抽象文件、先復現再修根因 |
| **4. Empirical & Layered Verification（實證驗真）** | AI 說「build passed / 修好了」卻全是幻覺 | 撒入 `be empirical` / `prove empirically`、7 問基準測試查核表、確定性約束 → 實證執行 → 針對性形式化驗證（TLA+/Lean/狀態圖） |
| **5. Harden Environment（環境加固與文本清債）** | 同一個錯罵三遍還再犯、`AGENTS.md` 越長越笨 | **信任反金字塔**（架構 > 型別/Lint/測試 > 極簡散文 > 人工審）、重複錯 2 次即固化進結構（`/correct`）、砍除敷衍註解（`/no-comments`）、4 步盲測消融清債（`/no-prose`） |
| **6. Autonomous & Overnight Ops（通宵自治與高產管理）** | 想睡覺放手讓 Agent 跑大任務又怕跑歪 | 4 件套通宵自治合約 + `decisions.tsv` 晨間審計日誌、Andrew Grove 8 大管理支柱、TRM 成熟度動態放權、事件驅動優先於輪詢 |
| **7. High-Signal Reporting（去 AI 味高信噪比彙報）** | 多線並行看不完、回覆充滿 AI 腔 | `<100` 詞決策導向追趕簡報（`/ketchup`）、大白話轉譯（`/bro`）、11 條反 AI 味寫作清單（`/unslop`）、回覆末尾列出 **Principles Applied** |

---

## 目錄結構

```text
poteto-prompt-skill/
├── README.md                                          # 英文版說明文件
├── README.zh-TW.md                                    # 繁體中文版說明文件
├── UPDATE_PROMPT.md                                   # 未來一鍵更新本 Skill 的完整提示詞
├── LICENSE
├── scripts/
│   └── validate_skill.py                              # 驗證 frontmatter、字節預算與連結完整性
└── skills/
    └── poteto-prompting/
        ├── SKILL.md                                   # 核心通用 Skill（精簡高信噪比）
        └── references/
            ├── prompt-cookbook.md                     # 8 大症狀診所 + 39 條原版 X 提示詞 + 8 篇長文提示詞
            ├── principles.md                          # 24 條可點名工程原則與糾偏短句
            ├── vocabulary-and-reframe.md              # 12 個高槓桿詞彙 + /reframe & /sharpen 協議 + 系統蒸餾範例
            ├── verification-and-auditing.md           # 實證驗真、基準查核、形式化分層、/correct、/no-comments、/no-prose
            ├── autonomy-and-management.md             # 通宵合約、decisions.tsv、格魯夫管理 8 支柱、/ketchup、/unslop
            ├── pitfalls.md                            # 14 條高頻提示詞與 Agent 避坑清單
            └── sources.md                             # 完整一手信源台帳（所有 X / YouTube / GitHub 連結）
```

---

## 安裝方式

### 方式 A：使用 `npx skills`（推薦，支援多數現代 AI Coding Agent）

```bash
npx skills add miles990/poteto-prompt-skill
```

### 方式 B：手動複製到各工具的 Skills 目錄

先 clone 本倉庫：

```bash
git clone https://github.com/miles990/poteto-prompt-skill.git
```

再將 `skills/poteto-prompting` 複製（或建立 symlink）至你使用的工具目錄：

- **Antigravity / Codex（專案級）**：`.agents/skills/poteto-prompting`
- **Antigravity（全域）**：`~/.gemini/skills/poteto-prompting`（或 `~/.agents/skills/poteto-prompting`）
- **Claude Code（全域 / 專案）**：`~/.claude/skills/poteto-prompting` 或 `.claude/skills/poteto-prompting`
- **Cursor（專案）**：`.cursor/skills/poteto-prompting`

---

## 快速上手範例

安裝後，直接像這樣對你的 Agent 說話即可享受到整套心法：

- **開工前對齊意圖**：`用 poteto-prompting：先別改 code，用你自己的話複述這段需求想解決的根因與目標。`
- **升級平庸提示詞**：`用 poteto-prompting 幫我 sharpen + reframe 這個需求，並給一個稍微妄想一點的版本。`
- **嚴格修 Bug**：`用 poteto-prompting 修這個匯出漏行問題，先復現再修，實證證明前後筆數一致。`
- **清理膨脹的規則與註解**：`用 poteto-prompting 對這個 repo 跑一次 no-prose 與 no-comments 審計。`
- **放手跑大任務**：`用 poteto-prompting 幫我起一份通宵自治合約與 decisions.tsv 模板來跑這次 API 遷移。`
- **快速抓重點**：`用 poteto-prompting ketchup 一下目前所有進度，只列需要我拍板的事項。`

---

## 驗證與持續更新

### 驗證 Skill 結構與反膨脹預算

```bash
python3 scripts/validate_skill.py
```

### 如何更新本 Skill

當 Lauren Tan（`@poteto`）在 X 或 `cursor/plugins/pstack` 發布新技巧時，請直接開啟 [UPDATE_PROMPT.md](UPDATE_PROMPT.md)，將完整更新提示詞貼給你的 AI Coding Agent，即可自動完成增量抓取、差異對齊、反膨脹蒸餾與驗證。

---

## 致謝與聲明

本專案為社群非官方整理與方法論蒸餾，與 SpaceX SI、Cursor 或 Lauren Tan 本人無官方隸屬關係。所有原版英文提示詞與核心觀點均源自 Lauren Tan（`@poteto`）公開發布之內容、開源專案 [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) 與公開一手索引 [`poteto.fyi`](https://poteto.fyi/)，完整出處見 [sources.md](skills/poteto-prompting/references/sources.md)。

MIT License.
