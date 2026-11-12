# Lane F, sub-agent D: Device FAILs (macproof2-P3)

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. No Dev and no simulator driven. The seven variables were unset for every build and test. Luau tests were run with `scratchpad/zgx-cli-z` (5ccb0e95) and rerun on `scratchpad/zgx-cli-F` (2750660e, i18n).

## Commits

- `5c0330052` engine device hub: a publish that changes nothing is not told (`crates/engine/src/device_hub/mod.rs`, rustfmt through stdin).
- `0d347b3e2` zgx Device: idle hub listed, shut-down device, MJPEG repeat skip, engine words (`apps/zgx/src/device.rs`, `ui/device_stub.luau`, `ui/screens/device/panel.luau`, `ui/screens/device/screen.luau`, `ui/tests/device_tab.test.luau`).

## Rows

| FAIL | Result | Detail |
|---|---|---|
| U28-M3 still device repaints | **Fixed** (`5c0330052` + `0d347b3e2`) | **Owner: the engine.** `DeviceHub::publish` used `send_modify` and bumped `revision` on every call, even when the change set equal values. The input socket's screen callback re-inserts the same `DeviceScreenConfig` about once a second while a device is open, so every watcher (zgx, and gpui too) got a new state with only `revision` changed. A host-side compare would have to ignore `revision` and would leave gpui waking. Now `publish` clones the state, applies the change, and bumps `revision` and notifies only when the state differs (`send_if_modified`), as the streams sink already did. Host side: `decode_frames` skips a JPEG byte-equal to the last one decoded (the MJPEG fallback and mock), reset when an H.264 picture lands; a Turn still turns the kept picture. **Tests:** `device_hub::tests::a_push_that_changes_nothing_wakes_no_watcher` (engine; device_hub 129/129). Falsified with `changed = true \|\| …`: fails at "the same screen again is not"; restored. `device::tests::a_still_screen_s_repeated_jpeg_is_shown_once` (host). Falsified with the compare off: `left: [1, 2, 3, 4, 5, 6, 6]`, `right: [1, 4, 6, 6]`; restored. Host `-- device` 31/31. |
| U28-M14 "No simulators" after engine restart or late engine | **Fixed** (`0d347b3e2`) | The re-arm's `ListHubDevices {inspectOnly}` starts nothing, so a new engine's hub stays `idle` with no devices. The tab's phase fell to the picker, whose empty line claimed there were no devices. Now, while the tab shows and the hub is `idle` (enabled, onboarded, not outdated), the tab asks `ListHubDevices {}` once per idle spell, as gpui's panel does on its first hub (`device_panel/mod.rs` `sync` → `refresh`). Until the answer comes, the phase reads Loading "Finding devices..."; a refused list puts its words on the error line and leaves the picker with Refresh. A bound target is dropped only once the hub is `ready` (the existing `seen_live` rule), so after the list the tab goes to the picker with the device's Open row, as gpui does: a new engine has no sessions. The device is not re-opened automatically. **Tests:** `after the engine comes back with its hub idle, the tab asks it to list…` and `a hub the engine hasn't started: a refused list says why, and Refresh lists it`. Falsified with the list effect off: `:496 expected false to be true`; restored. Stub: `device_stub.engine_restart`. |
| U28-M17 frozen picture after an outside shutdown | **Fixed** (`0d347b3e2`) | While the hub is `ready` and lists the bound device `booted == false`, the stream body shows the existing `#device-stream-failed` overlay with "The device stopped sending its screen." and Try again. Try again on a stopped device calls `OpenHubDevice {chatId, hostId, deviceId, platform}`, which boots it and re-attaches the hub's serve-sim helper (`open_as` → `client.boot` / `attach_stream`), then re-streams. The button is disabled while that runs, and a refusal goes to the error line. A stream the engine ended still only re-streams. gpui has no such check: it shows the frozen frame as P3 saw, so this goes beyond gpui (listed as a default). Not covered: a booted device whose frames stop while the hub still says `live`. **Test:** `a device shut down outside Zeron says its screen stopped, and Try again opens it again`. Falsified with `stopped()` false: `:530`. Falsified with Try again only re-streaming: `:536`. Restored both. Stub: `device_stub.shut_down`; the stub's `OpenHubDevice` now replaces an existing session. |
| U28-M4 pointer mapping in a narrow panel | **Answered** (lane V `c9f3ef527`); guarded by a new test in `0d347b3e2` | `screen.luau` sizes `#device-screen` with `fit()` (gpui's `fit_device_frame`): the biggest box of the picture's shape inside the area. Box = picture, so `point()`'s fraction is the picture's. **Test:** `in a narrow, tall panel the screen's box keeps the picture's shape…` (900x760 and 520x1400, ratio within 0.02 of 196/426). Falsified with P3's shape (width clamped, height full): fails at `520x1400: false`; restored. |
| U28-M20 landscape | **Answered** (lane V `a53b7db53`) | The picture turns from the hub's `screens[key].orientation` (`display_rotation`), the box takes the turned shape, touches map back (`raw_point`), and the rail has Rotate device. Covered by V's tests and the device_tab `Rotate turns the device…` test (still green). Live rotation of a real simulator stays HAND: the hub reports `supportsPhysicalOrientation: false` and refuses the input. Steps are in mac-V-report "HAND" 6. |
| F6 (incidental) the tab hides the engine's words | **Fixed** (`0d347b3e2`) | A host action's rejection reaches Luau as a zgx `UiError`, which is userdata, not a table, so `Screen.words` fell to "Something went wrong.". It now reads `.message` from userdata too. This covers the tab, its rail actions and the float, which share `Screen.call`. **Test:** `an engine's refusal reaches the tab's error line in its own words`. The stub's `device_stub.refuse_next` rejects with a real `UiError` made by `ui.try`. Falsified with the userdata branch removed: `:573`; restored. |

Suites after the commits (pinned CLI): filter `evice` 74 passed / 1 failed, `panel` 87/0, `picker` 26/0, `stream` 7/0. The one red is `settings_in_place.test.luau:48` ("Updates lists each device's Zeron", About & updates outside the Settings nav clip). It is the known nav-clip class, in a settings file this cluster does not touch.

## Live steps for the main thread (Dev 77)

Builds are ready:
- Release host: `.maestro/worktree/mac-stretch/apps/zgx/target/release/zeron-zgx`, built at 20:28:57 in 3 min 28 s (incremental).
- Debug engine with the dedupe: `.maestro/worktree/mac-stretch/target/debug/zeron-engine`, built at 20:32:18 in 2 min 6 s.

Launch Dev 77 on both, without `ZERON_ZGX_MOCK`, so the real hub is used (P3's `launch-real.sh` shape). Engine `ZERON_HARNESS=mock`, dead edge.

1. **M3 idle.** Boot lane V's simulator `laneV-dev76` (`xcrun simctl boot 9EF099D3-6AB2-4555-8129-3C7D1D7DCCB4`). Open it in a Device tab. Leave its home screen still, nothing focused, and run `zeron app frames` over 10 s. Expect 0 (V measured 11, all `device_hub`). Optional: run `smoke_rpc.py WatchDeviceHub` on the Dev's port and see no item for 10 s while still.
2. **M14.** With the tab streaming, kill the Dev's engine by pid; the app restarts it. Expect "Finding devices..." briefly, then the picker with the simulator's Open row, never "No simulators or emulators were found". Repeat with a late engine: start the app without the engine, start the engine by hand later, then open a Device tab.
3. **M17.** With the tab streaming, run `xcrun simctl shutdown 9EF099D3-6AB2-4555-8129-3C7D1D7DCCB4`. Within the hub's next list, expect "Couldn't show the device's screen / The device stopped sending its screen." with Try again. Press Try again: the simulator boots and the picture streams live again, with no Power off and Start needed.
4. **F6.** If the Dev's `HOME` has no `Downloads`, press Save screenshot. The error line should read "Could not save the screenshot: No such file or directory (os error 2)".
5. **M4.** At an 806-wide window with the panel at its narrowest, tap Safari in the dock. Safari should open.

Afterwards: shut the simulator down (it stays created, V's), and quit the Dev and its engine by pid.

## Defaults taken (Reina's)

- After an engine restart the tab goes to the picker with the device's Open row. It does not re-open the device by itself, matching gpui; the new engine has no sessions.
- A device listed as not booted while its session stays shows the stream-failed line, and Try again opens it again. gpui shows the frozen frame here.

## Locale keys

None added. The existing `device.loading.devices`, `device.loading.finding`, `device.stream.failed`, `device.stream.ended` and `device.stream.retry` are used.

## Files touched

`crates/engine/src/device_hub/mod.rs`, `apps/zgx/src/device.rs`, `apps/zgx/ui/device_stub.luau`, `apps/zgx/ui/screens/device/panel.luau`, `apps/zgx/ui/screens/device/screen.luau`, `apps/zgx/ui/tests/device_tab.test.luau`. No v2 copies (`screens/device/*` has none).

## Notes

- Disk was at 10 GB free after the two builds, so nothing more was built. `scripts/gc-target.sh` found no crate over 8 GB.
- The debug test binary in `apps/zgx/target/debug` was last built with the falsified JPEG compare (restored in source before the commit). The next `cargo test --bin zeron-zgx` rebuilds it. The release binary was built after the restore.
- Not done: the float (`float.luau`) does not show the stopped line; it closes only when the session leaves the hub.
