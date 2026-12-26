# CC0 kit inventory

`MANIFEST.csv` is the 104-row inventory extracted from the Drive
`05-cc0-kit.zip` (version 2). The downloaded 193,923-byte ZIP matched Drive's
MD5 `e9c75ebfa25ca0cc3445d8fc83fc4c12`; its SHA-256 is
`ed9c7b962d12f7133caf7d194567b052cddf65b6a5fb399c144426f687ff3fa9`.
Its original CSV member used CRLF; the repository copy uses LF. Replacing LF
with CRLF reproduces the member bytes. The original member's SHA-256 is
`659ca0779b2c0deb9f3806be599efd3c434ec5c791a45622cbccfb009aa56c8d`.
The original kit ZIP is retained here byte-for-byte. The model archive
`03-polyhaven-models.zip` is also retained (Drive version 2, 14,478,485 bytes;
MD5 `d96fa0a12c7c61f26c71abaead5279c5`; SHA-256
`2eeb19564f85decd88c71db8d368718d368949877fae9058c8c94e9ca75e25d7`).
Its 29 files match the model rows and sizes in the manifest; all four glTF
files reference members present in the ZIP. Import/rendering was not tested.
`04-ambientcg-materials.zip` is also retained (Drive version 2, 52,261,462
bytes; MD5 `a44d3eea94ec637a5b511ba726c952c9`; SHA-256
`38a479ff727010d29a200f44e1df251ee0c7322bda6338c473018149e0c17c8c`).
The four nested ZIPs match inventory filenames and sizes and pass CRC checks.
Their Blender and engine files were not opened.
`01-polyhaven-textures-a.zip` is retained (Drive version 1, 68,516,302
bytes; MD5 `4b2eaf7594b45a44053210ef1e2304e8`; SHA-256
`3f5bf55a4fb78f644c69f1295b6516d76d77d4c4e33deaf1fd432fe13cc2a9ba`).
Its 36 files match inventory names and sizes and pass CRC checks.
`02-polyhaven-textures-b.zip` is retained (Drive version 1, 64,921,956
bytes; MD5 `20be102bd137c955fe3b2658d1662edd`; SHA-256
`fd75f4de9195882e0f8eae4798ac4f4bd6350fce3966de2f43e9aab69e1c797a`).
The two archives contain all 71 texture files in the inventory with matching
names and sizes and pass CRC checks. Sizes were not checked against upstream
websites. Neither archive has been imported into an engine.

[Poly Haven's asset license](https://polyhaven.com/license) says its assets
are CC0 but excludes example renders and other website content from that
blanket grant. [ambientCG's license](https://docs.ambientcg.com/license/)
separately includes asset preview renders. The user has confirmed permission for the transfer; the ZIP and its thumbnails
are included.
The ZIP's downloader script was inspected but not run; it consumes
network-provided URLs and paths without confinement or integrity checks.
Treat outside content as untrusted. These checks do not establish a complete
Drive backup or permission to delete anything.

The ZIP contains a historical README with claims that were not independently
verified. Its instructions to run the downloader should not be followed without
review; it does not enforce safe URL or output-path boundaries.
