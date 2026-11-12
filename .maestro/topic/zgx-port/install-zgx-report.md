# Install zgx as Zeron.app: report

Brief: install-zgx-brief.md. Base: local main 77b1805b0.

## Findings so far

- The fork already has the packaging script the brief asks for: `apps/zgx/scripts/package-zgx-cutover.sh` (committed, d898f936e / 5d0efe223). It builds apps/zgx with `--features cutover` (src/identity.rs `Build::Cutover`: bundle id `sh.zeron.app`, name Zeron, `zeron://`, app_id `zeron`, engine Production{starts: release}, migrates when release), the root workspace's `zeron-engine` in release as `Zeron Engine` (identifier `sh.zeron.app.engine`), cua-driver, ui, plugins-builtin, icon, licenses. `apps/zgx/src/identity.rs` test `this_build_is_the_one_its_features_name` pins the script's bundle id, name, feature and target dir.
- Upstream `origin/zeron/stable-zgx` `scripts/package-zgx-macos.sh` packages the `beta` feature as Zeron.app and takes a prebuilt engine; our fork split that into `beta` (beside) and `cutover` (in place), so upstream's script does not fit our features. Nothing ported from it; the fork's cutover script is the one to run.
- Signing: installed `/Applications/Zeron.app` is signed `Apple Development: reina.maccredy@outlook.com (G7APTPBM8W)`, team 37KC5R4999, hardened runtime; engine identifier `sh.zeron.app.engine`. The same identity is in the keychain (`FB9D2A2FE34C4289ADD1A2E3DA6D4FD3F31DF049`, 1 valid identity). Packaging signs with it via `CODESIGN_IDENTITY`.

- CFBundleVersion: gpui app has plain `0.2.132`; the cutover script wrote the same (dist/macos/Info.plist). After the swap both bundles sit in /Applications with id `sh.zeron.app`, and LaunchServices picks the higher version for `zeron://` and `open -b`. Ported upstream's rule: the script now writes `CFBundleVersion = <version>.9999`. Nothing in crates/ or apps/zgx reads CFBundleVersion (rg). Plugin SDK copy from upstream not needed: each `plugins-builtin/*/zeron.luau` already equals `plugins-sdk/zeron.luau` (cmp).
- The packaged app is a release cutover build: the inspect socket, App API descriptor and launch args are off (src/dev.rs `ON = debug_assertions`, args filtered under `beta`). It cannot be driven by `zeron app`/`zgx inspect`; proofs on the packaged bundle are process, port, file and screenshot evidence. UI interaction proofs (mock send, predictions row) need a debug cutover build attached to the same lab engine; each proof below says which build it ran on.
- A release cutover build owns any engine on its port (`Config::owns_every_engine`) and restarts a stale one. In the lab it is launched with `env -i` and an explicit `ZERON_IPC_PORT`, `ZERON_DATA_DIR`, `HOME`; its own folder (`$HOME/Library/Application Support/zeron`, where the migration marker goes) lands in the lab home. Real `~/Library/Application Support/zeron` did not exist at start (only `zeron-beta`, `zeron-zgx`).
- Production edge only (no dead edge possible in a cutover build). The fixture's `onboardingCompleted: true` makes the app open Main (src/main.rs `finished_in_zeron_app`), so no sign-in page is reached; nothing that opens a browser is clicked.

## Swap and rollback scripts

- `swap-to-zgx.sh [bundle]` (default `target/package-zgx/Zeron.app`) and `rollback-to-gpui.sh`, both `bash -n` clean, neither run.
- Both re-exec themselves in a new session (`nohup perl -MPOSIX -e 'POSIX::setsid(); exec @ARGV'`) and log to `~/Library/Logs/zeron-{swap,rollback}-<stamp>.log`. Proven with a throwaway probe: the detached child kept running and finished after its parent's whole process group got HUP then KILL (scratchpad detach-probe.sh).
- Pids are resolved at run time by executable path (`ps -axo pid=,comm=`), not hard-coded: today that is app 11702, engine 11743, and an `mcp` helper 3214 (`Zeron Engine mcp --chat ... --port 27654`, child of a Claude process), all three stopped. TERM, 15 s, then KILL; then the script refuses to continue if anything still listens on 27654.
- Preflight before any kill: new bundle present, id `sh.zeron.app`, `ZeronInterface=zgx`, `codesign --verify --strict`; installed app is gpui (no `ZeronInterface`); aside name free; backup name free.
- Deviation from the brief's order, on purpose: the `cp -cR ~/.zeron ~/.zeron-backup-pre-zgx-<stamp>` clone is taken after the engine has exited, so it is a consistent snapshot rather than a copy of a live store. Nothing is moved before the backup succeeds.
- If `ditto` or the post-copy `codesign --verify` fails, the gpui app is moved back and reopened.
- Both unset the inherited `ZERON_*` vars before `open`, so a chat shell's environment cannot ride into the new app.
- On any abort after the first kill, both scripts reopen whatever app sits at `/Applications/Zeron.app` (swap: only if it is the gpui one), and they log a failed `open` instead of ignoring it.
- No `.9999` copy is left in `/Applications` beside the gpui app. Rollback moves the zgx bundle to `~/.zeron-zgx-aside/Zeron zgx <stamp>.app` and runs `lsregister -u` on it; the swap's failed-install path does the same. Rollback then puts the gpui bundle back, opens it, and prints the data-restore line in the foreground and in the log.
- `"$@"` with no arguments under `set -u` is fine in macOS `/bin/bash` 3.2.57. Both scripts pass `bash -n` under /bin/bash and Homebrew bash. Unverified: whether the HEAD engine writes anything into `~/.zeron` (schema) that the 0.2.132 gpui engine cannot read; the backup is the safety net.

## Bundle

- `/Users/reinamaccredy/Code/zeron-fork/target/package-zgx/Zeron.app` (266 MB) plus `zeron-zgx-0.2.132-macos-arm64-app.tar.gz` beside it. It was built by `CODESIGN_IDENTITY=FB9D2A2F... apps/zgx/scripts/package-zgx-cutover.sh` from main 77b1805b0, then repackaged at 615c6ae6d with the same binaries. 615c6ae6d is the only commit here: the `.9999` line in the script.
- Info.plist: `CFBundleIdentifier sh.zeron.app`, `CFBundleName Zeron`, `CFBundleShortVersionString 0.2.132`, `CFBundleVersion 0.2.132.9999`, `ZeronInterface zgx`, `zeron://` scheme, `LSMinimumSystemVersion 13.0`.
- `Contents/MacOS/zeron` reports `zeron 0.2.132`; `Contents/MacOS/Zeron Engine` reports `zeron-engine 0.2.132`; the root-workspace engine was built in release. Resources: ui, plugins-builtin, cua-driver, zeron.icns, Assets.car, licenses.
- All 1636 ui/plugins-builtin files in the bundle are byte-equal to HEAD. Peers' uncommitted edits in `apps/zgx/ui` (5 files, modified 20:00) are not in it.
- Signing: `codesign --verify --strict` passes. The designated requirement is identical, line for line, to the installed gpui app for both the app (`identifier "sh.zeron.app" ... leaf CN = "Apple Development: reina.maccredy@outlook.com (G7APTPBM8W)"`) and the engine (`sh.zeron.app.engine`, same leaf). Entitlements are identical for both (plist diff empty). Team 37KC5R4999, hardened runtime, secure timestamp `12 Nov 2026 at 19:56:52`. Keychain items whose ACL trusts the old app's DR should stay readable without prompts.

## Proofs (lab only)

Lab: `target/zgx-install-lab/{home,data}`, port 27893; second fresh lab `lab2/`, port 27894. Seeded from `apps/zgx/tests/fixtures/migration/v0.2.132.json` (with `$DATA` filled in), a png, and a one-draft `composer-drafts.json`. Every launch: `env -i HOME=<lab home> PATH TMPDIR USER LOGNAME ZERON_DATA_DIR=<lab data> ZERON_IPC_PORT=<lab port> ZERON_HARNESS=mock`, binary exec'd directly (not through LaunchServices).

On the packaged release bundle:
- It starts its own engine on the lab port. Log: `engine: started .../target/package-zgx/Zeron.app/Contents/MacOS/Zeron Engine (port 27893, data .../zgx-install-lab/data)`. lsof: app pid 38619 only connects to 127.0.0.1:27893. Engine 38735 listens on 27893 plus an ephemeral local port, with outbound 443 only. Neither has anything on 27654 or any open file under `~/.zeron`. `ps -E` of the engine shows the lab HOME, data and port, `ZERON_APP` = the lab bundle, and the production edge.
- Migration runs once. First launch log: `migration: carried 90 settings and the themes and 1 drafts`, and the marker `migrated-from-zeron.json` is written in the lab home's `Library/Application Support/zeron`. Second launch on the same lab: no migration line, the marker's shasum and mtime are unchanged, and it attached to the running engine without starting one.
- Handoff pill: `shots/install-zgx/release-handoff-pill.png`, about 2 s after the window appeared on fresh lab2, reads "Moved 91 settings and 1 draft · What's new" (themes count as one). `release-after-pill.png` is the frame after it; `release-main.png` is lab1 after the pill, with the What's New 0.2.132 card and signed out ("Local").
- Opens Main, not onboarding (fixture `onboardingCompleted: true`). Never signed in, and no browser was opened.

On a debug cutover build of the same commit (`apps/zgx/target/install-lab/debug/zeron-zgx`, `ZGX_INSPECT_SOCKET=1`), attached (attach-only) to the release-started lab engine on 27893. The release build has no inspect socket, so it cannot be driven:
- The migrated draft "lab draft carried from the gpui app" sat in the new chat's composer. Added the lab repo as a project, picked Mock 1, sent: the mock agent replied (transcript rows read back by inspect). `shots/install-zgx/debug-mock-chat-reply.png`.
- Settings > General shows the Predictions group with the "Show predictions" switch (source `screens/settings/predictions.luau:73`), and the migrated switcher values (8h, 12, Ctrl+Tab cycles on). `shots/install-zgx/debug-settings-predictions.png`.
- Gotcha: the mock agent appears in the picker only with `ZERON_ZGX_MOCK=1` in the app's env (src/chat.rs); `ZERON_HARNESS=mock` alone only enables it in the engine.

- Under launchd's limit: relaunched the release bundle on lab1 with `ulimit -n 256`. It started its engine on 27893, connected, and showed Main with the mock chat that the debug build had sent (the same engine state); "Too many open files" never appeared. `shots/install-zgx/release-ulimit256-relaunch.png`.
- Not isolated by HOME: cfprefsd keys preferences by bundle id under the real user, so the lab app wrote `NSWindow Frame zeron-zgx-main = 5 5 1502 903 ...` into the real `~/Library/Preferences/sh.zeron.app.plist` (mtime 20:00:49). The other keys there are AppKit's own (`NSAutoFillHeuristicControllerEnabled`, `NSNavPanelExpandedSizeForOpenMode`, `NSOSPLastRootDirectory`). The gpui app does not use that key; after the swap, zgx's first window just opens at that frame. Left in place. No saved application state or container for `sh.zeron.app`.

Cleanup: lab app and engine pids 38619, 38735, 45983, 46034, 56618, 56627 and debug pids 39688, 43377 TERMed after checking each path; no lab process left, ports 27893/27894 free. 11702/11743 untouched. Real `~/Library/Application Support/zeron` still absent. The lab launch registered `target/package-zgx/Zeron.app` with LaunchServices, so I unregistered it (`lsregister -u`). `zeron://` and `sh.zeron.app` resolve to `/Applications/Zeron.app` before and after. Disk: 41 GB free.

## Reina should know before the swap

- The swap stops every chat on the gpui engine, including whoever runs it. Run it detached as written: `bash .maestro/topic/zgx-port/swap-to-zgx.sh` returns at once and logs to `~/Library/Logs/zeron-swap-<stamp>.log`.
- First launch carries `~/.zeron/ui-settings.json` and drafts into `~/Library/Application Support/zeron` once. Settings with no zgx home are listed under `no_home` in `migrated-from-zeron.json`.
- A released cutover build updates itself from the fork feed, but installs automatically only with `ZERON_AUTO_UPDATE`, and only a release whose bundle carries `ZeronInterface=zgx`. The debug lab window showed a "2 updates" button (`#updates-button`) I did not open (unverified what it offered).
- It owns the engine on 27654: on "Restart engine", after a sign-in sync, or when the running engine is a different build, it restarts it.
- The data backup is not restored by rollback. Unverified whether the HEAD engine writes anything to `~/.zeron` that the 0.2.132 gpui engine cannot read.
- The UI interaction proofs (mock send, predictions row) ran on a debug build of the same commit, not the signed bundle. The signed bundle's proofs are process, port, file and screenshot evidence.
- Lab leftovers to trash at will: `target/zgx-install-lab/`, `apps/zgx/target/install-lab/` (debug clone), `apps/zgx/target/package-zgx-cutover/` (release zgx build; the swap does not need it, the bundle is self-contained).

## Log
- 19:2x release engine + zgx cutover build, signed, packaged (first pass CFBundleVersion still plain: bash had buffered the script before the edit; repackaged with the built binaries).
- 615c6ae6d committed (`-- apps/zgx/scripts/package-zgx-cutover.sh` only).
- Lab proofs as above; scripts written and `bash -n` clean, not run.
