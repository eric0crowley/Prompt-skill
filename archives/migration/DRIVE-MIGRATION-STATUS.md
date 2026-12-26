# Drive to GitHub: preliminary comparison

## Current paths and LFS restore

Original package folders now reside under `archives/drive-snapshots/packages/`;
this includes the LimboAI ZIP mentioned below. The 54-row LFS inventory is
`archives/migration/DRIVE-LFS-RESTORE-INVENTORY.csv`. GitHub Actions run
52003325838 restored all 54 files from their relocated paths and checked size,
Drive MD5, and LFS SHA-256. Run 52003637567 repeated the full restore after the
inventory moved and also passed. Earlier sections preserve historical paths and
checkpoints. Drive itself was not modified.

## Latest LimboAI checkpoint

The previously missing `godot-game-development/drive-archive/07-limboai-v1.9.0-godot48.zip`
was obtained from the official LimboAI v1.9.0 GDExtension 4.8 release. GitHub
Actions run 52002911192 checked its 22,272,765-byte size, Drive-recorded MD5
`b92838d91d2b9c359226eef6a085894c` and ZIP CRC before committing it as regular
Git blob `0b325d1`. A separate download via the GitHub contents API matched the
same size and MD5 and SHA-256
`c518d61e2d9e4e8a1224eb2f92181af6ad3f4f407948db5b584e9c1cc435da53`;
all 320 ZIP entries passed CRC. This is not an independent source byte comparison
or runtime/security audit. Drive was not modified. The full permitted Drive
scope remains unreconciled. Older entries below record earlier checkpoints.

Scope: the user-designated AI Agent Skills folder, compared with the current
feature branch. This is a **partial read-only inventory**, not proof of a complete
backup or deletion readiness. The repository was verified private at this checkpoint; previously published
history may have been accessible while it was public. Existing Drive reports
excluded by user instruction remain excluded. Never place private keys,
credentials, or private data in this repository or its history.

## Evidence and gaps

- The Drive root listing returned 32 immediate entries. Its subfolders were
  listed, including one additional nested folder, but listing alone does not
  compare every file's content or detect all concurrent changes.
- REALM: 1,002 archive members were previously matched byte-for-byte to files
  included under `collections/realm/realm-skills/` with the original
  license. The original ZIP container is retained with its recorded SHA-256; the Persian
  Drive README is retained separately in GitHub. See `skills/game-development/game-scene-prototyping/SOURCE-NOTES.md`.
- Four root text files were matched by Drive MD5 metadata against the local
  Git working tree. Other root files differ or were not compared; in particular
  `STATE.md` and `MESSAGES.md` differ and must be reconciled rather than
  overwritten. Metadata matching alone is not a restored-backup test.
- A Drive folder holds a private signing-key archive. It was not downloaded,
  inspected, or copied. It must remain private and must not be deleted until
  an independently verified secure backup exists.
- New tool folders contain source, binaries, third-party assets and archives,
  including multi-hundred-megabyte parts and a package above 1 GB. They are
  not mirrored merely because related upstream projects or summaries are in
  GitHub. The connector's download limit is 100 MiB per file; ordinary GitHub
  Git blocks individual files above 100 MB. LFS or separate storage requires
  explicit selection, quota/cost and access review before transfer.
- Git LFS pilot run 51978500723 downloaded, CRC-checked, and pushed the first
  CC0 archive as LFS commit `146aa5f`. The separate restore step failed; the
  failure log was inaccessible from this environment. Fresh LFS checkout
  run 51978673200 succeeded and independently matched size, SHA-256 and
  Drive MD5. Batch run 51978845931 successfully uploaded parts 02–06
  after matching Drive size, MD5 and ZIP CRCs. Fresh-checkout restoration
  for all six passed in run 51979174636, matching Drive size and MD5.
  Mazat.zip v1 was uploaded via run 51979410089 after size, Drive MD5 and ZIP
  CRC checks. Fresh-checkout run 51979643455 restored and matched its size,
  SHA-256 and Drive MD5. A batch transfer of the 14 anatomy ZIP parts is
  completed in run 51979988486 with Drive size, MD5 and ZIP CRC checks.
  Fresh-checkout restore passed in run 51980306518. The Drive manifest and
  offline guide and separate Drive README are preserved.
  Seven Godot and two Pixelorama archives uploaded in run 51980485132 after
  Drive size, MD5 and archive checks; fresh-checkout restore passed in run
  51980679949. Further Humanoit, Walzer, Obscura and Mazat archives are
  uploaded in run 51980880255 (19 files); separate LFS restoration and
  Drive size/MD5 checks passed in run 51981531039.
  Drive remains unchanged.
- Previous large-file pilot: a GitHub-hosted runner downloaded one approximately 395 MB
  CC0 archive, checked its size and Drive MD5, and deleted its temporary copy.
  Run 51975260636 succeeded. The temporary PR input was removed and its absence
  rechecked. The file was already link-readable through inherited permission;
  Drive permissions were not changed. This is not a retained backup or a
  restore test. Other large files and LFS capacity remain unverified.
- The `05-cc0-kit.zip` version 2 matched Drive MD5. Its 104-row CSV manifest
  is preserved at `cc0-asset-inventory/`; it is an inventory, not a backup of
  the listed assets. Following the user’s confirmation of permission, the
  original ZIP and thumbnails are also retained there. Poly Haven distinguishes
  CC0 assets from example renders; the user confirmed transfer permission.
  The bundled downloader was not executed and lacks path/URL confinement.
- The `03-polyhaven-models.zip` version 2 is retained at `cc0-asset-inventory/`
  with matching Drive MD5, checked ZIP CRCs, matching manifest model sizes,
  and all four glTF file references present. Engine import remains untested.
- The `04-ambientcg-materials.zip` version 2 is retained at
  `cc0-asset-inventory/` with matching Drive MD5 and outer and inner ZIP CRCs;
  nested ZIP names and sizes match the manifest. Engine files were not opened.
- The `01-polyhaven-textures-a.zip` version 1 is retained at
  `cc0-asset-inventory/`; Drive MD5 and ZIP CRC match, and all 36 files match
  manifest names and sizes. Visual and engine import tests were not done.
- The `02-polyhaven-textures-b.zip` version 1 is retained at
  `cc0-asset-inventory/`; Drive MD5 and ZIP CRC match. Archives 01 and 02
  together match all 71 texture file names and sizes in the manifest.
- The TRELLIS `02-trellis-kit.zip` version 2 is retained in
  `skills/3d-and-assets/trellis-game-assets/` and matches Drive MD5; weights are not included. Scripts were not executed; install path and download verification
  limitations are documented there.
- TRELLIS `01-trellis-source.zip` version 2 is also retained with matching
  Drive MD5 and CRC checks, including its nested plugin ZIP. This preserves
  the Drive archive, not proof of a matching upstream revision or functioning
  GPU installation.
- Sculta kit and demo output ZIPs version 2 are retained in
  `sculta/drive-archive/`, with Drive MD5 and CRC verified. Six demo files
  match across archives. Both platform binary archives are now also retained,
  matched to Drive MD5 and checked for archive integrity, but not verified
  against upstream checksums. The standalone README is now retained.
- Godot `10-test-project.zip` v2 is retained in
  `godot-game-development/drive-archive/`, with Drive MD5 and ZIP CRC verified;
  it was not executed. The Godot AI plugin ZIP v2 is also retained with Drive
  MD5 and ZIP CRC checks, but not installed or verified against upstream;
  remaining listed Godot archives were subsequently backed up and restored.
- Two same-named folders exist in Drive and contain different items. Preserve
  identity and avoid deduplication based only on the folder name.
- Native Workspace documents previously transferred as plain text may lose
  formatting, comments, revision history or embedded objects. Binary archives,
  binaries, licenses, private material, checksums, ownership and restore paths
  must be verified separately. No assurance of full functional equivalence.

## Next steps before any deletion

1. Decide secure destination and independently verified backup for private data,
   and destination/quota for multi-gigabyte artifacts; retain excluded reports.
2. Inventory by stable identity and version; screen each item and its license;
   reconcile changed text without overwriting either side. Recheck source changes.
3. Copy authorized material to suitable storage and verify checksums, contents,
   restore and permissions. Record exceptions and evidence per item privately.
4. Present the exact deletion scope and get explicit approval only after all
   applicable verification. Moving files to trash may not free quota until
   permanently removed; do not do either automatically. No Drive writes occurred.

## Latest README checkpoint

The exact Drive README bytes for anatomy, Godot, Pixelorama, CC0, Humanoit and
Mazat were downloaded separately and matched against Drive MD5 before copying.
Their SHA-256 values are covered by the local layout test. Reconciliation is
still incomplete: the root folder was not discoverable by name in the current
connector view, and the earlier Sculta folder lookup returned 404. Do not infer
that all descendants have been checked or that deletion is safe.

## Per-file LFS restore evidence

`DRIVE-LFS-RESTORE-INVENTORY.csv` records 49 LFS paths (6,018,551,658
logical bytes), expected Drive MD5 at transfer, Git LFS SHA-256 and the
successful restore run for each. Values were transcribed from the checked-in
restore workflows and Git pointers; the layout test verifies pointers. This is
not a new Drive inventory, a fresh restore, a complete cost calculation, or
proof that sources have not changed. Restore runs checked the source MD5 and
size; Mazat's restore additionally checked SHA-256 explicitly. LFS pointer
SHA-256 identifies the Git-stored object, not an independently recorded Drive
SHA-256 for the other files.

## Root link and Rigmatik checkpoint

The user supplied the root link; a direct read returned 32 immediate entries.
The earlier Sculta 404 was caused by an incorrectly transcribed folder ID, not
proof of revoked access. Rigmatik's Drive ZIP v2 is retained at
`rigmatik/drive-archive/`; Drive size and MD5 match, 1,056 ZIP entries and
CRC were checked. The software was not run and its nested contents were not
fully security-audited. No Drive item was modified.

## Root version preservation

Six Drive root files absent from or different from repository working paths are
preserved byte-for-byte under `archives/drive-snapshots/root/` (originally
`drive-root-snapshots/`), with Drive version and
MD5 and regression tests. They do not overwrite the working documents; semantic
reconciliation remains open. Three other root documents and library analysis
matched Drive MD5. This comparison does not include the excluded XP reports or
the private key.

## Additional Drive documents

Original Sculta, REALM and TRELLIS README files and three FVED308 HTML scripts
(the current version and two archived versions) are preserved with Drive MD5
checks and SHA-256 regression tests. Scripts were not executed or rendered.

## Additional audit evidence

Four newly identified Rage QA/onboarding items and two Resana audit documents
were backed up with Drive MD5 and SHA-256 regression checks. The QA evidence
ZIP passed CRC and its 11 UTF-8 logs passed the limited heuristic secret scan;
images were not inspected. The user-excluded XP reports remain in Drive only.
Other 13 non-XP Rage items matched Drive MD5 against their existing Git files.

## Skill source version preservation

Seven of nine prompt-engineering Drive documents matched existing Git bytes.
The other two are retained under `archives/drive-snapshots/prompt-engineering-for-vibecoders/`.
The separate Arena skill Drive version is retained under
`archives/drive-snapshots/arena-agent-mode/`, without replacing the portable working skill. These are
source snapshots, not active policy or semantically reconciled versions.

## Densa/Lumi checkpoint

Read-only listing of the Lumi folder found 49 items, including a private key
ZIP which is explicitly excluded and was not downloaded. Three Densa 2.0.0
items were absent from the Git folder: source and screenshots now match Drive
MD5 and have ZIP CRC checks; APK transfer succeeded in run 51989144365; independent restore is pending. The other folder items still require individual comparison; native
Google Docs were previously exported to text only. No Drive change was made.

## Scope correction

The user objected to Densa being copied. Its three files and related transfer
workflows were removed from the branch's current tree. They remain in prior Git
history and the APK may remain in Git LFS storage; no history rewrite or LFS
server deletion was performed. A renewed root listing shows that the Lumi
folder is actually a direct child of AI Agent Skills, contrary to our earlier
statement. Its remaining files were not removed pending clarification of the
user's intended exclusion. This backup is not yet fully inventoried or verified.

## Lumi excluded by user

The user confirmed the entire Lumi folder is out of scope even though it is
a direct child of the Drive root. Its tracked files were removed from the
current branch; prior Git history and LFS objects were not purged. No Drive
files were changed. The remaining allowed scope still needs a complete
recursive comparison and a current-head restoration test.

## Fresh restore and targeted comparison

Run 51990419218 on commit 3174b53 independently restored all 49 LFS inventory
objects and checked size, stored Drive MD5 and LFS SHA-256. This confirms
those inventory objects are retrievable, not that the inventory covers Drive.
A fresh listing of Sculta, Humanoit and Pixelorama returned 5, 2 and 3 files
respectively, without further pages. All seven ordinary-file MD5s match the
current Drive listing; the other three files match current Drive MD5 against
the inventory and passed the fresh restore. The rest of the source tree still
needs a complete item-by-item comparison and change check. No Drive writes.

## New CC0 parts and LimboAI

A new Drive CC0 folder contains parts 07–11. Transfer run 51998852428
matched each current Drive MD5, size and ZIP CRC before uploading to Git LFS.
Fresh restore 51999296130 independently checked all five sizes and MD5s.
Inventory now records 54 LFS objects; earlier 49-object restore remains
separate from the five-object restore. The source's separate local material
list is not accessible in this workspace and has not been verified.
The newly created Godot folder contains the previously missing LimboAI ZIP,
but connector download failed and runner transfer 51999399149 failed at its
download stage; the file has not been backed up. Do not delete it from Drive.
Lumi, private key and XP reports remain excluded. The repo is public. No Drive
changes were made. Remaining contents have not all been reconciled.
