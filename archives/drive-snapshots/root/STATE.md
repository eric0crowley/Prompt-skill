# STATE — AI Agent Skills (skill library)
Updated: 2026-12-17→18 audit + publish pass

## Status
Library complete and analyzed (`LIBRARY-ANALYSIS-20261217.md`, verdict 4.2/5).
P0+P1 fixes executed (XP-007…XP-011). Autonomy rule 2 + consolidated master
prompt live (MESSAGES.md §1). XP-REPORT is a busy shared log — 38 entries from
6+ concurrent agent sessions, merged losslessly 3× via the concurrency
protocol (re-read + download_file + etag). Library folder is PUBLIC
(anyone-with-link, reader) since this pass, on user order.

## Artifacts
| thing | workspace path | drive file id | notes |
|---|---|---|---|
| Entry gate | AI-Agent-Skills/START-HERE.md | 1xo3KJ7DXiwB_ohedS4eS2GEbevzL9Mh2 | task-routing + autonomy rule 2 |
| XP log | AI-Agent-Skills/XP-REPORT.md | 1gXwgApUXQydbWFG84D1Qu9h0y376D-uv | 38 entries; concurrency rule at top |
| Paste box | AI-Agent-Skills/MESSAGES.md | 19EkRfSqzuLW-t2UJRdIePKhyzAiXMmux | master prompt §1; public link §5 |
| Analysis | AI-Agent-Skills/LIBRARY-ANALYSIS-20261217.md | 1Ty5R_WU-IVlCK35jHUb-GTeXmVkmnptl | 4.2/5 verdict |
| Ops procedure | AI-Agent-Skills/SKILL-operating-procedure.md | 1yLMqqfplX6RyCPNK8YhJ4lx5qq6h2Mj6 | autonomy block added |
| Domain playbooks | AI-Agent-Skills/domain-playbooks.md | 1ZVrk_VtYmMSJqh68nQc5IjZpzYESD5nb | renamed from playbooks.md |
| Checklists | (Drive only) | 1NM5AxzeEsnvinNdjYT1uoH_sa0r87Y_3 | unchanged |
| Templates | AI-Agent-Skills/templates.md | 1Fe9VOtfYfXIt4yF4E2nKuPjwK6tZcC_Z | defers to prompt-blocks.md |
| Env map | AI-Agent-Skills/env.md | 1n0lMQhSc2uKy9xJBT6HLo5EHJWJsMUgy | refreshed 2026-12-17 |
| Prompt-eng skill | prompt-engineering-for-vibecoders/ | folder 1lyoomjsLnp1x899G2IR4HW-23feuJo1L | 9 files |
| Arena agent mode | arena-agent-mode/ | folder 1_w6BC-H4kRXZE5jBR52Zy-rPuswmZl-0 | 3 files |
| FarhangLex skill | (Drive only) | 1bVJNPmZLj71TRVxzLXPB_Fe1BwnpT_VJ | middle section unreviewed (see threads) |
| Library folder | — | 1E9_pycVU0rq0eyQZ8e7QJ8RqZr958GYS | PUBLIC — anyone-with-link, reader |
| This STATE | AI-Agent-Skills/STATE.md | 1dn7pJid0D281-qHfeweIfpOi7LW2xOS- | created 2026-12-17 |

## Project folders in library root (deliverable archives, not skills)
| folder | drive id | content |
|---|---|---|
| Rasana | 1uDGAIPFpTR3u32dRI8sGkEJvu_troq5S | Android release pairs (APK+ZIP), 1.0.x |
| Rage of Fight r157 Audit | 1YN0JBE1JOwc-zzaLiFuUIcYq5k03PFgd | game audit evidence + own STATE |
| FVED308-Faradars-Videos | 1OjkR3Trq_0wzh325jsHeK70CMECbmpsQ | course videos (not reviewed) |
| Lumi - Video Compressor | 12qSxBI4s_xPEFPYdIl-vIxCtf0Eo_rzn | v0.3.1→1.0.0 APKs, sources, evidence zips, own STATE + Proton-3.4.1 RE dossier (new 2026-12-18) |

## Decisions
- 2026-12-17: folder renamed «Programing SKILL» → «AI Agent Skills».
- 2026-12-17: two-layer architecture kept (ops layer + skill layer); seams
  unified via renames and cross-references instead of merges.
- 2026-12-17: copy-box rule — any send-ready text goes in a fenced code block
  and into MESSAGES.md.
- 2026-12-17: XP rules — append-only log; agents propose, user decides edits.
- 2026-12-17: `playbooks.md` renamed `domain-playbooks.md`; `prompt-blocks.md`
  is the single source of truth for 4-block prompt templates.
- 2026-12-17: autonomy rule 2 (self-drive to task end; `.` = run your
  announced next step) + consolidated master prompt (MESSAGES.md §1).
- 2026-12-18: library folder made public — anyone-with-link, reader (user
  order). Caution: revoking later does not retract an already-shared link.
- 2026-12-18: concurrency protocol (re-read + `download_file` + `etag`)
  proven by 3 lossless merges under live multi-agent writes.

- 2026-12-19: GitHub project built from the library — curated vibecoder skill
  package (prompt-engineering-for-vibecoders + operating procedure + BOOTSTRAP)
  shipped to eric0crowley/Prompt-skill (PR #1 merged, 15 files / 856 lines);
  bulk import pipeline proven (103 files / 24MB context-free via download_file);
  non-essential library copies dropped from the repo per user order.

## Open threads
- [ ] Patch MEMORY-PROTOCOL with the concurrency rule (XP-006/XP-012
  proposal) — awaiting user approval
- [ ] P2 batch (citation format `[id](url)` in checklists.md, genericize
  "Claude" wording, `version:` frontmatter, language policy line) — awaiting
  user order
- [ ] Review middle section of FarhangLex SKILL.md (tool transport elides the
  middle of large reads)
- [ ] XP-REPORT review — 38 entries, most still `new`; user sets Status
- [ ] Decide whether project folders (Rasana / Rage / FVED308 / Lumi) stay
  inside the now-public library root or move out — APKs and internal reports
  are link-visible
- [ ] Optional: Gmail playbook (analysis gap #2)
- [ ] Keep GitHub repo (Prompt-skill) and Drive skill files in sync — repo is
  now the published copy; edits need a deliberate re-export

## Environment
- deps to reinstall: none for the library itself (docs only)
- secrets: none stored — see arena-agent-mode/MEMORY-PROTOCOL.md §6
