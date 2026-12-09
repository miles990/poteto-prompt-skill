# Empirical Verification, Codebase Hardening & Prose Auditing

Operational playbooks distilled from Lauren Tan (`@poteto`), `pstack v0.15.51`, and the `2026-12-03` `/no-prose` methodology.

---

## 1. Empirical Verification Playbook (`Prove It Works`)

> *"Verification has become the limiting step, or long pole of software development: it's the stage that constrains the output of the whole loop."* — *Loops You Can Trust*

### Proof Standards by Target Type
| What Changed | Never Accept | Require Instead |
|---|---|---|
| CLI / Script | "Compiles" / unit mock | Run the real command on real fixtures; show stdout/stderr + exit code |
| UI / Frontend | "Build passed" / JSX looks right | Drive live app like a user; attach before/after screenshots, video, or accessibility snapshot |
| Bug Fix | "Fixed logic" | Reproduce on base first (failing test or live repro), apply fix, re-run showing pass |
| Storage / DB / API | "Query updated" | Execute write path and read back persisted state |
| Parser / Migration | "Migrated files" | Replay saved corpus/fixtures; verify zero old callers remain |
| Performance | "Should be faster" | Before/after profiles + 7-point Benchmark Checklist |

If verification cannot execute (missing credentials, broken environment, flaky harness), report **`inconclusive`** — never fake pass.

---

## 2. Building a Repo-Local Verification Harness (`verify-<app>`)

1. **Interview the repo, not the user**: Identify real user surfaces, local launch commands, existing drivers (Playwright, Cypress, CDP, tmux/PTY, curl, HTTP), capturable evidence, and whether two instances can run in parallel.
2. **Build a composable control CLI** (*Build the Lever* / John Ousterhout's *deep modules*):
   - Subcommands for progressive disclosure (`doctor`, `launch`, `drive`, `snapshot`, `screenshot`, `cleanup`).
   - `--dry-run` on destructive actions.
   - Rich `--help` and machine-readable `--json` output.
   - Actionable error messages telling the agent *what to run next*.
3. **Create a Feature Map (`features/`)** — *materialized memory*:
   - `features/README.md` index + one file per feature with 4 required sections:
     1. `Sub-features`
     2. `How to get to it (user POV)`
     3. `Driving it with <harness>`
     4. `Gotchas`
4. **Self-test before delivery**: Run `launch` → `doctor` → drive 1 feature → capture evidence → `cleanup` → verify evidence persists after cleanup. Unrun harnesses are drafts.
5. **Maintain honesty**: Schedule periodic read-only source audits + live passes across mapped features. Allowed outcomes: `clean`, `changed` (PR touching only verification docs/harness), or `blocked`. Never edit product code during maintenance and never hide a real regression by rewriting docs.

---

## 3. Seven-Point Benchmark Checklist (`Explain the Number`)

Before reporting or acting on any performance claim (inspired by Brendan Gregg's checklist):

1. **Same build mode?** Confirm both baseline and candidate run identical release/optimization flags (no debug vs. release mismatch).
2. **Warm vs. cold cache controlled?** Explicitly separate cold-start and warmed steady-state runs; discard warmup iterations cleanly.
3. **Did the work actually execute?** Verify via output checksums/counts that the fast path didn't accidentally skip computation or return cached/empty results.
4. **System noise isolated?** Check background load, CPU throttling, GC pauses, and multiple replicates (report median + spread, not best-of-N cherry-picks).
5. **Representative workload?** Test realistic data sizes and distributions (not micro-inputs that fit in L1 cache).
6. **Bottleneck identified?** State *what* actually limits execution (CPU profile, flamegraph, allocations, I/O wait, lock contention).
7. **Verdict hygiene**: Only four verdicts are allowed: **`faster`**, **`slower`**, **`no measurable difference`**, or **`inconclusive`**.

---

## 4. Layered Formal Verification & Statecharts

Formal methods prove conformance to a **spec**, not human intent. Always layer:
1. **Layer 1 — Deterministic Guardrails**: Strong types, filepath conventions (e.g., `*.hot.ts`), lint rules, clean APIs.
2. **Layer 2 — Empirical Verification**: Real execution, expect/fixture tests, property-based tests, fuzzing, deterministic simulation.
3. **Layer 3 — Targeted Formal Verification** (for concurrency, retries, leases, state machines, parsers):
   - **Ordering / concurrency / distributed protocols**: Model check with **TLA+ / TLC** (check both *safety* and *liveness*; include a no-op terminal action to distinguish intentional completion from deadlock).
   - **Per-input code invariants** (memory safety, overflow, data-structure invariants): Use a code-level verifier (e.g., Kani, CBMC) or property/fuzz generators against real code.
   - **Unbounded proofs**: Theorem provers (Lean 4, Dafny) when properties must hold at arbitrary scale.
   - **Anti-vacuity rule**: Always prove the check *fails* on a deliberately broken mutation before trusting a green pass (`vacuously true` guard). Never weaken a property just to make a check pass.
   - **Human-legible Statecharts**: Render TLA+/state-machine models into user-POV Mermaid diagrams showing business states, violated invariants, and shortest counterexample paths — then reproduce every bug path in real code.

---

## 5. Hardening the Environment (`/correct`)

When an agent repeats the same class of mistake (2+ occurrences):

1. **Gather evidence**: Inspect recent commits, reverts, PR review comments, agent instruction files, and workaround comments. Group failures into concrete classes.
2. **Fix at the highest effective layer** (Inverse Pyramid):
   - **Tier 1 — Architecture**: Single owner for state, one blessed way per task, hide internals so bad imports fail, delete legacy paths agents might copy, encode constraints into file paths (e.g., `*.hot.ts`).
   - **Tier 2 — Types, Lints & CI**: Narrow types to make illegal states unrepresentable. If bad code still compiles, add a lint rule or CI check whose error message names the exact replacement file, type, or function. Verify the check fails on a real violation.
   - **Tier 3 — Tests**: Lock down observable behavior with regression, expect, or property tests.
   - **Tier 4 — Minimal Prose**: Only for irreducible judgment calls. If a written rule already existed and was ignored, escalate it to Tier 1–3 in the same change.
3. **Report transparently**: For each failure class, state the evidence, chosen tier, and why higher tiers were infeasible.

---

## 6. Pruning Workaround Comments (`/no-comments`)

- Agents copy existing patterns; a single `// workaround: ...` comment acts like a virus.
- Audit diffs/files with fresh eyes (ideally a separate reviewer subagent that did not write the code):
  - Delete comments restating code or apologizing for hacks.
  - Replace explanation needs with clearer names, narrower types, or tests.
  - For constraint comments (`// DO NOT REMOVE`, `// must stay in sync with X`), propose the cheapest type, runtime assertion, test, or lint encoding; keep only rare external-quirk notes (e.g., browser/OS bug IDs).

---

## 7. Auditing Unstructured Agent Prose (`/no-prose` — Blinded Ablation)

Unstructured markdown (`AGENTS.md`, `CLAUDE.md`, rules, skills, spec docs) is a context liability unless empirically justified.

1. **Inventory & Classify**: List every file and byte size; classify each *individual claim* into:
   - *Restates code/types/scripts* → **Delete immediately**.
   - *Mechanically enforceable* → **Convert into type/lint/test/CI**, verify failure on a real violation, then **delete the prose completely** (no duplicates).
   - *Irreducible judgment call* → Candidate to keep only if concise (keep operational/security guardrails until real enforcing code exists).
2. **Shrink Always-On Root Files**: Move task-specific judgment calls out of always-on root files (`AGENTS.md`, `CLAUDE.md`) into on-demand skills or path-scoped rules.
3. **Blinded 3-Arm Ablation Eval** (for remaining prose):
   - Pick 1–2 representative real repo tasks with an objective rubric and automated probe tests.
   - **Pre-register a prune rule** before running (e.g., drop the larger text set unless its median beats the smaller set by >= 2 points with zero probe regressions).
   - Run **3 fresh isolated replicates** per arm on clean commits differing *only* in the text under test:
     - **Arm A**: Full current instructions/skills.
     - **Arm B**: Domain-only instructions.
     - **Arm C**: Minimal root instructions only (0 skills / 0 extra docs).
   - **Audit raw transcripts for leaks**: Separate files actually opened from files sitting unused in the system prompt; flag any reads of git history, sibling branches, or other runs.
   - **Grade blinded artifacts only**: Strip branch names, SHAs, and notes; score via automated probes + a separate cross-vendor judge model (counterbalance A/B order).
4. **Enforce the Rule**: Report medians, spreads, probe pass rates, unused docs, and before/after byte sizes. Delete everything failing the pre-registered prune rule — no rationalizing. Convert recurring replicate failures into tests or lints, never new prose.
