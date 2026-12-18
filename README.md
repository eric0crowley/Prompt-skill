# Agent Operating Framework (in development)

A portable operating doctrine and workflow library for people working with AI
agents. This repository began as a Drive-based skill library; the framework is
under active development, not a production-ready orchestration runtime.

## Quick start

1. Read [ARCHITECTURE.md](ARCHITECTURE.md) for trust, instruction precedence,
   memory, capability and approval boundaries.
2. For prompt design, read
   [the prompt engineering skill](prompt-engineering-for-vibecoders/SKILL.md)
   and only the referenced playbooks needed for your task.
3. For a requested deep final review, use [final-audit.md](final-audit.md).
4. On Arena specifically, see [its adapter guidance](arena-agent-mode/SKILL.md).
   Drive and its connector are not prerequisites for portable use.
5. Run `python -m unittest discover -s tests -v` and `python tools/validate.py`.
   The latter intentionally reports known legacy compatibility failures; see
   [KNOWN_ISSUES.md](KNOWN_ISSUES.md). It is not a complete standards validator.

[START-HERE.md](START-HERE.md) and `STATE.md` are preserved legacy Drive-era
operational records, not universal platform requirements. XP-REPORT was
intentionally excluded from this repository by the owner; do not recreate or
publish it without authorization. The existing repository also contains project
artifacts and operational records, not only reusable framework assets. Their
public-release suitability has not been established. Review before redistribution.

Roadmap and continuation: [AUTONOMOUS_DEVELOPMENT_STATE.md](AUTONOMOUS_DEVELOPMENT_STATE.md).
