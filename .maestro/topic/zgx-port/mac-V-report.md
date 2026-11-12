# Mac stretch lane V report (Voice and Device)

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. Mac, mock only, never signed in, the seven variables unset for every build, test and launch. Luau tests ran with a CLI built from the zgx fork at `b95f9fde` (`scratchpad/zgx-cli-V/bin/zgx`), because the tests below use the runner's new `key_down` / `key_up`; the shared `scratchpad/zgx-cli` (rev `0f65313a`) must be rebuilt at the new rev before the Lead's full run, or the five new voice tests fail with "no method key_down".


## Item 4: a frame decoded after its stream ended (review-terra/u28-device.md D1)

- **Changed:** `src/device.rs`. A stream remembers that the engine ended its watch (`ended`); a frame decoded afterwards is still shown, but no longer removes `device_frames[key].failed`, so "Couldn't show the device's screen" and Try again stay. A new watch (Try again, a new stream, the next connection) clears `ended`.
- **Commit:** `b46ff7695`.
- **Proof:** Rust `device::tests::the_hub_and_each_stream_are_watched_again_on_every_connection`, extended: after the engine's `err`, `show` with the live generation (a late frame): `seq` 4 is published and `failed` is still "The device stopped.". Falsified: `if true || !ended` failed at that assert (`left: Null, right: "The device stopped."`); restored, 4/4 device tests pass.

## Item 5: Voice review (review-terra/u28-voice.md V1 to V5)

zgx fork commit `b95f9fde` (pushed to `origin zeron-fork`): `on_key_up(name, code)`, the physical key as a second argument (`crates/zgx-script/src/lower.rs`; types in `zgx.d.luau(.in)`, docs/scripting.md), and the test runner's `app:key_down(keys, { code?, repeating? })` / `app:key_up(keys, { code? })`. Test `a_key_let_go_carries_its_physical_code` (⌥M let go as `µ` carries `KeyM`); falsified by passing the name alone (`left: "µ/? Escape/? "`). `types::engine_objects_methods_and_fields_are_typed` is red at `0f65313a` too (`caret_rect` untyped), not from this change. Rev bump: `c31bbb174`.

App commit `1d33df303`:

| # | Fix | Test (voice.test.luau) | Falsified |
|---|---|---|---|
| V1 | The composer keeps the hold's `e.code` and lets go on the key-up with the same code; with no code on either side (a driver's synthetic key) it falls back to the letter, as before. | `dictation: the hold shortcut is let go by the key it was held with, whatever that key types then` (⌥M held as `KeyM`, let go as `µ`) | `code == "never"`: `expected "start:default" to contain "finish:1"` |
| V2 | The field's `on_blur` lets go of a key hold; `ui.window.active` going false lets go of any hold (key or button). | `dictation: the field losing focus or the app going to the back lets go of a held shortcut` | blur release removed: `... to contain "finish:2"`; window effect disabled: `... to contain "finish:1"` |
| V3 | Voice turning off clears the pending enable and invokes `voice.cancel` if the model is downloading. | `Voice turned off while the model downloads: the download stops and Dictation stays off when Voice is back` | cancel skipped: `voice.test.luau:480 expected false to be true` |
| V4 | A repeat of the hold shortcut is taken and ignored (gpui's "Auto-repeat while held"). | `dictation: a held shortcut's repeats never start another take, not even after one that failed at once` | repeat check removed: `expected 2 to be 1` |
| V5 | Settings > Voice's Shortcut row and Settings > Shortcuts' Hold to dictate row name a command that holds the dictation keys (`... is already assigned to New chat.`). | `a shell shortcut given the hold shortcut's keys while Voice was off: both pages say so once Voice is back` | Shortcuts row: `:503 expected false to be true`; Voice row: `:506` |

Found while proving V2: a timer made in an effect's run is owned by that effect and goes when it runs again. Dictation's "Dictation took too long." timer was made inside `finish()`, so a release from the new window effect would have lost it when the window came back. The timer is now made by a session-level effect on a `deadline` state; `dictation: the minute's limit ... transcribing that never ends says so` still passes.

Also found: the test runner's `app:wait` runs pending timers on, so a test that waits for `finish` passes even with the release broken (the minute's limit lets go). The new tests check `finish` after `app:frames(3)`, with no wait.

Tests by filter after the commit: `dictation` 6/6, `oice` 20/20, `hortcut` 17/17 (the Shortcuts Appshot test, red on Linux, passes here).

Not reachable from scripts: gpui also lets go when one of the shortcut's modifiers is let go. zgx never dispatches a key event for a modifier key (`map_key` drops them), so a hold of ⌘D let go as ⌘ first and D still held goes on until D is let go (or blur, or the app at the back). Real keyboard behaviour under ⌘ is HAND (U28-M11).

## Item 2: H.264 frames for Device, and item 3's landscape row (U28-M20)

- **Changed:**
  - `src/device_video.rs` (new): gpui's `h264.rs` brought over (avcC parse, keyframe gate, health and fallback table, VideoToolbox decoder), with the decoder asked for `32BGRA` instead of NV12 so the thread hands zgx RGBA (`ImageData::new`) with no YUV pass; a CPU `rotate` (gpui's `rotate_for_display`); `decode_still` for JPEG/PNG.
  - `src/device.rs`: one decoder thread per stream takes every payload in order (H.264 deltas can't be dropped; each batch shows only its newest picture). The stream asks for `codec: "h264"` on the Mac (MJPEG elsewhere, unchanged). A fallback (no description, three decode errors in a row, 3 s behind, a bad envelope) re-asks an iOS stream as MJPEG (gpui's fallback); an Android stream, which has no MJPEG, ends with "This Mac cannot decode the Android stream: <reason>." and Try again (gpui's `undecodable`). A seed (the hub's JPEG before the first keyframe) shows until H.264 does. The mock Dev's frames go through the same thread.
  - Rotation: `device.stream` takes `platform` and `orientation`; `device.orient({ key, orientation })` turns the picture at once (the last one is kept) and each after. The tab computes gpui's `display_rotation` from the hub's `screens[key]` (a screen already given on its side is shown as it comes), maps touch back (`raw_point`), and sizes its box by the turned picture. The rail's **Rotate device** (gpui's `device-rotate`, `next_orientation`) sends `DeviceInput::Orientation`; the host's mock hub keeps it, so a mock Dev turns.
  - `ui/assets/icons/ui/rotate.svg` + regenerated `ds/icon_svgs.luau`; `device.rail.rotate` in en and zh-Hans; `Cargo.toml` (macOS: objc2-core-foundation, -core-media, -core-video, -video-toolbox at the root workspace's 0.3.2 and features).
- **Commit:** `a53b7db53`.
- **Proof (Rust, Mac):**
  - `device_video::tests::the_captured_stream_decodes_to_rgba_and_a_stream_without_description_falls_back`: the iOS capture `crates/ui/tests/fixtures/device-ios-588x1280.avcc` decodes through VideoToolbox to 588x1280 opaque RGBA in colour; deltas with no description fall back (`NoDescription`); a seed never replaces a decoded picture. Falsified: BGRA readback broken (two bytes a pixel): `a picture` panics.
  - `device::tests::the_decoder_turns_pictures_and_falls_back_from_h264`: a still turns to 426x196 when the orientation changes with no new frame (`Turn`); undecodable H.264 says `fallback:NoDescription` once; JPEG after it still shows, turned. Falsified: rotation skipped, `turned on its side: ["1:196x426", "1:196x426", "fallback:NoDescription", "4:196x426"]`.
  - `device_video::tests::{the_captured_description_parses_and_a_bad_record_does_not, falls_back_after_three_failures_in_a_row_or_three_seconds_behind, a_picture_turns_as_the_device_is_held}`; `device::tests::a_frame_is_its_jpeg_or_its_avcc`. Device tests 30/30 by filter `device`.
- **Proof (Luau):** device_tab `Rotate turns the device: the picture and its box turn, and a touch lands where it shows on the turned screen` (box taller than wide, then wider after Rotate, `orient:landscape_left` sent; a drag off the turned screen's right edge lands at the device's top, `y = 0.00`). Falsified: `raw_point` identity, `expected "0.05" to be "0.00"`; aspect not swapped, `:469 expected false to be true`. Filters `evice` 66/66, `picker` 24/24, `panel` 82/82, `stream` 5/5.
- **v2 files changed:** none (`screens/panel/init.luau` untouched).

## Item 1: crates/voice in the zgx host

- **Changed:** `src/voice.rs`, `build.rs`, `Cargo.toml`/`Cargo.lock` (macOS only: `zeron-voice` by path, `block2`, objc2-foundation's `NSBundle`; `ort` pinned to the root workspace's `2.0.0-rc.13`, since rc.15 breaks parakeet-rs 0.3.8).
  - `RECORDER = cfg!(target_os = "macos")`: on the Mac `capable` is true, so the mic, the hold shortcut and the model download are live in a non-mock build, as gpui's are. Linux and Windows are unchanged (`unavailable`, nothing downloaded).
  - `dictation.start({ input })` on the Mac: the microphone's permission first, as gpui's `permissions.rs` asks it (AVCaptureDevice status; asked with a block when not determined; no purpose string = "Dictation requires the packaged Zeron app."; refused = gpui's "Allow Microphone access ... then retry."; any other status = `unavailable`). Then `zeron_voice::Session::start(<engine data>/models/parakeet-tdt-0.6b-v3-int8, input)`, polled every 30 ms: Listening, Finalizing, Final(text), Failed(why) go out on `dictation_events` as `listening`, `finalizing`, `final`, `failed`. `dictation.finish` stops the recording (transcribes), `dictation.cancel` drops the session (cancels).
  - `voice.inputs`: the Mac's microphones and the system default from `zeron_voice::input_devices` / `default_input_device`, listed on a thread (it can wait on the audio server). `voice.remove` unloads the model first (gpui's `unload`) and is refused while crates/voice is busy.
  - `build.rs` embeds `dist/macos/Info-unbundled.plist` (only `NSMicrophoneUsageDescription`) in the `zeron-zgx` binary's `__info_plist` section, as `apps/zeron/build.rs` does, so a Dev binary run outside an .app can ask. Packaged beta and cutover builds use `dist/macos/Info.plist`, which carries the same string.
  - The model download is still the host's own (same manifest, folder and checks as crates/voice's; its tests kept). The model goes to the engine's data dir: for a Dev, `<ZERON_DEV_ROOT>/data/models/...`, never `~/.zeron`.
- **Commits:** `d658f8ab0`; `c78b5e6f9` (an unknown permission status reads `unavailable`).
- **Proof so far:** compiles and links on the Mac with ONNX Runtime; `voice::tests` 4/4 (mock microphones, the manifest, the checked download, a local server). Luau voice tests unchanged and green (they run on the stub). **Not covered by a test:** the `record()` path (permission, crates/voice session, event mapping) needs a microphone; `a_build_without_a_recorder_says_so_and_downloads_nothing` now runs only where `RECORDER` is false (Linux).
- **Strings:** "Dictation requires the packaged Zeron app.", the refused-microphone line and the Android `undecodable` line are the host's English, as gpui's are (the composer shows `e.text` as given); not in zh-Hans.

## Item 6: the Codex voice call

The engine already offers it: `VoiceCapabilitiesV2`, `PrepareVoiceV2`, `OwnVoiceV2` (the session's subscription), `NegotiateVoiceV2`, `ConfirmVoiceMediaV2`, `ReportVoiceMediaV2`, `StopVoiceV2`, `CancelVoiceAttemptV2` (`crates/rpc/src/lib.rs:45-52`, served in `crates/engine/src/rpc.rs` and `rpc/voice_remote.rs`), and remote voice (`voice-client-media-v1`, already read by zgx's `voice.remote`).

What gpui's call is made of, and what zgx lacks:

| Part | gpui | zgx today |
|---|---|---|
| Session client (lease, prepare, negotiate, confirm, report, stop) | `crates/voice-session` (gpui-free; zeron-rpc, zeron-orb) | not a dependency; needs a transport adapter from zgx's `engine::rpc::Rpc` to voice-session's (gpui's is `RpcTransport`, `crates/ui/src/voice.rs:40`) |
| Media: audio, echo cancelling, WebRTC | `crates/voice-media` runs Codex's packaged WebRTC helper (resolved from the installed Codex package) and only signals SDP over a pipe | not a dependency |
| Microphone permission | `crates/ui/src/voice/permissions.rs` | now in `src/voice.rs` (`microphone::access`), reusable |
| Window controller (phase, chat, mute, stage) | `crates/ui/src/voice.rs` (635 lines) | none |
| Stage, orb, call bar, sounds, composer's voice button | `crates/ui/src/orb`, `dock_orb.rs`, the stage in `voice.rs` | none (Settings > Voice's device and style rows only store choices) |

Not built here: the engine has no mock voice runtime (`crates/engine/src/voice.rs` has none), so a call needs a signed-in Codex and its WebRTC helper, i.e. a real model run. Under this lane's rule (mock only, never sign in) nothing of it could be proven, so building it now would land unverified code. Safe default taken: inventory only. **Reina's call:** whether to port it with a proof path (a mock voice runtime in the engine, or one cheap real call named with its cost).

## Item 3: U28's Mac rows

| Row | Result | Why / evidence |
|---|---|---|
| Landscape rotation (U28-M20) | **Done** (item 2, `a53b7db53`): picture turned, box sized by the turned picture, touch mapped back, rail's Rotate device. | Rust and Luau tests above. Live simulator rotation: see "Dev proofs". |
| Floating device window | **Done** by a sub-agent of this lane, Luau only: `0ae51ae3d`, `145bdb141` (details, gpui line refs, seven tests each falsified, v2 copies changed, what is left: `mac-V-float-report.md`). The tab and the float share `screens/device/screen.luau`; Settings > Device hub's "Auto-show floating preview" row is back. Its card mounted on Dev 76 (`#device-float-area`); no float shot was taken. Left there: `deviceFloatFrame` migration (lane E's `migration.rs`), a picture-in-picture glyph, the sidecar's focus, pruning floats of deleted chats. | gpui's is an in-window floating card (`crates/ui/src/device_panel/float.rs`), not an OS window, so zgx needs no core change. |
| Wheel and pinch | **Left, part of 3D.** | In gpui they act only on the 3D viewer: `stream_view.rs:1059-1066` returns from `scroll` when `three_d` is `None`; `pinch` (`:828`) moves the Duo/3D camera. The flat screen ignores both, as zgx's does. They come with the 3D row. |
| 3D, Duo, fold and hinge | **Left: zgx can't draw a live picture on a mesh.** | gpui builds the device body procedurally (`scene3d.rs` profiles: bezel, corners) and draws the stream's CVPixelBuffer as the screen's texture (`metal3d.rs`). zgx's `ui.scene3d` has meshes and glTF, but a `ui.mesh` material is `{ color, metallic, roughness, emissive, opacity, unlit }` (`~/Code/zgx/docs/reference/3d.md:103`) with no texture from a `host:` image, and nothing updates a texture per frame. Needed first: a zgx-3d material texture fed from a host image, updated per frame (a fork change), then the device bodies. Hinge also needs `SetHubDeviceHinge` (`crates/rpc/src/lib.rs:443`) and the fold frame. |
| Tools drawer | **Left: a U28 decision to reverse first.** | gpui's drawer (`tools.rs`: app, simulator, emulator, location, permissions, push, events) calls `RunHubDeviceAction`, `GetHubDeviceDetail`, `GetHubDeviceAxTree` and watches `WatchHubDeviceAppState` / `WatchHubDeviceEvents`. U28 deliberately kept those out of a window's methods (`device::tests::an_old_engine_reads_outdated_and_one_without_devices_is_told_apart` asserts `RunHubDeviceAction` and `GetHubDeviceAxTree` are not a window's). Opening them to the window is the Lead's or Reina's call; the disk (below) also held any further host build. |

Mac run of the layer the host now calls: `cargo test -p zeron-voice --lib` (worktree root target) **18 passed**: the session coordinator with fake captures (stop, cancel, admission, load failure closing the microphone), every CPAL sample format, the pinned manifest, a cancelled download, a corrupt model refused before ONNX loads it.

**Recorded-audio proof (Mac, real ONNX, no microphone):** a WAV made with `say -o hello.wav --data-format=LEI16@16000 "Please open the settings page and check the microphone."` (3.0 s, mono 16 kHz), through crates/voice's `verify` example with the model downloaded and checked into Dev 76's own root (`.maestro/worktree/mac-stretch/target/zgx-dev76/data/models/parakeet-tdt-0.6b-v3-int8`, the folder the zgx host reads for that Dev; nothing under `~/.zeron`): `load_ms=8650 inference_ms=451 transcript="Please open the settings page and check the microphone."`, word for word. The folder holds `encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`, `vocab.txt`, `verified` (670 MB, left for the Dev proof; delete with the Dev's folder).

## Dev proofs (zgx Dev 76, `target/zgx-dev76` in the worktree, port 49876, mock harness, never signed in)

Built from the worktree: `apps/zgx` release (its `target/release` APFS-cloned from the main checkout's first), engine `target/debug/zeron-engine`. A project `target/zgx-dev76/project` (a fresh git folder) and a chat "hello mock" (mock reply).

1. **Mock hub** (`ZERON_ZGX_MOCK=1`): Device tab on the mock iPhone 17, Rotate device: the mock frame turns a quarter clockwise (gpui's `rotate90`), `device_frames` 426x196. Shots `shots/mac-V-device-portrait.png`, `mac-V-device-landscape-left.png`, `mac-V-device-upside-down.png`. **Idle 10 s with the turned tab and the Rotate button showing: "nothing ran" (0 frames).**
   - Found here and fixed (`c9f3ef527`): with a wide picture the screen box was clamped on width only (534x790 for a 426x196 picture), so the picture was letterboxed inside a taller box and a touch's fraction was taken over the black bands. The box is now the biggest of the picture's shape that fits its area (gpui's `fit_device_frame`): 534x246 landscape, 336x731 upside down. Luau `Rotate turns` and the 73 `evice` tests pass after it (the Luau panel is wider than tall, which is why the test passed before).
2. **The engine's real hub with my own simulator** (`laneV-dev76`, iOS 27.0, UDID 9EF099D3-6AB2-4555-8129-3C7D1D7DCCB4, created for this lane; the proof agents' `macproof2-P3` was left alone): the wizard installed and started the hub ("Device hub is ready."), the picker listed the simulators, Start booted mine and the tab showed its home screen. The hub's state for the stream: `"avcc": "live", "video": "idle"`, i.e. **zgx is taking the H.264 stream, not MJPEG**; `device_frames` 1206x2622 (the iPhone 17 Pro's native size). Shot `shots/mac-V-h264-portrait.png` (colours right: BGRA to RGBA order correct).
   - Rotate device on this simulator: the engine answered the orientation input with an error ("Something went wrong." in the error line); the hub reports `supportsPhysicalOrientation: false` for it. gpui sends the same input from its rail, so live landscape stays U28-M20's HAND step (rotate in Simulator.app: Device > Rotate Left, then compare picture and corner taps with gpui's tab).
   - **Idle with a live simulator is not 0: 11 frames in 10 s**, every one from `device_hub` pushes (the hub's `revision` was at 20665; one sample frame read `device_hub×118 → 1890 runs`). The engine pushes hub state about once a second while a device is open even when nothing visible changes. Not from this lane's code (U28's watch); finding for the Lead (U28-M3 asked for 0): either the engine's hub stops pushing unchanged state, or the host drops a push equal to the last.
3. Quit by `zeron app quit`, the Dev's engine stopped by pid; my simulator shut down (left created, shut down; `xcrun simctl delete 9EF099D3-6AB2-4555-8129-3C7D1D7DCCB4` removes it).

**Not done: gpui Dev 84 side by side.** A gpui Dev needs the gpui app built in the worktree (crates/ui), which the disk did not allow during most of this lane (below), and gpui has no mock hub, so its Device tab only compares against a real simulator. The visual rows of this lane (Rotate button in the rail, a turned picture) are listed for the Lead's Mac pass: open the same simulator in gpui Dev 84 and zgx Dev 76 and compare the rail and the picture.

## Disk

From about 18:50 to 19:05 the data volume had 0.7 to 1.7 GB free (other lanes and proof agents building). A `cargo check` failed with ENOSPC extracting ONNX Runtime. To make room I ran `cargo clean -p` only on my own artifacts: `zgx-script` and `zgx` in `~/Code/zgx/target` (20.4 GB) and in `scratchpad/zgx-cli-target` (0.4 GB, release), `zeron-zgx` in the worktree's `apps/zgx/target` (4.0 GB). The Lead's next `cargo install` of the CLI rebuilds those. The Lead then freed 56 GB and the builds above ran.

## Lead prerequisites and folders

- The Luau tests that use `app:key_down` / `app:key_up` (five in voice.test.luau) need the zgx CLI at `b95f9fde` or later; the shared `scratchpad/zgx-cli` is at `0f65313a`. Lane Z's bump to `5ccb0e95` (`dad6617ad`) carries `b95f9fde`.
- Folders made: `.maestro/worktree/mac-stretch/apps/zgx/target` (debug and release, APFS clones of the main checkout's plus rebuilds), `target/zgx-dev76` (Dev root: data, home, the 670 MB speech model, the hub's tools, `project`), `scratchpad/zgx-cli-V` (my CLI), `scratchpad/voicewav/hello.wav`, the simulator above.
- **v2 files changed by this lane (float, `0ae51ae3d`):** `ui/templates/zeron-v2/screens/panel/init.luau` and `ui/templates/zeron-v2/screens/shell/page.luau`, the same change as their main copies. Not blessed: `plugins::official::tests::zeron_v2_is_in_step_with_the_default` stays red until the Lead runs `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`.
- The float sub-agent's full `zgx test ui` run had not written its result into `mac-V-float-report.md` when this report was handed off; its targeted tests and falsifications are there, and `git status` showed none of its files uncommitted.

## Files touched (this lane)

- Host (`apps/zgx/src`): `device.rs`, `device_video.rs` (new), `voice.rs`, `main.rs` (`mod device_video;`).
- Build (shared): `apps/zgx/Cargo.toml`, `apps/zgx/Cargo.lock` (zgx rev `b95f9fde` in `c31bbb174`; VideoToolbox crates; `zeron-voice`, `block2`, `NSBundle`, `ort` pinned at rc.13), `apps/zgx/build.rs` (the microphone purpose string section).
- UI: `ds/composer.luau`, `ds/dictation.luau`, `ds/icon_svgs.luau` (regenerated), `screens/settings/voice.luau`, `screens/settings/shortcuts.luau`, `screens/device/api.luau`, `screens/device/panel.luau`, `screens/device/screen.luau`; float (sub-agent): `screens/device/float.luau`, `screens/device/screen.luau` (new, moved out of panel), `screens/panel/init.luau`, `screens/shell/page.luau`, `screens/shell/fit.luau`, `screens/settings/device_hub.luau` and the two v2 copies above.
- Assets and strings: `ui/assets/icons/ui/rotate.svg` (new); `ui/locales/en.json` and `zh-Hans.json` (`device.rail.rotate`, and the float's strings).
- Fixtures and tests: `ui/device_stub.luau`, `ui/panel_fixture.luau`, `ui/tests/voice.test.luau`, `ui/tests/device_tab.test.luau`, `ui/tests/device_hub.test.luau`, `ui/tests/device_float.test.luau` (new).
- zgx fork (`~/Code/zgx`, `b95f9fde`, pushed to `origin zeron-fork`): `crates/zgx-script/src/lower.rs`, `src/test_runner.rs`, `tests/ui.rs`, `types/zgx.d.luau`, `types/zgx.d.luau.in`, `types/zgx-test.d.luau`, `docs/scripting.md`.
- Not touched: `crates/**` (crates/voice only read and tested), `about.rs`, `migration.rs`, `.omo/`, `.openidea/`, `skills/`.

Rust at the final code (after `c78b5e6f9` and the rev bump): `cargo test --bin zeron-zgx -- device voice::` **34 passed, 0 failed** (Mac, seven variables unset). Full suites not run here (the brief leaves them to the Lead).

## HAND for Reina (needs a real microphone and a person)

1. Use a packaged zgx build (beta or cutover: its Info.plist names Zeron in the permission prompt). A Dev run from a terminal works too, but macOS then asks on behalf of the terminal app, and the prompt names that app instead of Zeron.
2. Settings > Voice > Dictation on. On a non-mock Mac build this now downloads 670 MB into that app's engine data (`<data>/models/parakeet-tdt-0.6b-v3-int8`; a Dev's own root, `~/.zeron` only for the real app, where gpui's copy is reused). Wait for "Parakeet v3 · 670 MB".
3. In a draft, hold ⌘D (or the mic). Allow the microphone prompt the first time. Speak, release: the words land at the draft's end. Refused: "Allow Microphone access for Zeron in System Settings → Privacy & Security, then retry."
4. V1 to V4 by hand: on a Dvorak or Colemak layout ⌘D held and released stops at once; hold ⌘D and ⌘Tab away: it stops; hold ⌘D after a refused microphone: the status does not flicker (no repeats).
5. V5: turn Voice off, bind ⌘D to a command in Settings > Shortcuts, turn Voice on: both Settings > Voice's Shortcut row and Shortcuts' Hold to dictate row say "⌘D is already assigned to <command>."
6. U28-M20: in Simulator.app rotate the open simulator (Device > Rotate Left): zgx's tab turns its picture and its box; tap each corner and check the simulator gets the tap there; compare with gpui's tab on the same device.
