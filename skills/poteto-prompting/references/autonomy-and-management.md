# Autonomy, High-Output Agent Management & Anti-Slop Reporting

Operational frameworks distilled from Lauren Tan (`@poteto`), *Loops You Can Trust*, Andy Grove's *High Output Management* mapping, and `pstack` (`/figure-it-out`, `/show-me-your-work`, `/ketchup`, `/bro`, `/unslop`).

---

## 1. The Overnight Autonomy Contract

Autonomous or unattended runs rely on **checkability**, not blind courage.

### Template
```text
I'm stepping away / going to bed.
Goal: <exact objective> in a fresh isolated branch/worktree off <base>.
Done means: <falsifiable pass/fail predicates — commands, fixtures, zero old callers, etc.>.
Permissions: <pre-answered approvals, e.g., don't ask before committing; do not push/force-push>.
Audit trail: keep an append-only decision log (decisions.tsv) with rationale and evidence pointers.
Escape hatch: if you are truly stuck after <N attempts / time>, stop cleanly and write up why instead of distorting the goal.
```

### 6 Working Parts
1. **Unattended mode signal** (*"I'm going to bed"*): Stops interactive hesitation on reversible work.
2. **Falsifiable Done predicate** (*"done means..."*): Turns vague goals into checks runnable on every iteration.
3. **Isolation** (*"fresh worktree off `<base>`"*): Eliminates port, file, and build collisions with parallel work.
4. **Pre-answered permissions**: Clears known approval bottlenecks upfront.
5. **Hypothesis loop**: Each unit is a small experiment — state hypothesis → minimal change → measure on real artifact → keep if `VERIFIED`, revert if not (`INCONCLUSIVE` is never a pass).
6. **Escape hatch**: Stopping honestly on a real dead-end beats hours of creative goal drift.

### 4 Trust Prerequisites Before Going Overnight
1. You have done the workflow once by hand (or watched an agent closely) and know what "good" looks like.
2. The agent has the same tools and signals you use (verification harness, profiler, logs).
3. Every stage proves its own work on real artifacts and has authority to **stop the line**.
4. You have audited prior transcripts and turned recurring failures into tools, types, lints, or checks.

### Morning Audit Log (`decisions.tsv`)
Append-only TSV (use `.audit/<task-slug>.tsv` if multiple runs share a directory):
```tsv
timestamp	phase	decision	rationale	evidence_pointer	verdict
2026-12-09T01:12:00Z	phase-1	replace legacy parser callsite in src/a.ts	fixtures identical	logs/test-a.txt	VERIFIED
```
End autonomous handoffs with an **Attention** section listing the exact items that merit human inspection (and, where possible, have a separate model family cross-audit the log against the transcript).

---

## 2. Managing Agents via *High Output Management* (8 Pillars)

Lauren Tan maps Andrew Grove's Intel breakfast-factory principles directly onto multi-agent engineering:

1. **Schedule around the Limiting Step ("Three-Minute Egg")**: Writing code is pouring coffee; **verification** is the 3-minute egg. Never scale parallelism before closing single-agent verification.
2. **Intercept Defects at the Lowest-Value Stage**: Catch misunderstandings in 10 seconds via `in-your-own-words` and static checks, not after a 20-file PR.
3. **Open the Black Box with Paired Metrics**: Pair volume/speed (PRs shipped) with quality/safety (revert rate ~0.5%, proof artifacts) so agents cannot optimize vanity metrics.
4. **Managerial Leverage vs. Negative Leverage**: Changing the environment once (types, lints, verification CLI, skills) multiplies every future run; micromanaging in chat is negative leverage.
5. **Every Stage Can Stop the Line**: Triage ("not a bug"), repro ("cannot reproduce"), and fixer ("blast radius too high") all hold veto power. Early stops are high-value outcomes.
6. **Match Oversight to Task-Relevant Maturity (TRM)**:
   - **Low TRM** (unfamiliar repo, fragile legacy system, new workflow): Read-only recon (`how`/`why`), narrow leaf scope, repro first, strict human artifact checks.
   - **Medium TRM** (understood area, design ambiguity): Two-way alignment, competing prototypes (`Exhaust the Design Space`), evidence-backed selection.
   - **High TRM** (proven verification harness + strong repo guardrails): Goal-only handoff, overnight contract, spot-check `decisions.tsv` and proof artifacts.
7. **Build the Lever Before Scaling**: Do the first unit manually to learn the recipe, then write a codemod/script + checker so reviewers verify the lever instead of 100 repetitive edits.
8. **Training Is Continuous**: Audit failed transcripts and codify lessons into repo structure and lean skills continuously, not only during fires.

---

## 3. Bot & Routine Automation Rules

- **Fewer, sharper bots**: A small set of well-scoped bots beats a sprawling unmaintained army.
- **Persistent truth in Git**: Store stable bot skills and automation scripts in version control (Git) rather than letting them drift inside long chat contexts.
- **Scripts over token loops**: Ask the agent which recurring steps can become deterministic scripts/code; code costs zero inference tokens.
- **Event-driven over polling**: Prefer event subscriptions with pre-filtering over tight cron schedules (cap polling routines at hourly max unless strictly justified).
- **Explicit permission boundaries**: Separate read-only monitors (digest, filter, translate — never publish) from write/fix agents.

---

## 4. High-Signal Catch-Up (`ketchup` & `bro`)

### `ketchup` (Decision-First Status Update)
- **Strictly read-only**: Do not edit files, start servers, or post messages.
- **Assume the user only remembers their last message**: Summarize your work, subagent updates, and live PR/CI status since then.
- **Length budget**: **< 100 words** for the summary (excluding any diagram), plus **~30 words per decision item**. Allocate space by *decisions needed*, not narrative chronology.
- **Plain language**: Say *"tests passed"* instead of *"CI green"*; omit commit hashes, raw file paths, commands, and build IDs.
- **Decision item format**: Link + user impact + recommendation & rationale + risk. Write **`unknown`** for unverified facts — never guess.
- **Diagram limit (optional)**: Max 6 boxes, max 8 words per box; never draw plain status lists or TODOs as diagrams.

### `bro` (Jargon Stripper)
- Restate the previous reply in plain, conversational sentences with zero jargon — like one engineer talking to a friend.

---

## 5. Anti-Slop Writing Checklist (`unslop`)

Apply to docs, PR descriptions, skills, and agent replies while preserving original meaning and tone:

1. **Cut filler `-ing` tack-ons** (e.g., *"...ensuring seamless scalability"*).
2. **Cut vague attributions** (*"experts agree"*, *"industry best practices"*).
3. **Ban AI buzzwords**: `additionally`, `crucial`, `delve`, `enhance`, `foster`, `landscape`, `pivotal`, `showcase`, `testament`, `underscore`, `vibrant`, and abstract metaphor nouns (`substrate`, `wedge`, `harness`, `paradigm`) unless strictly technical.
4. **Use `is` / `has`** instead of `serves as` / `boasts` / `stands as`.
5. **Drop "not just X, it's Y"** rhetorical templates.
6. **Stop forcing lists of three** when two or four items are natural.
7. **One concept, one name** (no synonym cycling).
8. **Avoid em-dash (`—`) or parenthetical glue** where clean punctuation or two sentences work better.
9. **Sentence-case headings**; **no decorative emojis**.
10. **No chatbot pleasantries** (*"Great question!"*, *"Certainly!"*, *"Hope this helps!"*).
11. **Max one hedge** per claim; **active voice**; **one idea per sentence**; **concrete numbers over adverbs**.
