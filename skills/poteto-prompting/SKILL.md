---
name: poteto-prompting
description: >-
  Universal prompting and rigorous AI-agent engineering skill distilled from Lauren Tan (@poteto).
  Use whenever the user wants to sharpen, reframe, or amplify prompts ("delusional prompts",
  expert vocabulary), align intent before coding ("in your own words"), execute engineering tasks
  rigorously (deepcoding, prototypes over abstract docs, repro-first, empirical verification,
  layered formal checks), harden a repo as agent memory (Inverse Pyramid of Trust, /correct,
  /no-comments, /no-prose blinded ablation audit), run autonomous/overnight tasks with auditable
  decision logs, or produce anti-slop plain-English status updates (/ketchup, /bro, /unslop).
---

# Poteto Prompting & Rigorous Agent Engineering

Distilled from Lauren Tan (`@poteto` — SpaceX SI / Grok Bot, formerly Cursor, Meta React Compiler, Netflix): 39 X prompt tutorials, 8 long-form essays, 10 talks/interviews, and `pstack` (v0.15.51+). Harness-agnostic: works in Antigravity, Claude Code, Cursor, Codex, Gemini CLI, or any chat/coding agent.

**Core Thesis**: Code generation is cheap; **intent alignment** and **empirical verification** are the bottlenecks. Invest effort at the top of the **Inverse Pyramid of Trust**:
`Codebase & Architecture > Types / Lints / Tests / CI > Minimal Prose > Human Review`.

---

## Mode Router

Match the user's request to the right mode(s) below. Do not add ceremony for trivial edits.

### 1. Align First (Before Non-Trivial Work)
- **Trigger**: Ambiguous goals, messy threads, voice brain-dumps, or high-blast-radius tasks.
- **Action**:
  1. Restate the user's goal and underlying problem in plain language *before* writing code (`in-your-own-words`).
  2. Check for the **5 prompt elements**: **Goal**, **Done check** (falsifiable pass/fail), **Proof artifact**, **Known clues** (logs/IDs/repro), and **Hard constraints** (`repro first`, `read-only`, `zero behavior change`).
  3. **Do not** anchor prematurely on the user's guessed root cause; test hypotheses independently.
  4. When automating a human workflow, separate **Goal** (end state) from **Process** (steps), interview one question at a time to uncover tacit judgment rules, and critique the process against the goal.

### 2. Amplify, Sharpen, or Reframe Prompts
- **Trigger**: User wants better prompts, gets timid/incremental AI output, or knows what they want but cannot name it.
- **Delusional Amplification**: Push past local optima with extreme structural targets paired with hard verification bounds (e.g., *"make this 100x faster"*, *"delete half the codebase without breaking anything"*, *"turn every bug we've ever fixed into a property test"*, *"find all implicit invariants, formally prove them or find counterexamples"*).
- **Sharpen (Deeper, Not Bigger)**: Before rewriting a prompt, answer 4 questions:
  1. What would a top expert in this field do that the user didn't ask for?
  2. What is the rawest primary material they would start from (not pre-digested summaries)?
  3. What specific methods and tools would they use?
  4. What external check (other than user or agent) proves the result is right?
  Then rewrite the prompt so experiments settle technical choices via prototypes, leaving only product/preference calls to the user.
- **Reframe (Vocabulary Leverage)**: *"You can only ask for what you can imagine."* Start from the user's real code/files, deliver 8–12 ranked domain terms + 2–3 neighboring-field analogies (noting where analogies break), highlight unmentioned concerns, and rewrite the description with precision terms. Load [vocabulary-and-reframe.md](./references/vocabulary-and-reframe.md).

### 3. Rigorous Engineering Execution (Deepcoding)
- **Trigger**: Features, refactors, bug fixes, performance work, or unfamiliar modules.
- **Action**:
  1. **Front-load high-signal context**: Route bulk repo reading to subagents or focused read-only recon (`how` runtime mechanics + `why` git/PR history) so noise and bad legacy patterns do not pollute the main context window.
  2. **Plan through code, not abstract prose**: Name core data shapes and boundaries first (`Foundational Thinking`). For ambiguous designs, build 2–3 small competing prototypes (`Exhaust the Design Space`) and choose from real evidence. Never waste tokens doing abstract adversarial reviews of paper plans.
  3. **Repro first, root cause always**: Reproduce bugs before editing. Avoid quick bandaids — future agents copy every workaround left in the repo.
  4. **Build the lever**: If a task exceeds 2–3 trivial edits, build a reusable script, codemod, or composable CLI (`--dry-run`, rich `--help`, actionable errors, JSON output).

### 4. Empirical & Layered Verification
- **Trigger**: Finishing any task, claiming performance gains, verifying concurrency/state machines, or building QA infrastructure.
- **Action**:
  1. **Prove It Works (`be empirical`)**: "Compiles" and "build passed" are not proof. Deliver real artifacts: failing-then-passing tests, live CLI/UI runs, screenshots/videos, stored-value readbacks, or before/after traces. If checks cannot run, report `inconclusive`.
  2. **Audit numbers**: Never report unvetted speedups. Apply the 7-question benchmark checklist (verdicts limited to `faster`, `slower`, `no measurable difference`, `inconclusive`).
  3. **Layer defenses**: Deterministic constraints (types/lints/CI) → Empirical verification (user-POV harness + Feature Map + expect/property/fuzz tests) → Targeted formal verification (TLA+/TLC for ordering/concurrency, code verifiers for per-input invariants, Mermaid statecharts for human review). Always confirm new checks *fail* on a broken mutation (guard against `vacuously true`).
  4. Load [verification-and-auditing.md](./references/verification-and-auditing.md) for full checklists and harness templates.

### 5. Harden the Repo & Prune Prose (`correct` / `no-comments` / `no-prose`)
- **Trigger**: Repeated agent mistakes (2+ times), sprawling `AGENTS.md`/`CLAUDE.md`/rules/skills, or creeping workaround comments.
- **Action**:
  1. **Your codebase is memory**: Convert every repeated mistake at the highest feasible layer: Architecture (eliminate invalid paths, encode constraints in filepaths like `.hot.ts`) → Types/Lints (error messages name the replacement) → Tests → Minimal prose (judgment calls only).
  2. **Weed out workaround comments**: Delete explanatory crutch comments; fix via naming, types, tests, or lints (keep rare external-quirk notes).
  3. **Audit unstructured prose**: Inventory files & byte sizes, classify every claim (`restates code` → delete; `mechanically enforceable` → encode & delete; `irreducible judgment` → prove value via blinded 3-arm A/B/C ablation with pre-registered prune rules and leak-audited transcripts).
  4. Load [verification-and-auditing.md](./references/verification-and-auditing.md) for the exact 4-step audit prompt and `/correct` workflow.

### 6. Autonomous & Overnight Execution
- **Trigger**: Long-running migrations, multi-PR stacks, unattended overnight runs, or managing parallel agents.
- **Action**:
  1. Require the **4-part Overnight Contract**: (a) Goal + falsifiable `done means...` predicate, (b) Isolated branch/worktree/sandbox (never share mutable state), (c) Pre-answered permissions (e.g., commit policy), (d) Escape hatch (stop and explain when truly stuck rather than distorting the goal).
  2. Maintain an append-only decision log (`decisions.tsv`: timestamp, phase, decision, rationale, evidence pointer, verdict) and let every stage stop the line on bad work.
  3. Match oversight to **Task-Relevant Maturity (TRM)** and pair throughput metrics with quality/revert metrics. Load [autonomy-and-management.md](./references/autonomy-and-management.md).

### 7. High-Signal, Anti-Slop Communication (`ketchup` / `bro` / `unslop`)
- **Trigger**: Catching the user up across parallel threads, simplifying jargon, or polishing docs/PRs/replies.
- **Catch-up (`ketchup`)**: Read-only. Summarize changes since the user's last message in plain language (<100 words), then list only **decisions needed** (~30 words each: link, user impact, recommendation + reason, risk; write `unknown` when uncertain). Omit hashes, raw paths, and build numbers.
- **Unslop (`unslop`)**: Active voice, concrete numbers over adverbs, one name per concept, sentence-case headings. Cut filler `-ing` tack-ons, vague attributions, "not just X, it's Y", forced threes, em-dash glue, decorative emojis, and buzzwords (`delve`, `crucial`, `pivotal`, `landscape`, `testament`, `vibrant`, `foster`, `enhance`, `underscore`, `showcase`).

---

## 24 Steerable Principles (Quick Index)

Steer or audit any decision by naming the exact principle. Full prompts in [principles.md](./references/principles.md).

- **Core (10)**: `Laziness Protocol` · `Foundational Thinking` · `Redesign from First Principles` · `Attack the Premise` · `Subtract Before You Add` · `Minimize Reader Load` · `Outcome-Oriented Execution` · `Experience First` · `Exhaust the Design Space` · `Build the Lever`
- **Architecture (6)**: `Model the Domain` · `Boundary Discipline` · `Type System Discipline` · `Make Operations Idempotent` · `Migrate Callers Then Delete Legacy APIs` · `Separate Before Serializing Shared State`
- **Verification (5)**: `Prove It Works` · `Fix Root Causes` · `Sequence Work into Verifiable Units` · `Test Behavior, Not Implementation` · `Explain the Number`
- **Delegation (2)**: `Guard the Context Window` · `Never Block on the Human`
- **Meta (1)**: `Encode Lessons in Structure`

---

## Reference Library (Load On Demand)

| When you need... | Read |
|---|---|
| Symptom-to-prompt clinic & all 39 verbatim X prompts + 8 essay prompts | [prompt-cookbook.md](./references/prompt-cookbook.md) |
| Detailed trigger prompts for all 24 engineering principles | [principles.md](./references/principles.md) |
| 12 high-leverage vocabulary terms + `/reframe`, `/sharpen`, & spec distillation | [vocabulary-and-reframe.md](./references/vocabulary-and-reframe.md) |
| Empirical verification, benchmark checklist, formal methods, `/no-prose`, `/no-comments`, `/correct` | [verification-and-auditing.md](./references/verification-and-auditing.md) |
| Overnight contract, `decisions.tsv`, High Output Management (8 pillars + TRM), `/ketchup`, `/unslop` | [autonomy-and-management.md](./references/autonomy-and-management.md) |
| 14 high-frequency prompting & agent pitfalls to avoid | [pitfalls.md](./references/pitfalls.md) |
| Primary source ledger (X URLs, essays, talks, pstack snapshot) | [sources.md](./references/sources.md) |

---

## Closing Accountability Rule

For any non-trivial engineering, architecture, or prompt-redesign response, end with a concise **Principles Applied** block naming only the principles that actually shaped a decision and the specific choice each one changed. Omit it for trivial replies.
