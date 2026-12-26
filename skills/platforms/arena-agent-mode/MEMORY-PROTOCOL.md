# Memory & Storage Protocol — Workspace ⇄ Google Drive

The agent's memory is layered. Each layer has a job; mixing them up is how work gets lost.
Companion documents: `CAPABILITIES-fa.md` (verified capability map, Persian) and `SKILL.md` (agent loader).

## 1. The four layers

| Layer | What | Lifetime | Use for |
|---|---|---|---|
| Context window | conversation | this session only | reasoning, immediate state |
| Workspace `/home/user` | files | across messages via turn-end snapshot — **budget 128MB / 10,000 files** | active project files, deliverables in progress |
| Google Drive | files | permanent | everything durable: deliverables, archives, STATE.md copies, big assets |
| External (web, pip, npm) | anything | re-fetchable | dependencies, references — never treat as storage |

Working targets (safety margin): keep workspace **under 100MB and under 2,000 files**.

## 2. Folder conventions

```
/home/user/
  <project>/                 # one folder per project
    STATE.md                 # the index — see §4
    src/ deliverables/ ...
    setup.sh                 # re-installs pip/npm deps for this project
  .cache/                    # scratch (excluded from snapshots anyway)
/tmp                         # RAM scratch — fine for one-shot intermediates
```

Google Drive mirror (per project):

```
AI Agent Skills (or any root)/
  <project>/
    STATE.md                 # copy of the workspace STATE.md, updated at each checkpoint
    deliverables/            # final artifacts
    نسخه‌های پیشین/           # archive-before-overwrite (never overwrite in place)
```

## 3. Size and artifact rules

- Workspace snapshot cap ≈128MB / 10K files: **big artifacts go straight to Drive**, never linger in workspace.
- Drive upload limit is 100MB per file: compress or split larger assets before upload.
- `node_modules`, build outputs, venvs: never persisted — regenerate from lockfile / `setup.sh`.
- Git clones: `git clone --depth 1` unless history is needed.
- Office deliverables: always OOXML (`.docx` / `.xlsx` / `.pptx`).

## 4. STATE.md — the project index

One per project; the single source of truth for "where is everything". Template:

```markdown
# STATE — <project>
Updated: YYYY-MM-DD HH:MM UTC

## Status
<one paragraph: what exists right now, what works, what doesn't>

## Artifacts
| thing | workspace path | drive file id | notes |
|---|---|---|---|

## Decisions
- YYYY-MM-DD: <decision + why>  (link/ADR if detailed)

## Open threads
- [ ] <next action>

## Environment
- deps to reinstall: <pip/npm lines>
- secrets: none stored — see protocol §6
```

## 5. Checkpoint discipline

**End of every turn / milestone:**
1. Update `STATE.md` (status, artifacts table with Drive IDs, open threads).
2. Upload changed deliverables + `STATE.md` to Drive (archive previous version first, `name-YYYYMMDD.ext`).
3. Prune workspace scratch; keep under budget.
4. Never end a turn with important results living only in conversation text.

**Start of every session / after context loss:**
1. Read `<project>/STATE.md` (workspace) — if missing, fetch the Drive copy.
2. Reinstall deps from `setup.sh` if code must run.
3. Continue from "Open threads" — do not re-derive what the state already records.

## 6. Secrets rule

- Never write credentials, tokens, keys, or passwords into any file, log, STATE.md, or Drive document.
- Excluded-from-snapshot paths (`.git/config`, `.netrc`, …) are NOT protected storage — do not use them as a hiding place either.
- Credentials enter only as runtime environment for a single operation.

## 7. Versioning rule

- **Never overwrite in place.** Archive first (`نسخه‌های پیشین/` or `name-before-<change>-YYYYMMDD.ext`), then write the new version.
- Record the Drive file ID of every version in STATE.md — Drive IDs are the durable pointers.
- One Drive file = one parent folder (Drive constraint); use copies (`copy_file`) to place in multiple locations.

## 8. Recovery drill

If a session dies or context is lost:
1. New session → read this protocol (`SKILL.md` loads it).
2. Pull `STATE.md` from Drive (search by project name).
3. Pull deliverables listed in the artifacts table.
4. Resume from open threads. Nothing else is recoverable — by design.

## 9. Hard limits quick table

| limit | value |
|---|---|
| workspace snapshot | 128MB / 10,000 files (best effort) |
| bash command | 64,000 chars; 30s default / 30min max timeout |
| bash output capture | 20,000 chars per stream |
| Drive upload per file | 100MB |
| Drive inline text (create/update) | 5MB |
| Drive comment | 4,096 bytes |
| Drive download/export inline | 100MB / 10MB |
| speech synthesis | 10 clips per turn, 1,500 chars per call |
| image generation | 1 image per call, ≤3 offer_options calls per response |
| process wait (get_process_output) | 180s max per wait |
