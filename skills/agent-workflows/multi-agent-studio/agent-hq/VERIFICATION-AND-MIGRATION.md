# Verification, recovery and migration

## Checklist for an actual project

- [ ] Human selects canonical sources, non-public authorized Drive parent,
      permissions, participants and task arbiter; no link-sharing changes are
      implied. Capture project ID and access constraints without secrets.
- [ ] Each real session independently discovers tools and access; unavailable
      communication has a local-only fallback explicitly marked unsynchronized.
- [ ] Confirm one coordinator/atomic ownership mechanism and resolve duplicate
      assignments before execution. Never treat a Drive filename as a lock.
- [ ] Use one new UUID per complete final message, references and actual Drive
      file IDs; read back and compare. Preserve duplicates/conflicts and report
      incomplete pagination or uncertain writes, not just the latest timestamp.
- [ ] Receiving session reads independently and sends a distinct acknowledgment;
      publishing does not establish delivery, real identity or review.
- [ ] Review tests the correct artifact and exact commit with trustworthy
      provenance; record missing checks and distinguish facts/assumptions/opinion.
- [ ] A human inspects unresolved disagreements, stale work, ownership conflicts,
      permissions, evidence and required approvals before accepting completion.
- [ ] A coordinator snapshot of task states is explicitly dated, contains
      coverage/gaps and can be reconstructed from original records. It is not a
      transactionally consistent view unless the chosen service proves it.

## Interrupted write / recovery

Retain the local message and stable UUID. If a pre-generated Drive file ID was
used, query that ID before retrying; reuse the same ID if the connector supports
it. Otherwise list all relevant pages and reconcile any duplicates; absence may
reflect access, listing or visibility limitations, so report unknown as needed.
Never overwrite a possibly newer shared file. The local stage utility may leave
`.pending-*` files if killed before cleanup; treat them as incomplete, do not
publish them as final, and inspect before any authorized cleanup. Neither local
atomic name creation nor a version read establishes distributed Drive semantics.

## Migration

Existing Studio and `tools.studio_handoff` formats remain unchanged. Adopt Agent
HQ only for projects needing async shared-workspace coordination. Choose a shared
communication source separately from the code source, preserve existing IDs and
history, and link older handoffs by approved references. No bulk migration,
Drive upload, copying, deletion or permission changes occur automatically. Do
not mislabel legacy handoffs as acknowledged or independently verified.
