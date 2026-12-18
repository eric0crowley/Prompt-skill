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

## Follow-up comparative review — 2026-12-18 (primary sources)

Sources accessed 2026-12-18. Revision dates below refer to cited repository
commits; vendor documentation describes its product and is not independent
verification. No vendor runtime was installed or benchmarked in this session.

1. **Skills reference implementation**, revision 2026-11-04:
   [validator](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/validator.py),
   [README](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/README.md).
   Primary reference lists six permitted metadata fields and checks name and
   directory consistency; README explicitly describes the reference library as
   demonstration-only. Implication: check unexpected fields, but do not market
   either this project's subset or the reference example as production-certified.
   The reference accepts normalized Unicode names whereas this project's current
   initial regex was ASCII-only; the follow-up added Unicode normalization and
   regression tests. Full compatibility is still unverified.
2. **MCP authorization security**, version 2026-07-28, repository revision
   2026-12-17: [security considerations](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/22b2c1a040990fbc07743a758002a72a278d3c33/docs/specification/2026-07-28/basic/authorization/security-considerations.mdx).
   Primary standard specifies audience validation and client resource parameters,
   secure token storage, and PKCE in its authorization profile. Implication: an
   eventual MCP adapter must implement and test the relevant version's controls;
   the current repository has no MCP implementation or compliance test.
3. **OWASP LLM01:2025**, repository revision 2026-08-05:
   [Prompt Injection](https://github.com/OWASP/www-project-top-10-for-large-language-model-applications/blob/99f4395589bdbd120ae961f9cd179e79d7f9b27f/2_0_vulns/LLM01_PromptInjection.md).
   Expert security guidance, not an experimental evaluation of this project.
   Describes indirect injection through external files/data and recommends least
   privilege, segregation, approval and adversarial testing; it says no foolproof
   prevention is established. Implication: instructions and model flags alone
   are not a security boundary; require real permission enforcement and tests.
4. **OpenAI Agents SDK**, revision 2026-12-18:
   [README](https://github.com/openai/openai-agents-python/blob/bc66eb31a815c818e1b5c22a712114dfd0e725a2/README.md).
   Primary vendor source describes agents, tool/handoff delegation, sessions,
   guardrails, approvals and tracing. Implication: map runtime capabilities at
   an adapter boundary, rather than duplicate or assume those capabilities.
   Claimed behavior not independently tested here.
5. **LangGraph**, revision 2026-12-18:
   [README](https://github.com/langchain-ai/langgraph/blob/452cf7cd7941c826eac700af27374650198dca13/README.md).
   Vendor source describes durable execution, interrupts and stateful workflows.
   Contrast: this project's local SQLite primitives have no graph runtime,
   autonomous resume or human-interrupt integration. Vendor claims unverified.
6. **Microsoft AutoGen**, revision 2026-11-12:
   [README](https://github.com/microsoft/autogen/blob/8390985108cb1e3881f5f7297765758d8ad2540c/README.md).
   Maintainer warns that AutoGen is archived and directs new users to its
   successor. Implication: lifecycle and maintenance must be evaluated before
   adopting an orchestration dependency. No successor compatibility verified.

Research limits: GitHub-hosted primary material only due outbound restrictions;
no thesis-scale literature survey, platform testing or comparative benchmark has
been performed. Further evaluation remains in the persistent backlog.

## Evaluation source — 2026-12-18

- **SWE-bench**, primary benchmark implementation, revision 2026-09-02:
  [README](https://github.com/princeton-nlp/SWE-bench/blob/02e7a74ffd0b707aab73d203fe87bdc7c76afc8e/README.md).
  Describes evaluation on real GitHub issues via generated patches and a
  Docker-based reproducible harness. The associated original SWE-bench work is
  listed as ICLR 2024. This source informs the need for task-level, executable
  outcomes, but is not evidence that our framework improves SWE-bench results.
  The benchmark has not been downloaded, executed or independently reproduced.
