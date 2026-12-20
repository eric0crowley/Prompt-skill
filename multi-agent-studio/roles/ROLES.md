# Roles: adapt to the project

- **Coordinator:** confirm scope, serialize conflicting ownership, maintain
  task/contract records, check dependencies, arrange real review and escalate
  integration decisions. This is a responsibility, not an autonomous service.
- **Client/UI or game client:** user interaction, rendering and relevant tests;
  consumes approved contracts and reports contract gaps.
- **Systems/API or game systems:** business logic, persistence, interfaces and
  tests; proposes contract changes rather than silently breaking consumers.
- **Reviewer/QA:** independently inspect changes and actual evidence when an
  appropriately distinct person or session exists; otherwise report unavailable.

One session can take multiple roles sequentially but cannot honestly certify its
own work as independently reviewed. Explicitly assign files, base revision and
handoff recipient. For a task without a client/server split choose another
non-overlapping division and document it in the project manifest.
