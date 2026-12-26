# Conflicts and recovery

- **Overlapping edits:** stop competing writes; preserve both working states and
  notify the authorized coordinator. Establish ownership and intended semantics
  before reconciling; never silently overwrite.
- **Stale baseline:** compare immutable head/base revisions and the full diff.
  Agree whether a safe update is allowed under host constraints; do not assume
  a rebase, reset, force-push or merge is authorized.
- **Contract mismatch:** record both versions and affected consumers. Agree on
  a compatible change, tests and migration plan before integration.
- **Lost worker or crash:** inspect actual durable records and Git status; do
  not assume a timed-out operation failed. Retain evidence and reassign only
  using the agreed ownership mechanism, fencing stale workers if supported.
- **No atomic coordination:** serialize through an authorized coordinator or
  pause the conflicting work. Reading a version and writing later is not CAS.
