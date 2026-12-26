# Known issues

- Public repository already includes project-specific artifacts and operational
  records. Their suitability for public distribution is unverified. Removing
  files would not erase Git history; do not claim remediation. Owner decision
  required before destructive history or sharing changes.
- The project skill moved from the Git root, and the Arena skill name changed;
  external consumers using legacy Git paths or names must migrate. Drive was
  not updated. Real platform discovery has not been tested.
- START-HERE and historical messages prescribe Drive and XP-REPORT, while this
  Git copy excludes XP-REPORT and must work without Drive. README and
  ARCHITECTURE identify them as legacy; full migration still needed.
- Prompt skill requires user confirmation even for “just build it”, conflicting
  with delegated autonomy in other guidance. Resolve contextually by authority
  and risk; a reviewed migration remains needed.
- Validator uses PyYAML for selected skill fields, required documents and
  selected root references and inline links in five active docs, but is not a complete specification or security
  validator; references in many historical documents are not checked.
- Drive optimistic version checks described in legacy material are not atomic
  compare-and-swap; do not depend on them to protect concurrent writes.
- Reference policy tests exercise a model with caller-supplied trust and approval
  flags; they do not validate real trust, authorization or agent behavior.
- No multi-agent runtime, actual parallel agent execution, workflow evaluation,
  independent reviewer, platform adapter tests, security audit or CI yet.
- The SQLite checkpoint prototype only protects writers using its transactional
  API on a filesystem supporting SQLite locks. It is not integrated with Drive,
  Git, STATE.md or XP-REPORT, and has not been evaluated on network filesystems.
- Heuristic secret scanning cannot establish public-release safety: archive
  contents, binary contents, private identifiers and historical Git objects
  were not inspected. Existing public exposure requires a separate review.
- CI workflow is present, but after the branch push GitHub listed zero runs;
  querying Actions permissions returned 403, so its remote execution and the
  cause of missing runs are unverified.
- Local task store reviewer/owner identities and evidence are caller-provided;
  they are not authenticated or verified. Local API events are transactional
  but are mutable via direct SQL and do not cover pre-migration history. No
  leases, deployment, tool execution or remote/Drive adapter exists. SQLite writes can
  bypass the API entirely; only trusted cooperating local processes are modeled.
- Capability registry records are in-memory caller-supplied assertions, not live
  probes or verified evidence, and are not wired to any permission gateway.
- Optional archive scan inspects bounded first-level UTF-8 text only, skips
  nested archives, binary and unreadable members, and does not inspect Git
  history or identify all personal information. Do not treat zero candidates
  as approval for a public release.

## PSS upgrade checkpoint (supersedes stale status above)
START-HERE now marks Drive and XP guidance as historical, but other legacy
entry points require a complete compatibility audit. CI existed for the prior
baseline; current increment's CI must be checked separately. No live agent,
Drive mirror, authenticated identity, independently conducted QA, or distributed
lock was tested. Privacy review and comprehensive scenario suite remain open.

- The OpenUI integration entry links the upstream skill rather than redistributing
  it; upstream license and automated security assessment were not established.
  Live model interaction and platform-specific skill discovery remain unverified.

- Obscura 0.2.9 results relayed by the user were not independently reproduced
  here; browser feature support, MCP/CDP behavior and benchmarks vary by build.

- Walzer tests and the sample WAV described by another agent have not been
  independently reproduced or heard here; behavior and sample terms can vary.

- REALM practice source was sampled, not fully downloaded or reviewed; package
  contents, redistribution permissions and actual game outcomes remain unverified.

- REALM public page is now read across 35 chunks; the manual index is not a
  machine-verified copy or a detailed individual audit. Package still absent.

- Sculta 0.5.1 smoke is narrow and self-inspected; visual and independent mesh
  checks, native/MCP/STEP and security testing remain open.

- REALM ZIP is present in Drive but unavailable as a local file through the
  exposed connector; counts, license and individual contents still require
  archive inspection before integration or redistribution.

- Update to earlier REALM notes: the archive has now been inspected
  structurally and the bundled license read. Scenario prose, game execution,
  linked media and cross-platform integration remain independently unverified.

- REALM originals are now included; platform-specific agent discovery, game
  execution and per-scenario semantic validation remain untested.

- Drive migration is not complete or deletion-ready: large files exceed the
  connector limit, a private key needs secure backup, and changed documents
  need reconciliation. See `archives/migration/DRIVE-MIGRATION-STATUS.md`.
