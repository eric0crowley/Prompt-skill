# Research ledger

Accessed 2026-12-18; research is partial. Repository commit dates below are
source revision dates, not necessarily the publication date of each claim.
Internet access in this environment is restricted to GitHub and package hosts.

## Agent Skills format — established specification

- Source: https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx
- Revision: 2026-11-04. Primary specification; authoritative for this format,
  but clients can differ. Requires `SKILL.md`, YAML frontmatter, nonempty `name`
  and `description`; the skill name must match its parent directory. Optional
  folders enable progressive loading. `allowed-tools` is marked experimental.
- Implication: preserve the format, detect existing name/path mismatches and use
  focused checks. Current checker is deliberately a restricted subset, not a
  YAML parser or proof of standards compliance. Do not rename existing skills
  blindly: stable paths and project-specific context may be relied upon.

## MCP — open protocol

- Source: https://github.com/modelcontextprotocol/modelcontextprotocol/tree/22b2c1a040990fbc07743a758002a72a278d3c33
- Revision: 2026-12-17. Primary protocol repository, reliable as a specification
  source; implementation availability is environment dependent. Its repository
  describes a protocol for context exchange, not proof that a client exposes
  every tool or grants access.
- Implication: treat MCP as a possible adapter, never as a blanket assumption
  of runtime capabilities. Detailed protocol/security review remains open.

## Platform implementations — vendor specific

- https://github.com/openai/codex/tree/512c3f277f3e6bc4433afae8fd20cc264f29fc7f — revision 2026-12-18.
- https://github.com/anthropics/claude-code/tree/118e07afbbbcae49230f66349acb1962012b151e — revision 2026-12-18.
- Both are primary project repositories, useful for the respective products,
  not proof of behavior on other platforms. Only repository identity and basic
  scope were verified this pass. Skills, hooks, subagents, version-specific
  capabilities and permission semantics still need primary-source review.

## Unresearched / unverified

Multi-agent orchestration, shared-state synchronization, benchmarking, prompt
injection defenses, recovery and remaining platform adapters require more
primary sources. The design in ARCHITECTURE.md is an initial proposal, not an
industry standard or experimentally validated architecture. No invented results.
