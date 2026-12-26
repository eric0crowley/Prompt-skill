# TRELLIS Drive kit

`02-trellis-kit.zip` preserves the original Drive version 2 (958,509 bytes,
MD5 `b03bb8f02787a5928ffa58a03764e908`, SHA-256
`02a0f7e9fe203d88c6ee7d0bf44fa419ef5e15bdcfcaffba4eed20531903c403`).
It contains scripts, an inventory of model files, a Persian guide, and an
example image. It does **not** contain TRELLIS source or model weights. The
separate `01-trellis-source.zip` is also retained: Drive version 2, 41,557,156
bytes, MD5 `d1581df404ad8b7f100f0174c45b137b`, SHA-256
`c4a05b4d0780b956ff15617d25277ed25807c7c28c8d0de9ce30f74e2ae621dd`.
Its 261 entries include the TRELLIS and FlexiCubes license files and an
embedded USDZ plugin ZIP; both ZIP levels pass CRC checks. This is the Drive
archive, not an independently verified checkout of any particular revision. The user confirmed transfer
permission. The guide's claims are historical and independently unverified.

**Do not run the scripts without review.** They download and execute external
code and model weights. The model download scripts skip any nonempty file,
without verifying completion or checksums. The installation script expects the
source ZIP beside itself, while the guide's example extraction sequence puts
it elsewhere. Model licensing and dependencies have their own terms. This
copy was checked for ZIP integrity and Python syntax, not executed; no CUDA,
model inference, engine import or security audit was performed.
