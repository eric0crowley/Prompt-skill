# Reorganization plan

The owner approved categorization without deleting content and rejected a
`project-records` folder. Several physical moves are complete as listed below;
others remain. Old external paths may no longer resolve and external skill
platform discovery has not been verified.

## Proposed physical destinations

| Current location | Proposed category | Migration concern |
| --- | --- | --- |
| `arena-agent-mode/` | `skills/platforms/arena-agent-mode/` | Moved; external discovery not verified |
| `multi-agent-studio/` | `skills/agent-workflows/multi-agent-studio/` | Moved; tests and local documentation updated |
| `prompt-engineering-for-vibecoders/` | `skills/prompt-engineering/prompt-engineering-for-vibecoders/` | Moved; validator and active links updated; external consumers must update |
| Godot skill | `skills/game-development/godot-game-development/` | Moved; LFS archive remains at its original path |
| `game-scene-prototyping/` | `skills/game-development/game-scene-prototyping/` | Moved; links and tests updated |
| `game-scene-prototyping/realm-skills/` and original ZIP | `collections/realm/` | Moved; all 1,002 archive entries tested against extracted bytes |
| Sculta skill | `skills/3d-and-assets/sculta/` | Moved; archive remains at its original path |
| `trellis-game-assets/` | `skills/3d-and-assets/trellis-game-assets/` | Moved; original archive integrity checks retained |
| Walzer skill | `skills/creative-tools/walzer/` | Moved; LFS archive remains at its original path |
| `pixelorama/` | `skills/creative-tools/` | LFS and workflow references |
| Obscura skill | `skills/platforms/obscura/` | Moved; LFS archive remains at its original path |
| `openui/` | `skills/platforms/openui/` | Moved; external discovery not verified |
| `farhanglex-farhanggrammar-release-maintenance/` | `skills/language-and-writing/farhanglex-farhanggrammar-release-maintenance/` | Moved; external discovery not verified |
| `drive-root-snapshots/` | `archives/drive-snapshots/root/` | Moved; original snapshot bytes checked by SHA-256 tests |
| Prompt and Arena Drive snapshots | `archives/drive-snapshots/` | Moved; original snapshot bytes checked by SHA-256 tests |
| `DRIVE-MIGRATION-STATUS.md` | `archives/migration/` | Moved without changing its content |
| `DRIVE-LFS-RESTORE-INVENTORY.csv` | `archives/migration/` | Still at root; consumed by restore workflow and tests |
| Root documentation | `docs/` by subject | Research and historical audits moved; other documents retain existing required paths |

The archive-only directories `anatomy-browser/`, `cc0-asset-inventory/`,
`humanoit/`, `mazat/` and `rigmatik/` need a path-by-path mapping before any
move, as do `Resana/`, `Rage of Fight r157 Audit/` and
`FVED308-Faradars-Videos/`. They remain in place; no `project-records` folder
is planned. Do not move LFS objects without updating `.gitattributes`, the
restore inventory and every relevant workflow and verifying a fresh restore.

Before each physical migration, inventory tracked and untracked files separately,
map all affected references and external compatibility paths, preserve all bytes,
update tests and run the full suite and relevant restore checks. Historical
records should not be silently rewritten to suggest they used new paths. Git
history and Drive are not changed by the catalog stage. Full Drive reconciliation
remains incomplete. LimboAI was backed up and independently retrieved from
GitHub with matching size, Drive MD5 and SHA-256. XP material remains excluded
pending separate review and authorization.
