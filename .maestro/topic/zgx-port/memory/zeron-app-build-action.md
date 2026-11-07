---
name: zeron-app-build-action
description: "Project Actions build-install-mac-app-main-head and build-install-iphone-app-main-head (recreated 2026-10-25; the old build-install-main-head had vanished) builds /Applications/Zeron.app from main HEAD in a detached worktree; Zeron's first quit event always returns -128"
metadata:
  node_type: memory
  type: project
  originSessionId: 6c52d651-a880-4216-847e-d543f76e5d14
  modified: 2026-10-17T05:23:33.854Z
---

Created 2026-10-15 on Reina's request. Action id `build-install-main-head` in the zeron-fork project (spaceId da191f6a-...), copy of the command at `.maestro/topic/app-build-action/install-head.sh` (the `.next.sh` there has the final dialog text).

- Builds main's HEAD commit, not the live main checkout: a permanent detached worktree `.maestro/worktree/app-build` (do not remove it as abandoned), checked out with `--force --detach main` each run, own `target/` seeded once by APFS clone of main's `target/release`. Runs `scripts/package-macos.sh` with `CARGO_TARGET_DIR=$WT/target` (the script hardcodes `$ROOT/target/release`).
- Stages to `~/.zeron/app-staging/Zeron-<ver>-<sha>.app`, writes `swap-<sha>.sh`, starts it detached (python Popen start_new_session; the action terminal dies with Zeron). The swap asks with a dialog (Install/Later), quits, waits up to 120 s, backs up to `Zeron-previous-<ts>.app`, ditto-installs, reopens. Log `/tmp/zeron-relaunch.log`.
- Gotcha: `tell application "Zeron" to quit` ALWAYS returns -128 "User canceled": `native_quit::should_terminate` (crates/ui/src/app_menus.rs) returns NSTerminateCancel and quits later after `prepare_quit`. The old swap scripts aborted on that (2026-10-15 10:10 ac798056 swap failed this way). Ignore the exit code and wait for the process to exit; only an unsaved file keeps it alive.
- Gotcha (2026-10-17): the quit wait must use `pgrep -xf /Applications/Zeron.app/Contents/MacOS/zeron` (exact match, main process only). Plain `pgrep -f` also matched orphaned `claude` runs (ppid 1) and their `zeron mcp` children, which outlive Zeron, so the swap aborted after 120 s and Reina reopened the old app. Also: macOS pgrep hides its own ancestors, so testing it from a chat inside Zeron misses the main process; use `pgrep -a`.

- 2026-10-25: the project's Actions list was empty (old action gone); recreated as `build-install-mac-app-main-head` and added `build-install-iphone-app-main-head` -> `.maestro/topic/app-build-action/install-ios-head.sh`: detached worktree `.maestro/worktree/ios-build` (permanent, do not remove), release Xcode, Release config, `reina.xcconfig` (team 37KC5R4999, bundle com.reinamaccredy.zeron) with `personal.entitlements` (no aps-environment: Personal Team cannot sign Push), installs + launches on iPhone 00008130-000209E6140A001C via devicectl.

**Why:** Reina wants one button to rebuild the running app from main after merges; peers' uncommitted edits in the main checkout must not leak into the installed app.
**How to apply:** to rebuild the installed app, run this Action (or the topic script with ZERON_PROJECT_ROOT set) instead of hand-writing swap scripts. Related: [[zeron-sidechat-composer-tab]], [[zeron-computer-selftest-harness]].
