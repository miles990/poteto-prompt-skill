# 更新 `poteto-prompting` Skill 的完整提示詞（Update Prompt）

這份提示詞本身嚴格套用 Lauren Tan（`@poteto`）的核心方法論：**意圖對齊先於動手（`in-your-own-words`）→ 一手信源核驗 → 反膨脹蒸餾（`no-prose` & `Laziness Protocol`）→ 跨工具通用化 → 實證驗證（`Prove It Works`）**。

未來任何時候想追蹤 `@poteto` 最新的 X 貼文、長文、演講與 `pstack` 改動，只要在這個 repo 根目錄把以下整段提示詞貼給任何 AI Coding Agent（Antigravity / Claude Code / Cursor / Codex / Gemini CLI）即可。

---

## 完整可複製更新提示詞

```markdown
你正在維護並更新這個倉庫中的通用 Agent Skill：`skills/poteto-prompting/`（蒸餾自 Lauren Tan `@poteto` 的所有 Prompt 技巧與工程心法）。

請嚴格遵守以下 6 個階段執行增量更新，不要跳過確認門檻，也不要把未經蒸餾的雜訊塞進 `SKILL.md`。

---

### 階段 1：讀取現有基準（只讀）
1. 先讀取 `skills/poteto-prompting/references/sources.md`，確認目前的 `Snapshot Date`、已收錄的 X 原帖 URL / 日期、長文、訪談，以及最後追蹤的 `cursor/plugins/pstack` commit 日期。
2. 快速瀏覽 `skills/poteto-prompting/SKILL.md` 與 `skills/poteto-prompting/references/` 的現有結構與字節預算上限（`scripts/validate_skill.py` 中定義的預算）。

### 階段 2：蒐集自上次快照以來的最新一手增量
僅採信公開一手來源，拒絕二手轉述或憑空補全。請依序檢查上次 `Snapshot Date` 之後的新內容：
1. **X（`@poteto`）**：檢查 `https://x.com/poteto` 的新推文、串帖、X Articles（特別聚焦：Prompt 模板、高槓桿詞彙、驗證/審計技法、自治合約、反模式修正，以及她「推翻或棄用」的舊做法）。
2. **上游 `pstack` 倉庫**：檢查 `https://github.com/cursor/plugins/tree/main/pstack` 在上次記錄日期之後的所有 commits（新增/修改/刪除的 skills、principles、playbooks、pitfalls）。
3. **一手整理庫與公開訪談**：檢查 `https://poteto.fyi`（如有更新快照）以及 Lauren Tan 近期公開演講/播客（如 Latent Space、AI Engineer、YC 等）中具體可落地的 prompting 心法。
4. **連結核驗**：每一條準備收錄的新連結都必須確認來源真實存在；無法存取或未驗證的來源一律標記 `unverified` 或捨棄，絕不編造 URL。

### 階段 3：動手前先做意圖對齊與差異簡報（Gate — 先不要改檔）
在修改任何檔案前，先用自己的話（`in-your-own-words`）向我簡報這輪更新的 Delta 表格：
- **新增（Added）**：值得收錄的新技巧、原版英文 Prompt、新原則、新詞彙或新避坑點（附一手日期與 URL）。
- **演進（Updated）**：原本已收錄、但 `@poteto` 有深化或修正條件的技法。
- **降級/棄用（Deprecated / Removed）**：`@poteto` 明確表示不再推薦或已從 `pstack` 刪除的做法（例如她過去將抽象對抗式 review 降級為實證 + 形式化驗證）。
- **略過（Skipped）**：純新聞/閒聊/重複觀點（一句話說明為何不收錄）。

如果本次有「重大刪減」或「調整 `SKILL.md` 頂層模式」，先等我確認；若只有明確的增量補充與例行除草，請直接明確標示後再動手（或依我的回覆繼續）。

### 階段 4：反膨脹蒸餾與跨工具通用化（寫入更新）
套用 `@poteto` 自己的 `no-prose`、`Laziness Protocol` 與 `unslop` 紀律：
1. **嚴守 `SKILL.md` 精簡預算**：
   - `skills/poteto-prompting/SKILL.md` 必須保持在 **220 行 / 12,000 bytes 以內**。
   - 只放高信噪比的運作模式、路由條件、原則速查與按需載入指引；絕不把長篇原帖或重複教學貼進 `SKILL.md`。
2. **按主題更新 `references/`（漸進式披露）**：
   - 新原版英文 Prompt / 症狀處方 → `references/prompt-cookbook.md`（保留原版英文逐字稿，配精簡適用場景與核心洞察）。
   - 新工程原則 → `references/principles.md`（並同步更新 `SKILL.md` 速查表）。
   - 新高槓桿詞彙 / 重框技法 → `references/vocabulary-and-reframe.md`。
   - 新驗證、形式方法、審計或環境加固流程 → `references/verification-and-auditing.md`。
   - 新自治合約、Bot 運維、管理學或彙報規則 → `references/autonomy-and-management.md`。
   - 新避坑清單 → `references/pitfalls.md`。
   - 完整補登一手連結與最新 `Snapshot Date`（`YYYY-MM-DD`）及最新 `pstack` commit → `references/sources.md`。
3. **強制通用化（Harness-Agnostic）**：
   - 把 Cursor / Grok Bot / `pstack` 專屬指令語法轉譯為通用 Agent 行為模式，確保 Antigravity、Claude Code、Cursor、Codex、Gemini CLI 與一般對話模型的使用者都能無痛享用到全部優點。
4. **除草與去 AI 味（`Subtract Before You Add` + `unslop`）**：
   - 去重、合併同義條目、明確移除或標註過時技巧。
   - 刪除 AI 客套話、空泛形容詞與冗長過渡句；用具體動詞、明確條件與可執行動作撰寫。
5. 同步更新 `README.md` 中的快照日期與統計數字（如模式/提示詞/原則數量有變動）。

### 階段 5：實證驗證（`Prove It Works`）
不要只看 diff 就宣稱完成，必須實際執行並貼出真實輸出：
1. 執行 `python3 scripts/validate_skill.py`，確認輸出 `VALIDATION PASSED`（驗證 frontmatter、`SKILL.md` 行數與字節預算、所有相對連結有效性、`sources.md` 快照格式）。
2. 執行 `git diff --stat` 與 `git status`，確認沒有殘留暫存檔或非預期改動。
3. 若無法存取某個上游來源（例如 X 限流或需要登入），在報告中明確標註 `inconclusive / partial` 並列出已覆蓋與未覆蓋範圍，絕不偽裝成全量同步。

### 階段 6：高信噪比回報與 Commit 準備
1. 用精簡大白話回報本次更新摘要：新增幾條、修改幾條、刪除/降級幾條、`SKILL.md` 更新前後行數與字節數、驗證腳本真實輸出。
2. 在回覆末尾附上 **Principles Applied**，列出本次更新中實際影響決策的 `@poteto` 原則與其改變的具體選擇。
3. 幫我草擬一則簡潔的 Conventional Commit 訊息（例如 `chore(skill): distill @poteto updates through YYYY-MM-DD`）；未經我明確要求不要自動 `git push`。
```
