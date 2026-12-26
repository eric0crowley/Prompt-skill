# Decisions

## D-001 — Preserve existing assets and record compatibility gaps
2026-12-18. Retain project skills and archive contents; correct demonstrably
broken references to match the actual Git checkout. Do not rename skill paths
without a migration plan. Rationale: existing references and project memories
may be in use; the open skill specification requires matching directory names.

## D-002 — Git development state is separate from shared Drive
2026-12-18. Branch-local checkpoint records this mission. No shared Drive writes
or XP-REPORT publication. Rationale: explicit scope and safe shared-state rules;
archive-before-write and a non-atomic version check do not prevent races.

## D-003 — Honest, incremental validation
2026-12-18. Ship a dependency-free narrow baseline with explicit limitations;
do not label it a full YAML/spec/security validator. Preserve failing findings
rather than weakening checks to produce green output.

## D-PSS-01 — Conservative compatibility
Keep HQ/SQLite labels and historical assets intact; detailed lifecycle and QA
claims are separate and do not confer identity or authority. Git-only operation
is valid; Drive mirror requires explicit authorization and safe concurrency.
