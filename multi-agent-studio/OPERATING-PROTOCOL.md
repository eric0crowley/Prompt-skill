# Operating protocol

1. **Discover:** each session verifies repository, permissions, allowed branch,
   actual tools, state location and approved base. Record unknowns; do not claim
   features merely because the platform has a name.
2. **Plan:** coordinator records a task ID, primary owner, base SHA, expected
   paths, dependencies, acceptance criteria and contract version. Confirm
   ownership through an agreed serialization mechanism; otherwise block.
3. **Work:** avoid overlapping paths or coordinate before editing them. Check
   the actual base and working tree; follow host-specific branch constraints.
   If only one branch is allowed, serialize work or stop rather than creating a
   second branch. Shared contracts are proposals until reviewed and approved.
4. **Handoff:** record result SHA, changed files, commands, outcomes, failures,
   assumptions, remaining work and requested action. A persisted record is not
   the same as delivery or acknowledgment.
5. **Review and integrate:** an actually distinct authorized reviewer inspects
   the diff and evidence; report if none is available. Recheck the exact head and
   base, contract compatibility, conflict status and test results. Merge only
   with required user approval; a clean diff does not establish correctness.
6. **Recover:** reread live state and immutable SHAs; do not discard uncommitted
   work, overwrite others or treat a timed-out operation as having failed. Record
   actual status and blockers rather than claiming completion.

Suggested lifecycle: backlog → ready → assigned → in progress → review →
integration → verified; blocked/rework can occur at any step. These are protocol
states, not a distributed state machine or automatically enforced gates.
