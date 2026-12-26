# Version control and preflight

Follow the host's branch and permission rules before any generic Git workflow.
In environments permitting isolated branches, use separate approved workspaces;
this is a suggestion, never authority to create or switch branches. Do not push
or merge into other branches unless explicitly authorized and allowed by the host.

Fetch the approved remote ref if authorized, then immediately run:

```sh
python -m tools.studio_preflight --repo . --base refs/remotes/origin/main
```

By default the utility does not fetch, contact the remote, modify files or
establish that the tracking ref is current. Optional `--verify-remote` reads the
corresponding *configured* remote branch with `git ls-remote` and compares its
observed tip to the local tracking ref; use it only with a trusted remote and
permitted network access. It does not fetch or update any ref. A mismatch exits
1; an unreachable or missing remote exits 2. It verifies no authentication,
branch permissions or actor identity. Its report is a non-atomic snapshot of local Git state.
`locally_ready` means Git-visible status was clean, HEAD equaled that locally
stored ref, no listed Git operation was detected, and HEAD was not detached.
Ignored files, submodule nuances, concurrent writers, permissions, branch
protection, tests, remote changes after fetch and actual agent identity are not
verified. A fetch or remote read followed by this check does not lock the remote: recheck the
exact base/head immediately before integration and use service-side protections.

Exit 0 = local checks passed; 1 = not locally ready; 2 = unavailable/invalid.
For shallow history, differing SHAs return `unknown_shallow` rather than an
ancestry claim. An ahead branch may contain valid work; it requires review, not
a reset. Do not automatically clean, rebase, reset, force-push or resolve.
