# Local-only quick start (no Drive writes)

Run from the repository root, choosing a **new** path under a trusted local
filesystem. `init` will refuse an existing destination and creates only
`messages/` and a README; it is not the Drive workspace initializer.

```sh
python -m tools.agent_hq init ./demo-agent-hq
python -m tools.agent_hq stage ./demo-agent-hq skills/agent-workflows/multi-agent-studio/agent-hq/examples/engineering.json
python -m tools.agent_hq stage ./demo-agent-hq skills/agent-workflows/multi-agent-studio/agent-hq/examples/qa-response.json
python -m tools.agent_hq overview ./demo-agent-hq
```

The examples use invented IDs and a fake SHA and state that no actual review or
tests occurred. The second message points to the first; each stage command is
independent. `read WORKSPACE MESSAGE_UUID` shows a stored record. Create your
own distinct UUIDs and complete schema fields for a real project; do not use
example IDs as real credentials, Drive IDs or proof of work. The command prints
**not synchronized** because it never uploads or acknowledges anything.

The local stage uses a complete temporary file and same-directory hard-link to
publish a unique message filename without overwriting an existing name on
supported local filesystems. Unsupported hard links fail; interruption can leave
`.pending-*` files. This is not a portable distributed lock, not tamper-proof,
not a sandbox against hostile concurrent filesystem changes and not a
crash-durability guarantee (directory sync is not established). Do not run it
on Drive mounts or untrusted shared filesystems as if these guarantees applied.

The overview enumerates only local JSON files, reports observed owners/statuses,
pending files and dangling references, and flags multiple observed owner labels
for coordinator review. It does not select a current owner, prove a conflict,
read Drive, authenticate actors or produce an atomic consistent snapshot.
Past legitimate reassignment can also trigger the conservative warning.
