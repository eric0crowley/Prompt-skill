# Reorganization and path migration

The owner approved categorization without deleting content and rejected a
`project-records` folder. Tracked content has been physically categorized as
listed below. Old external paths may no longer resolve and external skill
platform discovery has not been verified.

## Physical destinations

| Former location | Current category | Verification / limitation |
| --- | --- | --- |
| `arena-agent-mode/` | `skills/platforms/arena-agent-mode/` | Moved; external discovery not verified |
| `multi-agent-studio/` | `skills/agent-workflows/multi-agent-studio/` | Moved; tests and local documentation updated |
| `prompt-engineering-for-vibecoders/` | `skills/prompt-engineering/prompt-engineering-for-vibecoders/` | Moved; validator and active links updated; external consumers must update |
| Godot skill | `skills/game-development/godot-game-development/` | Skill and LFS archive moved; full restore run 52003325838 passed |
| `game-scene-prototyping/` | `skills/game-development/game-scene-prototyping/` | Moved; links and tests updated |
| `game-scene-prototyping/realm-skills/` and original ZIP | `collections/realm/` | Moved; all 1,002 archive entries tested against extracted bytes |
| Sculta skill | `skills/3d-and-assets/sculta/` | Skill and archive moved |
| `trellis-game-assets/` | `skills/3d-and-assets/trellis-game-assets/` | Moved; original archive integrity checks retained |
| Walzer skill | `skills/creative-tools/walzer/` | Skill and LFS archive moved; full restore run 52003325838 passed |
| `pixelorama/` | `archives/drive-snapshots/packages/pixelorama/` | LFS path moved; full restore run 52003325838 passed |
| Obscura skill | `skills/platforms/obscura/` | Skill and LFS archive moved; full restore run 52003325838 passed |
| `openui/` | `skills/platforms/openui/` | Moved; external discovery not verified |
| `farhanglex-farhanggrammar-release-maintenance/` | `skills/language-and-writing/farhanglex-farhanggrammar-release-maintenance/` | Moved; external discovery not verified |
| `drive-root-snapshots/` | `archives/drive-snapshots/root/` | Moved; original snapshot bytes checked by SHA-256 tests |
| Prompt and Arena Drive snapshots | `archives/drive-snapshots/` | Moved; original snapshot bytes checked by SHA-256 tests |
| `DRIVE-MIGRATION-STATUS.md` | `archives/migration/` | Moved; historical checkpoints retained with current status added |
| `DRIVE-LFS-RESTORE-INVENTORY.csv` | `archives/migration/` | Moved; restore workflow and tests updated |
| Root documentation | `docs/` by subject; legacy records in `archives/legacy/` | Moved; active links and validator updated |

The original package directories have moved to `archives/drive-snapshots/packages/`.
LFS attributes, the 54-row inventory and workflow paths were updated; all 54
new pointers were compared byte-for-byte with their previous versions. Fresh
full restore run 52003325838 verified all 54 files at the relocated package paths;
run 52003637567 also passed after moving the inventory. Legacy transfer/partial
restore workflows are now manual to prevent accidental
bulk transfers on push.
The original `Resana/`, `Rage of Fight r157 Audit/`, `FVED308-Faradars-Videos/`
and older skill versions have moved under `archives/drive-snapshots/` without
changing their bytes. No `project-records` folder is planned.

Before each physical migration, inventory tracked and untracked files separately,
map all affected references and external compatibility paths, preserve all bytes,
update tests and run the full suite and relevant restore checks. Historical
records should not be silently rewritten to suggest they used new paths. Git
history and Drive are not changed by the catalog stage. Full Drive reconciliation
remains incomplete. LimboAI was backed up and independently retrieved from
GitHub with matching size, Drive MD5 and SHA-256. XP material remains excluded
pending separate review and authorization.
