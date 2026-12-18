# Lumi — Project State

Checkpoint date: 2026-12-18.

## Goal and user direction
Build a beautiful, clean, professional and simple Android video compressor, inspired by Proton but with important features retained. Core interaction: select video, tap one action, engaging progress, clear result. User instructed to maximize graphical/UI polish, architecture, engine quality, error handling, and all in-environment testing before handing over an APK for real-device testing so the project does not enter a repetitive broken-APK test loop.

## Audit protocol loop (user: "repeat until two consecutive rounds find no new errors")
- Round 1 -> 0.4.1, round 2 -> 0.4.2 (12 findings), round 3 -> 0.4.3 (8), round 4 -> 0.4.4 (4). Stop condition NOT met yet; next is round 5.

## Current build (`Lumi 0.4.4-beta`, `versionCode 9`) — audit round 4
- HEAD `7085640` (on `794b222`). Patch `Lumi-audit/final/audit-r4.patch`, 6 files +247/−5.
- APK `/home/user/Lumi-delivery/Lumi-0.4.4-beta.apk`: 9,947,043 B, SHA-256 `199c11b3d2d17993eed448ff2d399318d235bb8d20ea8cc7a7f393115a4ae03b`, same cert. Drive `1CM9NjHC3SfTHZc0D9VRu0XC1Ti4pzVlC`. It is smaller than 0.4.3 only because of incremental-packager free space; all entries are identical except classes3.dex (+848 B).
- Source ZIP SHA-256 `bc60630cf5a64e10e5e932842fd43bf6ba5393fad2e6f1f5cda3cf1ed3b3672f` (Drive `1C52EoO6PHtEukXoISFGtBZcYs9iNZTtS`). Evidence ZIP SHA-256 `0565afcc25e849e4861a07a9e9057b15bd6d69525a2fb0721e63d0693fade29c` (Drive `1AlIeLJ9EUjVf7bU9zhhygn7k6ZeqhMqo`). Report Google Doc `1v6-CJpSLbRX0L8uC4CYVy3fqiZnVkx4z5DjowJXoCSI`.
- Fixes:
  - R4-1: an error with no UI listener posts a result notification from `publishSnapshot`.
  - R4-2: the TARGET overshoot banner says "دوگانه" only when passCount > 1.
  - R4-3: `releaseOtherPersistedGrants` keeps only the current pick's persisted grant.
  - R4-4: a SecurityException in the retriever or extractor yields `VideoInspector.PERMISSION_DENIED_MESSAGE` instead of a corrupt-file or no-video-track message.
- Verified: 66 tests in 9 classes, mutation check (4/4), aapt/apksigner, screenshots in `v044-screenshots`.
- Toolchain notes: `final_verify.sh` includes AuditRound4RegressionTest. The VisualRender output directory is `v044-screenshots`.

## Previous build 0.4.3-beta (versionCode 8) — superseded
- HEAD was `794b222`. APK SHA-256 `cc782709d26f28c7ffe9a894460dace956fc09d044b3e900025a530fc73c4e77` (Drive `1FItWTYI09BaGzBEL4-uSuxmRGO0DFn1M`). Source `1pUbEXla3Whum5StJ0dMhkBdSX3Wni36z`, evidence `1E3vhIccJBFpg6kOCzEB2-FmK0ZMy4zHh`, report `1fj-igo2VBU-aojGQPhlF4I1Oe0j9EDT-HXBgWsKaC2o`. Fixes R3-1..R3-8 are described in `STATE-v7-archive-0.4.3.md`.

## Previous build 0.4.2-beta (versionCode 7) — superseded
- APK SHA-256 `0f36553b0467a22ab8977c4f671c034cbcd849cb5db17eb0c4e84d06095997ee` (Drive `1FMwkIjDpo5VdrQoZsLfrNZFpHhmxg8sm`). Source `1U5fjJz5rCpofTPvYSQy78MWzsEDhicFo`, evidence `1ev_vHeFtPFwathoM5a7H2a6YTWZtgVrh`, report `1F6B5ve_OavhwYdOWfBHVCtkAdRknWMOF`. Full description in `STATE-v6-archive-0.4.2.md`. Its commit IDs are stale; the real one is `997e4ce`.

## Previous build 0.4.1-beta (versionCode 6) — superseded
- APK SHA-256 `71405ce3844ba08f7434568ffe727fb994f800992fbf26c6bd78aeff01160696` (Drive `1qG93k8YkPYtieCIkLUrdeKTl55RSCUCh`); source `16ZQGentZ9QWFmJdN8T_AgwN4yBxDehVk`; report `1efdWx0n_JvZkG2zd3n2-VB6TBremdC9S` (contains date/commit-count errors, corrected in 0.4.2 report). Full description in `STATE-v5-archive-0.4.1.md`.

## Previous build 0.4.0-beta (versionCode 5) — superseded
- APK SHA-256 `8816aef4c14c43cdc5f59c6a25e6062bada4092b0c064a4d8572546c542d1919` (Drive `1UEBczaMNynl4IgbYCTBkBD8axw85rall`); source `1auypAC_RS8SN8k_r10bX4Uqr7lh32Go3`; evidence `1aMjiCU5cmDOvOxqrmWbb3qDTD2p26GCb`; report `1JOBE-W7mcL8ocMT3P1BMLR6vGHyEmA12`. Full previous description in `STATE-v4-archive-0.4.0.md`.

## Prior prototypes & Proton / benchmark archives
- Drive project folder: https://drive.google.com/drive/folders/12qSxBI4s_xPEFPYdIl-vIxCtf0Eo_rzn
- Prior STATE archives: v2 `1gqnA3NfjXjulNf_KkBHtOxvjA4DlR_gf`, v3 `154XIyA3s3o6WAyosAXF17vs91ZcdGtDq`.
- `0.3.0` APK (`11sE323jqNT4IhQlbuTV-7QOVNLXUoxyS`) & source (`1B8auWH6iK9-CdyCPeGH2Tvj55Hr4dXEM`); `0.3.1-candidate` APK (`1HhdIzlINOnHXhKuiZXVglnxOmezWq6n4`) & source (`1OqaEPFHSAe7k_c87G6lh_5iAsYtDwrF5`).
- Proton 3.4.1 static analysis (`1zb11eiA77cyiJY4yEDi6E0iQ5YTJ5TvQ`, `1W9auiIS1MO0J2QSZ4vvrRJMBzueHzqJQ`, original APKs `1tntkaKOXmDb6O21KP6ndz6k5CU10noPH`), BBB surrogate (`1RunOrkQVSBe1IP5y4moSF_QsjhY8MDTo`), eval-v1 protocol & Xiph x264 outputs (`1O6oexPR_F7pK_0aumm_VLDbY163VgM0Q`, `1X6acWpdRiwcVHxwB83eGnWrYcqVVm9gi`, `1B7mSJtMYPVNIdWy0JHumzQya2FChPqRx`).

## Next
1. Audit round 5 (same protocol). The loop stops only after two consecutive rounds with zero new findings.
2. User real-device test of the latest APK with the checklists in the 0.4.2 and 0.4.3 reports. On failure, ask for the exact Persian error title/message and the phone model.
3. Tune MediaCodec coefficients and fallbacks from real-device feedback. Add a release keystore and R8 for 1.0.0 only with user authorization.
