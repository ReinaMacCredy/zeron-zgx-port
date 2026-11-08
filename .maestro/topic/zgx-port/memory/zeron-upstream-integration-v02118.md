---
name: zeron-upstream-integration-v02118
description: "v0.2.118 RELEASED 2026-10-24 on fbb184cd (reina main + tag + GitHub release Latest); iOS split-root route fix; harness codex tests; iOS test gotchas"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-23T23:14:07.130Z
---

Integration branch merged main twice (iOS parity f6dca4a4, then 391becb0), main fast-forwarded to b4017cfd and pushed to `reina` 2026-10-24. First dry run went red on rust-tests (harness codex catalog tests still pinned the old 9-model list; the shared proto list now has 8, gpt-6.1-sol first; upstream never changed its harness list) and fbb184cd fixed them; tag v0.2.118 pushed by sha on fbb184cd, release published Latest with 8 assets. Run `cargo test -p zeron-harness` locally on catalog changes (local-only reds there: acp Antigravity skill count, claude shared-skill collision, version-probe timing; all green in CI). Notes: `.maestro/topic/integrate-v02118/resolutions.md` (13 owner decisions) and `main-merge.md` (per-file Rust/Swift calls). iOS policy: fork tab bar, accessory, SessionTitleView and model menu kept; upstream one-row bottom bar (#967) and ModelPickerViewController sheet dropped (file left unreferenced); Cloud, error-card Log in, delete, iPhone Duo kept.

**Why:** the merge looked green on Rust + iOS build, but the full iOS UI sitting caught a real regression: upstream #942 roots iPhone in SplitRootController, so fork debug routes casting the root to MainTabController (`tasks:`, `page:`, `doc:`, `whatsnew`) silently did nothing; all 14 TasksFlowTests failed. Fixed in b4017cfd by taking the split's `.compact` tab shell.

**How to apply:** on the next upstream iOS merge, run the full ZeronUITests sitting, not only build-for-testing. Run tests with `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer` and `-xctestrun target/ios-dd/Build/Products/Zeron_iphonesimulator27.0-arm64.xctestrun`: the default xcode-select is Xcode-beta, whose runner hangs before connecting. Do not wrap the sitting in a `timeout` shorter than ~1h: killing xcodebuild leaves the xcresult unfinalized (only Data/Staging). Homebrew cargo shadows rustup for the iOS core build; build the core with `/opt/homebrew/opt/rustup/bin/cargo` and pass `ZERON_SKIP_CORE=1 ARCHS=arm64 ONLY_ACTIVE_ARCH=YES`. Known red on main: VoiceFlowTests x2, TransitionTourTests x2 (chat-cjk below the fold), testWallpaperSettings, LiveStackTests (needs live edge). Related: [[zeron-upstream-integration-v02114]], [[zeron-public-repo-releases]], [[zeron-ios-trees-time-of-day-flake]].
