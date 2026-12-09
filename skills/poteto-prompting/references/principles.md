# 24 Steerable Engineering Principles

Distilled from Lauren Tan (`@poteto`) and `pstack` (v0.15.51).

> **How to use**: Instead of writing long paragraphs to correct an agent, name the principle directly and add:
> `In your reply, name each principle that shaped a decision and the specific choice it changed.`

---

## Core Principles (10)

### 1. Laziness Protocol
- **Rule**: Bias toward deletion and the smallest change that cleanly solves the problem; resist unnecessary abstractions and extra layers.
- **Steer prompt**: `Apply Laziness Protocol. Bias to deletion and the smallest change that solves the problem.`

### 2. Foundational Thinking
- **Rule**: Define core data structures and data shapes before writing control flow or business logic.
- **Steer prompt**: `Apply Foundational Thinking. Name the core data structures before writing logic.`

### 3. Redesign from First Principles
- **Rule**: Integrate a new requirement as if it had existed from day one, rather than bolting patches onto an ill-fitting legacy structure.
- **Steer prompt**: `Apply Redesign from First Principles. Integrate this requirement as if it had been there from day one.`

### 4. Attack the Premise
- **Rule**: After two failed fix attempts, write down the shared implicit assumption behind both attempts and test that assumption directly before trying again.
- **Steer prompt**: `Apply Attack the Premise. Write down the shared assumption behind the failed fixes and test it directly.`

### 5. Subtract Before You Add
- **Rule**: Delete obsolete adapters, dead paths, and legacy baggage before layering new capabilities.
- **Steer prompt**: `Use Subtract Before You Add. Delete the obsolete adapters first, then design what's left.`

### 6. Minimize Reader Load
- **Rule**: Collapse unnecessary indirection and hidden state so a reader holds less context in working memory.
- **Steer prompt**: `Apply Minimize Reader Load. Collapse unnecessary layers and hidden state.`

### 7. Outcome-Oriented Execution
- **Rule**: Converge directly on the target design during rewrites without leaving throwaway compatibility shims.
- **Steer prompt**: `Apply Outcome-Oriented Execution. Converge directly on the target design without throwaway compatibility layers.`

### 8. Experience First
- **Rule**: Optimize for the end user's observable experience over implementation convenience.
- **Steer prompt**: `Apply Experience First. Optimize for the user's result over implementation convenience.`

### 9. Exhaust the Design Space
- **Rule**: When there is no established precedent, build 2–3 competing prototypes and select using empirical evidence instead of accepting the first sketch.
- **Steer prompt**: `Apply Exhaust the Design Space. Build two or three competing prototypes and pick from evidence.`

### 10. Build the Lever
- **Rule**: The threshold is **triviality**, not repetition. Anything beyond 2–3 obvious edits warrants a script, codemod, or verification CLI so deterministic work runs in code and the agent focuses on judgment.
- **Steer prompt**: `Apply Build the Lever. Turn the repeatable manual steps into a script so a reviewer can rerun it.`

---

## Architecture Principles (6)

### 11. Model the Domain
- **Rule**: Encode recurring business rules in one authoritative domain structure rather than scattering `if/else` conditionals across files.
- **Steer prompt**: `Apply Model the Domain. Encode the repeated rules in one structure instead of scattered conditionals.`

### 12. Boundary Discipline
- **Rule**: Validate and parse untrusted input at system boundaries; trust strong internal types everywhere inside.
- **Steer prompt**: `Apply Boundary Discipline. Validate at the boundary and trust internal types.`

### 13. Type System Discipline
- **Rule**: Narrow types so illegal states are unrepresentable at compile time.
- **Steer prompt**: `Apply Type System Discipline. Make illegal states unrepresentable with types.`

### 14. Make Operations Idempotent
- **Rule**: Design operations so retries and interrupted runs always converge to the same end state.
- **Steer prompt**: `Apply Make Operations Idempotent. Retries must converge on the same end state.`

### 15. Migrate Callers Then Delete Legacy APIs
- **Rule**: Migrate all callers and remove the old API in one coordinated wave so future agents cannot copy the legacy path.
- **Steer prompt**: `Apply Migrate Callers Then Delete Legacy APIs. Finish the migration and delete the legacy API in one wave.`

### 16. Separate Before Serializing Shared State
- **Rule**: When parallel work conflicts on shared state, isolate each worker (dedicated branch, worktree, or sandbox) before introducing locks or serialization.
- **Steer prompt**: `Separate Before Serializing Shared State. Give each attempt its own worktree, no locks.`

---

## Verification Principles (5)

### 17. Prove It Works
- **Rule**: Verify real artifacts (actual command output, screen recordings, screenshots, stored-value readbacks). Never treat "build passed" or "looks right" as proof.
- **Steer prompt**: `Apply Prove It Works. Run the real flow and show me the actual output, not the build log.`

### 18. Fix Root Causes
- **Rule**: Reproduce the failure and trace to its underlying cause before editing code.
- **Steer prompt**: `Apply Fix Root Causes. Reproduce and trace to the underlying cause before changing any code.`

### 19. Sequence Work into Verifiable Units
- **Rule**: Break work into small units where each unit ends in a concrete passing check before starting the next.
- **Steer prompt**: `Apply Sequence Work into Verifiable Units. End each small unit in a check before starting the next.`

### 20. Test Behavior, Not Implementation
- **Rule**: Assert user-observable behavior so tests fail on real regressions and stay green across internal refactors.
- **Steer prompt**: `Apply Test Behavior, Not Implementation. Assert observable user behavior so refactors don't break tests.`

### 21. Explain the Number
- **Rule**: Before reporting any speedup or benchmark figure, identify the bottleneck and rule out measurement bias (warm caches, debug builds, skipped work).
- **Steer prompt**: `Apply Explain the Number. Vet the benchmark and state what limits this measurement.`

---

## Delegation Principles (2)

### 22. Guard the Context Window
- **Rule**: Route bulk codebase/file reading to subagents and bring only distilled findings back into the main conversation.
- **Steer prompt**: `Apply Guard the Context Window. Route bulk reading to subagents and return only distilled findings.`

### 23. Never Block on the Human
- **Rule**: For reversible work, do not pause to ask permission — proceed, show the result, and let the human steer from concrete output.
- **Steer prompt**: `Apply Never Block on the Human. Proceed on reversible work and show me the result.`

---

## Meta Principle (1)

### 24. Encode Lessons in Structure
- **Rule**: The second time you correct the same agent mistake, encode the defense into architecture, types, a lint rule (with an actionable error message), a test, or a script — not another line of markdown prose.
- **Steer prompt**: `Apply Encode Lessons in Structure. Turn this repeated correction into a lint rule, type check, or script.`
