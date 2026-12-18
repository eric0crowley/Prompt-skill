# Known issues

- Public repository already includes project-specific artifacts and operational
  records. Their suitability for public distribution is unverified. Removing
  files would not erase Git history; do not claim remediation. Owner decision
  required before destructive history or sharing changes.
- `SKILL.md` and `arena-agent-mode/SKILL.md` have skill names different from
  parent directory names. Resolving this requires a compatibility migration.
- START-HERE and historical messages prescribe Drive and XP-REPORT, while this
  Git copy excludes XP-REPORT and must work without Drive. README and
  ARCHITECTURE identify them as legacy; full migration still needed.
- Prompt skill requires user confirmation even for “just build it”, conflicting
  with delegated autonomy in other guidance. Resolve contextually by authority
  and risk; a reviewed migration remains needed.
- `tools/validate.py` only checks simple scalar metadata for three known skills
  and selected backtick root-relative references in root Markdown. It does not
  parse YAML, validate all references, examine archives for secrets, or validate
  runtime behavior. It may reject legitimate multiline YAML descriptions.
- Drive optimistic version checks described in legacy material are not atomic
  compare-and-swap; do not depend on them to protect concurrent writes.
- Reference policy tests exercise a model with caller-supplied trust and approval
  flags; they do not validate real trust, authorization or agent behavior.
- No multi-agent runtime, actual parallel agent execution, workflow evaluation,
  independent reviewer, platform adapter tests, security audit or CI yet.
