# Playbook: Craft the prompt

Turn a confirmed spec into one prompt = one verifiable unit of work. A prompt is a brief for a senior engineer who has never seen the project: complete on what matters, fenced on everything else.

## Procedure

1. **Slice.** Pick the vertical slice that ends in a check (one behavior, wired end to end — not "all the models" or "all the UI").
2. **Fill the 4-block.** Use `../templates/prompt-blocks.md`. INSTRUCTIONS → CONTEXT → TASK → OUTPUT FORMAT, in that order: the agent reads the fence before the job.
3. **Fence it.** Smallest diff; no new dependencies unless named; files/areas not to touch; "ask if ambiguous" instead of guessing.
4. **Inline the check.** The acceptance test goes IN the prompt ("when done, run X and paste the output"), not in a hope.
5. **Read it adversarially.** What could a lazy agent produce that technically satisfies this prompt? Patch that hole with an explicit negative ("do not solve this by adding a flag").
6. **Add an example only where taste matters** (copy tone, UI polish, naming). One example beats three adjectives.

## Must-haves by prompt type

| Type | Must-have |
|---|---|
| Feature | data shapes, flow steps, error behavior, done-check |
| Bug fix | exact repro steps, expected vs actual, "root-cause before patch" |
| Refactor | "behavior-preserving", the characterization check that must keep passing |
| Perf | the baseline number and how it was measured; target metric |
| Review | the diff range, the severity bar ("blocking bugs only"), evidence format |
| Ship | the verification list (tests, lint, build), PR description template |

## Size discipline

- If the prompt has two acceptance checks, it is two prompts.
- If CONTEXT exceeds what a newcomer needs to do the job, the slice is too big or the memory is missing — fix one of them.
- Prefer file pointers over pasted code. The agent can read; your context window is the scarce resource.
