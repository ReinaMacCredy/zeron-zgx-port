# Lane H2 report (zgx Device, taking over lane H)

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. zgx rev d4ab8d9e (`ui.gpu_view`) confirmed pushed on `origin/zeron-fork`. Test CLI: `$S/zgx-cli-H/bin/zgx` (built at d4ab8d9e; `zgx-cli-G` predates `gpu_view`).

H's debug test `zz_laneh_debug.test.luau` moved to the scratchpad, not committed.

## Item 2: hub pushes re-asked the stream (committed 24ebc6142)

- Change: `screens/device/screen.luau` M.make: the stream effect reads a `platform` computed instead of `device()` (which read `api.hub`), so it no longer tracks the hub. H's fix, kept as found.
- Proof: `device_tab.test.luau` "a Device tab streams only while the panel shows it..." now runs `device_stub.booting` (a hub push) and expects still one `stream:` call.
- Falsification: on HEAD's tree with only the test hunk (scratch copy `$S/h2/base`), the test fails `device_tab.test.luau:348: expected 2 to be 1`; with the screen hunk, passes. All 69 `device` tests pass on HEAD + item 2.

## Item 5: device files' type errors (committed 436308a28)

- H's fixes kept as found: float.luau (edge box as `ContainerProps` set via a side helper, typed shell `set_files`, `Cursor`), device_float test (`(next(...))`), device_stub (hub `orientation` field, `hosts: { any }`, parenthesised `peek()`, typed `w`), device_tab test line 349. Panel's 950 `"rotate"` error was already gone with b371d9255 (icon type now lists `rotate`).
- Proof: `zgx check ui` (luau-lsp 1.70.1, zgx-cli-H) on a scratch copy of HEAD + this commit (`$S/h2/b5`): no errors left in device_stub, float, device_float/device_tab tests; total 1264. Panel keeps 6 errors (lines 139, 141, 183, 391, 430, 497) that predate the stretch (not in the delta's new list). `zgx test ui device`: 69 passed.

## 3D path: upstream `ui.scene3d` or our `ui.gpu_view` (Lead's question)

Read d5b65b78a and 89b0d1561: they turn on zgx-script's `scene3d` feature (`ui.scene3d`, `ui.mesh`, `ui.light`, `ui.group`, `ui.model`) pinned to zeronsh/zgx 2e2334a3 (not an ancestor of our `zeron-fork`). Its script API (`crates/zgx-script/src/scene3d.rs` at 2e2334a3) cannot draw gpui's device view:
- a material is colour/metallic/roughness/emissive/opacity only: no texture, so the live device picture (a new image each frame) cannot go on the screen mesh;
- `on_click` gives a world point `{x,y,z}`, not the screen UV a press must become for the device's touch, and nothing for move/release (a drag on the device's screen);
- its orbit is a free camera; gpui's ThreeD turns the body with springs back to front, a coast, a Duo hinge rig with two panels and a retained picture on the dim one, pinch-to-fold and hinge requests to the hub (scene3d.rs/duo3d.rs, ~5,000 lines of gpui logic);
- geometry goes through Luau tables; the device body is built in Rust already (gpui's scene3d.rs/duo3d.rs copied).
Chosen: keep the host module on `ui.gpu_view` (zgx d4ab8d9e). The two do not overlap in app code (`ui.scene3d` is for plugins); at integration the only collision is the zgx pin: our `zeron-fork` must carry upstream's scene3d commits (rebase onto 2e2334a3's line) alongside d4ab8d9e.

## Item 1: U28 3D device view (committed cf43471f8, Option-drag c53118f4f)

Read H's work: `src/device3d/{duo3d,scene3d}.rs` are gpui's `crates/ui/src/device_panel/{duo3d,scene3d}.rs` verbatim except gpui's `TouchPhase` replaced by a local `WheelPhase` and an import path; `geometry.rs` is the slice of gpui's geometry.rs they need; `mod.rs` (ThreeD: state, painter on `zgx_gpu::viewport`, pointer/wheel/pinch/restore/pose, hinge queue) and `render.rs` (gpui's metal3d shader in WGSL) are H's. `device.rs` wires `device.three_d/screen3d/pointer3d/wheel3d/pinch3d/restore3d/pose3d`, a mock iPhone Duo (`mock-duo`) with `SetHubDeviceHinge`. Luau: panel rail 3D/Flat/Restore + fold shape group + fold error, screen.luau draws `ui.gpu_view` in 3D and routes press/move/release/wheel/pinch to the host. Decision: finish all of it; nothing dropped.

Fixed on top of H: the fold error used `ui.switch(fn, fn)` (takes a table of cases), which threw on every Device tab ("bad argument #2: error converting Lua function to table", H's Dev 74 log), so 14 device tests failed; now `ui.presence`. Removed two debug `print`s from the 3D tests, and H's narration doc comments (kept three one-line whys).

Checks: `cargo test --bin zeron-zgx -- device`: 84 passed (incl. `device3d::tests::the_body_is_drawn_around_the_live_picture_and_a_press_on_it_lands_on_the_screen`, a real wgpu draw read back, and the copied gpui scene3d/duo3d tests). `zgx test ui device`: 70 passed.

Dev 74 (mock, release build from a scratch copy of HEAD + the device files, `$S/h2/src`, because the shared worktree's `src/appshots` holds another lane's half edit that does not compile):
- iPhone 17 opens in 3D: `shots/macH2-u28-3d-iphone-zgx.png`; drag off the body turns it: `shots/macH2-u28-3d-dragged-zgx.png`; Restore puts it square (`$S/h2/restored.png`); wheel orbits: `shots/macH2-u28-3d-wheel-zgx.png`.
- iPhone Duo: rail shows Closed/Book/Open/Laptop/Tent; each pose sent and drawn: `shots/macH2-u28-duo-{closed,book,open,laptop,tent}-zgx.png`.
- Frames: 10 s idle after the scene settles: 0. After a drag the scene draws at the display rate until it settles: 480 frames, all within 4 s, then none (counted each second).
- Pinch is not proven anywhere live: neither the Dev driver nor the Luau test runner can send one. Read only: zgx-script's `on_pinch` gets `{ scale = delta, local_x, local_y, ... }` (lower.rs `InputEvent::Pinch`), the field `screen.luau` passes; gpui's pinch also takes `event.delta` through `duo3d::pinch_log_scale`. As in gpui, pinch and Control-wheel fold only a Duo; on a phone the wheel orbits and nothing zooms. The brief's "wheel and pinch to zoom" differs from gpui; built as gpui does.
- Option-drag (c53118f4f): gpui's `pointer_3d` passes `modifiers.alt` as orbit, so an Option-press on the screen turns the body instead of touching. H's host read an `orbit` field that Luau never sent; now the press sends `e.alt`. Not testable headless or on the Dev (both drivers dispatch pointer events with no modifiers; held modifiers reach only keys); the host side is gpui's tested `press(.., orbit, ..)`.
- 3D default checked against gpui: `crates/ui/src/device_panel/mod.rs` sets `three_d: true` and its test "a_device_tab_opens_in_3d_keeps_its_choice_across_hiding..." keeps the choice per panel, not in settings. zgx keeps it in `ui.state("device_flat_<tab>")`, per tab, not persisted. No new setting, so no settings table row.
- gpui reference (Zeron Dev 82, real hub, the same simulator): `shots/macH2-u28-3d-real-gpui.png` (1x, light theme on that Dev); zgx Dev 74: `shots/macH2-u28-3d-real-zgx.png` (2x, dark). Sampled across the left edge at mid height: metal frame gpui 155,158,164 / 151,155,164 / 141,146,154, zgx 139,145,153 / 150,156,165 / 140,145,154; bezel gpui 15,19,24, zgx 15,19,25. Same within 1-2 levels. The backdrop differs only by the two Devs' themes. Rail difference: gpui's 3D rail also has appearance, text size, settings and camera buttons above 3D/Flat/Maximize; zgx has home, rotate, screenshot, more, then 3D/Flat/Restore. Those extra gpui tools are not part of this item; listed, not built.
- After a drag gpui's scene and zgx's are the same code (scene3d.rs): it springs toward its screen but keeps part of the turn (the settled shot `$S/h2/settled.png` after two drags); Restore squares it.

## Item 3a: the 5.7 s frame at a stream's start: same cause as item 2, fixed by 24ebc6142

Dev 74 on the real hub, simulator `laneH-dev74`, hub pushes counted with H's `hubwatch.py` (WatchDeviceHub over rpc_probe), the tab polled each 0.5 s (`$S/h2/poll.sh`, `$S/h2/reopen.sh`): close the Device tab, open a new one, Open laneH-dev74 (booted), 25 s.
| build | hub pushes in 25 s | first picture | worst app frame |
|---|---|---|---|
| with the fix | 4 | 1.3-1.9 s | 27 ms |
| fix reverted (hot-reloaded `screen.luau`) | 5,439 | 5.4 s, then frozen (seq 2 at 19 s) | 466 ms |
| fix restored | 4 | 1.3 s | - |
Cold start (Start on a shut-down simulator): Starting 0-21 s (simulator boot), Connecting video at 21.0 s, picture at 24.8 s; 13 hub revisions over the whole 44 s; the only frame over 100 ms in the session is the app's launch (frame 104, 468 ms of script for sessions/account, before the tab opened). mac-F's 5.7 s and 2.5 s frames were the loop's 66k `device_hub` writes.

## Item 3b: "No simulators" flash after an engine restart (committed dd474ec02)

- Cause (Dev 74, real hub, engine killed by pid with a Device tab showing; tab polled each 0.25 s): 0.5 s stream failed, 1.7 s "Finding devices / Starting device tools", 2.1 s **"No simulators or emulators were found on this environment."**, 3.7 s the picker's rows. The engine's `DeviceHub::list` publishes the host (ensure_ready: ready) before `refresh` lists devices, so the hub reads ready with `devices []` while the tab's own `ListHubDevices {}` is still out; the tab's Finding rule held only while the hub read `idle`.
- Fix (`panel.luau` Tab): a `finding` state true while that list is out; the picker phase shows Finding devices while idle-and-unlisted or finding.
- Proof: stub's restarted hub now behaves as the engine's (reads ready with nothing listed until `device_stub.let_list` answers); the restart test checks `#device-picker-empty` is absent before the answer. Red without the panel change on HEAD's tree (`device_tab.test.luau:499: expected true to be false`), green with; 69 device tests pass on HEAD + the commit. Dev 74 after the fix, engine killed again: 2.2 s Finding devices / Starting device tools, 2.6 s Finding devices, 3.9 s the picker's rows; no empty line (`$S/h2/poll-restart2.txt`).

## Item 4: U28-M17

### Stopped line late (committed 6bbc55cec)
- Evidence before: Dev 74, real hub, `xcrun simctl shutdown laneH-dev74` with the tab streaming: 60 s polled, zero hub pushes, frames frozen at seq 179, no stopped line (`$S/h2/poll-shut.txt`). The hub notices only on its next list (mac-F's finding holds).
- Fix (`panel.luau`, the device body): a tab whose frames stall 3 s while it shows asks `ListHubDevices {}` once per stall (per frame seq); the existing booted-false rule then shows the stopped line. A real stream sends frames all the time (~4.6/s on a still iOS home screen, `$S/h2/poll-fixed2.txt`), so a 3 s gap means it stopped. Cost: one list per stall episode; a still MJPEG screen (repeated JPEG not shown again) asks once and not again until a new frame.
- After: shutdown at 0 s, last frame 0.7 s, stopped line at 6.2 s (`$S/h2/poll-shut2.txt`, shot `shots/macH2-u28m17-stopped-zgx.png`).
- Test: the stub's `shut_down` now stays unnoticed (listed booted) until a list, as the hub; "a device shut down outside Zeron..." lets a frame land, shuts down, waits for the line. Falsified: without the ask, `device_tab.test.luau:541` fails; with it, 70 device tests pass; on HEAD + the commit, 69 (no 3D tests yet).

### Try again shows no picture (LEFT, owner: the device hub / engine, not zgx)
- Dev 74 after the stopped line: Try again re-opens (`OpenHubDevice`, boot) and re-streams; the simulator boots (simctl Booted), one frame lands (seq 1 at 22.6 s), then nothing for 37 s. The hub reports the stream `avcc: live, input: live, video: idle` throughout (`$S/h2/hub-real2.jsonl`). Closing the tab and opening the device afresh: same, one frame (seq 2) and frozen (`$S/h2/poll-after-retry.txt`). After an engine restart (which restarts the hub's helper, expo-device-hub 0.12.0), Open on the same booted simulator streams at once (seq 1 at 3.4 s, 34 at 10 s). So the hub's attached helper goes stale when the simulator is shut down outside it, and `attach_stream` on re-open does not revive its video; zgx's calls are the same ones that work after a restart. The fix belongs in the engine's device hub (`crates/engine/src/device_hub`, re-attach or restart the helper when a device it streams is found shut down) or in expo-device-hub; this lane may not edit `crates/**`. Item 2's loop no longer plays a part (4 hub pushes per open).

## Setup glyph (committed 282f6c60c, from lane I2)

I2 found the setup wizard's ready-platform card drew `check-circle` where gpui's `setup.rs` draws `icons::CHECK`. Changed to `check`; Dev 74 shot `shots/macH2-device-setup-check-zgx.png` (gpui: I2's `mac-I2/device-gpui-dark.png`).

## Commits (branch mac-stretch, not merged, not pushed)

24ebc6142 item 2; 436308a28 item 5; dd474ec02 item 3b; 6bbc55cec item 4 (stopped line); 28da03906 a type fix on dd474ec02's stub; cf43471f8 item 1; c53118f4f item 1 Option-drag; 282f6c60c setup glyph. No zgx fork commits, no rev bump (d4ab8d9e is H's and is on `origin/zeron-fork`).

## Final checks (fresh `git archive HEAD`, `$S/h2/final`)

- `zgx test ui device`: 70 passed. `zgx check ui`: no errors in device_stub, screens/device/{screen,api,float}, tests/device_*; panel's 6 pre-existing errors remain (lines 140, 142, 184, 392, 431, 498).
- Rust `cargo test --bin zeron-zgx -- device`: 84 passed, run on `$S/h2/src` whose `device.rs`, `main.rs`, `device3d/*` are byte-identical to HEAD (the shared worktree does not compile: another lane's half edit in `src/appshots`).
- Not run: full `zgx test ui` and `cargo test --tests` (the Lead's, per the brief); idle frames with a real stream showing (5 fps while a simulator streams, as gpui, which `frames` also shows at 5 fps).

## Left

- U28-M17 Try again with no picture: engine/hub owned, evidence above; also Close + Open via rpc_probe on the stale hub gave one frame and froze, so a zgx-side Close before Open does not help. Needs an engine change (`crates/engine/src/device_hub`), which this lane may not make: Lead to decide.
- Pinch and Option-drag unproven live (no driver for either).
- gpui's extra 3D rail tools (appearance, text size, settings, camera).

## Files touched

`apps/zgx/src/device.rs`, `apps/zgx/src/main.rs`, `apps/zgx/src/device3d/{mod,render,geometry,scene3d,duo3d}.rs` (new), `apps/zgx/ui/device_stub.luau`, `apps/zgx/ui/screens/device/{api,float,panel,screen}.luau`, `apps/zgx/ui/tests/{device_tab,device_float}.test.luau`. v2 files: none (the device screens have no v2 copy).

## Folders and state left behind

- `$S/h2/ztarget` (APFS clone of `apps/zgx/target`, release + debug builds), `$S/h2/src`, `$S/h2/b3`, `$S/h2/b4`, `$S/h2/b5`, `$S/h2/base-i2`, `$S/h2/final` (archives). The dcg guard blocks recursive deletes; listed for the Lead.
- `target/macos-dev82` (gpui Dev 82 bundle and data) and `target/zgx-dev74` (Dev 74 data) in the worktree.
- Simulator `laneH-dev74` deleted (`xcrun simctl delete`). Dev 74 and Dev 82 quit, their engines and hub helpers gone (pgrep empty). Dev 74's mock chat has a task "hello" I added by mistake (Dev data only).

## Incidental findings, not fixed

- `src/device3d/{scene3d,duo3d}.rs` are copies of gpui's files (about 5,000 lines). apps/zgx cannot depend on `crates/ui`; sharing them would mean moving them into a crate both use, which is a `crates/**` change.
- Copying the 3D module made `#[allow(dead_code)]` necessary on the copied modules (gpui-only paths).
