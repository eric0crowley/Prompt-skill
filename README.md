# Agent Operating Framework (in development)

A portable operating doctrine and workflow library for people working with AI
agents. This repository began as a Drive-based skill library; the framework is
under active development, not a production-ready orchestration runtime.

## Browse the repository

Use the [categorized catalog](catalog/README.md) to find skills, collections,
tools, documentation and preserved materials. This navigation is non-breaking:
skills, documentation and Drive snapshots have been grouped by purpose.

```text
skills/        reusable skills by topic
collections/   large skill collections and their licenses
catalog/       navigation and path migration guide
docs/          guides, architecture, decisions and security
archives/      original Drive snapshots, legacy records and migration evidence
tools/         utilities
tests/         automated checks
```

## Quick start

1. Read [ARCHITECTURE.md](docs/architecture/ARCHITECTURE.md) for trust, instruction precedence,
   memory, capability and approval boundaries.
2. For prompt design, read
   [the prompt engineering skill](skills/prompt-engineering/prompt-engineering-for-vibecoders/SKILL.md)
   and only the referenced playbooks needed for your task.
3. For a requested deep final review, use [final-audit.md](docs/guides/final-audit.md).
4. On Arena specifically, see [its adapter guidance](skills/platforms/arena-agent-mode/SKILL.md).
   Drive and its connector are not prerequisites for portable use.
5. Create a virtual environment, run `pip install -r requirements.txt`, then run
   `python -m unittest discover -s tests -v` and `python tools/validate.py`.
   `python tools/secret_scan.py` performs a limited tracked-content scan. Neither
   check is a complete standards or security audit.

[START-HERE.md](archives/legacy/START-HERE.md) and [STATE.md](archives/legacy/STATE.md) are preserved legacy Drive-era
operational records, not universal platform requirements. XP-REPORT was
intentionally excluded from this repository by the owner; do not recreate or
publish it without authorization. The existing repository also contains project
artifacts and operational records, not only reusable framework assets. Their
public-release suitability has not been established. Review before redistribution.

Roadmap and continuation: [AUTONOMOUS_DEVELOPMENT_STATE.md](docs/development/AUTONOMOUS_DEVELOPMENT_STATE.md).
See [EVALUATION.md](docs/evaluation/EVALUATION.md) for the scope of existing tests and the
not-yet-run agent evaluation protocol.

## Skill library

- [Godot game-development skill](skills/game-development/godot-game-development/SKILL.md): version-aware
  scene workflows, plugin selection and safe MCP integration.

- [Sculta 3D modeling skill](skills/3d-and-assets/sculta/SKILL.md): bounded headless geometry,
  export checks and cautious MCP integration.
- [Game-scene prototyping skill](skills/game-development/game-scene-prototyping/SKILL.md): playable
  slices, practice lenses and evidence-based interaction checks. The original
  [1,000 REALM briefs](collections/realm/realm-skills/README.md) and
  [usage guide](skills/game-development/game-scene-prototyping/REALM-USAGE.md) are included.
- [Walzer music skill](skills/creative-tools/walzer/SKILL.md): music-as-code workflow, audio
  verification and sample licensing boundaries.
- [Obscura browser skill](skills/platforms/obscura/SKILL.md): cautious headless browsing,
  evidence boundaries, security and Chromium fallback.
- [OpenUI integration skill](skills/platforms/openui/SKILL.md): portable guidance for
  interactive AI interfaces, with an attributed link to the upstream skill.
- [Prompt engineering skill](skills/prompt-engineering/prompt-engineering-for-vibecoders/SKILL.md):
  Grill → Spec → Prompt → Verify → Record, with
  [playbooks](skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/grill-for-intent.md),
  [templates](skills/prompt-engineering/prompt-engineering-for-vibecoders/templates/prompt-blocks.md), and
  a [Persian guide](skills/prompt-engineering/prompt-engineering-for-vibecoders/README-fa.md).
- [Multi-Agent Studio](skills/agent-workflows/multi-agent-studio/SKILL.md): experimental coordination
  protocol, optional [Agent HQ](skills/agent-workflows/multi-agent-studio/agent-hq/WORKSPACE.md) and
  local Git preflight; no cross-session runtime or Drive transport is provided.
- [Optional Persian bootstrap](docs/guides/BOOTSTRAP.md): adapt to your instructions and
  environment; it cannot grant permissions or guarantee agent compliance.
- [General operating procedure](docs/guides/SKILL-operating-procedure.md) and
  [checklists](docs/guides/checklists.md) complement the task-specific skill.

Legacy flat playbook and template paths point to the canonical nested files.
Actual auto-discovery depends on the agent platform and has not been verified.

## Experimental local task store

This is a cooperating-process coordination experiment, **not** an agent runtime
or authorization boundary. It stores caller-supplied names and evidence without
verifying them. Use a local filesystem supported by SQLite; do not put secrets or
private data in arguments, task records or evidence. Each command is a separate
process; data remains in the database between invocations.

```sh
python -m tools.task_cli --db tasks.db init
python -m tools.task_cli --db tasks.db create draft 'Prepare draft'
python -m tools.task_cli --db tasks.db create review 'Review draft' --depends draft
python -m tools.task_cli --db tasks.db claim draft worker-a
# Use the returned generation (1 for this new task), not an assumed value:
python -m tools.task_cli --db tasks.db submit draft worker-a 1 'local test output'
python -m tools.task_cli --db tasks.db review draft reviewer-b
python -m tools.task_cli --db tasks.db claim review worker-b
python -m tools.task_cli --db tasks.db get review
python -m tools.task_cli --db tasks.db history draft
```

A distinct label is required for review but is not proof of a separate human or
agent. Claims require explicit release on abandonment; there are no leases.
Local event records are transactional but are not tamper-proof, do not include
pre-migration history and are not a substitute for an audited identity system.

For a rejected submission, `reject TASK REVIEWER REASON` returns it to pending;
`submissions TASK` lists preserved evidence from every attempt. Both commands
use the same `python -m tools.task_cli --db tasks.db` prefix. Evidence and
rejection reasons are stored as plaintext: never use secrets or private data.

Optional bounded archive privacy screening: `python -m tools.archive_scan`.
It scans selected first-level UTF-8 text members without extraction and prints
aggregate counts only. It skips nested archives, binary/non-UTF-8 entries,
large entries and Git history; a zero-match result is **not** a privacy audit.
Review skip counts and use an authorized deeper process before release.
