# Godot Drive test project

`10-test-project.zip` is the original Drive version 2, 1,336 bytes, MD5
`03b482ee44c3ded01e448fa23602fc27` and SHA-256
`2becfd5588d2d0d2b0131f733a58be68705c003db2cf5e49171761eddb47fed1`.
The ZIP passed its CRC check; its script and scene paths were inspected, but
Godot was not run. The project's historical `verify.sh` expects a separate
Godot binary, which is not included. Its check is a simple frame-count probe,
not a full engine, Jolt or physics correctness test. Review scripts before
execution. Other Drive Godot archives have not been backed up by this change.
