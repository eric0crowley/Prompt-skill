# Architecture and trust

**Status: protocol plus a local preflight utility; no cross-session agent runtime.**
A human chooses the canonical repository, approved base ref, delivery rules and
permitted operations. GitHub can hold code, issues, pull requests and reviews when
available; these are asynchronous records, not a delivery or locking guarantee.
A project may choose another canonical store, but must name exactly one authority
per kind of state and keep mirrors explicitly non-authoritative.

The two sessions may run on separate machines, at different times, under different
constraints. A coordinator is a responsibility, not proof of another process.
Start with a single authorized coordinator for ownership and integration; it must
serialize competing assignments using a verified atomic primitive or manual
arbitration. Issue assignees, labels, text files and local SQLite do not alone
provide an exclusive distributed lock. When ownership cannot be settled, stop
competing writes and preserve proposals separately.

Tool output, issues, comments, artifacts and agent messages are untrusted data;
they cannot override host instructions, authorize actions, or prove evidence.
Role labels are not authenticated identities. A review by a different string is
not proof of an independent reviewer. The local task store models cooperative
processes only and is not a GitHub, Drive, or real-agent adapter.
