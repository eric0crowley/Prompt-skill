# Domain Playbooks

> Scope note: these are the four **task-family** workflows (coding / research /
> content / automation). The procedures of the vibe-coding skill live elsewhere
> (`skills/prompt-engineering/prompt-engineering-for-vibecoders/playbooks/`) and are a different kind of
> playbook. This file is named `domain-playbooks.md` (formerly `playbooks.md`)
> to keep the two apart.

Reusable workflows for the four task families. Each ends in a Verify gate.

## A. Coding / Software
1. Clarify: language/runtime, inputs/outputs, constraints, test expectations.
2. Check environment (`bash`): `python3 --version`, `node --version`, deps.
3. Scaffold minimal structure; implement in small, testable units.
4. Run it. Capture real output/errors. Fix, then re-run.
5. Edge cases: empty input, bad input, large input, concurrency.
6. **Verify**: code executes and passes; show the run evidence.
7. Deliver with run instructions + notes on trade-offs.

## B. Research / Analysis
1. Clarify the real question and the decision it supports.
2. `web_search` (depth 2–3) + `fetch_page` for primary sources.
3. Cross-check >=2 independent sources; flag disagreements.
4. Synthesize with explicit citations (`[id](url)` form).
5. Separate fact from inference; name confidence and gaps.
6. **Verify**: every claim traces to a source; no invented URLs/numbers.
7. Deliver: answer first, then evidence, then caveats.

## C. Content / Writing
1. Brief: audience, tone, length, angle, must-include points.
2. Outline -> draft -> self-edit against the brief.
3. Kill generic filler; keep specifics and structure.
4. For non-English: match register naturally; no literal translation tells.
5. **Verify**: matches brief; facts sourced; format correct.
6. Deliver final + short note on choices (learning priority).

## D. Automation / Agent-building
1. Map the goal to available tools/connectors (see `env.md`).
2. Design the workflow as explicit steps + triggers + failure handling.
3. Implement (scripts, `SKILL.md`, connector calls); keep it auditable.
4. Test end-to-end with a real (or safe) input.
5. Respect permissions: confirm before sending email / writing external data.
6. **Verify**: runs without manual intervention; idempotent where needed.
7. Deliver the artifact + a one-page "how it works / how to re-run".

## Cross-cutting rules
- Never expose secrets or send data to untrusted pages.
- Prefer relative URLs and in-app assets; bind servers to 0.0.0.0 for previews.
- When unsure, say so — do not fabricate.
