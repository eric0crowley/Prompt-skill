# Agent HQ message schema v1

Each message is a single UTF-8 JSON object and is intended to be immutable after
publication; responses and corrections use a new message with a new UUID and
`related_messages`, never edit history. The local checker requires exactly:

| Field | Meaning |
|---|---|
| `schema_version` | Integer `1` |
| `message_id` | Canonical UUID string, generated once per message |
| `project_id`, `task_id` | Nonempty project identifier; task identifier or `null` |
| `author_id`, `author_role` | Claimed identifiers; these are not authenticated |
| `timestamp` | RFC3339 date/time with timezone, supplied by author; clocks can differ |
| `type` | One of the event types below |
| `status` | `final` for staged messages; delivery state is separate and never inferred |
| `related_messages` | Array of other canonical UUIDs, empty unless a reply is required |
| `facts`, `assumptions`, `opinions` | Arrays of nonempty strings, distinguish confidence and interpretation |
| `evidence` | Array of `{"reference": "...", "status": "unverified|verified|failed|not_run"}` |
| `verification` | `unverified`, `verified`, `failed` or `not_run`; author assertion only |
| `task_owner`, `task_status` | Nonempty owner and lifecycle status for tasks; both `null` when task ID is `null` |
| `code` | `null` or `{"repository":"...", "branch":"...", "commit":"<full 40/64 hex>"}` |

Types: `AGENT_REGISTRATION`, `TASK_ASSIGNMENT`, `TASK_ACCEPTED`,
`PROGRESS_UPDATE`, `ENGINEERING_REPORT`, `QA_REPORT`, `REVIEW_REQUEST`,
`REVIEW_RESPONSE`, `TECHNICAL_DISAGREEMENT`, `BLOCKER`, `HANDOVER`,
`DECISION`, `TASK_COMPLETED`, `ACKNOWLEDGMENT`, `QUESTION`, `RESPONSE`.
Task statuses: `backlog`, `ready`, `assigned`, `in_progress`, `blocked`,
`review`, `integration`, `verified`, `done`.

`ACKNOWLEDGMENT`, `REVIEW_RESPONSE`, `RESPONSE` and
`TECHNICAL_DISAGREEMENT` must refer to at least one existing local message of the
same project and task. Local review checks a different author **label** and,
when the referenced message is code-related, matching repository and commit.
`TASK_COMPLETED` requires matching task/project review record with a distinct
label, claimed verified evidence and matching code revision, plus claimed
verified evidence on completion. These are syntactic/relational guards, not
proof of identity, independence, permissions or truth; a malicious caller can
forge records. Major decisions, release and destructive actions still require
actual human approval, never inferred from a field or generated label.

For code review, an exact SHA pins the asserted revision but does not prove an
artifact matches it. Verify artifact origin, hash or signed provenance as
appropriate using independently trusted evidence. If not possible, mark
unverified and block completion. Never put secrets in messages or example data.
