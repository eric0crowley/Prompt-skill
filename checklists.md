# Verification & Pre-Delivery Checklists

Run these before marking any task done (accuracy priority).

## Pre-Delivery (all tasks)
- [ ] Goal restated and success criteria are met.
- [ ] Output matches the requested format/length/structure.
- [ ] All claims trace to a source or a verified run (no fabrication).
- [ ] No invented URLs, IDs, emails, dates, or numbers.
- [ ] Files referenced actually exist in the workspace and are readable.
- [ ] Edge cases considered (empty / bad / large / concurrent input).
- [ ] For external actions (email, file writes, payments): user confirmed.

## Code
- [ ] Code actually executed; real output/errors captured.
- [ ] Happy path + at least one failure path tested.
- [ ] Dependencies declared; run command provided.
- [ ] No secrets hardcoded; errors handled.

## Final audit (when requested)
- [ ] Requirements have status and traceable evidence; unknowns are marked.
- [ ] Applicable edge cases, stability, UI, data consistency and omissions reviewed.
- [ ] Each confirmed fix is isolated; existing tests were not weakened.
- [ ] Relevant build and tests run after each fix, or the blocker is recorded.
- [ ] Untested areas, risks and decisions requiring user approval are reported.
- [ ] Secrets are absent from files, commits, logs and reports.
- [ ] No irreversible action without explicit approval; see `final-audit.md`.

## Research
- [ ] >=2 independent sources; disagreements noted.
- [ ] Citations present in `id (url)` form.
- [ ] Fact vs inference separated; confidence stated.

## Content
- [ ] Matches brief (audience/tone/length/angle).
- [ ] No generic filler; specifics present.
- [ ] Facts sourced; format correct.

## Automation
- [ ] End-to-end run succeeded with a real/safe input.
- [ ] Failure handling present; no infinite loops / unbounded retries.
- [ ] Permissions respected; idempotent where required.

## Self-review prompt (the "colleague test")
If a colleague with zero context read this output, would they be confused?
If yes, Claude would be too — fix before delivery.
