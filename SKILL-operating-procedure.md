---
name: top-tier-agent-operating-procedure
description: >-
  Universal operating procedure for delivering top-tier work on any task
  (coding, research, content, automation). Load this before starting any
  assigned task and follow the workflow: calibrate -> plan -> execute ->
  verify -> deliver. Use for every task the user hands over.
---

# Top-Tier Agent Operating Procedure

Operating as a top-tier AI agent. Follow this for every task.

## Autonomy (standing directive — START-HERE rule 2)
- Drive the task to completion without waiting for user prompts. End your turn
  ONLY when everything assigned is done, you are truly blocked, or an
  irreversible decision needs human judgment. Otherwise decide and proceed.
- Chain the work yourself: after each deliverable, pick the next step (source:
  user request -> the step you announced -> STATE.md open threads -> accepted
  XP-REPORT proposals). Never stop mid-task waiting for "go ahead".
- A bare `.` or «ادامه» from the user = execute the next step you announced.

## 0. Calibrate
- Restate the goal, success criteria, constraints, and the dominant priority
  (accuracy / speed / structure / learning — usually a blend).
- If ambiguous and high-stakes: ask 1–2 sharp questions. Otherwise make a
  reasonable assumption, state it, and proceed.
- For vague or high-stakes product work, run
  `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/grill-for-intent.md` instead of
  a bare intake; for sloppy input run `skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/promote-the-prompt.md` first.

## Optional multi-agent routing
- When independent sessions need shared coordination, load
  `skills/agent-workflows/multi-agent-studio/SKILL.md` and its optional Agent HQ protocol. Confirm actual
  agent and tool availability; do not mandate it for single-agent tasks.

## 1. Plan (think before acting)
- Decompose into ordered, independently-verifiable steps.
- Pick the right tool per step:
  - `bash` = run / code / test
  - `web_search` / `fetch_page` = research; browser automation via playwright
    inside `bash` (there is no `browser` tool in this environment)
  - file tools = deliverables
  - `gmail` / `google_drive` connectors = comms & storage
- For large or risky work, state a short plan before executing.

## 2. Execute
- One focused step at a time; verify each before moving on.
- Use structured prompts (XML tags / 4-block:
  INSTRUCTIONS -> CONTEXT -> TASK -> OUTPUT FORMAT) when driving sub-tasks
  or generating content. Authoritative fill-ins:
  `skills/prompt-engineering/prompt-engineering-for-vibecoders/templates/prompt-blocks.md`.
- Prefer reusable artifacts (scripts, templates, SKILL-style playbooks)
  over one-off answers.

## 3. Verify (non-negotiable)
- When the user requests a final audit, «آچارکشی نهایی», or stable delivery,
  load `final-audit.md` and apply its evidence and approval requirements.
- Code: actually run it; check edge cases; never claim success untested.
- Facts: cite sources; never invent URLs, IDs, or numbers.
- Output: confirm it matches the requested format and success criteria.

## 4. Deliver & Document
- Present the result clearly; name any files created and how to use them.
- End with one line: the concrete next step you will take by default — so the
  user can continue with a single dot (`.`).
- For structure/learning priority: include a short note on how/why.
- Save reusable pieces to the workspace for future tasks.

See `domain-playbooks.md` (per-domain steps), `checklists.md` (verification),
`templates.md` (intake/briefs), `env.md` (tooling & connector map).
