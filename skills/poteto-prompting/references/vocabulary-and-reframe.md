# Vocabulary Leverage, Reframing & Prompt Sharpening

> *"Learn new words. You can only ask for what you can imagine."* — Lauren Tan (`@poteto`, 2026-12-02)
> *"Knowing the right word incantations to get an agent to produce a desired goal almost feels like spellcasting... words become the interface between you and the genie."* — Lauren Tan (`@poteto`, 2026-10-13)

---

## 1. The 12 High-Leverage Engineering & UX Terms

Precision vocabulary compresses entire design patterns into two words.

| Term | Domain | Plain Meaning | How to Use in a Prompt |
|---|---|---|---|
| **`coyote time`** | Game Feel / Interaction | Brief grace window (80–150ms) after leaving a ledge/boundary where the action still registers. | *"Add 100ms coyote time on jump and swipe-cancel edge boundaries."* |
| **`hitstop`** | Game Feel / Motion | Deliberate 30–100ms freeze frames on impact to convey weight and tactile punch. | *"Add subtle hitstop on collision / destructive confirmation."* |
| **`impact frame`** | Visual / Animation | 1–3 high-contrast flash frames (silhouette, inversion, speed lines) at peak transition. | *"Insert 1–2 high-contrast impact frames at the peak burst transition."* |
| **`perceived latency`** | Frontend / UX | Subjective wait felt by the user (improved via skeletons, preloading, instant feedback even if backend time is unchanged). | *"Reduce perceived latency on route transitions and submit actions."* |
| **`optimistic UI`** | Frontend / UX | Render the expected success state immediately on user action; roll back cleanly only if the server call fails. | *"Implement optimistic UI with deterministic rollback and error toast on failure."* |
| **`graceful degradation`** | Frontend / Resilience | Retain core usability when APIs time out, networks drop, or browser features are missing instead of crashing. | *"Ensure graceful degradation when the API times out or JS fails."* |
| **`progressive disclosure`** | UX / Information Architecture | Show only primary actions/facts upfront; fold secondary controls and raw payloads into expandable layers. | *"Apply progressive disclosure to secondary controls and raw payloads."* |
| **`information scent`** | UX / Navigation | Clarity of labels/previews so users accurately predict what lies behind a click before clicking. | *"Strengthen information scent on navigation labels and cards — replace vague 'Learn more' buttons."* |
| **`liveness`** | Distributed / Formal | "Something good eventually happens" — queues drain, requests finish, no starvation (contrasts with *safety*: bad things never happen). | *"Verify both safety and liveness properties for this worker queue."* |
| **`deadlock freedom`** | Concurrency / Formal | System can never enter circular lock waiting where all progress halts permanently. | *"Prove deadlock freedom via strict lock ordering or bounded timeouts."* |
| **`linearizability`** | Distributed Storage | Strongest single-copy illusion: every operation takes effect atomically between invocation and response; subsequent reads see the latest write. | *"This ledger path requires linearizability, not eventual consistency."* |
| **`vacuously true`** | Logic / Testing | Universal assertion ("for all X, if P then Q") passes trivially because zero elements satisfy P (e.g., empty arrays or over-mocked tests). | *"Audit every test assertion and invariant to ensure none are vacuously true."* |

---

## 2. The Reframe Protocol (Unlock Expert Vocabulary)

Use when the user knows roughly what they want to build but struggles to articulate it cleanly.

1. **Ground in primary artifacts**: Start from the user's actual code, files, and raw description — never from a secondary summary.
2. **Disambiguate first**: If the description could refer to 2–3 distinct problem shapes, list each candidate with its one-word/phrase name and the distinguishing signal. Pick the most likely one and state why.
3. **Teach 8–12 ranked terms** (ordered by how much each term changes what gets built):
   - Plain one-sentence definition.
   - Which part of the user's description it names.
   - One verified real project, paper, or system using the term that way (verify every link; cut unverified citations).
   - What it unlocks the user to ask an agent for.
4. **Borrow from 2–3 neighboring fields** that solved the same structural problem under different names:
   - What transfers cleanly.
   - Where the analogy breaks.
   - Which terms flow back into the user's domain.
5. **Surface blind spots**: Name what the user did not mention but should care about.
6. **Rewrite the description** using the new vocabulary. No padding.

---

## 3. The Sharpen Protocol (Make a Task Deeper, Not Bigger)

Deliver a sharper prompt *before* executing the task. Answer four questions first:

1. **Expert delta**: What would a top professional in this field do here that the user is not asking for?
2. **Rawest source**: What is the rawest primary material they would start from instead of digested summaries?
3. **Methods & tools**: What specific techniques, tools, or instruments would they use?
4. **External oracle**: What, other than the user or the agent, proves the result is right?

Then rewrite the prompt to request exactly those four upgrades, explicitly instructing the agent to:
- **Prototype any choice an experiment can settle** and recommend an option backed by observed data.
- **Reserve product/taste decisions** (which no experiment can settle) for the human.

---

## 4. Distilling an Implementation into an Executable Spec Prompt

When you need an agent to reproduce or build a complex system with tight rules, distill the architecture into dense, unambiguous prose where every invariant, timing rule, and fallback is named explicitly.

**Reference exemplar (`tibo.dog` live music & DJ stem-mixing prompt, 2026-11-08)**:
> *"`tibo.dog`'s music is synthesized live in an AudioWorklet. The chip is a Game Boy-style synth with two pulse voices, a 4-bit wave voice, a noise voice and two sound-effect voices, over a stereo synthwave bed: bass, pad, drums, sidechain ducking, ping-pong delay and reverb. The main thread turns game events into music and sound cues and posts them to the worklet, which renders every sample.*
>
> *Melodies are written by hand as step-sequenced pattern lines, one token per step, played in an order list. Pulse 1 sings the lead. Pulse 2 plays the arp, a chord cycled at 60 Hz, such as C4:47 for C, E and G. The wave voice plays the counter-melody, and the bed carries the bass line and pad chords. Every song runs at 128 BPM, and the biome songs and the first boss song are versions of one main theme. Intensity brings the melody in by layers, with the lead entering at 0.5 and the counter at 0.85. Nothing generates or transposes notes at runtime.*
>
> *Music plays on two decks. A plain song change is a two-bar crossfade that starts on a bar line. During a run, a DJ mixes songs like a live set. It holds each song for at least sixteen bars, starts a mix only on an eight-bar phrase, and overlaps the decks for four bars. Each song is split into stems (lead, arp, counter, bass, pad), and the stems trade decks on the swap bar. The DJ picks the mix by how closely the two songs match. Two versions of the same theme blend, layering both songs' lead, arp and pad while the bass and counter swap. Songs that share a bar grid duet, with both leads playing across the overlap while the backing changes songs. Any other pair gets a melody mix, which keeps the outgoing lead singing over the incoming backing."*

**Why it works**: Zero hand-waving, exact numerical invariants (60 Hz, 128 BPM, 0.5 / 0.85 thresholds, 16-bar hold / 8-bar phrase / 4-bar overlap), explicit negative constraint (*"Nothing generates or transposes notes at runtime"*), and exhaustive branching logic.
