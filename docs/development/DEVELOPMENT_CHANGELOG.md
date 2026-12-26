# Development changelog

## 2026-12-18 — categorized layout verification

- Completed physical categorization of tracked repository content and retained
  untracked local data in place. No `project-records` directory was created.
- Fresh restore run 52003637567 passed with the relocated inventory and all 54
  LFS paths. Verified prior inventory metadata and LFS pointers remain unchanged
  apart from paths. Added root-layout and manual-transfer workflow regression
  tests. External skill discovery and old external URLs remain unverified.

## 2026-12-18 — LFS restore and inventory relocation

- Fresh restore run 52003325838 verified all 54 relocated LFS archives against
  size, Drive MD5 and LFS SHA-256. Moved the inventory unchanged under
  `archives/migration/`, updated the restore workflow and added LFS attribute
  checks. A subsequent restore of the updated workflow is pending.

## 2026-12-18 — root documentation relocation

- Organized root guides, architecture, development records, decisions,
  evaluation, security and research under `docs/`; preserved legacy records in
  `archives/legacy/`. Updated active links and expanded reference scanning to
  relocated documentation. External discovery and old external links are not
  verified.

## 2026-12-18 — remaining Drive snapshot folders

- Moved Resana, Rage of Fight, FVED308 and prior skill versions under the Drive
  snapshots archive without modifying content; existing integrity tests pass.

## 2026-12-18 — LFS archive relocation

- Moved original package directories into `archives/drive-snapshots/packages/`;
  updated 54 LFS attributes, restore inventory and workflows. The 54 staged
  pointers match prior HEAD bytes and have the LFS filter. Legacy transfer jobs
  are manual to avoid accidental reruns; fresh full restore remains pending.

## 2026-12-18 — LimboAI backup and restore verification

- Fetched the official v1.9.0 Godot 4.8 GDExtension ZIP via GitHub Actions,
  checked size, Drive MD5 and CRC, and pushed commit `0b325d1`. Independently
  downloaded the committed file using the GitHub contents API and verified
  size, MD5, SHA-256 and CRC for all 320 entries. Drive was not modified.

## 2026-12-18 — migration status relocation

- Moved the Drive migration status into `archives/migration/` without modifying
  its bytes; updated active navigation. Inventory and LFS paths remain unchanged.

## 2026-12-18 — remaining reorganization constraints

- Recorded remaining archive and documentation migration work. Local Git LFS
  was unavailable and its release download failed; LFS paths and transfer
  workflows were left unchanged rather than claiming unverified recovery.

## 2026-12-18 — research and audit documents

- Moved research and historical audit documents into `docs/` without altering
  their content. The catalog points to their new locations.

## 2026-12-18 — TRELLIS package relocation

- Moved the TRELLIS package into `skills/3d-and-assets/`, updated references and
  retained existing ZIP integrity tests. Package execution remains unverified.

## 2026-12-18 — archive-backed skills

- Categorized the Godot, Sculta, Walzer and Obscura skill documents; preserved
  archive and LFS paths and linked them from the catalog. Updated tests.

## 2026-12-18 — game scene and REALM relocation

- Moved game-scene prototyping into `skills/game-development/` and its original
  REALM archive and extracted collection into `collections/realm/`. Updated
  references and retained the full ZIP-to-extracted-file checks.

## 2026-12-18 — prompt engineering relocation

- Moved prompt engineering into `skills/prompt-engineering/` and updated active
  references and tests. External links and discovery remain unverified.

## 2026-12-18 — agent workflow and Arena relocation

- Moved Arena and Multi-Agent Studio into categorized `skills/` directories;
  updated active references, examples, validator and tests. External discovery
  and old external links have not been verified.

## 2026-12-18 — first skill relocations

- Moved OpenUI and Farhanglex skills into their categorized `skills/` folders;
  updated active references and validator. Old external paths must be updated;
  platform auto-discovery has not been tested. 130 unit tests and the limited
  validator passed.

## 2026-12-18 — skill source snapshot relocation

- Moved Arena and prompt-engineering source snapshots into
  `archives/drive-snapshots/` without changing their bytes. Updated SHA-256
  tests and navigation. 130 unit tests and the limited validator passed.

## 2026-12-18 — root snapshot relocation

- Moved the seven original root Drive snapshot files to
  `archives/drive-snapshots/root/`, with no byte changes. Updated the integrity
  test and catalog; 130 tests and the limited validator passed.

## 2026-12-18 — categorized repository navigation

- Added a categorized catalog, a non-destructive physical reorganization plan,
  and tests for catalog paths and known skills. No existing content was moved or
  deleted; the rejected `project-records` folder was not created.
- Local verification: 130 unit tests passed and the limited validator reported
  zero issues. LFS restore and agent-platform discovery were not rerun.

## 2026-12-18 — initial framework engineering

- Established narrow offline baseline, including four unit tests. Initial run:
  13 findings (two skill-name mismatches, eleven broken root-document paths).
- Corrected broken prompt-skill references while preserving existing files.
  Rerun: two name mismatches remain; four unit tests pass.
- Added introductory architecture, research ledger, decisions and checkpoint;
  no shared Drive writes and no XP-REPORT were performed.

- Added a small reference policy model and five tests; nine tests pass in total.
  It is not a runtime or proof of prompt-injection resistance.

## 2026-12-18 — skill directory migration
- Moved the project skill into a name-matching directory and renamed the Arena
  skill's frontmatter name to match its existing directory; updated Git routing.
  The historical Drive file remains in its original location. Existing external
  consumers of the root Git path or old skill name must update their references.
- Added a repository-wide known-skill mismatch test. `python -m unittest discover
  -s tests -v`: 10 tests passed; `python tools/validate.py`: zero current findings
  under its limited checks. No live platform skill discovery has been tested.

## 2026-12-18 — YAML validation and CI
- Added safe YAML parsing, duplicate-key detection, skill discovery, field
  checks and required-document checks. PyYAML is pinned in requirements.txt.
- Six additional tests cover folded descriptions, malformed/duplicate YAML,
  descriptions, optional types, required files and discovery. Sixteen unit
  tests passed locally; the validator reported zero issues in its limited scope.
- Added a GitHub Actions workflow; remote execution has not yet been verified.

## 2026-12-18 — local transactional checkpoint experiment
- Added `tools/checkpoint_store.py`: local SQLite compare-and-swap update and
  event insertion in one transaction. Tested stale write rejection, two actual
  processes starting at the same revision with conflict/retry, and process death
  before commit followed by recovery. Nineteen unit tests passed locally.
- This is a local prototype, not a Google Drive or XP-REPORT adapter. It does not
  prove correctness on network filesystems or against uncooperative writers.

## 2026-12-18 — bounded process pipeline
- Added a fixed two-process prepare/review demo with queues, input checks,
  timeout and worker cleanup. Four tests cover task handoff, empty content,
  invalid input and timeout. This is not a general scheduler or AI-agent runtime.

## 2026-12-18 — limited public-content scan
- Added a heuristic tracked-text secret scanner and archive member-name check;
  three tests use synthetic inputs. It does not print candidate values. Initial
  tracked scan found zero candidate files, 29 archives checked by name only and
  10 other binaries skipped. This is not proof of absence of secrets, private
  identifiers or sensitive content. Existing published history was not changed.

## 2026-12-18 — integration and assessment
- Added the limited scan to CI, clarified superseded checkpoint statements and
  documented that the SQLite and process demos are not real platform adapters.
  Local suite: 26 tests passed; scoped validator and secret scan returned zero
  findings. CI execution is pending the branch push.

## 2026-12-18 — checkpoint resource fix and CI observation
- Fixed SQLite read/initialization connections not explicitly closing; added a
  test asserting read/event connections close. Twenty-seven local tests pass.
- After branch push, GitHub listed zero Actions runs. Querying Actions settings
  returned HTTP 403 (integration lacks access); CI execution remains unverified.

## 2026-12-18 — local task coordination prototype
- Added `tools/task_store.py`: SQLite-backed task creation, prerequisite gates,
  exclusive claim, ownership checks, evidence submission, distinct reviewer name
  and explicit release. A transaction serializes simultaneous claims.
- `tests/test_task_store.py` covers dependency ordering, blank evidence,
  same-name review rejection, competing processes and release/retry. Thirty-one
  tests passed locally. Names and evidence are caller assertions; no identity,
  evidence authenticity, lease expiration, automatic execution or Drive support.
- GitHub Actions completed successfully for prior commit `2ea4816`:
  https://github.com/eric0crowley/Prompt-skill/actions/runs/50363750801 .

## 2026-12-18 — recover broken companion references
- Expanded validation to `../*.md` references in prompt skill Markdown. It found
  three broken references left by the previous flat-layout migration; fixed all
  three and corrected a stale directory reference in `domain-playbooks.md`.
- Added a negative fixture and real-document regression test. Thirty-three tests
  pass and the scoped validator reports zero findings. Validation is still not
  a complete Markdown-link or standard-compliance check.

## 2026-12-18 — stronger skill integrity checks
- Added duplicate skill-name detection and rejection of unrecognized frontmatter
  fields, consistent with the official reference validator. Added two negative
  tests that failed before the implementation; 35 tests now pass locally.

## 2026-12-18 — stale claimant fencing
- Review found an ABA bug: after release and re-claim by the same owner name, a
  stale worker could submit an old result. Claims now return a monotonically
  increasing generation; submit/release require the current generation.
- Added regression and old-schema migration tests; the regression failed before
  implementation and 37 tests passed afterwards. Serialized schema migration.
  This changes the experimental API; generations are not authentication or
  protection against writers bypassing the API.

## 2026-12-18 — research and threat review
- Reviewed primary Agent Skills reference, MCP authorization, OWASP LLM01,
  vendor runtime repositories and archived AutoGen notice; pinned links and
  limitations in RESEARCH_LEDGER.md. Identified ASCII-only validator gap.
- Added a threat model and evidence-linked capability matrix. This is analysis,
  not proof of prompt-injection resistance or an independent security review.

## 2026-12-18 — international skill names
- Replaced ASCII-only name matching with normalized Unicode lowercase
  alphanumeric/hyphen checks informed by the official reference validator.
  A Persian-name test failed before the fix and passes afterwards; uppercase
  Unicode rejection is also tested. Thirty-nine tests pass locally. This is
  still a subset implementation, not a full upstream compatibility suite.

## 2026-12-18 — experimental local task CLI
- Added `python -m tools.task_cli` for initialization, task creation, claim,
  submission, review, release and inspection. A process-restart integration
  test runs commands in separate Python processes, verifies dependency and
  reviewer gates and confirms missing databases are not implicitly created.
- Test-first integration failed before implementation; 41 tests pass after it.
  Caller identity and evidence are not authenticated. CLI inputs are stored or
  may be visible to the shell/OS; never use real secrets or private data.

## 2026-12-18 — transactional task event history
- Added local task events for create, claim, submit, review and release in the
  same SQLite transactions as state changes, plus `history` CLI command.
- Tests cover successful history, denied transitions leaving no event, and
  simulated event-insert failure rolling back a claim. Forty-three tests pass.
  Events are not tamper-proof, do not authenticate identities and are not
  retroactive for pre-migration tasks. No external audit or agents are implied.

## 2026-12-18 — evidence-labelled capability registry
- Added `tools/capabilities.py`: immutable records distinguish confirmed,
  untested, unsupported and unknown; confirmed requires an evidence string;
  stale, future or missing records resolve to unknown. Five unit tests cover
  these rules; 48 total tests pass. Evidence is caller-supplied and not verified;
  no runtime detection, persistence, trust enforcement or adapter exists.

## 2026-12-18 — missing state safety
- Found that SQLite reads of a missing path created an empty database as a side
  effect. Both local stores now open existing databases in read/write mode;
  only explicit initialization can create one. Added two missing-path tests;
  the task-store test failed before the fix, and 50 total tests now pass.

## 2026-12-18 — actionable backlog
- Added prioritized task IDs, statuses, acceptance evidence, dependencies and
  next actions to the persistent checkpoint. This does not imply completion of
  security, real-agent evaluation, or remote synchronization.

## 2026-12-18 — rejected work and evidence preservation
- Added task rejection, re-claim with a fresh generation, and durable per-attempt
  submissions. Existing submitted evidence is migrated on initialization.
  CLI supports `reject` and `submissions`.
- Tests cover stale claimant fencing after rejection, separate-process rework,
  event-insert failure rollback and idempotent old-evidence migration. The
  rework test failed before implementation; 54 total tests pass locally.
  Data remain plaintext and are not authenticated or tamper-proof.

## 2026-12-18 — evaluation methodology
- Reviewed the primary SWE-bench repository and recorded its pinned source;
  added `EVALUATION.md` distinguishing executed tests from a proposed real-agent
  comparison protocol. No external benchmark or model evaluation was run.

## 2026-12-18 — adversarial-data and corrupted-state tests
- Added a CLI subprocess test showing a synthetic shell-like string remains
  stored data and is not executed by the task CLI, plus a corrupted SQLite
  checkpoint test showing initialization does not overwrite its bytes.
  Fifty-six tests pass locally. Neither test establishes a real LLM's prompt
  injection resistance or recovery from arbitrary corruption.

## 2026-12-18 — optional metadata validation
- Reject non-string or blank optional `license` and `allowed-tools`, and reject
  explicitly null or invalid `compatibility` and `metadata`. A negative test
  failed before the fix; 58 tests pass locally afterwards. This is a project
  validation policy and remains a subset of the complete skill standard.

## 2026-12-18 — bounded archive privacy screening
- Added `python -m tools.archive_scan` to screen selected first-level UTF-8 text
  members and names in tracked ZIP-compatible archives without extraction. It
  applies per-member, total, count and compression-ratio limits and prints only
  aggregate counts; nested archives, binary, non-UTF-8 and history are skipped.
- Test-first import failed before implementation. Sixty-four unit tests pass
  after adding detection, skip, budget, invalid encoding and bad archive tests.
  Screening is heuristic and not a privacy or secret-free certification.

## 2026-12-18 — local Markdown link validation
- Added checks for ordinary local inline links in five active framework docs,
  including URL-decoding, missing targets and paths escaping the repository.
  Fenced examples, remote links and fragment-only anchors are excluded.
- Three test-first cases initially failed; 67 tests now pass. This is not a
  complete Markdown parser: reference-style links, anchor validity, nested
  parentheses, inline-code interpretation and remote URLs are not checked.


## 2026-12-18 — integrate main skill layout
- Integrated main into the active development branch, retaining final-audit
  guidance and experimental framework. Main's nested playbooks and templates
  are canonical; historical flat paths are compatibility pointers. The Persian
  bootstrap now states trust, approval, shared-file and XP exclusions.
- Local layout tests check canonical targets and nested references. Platform
  auto-loading, release privacy and the unscanned archive members remain open.
  This branch integration does not merge into main or authorize branch deletion.

## Research continuation — snapshot recovery
- The environment again resumed from the initial commit and the earlier local
  unpushed changes, including `b95b411` and its patch, were absent. Preserved
  the restored untracked files in a stash and fast-forwarded this branch to
  already-merged main. The owner approved recreating this branch on GitHub.
- Reconstructed a research mission, comparative notes, and paired observation
  reporter. This is not a recovery of the previous exact commits or lost wiki
  and toy fixture. Test-first import failed; 73 local tests pass after the fix.
  No agent evaluation was run.


## Multi-Agent Studio — experimental protocol and preflight
- Added task routing, roles, GitHub asynchronous handoff guidance, Git and
  conflict rules, quality/security gates, templates and bootstrap/recovery.
  Clarified that legacy Arena Drive instructions do not create permission or
  mandate Drive as the canonical source.
- Implemented read-only local Git preflight and opt-in remote-tip observation
  plus an offline handoff-format checker; neither enforces permissions, locks,
  real delivery or identity. Tests were written first and initially failed on
  missing implementation; 84 tests passed locally. Local bare-remote tests and
  one live GitHub read were performed, not a two-agent integration experiment.


## Agent HQ — shared-workspace protocol and local staging
- Extended Multi-Agent Studio with a reusable message envelope, Drive transport
  and ownership guidance, project workspace template, role prompts, migration
  and a clearly synthetic engineer/QA example. No Drive data or permissions
  changed. Existing handoff format remains supported.
- Added a local-only JSON staging and overview utility. It refuses overwrite of
  an existing message ID, requires linked same-task records, and checks claimed
  review label/commit/evidence; it does not authenticate or operate Drive.
  Tests began failing before implementation, including invalid JSON type and
  mismatched-review regressions, and now cover two subprocesses, a concurrent
  collision, duplicate IDs, broken references and corrupt inputs.

## 2026-12-18 — PSS upgrade bounded increment
- Audited baseline, added optional declared task branch and full SHA gates.
- Added a local lifecycle claim consistency checker and negative unit tests.
- Added portable authority, lifecycle, mirror and privacy guidance and clarified
  the legacy Drive entry. Local results and unfinished items: `UPGRADE-REPORT.md`.

## OpenUI integration entry
- Added a portable OpenUI skill with pinned upstream attribution, local-versus-
  live evidence boundaries and links from the skill library. Third-party security
  review and platform-specific discovery were not established.

## Obscura integration entry
- Added an attributed browser skill with version-aware verification, local
  network and privacy safeguards, and Chromium fallback for unverified 3D.

## Walzer integration entry
- Added a portable Walzer skill covering version-aware composition, audio
  verification, untrusted code, sample licensing and reported test limitations.

## Game-scene prototyping skill
- Synthesized sampled REALM practice patterns into a scoped skill and evidence
  matrix, documenting incomplete source coverage and redistribution uncertainty.

## REALM public listing review
- Read all 35 page-reader chunks across two turns and catalogued 40 scenario
  families and their recurring practice lenses. Full package and individual
  skills were not obtained, and index entries were not mechanically checked.

## Sculta modeling skill
- Added a portable Sculta/previously Forma guide with version and benchmark
  caveats, least-privilege MCP advice and a limited local CLI smoke result.

## REALM reported package follow-up
- Added a focused, bounded application workflow and recorded the user report
  separately from verified Drive metadata; archive contents remain unread.

## REALM archive inspected
- Downloaded the Drive ZIP read-only and structurally checked all 1,000 entries;
  indexed identifiers, inspected the MIT notice and refined applicable checks.
  No games were run and the ZIP was not added to the repository.

## REALM original skill library
- Added all 1,000 verbatim skill briefs with the original README and MIT
  notice, plus a focused loading guide and automated inventory validation.

## Drive comparison and Godot guide
- Recorded a partial read-only migration inventory and unresolved security and
  large-file blockers. Added a portable Godot skill; relayed test claims are
  not represented as independently reproduced.

## REALM original ZIP preservation
- Added the exact original MIT package ZIP, with SHA-256 and expanded-member
  checks. This does not establish backup completeness for the Drive folder.

## Drive connectivity diagnostic
- Added a narrowly triggered GitHub-hosted runner probe of the public Drive
  homepage. It accesses no user files and does not modify Drive permissions.
  Connectivity alone does not verify file download or migration.
- Prepared an opt-in GitHub runner download diagnostic for one preselected CC0
  archive. It needs a repository secret holding its Drive identifier; absent
  that secret, the download is skipped. The runner checks size and Drive MD5,
  removes its temporary copy, and does not publish an artifact.
- Added a temporary-comment fallback for a single explicitly authorized pilot;
  the identifier is masked in logs and the original Drive permissions are
  unchanged. A successful diagnostic is not a stored backup.

## Drive large-file pilot result
- GitHub Actions run 51975260636 successfully downloaded the pilot and matched
  its size and Drive MD5. The runner removed its temporary copy; the temporary
  PR input was removed and rechecked. No durable backup was created.

## CC0 kit manifest preservation
- Preserved the manifest from a verified Drive ZIP with LF line endings; documented the
  unresolved thumbnail rights, unexecuted downloader and missing assets.

## CC0 kit archive
- Preserved the verified original ZIP after user permission confirmation.

## CC0 model archive
- Preserved the verified model ZIP and checked manifest and glTF references.

## ambientCG material archive
- Preserved the verified archive and checked the four nested ZIPs.

## Poly Haven texture archive A
- Preserved Drive archive 01 with checksum, CRC and inventory checks.

## Poly Haven texture archive B
- Preserved Drive archive 02 and checked both texture archives against the
  complete texture subset of the inventory.

## TRELLIS kit archive
- Preserved the verified Drive kit and documented untested scripts and weights.

## TRELLIS source archive
- Preserved Drive source ZIP with its nested plugin and license files.

## Sculta Drive archives
- Preserved the verified kit and demo containers, including duplicate outputs.

## Godot Drive test project
- Preserved the original ZIP and checked its referenced scene and script names.

## Sculta platform archives
- Preserved Linux and Windows Drive binaries without executing them.

## Godot AI Drive plugin
- Preserved the Drive plugin ZIP without installing or running it.

## Git LFS pilot
- Added a single-file, checksum-gated Drive-to-LFS pilot and restore check.

## LFS restore verification
- Pilot pushed the first LFS archive; a separate fresh-checkout restore test
  was added after the original restore step failed.

## CC0 LFS restore and remaining parts
- Verified fresh checkout of part 01; configured five more checksum-gated parts.

## CC0 LFS six-part backup
- Uploaded parts 02–06, each checksum-gated and committed separately; added
  a fresh-checkout restore check for all six.

## CC0 restore and Mazat transfer
- All six CC0 LFS parts passed fresh-checkout verification; configured a
  checksum-gated Mazat transfer.

## Mazat LFS backup
- Uploaded Mazat.zip with checksum and ZIP CRC validation; configured
  independent LFS restoration verification.

## Mazat restore and anatomy backup
- Verified Mazat restoration; configured checksum-gated anatomy archive backup.

## Anatomy backup and restore
- Uploaded all 14 anatomy ZIP parts; preserved Drive manifest and offline guide,
  and configured fresh-checkout LFS restoration verification.

## Anatomy restore and Godot / Pixelorama backup
- Verified 14 anatomy LFS restores and configured remaining Godot and
  Pixelorama binary/archive transfers.

## Godot / Pixelorama archive restoration
- Uploaded nine archives; configured fresh-checkout LFS restore verification.

## Additional tool archives
- Verified Godot and Pixelorama restores; configured other tool archive backups.

## Additional tool restore
- Uploaded 19 archives and configured independent restoration checks.

- Independent restore of the 19 additional archives passed (run 51981531039).

## Preserved Drive readmes
- Preserved six distinct Drive README files with checksum regression coverage.

## LFS restore inventory
- Added per-file inventory of 49 verified LFS restores and pointer consistency test.

## Rigmatik Drive backup
- Preserved and CRC-tested the original offline archive.

## Preserve distinct root versions
- Retained six Drive root text snapshots without overwriting working documents.

## Additional Drive documents
- Preserved three original tool READMEs and three Faradars HTML scripts.

## Audit evidence backup
- Preserved four Rage QA items and two Resana documents with hash tests.

## Skill source snapshots
- Preserved three differing Drive skill documents without overwriting Git.

## Densa source and screenshots
- Preserved two Densa archives; configured LFS upload for the APK.

## Lumi scope correction
- Removed the entire Lumi folder from the branch at the user's request.
  Historical commits and LFS server objects were not deleted.
