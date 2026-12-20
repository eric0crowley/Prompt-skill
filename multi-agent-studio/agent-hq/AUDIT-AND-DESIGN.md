# Audit and integration design

Base for this change: `7a9a042184daddd839838df5ad5eaa0db024a453`.

| Existing component | Useful | Gap / treatment |
|---|---|---|
| Multi-Agent Studio | Roles, evidence, handoff, Git preflight, trust boundaries | Extend it with an optional shared-workspace adapter, not another mandatory skill. |
| `tools/studio_handoff.py` | Offline code handoff shape | Remains compatible; Agent HQ message envelope supports non-code and references. No automatic equivalence or delivery is inferred. |
| `tools/task_store.py` | Local SQLite claims and fencing for cooperating processes | No remote identity, distributed lock or Drive integration. Do not use a shared Drive file as SQLite coordination. |
| Arena memory protocol | Historical Drive storage guidance | Not authority to overwrite shared records; follow host instructions and explicit access. Drive can be a communication layer when configured, without becoming canonical source of code. |
| Git / GitHub | Source revision and change review | A non-GitHub agent needs an authorized artifact tied to exact commit and independently checked provenance. |

## Design

A project manifest assigns the source of truth per state type: Git may be
canonical for code, while an authorized restricted Drive folder holds immutable
communication records. Templates and local tools serve as a portable staging
format. Drive transport is performed only through tools actually available and
with authorized access; no live Drive adapter or automatic polling is supplied.
Individual messages reduce shared-file overwrites but cannot by themselves grant
exclusive task ownership, prove authorship, guarantee delivery or stop an
authorized writer modifying/deleting them. Human coordinator or separately
verified atomic service arbitrates assignments and sensitive decisions. When
that is unavailable, duplicate work and ownership conflicts remain blocked.
