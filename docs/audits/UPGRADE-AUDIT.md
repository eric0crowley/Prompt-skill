# PSS-UPGRADE-2026-01 — initial audit

Baseline: `d2067ba6c6f11fd328ef6ed719748b437140cea5` on
`arena/32ac48e4-prompt-skill`, recovered by fast-forward after preserving the
restored untracked workspace in a stash. Recovery did not discard its contents.
Baseline: 95 unit tests pass, scoped validator reports zero issues, limited
secret scan reports zero candidates (29 archives' names and 10 binaries skipped).
Prior CI for this SHA: Actions 50632329855 and 50632325624 succeeded.

1. **Architecture:** portable doctrine + prompt skill + Multi-Agent Studio +
   optional Agent HQ, with local Git, SQLite and JSON prototypes. Git/Drive
   authority must be selected per project; external sources are untrusted data.
2. **Working within limits:** skill metadata/link subset validation, local Git
   preflight, local task/checkpoint coordination, local immutable-style message
   staging, paired-result reporting, scoped heuristic scanners and CI.
3. **Experimental:** no authenticated agent runtime, trusted remote coordinator,
   live Drive sync, independent real-agent review or evidence authentication.
4. **Conflicts/duplication:** `START-HERE.md` prescribes Drive and XP reporting
   despite README's portable/XP exclusions; `BOOTSTRAP.md` prescribes a single
   state and end-of-turn behavior while authority and available time vary;
   prompt skill always asks for spec confirmation. Studio/HQ use a shorter task
   vocabulary, and `verified` in local SQLite means a label, not QA acceptance.
5. **Missing workflows:** explicit engineering/QA/owner/release distinction,
   risk-based evidence, runtime hit testing, portable mirror conflict protocol,
   detailed recovery and acknowledgment contracts.
6. **References:** current automated link check covers five root documents and
   Studio docs' ordinary inline links; historical Drive IDs and paths cannot be
   assumed current. Legacy root skill/playbook pointers remain compatibility
   concerns; do not remove historical files or recreate XP reports.
7. **Testing gaps:** no actual agent compliance, platform adapter, shared Drive
   writes, interaction/device or independent security testing. Preflight does
   not check an expected task branch or task SHA.
8. **Security/privacy:** public project artifacts, archive/binary contents and
   historical Git objects are not fully audited; public mirroring may leak
   private data. Local evidence/reviewer strings are unauthenticated; stashes
   and Drive content must not be deleted or overwritten without permission.
9. **Design:** retain existing layers and canonical tools; add a bounded common
   operating/evidence contract, compatibility mappings, a read-only task-aware
   preflight, and a mirror protocol that never treats non-atomic checks as locks.
10. **Priorities:** P0 preserve work and correct authority; P1 exact branch/SHA
    gates and distinct QA states; P1 safe mirror manifest/protocol; P2 fixtures,
    validation coverage, platform-specific verification and privacy decisions.

This audit is scoped to relevant framework assets, not a full audit of every
historical project binary or Git object. Findings to verify, not a guarantee of
completeness. Implementation is a bounded increment; see `UPGRADE-REPORT.md` for
what is actually implemented and the remaining backlog.
