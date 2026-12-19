# Playbook: Grill for intent

Purpose: unstated assumptions are the #1 cause of "the agent didn't do what I want". Interview the vibe until the decisions only the user can make have been made. Batch 3–7 questions per round; every question must change what gets built. If it wouldn't change anything, don't ask it.

## Question bank (pick, don't dump)

- **User & job** — Who uses this? What are they doing when they reach for it? What goes wrong for them if this feature is missing or broken?
- **Scope** — What is explicitly OUT? Which single flow is v1? What should the agent refuse to do in this task?
- **Data shape** — What are the core objects and their fields? Where does data come from and go? Persisted or ephemeral?
- **UX** — Walk me through the main flow screen by screen. What must be visible at first glance? What happens on error?
- **Constraints** — Stack preferences? Offline or online? Performance, privacy, accessibility limits? Existing code that must be respected?
- **Taste** — Name one product that feels right and one that feels wrong. What exactly is the difference?
- **Definition of done** — How will we prove it works: a test, a screenshot, your own walkthrough? What should exist when we're finished?

## Rules

- Ask only what the user can answer. Never defer taste questions to the agent — that is where slop is born.
- One question, one decision. "How should auth work?" is three questions (who, how, where stored).
- If the user says "you decide": decide, present the decision as a line in the mini-spec, move on. Don't bounce it back.
- Surface contradictions immediately ("you said offline, but also sync — which wins?").
- Stop grilling when the next question wouldn't change the build. Grilling is a scalpel, not a ritual.
- Read the room: a quick fix needs 2 questions, a new product needs 2 rounds.

## Output: the one-page spec

Exactly one page, six blocks, confirm with the user before any prompt is written:

1. **Goal** — one paragraph, user-centered.
2. **Non-goals** — bullet list of what we are deliberately not doing.
3. **Data shapes** — named types with fields (prose or TS-like sketch).
4. **Flows** — the v1 flow step by step, plus error behavior.
5. **Constraints** — stack, perf, privacy, files not to touch.
6. **Done-check** — the proof we will demand at Verify: test names, expected output, or a walkthrough.

The spec is the anchor for every later prompt and every repair. When the agent drifts, re-prompt from the spec — never from the agent's own output.
