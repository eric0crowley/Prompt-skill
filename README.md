# Prompt Skill — make any AI agent work like a senior engineer

A portable skill package that forces AI coding agents — Cursor, Claude Code, Copilot, Codex, v0, Lovable, Bolt, or any chat agent — to work better than the raw prompt they were given. Built for **vibecoders**: people who ship software by talking to AI, not for prompt engineers.

## The promise

Vague vibes in → verified, shippable work out. The skill turns fuzzy requests into a one-page spec, spec into 4-block prompts sized to one verifiable unit, and "done" into evidence (tests run, output pasted, screenshots taken) — with a project memory that compounds across sessions.

## What's inside

| Path | What it is |
|---|---|
| [`prompt-engineering-for-vibecoders/SKILL.md`](prompt-engineering-for-vibecoders/SKILL.md) | **The core skill.** Loop: Grill → Spec → Prompt → Verify → Record. Includes task router, failure-mode playbook, prompt anatomy. |
| [`prompt-engineering-for-vibecoders/playbooks/`](prompt-engineering-for-vibecoders/playbooks/) | `promote-the-prompt` (sloppy input → canonical brief), `grill-for-intent`, `craft-the-prompt`, `repair-the-drift`, `build-the-memory`. |
| [`prompt-engineering-for-vibecoders/templates/`](prompt-engineering-for-vibecoders/templates/) | Fill-in 4-block prompt templates + ten copy-paste starter prompts. |
| [`prompt-engineering-for-vibecoders/README-fa.md`](prompt-engineering-for-vibecoders/README-fa.md) | راهنمای فارسی + جدول اصطلاحات |
| [`SKILL-operating-procedure.md`](SKILL-operating-procedure.md) | Universal procedure for any task: calibrate → plan → execute → verify → deliver. |
| [`checklists.md`](checklists.md) · [`domain-playbooks.md`](domain-playbooks.md) · [`templates.md`](templates.md) | Companions: verification checklists, per-domain steps, intake/brief templates. |
| [`BOOTSTRAP.md`](BOOTSTRAP.md) | پرامپت شروع — یک پیست برای مجبورکردن هر ایجنتی به این قواعد |

## Use it

**1. Bootstrap any agent (fastest).** Paste [`BOOTSTRAP.md`](BOOTSTRAP.md) into the agent's first message. It installs the code of conduct: task-routed loading, hard rules (evidence, append-only shared files, no secrets in files), autonomy, and memory discipline.

**2. Install as a skill.** Copy `prompt-engineering-for-vibecoders/` into your agent's skills directory (e.g. Claude Code: `.claude/skills/`; or paste `SKILL.md` into your rules file). The frontmatter `description` makes the agent auto-load it whenever you build software with AI.

**3. Run the loop yourself.** Grill → Spec → Prompt → Verify → Record. Full routing table lives in [`SKILL-operating-procedure.md`](SKILL-operating-procedure.md) and the core `SKILL.md`.

## The non-negotiables (from the skill)

1. Grill before you prompt — a prompt built on unstated assumptions is how "the agent didn't do what I want" happens.
2. One prompt, one job, ending in a check.
3. Evidence closes every task. "Done" without evidence is an open bug.
4. The memory compounds: glossary, ADRs, session log — next session starts smarter.
5. Candor over agreement; guard the destructive edge.

## Persian

[`README-fa.md`](prompt-engineering-for-vibecoders/README-fa.md) — راهنمای فارسی مهارت، جدول اصطلاحات، و نحوهٔ استفاده.
