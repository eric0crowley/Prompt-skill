# Quality gates

Before requesting review, identify actual changed head and base, inspect the
complete diff, and run relevant build, unit, integration and contract checks.
Record commands, versions, exit status and limitations without secrets. For UI
or games, add applicable visual, input, performance and platform checks; if the
environment cannot run one, mark it not tested rather than passing it.

Before integration verify acknowledgment, ownership, current base/head, actual
reviewer identity and independence when possible, evidence and user approvals.
A name, green badge, preflight, commit or issue comment alone does not prove an
independent review or complete quality. Re-run checks for changed heads and any
base-dependent integration result. Treat integration and production release as
separate decisions with distinct explicit approvals when required.
