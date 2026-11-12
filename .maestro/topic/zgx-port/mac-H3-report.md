# Lane H3 report (item 4b: Try again after an outside shutdown shows no picture)

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. Dev 74 (zgx) / Dev 82 (gpui). Simulator `laneH3-dev74` (5A43167D-5398-4A43-BACC-0A46EB08AE3F, iPhone 17, iOS 27.0). `$S` = this session's scratchpad, `$S/h3`.

## Cause (confirmed on the real hub, expo-device-hub 0.12.0, before any engine change)

The hub's serve-sim keeps one in-process capture session per simulator UDID (`B4` map in `vendor/serve-sim/dist/middleware.js`, class `o5`, made on first stream request by `Sv(udid)`). Only two things close it (`t0(udid)`): `POST /vendor/serve-sim/grid/api/shutdown`, and a stale sweep (`W4`) that runs on list-style serve-sim routes (`/api`, `/grid/api`, `/ax`, `/appstate`, ...) and only while the device is listed shut down. A `xcrun simctl shutdown` from outside kills the capture's video but leaves the session in the map. Try again (engine `open_as`: hub `POST /api/devices/boot`, then `grid/api/start`) boots the simulator and returns ok, but `grid/api/start` only boots and writes the state file; the next `stream.avcc` reuses the dead session: it writes the session's last JPEG (the seed, the "one frame") and subscribes to a capture that never sends again. An engine restart restarts the hub process, so the map is empty and a fresh session streams: that is why a restart "fixes" it.

Standalone hub on port 47931 (`$S/h3/cycle.sh`, curl, 12 s of `stream.avcc` per probe):
- first open: 118,784 B at 3 s, 467,165 B at 12 s (live)
- `simctl shutdown`, then boot + start (Try again): 118,784 B at 3 s, 122,778 B at 12 s; again: the same (dead: seed only)
- `simctl shutdown`, `POST grid/api/shutdown` (answers 500 "Unable to shutdown device in current state: Shutdown", but frees the session first), boot + start: 348,160 B at 3 s, 622,821 B at 12 s (live)
- a stream held open across shutdown + release + boot + start: 499,712 B at 3 s, 540,672 B after the reopen, 540,672 B 10 s later (dead, connection never closed). So a reader the engine keeps across the reopen must also reconnect.

Not used as the release: the list-style routes' `W4` sweep. It SIGTERMs any other process recorded in the shared `$TMPDIR/serve-sim/server-<udid>.json` whose device is shut down, which can be another Zeron's hub (other Devs, Reina's app).

## gpui had the same bug (Dev 82, pre-fix bundle built 15:02 by H2, launched with `open` and no rebuild: `$S/h3/dev82-nobuild.sh`)

gpui's picker Start calls the same `OpenHubDevice` (boot defaults true, `device_panel/mod.rs` `open_device`), so it runs the same engine `open_as` path. On the real hub:
- Open laneH3-dev74 (booted): picture, 24 draws in 5 s (`shots/macH3-4b-gpui-before-open.png`).
- `xcrun simctl shutdown`: 0 draws in 5 s, the last picture stays, no stopped line (gpui has none). Recovery in gpui: More device actions > Close device panel, Device, "Start laneH3-dev74".
- After Start: simulator Booted, 1 draw in 10 s. `xcrun simctl launch ... com.apple.Preferences` on it: 0 draws in 5 s, the panel still shows the old home screen at 15:26 (`shots/macH3-4b-gpui-before-reopen-frozen.png`). Same bug as zgx.

## Fix (engine, `crates/engine/src/device_hub/mod.rs`)

Commit 9ffb94e60 (branch mac-stretch, not merged, not pushed). Only `crates/engine/src/device_hub/mod.rs`.

- `open_as`, the boot branch for iOS (`!device.booted && params.boot`): before `client.boot`, `client.shutdown_simulator(udid)` with its result ignored. It frees the hub's dead session (`t0`); on a simulator that is already off, simctl answers 500 after that. It runs only when the engine lists the simulator as not booted, so it never powers off a running one.
- After boot + `attach_stream`: `resume_streams` scoped to that device's key relinks the readers the engine still holds (reset feed, fresh `stream.avcc`), because a connection held across the shutdown stays open and dead.
- `reattach`'s origin/`hub_slot` guard around `streams.resume` moved into `resume_streams(host_id, origin, scope)`, which both callers now use (no copied guard).

## Proof

Test `device_hub::tests::reopening_a_simulator_shut_down_outside_zeron_streams_live_again`. The fake hub gains the real hub's behaviour: `POST /test/outside-shutdown` marks it not booted and kills the capture (a held `stream.avcc` stops sending; a new one sends only the seed) until `grid/api/shutdown` frees it. iOS boot now marks the fake booted. The test opens, watches, sees deltas, shuts down from outside, opens again, then asserts a new keyframe followed by a delta on the watch held across the shutdown and on a fresh watch, and that the release comes before the boot.
- Falsified: without the release, it fails at "the watch held across the shutdown gets a live picture" (mod.rs:3493). Without the relink (release kept), it fails at the same assertion (mod.rs:3494). With both: passes.
- `cargo test -p zeron-engine --lib device`: 164 passed. `--test device_hub`: 1 passed. `--test device_routing`: 14 passed. All run with `CARGO_TARGET_DIR=$PWD/target` from the worktree root. Formatted through stdin rustfmt.

zgx Dev 74 on the real hub with the fixed engine (`target/debug/zeron-engine` 15:40 copied into `target/zgx-dev74`; zgx binary is H2's `$S/h2/ztarget/release/zeron-zgx`, whose device UI is HEAD's). Simulator `laneH3-dev74`. Dev 74's data had device setup not completed, so I walked the wizard first (toggled the hub switch to wake Continue, then Done).
- Open: seq 53 -> 77 in 5 s (`shots/macH3-4b-zgx-open.png`).
- `xcrun simctl shutdown`: the stopped line plus Try again after about 2 s (`shots/macH3-4b-zgx-stopped.png`).
- Try again: Booted at about 1 s. 15 s later, seq 126 -> 167 in 10 s. `simctl launch com.apple.Preferences`: seq 216 -> 268 in 5 s, and the panel shows Settings at 15:47 (`shots/macH3-4b-zgx-after-retry-live.png`). The picture moves. Before the fix: H2's run, one frame and frozen.

gpui Dev 82 after the fix (bundle rebuilt 15:49 with `ZERON_DEV_BUILD_ONLY=1`): open, outside shutdown, Close device panel, Device, Start laneH3-dev74, then launch Settings. The panel shows Settings at 15:50 (`shots/macH3-4b-gpui-after-start-live.png`); before the fix it stayed on the old home screen. The raw draw counts are no use on this run: about 600 per 5 s with the picture frozen, from something else drawing. The proof is the screenshots.

## Left

- A simulator shut down and booted again outside Zeron, without the engine ever listing it off, still reaches `open_as` as booted. It skips the release and would get the same dead capture. The engine cannot see that case cheaply. Not changed.
- The hub's own stale sweep (`W4`) SIGTERMs other hubs' processes through the shared `$TMPDIR/serve-sim` state. The engine already reaches it through `/ax` and `/appstate`. This is an upstream expo-device-hub hazard: noted, not fixed.
- gpui shows no stopped line after an outside shutdown; the picture just freezes. This is a gpui UX gap, not this item.

## Files touched

`crates/engine/src/device_hub/mod.rs` only. No v2 files. Not mine, uncommitted in the shared tree at the end: `apps/zgx/src/window_buttons_tests.rs`, `apps/zgx/ui/screens/device/panel.luau`, `apps/zgx/ui/tests/{appearance_frame,device_tab}.test.luau` (another lane's).

## State left behind

- Simulator `laneH3-dev74` deleted. Standalone hub (pid 33137) killed. Dev 74 and Dev 82 quit, their engines killed by pid, `pgrep` empty.
- `target/macos-dev82` now holds the bundle rebuilt with the fix. `target/zgx-dev74/zeron-engine` is the fixed engine. Dev 74 data has device setup completed.
- Scratch: `$S/h3` (scripts, logs, `mod.rs.fixed`). The running app keeps the old engine until Reina rebuilds.
