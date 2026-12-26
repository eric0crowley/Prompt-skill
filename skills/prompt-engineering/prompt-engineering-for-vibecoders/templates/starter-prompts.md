# Templates: Starter prompts

Copy, fill the brackets, keep the fences. Each starter is one unit of work ending in a check. Pair with `prompt-blocks.md` for full 4-block versions.

---

### 1. New feature (from a confirmed spec)
```
Using the spec below, implement [feature] end to end. Smallest diff; no new
deps; don't touch [areas]. Data shapes: [...]. Acceptance: [test/command] passes
— paste its output. Files touched + self-report at the end.
Spec: [...]
```

### 2. Vertical slice starter
```
Build only slice [N] of the plan: [behavior], wired [UI → service → store].
Not in this prompt: [other slices]. Check: [...]. Smallest diff.
```

### 3. Bug fix
```
Repro first: [steps]. Expected [...], actual [...]. Trace to the first place the
system goes wrong, state the root cause in one line, patch THERE, add regression
test [name]. Paste repro output before and after.
```

### 4. Explain before touching
```
Read-only. Explain how [X] works and why it was built this way, in ≤10 lines,
citing file:line. Then list the risks of changing it. Do not edit anything.
```

### 5. Refactor under leash
```
Behavior-preserving refactor of [X] to [Y]. The check [test] must pass unchanged
before and after — paste both. No feature changes, no drive-by fixes, no new
abstractions beyond [named ones].
```

### 6. Review for blockers
```
Review diff [base...head] for blocking bugs only (breaks behavior, corrupts
data, violates [ADR]). Each finding: severity, file:line, failure scenario,
minimal fix. No style comments. If clean: "no blocking findings".
```

### 7. Drift repair (re-anchor)
```
Stop. The last attempt violated the spec: [what]. Revert that part. Restate the
goal and done-check in two lines, then redo ONLY [task] from the spec — not from
your previous output. Acceptance: [same check, unchanged].
```

### 8. Verification / ship
```
Verify, don't fix: run [tests], [lint], [build], [walkthrough items]. Output a
table check—command—PASS/FAIL—paste. Then draft the PR: ## Why / ## What /
## Evidence / ## Risk. If anything fails: stop and report, no edits.
```

### 9. Overnight / autonomous run
```
Work through this queue one item at a time, verifying each before the next:
1) [...], 2) [...], 3) [...]. For each: smallest diff + its check. If an item
fails twice, skip it and log why. Final report: per-item status with evidence.
```

### 10. Memory upkeep (end of session)
```
Update memory/: new glossary terms used this session (one-line definitions),
one ADR for each decision made (status/context/decision/consequences), and a
log.md entry: done + evidence links + open threads. Keep it terse.
```
