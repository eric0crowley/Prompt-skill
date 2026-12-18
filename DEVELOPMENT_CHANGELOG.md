# Development changelog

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
