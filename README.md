# poteto-prompt-skill

**English** | [繁體中文](README.zh-TW.md)

A universal Agent Skill distilling **Lauren Tan's ([`@poteto`](https://x.com/poteto))** public prompting techniques, engineering principles, and AI-agent workflows into one harness-agnostic package.

- **Data snapshot**: `2026-12-09`
- **Primary sources**: 39 curated X prompt tutorials (distilled from 174 primary tweets), 8 long-form X essays, 10 talks and interviews, upstream [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack) (`v0.15.51+`, including `/no-prose`, `/reframe`, `/sharpen`, 24 engineering principles, and 14 pitfalls), and Andrew Grove's *High Output Management* mapping for multi-agent operations.
- **Universal compatibility**: No Cursor or single-plugin lock-in. Works natively with **Antigravity, Claude Code, Cursor, Codex, Gemini CLI, OpenCode**, and any tool following the Agent Skills standard.

---

## Why a universal skill?

Lauren Tan (Principal Engineer on SpaceX SI / Grok Bot; formerly Cursor, Meta React Compiler core team, and Netflix) uses these practices to ship thousands of PRs per month while keeping revert rates around `0.5%`.

This repository applies her own **`no-prose` and progressive disclosure** discipline to the skill itself:

1. **Lean core file**: [skills/poteto-prompting/SKILL.md](skills/poteto-prompting/SKILL.md) stays under `220 lines / 12 KB` (`111 lines / 10.9 KB`), so loading it does not crowd your context window.
2. **On-demand reference library**: 7 structured guides live under `skills/poteto-prompting/references/` (`60.4 KB` total) and load only when a task calls for them.
3. **Natural-language routing**: No need to memorize 60 slash commands. Once installed, ask in plain language and the agent routes to the right mode automatically.

---

## What is distilled inside (7 core modes)

| Mode | Problem it solves | Key techniques |
|---|---|---|
| **1. Align first** | Messy specs or voice dumps where the agent guesses wrong and wastes an hour | Restate goal and root problem before editing (`in-your-own-words`), 5-element prompt framing + 2 deliberate omissions, goal-vs-process separation |
| **2. Amplify & reframe** | Timid 2-line AI edits, or knowing what you want without the words for it | "Delusional prompts" (`100x faster`, `delete half the codebase without breaking anything`, property tests, formal invariants), 4-question `/sharpen`, `/reframe` + 12 high-leverage engineering terms |
| **3. Rigorous execution (deepcoding)** | Vibecoding prototypes collapsing into maintenance debt | Subagent read-only recon (`how` / `why`), core data shapes first, plan through competing code prototypes instead of paper docs, repro-first root-cause fixes |
| **4. Empirical & layered verification** | Agents claiming "fixed" or "build passed" without real runtime proof | Sprinkle `be empirical` / `prove empirically`, 7-point benchmark checklist, 3-layer stack: deterministic checks → live user-POV verification → targeted formal checks (TLA+ / Lean / statecharts) |
| **5. Harden environment** | Repeating the same correction in chat, or bloated `AGENTS.md` / rules hurting quality | **Inverse Pyramid of Trust** (`Codebase > Types/Lints/Tests > Minimal Prose > Human Review`), `/correct` after 2nd repeat, `/no-comments` weedkiller, 4-step `/no-prose` blinded A/B/C ablation audit |
| **6. Autonomous & overnight ops** | Handing off large migrations unattended without drift or branch collisions | 4-part Overnight Autonomy Contract + append-only `decisions.tsv` audit log, 8 *High Output Management* pillars, TRM-matched oversight, event-driven triggers over polling |
| **7. High-signal reporting** | Context overload across parallel streams and verbose AI-slop prose | Read-only `<100`-word decision catch-ups (`/ketchup`), jargon stripping (`/bro`), 11-rule `/unslop` checklist, closing **Principles Applied** accountability line |

---

## Repository structure

```text
poteto-prompt-skill/
├── README.md                                          # English documentation
├── README.zh-TW.md                                    # Traditional Chinese documentation
├── UPDATE_PROMPT.md                                   # Complete prompt for future incremental updates
├── LICENSE                                            # MIT License
├── scripts/
│   └── validate_skill.py                              # Checks frontmatter, byte/line budget, and link integrity
└── skills/
    └── poteto-prompting/
        ├── SKILL.md                                   # Lean universal Agent Skill (<= 220 lines / 12 KB)
        └── references/
            ├── prompt-cookbook.md                     # 8-symptom clinic + 39 verbatim X prompts + 8 essay prompts
            ├── principles.md                          # 24 steerable engineering principles with trigger lines
            ├── vocabulary-and-reframe.md              # 12 high-leverage terms + /reframe & /sharpen protocols
            ├── verification-and-auditing.md           # Empirical proof, benchmark checklist, formal checks, /correct, /no-comments, /no-prose
            ├── autonomy-and-management.md             # Overnight contract, decisions.tsv, High Output Management, /ketchup, /unslop
            ├── pitfalls.md                            # 14 high-frequency prompting & agent pitfalls
            └── sources.md                             # Verifiable primary-source ledger (X, YouTube, GitHub)
```

---

## Installation

### Option A: `npx skills` (recommended)

```bash
npx skills add miles990/poteto-prompt-skill
```

### Option B: clone and symlink or copy

```bash
git clone https://github.com/miles990/poteto-prompt-skill.git
```

Copy or symlink `skills/poteto-prompting` into your tool's skills directory:

- **Antigravity / Codex (workspace)**: `.agents/skills/poteto-prompting`
- **Antigravity / shared global**: `~/.agents/skills/poteto-prompting` (or `~/.gemini/skills/poteto-prompting`)
- **Claude Code (global or workspace)**: `~/.claude/skills/poteto-prompting` or `.claude/skills/poteto-prompting`
- **Cursor (workspace)**: `.cursor/skills/poteto-prompting`

---

## Quick-start prompts

Once installed, trigger any mode naturally in conversation:

- **Align intent first**: `Use poteto-prompting: don't edit code yet. Restate in your own words what you think my goal and underlying problem are.`
- **Upgrade a weak prompt**: `Use poteto-prompting to sharpen and reframe this request, plus give me a delusional version with hard verification bounds.`
- **Fix a bug rigorously**: `Use poteto-prompting: CSV export drops the last row on job 4812. Repro first, fix the root cause, and prove empirically with before/after row counts.`
- **Audit bloated rules and comments**: `Use poteto-prompting to run a no-prose and no-comments audit on this repo.`
- **Run unattended work**: `Use poteto-prompting to draft an overnight autonomy contract and decisions.tsv template for this API migration.`
- **Catch up across threads**: `Use poteto-prompting ketchup on everything since my last message — only surface decisions I need to make.`

---

## Validation and updates

### Validate skill budget and links

```bash
python3 scripts/validate_skill.py
```

### Keep the skill up to date

When Lauren Tan (`@poteto`) publishes new X threads, essays, or `pstack` commits, open [UPDATE_PROMPT.md](UPDATE_PROMPT.md) and paste the update prompt into any AI coding agent at the repository root. It inspects `references/sources.md`, collects only primary-source deltas since the last snapshot, aligns on changes before editing, enforces the `SKILL.md` byte budget, and runs `validate_skill.py`.

---

## Credits and disclaimer

Unofficial community distillation. Not affiliated with SpaceX SI, Cursor, or Lauren Tan. All verbatim prompts, quotes, and frameworks come from Lauren Tan's (`@poteto`) public posts, [`cursor/plugins/pstack`](https://github.com/cursor/plugins/tree/main/pstack), and the community primary-source archive [`poteto.fyi`](https://poteto.fyi/). Full citations live in [skills/poteto-prompting/references/sources.md](skills/poteto-prompting/references/sources.md).

Released under the [MIT License](LICENSE).
