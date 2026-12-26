# Sculta Drive archives

These are unchanged Drive version 2 archives; MD5 matched Drive metadata and
ZIP CRC checks passed. The user confirmed permission for the migration.

| Archive | Bytes | SHA-256 |
| --- | ---: | --- |
| `sculta-kit.zip` | 239196 | `264bbd6b7b3fda4394aace6e8cd8bc6b0fc52f68a6a1b73dfc6308239fa13e75` |
| `sculta-demo-outputs.zip` | 94979 | `fabea8422d16673184f497b980e297c6addc254459e5b6a2ae49c516c1a7d93a` |
| `sculta-linux-x86_64-musl.tar.gz` | 6748125 | `21dab1a66b001a521b266c1b82877d50501f5e684f0ff15185d5ae989104d10d` |
| `sculta-windows-x86_64.zip` | 7083116 | `34cb428eb7bfc8f0e9391e2efd12511395beeaa3183711d9cf2ead05947faf47` |

The six demo output files are also present byte-for-byte inside the kit, but
both original containers are preserved. The kit contains example MCP configs
with placeholder paths and a historical doctor output recording an unrestricted
MCP root. Do not use those settings as a security configuration. Scripts and
outputs were not executed or independently validated here. Linux and Windows binary archives are preserved, but the executables were not
run or independently verified against upstream release checksums. The standalone
Drive README has **not** been backed up by this change. See the parent skill for independently tested scope.
