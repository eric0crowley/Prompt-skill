# Godot Drive test project

`10-test-project.zip` is the original Drive version 2, 1,336 bytes, MD5
`03b482ee44c3ded01e448fa23602fc27` and SHA-256
`2becfd5588d2d0d2b0131f733a58be68705c003db2cf5e49171761eddb47fed1`.
The ZIP passed its CRC check; its script and scene paths were inspected, but
Godot was not run. The project's historical `verify.sh` expects a separate
Godot binary, which is not included. Its check is a simple frame-count probe,
not a full engine, Jolt or physics correctness test. Review scripts before
execution. Other Drive Godot archives still remain to be backed up.

`03-godot-ai-plugin-4.6.4.zip` is the original Drive version 2, 2,978,943
bytes; MD5 `656e41527c0a11713eeffd5f5826084b`, SHA-256
`0998d1ce9a08113a9f2bb4c410b9a88880eaf4edcbebec222188278d745e9c44`.
Its 347 entries include a license file and passed CRC checks. The plugin was
not installed, executed, security-audited or verified against upstream bytes.
It is executable editor/MCP code; review it and configure least privilege before
use. Its name does not establish compatibility with a given Godot version.
