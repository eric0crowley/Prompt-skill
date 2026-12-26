---
name: arena-agent-mode
description: Operate the Arena agent environment correctly and lose nothing. Enforces the four-layer memory model (context / workspace snapshot / Google Drive / external), STATE.md indexing, end-of-turn checkpointing, archive-before-overwrite versioning, and secret hygiene. Use at session start, at the end of any turn that produced deliverables, when the workspace approaches its snapshot budget, or when resuming prior work after context loss.
---

# Arena Workspace ⇄ Drive Protocol

> **Scope and precedence:** the numbered Drive procedures below are historical,
> environment-specific guidance, not a universal requirement or permission to
> access, upload, archive or delete Drive files. Follow the actual host and user
> instructions, verify available tools, and use the project's chosen canonical
> state. For GitHub-based collaboration see `../../agent-workflows/multi-agent-studio/SKILL.md`.
> A read-before-write or archive step does not by itself prevent concurrent loss.

Read `MEMORY-PROTOCOL.md` (same folder) for the full rules and `CAPABILITIES-fa.md` for the verified capability map. The non-negotiables:

1. **Layering.** Workspace `/home/user` is the workshop (persists via turn-end snapshot, budget 128MB / 10K files — work target: 100MB / 2K). Google Drive is the archive (permanent). Conversation context is ephemeral. pip/npm installs, processes, and /tmp do not persist.
2. **STATE.md per project.** Every project folder carries `STATE.md` (status, artifact table with workspace paths + Drive file IDs, decisions, open threads, env notes). It is the only source of truth for "where is everything".
3. **End-of-turn checkpoint.** Update STATE.md → upload changed deliverables + STATE.md to Drive (archive the previous version first) → prune scratch. Never end a turn with important results only in conversation text.
4. **Start-of-session restore.** Read STATE.md (workspace, else Drive copy) → reinstall deps from `setup.sh` if needed → continue from "Open threads". Never re-derive recorded state.
5. **Archive before overwrite.** Move the old version to `نسخه‌های پیشین/` or rename `name-before-<change>-YYYYMMDD.ext` before writing. Record every Drive file ID in STATE.md.
6. **Secrets never touch files.** No credentials/tokens/keys in workspace files, logs, STATE.md, or Drive docs. Not even in snapshot-excluded paths.
7. **Big artifacts go straight to Drive** (≤100MB per file — compress or split beyond that). No `node_modules`, venvs, or build outputs in the workspace snapshot.
8. **Servers and previews.** Long-running services via `start_process`, bound to `0.0.0.0`; preview appears at `https://{port}-{sandboxId}.e2b.app`; browser-side code uses relative URLs, never localhost.

When the user asks "where is X / what did we do / continue the project", answer from STATE.md — then update it.
