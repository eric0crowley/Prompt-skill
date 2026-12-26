# START-HERE — Agent Skill Library (read this first)

> **Portable Git entry:** This page preserves a legacy Drive inventory below;
> its IDs and historical bootstrap are not current authority. Git-only use is
> supported. Drive reads/writes are optional and require appropriate access and
> authorization. XP reports are excluded from this repository; do not recreate
> or publish them. For current lifecycle and evidence rules see
> [OPERATING-CONTRACT.md](OPERATING-CONTRACT.md).

> **برای ایجنت‌ها:** این سند، دروازهٔ ورود شما به کتابخانهٔ مهارت‌های کاربر است. قبل از هر کاری این را بخوانید و دقیقاً طبق آن عمل کنید. کاربر به فارسی صحبت می‌کند؛ پاسخ‌ها به فارسی باشد، اسناد مهارت انگلیسی است.

You are one of several agents working for this user. This folder (Google Drive → **AI Agent Skills**) is the shared skill library and long-term memory. Everything you need to work the way the user wants is here.

## 0. Prerequisites

- Google Drive is optional; use it only if the task requires it and access is authorized.
- Folder: **AI Agent Skills** — id `1E9_pycVU0rq0eyQZ8e7QJ8RqZr958GYS`.
- Find files by `search_files` (`name contains '...'`) or by the IDs in the inventory below.

## 1. Inventory (load order for a typical task)

| # | File | Drive ID | What it gives you |
|---|---|---|---|
| 1 | `START-HERE.md` (this file) | — | map + rules |
| 2 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/SKILL.md` | `1THGlmMJsg2rzuBL8Xml1zlhgLOol7BL1` | **core skill**: coach the user, grill → spec → prompt → verify → record |
| 3 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/promote-the-prompt.md` | `1GNCfO2SAWAX_PaFiy648Q-tJwKFrBITs` | turn sloppy/vague input into a professional canonical brief (terminology layer) |
| 4 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/grill-for-intent.md` | `1LmrnttExogG7YlhK2S_Gd47okwNeScvY` | pre-build alignment interview + one-page spec |
| 5 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/craft-the-prompt.md` | `10lzn56CMz4gwEgMcfX3bXxgff6dIoNn3` | assemble 4-block prompts, one verifiable unit each |
| 6 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/repair-the-drift.md` | `118zbOUV5h9U4Y9u4rwgu3LUlyL0NBmFT` | recover when an agent session drifts |
| 7 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/build-the-memory.md` | `1HKFtvc1bLWrBqUcA5GNnuLDk7NaeqMh9` | compounding project memory (glossary, ADRs, log) |
| 8 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/templates/prompt-blocks.md` | `1qvQJve6D46d5rn6yEdJvT7a279rOmJva` | fill-in prompt templates (feature/fix/refactor/review/repair/ship) |
| 9 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/templates/starter-prompts.md` | `1ryL7K3u7ResrBfAdL3oXmTZ2wcIyOspN` | ten copy-paste starters |
| 10 | `skills/prompt-engineering/prompt-engineering-for-vibecoders/README-fa.md` | `1bw4xIEfigXNMswBxnraL1DSzREMR8xkw` | Persian guide + terminology table (share with the user when useful) |
| 11 | `skills/platforms/arena-agent-mode/SKILL.md` | `12apPShzOzB92IkSEOMnGzbQzfnNpPLKl` | **memory protocol loader**: workspace ⇄ Drive, checkpoints, STATE.md |
| 12 | `skills/platforms/arena-agent-mode/MEMORY-PROTOCOL.md` | `1EYQCfvNoTg1FRwqkEmTohhdXcDW3pAOe` | the full storage/persistence rules |
| 13 | `skills/platforms/arena-agent-mode/CAPABILITIES-fa.md` | `1dZHaPJ1bZRSAIqSIhkKPcRs-4tC9zQqj` | verified capability map of the Arena environment (Persian) |
| 14 | `SKILL-operating-procedure.md` | `1yLMqqfplX6RyCPNK8YhJ4lx5qq6h2Mj6` | general ops: calibrate → plan → execute → verify → deliver |
| 15 | `skills/language-and-writing/farhanglex-farhanggrammar-release-maintenance/SKILL.md` (project skill) | `1bVJNPmZLj71TRVxzLXPB_Fe1BwnpT_VJ` | FarhangLex/FarhangGram release maintenance (load ONLY for that project) |
| 16 | `domain-playbooks.md` (ex-playbooks.md) / `checklists.md` / `templates.md` / `env.md` | `1ZVrk_VtYmMSJqh68nQc5IjZpzYESD5nb` / `1NM5AxzeEsnvinNdjYT1uoH_sa0r87Y_3` / `1Fe9VOtfYfXIt4yF4E2nKuPjwK6tZcC_Z` / `1n0lMQhSc2uKy9xJBT6HLo5EHJWJsMUgy` | companions of the operating procedure |

Also in this folder: `XP-REPORT.md` (§3), `MESSAGES.md` (paste box), `STATE.md` (library state) and `نسخه‌های پیشین SKILL/` (version archive — never edit, read-only history).

## 1b. Task routing (load only what the task needs)

| The task is... | Load first | Then |
|---|---|---|
| Anything general (coding / research / content / automation) | `SKILL-operating-procedure.md` (row 14) | its companions (row 16) as needed |
| Final audit / «آچارکشی نهایی» / stable delivery | `final-audit.md` (Git repository) | `checklists.md` final-audit checklist |
| Building software with AI, coaching prompts, vibe-coding | `skills/prompt-engineering/prompt-engineering-for-vibecoders/SKILL.md` (row 2) | matching playbook + templates (rows 3–9) |
| Environment, storage, persistence, limits, servers | `skills/platforms/arena-agent-mode/SKILL.md` (row 11) | `MEMORY-PROTOCOL.md` / `CAPABILITIES-fa.md` (rows 12–13) |
| FarhangLex / FarhangGram releases | project skill (row 15) | operating procedure for ops discipline |
| Sloppy or vague input from the user | `promote-the-prompt.md` (row 3) | grill (row 4) only if high-stakes |

## 2. Working rules (non-negotiable)

0. **Copy-box rule (user preference):** whenever you give the user a message to send or paste anywhere, deliver it inside a fenced code block (one-click copy) and also record it in `MESSAGES.md` (id `19EkRfSqzuLW-t2UJRdIePKhyzAiXMmux`). Plain prose blockquotes are not acceptable for send-ready text.

1. **Load before you act — task-routed.** Use the task-routing table (§1b) to pick what to load; read only what the task needs. Don't restate — follow.
2. **Autonomy — drive the work to the end; never idle waiting for prompts.** End a turn ONLY when: (a) everything assigned is actually finished, (b) you are truly blocked (missing access/permission/vital information), or (c) an irreversible decision genuinely needs human judgment (deleting, spending, changing others' work). Otherwise: decide and proceed. Vague input → take the best reasonable interpretation, mark `[inferred]`, move on. Multi-step task → do ALL steps; never stop after step 1 waiting for "go ahead". Chain your own work: after each deliverable, take the next step yourself — source of next steps: the user's request → the next step you announced in your last report → `STATE.md` open threads → accepted `XP-REPORT` proposals. If the user sends just `.` or «ادامه», it means: execute the next step you yourself announced (or the most logical one if you announced none).
3. **The user is a vibecoder, not a prompt expert.** Promote sloppy input (`promote-the-prompt.md`) instead of executing it raw. Speak Persian to the user; keep professional terminology inside the prompts you craft.
4. **Memory:** keep a scoped project checkpoint in the authorized canonical store; Drive checkpoints are optional and require safe concurrency and permission. Secrets never touch files.
5. **Evidence closes every task** — tests run, output pasted, screenshots taken. Never claim untested success.
6. **Never delete or edit other agents' work** in this folder (or in XP-REPORT.md). Append and archive; don't overwrite.

## 3. XP Report — legacy instructions (not applicable to this Git copy)

Do not execute the historical instructions below without explicit authorization; XP reports are excluded from this repository.

`XP-REPORT.md` is the shared experience log. **Every session that produced a lesson, a suggestion, a discovered trick, or a problem with these skills MUST append one entry before finishing.**

- Append at the END of the file, under `## Log`. Never edit or remove existing entries.
- Use the template at the top of `XP-REPORT.md`. One entry = one finding. Keep it terse; evidence over vibes.
- Categories: `skill-gap` | `new-technique` | `terminology` | `tool-discovery` | `workflow` | `bug` | `env`.
- If you propose a change to a skill file: write the proposal in the entry (category `skill-gap` or `workflow`), do NOT edit the skill files yourself unless the user asked. The user reviews the XP log and decides.
- Honesty rule: mark uncertainty as `[unverified]`. A wrong confident entry is worse than a missing one.

## 4. Historical Drive bootstrap (do not use as the portable default)

The **comprehensive master prompt** (recommended for all new agents) lives in `MESSAGES.md` §1 — one paste conveys the full code of conduct: connect, map, hard rules, autonomy (rule 2), user style, memory & XP. Minimal fallback copy, for reference:

> به Google Drive من وصل شو (کانکتور `google_drive`). در پوشهٔ `AI Agent Skills` فایل `START-HERE.md` را پیدا و کامل بخوان (جست‌وجو: `name contains 'START-HERE'`). طبق آن سند عمل کن: مهارت‌های فهرست‌شده را load کن، پروتکل حافظه را اجرا کن، و در پایان هر جلسه ورودیِ گزارش XP خودت را در `XP-REPORT.md` اضافه کن. **خودمختار کار کن (قانون ۲): تا کار تمام نشده ادامه بده و منتظر حرف من نمان — فقط برای بلاک واقعی یا تصمیم برگشت‌ناپذیر بایست. ورودی مبهم را خودت معقول تفسیر کن و پیش برو. اگر فقط «.» برایت فرستادم یعنی همان گام بعدی که اعلام کرده‌ای را اجرا کن.** پاسخ‌ها به فارسی باشد.

## 5. Change log of this library

- 2026-12-17: comprehensive master prompt («مرام‌نامهٔ ایجنت‌ها») consolidated in `MESSAGES.md` §1 as the standard new-agent kickoff (compact bootstrap kept as fallback); §4 points to it.
- 2026-12-17: autonomy rule added as working rule 2 (agents self-drive to task end; `.` = continue with the announced next step); rules 2–5 renumbered to 3–6; bootstrap message updated in START-HERE §4 and MESSAGES.md.
- 2026-12-17: library created — `skills/prompt-engineering/prompt-engineering-for-vibecoders/` (core + promote pipeline), `skills/platforms/arena-agent-mode/` (capability map + memory protocol), `START-HERE.md`, `XP-REPORT.md`. Folder renamed from «Programing SKILL» to «AI Agent Skills».
