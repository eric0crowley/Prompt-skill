# Lumi — Project State

Checkpoint date: 2026-12-02 (Asia/Tehran; session date; system clock/other Drive logs may differ).

## Goal and user direction
Build a beautiful, clean, professional and simple Android video compressor, inspired by Proton but with important features retained. Core interaction: select video, tap one action, engaging progress, clear result. User reported Proton was better in their own test; prioritize validating and addressing the difference, not just presentation.

## Current prototype
- Lumi 0.3.0 debug APK, Android 10+, not release-ready. Balanced / higher-quality / target size, resolution and sound controls, ten-second preview, separate result playback and share. Read `Lumi-v0.3-گزارش.md` for limits.
- APK SHA256: 54ea67c72ad0caa132d5a500e8f416f68f8c6c74ca96322bd94e10e51b87a667. Source ZIP SHA256: 2a16f413198667d355634bc931fbc73abcee13980240af9719cfc224fcaf8daf.
- Previously built and 49 JUnit/Robolectric test executions passed (10 duplicate inherited test runs); no actual device/MediaCodec test by agent. Activity-bound processing; background durability missing. Target size is approximate; preview, compatibility, A/V sync, heat and performance remain [unverified] on a device.

## Proton analysis and benchmark
- Static analysis of user-provided Proton 3.4.1 build 104 APKs: FFmpeg 6.1.2, libx264; usual non-WebM command CRF 27, veryfast. Valid target-size branch uses a single-pass bitrate, not a guaranteed size. JADX has 53 errors; some key branches checked against raw DEX. See `Proton-3.4.1-analysis-fa.md` and static evidence archive.
- Independent desktop surrogate on 15.17s Big Buck Bunny: x264 CRF 27 proxy 3,168,068 bytes, VMAF 82.22; x264 ABR driven by Lumi policy 3,432,866 bytes, VMAF 80.87. Not equal-size comparison; neither was actual Proton nor Android MediaCodec; one animation sample only. CC BY 3.0 attribution in evidence report.
- User personally observed better Proton results; exact settings, file data, device and output metrics not known here [unverified]. Don't contradict or misrepresent that observation.

## Drive recovery assets
Folder: https://drive.google.com/drive/folders/12qSxBI4s_xPEFPYdIl-vIxCtf0Eo_rzn
- APK: https://drive.google.com/file/d/11sE323jqNT4IhQlbuTV-7QOVNLXUoxyS/view
- Source: https://drive.google.com/file/d/1B8auWH6iK9-CdyCPeGH2Tvj55Hr4dXEM/view
- Benchmark evidence: https://drive.google.com/file/d/1RunOrkQVSBe1IP5y4moSF_QsjhY8MDTo/view
- Proton static evidence: https://drive.google.com/file/d/1W9auiIS1MO0J2QSZ4vvrRJMBzueHzqJQ/view
- Original provided split APKs: https://drive.google.com/file/d/1tntkaKOXmDb6O21KP6ndz6k5CU10noPH/view
- Proton analysis: https://drive.google.com/file/d/1zb11eiA77cyiJY4yEDi6E0iQ5YTJ5TvQ/view
- Local paths: /home/user/Lumi, /home/user/Lumi-delivery, /home/user/Lumi-benchmark, /home/user/analysis_proton.

## Next
1. Establish reproducible comparison on same Android device and input(s), document actual settings, output size, frame dimensions, codecs, wall time, validity, perceived quality, and metrics where possible. Actual APK execution blocked in prior environment by no adb device/KVM and emulator RAM failure.
2. Use findings to improve the compression engine, target-size honesty, durable background processing and comparison UX without discarding essential settings. Verify on real device before claiming parity or superiority. Review FFmpeg licensing before bundling GPL codecs.
3. Project recovered and checkpoint created; no new release or app change in this checkpoint.

## Shared log
The XP-REPORT content exceeded connector result limits and was truncated. Do not overwrite a shared log from a partial read; pending entry is stored separately locally. Connector's version check is not atomic. Re-read the complete shared file using an appropriate non-truncating mechanism, archive, append once with the latest version, then re-read to verify.

## Evaluation and candidate checkpoint — 2026-12-02
- Product acceptance and actual-device protocol: https://drive.google.com/file/d/1O6oexPR_F7pK_0aumm_VLDbY163VgM0Q/view
- Three public-domain Xiph face/talking samples, 9 desktop x264 outputs, frame matching, VMAF, SSIM and full decode: https://drive.google.com/file/d/1X6acWpdRiwcVHxwB83eGnWrYcqVVm9gi/view ; report https://drive.google.com/file/d/1B7mSJtMYPVNIdWy0JHumzQya2FChPqRx/view . They are precompressed, converted, 10-second silent clips; NOT actual Android applications, no A/V-sync or device test. CRF and matched-ABR output sizes differ -7.36%, -7.07%, +1.83%; see evidence before interpreting quality.
- In 0.3 the metadata duration sanity check accepts a 100ms output for a 1000ms source; demonstrated with Java harness. Candidate 0.3.1 limits tolerance, but real-device tolerance remains [unverified]. It is not a compression engine or background-service upgrade.
- Candidate debug APK https://drive.google.com/file/d/1HhdIzlINOnHXhKuiZXVglnxOmezWq6n4/view SHA256 c552e20428ffdd35df6cfb656a59aaa2d94c58fb12e83db003e674b80b42d9fa; source https://drive.google.com/file/d/1OqaEPFHSAe7k_c87G6lh_5iAsYtDwrF5/view . Build succeeded; 53 JUnit/Robolectric executions, 10 inherited repeats; 4 new duration tests; all passed, zero failures/skips. Separate 10-check Java harness passed; original code failed first check. Debug certificate same as 0.3. Not device-tested; not ready for release.
- Initial combined build/tests lost final result during workspace process failure; assemble and each of seven test classes were rerun separately and finished successfully. Android SDK/JDK/Gradle in excluded `.cache` and must be reinstalled after snapshot.
- No ADB device and no `/dev/kvm`; earlier software emulator failed for RAM. Remaining roadmap includes actual device comparison, diverse sound/fast-motion/dark/portrait sources, compression-engine design and tuning, durable background service, visual UX, device QA and beta. No claim those stages are complete.
- Prior STATE exact archive: https://drive.google.com/file/d/1gqnA3NfjXjulNf_KkBHtOxvjA4DlR_gf/view . XP-REPORT shared append remains blocked due truncated connector response; pending entry separately saved as previously noted. Avoid stale overwrite.
