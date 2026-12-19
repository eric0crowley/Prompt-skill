# Playbook: Build the memory

Karpathy's LLM-wiki pattern, shrunk to fit a vibecoder's project. The point: knowledge is compiled once and kept current, not re-derived every session. The memory is a persistent, compounding artifact — the agent writes and maintains it, the human curates.

## Three layers

1. **Raw sources** — repo, screenshots, docs, transcripts. Immutable: the agent reads but never edits them.
2. **Memory** — agent-owned markdown, in `memory/` at the project root (or one `CONTEXT.md` for small projects):
   - `memory/glossary.md` — one word per concept, with a one-line definition. Code identifiers, UI copy, and prompts all draw from it.
   - `memory/decisions/ADR-NNN-title.md` — status, context, decision, consequences. Immutable: supersede with a new ADR, never edit history.
   - `memory/log.md` — dated session entries: what was done, what evidence closed it, what is open.
3. **Schema** — this playbook and `../SKILL.md`: the conventions that make the agent a disciplined maintainer instead of a chatbot.

## Operations

- **Set up** (first session): create `memory/`, seed the glossary with the project's core terms from the spec, write ADR-001 for the stack choice, open the log.
- **Ingest** (end of every session): new terms used → glossary; any decision made → ADR; entry in the log with evidence links. A single session may touch several entries — that is the wiki working.
- **Inject** (start of every prompt): point the agent's CONTEXT at `memory/glossary.md` + the relevant ADRs. File pointers, not pasted walls.
- **Maintain** (when contradictions surface): flag them ("this clashes with ADR-003"), propose the revision to the human, resolve with a new ADR or glossary edit. Never let two definitions of one term coexist.

## Rules

- The agent writes; the human curates. A vibecoder's context is the asset; the repo is its shadow.
- Glossary terms are mandatory vocabulary for prompts and code names. "The materialization cascade" beats twenty words of hedging.
- Log entries carry evidence ("test X passed: paste"), not vibes.
- Keep the whole memory readable in one sitting — prune stale log entries into a monthly rollup when it grows past screenfuls.
- The memory lives inside the project (versioned with it), never only in chat history. Chat is ephemeral; the wiki compounds.
