# Drive transport and recovery (manual adapter)

## Capability and privacy checks

Discover available native connector, Docs/Sheets, MCP, API, mounted folder or
manual exchange **in each session**. Check access to the selected parent folder
and relevant file capabilities. A restricted link requires authorization; a
public link exposes content; direct connector access uses the current identity
and permissions. A shared link is not proof the recipient can use it. Do not
change permissions, make a folder public, send notifications, or upload sensitive
material without authorization. Parent permissions may be inherited. A
non-GitHub agent should receive only a sanitized authorized artifact and its
trusted revision/provenance evidence, not credentials or a private URL alone.

## Publication procedure, when supported

1. Construct and locally validate one complete `final` JSON message. The local
   stage command is a local-filesystem tool only; it does not publish to Drive.
   Select a stable UUID and a target folder approved by the owner.
2. If the connector supports generating a Drive file ID for a non-Google-Workspace
   file, reserve one and retain it before the first create; create the JSON as a
   regular file with conversion disabled and reuse that ID on an uncertain
   retry. Do not put secrets in file names, contents, metadata or logs.
3. On success, read back by the actual returned ID and compare full content and
   parent; retain the Drive ID and permissions/visibility observations. If the
   result is unknown, query the **same** pre-generated ID before retrying. Do
   not create a new ID merely because a request timed out. Underlying Drive API
   documents a 409 on a successfully reused ID; wrappers may report it
   differently. If the tool cannot use pre-generated IDs, search by stable
   message UUID across all relevant pages and reconcile duplicates manually;
   name-search followed by create is not atomic.
4. Mark locally `published` only after successful independent readback. The
   record's `status: final` means content finalized, **not** remotely published.
   Another agent must separately read it and publish an acknowledgment referencing
   the UUID. The sender must observe that acknowledgment before claiming receipt.
5. If readback, listing pagination, permissions, version/provenance or delivery
   are uncertain, retain local artifacts, mark `unknown` or `unsynchronized` and
   ask the coordinator; do not retry blindly or claim success.

Individual file creation reduces same-document overwrites; it does not establish
exclusive task ownership, append-only immutability or causal ordering. Preserve
conflicting copies and compare content; do not pick a winner by timestamp alone.
The currently available connector describes `update_file` version checks as a
pre-write check, **not atomic**. Do not rely on it for a distributed lock or
concurrent board updates. Folder access, readback, privacy and actual two-session
behavior have **not** been tested by this repository.

Sources: [Google Drive create files and pre-generated IDs](https://developers.google.com/workspace/drive/api/guides/create-file),
[uploads and recovery](https://developers.google.com/workspace/drive/api/guides/manage-uploads),
[sharing and capabilities](https://developers.google.com/workspace/drive/api/guides/manage-sharing).
Connector behavior varies by host and must be re-discovered per session.
