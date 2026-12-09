# 14 High-Frequency Prompting & Agent Pitfalls

Distilled from Lauren Tan (`@poteto`) and `pstack/docs/guide/10-recipes-and-pitfalls.md`.

| # | Pitfall | Why It Fails | What to Do Instead |
|---|---|---|---|
| **01** | **Hand-coding a skill/step choreography in your prompt** (*"first run X, then Y, then Z"*) | Disrupts proven workflows, misses implicit checks, and micromanages the "how". | State **Goal**, **Done check**, **Proof**, **Clues**, and **Hard constraints**; name specific techniques only to override defaults. |
| **02** | **Giving an unfalsifiable done condition** (*"make it better"*, *"work for an hour"*) | Autonomous loops have no pass/fail oracle and drift into busywork. | Specify concrete pass/fail commands, fixtures, invariants, or artifacts (`done means...`). |
| **03** | **Injecting your own root-cause theory upfront** | Anchors the agent and narrows its search space onto your (possibly wrong) hunch. | Ask the agent to restate the problem in its own words and investigate first; share hunches afterward. |
| **04** | **Accepting the first design sketch** | Locks in the model's first local optimum. | Build 2–3 competing prototypes (`Exhaust the Design Space`) and choose from observed evidence. |
| **05** | **Running adversarial review on abstract paper plans** | Without real code or prototypes, reviewer agents hallucinate theoretical risks and YAGNI nitpicks. | Answer open questions with small prototypes first, then invest verification tokens in empirical + formal checks. |
| **06** | **Sharing one git worktree across parallel agents** | Concurrent agents overwrite each other's files, contend on ports, and corrupt build artifacts. | Isolate every attempt in its own branch/worktree or cloud sandbox (`Separate Before Serializing Shared State`). |
| **07** | **Starting autonomous loops before closing verification** | A loop that cannot self-verify just generates unchecked slop faster. | Build and run an end-to-end verification harness first, then scale loops and parallelism. |
| **08** | **Trusting unvetted performance numbers** | Warm caches, debug vs. release mismatches, or skipped code paths fabricate fake speedups. | Run the 7-point benchmark checklist (`Explain the Number`); accept only `faster`, `slower`, `no measurable difference`, or `inconclusive`. |
| **09** | **Repeatedly correcting the same mistake in chat** | Chat corrections vanish on the next session; agents keep copying existing repo patterns. | After the 2nd occurrence, encode the fix into architecture, types, a lint rule, or a test (`Encode Lessons in Structure`). |
| **10** | **Confusing competitive bake-offs with parallel fan-out** | Using competing solutions for sharded scanning wastes tokens; using sharding for ambiguous designs misses better architectures. | Use **bake-offs (arena)** for competing approaches to the *same* design problem; use **fan-out (swarm)** for disjoint slices/modules. |
| **11** | **Blindly accepting every bot or human review comment** | Review feeds mix real bugs with noise and false positives. | Reproduce and empirically verify each finding; keep only proven fixes and log why noisy comments were dropped. |
| **12** | **Passing pseudo-names like `auto` as literal subagent model slugs** | Breaks subagent routing when a harness expects model omission for parent inheritance. | Omit the model field when intending to inherit the parent session model. |
| **13** | **Declaring victory on a green build** | Passing compilation only proves syntax/types compile, not that behavior works. | Demand runtime evidence: command output, failing→passing tests, recordings, screenshots, or storage readbacks (`Prove It Works`). |
| **14** | **Adding or editing skills/rules without review & ablation** | Bloated prose silently degrades model performance across every future task. | Audit prose (`no-prose`), prune dead text, and keep only concise rules proven to earn their context window. |
