# STATE — Rage of Fight r157 audit
Updated: 2026-12-15

## Status
Review baseline is commit `396a1463e3da5be9cd24692c03c1ac1178960155` (r157); current HEAD remains that SHA with uncommitted local modifications in `src/main.js`, `src/render/Sky.js`, and `test/sky.test.js`. A differential browser repro found Alcatraz's large overhead polygon before chute deployment, ruling out the parachute. The procedural sky sphere had radius 130m at world origin while BR camera reached high altitude. Updating its position to the camera each frame removes the polygonal boundary in the same Alcatraz chute view. Lint, build, static shader smoke 496/496, WebGL smoke 34 cases, sequential boot smoke (0 page/console errors), focused tests 18/18, and full tests 1506/1509 passed; the 3 failures remain relay-dependent. Qayen's central turquoise object is the authored mosque dome (`src/maps/Qayen.js` around line 610). Landing completion, full comparative map review, FPP weapons/OwnRig, CI, and APK remain unverified.

## Artifacts
| thing | workspace path | drive file id | notes |
|---|---|---|---|
| Qayen BR capture (14s) | `/home/user/agent2-evidence/r157-map-qayen-br-14s.png` | `1xzMWoQ-J8ZbrSHnedv3Jhss4FVUtgLVO` | actual menu flow; page errors 0 |
| Island BR capture (14s) | `/home/user/agent2-evidence/r157-map-island-br-14s.png` | `1mmd4TqHqETnlbhMkXSgRAetx76KwlKen` | actual menu flow; page errors 0 |
| Qayen after chute | `/home/user/agent2-evidence/r157-qayen-after-chute-repro.png` | `13XpbObkN5L2O_tqsadDnmb7fb6ojLa-Z` | central turquoise dome matches map landmark; no code change |
| Qayen descent view | `/home/user/agent2-evidence/r157-qayen-chute-landing-view.png` | `12L1bq58eNtSqiE-BaOEZPuPCT6u4AVqj` | HUD showed 21m; errors 0 |
| Island after chute | `/home/user/agent2-evidence/r157-island-chute-view.png` | `1FPb6b9TM6WmuhdV0GPaIMUIPZX6AVO52` | actual UI; errors 0 |
| Alcatraz after chute (before fix) | `/home/user/agent2-evidence/r157-alcatraz-chute-view.png` | `1qnfAN0R2FhnSdZSPP-r4KOW-HutjrTLb` | old capture; artifact visible |
| Alcatraz freefall pre-chute repro | `/home/user/agent2-evidence/r157-alcatraz-freefall-before-chute.png` | `114pknr--gStdwO4yEiBJl8ubfS20WCbK` | large sky-dome boundary already present before chute |
| Alcatraz post-fix verification | `/home/user/agent2-evidence/r157-alcatraz-sky-fix-verification.png` | `1zanxv-ILSYWfgEjcBVDPiiqXI9mrgxYR` | boundary gone; page/console errors 0 |
| Full test log after patch | `/home/user/agent2-evidence/r157-sky-fix-npm-test.tap` | `11sjovUIIgT_CgbEHcWb66H6W-VJPwG5g` | 1506 pass / 3 relay failures / 1509 |
| XP report snapshot before XP-003 | n/a | `16-InNJMO2Evt6fHe0yiz-Y-4l_GXMiNS` | Drive copy |
| XP report snapshot before XP-004 | n/a | `1Q5BhfWCZxG9h3Jy275jKbxAXyT0Oelfe` | Drive copy |
| XP report snapshot before XP-005 | n/a | `1Nc_ndcIoT9Zt1KTT1B8w8zLi7ZADiImj` | Drive copy |
| Prior STATE snapshot | n/a | `1nexoq3vVCtHyh9ihQyCd0x0vCin5lgPv` | before new chute captures |
| STATE snapshot before sky fix | n/a | `1FP9wPsaMCDoP8USHJQvv66BwFxnYM1oZ` | Drive copy before this checkpoint |
| XP report | n/a | `1gXwgApUXQydbWFG84D1Qu9h0y376D-uv` | XP-005 appended |
| This STATE | `/home/user/agent2-evidence/STATE.md` | `1yfIVufXAO8va4zOiEF8IK3NFfB78SdzT` | audit-state index |

## Decisions
- 2026-12-15: Use r157 commit `396a1463e3da5be9cd24692c03c1ac1178960155` as the single audit baseline; no unverified quality claims.
- 2026-12-15: For BR UI automation, select mode before querying/clicking map cards; hidden selectors are not a game defect.
- 2026-12-15: Preserve signing/assets/release workflow and do not weaken tests.
- 2026-12-15: Move the static 130m procedural sky dome with the camera to fix the high-altitude Alcatraz polygon artifact; no clipping-plane changes.

## Open threads
- [ ] Check the final landed phase and remaining cyan scenery across camera angles; distinguish fixed map landmarks from true view obstruction.
- [ ] Complete comparative visual review of Qayen, Island, Alcatraz.
- [ ] Visually inspect all 8 FPP weapons and 11 OwnRig models/animations.
- [ ] Independently verify CI and r157 APK hash/install/runtime.
- [ ] Investigate the three relay-dependent failures if relay access becomes available.

## Environment
- Checkout: `/home/user/.arena/agent2-audit-6cb48bd`, detached at r157 SHA above.
- Evidence: `/home/user/agent2-evidence/`.
- Dependencies: repo `node_modules` present for this sandbox; regenerate from lockfile if absent.
- Secrets: none stored.
