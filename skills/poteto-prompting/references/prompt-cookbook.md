# Poteto Prompt Cookbook (Symptom Clinic + 39 X Prompts + 8 Essay Prompts)

Verbatim English prompts and core techniques distilled from Lauren Tan (`@poteto`) across X (39 curated tutorials from 174 primary tweets) and 8 long-form essays (snapshot: 2026-12-09).

---

## Part 1: Symptom-Indexed Prompt Clinic (8 Urgent Scenarios)

Pick what just went wrong and copy the matching prescription.

| # | Symptom (你遇到的卡點) | Mode / Principle | Ready-to-Use Verbatim Prompt |
|---|---|---|---|
| **01** | Messy requirements; afraid the agent will misunderstand and waste an hour | Align First (`in-your-own-words`) | `restate in your own words what you think my goals are and what the problem i'm trying to solve is` |
| **02** | Asking AI to "optimize" or "refactor" only produces timid 2-line tweaks | Delusional Amplification (`sharpen`) | `make this 100x faster` / `delete half the codebase without breaking anything` / `turn every bug we've ever fixed into a property test` / `find all implicit invariants, formally prove them or find counterexamples` |
| **03** | You know the feel/behavior you want, but lack the expert vocabulary to ask for it | Vocabulary Reframe (`reframe`) | `Teach me the 8-12 expert words for what I'm building (plus 2-3 neighboring fields that solved the same problem), then rewrite my description using those terms.` |
| **04** | Agent says "fixed / build passed", but it fails or fakes speedups when actually run | Empirical Verification (`Prove It Works`) | `be empirical. prove empirically with real command output, before/after measurements, or recordings — not just a green build.` |
| **05** | You corrected the same silly mistake 3 times in chat, and new sessions repeat it | Codebase-as-Memory (`correct`) | `Look through past commits and find the most common pitfalls agents fall into. Fix each class at the highest layer: architecture, types, lint rules whose errors name the fix, or tests — not prose.` |
| **06** | `AGENTS.md`, rules, and skills keep growing thicker while the agent gets dumber | Prose Audit (`no-prose`) | *(See Full 4-Step Audit Prompt in Section 4 below)* |
| **07** | Want the agent to run big work overnight without getting stuck or wrecking main | Overnight Contract (`figure-it-out`) | `I'm going to bed. Migrate every caller to the new parser in a fresh worktree off <base>. Done means zero old callers, all parser fixtures pass, old API deleted. Keep a decision log. Don't ask me before committing. Loop until done. If you're truly stuck after a few hours, stop and write up why.` |
| **08** | Taking over an unfamiliar module or messy production bug without blind edits | Read-Only Recon (`how` / `why` / `teach`) | `Read-only first — do not change any code yet. Trace how this works at runtime, check git/PR history for why it was built this way, and explain the tradeoffs so I can verify we're fixing the root cause.` |

---

## Part 2: Intent Alignment & Deepcoding Prompts

### 1. Restate Goals & Problem (`2026-09-29`, 13.6K likes)
```text
restate in your own words what you think my goals are and what the problem i'm trying to solve is
```
- **Voice brain-dump combo**: *"just yap for 10 minutes over voice and then ask it to restate the problem and your goals"*
- **Thread compression (Essay: pstack Pt. 2)**:
```text
read this thread. restate in your own words and in plain english what you think the underlying issue is
```
- **Insight**: Cheapest defect interception — catches misunderstanding in 10 seconds before a single line of code is written, without anchoring the agent on your own (possibly wrong) theory.

### 2. Multi-Stream Executive Catch-Up (`2026-10-10`, 4.3K likes)
```text
catch me up on everything since my last message, and if there are any action items for me give me enough context (exec summary) to make a call
```
- **Insight**: Once parallelism scales (e.g., 16 concurrent projects), the bottleneck shifts from *writing* to *reading*. Compress context into decision briefs.

### 3. Goal vs. Process Handoff Series (Essay: *Automate Anything with Grok Bot*, `2026-11-18`)
- **Anchor identity on the goal**:
  `This is the goal I want you to be responsible for: <goal>.`
- **Reverse-interview when goals are fuzzy**:
  `I'd like you to be responsible for a goal, but I'm not sure how to best describe it. Can you ask me some questions and interview me until we have a goal that I'm happy with?`
- **Process handoff with explicit plan-only gate**:
  `This is how I usually do this goal myself: <process>. I want you to think about how you can take this over completely from me. Before you begin, restate what you think my goal and process is in simple English so I can give you feedback and confirm it. I don't want you to start executing on this yet, let's focus on getting the process planned first.`
- **Challenge the process against the goal**:
  `Review our process against my original goal, and if you see a way to make it better or more efficient, let me know.`
- **Extract tacit judgment rules one question at a time**:
  `Help me figure out what I haven't told you about this process yet. Ask me questions about how I make decisions, where I get my information, how I check the work, and when you should ask me for help. Ask one question at a time, then walk me through a few examples so I can give you feedback before we automate this.`

### 4. Five-Element Task Framing (Essay: *How I Use Cursor* & *pstack Guide*)
- **Feature with proof**:
  `add a --json flag to this command. text output stays byte-identical. verify both and show me the evidence.`
- **Bug fix with all 5 elements (Goal, Clue, Constraint, Done Check, Proof)**:
  `the csv export drops its last row since yesterday's deploy. failing job id is 4812. repro first, then fix. done means the 60k-row fixture exports every row. show me the row counts before and after.`
- **Visual regression with concrete oracle**:
  `the row spacing is too tall when this flag is on. the second image is correct. repro and fix until it matches.`
- **Explain tradeoffs (`teach`)**:
  `explain why you implemented it this way and not <other way>. what were the tradeoffs you made and why?`
- **Competing prototypes (Plan through code)**:
  `build two prototypes of <feature> so we can compare. use a separate isolated agent/worktree for each, verify both, and show screenshots/metrics so I can pick.`
- **Verifiable migration plan**:
  `create a plan to migrate <module> to <target>. break the migration into small, verifiable PRs. each PR must have regression tests and live verification steps. final behavior must be 100% identical.`

---

## Part 3: Prompt Amplification & Vocabulary Leverage

### 5. Delusional Prompts (`2026-11-28`, 38.2K likes)
```text
your prompts should feel a little delusional:
• make this 100x faster
• delete half the codebase without breaking anything
• turn every bug we've ever fixed into a property test
• find all implicit invariants, formally prove them or find counterexamples
```
- **Insight**: Extreme goals act as a search-direction amplifier — forcing structural, algorithmic, or architectural leaps instead of conservative local patches — when paired with hard verification bounds.

### 6. Vocabulary Is Capability (`2026-12-02`, 13.9K likes & `2026-11-24`, 5.2K likes)
- *Core maxim*: `learn new words. you can only ask for what you can imagine.`
- Pair `/reframe` (teach 8–12 domain words + neighboring-field analogies) with `/sharpen` (4 expert questions to deepen a task without expanding scope). See [vocabulary-and-reframe.md](./vocabulary-and-reframe.md).

### 7. Distill an Implementation into a Spec Prompt (`2026-11-08`)
- Write out exact runtime architecture, numerical invariants, state transitions, and negative constraints (e.g., *"Nothing generates or transposes notes at runtime"*) so the prompt approaches an executable specification.

### 8. Writing Is Thinking (`2026-10-13`, 8.4K likes)
- Keep human authorship for authentic communication and clear thinking; clarity of language directly determines prompting precision.

---

## Part 4: Empirical Verification, Formal Checks & Prose Auditing

### 9. Sprinkle "Empirical(ly)" (`2026-11-29`, 9.3K likes)
```text
• be empirical
• prove empirically
```
- **Insight**: A single adverb shifts an agent from plausible storytelling to running real experiments and returning observable artifacts.

### 10. Four-Step Unstructured Prose Audit (`2026-12-03`, 18.2K likes)
```text
Audit all unstructured agent-facing text in this repo (AGENTS.md, skills, cursor rules, architecture/spec markdown docs) and replace as much of it as possible with executable code, types, lints, and tests. Then prove empirically what text actually earns its context window.

1. Inventory: list every doc, rule, and skill file, its byte size, and classify each claim into:
   - Restates code or types (delete)
   - Mechanically enforceable (convert into a linter, compiler check, typed API, or test, then delete the prose)
   - Irreducible judgment call (candidate to keep, only if concise)

2. Prune and enforce: move enforceable rules into CI/lints/tests first, delete the dead prose, and shrink root instructions to only what automated checks cannot catch.

3. Run a blinded ablation eval before keeping any remaining instructions/skills:
   - Pick 1 to 2 representative real tasks from this repo with an objective rubric and stress tests.
   - Pre-register a prune rule before running (for example: drop the larger text set unless its median beats the smaller set by at least 2 points).
   - Run 3 fresh isolated replicates per condition on clean commits that differ ONLY in the text under test:
     - A: full current instructions/skills
     - B: domain-only instructions
     - C: minimal root instructions only (0 skills/extra docs)
   - Audit transcripts for leaks (verify which files were actually opened vs just sitting in the system prompt).
   - Grade blinded diffs + built artifacts only (strip branch names, SHAs, and notes) using a separate judge model + automated probe tests.

4. Report the scorecard, which docs/skills were never opened, where extra text hurt or helped, and delete everything that fails the pre-registered prune rule. Turn any recurring failure modes into tests or lints, not new prose.
```

### 11. Empirical + Formal > Abstract Adversarial Review (`2026-11-03`, 11.2K likes)
- Abstract code reviews waste tokens on YAGNI nitpicks. Redirect those tokens to running the code empirically + formal verification on high-cost state machines.

### 12. Verification Is the Entrypoint (`2026-10-12`, 2.9K likes & `2026-07-30`, 1.5K likes)
- Verification artifacts must prove 3 things: (1) the work is correct, (2) it matches intent, (3) it is faster to review than reading the whole diff (e.g., videos, screenshots, traces, expect tests).
- Build a repo-local verification skill + **Feature Map** (user-POV navigation guide), and run periodic drift checks so the map stays honest.

### 13. State Machine Modeling + User-POV Statecharts (`2026-11-08`, 5K likes; `2026-10-29`, 7.2K likes; `2026-11-05`, 3K likes)
```text
Model these state machines formally (one verification skill per subsystem) and generate user-POV statechart diagrams for the most important user flows. Reproduce every counterexample path against the real code.
```
- **Limits**: Formal methods prove conformance to a spec, not human intent — always layer `Constraints/Types/Lints` + `Empirical Tests/Usage` + `Targeted Formal Checks`.

### 14. Performance Work: Trace First, Swarm to Confirm (Essay: *pstack Pt. 1* & *How I Use Cursor*)
```text
improve the initial loading time of our app. first take a trace of the status quo and identify opportunities for improvement. then do a targeted fix and run multiple isolated benchmark samples to confirm the win.
```

---

## Part 5: Codebase-as-Memory & Environment Hardening

### 15. The Inverse Pyramid of Trust (`2026-10-16`, 7K likes)
1. **Codebase improvements** (architecture, strong types, clear boundaries — make the easy thing the right thing)
2. **Static analysis** (lints, tests, CI, formal verification — deterministic, token-efficient)
3. **Prose** (`AGENTS.md`, rules, skills — minimal, judgment calls only)
4. **Human review** (hardest to scale — invest human time in environment design)

**Repo-hardening prompt**:
```text
1. Look through past code review comments and feedback on PRs, code, and architecture.
2. Review past commits and transcripts to find the most common pitfalls agents fall into (code quality, performance, or bugs).
3. Propose a plan to rearchitect the codebase so it is more agent-friendly. Answer open questions by prototyping rather than deferring to me, and back the plan with real data.
4. Before you begin, sharpen this prompt and restate it in your own words to confirm with me.
```

### 16. Stop Micromanaging — Fix the Environment (`2026-10-04`, 4.4K likes & `2026-10-12`, 4.6K likes)
- *"Your codebase is memory. Agents love extending what already exists."*
- *"Every weed you pull becomes a rule, so it can't grow back."* (`2026-08-20`, Gardener mindset)
- Encode constraints into filepaths & lints (`tibo.dog`, `2026-11-01`, 4K likes): e.g., put frame-loop code in `*.hot.ts` and add a lint rule banning heap allocations (`new`, object literals, closures) inside `*.hot.ts`.

### 17. Quick Fixes Considered Harmful (`2026-11-14`, 5.4K likes)
- Asking for the "smallest/quickest bandaid" degrades future output because the next agent copies that bandaid across the repo. Fix the root cause even if more invasive.

### 18. Ban Workaround Comments (`2026-10-13`, 5.1K likes)
```text
Spawn a parallel sweep over the repo to identify useless or workaround code comments we can prune. Return a high-level plan distinguishing which workarounds should be solved by refactoring/types/lints and which comments can be deleted outright.
```

### 19. Start With Nothing (`2026-06-12`) & Unstructured Text Is a Liability (`2026-12-03`, 8.6K likes)
- Start without giant pre-loaded rule packs or bloated `AGENTS.md`. Prompt, observe real failures, and only codify recurring failure modes — preferably as types, lints, or code structure first.

### 20. Name the Principles Used (`2026-10-14`, 3.4K likes)
```text
In your reply, name each principle that shaped a decision and the specific choice it changed.
```

---

## Part 6: Engineering Mindset, Demo-First & Bot Automation

### 21. Come Back With a Demo (`2026-11-14`, 9.9K likes)
- *"Don't ask if you should do the thing. Do it, then come back with a demo or something tangible."*
- Concrete prototypes eliminate 90% of abstract meetings and theoretical debates.

### 22. Good Engineering Over "Software Factory" Hype (`2026-11-06`, 8.2K likes & `2026-12-06`, 2.8K likes)
- Invest tokens in deterministic engineering checks; bet on empowering high-taste individuals rather than rigid centralized pipelines.

### 23. High-Quality Bot & Automation Design (`2026-10-31`, 10.8K likes; `2026-10-27`, 6.9K likes; `2026-12-01`, 3.6K likes; `2026-10-06`, 2.9K likes; `2026-08-13`, 1.5K likes)
- A few well-trained, focused bots beat a sprawling team.
- Have bots write skills for themselves and store them in a private Git repo to prevent context drift across long sessions.
- Ask bots which manual copy-paste steps they can automate, and **convert recurring work into scripts/code** (far cheaper in tokens than LLM loops).
- **Convert polling routines to event-driven triggers** with pre-filtering (`ask your bot to convert your routines to event based ones so it only wakes when it needs to`).
- Define strict permission boundaries upfront (e.g., `tibot`: read-only digest, skips spam, translates, **never posts for you**).
- Release/QA automation pattern: Release bot collects contributor blockers → triggers build → runs a directed + "chaos monkey" fuzz verification swarm → tags an owner engineer bot to triage, fix, and cherry-pick.
- **Yaron Minsky's codebase feedback checklist (`2026-10-26`, 2.7K likes)**: strong types (make illegal states unrepresentable) + property tests/fuzzing/deterministic simulation + expect tests (print & snapshot legible output to shrink review surface) + targeted formal proofs.
