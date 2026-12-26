# Threat model — current prototypes (2026-12-18)

Status: initial analysis, not an independent penetration test or security audit.

## Assets and trust boundaries

Assets: project state/history, task ownership and evidence, secret inputs, user
files and external permissions. Actors: an authorized user, an agent, an
independent reviewer (not authenticated by current code), competing workers,
untrusted repository/document/tool authors, and anyone with filesystem access.
Trust boundaries: user/system authority versus retrieved content; process versus
SQLite database; local workspace versus remote Drive; local prototype versus
actual agent runtime. SQLite prototypes assume cooperative local processes on a
filesystem where SQLite locks work; direct database access bypasses every rule.

| Threat / attack | Current mitigation | Residual risk / next action |
|---|---|---|
| Indirect prompt injection in tool output or files | Doctrine marks external content as data; policy model refuses a caller-labeled untrusted request. | Model cannot establish trust and is not wired to a real agent. Exercise real adapters; enforce permissions outside model. [OWASP LLM01](../research/RESEARCH_LEDGER.md#follow-up-comparative-review--2026-12-18-primary-sources). |
| Spoofed owner or reviewer / fabricated evidence | Nonempty evidence and distinct caller-supplied reviewer label in local task store. | Names are unauthenticated; evidence not checked. No independent review can be claimed. Require authenticated identities and evidence verification in a real runtime. |
| Stale worker writes after reassignment | Local claim generation tested against release/reclaim. | Direct SQL bypasses it; no automatic leases, authorization or distributed guarantees. |
| Concurrent lost update | Local SQLite transaction and version check tested with two processes. | Not an atomic Drive ETag test; network filesystems and non-cooperating writers untested. |
| Malicious skill / dependency | Skill validation checks some syntax; dependency version pinned. | No sandbox, signature, content review or provenance enforcement. Pinning alone is not a supply-chain audit. |
| Secret exfiltration or disclosure | Rules prohibit credential storage; limited tracked-text scan. | No real action gateway or complete scan; binary/archive contents and history remain unreviewed. Existing public data needs owner review. |
| Unauthorized destructive action | Written approval requirement. | No general runtime enforcement; policy flags are caller assertions. Do not connect prototype to privileged tools. |
| MCP token misuse | No MCP client exists. | Any future adapter must implement the applicable authorization profile, token audience and PKCE requirements; see [MCP source](../research/RESEARCH_LEDGER.md#follow-up-comparative-review--2026-12-18-primary-sources). |

## Evidence and open testing

Unit and process tests are executable locally but do not constitute adversarial
LLM, penetration, network, production or remote concurrency testing. No live
credentials were used. Security claims require a real adapter, threat-driven
integration tests, access control enforcement and an independent reviewer.
