# Environment & Connector Map

Captured 2026-11-30; cross-checked 2026-12-17. Re-probe only if a task needs
something not listed.

> Deep, empirically-verified capability map and hard limits:
> `skills/platforms/arena-agent-mode/CAPABILITIES-fa.md` (2026-12-17). Storage/persistence
> rules: `skills/platforms/arena-agent-mode/MEMORY-PROTOCOL.md`. This file stays the quick map.

## Runtime / tooling (verified present)
- python3 / python : 3.13.18
- node : v20.20.2
- npm : 10.8.2
- git : 2.47.3
- curl : 8.14.1
- jq : 1.7
- pip3 : 26.2.2
- Workspace root : /home/user

## Quick facts (verified 2026-12-17)
- Debian 13, 2 vCPU, ~1.9GiB RAM, no swap; user `user` (no root).
- /home/user = JuiceFS — persistence snapshot budget 128MB / 10K files.
- /tmp = tmpfs (RAM). playwright 1.63.0 present; no chrome on PATH.
- Missing: docker, ffmpeg, gdb/strace, rg, xxd. pip/npm installs work; apt does not.
- Outbound HTTPS works (pypi, github).

## Connectors (enabled this session)
- gmail : ENABLED — full toolset (send/read/draft/label/threads/attachments)
- google_drive : ENABLED — full toolset (files/folders/share/comments/upload/export)

## Notes
- For long-lived servers use `start_process`; bind to 0.0.0.0; the preview
  proxy is https://{port}-{sandboxId}.e2b.app.
- In-app file viewer is sandboxed (no network); use inline styles / data URIs
  for rich previews. External CDN/fonts won't load there.
- Gmail: confirm from_address against list_send_as_addresses before sending.
- Drive: list_files with q="'FOLDER_ID' in parents" to list a folder.
