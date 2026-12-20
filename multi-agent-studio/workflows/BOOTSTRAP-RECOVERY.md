# Bootstrap and recovery

## Bootstrap

1. Agree on project manifest, canonical repository/state, actual tools and
   permissions, data visibility, owner, and host branch constraints.
2. Establish an approved base ref/SHA, task handoff location and a real means
   of serializing assignments. Check whether both sessions can access them.
3. Assign roles and non-overlapping work, contracts, acceptance tests, review
   and integration ownership. If a second session is unavailable, say so.
4. Each actual session independently checks the current state and records its
   base. Do not claim synchronization based only on a copied manifest.

## Recovery

1. Preserve the current working tree and any previous stashes. Read actual Git
   status, remotes and durable handoffs before changing anything.
2. Confirm whether a pending operation completed and whether another owner is
   still active; timeouts are ambiguous. Do not duplicate external writes.
3. Resolve stale or conflicting ownership through the authorized mechanism,
   preserve evidence, recheck contracts and tests, and resume or report blocked.
4. Revalidate approvals before external, destructive or release operations.

## Startup message for each session

Read the manifest and protocol, verify available permissions, base SHA and your
assigned task, report blockers, then work within your authorized branch and
paths. Publish an evidence-bearing handoff through the agreed channel; do not
claim acknowledgment or independent review without observable evidence.
