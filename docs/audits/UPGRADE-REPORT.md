# PSS-UPGRADE-2026-01 — bounded increment

Baseline `d2067ba6c6f11fd328ef6ed719748b437140cea5`; prior baseline CI runs
50632329855 and 50632325624 succeeded. Initial audit `0da1957`. Code increments
`febd7e2` (preflight) and `e47cdfb` (quality claim model). The final commit and
CI must be read from Git/PR, not inferred from this document.

Changes: `UPGRADE-AUDIT.md`; `tools/studio_preflight.py` and tests; new
`tools/quality_gate.py` and tests; `OPERATING-CONTRACT.md`, `START-HERE.md`,
`PUBLICATION-PRIVACY.md`, checkpoint, changelog, decisions and known issues.
Local test suite after code changes: 101 tests passed; scoped validator zero
issues; limited secret scan zero candidates with 29 archives and 10 binaries
skipped. These checks are unit/local-process checks, not real agent or independent
QA. No platform integration, interaction/hit tests, mirror writes, actual release,
identity/approval authentication or privacy-complete audit was conducted.

Decision: keep HQ v1 and SQLite schemas and history; legacy status labels do not
establish QA/owner/release state. Exact local branch and object checks are
optional; clients must supply expected values. No deployment or Drive migration
is implemented. Legacy Drive bootstrap and XP mandates were marked historical;
other entry points may still conflict. Existing Git/Drive paths are preserved.

Priority backlog: P0 privacy and history review with owner decisions; P1 complete
scenario matrix including injection, stale writes, reset, wrong branch, human
approval, acknowledgment and no-Drive cases; canonical manifest, handoff, QA,
integration and recovery templates; enforce and test cross-document consistency,
including nested skills and platform adapters. P1 independent QA of exact final
SHA, with evidence; P2 live platform and real-agent exercises where authorized,
interaction/hit-testing and mirror implementation only with safe atomicity.
The current consistency gate accepts caller assertions; it is not a security gate.
No merge, release or Drive write is authorized or performed. A protective stash
remains; do not drop it. CI status for this increment must be checked separately.
