# U28 report: Device and Voice as built-in plugins

Base: `zgx-port-cloud-138`. Most of U28's code landed in the Lead's WIP snapshot `cad2f88` (with U29's), written by an earlier delegate before the container restarted. This session resumed it: settled the reds the snapshot left, filled what the brief asked and the snapshot lacked, and proved it. Working tree only: nothing committed or pushed. Cloud, Linux. Mock only, no real model, no sign-in, the seven variables unset for every test and launch. No rustfmt of `apps/zgx`. No `crates/**` edit, no zgx fork change. Another agent worked on U29 in the same tree throughout (see "Not run, and the tree"); none of U29's files was touched here (its migration rows needed no change, below).

## What Reina gets

**Settings → Device hub** (Devices group, after Devices; shown while the Device built-in is on). gpui's page over the engine's hub:
- the hub's switch;
- versions (Running, Required, Installed), Check versions, Update to vN, "Update failed";
- platform support (Xcode, Android) with Refresh;
- agent device access;
- auto-show floating preview (kept; see Defaults);
- device hosts with their status, Test connection and Remove;
- Add host with its checks, as the engine checks a host.

**A chat's Device tab** (the panel's home offers Device, letter D, as gpui's tab menu does). It has:
- the setup wizard: three steps, with Cancel, Back, Continue and Done;
- the picker: grouped by host and platform, Running first, Open or Start, the empty and failed lines, the Android hint, host notes, Refresh;
- banners (the host's detail, "Starting iPad Air... This can take a minute.", the host's update card with Retry);
- the loading screen's two steps;
- the device's screen as a picture fed by the engine's frames;
- touch (press, drag, release);
- keys (iOS as HID usages, Android as text and keycodes);
- Home, and Back on Android;
- Save screenshot with its toast;
- More: Close panel, Power off with "Powering off device...";
- the error line with Dismiss;
- the title with its tooltip (name and "This machine · Android 16"), and Rename.

A device the chat's agent opens (or another window) gets a Device tab there by itself, never twice.

**Settings → Voice** (Personal, after Computer use; shown while Voice is on).
- Voice conversation: Codex voice device (this device, your others that can stream voice, offline and outdated ones disabled) and Codex voice style.
- Dictation:
  - the switch, which downloads the 670 MB model first: progress on its line and a bar, pressed again Cancel;
  - the microphone (System default first, a saved one unplugged as "Disconnected microphone");
  - the hold shortcut.
- Speech model: Parakeet v3 · 670 MB, and Remove.

**The composer's mic, in every composer.**
- Shown once Voice is on, Dictation is on and the model is here (gpui's rule).
- Hold it, or hold ⌘D (Ctrl+D off the Mac), to talk. Let go and what was heard lands at the draft's end.
- A tap says to hold. Escape cancels. A draft changed under it lets go and writes nothing.
- The track says Getting ready / Listening / Transcribing. Under the composer: No speech detected, Hold to dictate, Dictation unavailable (a refused microphone says how to allow it), Dictation stopped, until dismissed or the next try.
- One minute at most.

Settings → Shortcuts lists Hold to dictate under Voice, with Change (opens Voice). A shell shortcut given its keys is refused, naming Voice.

**Settings → Plugins' Device and Voice switches gate all of it, at once, with no reload.**
- Device off takes away Settings → Device hub, the home's Device row, an open tab's body (it says Device is off), the hub's watch and the auto-open.
- Voice off takes away the mic, Settings → Voice and Shortcuts' row.

**What needs the Mac, or more than zgx has.**
- Recording and transcription are crates/voice (cpal, parakeet-rs). It is gpui-free, but not yet a zgx dependency: its ONNX runtime is too big to build on this machine. So a real session on the zgx host says "Dictation unavailable".
- A mock Dev hears a fixed line.
- The live stream is MJPEG frames decoded in the host. gpui's H.264 path, 3D, fold and hinge, the floating window and the tools drawer are left (below).

## The reds U28's snapshot left, settled

| Red | Cause | Fix |
|---|---|---|
| 11 UI tests (cloud_billing ×3, new_project_cloud, private_text, settings_in_place "a member who isn't an admin…", settings_lab ×3, shell_in_place ×2) | The Settings list already scrolls, as gpui's does (`ds/settings.luau` `Nav` → `ui.scroll` with fades; gpui `render_settings_nav` → `overflow_y_scroll` + `scroll_faded`). Voice and Device hub, two rows that are gpui's too, pushed lower rows past these tests' short windows. The driver refuses a click outside a clip, so the tests clicked rows a person would scroll to. | The tests scroll the list first, as a person does, with the pattern other tests already use (`app:scroll("#settings-nav", 2000)`); no window size changed. One (shell_in_place "a settings page chosen in the list opens at its top") also waits 600 ms first: zgx latches a wheel to the view the last wheel moved (the page, just scrolled), so the list's wheel needs a gesture of its own (proven: without the wait the list doesn't move, with it Archived comes into view). |
| voice "the microphone lists the system's first…" | ds.Select keeps its closed menu mounted (hidden), built from the options as they stood when it opened. The test searched the page's tree, hidden nodes included. | The test opens the list again and checks that the unplugged one is gone. The behaviour was right. |
| voice "dictation: silence says No speech detected…" | The status line was keyed by phase and words, so a new outcome faded in while the old one faded out: two `#dictation-status` at once. | One line that changes in place. It fades in and goes at once, as gpui's `render_dictation_status` (fade-in only). Role `status` (zgx's `role` is fixed per node). |
| voice "dictation: the hold shortcut starts it…" | Two bugs: (1) `combo_of` names the event's ⌘ as `cmd` on the Mac but Ctrl off it, and the stored key is `cmd+d`; (2) `on_key_up` is handed the key's name as a string, not an event table, so the letter's release was never heard. | `Dictation.is_key` / `matches` (⌘ is Ctrl off the Mac, as the menus' are); `on_key_up` reads the name. |
| host `zeron_v2_is_in_step` | `screens/panel/init.luau` changed without its v2 copy | The v2 copy got the same device-tab changes (below). **Lead: bless** (`ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`). |

## Added in this session (beyond the snapshot)

- **The Device tab's title tooltip.** gpui's `device_tab_detail` is the name, then the device's line. The tab's chip has a node tooltip in both panel copies.
- **Agent-opened devices open a tab** (gpui's `auto_open_devices`).
  - `screens/device/panel.luau` `M.follow` watches the hub while Device is on, as gpui watches it whenever the engine has devices. Each session that is new since the hub was first heard goes to `M.open_device_tab` (panel init and v2).
  - A tab already showing the device, or opening it from its picker, is skipped (`Device.shows`).
  - The panel opens if that chat shows.
  - The opening runs out of the watching effect (`ui.after(0)`), so what it reads isn't followed.
- **The tab's body follows its tab** (`live`). Before, a device set from outside the tab, such as an agent's, left it on the picker: `state.find` peeks, so the phase never recomputed.
- **Picker states test**, with the stub commands it needs: `device_stub.ssh_host`, `no_devices`, `failed`, `hold_open` / `let_open`, `booting`, `agent_open`.
- **Settings → Shortcuts' Hold to dictate** (Voice section, Change → Voice, its keys refused for a shell shortcut), in both locales.
- **Dictation turns on when the switch's download ends.** Found on the mock Dev: the snapshot's page never turned it on, and the test stub had masked it by setting Dictation itself. The page now remembers a download it started; a module-level effect turns Dictation on as the model lands, even if the page was left meanwhile (gpui's `download` → `set_enabled(!cancelled)`). The stub no longer sets it.
- **The device tab's setup card and toast** used `$surface`, which isn't a token (lint), so they had no fill. They now use `$surface.raised`.
- **Agent-opened devices**, as gpui's `open_device_tab(automatic)`: a Device tab on its picker takes the device, and a device whose tab was closed isn't opened again by itself (`Device.dismissed`) until it's opened from a picker.

## Changes (U28 as a whole: snapshot and this session)

**Host**
- `src/device.rs` (new):
  - `device.call`: the window's hub methods (ListHubDevices, ConfigureDeviceHub, TestDeviceHost, OpenHubDevice, CloseHubDevice, HubDeviceScreenshot, SendHubDeviceInput); `outdated` from an engine without them.
  - `device.watch`: `EngineInfo` capability `device-hub-v1`, then `ListHubDevices { inspectOnly }` (starts nothing; the hub starts lazily), then `WatchDeviceHub` into the window's shared `device_hub`.
  - `device.stream` / `device.unstream`: `WatchHubDeviceFrames { codec: "mjpeg" }`. Each JPEG is decoded on a thread of its own (latest wins, `sync_channel(1)`). It is shown as the image `host:device/<key>`, with `{ seq, w, h }` on the shared `device_frames`.
  - `ZERON_ZGX_MOCK=1`: a hub of the host's own (`Mock`): three devices and three still PNG frames from `ui/assets/device`, one each 400 ms, then it holds.
- `src/voice.rs` (new):
  - `voice.model`, `voice.download`, `voice.cancel`: gpui's pinned `crates/voice/model.json`, the same folder as gpui's (`<engine data>/models/parakeet-tdt-0.6b-v3-int8`), so one download serves both. Each file's size and sha256 are checked and the folder is marked `verified` last; a bad file is not kept.
  - `voice.remove` (refused `busy` while dictating), `voice.inputs`, `voice.remote` (your devices that can stream voice to Codex).
  - `dictation.start/finish/cancel`, telling how it goes on the shared `dictation_events`. Outside a mock a session says `unavailable` (no recorder in zgx). The mock has two made-up microphones, a download that counts up without fetching, and a session that hears a fixed line.
- `src/settings.rs`: ENGINE_METHODS opens `ListHubDevices`, `ConfigureDeviceHub`, `TestDeviceHost` for Settings; `settings.engine` hands them to `device::call` (the mock's on a mock Dev).
- `src/main.rs`: `mod device; mod voice;`, their `install`.

**UI**
- `ui/screens/settings/device_hub.luau`, `voice.luau` (new).
- `init.luau`: the two pages, gated by `device` and `voice`.
- `shell/settings.luau`: their titles.
- `settings/shortcuts.luau`: Hold to dictate (this session).
- `ui/screens/device/{api,model,panel}.luau` (new).
- `ui/screens/panel/state.luau`: kind `device`, `device_target`, `patch`.
- `ui/screens/panel/home.luau`: the Device row.
- `ui/screens/panel/init.luau` and **v2 copy** `ui/templates/zeron-v2/screens/panel/init.luau`: the tab's icon, title, tooltip, Rename field, menu, close, body (off: says so), `open_device_tab` and `follow`.
- `ui/ds/dictation.luau` (new): the state machine, a session per composer.
- `ui/ds/composer.luau`: the mic wired (hold), its label by phase, the hold shortcut, the status line, the track's words.
- `ui/ds/locale_en.luau`: its `ds.composer.dictation.*` words.
- Locales: `device.*`, `settings.device_hub.*`, `settings.voice.*`, `ds.composer.dictation.*`, `settings.shortcuts.dictation.*`, en and zh-Hans (key sets equal, checked).

**Fixtures and tests**
- `ui/device_stub.luau`, `ui/voice_stub.luau` (new); `ui/settings_stub.luau` and `ui/panel_fixture.luau` require them; `ui/assets/device/frame-{1,2,3}.png` (generated, 196×426).
- Tests: `ui/tests/device_hub.test.luau` (4), `device_tab.test.luau` (8), `voice.test.luau` (7), `builtins.test.luau` (Voice and Device doors).
- The nav-scroll lines in `cloud_billing`, `new_project_cloud`, `private_text`, `settings_in_place`, `settings_lab`, `shell_in_place`.

**v2 copies changed:** `ui/templates/zeron-v2/screens/panel/init.luau` only. `ds/composer.luau` is not a v2 file; v2's `screens/chat/composer.luau` passes nothing that changes.

**`crates/**`:** none. The host reads `crates/voice/model.json` with `include_str!` (no build of crates/voice) and uses `zeron_proto::device_hub` types already a dependency.

## Migration rows (U29's `src/migration.rs`)

No key was renamed and no default changed: `dictation_enabled` (false), `dictation_input` (""), `dictation_key` ("cmd+d"), `codex_voice` (""), `codex_voice_device` (""), `device_auto_float` (true). `migration::tests::each_home_is_read_by_a_script_at_the_default_kept_here` passes. `src/migration.rs` is untouched.

## Settings table (gpui `ui-settings.json` → zgx)

| gpui key | zgx store key | Default |
|---|---|---|
| `dictationEnabled` | `ds/dictation.luau::dictation_enabled` | off |
| `dictationInput` | `ds/dictation.luau::dictation_input` | "" (System default) |
| `keymap.toggleDictation` (`mod-d`) | `ds/dictation.luau::dictation_key` | `cmd+d` |
| `codexVoice` | `screens/settings/voice.luau::codex_voice` | "" (Codex default) |
| `codexVoiceDevice` | `screens/settings/voice.luau::codex_voice_device` | "" (This device) |
| `deviceAutoFloat` | `screens/settings/device_hub.luau::device_auto_float` | on |
| hub settings (enabled, agent access, onboarding, hosts) | the engine's (ConfigureDeviceHub), not the app's | |

U29's table carries the five app keys.

## Defaults to record

- An agent's device opens a **tab** whether or not "Auto-show floating preview" is on. zgx has no floating device window; the switch is kept for when it has one.
- The hub is watched while the Device built-in is on (gpui: always, when the engine has devices). The watch is a state channel; `ListHubDevices { inspectOnly }` before it starts nothing.
- The panel home leaves Device out while it can't open (another computer's chat, an old engine), rather than a disabled row with its reason: zgx's home has no disabled rows.
- The device tab's icon is the phone for every platform: zgx's icon set has no Apple or Android glyph.
- The stream asks for MJPEG (`codec: "mjpeg"`); gpui decodes H.264 (`device_panel/h264.rs`). A frame without JPEG bytes is skipped.
- Mock frames: three, 400 ms apart, then the last held (a still screen asks for no frames).
- Dictation's status line is role `status` for every outcome (gpui draws failures with a warning dot, as zgx does; zgx's role can't change per node).
- The hold shortcut matches ⌘ as Ctrl off the Mac (Linux, Windows), as zgx's menus do.
- Microphones are asked again every 3 s while Settings → Voice shows. gpui: on its device-change notice.
- Settings → Shortcuts shows Hold to dictate read-only with Change → Voice (as Appshots' row). gpui edits it in place.
- Codex voice styles are gpui's `DEFAULT_VOICES` until a live session names its own.
- The screenshot toast stays 4 s.

## Tests

**Luau** (`/opt/zgxcli/bin/zgx test ui`, by name). Each green alone after the last change:

| File | Tests | What |
|---|---|---|
| device_hub | 4 | gpui's rows; the switch writes the engine and reads back; a failed update; the floating preview kept over a launch; Add host's checks, Test connection, Remove; Device off takes the page out |
| device_tab | 8 | home → wizard (3 steps, footer) → picker; picker groups, Open/Start, screen, touch, keys, Home/Back, tooltip; picker states (host note, booting banner, loading step 1 held, empty, failed + Retry); iOS HID keys, frames, Save screenshot, error line; Rename / Escape / empty → device's name, Power off; agent-opened device → its own tab, once; Device off → home row and tab body go; old engine |
| voice | 7 | Settings rows, download → on (also with the page left), Cancel, Remove; microphones and Disconnected, voice style; mic hold → draft; silence, refused microphone, Escape, changed draft; hold shortcut; Shortcuts' Hold to dictate; Voice off |
| builtins | 4 | Voice: the mic and Settings → Voice; Device: Settings → Device hub |
| the 11 nav tests | 11 | green again |

The device_tab file also ran green against the **v2 copy**: a scratch fixture requiring `templates/zeron-v2/screens/panel/init`, 7/7, deleted after.

**Rust** (`cargo test -j2 --bin zeron-zgx -- device voice hub_s_methods migration`, 37 passed). Its own:
- `device::tests::an_old_engine_reads_outdated_and_one_without_devices_is_told_apart`: old-host guard; window methods exclude the agents' tools.
- `device::tests::a_frame_is_its_jpeg_and_a_codec_frame_is_none`.
- `device::tests::the_mock_hub_sets_up_opens_a_device_and_streams_still_frames`: the mock hub as `DeviceHubState`, host validation, open, input validated as `SendHubDeviceInputParams`, close with shutdown, the three PNGs decode at 196×426.
- `settings::tests::device_hub_s_methods_are_settings_and_go_to_the_hub`.
- `voice::tests::the_pinned_model_is_gpui_s_and_installed_only_when_whole_and_checked`.
- `voice::tests::a_download_checks_each_file_and_marks_the_folder_only_when_all_match`: a local server; tampered refused and not kept; cancel.
- `voice::tests::microphones_are_the_mock_s_two_and_none_without_a_recorder`.
- U29's migration tests (U28's keys).

**Falsified** (broken in place, seen failing, restored, seen passing):

| Behaviour | Broken how | Failed at |
|---|---|---|
| The tab's tooltip | `tooltip = if false and …` | device_tab.test.luau:127 |
| An agent's device opens a tab | `Device.follow(M.open_device_tab)` commented out | device_tab.test.luau:225 |
| …never twice | `Device.shows` always false | device_tab.test.luau:221 (`"iPhone 17,iPhone 17"`) |
| Shortcuts refuses Hold to dictate's keys | the `Dictation.is_key` refusal skipped | voice.test.luau:237 |
| The switch's download turns Dictation on | the effect's `Dictation.enabled:set(true)` removed | voice.test.luau:91 |

Each of the three snapshot voice reds also failed before its fix and passed after, as did the 11 nav tests (each failed with "outside … clip: scroll it into view first" before).

**Full UI suite** (`zgx test ui`, `/tmp/cloud/u28-ui.log`):
- 1464 passed, 10 failed.
- The 10: the baseline's 9 (`cloud/base-ui.reds`), plus one new test of this session's that the run caught before it was fixed (Shortcuts' Hold to dictate: it expected macOS's "Command D" where Linux writes "Ctrl D", and an Escape that left Settings). That test now passes alone.
- None of the 9 baseline reds was fixed.
- Some files changed while the suite ran (the agent-open reuse and dismissal, Shortcuts' row, the `$surface.raised` fill, the Voice enable). Every test those touch was run again alone after the last change: device_hub 4/4, device_tab 8/8, voice 7/7, builtins' two door tests, the Shortcuts tests (the Appshot one red as in the baseline, at the same line).

**Host:** `zeron_v2_is_in_step_with_the_default` stays red until the Lead blesses (v2's panel copy changed on purpose). No Rust changed in this session.

## Mock Dev (Linux, Xvfb, software rendering: behaviour only)

Setup: `/tmp/cloud/u28`, port 27908, host as built (no Rust change); a mock chat by the DRIVE recipe ("hello mock" on device `vm`, the mock reply landed).

1. **Panel home** (⌘R, `shell.toggle_files`): Browser, File viewer, Terminal, Side chat, Fork chat, **Device**. Shot `shots/u28-linux-panel-home.png`.
2. **Device → wizard:**
   - step 1, Enable device hub (the host's mock hub turns on);
   - step 2, "Xcode and iOS Simulator are available.", "The Android SDK and Emulator are available.";
   - step 3; Done.
   Shot `shots/u28-linux-wizard.png`.
3. **Picker:** iOS Simulators (iPhone 17 · Running, iPad Air · Stopped), Android Emulators (Pixel 9 · Stopped), Refresh devices. Shot `shots/u28-linux-picker.png`.
4. **Open iPhone 17:**
   - the tab is titled "iPhone 17";
   - the screen shows the host's frames: `device_frames` reached `seq 3` (the three PNGs at 400 ms), then held. Shot `shots/u28-linux-device-screen.png` (frame 3, "Mock device 3").
   - **Idle 10 s with the tab open on the still frame: 0 frames** ("nothing ran").
   - Tap, Home: no error line.
   - Save screenshot: "Saved screenshot to /tmp/zeron-mock-device-screenshot.png", and the file was there.
5. **Settings → Device hub** (the list scrolled to it): switch on, Running/Required/Installed 0.12.0, Check versions, platform support Ready ×2 with Refresh, Agent device access, Auto-show floating preview, Device hosts with Add host. Shot `shots/u28-linux-device-hub.png`.
6. **Settings → Plugins → Device off:**
   - Device hub left the Settings list;
   - the open tab read "Device is off in Settings → Plugins."; shot `shots/u28-linux-device-off.png`;
   - **idle 10 s: 0**;
   - after a relaunch, the panel home's Device row was gone with Device off; shot `shots/u28-linux-home-device-off.png`.
   - On again: Device hub back in the list, the tab back on its screen (frames streamed again, then held), **idle 10 s: 0**.
7. **Settings → Voice → Dictation:**
   - "Downloading · 268 of 670 MB" and the bar (shot `shots/u28-linux-voice-downloading.png`);
   - about 1 s later Dictation is on, with the Microphone row, Shortcut Ctrl+D and Speech model Parakeet v3 · 670 MB (shot `shots/u28-linux-voice.png`).
   - The first try showed the bug fixed above (Dictation stayed off). The Dev then had to be relaunched, as it doesn't reload Luau.
8. **Composer:**
   - the mic, "Hold to dictate", is there once Dictation is on.
   - A click (a tap) says "Hold to dictate · Keep holding the microphone or the shortcut while you speak." (shot `shots/u28-linux-dictation-tap.png`).
   - Ctrl+D in the draft does the same (down and up at once).
   - 15 frames of its fade-in, then **idle 10 s: 0**.
   - A held press can't be driven by `zgx inspect` (its click and drag are instant): holding is proven in Luau, and live on the Mac (U28-M9, M11).
9. Quit (app and engine).

All numbers are Linux under Xvfb with software rendering: behaviour only. Colours and timing are the Mac's (U28-M12).

## Rows left, with reasons

- **3D view, Duo, flat view, fold and hinge.** zgx has no 3D device scene: it would be a GPU view (docs/gpu-views.md) or zgx-desktop's `native_surface`. Hinge needs `SetHubDeviceHinge` and the device's 0x82 frame.
- **Floating device window and its handle.** It would be a zgx-desktop child window over the chat.
- **Tools drawer and its sections.** `RunHubDeviceAction`, `WatchHubDeviceAppState` and `WatchHubDeviceEvents` are not opened.
- **Rail: rotate, Recents, light or dark, text size.** Not in the brief's list for the tab.
- **Wheel and pinch on the screen.** Not built.
- **Reconnect and decoder lines.** Not built.
- **H.264 stream.** zgx asks for MJPEG.
- **Live recording and transcription.** They need crates/voice as a zgx dependency on the Mac: `zeron-voice` is gpui-free already, so no `crates/**` move is needed, only the dependency and a recorder behind `dictation.start`. Its ONNX runtime is too big for this machine's disk. Until then a real session says "Dictation unavailable".
- **Listening bars from a level.** There is no recorder.
- **The Codex voice call** (stage, orb, call bar, sounds, remote voice). Not U28's brief. The checklist rows say so.
- **Unavailable reasons said on the home.** zgx hides the row instead.

All in `SURFACE-CHECKLIST.md` `### Device panel`, `### Device hub`, `### Voice` (both), and the composer's, shortcuts' and built-ins' rows, with verdicts and reasons. The region counts table at the checklist's top was not recounted.

## Mac proof list

- **U28-M1, PR #1223, to read on the Mac.** `gh pr view 1223 --repo zeronsh/zeron` and its diff. Look for anything it changes in `crates/ui/src/device_panel/**`, `shell/device_tabs.rs`, `settings/device_hub.rs`, `crates/ui/src/dictation/**`, `crates/voice*`, the hub's RPCs (`crates/proto/src/device_hub.rs`), or the dictation keys. Each change this port should follow goes to a follow-up.
- **U28-M2, Device hub on a real engine.** A Dev (`zeron app launch --zgx --n 61`, its own data) with Xcode and the Android SDK.
  1. Settings → Device hub → switch on. Watch Installing → Starting → Ready; the versions rows fill (Running, Required, Installed).
  2. Check versions; Update when Required differs. A failed update says "Update failed".
  3. Platform support reads Xcode and Android as gpui's on the same Mac. Refresh. Compare with gpui Dev 72's page.
- **U28-M3, live stream, idle and rate.** On the Dev, open a chat → panel → Device → Open an iOS Simulator.
  1. The screen shows within the loading's step 2.
  2. `zeron app frames --target "Beta Dev 61"` over 10 s on the simulator's still home screen: must be 0 (the host shows a frame only when one arrives; check the engine sends none while still).
  3. Scroll a list in the simulator's Settings app: record frames per second against gpui's tab on the same device.
  4. Repeat on an Android emulator.
- **U28-M4, touch and keys live.** On the open simulator:
  1. Tap an app icon (opens), drag a list (scrolls).
  2. Type "hello" in Safari's address bar (HID usages), Shift for capitals, Enter, Backspace, arrows.
  3. On Android: text, Enter (66), Backspace (67), Home and Back.
  4. Compare the pointer's place with what the device hits at the corners (fractions of the screen box).
- **U28-M5, Save screenshot live.** Rail → Save screenshot. The toast names a path and the file exists. Memory note zeron-device-panel: hub 0.12.0's screenshot route returns 500 on Xcode 27, so check what the engine does there.
- **U28-M6, agent-opened device.** In a chat whose tab isn't open, have something else open a device for that chat: the engine RPC `OpenHubDevice { chatId, deviceId, platform }` from `python3 -I apps/zgx/scripts/smoke_rpc.py <port> <data> OpenHubDevice '{…}'`, or a cheap-model agent with device access (Haiku; name its turns and tokens). A Device tab opens in that chat, once. With that chat shown, the panel opens.
- **U28-M7, SSH device host.** Add host with a reachable Mac (name, `me@host`, identity file, port). Test connection lists its checks; the host's status shows in the picker's notes and its devices group as "<host> · iOS Simulators". Remove.
- **U28-M8, model download.**
  1. Settings → Voice → Dictation on. 670 MB downloads with progress (compare its rate with gpui's).
  2. Cancel mid-way: "Download cancelled.", no `.part` left in `~/.zeron/models/parakeet-tdt-0.6b-v3-int8`.
  3. Again to the end: Speech model shows; gpui's Voice page on the same data reads it as installed (one folder for both).
  4. Remove: the folder is gone.
- **U28-M9, mic and dictation live.**
  1. With the model here the composer's mic shows. Holding it on the zgx host says "Dictation unavailable" until crates/voice is wired: confirm the words.
  2. Once wired (follow-up): hold, speak, release; the words land at the draft's end.
  3. A microphone unplugged while chosen reads "Disconnected microphone" within 3 s.
  4. The macOS permission prompt and its refusal's line.
- **U28-M10, Codex voice rows.** With another device of yours online that has remote voice: it's selectable; offline, disabled with "Offline"; an older build reads "Update". The style list matches gpui's.
- **U28-M11, ⌘D held on a real keyboard.** In the composer, hold ⌘D: listening (or unavailable) at once, key repeat doesn't restart it; release finishes. Tap ⌘D: "Hold to dictate". A shell shortcut rebound to ⌘D is refused naming Voice.
- **U28-M12, shots, both themes, gpui beside zgx.** Save under `shots/u28-*`:
  - Settings → Device hub and Settings → Voice;
  - the Device tab's wizard, picker, loading and screen;
  - the composer's status line and its dot;
  - the dictation track's clock in its last ten seconds.
  Sample the card and text colours against gpui Dev 72 and name the differences.
- **U28-M13, Settings list at Reina's window size.** The list scrolls with its fades, every page reachable, the open page's row visible after opening a page from the palette.

## Folders and scratch

- `ui/tests/zz_debug.test.luau` (the earlier delegate's scratch) and this session's scratch fixture were deleted.
- The mock Dev was quit (app and engine). Its run dir `/tmp/cloud/u28` (47 MB: logs, data, the mock project) is left for the Lead to look at or delete.
- The mock screenshot file in `/tmp` was deleted.
- This session's cargo test run left nothing in `/tmp/cloud/tmp`; the `zgx-test-storage-10229-0` there was there before it.

## Not run, and the tree

- While this session ran, other edits appeared in the working tree that are not U28's: `src/about.rs`, `src/main.rs`, `src/migration.rs` (its `toggleDictation` row), `src/engine/*`, `src/engine_update.rs`, `src/identity.rs`, `scripts/package-zgx-cutover.sh`, and migration and update fixtures. Presumably U29's review. They were not touched here; `src/main.rs`'s `mod device; mod voice;` and their installs are unchanged by them.

- The full host suite (`cargo test --no-fail-fast --tests`) was not run here; it is left to the Lead. No Rust changed in this session: the snapshot's host code was built and its tests run (above). U29's full run on the same Rust showed only baseline reds and `zeron_v2_is_in_step`.
- Mac rows above.

## After review

The fixes for `u28-review.md` (1 high, 5 medium, 9 low), in the working tree on `zgx-port-cloud-138` (nothing committed). Cloud, Linux, mock only. The seven variables were unset for every test and launch. No rustfmt, no `crates/**`, no zgx fork change. `src/migration.rs` is untouched: no key was renamed and no default changed. `device_auto_float` stays a `ui.persist` key read by a script (its row is hidden, below), so U29's rows still hold. Every fix below has a test that failed with the fix broken in place and passed once it was restored. The one exception is 10, a measurement.

| # | Finding | What changed | Test (failed with the fix broken, passed restored) |
|---|---|---|---|
| 1 HIGH | The hub's watch and the frame streams were made once | `src/device.rs`: each window registers `engine::get().on_connect`; `Window::connected(rpc)` re-arms every live stream (`WatchHubDeviceFrames`) and, while the hub is followed, runs EngineInfo → `ListHubDevices{inspectOnly}` → `WatchDeviceHub` on that connection (`arm`, generation-guarded so an older arming's late answers are dropped). `device.watch(true)` / `device.stream` use the connection there is now, else the next one. The 5 s `connection()` waits are gone, so a slow engine at launch is watched when it comes. A watch that ends with its connection waits for the next one. | Rust `device::tests::the_hub_and_each_stream_are_watched_again_on_every_connection`, on the real `Window` (not the stub) over `Rpc::recording()`. Watch and stream are asked before any connection; the first connection gets both, answered step by step. A second connection gets them again, and the old one's pushes are no longer heard. A third re-arms a failed stream. Let go, nothing is armed. Broken by arming only once (`if self.watch.is_some() return None`, streams skipped when they had a watch): failed at the second connection's stream (`restreamed[0]`, none sent). |
| 2 | Voice off left ⌘D/Ctrl+D working | `ds/dictation.luau`: `available()` also needs `builtins.voice` (as `Dictation.voice_on`). The shortcut, the mic and `begin` all go through it. A session listening when Voice goes off (or Dictation, or the model) lets go. | Luau voice `Voice off: the hold shortcut starts nothing, and Voice turned off while listening lets go`. Broken (no `voice_on` in `available`): `start:default,cancel:1` logged. |
| 3 | The panel home ate D with no Device row | `screens/panel/home.luau`: a letter is `{ run, shown? }`. `Home.key` takes it only while its row shows; otherwise it is passed on (`pass`, then the shell's type-to-focus). | Luau panel_home `a letter the home has no row for is passed on…`, extended: Device off, D is passed (`panel_home_key` = D). Broken (taken whatever `shown` says): `expected "H" to be "D"`. |
| 4 | A Device tab kept streaming with the panel closed | `screens/panel/init.luau` (and v2): the device body gets `visible = showing() and props.visible()`. `screens/device/panel.luau` `stream` streams in an effect on `visible()` and unstreams while it is false, as gpui's `set_visible`. Only the active tab's body is built, so another tab showing already drops it. | Luau device_tab `a Device tab streams only while the panel shows it, and again once it shows` (`test_panel_visible` false: `unstream`, `device_frames` empty; true: a second `stream:`). Broken (stream once at mount): failed at the `unstream` wait. Linux mock Dev: panel closed, `device_frames = {}`; reopened, `seq 3` again; idle 10 s at 0 frames open, closed and reopened. |
| 5 | Device input went as concurrent, unordered calls | `screens/device/panel.luau` `stream`: a per-tab queue, one `SendHubDeviceInput` in flight, the next sent from its answer (or its error, which still shows the error line). A move queued behind a move replaces it (gpui's `coalesce_moves` / `send_inputs`). The queue is cleared when the view goes. | Luau device_tab `device input goes one call at a time, in order, a drag's moves merged into the newest`: stub `hold_input` / `let_input`. A drag (begin, nine moves, end) goes as begin, then one move, then end, one per answer. A key and Enter go in order behind a call in flight. Broken (each input sent at once): `expected 11 to be 1`. |
| 6 | Voice's shortcut recorder took any keys | `screens/settings/voice.luau` `M.refusal(combo)`, in gpui's words. It refuses: a command's keys (`ui.shortcut_owner`, which covers the shell's, the palette's and plugins' commands), named by the shell's title (`settings.shortcuts.taken`, "… is already assigned to …"); the composer's own keys (any Enter combination, ⌘A/C/V/X/Y/Z, ⌘ or ⌥ with an arrow, Home or End), as "… is reserved for the composer." (gpui's `send_combo_is_reserved` words); and Appshots' hotkey (`taken_on_page`). Off the Mac, a recorded Ctrl is also checked as ⌘, as the commands are written. The refusal shows in the row's line, the key kept. | Luau voice `Settings → Voice's shortcut refuses keys a command or the composer already takes, saying whose` (⌘K, ⌘Enter and ⌘V refused, ⌥M taken). Broken (no refusal): `expected "ctrl+k" to be "cmd+d"`. Linux mock Dev: "Ctrl+K is already assigned to Search." |
| 7 | A device just opened could bounce back to the picker | `screens/device/panel.luau` `Tab`: the run keeps `seen_live`. The target is dropped only once the hub listed it and then stopped listing it (gpui's `seen_live`). | Luau device_tab `a device the engine opened before the hub lists it stays bound…`: stub `reply_first` / `late_push`. Broken (dropped whenever unlisted): `expected "Device" to be "Pixel 9"`. |
| 8 | Landscape frames not rotated, touch not mapped | **Not fixed.** Named, not small. It needs the hub's `screens[key].orientation` handed to the stream (or a `device.rotate` action, since it changes while streaming); a rotate of the decoded RGBA in the decoder thread (`ImageData::new` from rotated pixels, as gpui's `rotate_for_display`); and `point()` and `aspect()` mapped back through the rotation. Its evidence is Mac-only (U28-M20). | (none) |
| 9 | A failed stream was silent, spinning forever | `src/device.rs`: the frames watch is `watch_ending`. An end that isn't the connection's own publishes `device_frames[key].failed` (said through `said`), and a new frame, a new stream or the next connection clears it. `screens/device/panel.luau`: the connecting overlay shows only with no frame and no failure. A failure shows a still `#device-stream-failed` ("Couldn't show the device's screen", the engine's words or "The device stopped sending its screen.") with Try again (`#device-stream-retry`: unstream, stream), and no spinner. | Rust test of 1 (the engine's `err` gives `failed`; the next connection clears it). Broken (not recorded): `left: Null, right: "The device stopped."`. Luau device_tab `a stream the engine ends says so, still, with Try again` (no `#device-loading`; Try again streams again). Broken (overlay never shown): failed at its wait. |
| 10 | Settings → Voice asks for microphones every 3 s | Measured on the Linux mock Dev (Xvfb, software rendering; behaviour only), Settings → Voice with Dictation on and the Microphone row shown, 10 s idle: **0 frames** with the old code (a fresh table each tick, run from a scratch copy of `ui`) and **0** with the new. The ask doesn't repaint (`ui.state` reconciles an equal table). It now sets the list only when an id, a name or the default changed (`same_inputs`), so nothing recomputes either. Mac proof U28-M18. | Measurement, no test (no repaint to pin). |
| 11 | "Auto-show floating preview" did nothing | Small, fixed: the row (and its search entry) is no longer listed, because zgx has no floating device window and an agent's device opens a tab either way. `device_auto_float` stays a persisted key, migrated from gpui, for when one exists. | Luau device_hub `device hub settings: a failed update says so; no floating preview's switch, as zgx has no floating window` (the key still `true`). Against HEAD's page: `expected true to be false`. |
| 12 | Tests that couldn't fail; a HAVE row with no test | device_tab `the Device built-in off…` now waits for "Device is off in Settings → Plugins.", checks the tab's title, and checks the words go when Device is back on. Broken (the off body never shown): failed. device_tab `an engine without devices…` now closes the tab and asserts the home has no Device row. Broken (home ignores `unavailable`): `expected true to be false`. The limit: voice `dictation: the minute's limit lets go for you, and transcribing that never ends says so` (stub `short_limits`: `LIMIT_S` 1 s, `FINALIZE_MS` 300 ms; `hang`). Held, never let go, it finishes at the limit and the words land. A take never transcribed says "Dictation took too long." and lets go. Broken (the limit's `finish` skipped): `expected false to be true`. The composer's clock now warns from `Dictation.LIMIT_S` (was its own 60). The checklist row is `HAVE (clock colour Mac proof U28-M12)`. | as said |
| 13 | Settings → Voice's host calls unguarded | `screens/settings/voice.luau`: every call goes through `ask` / `tell` (`pcall`), as `Dictation.backend` does. A host without `voice.model` reads as `capable = false` (15's words). The 3 s ask, `voice.remote`, Remove (says Could not remove), the download and Cancel can't throw. | Luau voice `Settings → Voice on a host without Voice's calls: the page shows, says Dictation isn't available here, and nothing throws` (stub `old_host`: each voice call throws; also past a 3.5 s tick). Broken (unguarded): `runtime error: … no host action named voice.model`. |
| 14 | Rename stayed with Device off | `M.tab_menu` (both panel copies): Rename needs `Builtins.on("device")`. | Luau device_tab `with Device off, a device's tab offers no Rename`. Broken: `expected true to be false`. |
| 15 | A build without the recorder downloaded 670 MB for a mic that always fails | `src/voice.rs`: `voice.model` says `capable` (`RECORDER || mock`, `RECORDER = false` until crates/voice is wired). Without it, `voice.download` refuses (`error = "unavailable"`) and fetches nothing. `ds/dictation.luau` `available()` needs `capable ~= false`, so there is no mic, no hold shortcut and no session. **What the user sees** on a zgx build today: no mic in any composer; ⌘D/Ctrl+D does nothing special; Settings → Voice's Dictation row reads "Dictation isn't available in this build of Zeron: it has no recorder, so nothing is downloaded." with its switch off and inert (dimmed, takes no press); no Microphone row; the Shortcut row stays (the key is kept for when it works); Speech model shows, with Remove, only if gpui's model is already in the shared folder; the Codex voice rows are unchanged. | Rust `voice::tests::a_build_without_a_recorder_says_so_and_downloads_nothing`. Broken (no `capable` field): failed at its first assert. The guard itself wasn't broken in Rust, because broken it would start a real download from the test; it is covered by the Luau test. Luau voice `a host with no recorder: no mic and no shortcut, the switch downloads nothing, the row says why`. Broken (`available` ignoring `capable`): `expected true to be false` (the mic shown). |

### Tests run

- **By name**, after the last change: every test in device_tab (13), device_hub (4), voice (12), builtins and panel_home, 71 names in all: **71 passed, 0 failed**. Rust `cargo test -j2 --bin zeron-zgx -- device:: voice::`: 4 + 4 passed.
- **Full `zgx test ui`** (`/tmp/cloud/u28f-ui.log`): **1475 passed, 9 failed**: exactly the 9 of `cloud/base-ui.reds`. None new, none fixed.
- **Full `cargo test -j2 --no-fail-fast --tests`** from `apps/zgx` (`/tmp/cloud/u28f-host.log`), compared with `/tmp/cloud/compare.sh`: **708 passed, 13 failed**: the 12 of `cloud/base-host.reds` plus `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, expected until the Lead blesses (v2's panel copy changed on purpose). No other new red, none fixed. The temp dirs this run left in `/tmp/cloud/tmp` were deleted (the `zgx-test-storage-10229-0` there predates it).

### Mock Dev (Linux, Xvfb, software rendering: behaviour only)

Run dir `/tmp/cloud/u28f`, port 27910, host rebuilt from this tree; a mock chat by the DRIVE recipe.
- Settings → Voice, Dictation on, the Microphone row shown: 10 s idle, 0 frames, both before (scratch copy) and after the change of 10.
- Device tab on the iPhone 17: idle 10 s, 0. Panel closed (⌘R): `device_frames = {}` (unstreamed), idle 10 s, 0. Reopened: streamed again (seq 3), idle 10 s, 0.
- Settings → Voice → Change Shortcut, Ctrl+K: "Ctrl+K is already assigned to Search.", the key still Ctrl+D.
- The mock Dev's hub is the host's own (`ZERON_ZGX_MOCK=1`), so engine reconnects can't be shown there. They are proven by the Rust test and go on the Mac list (U28-M14).
- Quit (app and engine). The run dir `/tmp/cloud/u28f` (47 MB) is left for the Lead.

### Mac proof additions after U28-M13

- **U28-M14, the hub and a stream across an engine restart, and a late engine.** On a Dev with a real engine (`zeron app launch --zgx --n 61`), open a chat's Device tab on an iOS Simulator.
  1. Settings → Engine → Restart. The screen comes back by itself within a few seconds.
  2. Power off from More, then Open again from the picker: it opens (before this fix, the picker bounced back).
  3. Have something open a device for the chat (U28-M6's RPC): a tab opens.
  4. Quit; start the app while the engine is stopped, then start the engine after 10 s or more. The Device tab leaves "Finding devices..." when the engine answers, with no spinner left; idle 10 s, 0 frames.
- **U28-M15, nothing streams with the panel closed.** With a simulator playing something that moves (a video in Safari, or an animating app), close the panel (⌘R).
  1. `zeron app frames` over 10 s: 0.
  2. Activity Monitor: zeron-zgx's CPU at its idle level, against the open-panel level.
  3. Reopen the panel: the step-2 overlay, then the live picture.
  4. Switch to another panel tab and back: the same.
- **U28-M16, input order.** On an iOS Simulator:
  1. Drag fast in a long list: it follows, with no stuck touch after release.
  2. In Safari's address bar type "Hello World" quickly: the capitals are right and Shift isn't stuck.
  3. On Android, type and press Enter quickly: the order is kept.
  4. The engine log shows one `SendHubDeviceInput` at a time.
- **U28-M17, a stream the engine ends.** With a simulator's tab showing, shut the simulator down outside Zeron (`xcrun simctl shutdown <udid>`).
  1. The tab says "Couldn't show the device's screen" with the engine's words and Try again, with no spinner. If the hub drops the session instead, the tab goes back to the picker; say which.
  2. Idle 10 s: 0 frames.
  3. Boot it again and press Try again: the picture returns.
- **U28-M18, Settings → Voice idle.** Dictation on, the Microphone row shown: `zeron app frames` 10 s, which must be 0 (Linux mock: 0). Plug in a USB microphone: it is listed within 3 s. Unplug the chosen one: "Disconnected microphone" within 3 s.
- **U28-M19, Voice's shortcut refusals with the Mac's keys.** Settings → Voice → Change Shortcut:
  1. ⌘K: "⌘K is already assigned to Search." Check that no menu command ran while recording.
  2. ⌘Enter and ⌘V: "… is reserved for the composer."
  3. The Appshot hotkey, with Appshots on: "… in Settings → Appshots."
  4. ⌥M: taken. Hold ⌥M in a draft: dictation (or "unavailable" on this build).
  5. Back to ⌘D.
- **U28-M20, landscape (finding 8, not fixed).** Rotate an iOS Simulator to landscape (Device → Rotate Left) while its tab shows. Record whether the picture is sideways and where a tap at each corner lands. That is the follow-up's evidence (gpui rotates by `display_rotation` and maps touch back).
- **U28-M21, a zgx build without the recorder.** On a non-mock zgx build:
  1. Settings → Voice reads "Dictation isn't available in this build of Zeron: it has no recorder, so nothing is downloaded." The switch is dimmed and doesn't turn on.
  2. `du -sh ~/.zeron/models` (the engine's data dir) is unchanged after pressing it.
  3. No composer shows a mic, and ⌘D in a draft does nothing special.
  4. With gpui's model already in the folder, Speech model shows with Remove.
  5. Compare with gpui's page on the same data, which can dictate.

### Files changed in this pass

- Host: `src/device.rs`, `src/voice.rs`.
- UI:
  - `ui/ds/dictation.luau`, `ui/ds/composer.luau`;
  - `ui/screens/device/panel.luau`, `ui/screens/device/api.luau`;
  - `ui/screens/panel/home.luau`, `ui/screens/panel/init.luau`;
  - `ui/screens/settings/voice.luau`, `ui/screens/settings/device_hub.luau`.
- Locales: `ui/locales/en.json` and `ui/locales/zh-Hans.json`, with the new keys:
  - `settings.voice.dictation.no_recorder`;
  - `settings.voice.shortcut.reserved`;
  - `device.stream.failed`, `device.stream.ended`, `device.stream.retry`.

  `ds.*` is unchanged, so `tools/i18n.py merge` was not needed.
- Fixtures and tests:
  - `ui/device_stub.luau` (`hold_input`, `let_input`, `reply_first`, `late_push`, `stream_fails`);
  - `ui/voice_stub.luau` (`capable`, `no_recorder`, `old_host`, `short_limits`, `hang`);
  - `ui/tests/device_tab.test.luau`, `device_hub.test.luau`, `voice.test.luau`, `panel_home.test.luau`.
- Checklist: verdict cells of the rows touched in `### Device panel`, `### Device hub` and `### Voice` (both). "One minute limit and warning clock" is now `HAVE (clock colour Mac proof U28-M12)`.

**v2 files changed:** `ui/templates/zeron-v2/screens/panel/init.luau` (the same body `visible` and Rename gate as the main copy). **Lead: bless** (`ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`). The device_tab tests were not rerun against the v2 copy in this pass.

### Not fixed, or left

- 8, landscape rotation: see the table.
- The hub's last state stays shown while the engine is away (until the next connection's watch answers); gpui does the same.
