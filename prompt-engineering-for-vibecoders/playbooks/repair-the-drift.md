# Playbook: Repair the drift

Use when an agent-written session goes off the rails: wrong thing built, slop, broken code, forgotten context, scope creep, or a false "done". Drift is normal; compounding it is the bug.

## Procedure

1. **Stop and checkpoint.** First prompt after drift: "Restate the goal, the done-check, and what is left — then continue." Drift dies when restated. Do not accept new code until the restatement matches the spec.
2. **Classify** against the failure table in `../SKILL.md` (wrong-thing / slop / broken / forgot / scope-creep / fake-done). The class selects the repair; don't improvise.
3. **Roll back before re-prompting.** Never build on drifted code. Revert the commit, reset the branch, or stash it as `failed-attempt-N`. A dirty tree re-seeds the drift.
4. **Re-prompt from the spec**, never from the agent's output. Re-issue the craft prompt with a repair header: what was wrong, the fence that was missing, and the same done-check.
5. **Two strikes rule.** Two failed runs of the same brief → stop re-running. Change the prompt shape instead: add a worked example, split the slice smaller, name the data shape harder, or switch to a stronger model for that step. Same prompt, third try is gambling.
6. **Record the lesson.** Append to the session log; if the tripwire will recur, encode it as a fence in `../templates/prompt-blocks.md` so the next prompt is born pre-patched.

## Repair headers (copy, fill)

- **Wrong thing**: "The previous attempt changed X, which the spec forbids. Non-goals: [...]. Revert X, then do only [...]."
- **Slop**: "The previous diff added abstractions/comments/helpers beyond the task. Smallest diff only: [...]. Delete anything that exists only to look thorough."
- **Broken**: "The previous attempt claims done but [...]. Reproduce the failure first (paste the exact output), find the root cause, then patch. Do not patch the symptom."
- **Forgot**: "Ground yourself in memory/ (glossary + ADRs) before editing. In particular ADR-[n] binds this task: [...]."
- **Fake-done**: "Answer exactly two questions before continuing: What did you run? What did it print?"

## Hard stops (hand back to the human)

- The repair would touch signing keys, credentials, production data, or user content.
- The spec itself is wrong — re-grill instead of re-prompting.
- Three distinct failures on one slice: the slice is mis-sized. Go back to the spec and re-cut.
