# Templates: Prompt blocks

Fill the brackets, delete what doesn't apply, keep the order: **INSTRUCTIONS → CONTEXT → TASK → OUTPUT FORMAT**. The fence must be read before the job.

---

## Feature prompt

```
INSTRUCTIONS
You are working on [project]. Non-negotiables: smallest diff that meets the task;
no new dependencies [unless named here: ...]; do not touch [files/areas];
if anything is ambiguous, ask instead of guessing. Use these terms exactly
(memory/glossary.md): [terms].

CONTEXT
Spec excerpt: [...]. Data shapes: [Name { field: type, ... }, ...].
v1 flow: [steps]. Error behavior: [...]. Relevant files: [paths + one line each].
Binding decisions: [ADR-NNN: the rule in one line].

TASK
Implement [one behavior], end to end: [2–5 imperative steps].
Acceptance check: [test name / command / walkthrough that proves it].

OUTPUT FORMAT
1. Files touched (path — what changed, one line each).
2. Paste the acceptance check output.
3. Self-report: done-check met? (yes/no + one line). Anything you skipped, say so.
```

## Bug-fix prompt

```
INSTRUCTIONS
Root-cause before patching. Smallest diff. No refactors around the fix. [same fences]

CONTEXT
Repro: [exact steps]. Expected: [...]. Actual: [...]. Environment: [...].
Suspected area: [file paths] — suspicion, not fact.

TASK
1. Reproduce the failure and paste the exact output.
2. Trace it to the first place the system goes wrong; state the root cause in one line.
3. Patch there. Add a regression check: [test name].

OUTPUT FORMAT
1. Repro output pasted.
2. Root cause (one line) + why the patch fixes THAT, not the symptom.
3. Files touched + regression check output.
```

## Refactor prompt

```
INSTRUCTIONS
Behavior-preserving. No feature changes, no drive-by fixes, no new abstractions
unless the task names them. Characterization check [test/command] must pass
unchanged before and after.

TASK
[Restructure X to Y, scope: files...]

OUTPUT FORMAT
1. Before/after output of the characterization check.
2. Files touched + the structural change in one line each.
```

## Review prompt

```
INSTRUCTIONS
You are reviewing a diff for blocking bugs only: things that break behavior in
production, corrupt data, or violate [spec/ADR-NNN]. No style opinions.
For each finding: severity, exact file:line, the failure scenario, and the
minimal fix. If none, say "no blocking findings" — and nothing else.

CONTEXT
Diff range: [base...head]. What the change is supposed to do: [spec excerpt].
Known risk areas: [...].

OUTPUT FORMAT
Findings list (or "no blocking findings"). Each: BLOCKING|MAJOR — path:line —
scenario — minimal fix. End with: what you would test first if you owned this PR.
```

## Repair prompt (see ../playbooks/repair-the-drift.md)

```
INSTRUCTIONS
The previous attempt drifted: [class: wrong-thing | slop | broken | forgot | fake-done].
What was wrong: [...]. The fence it missed: [...]. Hard fences now: [tightened ones].

CONTEXT
[Spec excerpt + data shapes + memory pointers — same as feature prompt.]

TASK
[Re-issued task from the spec, verbatim if possible.]
Acceptance check: [same one — never lower the bar to get to done].

OUTPUT FORMAT
[Same as feature prompt.]
```

## Ship prompt

```
INSTRUCTIONS
Verify independently before declaring ship-ready. Do not fix anything silently
during verification — report first.

CONTEXT
What ships: [spec + diff range]. Verification list: [tests], [lint], [build],
[manual walkthrough items].

TASK
Run the verification list exactly; capture each output. Then draft the PR
description: ## Why (from the spec goal), ## What, ## Evidence (the captured
outputs), ## Risk.

OUTPUT FORMAT
1. Verification table: check — command — PASS/FAIL — paste.
2. The PR description draft.
3. If any check fails: stop, no ship, describe the failure.
```
