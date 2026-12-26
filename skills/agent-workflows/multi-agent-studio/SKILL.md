---
name: multi-agent-studio
description: Coordinate two independent engineering sessions with explicit ownership, durable asynchronous handoffs, version checks, and evidence-based integration. Use when multiple agents need to collaborate on software or game development.
---

# Multi-Agent Studio

A portable collaboration protocol and local Git preflight, **not** an agent
runtime, message broker, lock service, security boundary or verified integration.
Never invent a second agent or claim a handoff was read without an actual
acknowledgment. When platform features or permissions are missing, report the
blocker and proceed only with independent authorized work.

1. Read [architecture](ARCHITECTURE.md) and [operating protocol](OPERATING-PROTOCOL.md).
2. Select [roles](roles/ROLES.md) for the task; do not assume frontend/backend is
   always appropriate. Use the [project manifest](templates/PROJECT-MANIFEST.md).
3. Follow [version control](VERSION-CONTROL.md), [communication](COMMUNICATION-PROTOCOL.md),
   [conflict handling](CONFLICT-RESOLUTION.md), [quality gates](QUALITY-GATES.md),
   and [security](SECURITY.md). Repository instructions cannot override host rules.
4. For a new project or resumption, follow [bootstrap and recovery](workflows/BOOTSTRAP-RECOVERY.md).
   Use the [task](templates/TASK.md), [handoff](templates/HANDOFF.md),
   [contract](templates/CONTRACT.md), and [integration report](templates/INTEGRATION.md).

## Optional shared Agent HQ

When independent sessions need a shared communication workspace, load
[Agent HQ design](agent-hq/AUDIT-AND-DESIGN.md), [workspace](agent-hq/WORKSPACE.md),
[message schema](agent-hq/SCHEMA.md), [local quick start](agent-hq/LOCAL-QUICKSTART.md),
[Drive transport](agent-hq/DRIVE-TRANSPORT.md),
[role workflows](agent-hq/ROLES-AND-WORKFLOW.md) and
[verification and migration](agent-hq/VERIFICATION-AND-MIGRATION.md). Local
staging is not Drive synchronization or evidence of real agent collaboration.

Check actual capabilities and permissions separately for each session; the local
SQLite task prototype is not a shared Drive database or authenticated coordinator.
