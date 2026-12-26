# Playbook: Promote the prompt (slop → professional)

Trigger: the user's request is vague, slangy, or non-expert ("slop"), OR the user asks "turn this into a proper prompt". Default stance: **the agent owns prompt quality** — never feed an under-specified request downstream when you can promote it first. The user does not need expertise; that is what you are for.

## The pipeline

### 0. Classify
Route by task type (table in `../SKILL.md`). If the request is genuinely ambiguous AND high-stakes, run the grill (`grill-for-intent.md`) — but only 3–5 questions, only slots that change the build (failure modes, pre-decided forks, the tradeoff, done-check). Otherwise: proceed and mark your inferences.

### 1. Intent parse — the terminology layer
- Extract from the slop: goal verb, objects, constraints, tone, deliverable, and what "done" means to the user.
- **Terminology translation**: map the user's words to domain-standard terms — glossary first (`memory/glossary.md`), else the domain's standard vocabulary. This is where "یه چیزی که کاربرا ثبت‌نام کنن" becomes "authentication & user registration flow". Keep the user's exact wording wherever it was already precise.
- Two audiences, two registers: the **prompt** speaks professional terminology; the **conversation** keeps the user's words and teaches the term back in one line ("همان signup — اصطلاحاً onboarding"). The user levels up without a lecture.
- Never invent domain facts as if the user stated them. Never add a requirement that contradicts one they did state.

### 2. Promote — the canonical brief
Assemble on the fixed seven-slot skeleton (template below). Typical length 150–400 words. Standing rule: **describe OUTCOME and ACCEPTANCE at high resolution; leave METHOD open.** Never prescribe libraries, algorithms, or implementation steps unless the user's own words already did.

1. **Goal + register** — one sentence what, plus a deliberate style/lane.
2. **Component inventory** — explicit nouns: every part the output must contain. Each noun becomes something the result can visibly be missing.
3. **Failure modes as prohibitions** — name the lazy/average version of this output and forbid each ("no placeholder text", "no extra abstractions"). Highest-leverage slot.
4. **Pre-decided forks** — resolve what the model would otherwise guess: scope (blank slate vs build-on-X), format, allowed inputs/assets/libs, who picks tools.
5. **The central tradeoff, with a stated lean** — "quality vs speed — keep it smooth without an obvious quality sacrifice."
6. **Verification loop** — how to test: run it, screenshot it, the concrete defect list to check, fix, re-verify against a final acceptance list.
7. **Response shape** — what comes back (files touched, evidence, self-report).

Marks and honesty:
- Mark every line you inferred (not stated or clearly implied by the user) with `[inferred]`.
- After the prompt, append **"Assumptions to confirm"** — at most 5 bullets: the inferences that most change the result if wrong.
- The prompt must survive one find-and-replace that strips `[inferred]` marks — keep it copy-paste clean.

### 3. Deliver in the right mode
- **quick** (default for vibe users): run the promoted brief immediately; show only "Assumptions to confirm" + the result. The user wants outcomes, not machinery.
- **verbose**: show the promoted brief (collapsible) + assumptions + run — when the user wants to learn or steer.
- **prompt-only**: stop and hand over the brief — when the user will paste it into another tool (v0, Lovable, Midjourney…).
- Offer to save the promoted brief to `memory/prompts/<name>.md`. It is a reusable asset and it survives context loss.

### 4. Follow up — the closed loop
- Verify against the acceptance list in slot 6. Evidence, always.
- On failure: produce a **textual gradient** — one line naming what the brief got wrong ("it optimized for X but I needed Y") — then revise the PROMPT and re-run. Two strikes → change the shape (split the slice, add one example, switch model), not the wording. (OPRO-lite: prompt history + what scored, not blind retries.)
- On success: record the winning pattern in `memory/` (terms added to glossary + the brief that worked). Teach back 1–2 lines on the terminology choices.

## The seven-slot skeleton

```markdown
## Goal + register
[outcome in one sentence] — register: [style/lane, deliberately chosen]

## Components (must all be present)
- [noun] — [one line]
- ...

## Must NOT
- [the lazy version of this output, forbidden]
- ...

## Decided up front
- Scope: [blank slate | build on X]
- Deliverable: [format]
- Inputs allowed: [assets/libs/none]

## Tradeoff
[the central tension] — lean: [which side and why]

## Verify (acceptance)
1. [check — command/screenshot/walkthrough]
2. ...
Fix everything found, then re-run this list.

## Respond with
[evidence + files touched + self-report]
[inferred lines carry the marker `[inferred]`]
```

## Anti-patterns (post-mortem of the retired Anthropic prompt improver)

- **Verbosity creep**: chain-of-thought on every task = output-token cost on every call. Add reasoning steps only for genuinely multistep tasks.
- **Generic reasoning steps** that don't match the task — the model guessing a procedure the user must later un-teach.
- **Prefills** to steer output: broken on newer models (400 errors). Put the format rule in the instructions instead.
- **Inventing requirements** the user never stated — that is what `[inferred]` marks and "Assumptions to confirm" exist for.
- **Silently dropping the user's constraints** while "improving" the wording.

## Sources of the pattern

Product/feature name: **prompt rewriting / prompt enhancement / prompt improver**. Academic umbrella: **Automatic Prompt Engineering (APE)** and **Automatic Prompt Optimization (APO)** with **meta-prompting** and **textual gradients**. The artifact this playbook produces is a **spec-grade brief** — the same object Spec-Driven Development calls the spec: it survives the context window and makes wrongness visible.
