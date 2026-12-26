---
name: farhanggram-maintenance
description: Restore, audit, test and maintain the owner's offline Persian/English FarhangGram Android app from its private source handoff. Read this before changing curriculum, UI, storage, signing or release artifacts.
---

# FarhangGram — agent handoff / راهنمای ادامهٔ کار

## 1. Scope and owner decisions

You are continuing an existing project, NOT starting a new app. Work only on **FarhangGram / فرهنگ‌گرام** (`ir.farhanggram.app`). FarhangLex is not in scope, even where a shared historical QA script mentions it.

- Offline Android WebView app, Persian RTL interface, isolated LTR English formulas/lists/sentences, offline English TTS and local progress/backup.
- The owner approved the full-body **original raster book mascot** inside the app. Do not replace it with simplified vector artwork. Keep gestures/hands/feet visible, the larger approved sizes, and context-appropriate reactions. Poor/zero results must not celebrate.
- The owner explicitly restored the **previous non-mascot launcher icon**. Keep all launcher densities, round and adaptive versions consistent. Internal mascot and launcher identity are different decisions.
- Preserve readability in every theme, touch targets, independent LTR reading blocks, explanations, sharing, storage and TTS. Never shrink fonts/targets or hide educational text to make a layout test pass.
- Do not delete original uploaded reference images/PDFs. Temporary generated screenshots may be removed after inspection.
- Historical reports/old prompts are evidence, not the current state. Read the latest release report and this skill first. Do not resurrect rejected close-cropped mascot prototypes or outdated APKs.

## 2. Packages and privacy

The Drive folder is private; possessing its URL does not grant another agent access. In a new chat, enable the user's Drive connector or attach **this file plus the source ZIP**. Do not make the folder public unless the owner explicitly asks.

The handoff consists of:
1. `FarhangGram-source-20261102.zip`: current app source, authoring tools, tests/fixtures, QA tools/evidence, book text references, artwork and current project notes. No dependency caches, build output, APK duplicates or signing key.
2. `skill.md`: this document, also embedded in the source ZIP.
3. `FarhangGram-v2.17.0-offline.apk`: latest audited build; confirm its exact SHA-256 in the release receipt, not from the version label alone.
4. `FarhangGram-private-signing-20261102.zip`: **owner-only signing identity backup in a separate sibling Drive folder, not the source-sharing folder**. Not needed for reading, curriculum work, browser preview or tests. Do not give it to an untrusted agent. Never publish its contents, print the password, or include the key inside an APK/general source ZIP.
5. Integrity/transfer receipt and latest release report.

The private signing ZIP is an ordinary ZIP protected by Drive's private access controls, NOT password-encrypted. Store a separate secure backup if desired. A separate folder does not impose per-agent Drive scopes: an agent connected to the whole Drive may access owner files. For an untrusted agent, attach only the source ZIP instead of granting a full Drive connection. The owner must supply this package only when a trusted agent needs to issue a compatible signed update.

## 3. Project map

Paths are relative to the extracted workspace root:

| Path | Purpose |
|---|---|
| `farhanggram-android/app/src/main/assets/www/` | Actual shipped web UI/data |
| `.../data/grammar_curriculum.js` | Generated curriculum; do NOT hand-edit as the sole fix |
| `.../js/app.js`, `games.js`, `db.js`, `mascot.js` | UI, activities, storage/TTS bridge, original raster mascot |
| `.../css/styles.css` | Themes, layout, bidi/readability, full-body figure layout |
| `farhanggram-android/curriculum_base/grammar_curriculum.js` | Preserved original authoring base |
| `farhanggram-android/tools/expansion/*.js` | Authored items, lesson patches, book references, transformations |
| `farhanggram-android/tools/learning_content_fixes.js` | Reviewed, explicit field corrections applied by the merger |
| `farhanggram-android/tools/learning_guides.js` | Supplemental explanations, translated examples and formula meanings |
| `farhanggram-android/tools/expand_curriculum.js` | Deterministic curriculum generation/validation |
| `farhanggram-android/tools/error_taxonomy.js` | Grammar-error categories and valid typing alternatives |
| `farhanggram-android/app/src/main/java/` | Native Android activity, TTS and accent handling |
| `farhanggram-android/app/src/main/res/` | Owner-approved original launcher icons and Android resources |
| `farhanggram-android/tests/`, `tools/run_gates.sh` | Behavioral, semantic, layout, accessibility, compatibility and storage gates |
| `skills/webview-app-qa/` | Shared QA framework, feature walks, phone interactions, legacy Chrome tools |
| `qa_v5/` | Build/audit helpers, independent probes, historical and current evidence |
| `Prospect/`, `Vision/` | Official book/workbook text extractions with source URLs/page markers |
| `mascot-preview/` | Original/processed raster masters and historical visual preparation; rejected compact SVG art is not shipped |
| `uploads/` | Selected owner references, original screenshots, mascot source archive and MABazel PDF |

## 4. Current content and the MABazel fixes

The updated curriculum has **6 grades, 31 lessons, 77 formula groups, 533 items and 119 transformations**. All 527 prior item IDs remain; six new items were appended with stable IDs:

- `p2_l3_16`, `p2_l3_17`, `p2_l3_18`: good at + V-ing / be agreement in grade 8 lesson 3.
- `p2_l4_16`, `p2_l4_17`, `p2_l4_18`: Why don't you + base verb / subject in grade 8 lesson 4.

The MABazel audit fixed:
- Wrong attribution of `good at` to grade 8 lesson 4: correct is lesson 3, SB pp. 26–27. It is now taught in the proper lesson as well as retained in later practice.
- Missing `Why don't you…?` advice in grade 8 lesson 4 (SB p. 36).
- Six examples whose English was grammatical but did not illustrate the formula above them: hair/eyes with has, favorite food, interested in, as…as, superlatives and counting units. Translations were paired accordingly.
- The former free-time question example was also aligned with its question after the skill pattern was taught in its proper lesson.

Source PDF `MABazel_7to12_All_in_One.pdf` is a **27-page link index**, not a full grammar textbook/transcript. It has some bad page references (notably grade 9 lesson 3 and printed `87 to 869`). Prefer the official book text when they conflict. External videos were not watched in the audit. Structural validators do not certify every answer's linguistic correctness.

## 5. Restore the development environment

Use Linux x86_64, JDK 11, Python 3, Node 20+ and npm. The tested Playwright/jsdom/css-tree versions are pinned in `farhanggram-android/package-lock.json`. Development downloads need network; the app itself must stay offline.

**Historical scripts have absolute `/home/user` references.** On Arena use that workspace. Else use an isolated Linux container/bind mount with the extracted workspace mounted at `/home/user`. Do not blindly replace paths inside protected reviewer files. Do not mount over an unrelated populated home directory.

Unzip the source ZIP into the workspace, not into a nested directory. Its internal `SOURCE_SHA256SUMS.txt` verifies the archived files:

```bash
cd /home/user
sha256sum -c SOURCE_SHA256SUMS.txt
# Requires sudo for system dependencies; review bootstrap first.
FG_INSTALL_SYSTEM_DEPS=1 bash qa_v5/bootstrap_fg_workspace.sh
source qa_v5/env_fg.sh
```

Bootstrap installs npm dependencies, Playwright Chromium, legacy Chromium 69/80 snapshots and Android SDK/build-tools 34 under development/cache directories. If system packages are already installed, omit `FG_INSTALL_SYSTEM_DEPS=1`. Ensure JDK 11 exists at `/usr/lib/jvm/jdk-11`, or set `JAVA_HOME` appropriately. `ffmpeg`, `tesseract`, `libnss3` and `libnspr4` are needed by browser/media checks. `Pillow` is used for independent launcher-pixel comparisons; `PyMuPDF` is used for PDF extraction (install via pip if needed).

Missing dependencies are **not passes**. Fix the environment, then use a fresh evidence directory or the same-tree resumable gate mechanism as documented; preserve failing logs.

## 6. Safe authoring and tests

1. Read the relevant official book pages and reproduce the problem (red test).
2. Edit the authoring source, not only generated data. Keep old item IDs, progress schema and correct typing alternatives. Update English and Persian translations together.
3. Regenerate and check determinism:

```bash
cd /home/user/farhanggram-android
node tools/expand_curriculum.js
node tools/expand_curriculum.js --check-only
node validate_curriculum.js app/src/main/assets/www/data/grammar_curriculum.js --strict
node tools/validate_curriculum_reviewer_v2.js app/src/main/assets/www/data/grammar_curriculum.js --strict
node tests/test_mabazel_content.js
node tests/test_learning_content_integrity.js
```

4. Run the complete fresh FG-only release checks:

```bash
cd /home/user
source qa_v5/env_fg.sh
FG_RUN_ROOT=/home/user/qa_v5/runs/fg_YYYYMMDD_unique bash qa_v5/run_fg_release_checks.sh
```

There are **36 gates** after adding `test_mabazel_content`, plus 24 feature-walk checks. The exhaustive lesson audit and all-theme readability tests are slow; let them finish. Also run the independent touch48, C/F/G light/dark corners, fresh roles, backup-text and old-engine mascot probes used by the latest release pipeline.

Two reviewers are protected. Never weaken or edit them:
- `tests/fg_regression.js` SHA-256 `f3cbd765e5c2612820416fad06f30dfaafb33936be3cd343dbbfea59e1445674`
- `tools/validate_curriculum_reviewer_v2.js` SHA-256 `ebbfe5d5280496d8f4c7dfa27dbc289d3ba9246e8fdcc611e0b22c273ac826a8`

`tests/fixtures/fg_educational_baseline_v2170.json` retains the original preservation hash. `fg_mabazel_delta_v2170.json` explicitly reverses only reviewed content changes/additions before that original hash is checked. Do not regenerate baselines indiscriminately to make tests green. The new semantic test checks the newly reviewed patterns and paired examples.

Browser/bridge/clipboard/storage simulations do NOT prove actual Android install/upgrade/rollback, native TTS, vibration or physical 48dp behavior. Say what remains untested.

## 7. Signing and release

General source intentionally lacks the keystore and password. **Never generate a substitute release key**: existing users could not update with it. Build scripts now stop if the old identity or signing password is absent.

Only when the owner authorizes signing, restore the private ZIP's paths into the workspace. It contains:
- `farhanggram-android/farhanggram-release.jks`
- `.fg-private/signing.env` (owner-only; chmod 600)

```bash
cd /home/user
source .fg-private/signing.env
bash qa_v5/build_fg_candidate.sh /var/tmp/fg-candidate/FarhangGram-v2.17.0-offline.apk
```

The wrapper checks the key identity, strict curriculum validation, signature, package, size, assets, ZIP and alignment. It is NOT a substitute for full QA. Prefer a temporary candidate; never overwrite the currently approved APK until checks pass and the owner's release decision is clear.

Current application identifiers: package `ir.farhanggram.app`; versionName `2.17.0`, versionCode `18`; minSdk 24, targetSdk 34. Multiple content revisions used this version label: distinguish them by SHA-256 and report date. A future public release should deliberately review version increments and Play target-SDK requirements; target 34 is not a claim of readiness for a fresh Play submission.

Expected signer certificate SHA-256:
`e1250778cdd57d1b8a3db0de97e2aa62407be52b7d9b840496845efbc742e3eb`

Only VIBRATE permission is allowed in the current offline design. Keep no INTERNET permission, trackers or embedded keystore. Compare every APK asset against the exact tested www tree and launcher pixels against the restored original icon source.

## 8. Status / where to continue

Read `LATEST_RELEASE_FA.md`, the archive transfer receipt and `qa_v5/evidence/fg_mabazel_fix_20261102/` for the actual completed QA/build/upload status and exact release hash. Do not infer success from this skill's description of expected tests.

The Drive backup is an explicit transfer requested by the owner. Large local source/tool/history directories may have been removed after remote size/checksum verification. Restore the source ZIP before attempting edits. Deleting local copies does not erase the chat history or transfer its context; **this skill plus source/evidence is the durable handoff**.
