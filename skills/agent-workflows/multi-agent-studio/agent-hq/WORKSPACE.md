# Workspace initialization and coordination

Project-specific template (folder names optional; IDs, not filenames, identify
Drive objects). Set the canonical authority for **each** state type first:

```text
PROJECT-AGENT-HQ/
  00-PROTOCOL/         manifest, roles, schema and access policy
  01-TASK-BOARD/       coordinator-issued assignment/status records or views
  02-MESSAGES/         one finalized JSON file per message ID, replies included
  03-ARTIFACTS/        approved sanitized artifacts / immutable references
  04-DECISIONS/        human/coordinator decision records
  05-HANDOFFS/         optional index, not a second message authority
  06-HISTORY/          retained approved history; no deletion by default
```

The `tools.agent_hq init PATH` command creates a **local staging workspace** with
`messages/` and README only; it does not create this Drive tree. It refuses an
existing destination. Project owners may manually initialize the proposed Drive
tree only after checking scope, effective inherited permissions and access;
select an existing authorized parent. Never make content public by default.

## Coordinator, ownership and concurrency

1. Determine actual agents, access and roles; register each via a new message.
   Registration is an assertion, not proof of identity. Keep the manifest's
   authoritative source for tasks/decisions explicit; do not silently fork state.
2. A single authorized coordinator serializes grants and changes; an external
   verified atomic service or human arbitration is needed when coordinators can
   race. Drive names, UUIDs, timestamps, append-only rules, read-before-write,
   locally held SQLite databases and the current connector's pre-write version
   check are **not** compare-and-swap or distributed locks. Do not accept two
   conflicting owners; preserve both proposals and block execution/escalate.
3. One agent owns each task; reviews require a real independent agent or human
   where required. Record acceptance, progress, blockers and decisions as new
   message files. Lifecycle fields are snapshots, not automatically authoritative
   or mutually exclusive. Review conflicts and unknown/incomplete coverage before
   a coordinator derives a current task view; report snapshot time and gaps.
4. Acknowledgment is a distinct message referencing the original. Publication is
   not acknowledgment, and acknowledgment is not proof of understanding or
   verified work. No automatic read receipts are assumed.
5. Never write the same task board, report or manifest concurrently without a
   separately proven conditional update or authorized single writer. If write
   or coordination is unavailable, keep a local proposal and mark unsynchronized.

An append-only protocol is a policy, not enforcement: anyone with Drive write
access may still edit/delete files. Restrict permissions appropriately and
record audit evidence if the service offers it; do not claim tamper-proof logs.
