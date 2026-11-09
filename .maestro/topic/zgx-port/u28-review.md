# U28 review: Device and Voice as built-in plugins

Reviewed: `cad2f88` (U28's part) and `599f535` on `zgx-port-cloud-138`, against the brief, BRIEF-COMMON, CLOUD-RULES, memory `zeron-device-panel.md`, and gpui's `crates/ui/src/device_panel/**`, `shell/device_tabs.rs`, `settings/device_hub.rs`, `dictation/**`, `crates/voice`. I formed the findings from the code before I read `u28-report.md`. Scratch tests went in `ui/tests/zz_u28_review_scratch.test.luau` and were deleted after. The temp dirs my runs left in `/tmp/cloud/tmp` were deleted too. The working tree is clean (`git status --short` is empty). Mock only. No Dev was launched.

Summary: 1 high, 5 medium, 9 low.

---

## 1. HIGH: the hub watch and frame streams are made once and never again. After the engine reconnects, or if it is late at launch, the Device tab is stale or stuck

**Where:** `src/device.rs:150-185` (`start_watch`), `:222-238` (`stream`), `:309-320` (`device.watch`).

**What the code does:**
- `start_watch` asks `engine::get().connection(5s)` once.
  - If no connection comes within 5 s, it returns silently.
  - Otherwise it calls `rpc.watch("WatchDeviceHub", …)` on that one connection.
- An `Rpc::watch` ends silently when its connection closes (`engine/rpc.rs` `pump`).
- Nothing watches again. `device.watch(true)` is a no-op while `watching` is already true (`if on == w.watching.get() { return }`).
- `M.follow` holds a watcher for as long as the Device built-in is on (on by default), so `watching` never drops back to false.
- Every other host watch re-subscribes per connection with `engine::get().on_connect(...)` (`themes.rs:202`, `tasks.rs:226`, `chat.rs` `connected`). gpui also sets up `WATCH_DEVICE_HUB` on each engine attach (`crates/ui/src/state.rs:4598-4610`).

**Failure scenarios:**
- **Engine restart.** This covers Settings → Engine → Restart, U29's sync restart, an engine update, or a crash.
  - `device_hub` freezes at its last value.
  - Opening a device from the picker: `OpenHubDevice` succeeds (`engine::get().call` uses the new connection), but the stale hub never lists the session. The tab's effect (`screens/device/panel.luau:1186-1193`) then drops the target and the tab goes back to the picker. So no device can be opened again until the app is relaunched or Device is toggled off and on.
  - Agent-opened tabs (`follow`) stop.
  - An engine that was `{ outdated = true }` stays outdated after it is updated.
- **Slow cold start (over 5 s).** `follow` runs at module load, so the hub is never watched.
  - Every Device tab shows "Finding devices..." with a running Spinner forever. Idle frames are not 0.
  - The home's Device row stays offered.
- **Streams.** `stream` has the same one-shot `connection(5s)`. A stream started while the engine is away never starts, and the "Connecting" overlay spins forever (`panel.luau:1289-1303`).

**Why the tests miss it:** `device_stub.luau` replaces `api.watch` and `api.stream` wholesale. Neither Luau nor Rust exercises `device.watch` or the per-connection life of the watch.

**How verified:** I read `start_watch`, `stream` and `device.watch` end to end. I compared them with `Rpc::watch` / `watch_ending` semantics (the watch ends with its connection and nothing re-arms it) and with the `on_connect` pattern elsewhere. It can't be driven here: the brief says no Dev, and there is no fake engine connection in the host's tests.

**Suggested fix:**
- Register an `engine::get().on_connect` listener once per window that, while `watching`, runs the EngineInfo → `ListHubDevices{inspectOnly}` → `WatchDeviceHub` sequence on each new connection. Use `connection(5s)` only for the first attempt, or drop it.
- Re-arm each live `Stream` the same way, keyed by generation.
- Add a Rust test with `Rpc::recording()`: a second connection gets a second `WatchDeviceHub`.

---

## 2. MEDIUM: Voice off still leaves the hold shortcut working: ⌘D (Ctrl+D) starts dictation from any composer

**Where:** `ui/ds/composer.luau:2366-2370`.

**What the code does:** the shortcut check is `own and (Dictation.available() or dictating()) and Dictation.matches(...)`. It never reads `voice_on` (`ui.shared("builtins.voice")`). Only the mic button's `ui.show` reads it (`:2473-2478`).

**Failure scenario:**
- Reina has Dictation on with the model present, then turns Voice off in Settings → Plugins.
- The mic and Settings → Voice go, and Shortcuts says the keys are "anyone's".
- ⌘D in the draft still records and writes words.
- A shell shortcut she binds to ⌘D (now allowed) is swallowed by the composer.
- The brief's part 4 ("gate all of the above") and the checklist row "Each switch takes its doors away at once" (HAVE) are not met.

**How verified:** a scratch Luau test on `shell_fixture.luau`:
1. `voice_stub.dictation_on`, then `voice_stub.builtin_off`.
2. Asserted that the mic is gone (it is).
3. Clicked the draft and pressed `cmd+d`.

Result: `voice_stub_calls` was `start:default,cancel:1`, so dictation started.

**Suggested fix:** gate the branch on `voice_on:peek() ~= false` (or fold the built-in into `Dictation.available()`, which ds can read through `builtins.voice`). Add the press to `builtins.test`'s Voice door check.

---

## 3. MEDIUM: the panel home swallows D even when it shows no Device row, which breaks type-to-focus and plugin letters

**Where:** `ui/screens/panel/home.luau:1021-1028`.

**What the code does:** a choice with `shown` always registers `letters["D"]`, and that function only runs the action when `shown()` is true. `Home.key` sees a letter with a handler, calls it, and returns true. In `screens/shell/init.luau:556-563`, a true from `panel.home_key` returns before `typing.key(e)`, so type-to-focus never gets the letter. `now.pass(letter)` (plugin rows' `panel_key`) is skipped too.

**Failure scenario:** D is eaten and goes nowhere in each of these cases, while the panel home shows and no text field has the keyboard:
- Device is off;
- the chat is on another computer;
- the engine has no devices;
- a Device tab is already open (gpui hides the row then too).

Before U28, D was passed on (to type-to-focus and to plugin rows) like any letter without a row. Type to focus is one of Reina's habits.

**How verified:** a scratch Luau test on `panel_home_fixture.luau`:
1. `set_state("builtin_device", false)`.
2. Asserted that `#panel-open-device` is gone (it is).
3. Clicked `#outside`, pressed `c`, then `d`.

Result: `panel_home_key` stayed `{ key = "C", n = 1 }`. D was never passed.

**Suggested fix:** register the letter only while `shown()` is true. For example, `letters[c.key] = c.run` built through a computed, or have `Home.key` call `now.pass(letter)` and return false when the guarded choice isn't shown.

---

## 4. MEDIUM: a Device tab keeps streaming and decoding while the panel is closed

**Where:** `ui/screens/panel/init.luau:1643-1650` and `:1694` (the closed panel's active tab stays built, `hidden = closed`); `ui/screens/device/panel.luau:933-936` (the stream lives as long as the stream view is mounted).

**Failure scenario:**
1. Open an iOS Simulator in the Device tab.
2. Close the panel (⌘R).
3. `WatchHubDeviceFrames` keeps running: every JPEG is decoded on the host's thread and swapped into `host:device/<key>`, and `device_frames` is republished to Luau for a view nobody sees.

Watching a live simulator (an animating app, video) while the panel is shut costs CPU and possibly frames. gpui drops the view, and with it the stream, when the tab isn't visible (`device_panel/mod.rs:352-372` `set_visible`, from `shell/device_tabs.rs` `sync_device_visibility`). Reina complains about CPU use and Idle = 0.

**How verified:** read the panel's mount and hide path, and the stream's lifetime. Live frame rates are the Mac's.

**Suggested fix:** stream only while the panel `showing()` and the tab is active. For example, pass a `visible` reader into `Device.Tab` and have `stream` `api.unstream` when it turns false and `api.stream` again when it turns true. Add a Mac proof: frames with the panel closed over a moving simulator.

---

## 5. MEDIUM: touch and key input go as concurrent, unordered RPCs with no coalescing

**Where:** `ui/screens/device/panel.luau:937-943` (`send`), `:1085-1113` (each pointer move and each key's down and up is its own `SendHubDeviceInput` call, fired at once).

**What the code does:** the engine handles each request on its own `tokio::spawn` (`crates/rpc/src/server.rs:51`), so arrival order is not processing order. gpui serializes input: one send in flight, the rest queued, consecutive moves collapsed to the newest (`device_panel/stream_view.rs:153-200` `coalesce_moves` / `send_inputs`). Memory `zeron-device-panel.md` says the same ("moves queued behind an in-flight touch collapse by design").

**Failure scenario:**
- A drag floods the engine with one RPC per pointer event.
- A touch `end` can be handled before the `move`s or even the `begin`, which leaves stuck or lost gestures.
- An iOS capital (Shift down, key down, key up, Shift up) can land out of order, which gives lowercase letters or a stuck Shift.

**How verified:** read the send path and the engine's per-request spawn. The ordering race is timing-dependent and can't be shown with the mock.

**Suggested fix:** a per-tab queue in Luau: one call in flight, the next sent from its `after`, consecutive moves replaced by the newest. Or a host `device.input` action with gpui's `send_inputs` loop. Add the ordering check to U28-M4.

---

## 6. MEDIUM: Settings → Voice's shortcut recorder accepts any keys, including the shell's and the composer's own

**Where:** `ui/screens/settings/voice.luau:284-296` (`on_change` sets `Dictation.key` with no check); `ui/ds/composer.luau:2366-2370` (checked before `m.keys(e)` and the composer's own keys).

**Failure scenario:** Reina records ⌘K (Search), ⌘N, ⌘Enter or ⌘B as the dictation key. The recorder takes it with no notice. From the draft, that key then starts dictation instead of its command (⌘Enter: queue/send).
- Settings → Shortcuts refuses the reverse collision (a shell shortcut given dictation's keys).
- Voice's own recorder doesn't.
- gpui edits `toggle_dictation` through its shortcut table, which checks conflicts.

**How verified:** two scratch Luau tests:
- Settings → Voice → "Change Shortcut", press `cmd+k`: `dictation_key` became `ctrl+k`.
- With `dictation_key = "cmd+k"` and Dictation on, `cmd+k` in the draft logged `start:default,cancel:1`.

Whether the shell's command also fires through a native menu is platform-dependent and unproven here.

**Suggested fix:**
- Before `Dictation.key:set`, refuse a combo that `shell/keys` owns (`s.owner(combo)`) or that the composer reserves (Enter combos, ⌘A/C/V/X/Z), with the same "already assigned" notice. Pass `clearable = true` if None is to be allowed.
- Add the case to `voice.test`.

---

## 7. LOW: a device just opened can bounce back to the picker when the engine's reply beats the hub's push

**Where:** `ui/screens/device/panel.luau:1186-1193` and `:722-728`.

**What the code does:** the picker's `OpenHubDevice` reply clears `opening` and patches `device_target`. If the reply arrives before `WatchDeviceHub`'s push (they are separate streams, and the engine's watch is a `tokio::watch` polled on its own), the effect sees a ready hub without the session and resets the target. gpui guards this with `seen_live` (`device_panel/mod.rs:588`: only a device it has seen live is dropped).

**Failure scenario:** the push then arrives, and `follow` re-binds the idle tab. Reina sees stream → picker → stream, an extra unstream and restream, and the title reset. With Device's auto-open, it heals. The mock publishes before replying, so the mock never shows it.

**How verified:** reading.

**Suggested fix:** a per-run `seen_live` flag, set when `model.session(...)` is first found for the target. Drop the target only if it was seen.

---

## 8. LOW: landscape frames aren't rotated, and touch isn't mapped through the rotation

**Where:** `src/device.rs:205-213` (decode as is), `ui/screens/device/panel.luau:946-957` (`point`, `aspect`).

**Failure scenario:** gpui rotates each MJPEG frame by `geometry::display_rotation(screen)` (`stream_view.rs:205`, `geometry.rs:199-214`) and maps touch back through it. If an agent or app turns the simulator to landscape, zgx shows the picture sideways and touches land in the wrong place.

**How verified:** reading, compared with gpui.

**Suggested fix:** read `screens[key].orientation` (when width ≤ height). Rotate in the decoder thread, as gpui does, and un-rotate `point()`. Add a Mac proof step to U28-M4.

---

## 9. LOW: a frame stream that fails or ends is silent and leaves a spinner forever

**Where:** `src/device.rs:229` (`rpc.watch`, with no `on_end`), `ui/screens/device/panel.luau:1289-1303`.

**Failure scenario:** `WatchHubDeviceFrames` errors, for example when the device stops or the hub refuses. No frame ever lands, so the step-2 overlay's Spinner animates forever. Idle frames are not 0, there is no error line, and there is no retry. The report lists "Reconnect and decoder lines: not built", but it doesn't name this consequence.

**How verified:** reading.

**Suggested fix:**
- Use `watch_ending`.
- On end, publish `device_frames[key] = { failed = why }`.
- Show the error line, and replace the overlay with a still "couldn't connect" plus Retry, and no spinner.

---

## 10. LOW: Settings → Voice polls microphones every 3 s with a fresh table, and its idle frames are unmeasured

**Where:** `ui/screens/settings/voice.luau:194-201`.

**Failure scenario:** each tick `inputs:set(v)` with a new table, which re-runs the microphone Select's options. gpui listens for device-change notices instead. The timer is cleaned when the page closes, but idle frames on this page weren't measured (report step 7).

**How verified:** reading. Not measured.

**Suggested fix:** set only when the list changed (compare ids and names), and add "Settings → Voice idle 10 s = 0" to the Mac list.

---

## 11. LOW: "Auto-show floating preview" is a switch that does nothing

**Where:** `ui/screens/settings/device_hub.luau:38` and `:643-653`; nothing reads `M.auto_float` (`ui/screens/panel/init.luau:664-666`: "a tab either way").

**Failure scenario:** Reina turns it off expecting agents' devices not to pop up, and they still open a tab. The report records it as a default, but it is a door with no effect.

**How verified:** grep for `auto_float`: written only.

**Suggested fix:** either hide the row until a floating window exists, or make off mean "don't auto-open a tab" (the nearest zgx meaning) and say so in the row's hint.

---

## 12. LOW: tests that can't fail, and a checklist row with no test behind it

**What I found:**
- `ui/tests/device_tab.test.luau:304`: `expect(app:tree("#panel-strip") ~= nil).to_be(true)`. `app:tree` returns a string, so this always passes. The test's claim that "the open tab says so" is never asserted: nothing looks for "Device is off".
- `device_tab.test.luau:309-317`: the name says "and Device leaves the home", but no assertion checks the home.
- `SURFACE-CHECKLIST.md:4380`: "One minute limit and warning clock": HAVE, citing "Luau voice (state machine)". No test touches `LIMIT_S`, nor `FINALIZE_MS` (its `too_long` failure). CLOUD-RULES allows HAVE only when proven by a test.

**How verified:** read the tests; grepped `tests/*.luau` for `LIMIT_S|FINALIZE_MS|too_long`: none.

**Suggested fix:**
- Assert the EmptyState's "Device is off" words.
- Assert `#panel-open-device` is gone after `old_engine`.
- Make the limit testable (`M.LIMIT_S` is a field: a test can set it to 1 and wait), or mark the row PARTIAL.

---

## 13. LOW: Settings → Voice's host calls aren't guarded for a host without them

**Where:** `ui/screens/settings/voice.luau:58-69` (`load`), `:194-200`, `:212`.

**What the code does:** these call `host.call("voice.model" / "voice.inputs" / "voice.remote")` bare. zgx's `ui.call` throws `no host action named …` for a missing action (`zgx-script calls.rs:1095`).

**Failure scenario:** a Luau tree newer than the host binary (a hot-reloaded Dev on an older build). The page build errors and the 3 s timer throws on every tick. `ds/dictation`'s backend and `builtins` use `pcall` for the same reason. The engine side is guarded properly (`device::said` maps unknown methods to `outdated`; EngineInfo capability).

**How verified:** reading, plus the zgx source.

**Suggested fix:** `pcall` each call, as `Dictation.backend` does, and treat a failure as "no microphones / model unknown".

---

## 14. LOW: Rename stays in a Device tab's menu with Device off

**Where:** `ui/screens/panel/init.luau:751-757`.

**What the code does:** `M.tab_menu` offers Rename when `Device.bound(tab)`, whatever `Builtins.on("device")` says, while the tab's body reads "Device is off".

**How verified:** reading.

**Suggested fix:** add `and Builtins.on("device")`.

---

## 15. LOW: a real (non-mock) zgx downloads the 670 MB model and shows a mic that can never record

**Where:** `src/voice.rs:257-259` (a real download), `:283-291` (every real session is `unavailable`), `ui/ds/dictation.luau:57-60` (`available()` = enabled and model ready).

**Failure scenario:** on a zgx build, turning Dictation on fetches 670 MB into `<engine data>/models/…`. The mic then shows in every composer, and every hold says "Dictation unavailable". This costs SSD and bandwidth for a feature the host has no recorder for, and it is a visible door that always fails. It isn't a test or mock leak: tests and mock never fetch.

**How verified:** reading.

**Suggested fix:** have the host publish `capable = false` until crates/voice is wired. While it is false, the download goes through only if the model is already shared with gpui, and the mic stays hidden. Or say "Needs Zeron's recorder" on the row.

---

## Report claims I checked and found true

- **The Settings list really scrolls for a person, not only for the test.** `ds/settings.luau` `Nav` puts the pages in a `ui.scroll` (`:752-753`). The tests' `app:scroll("#settings-nav", 2000)` drives that wheel, and the driver refuses clicks outside a clip. The two new rows (Voice; Device hub) are gpui's too. No window size was changed. The 600 ms wait in `shell_in_place` is plausible wheel latching, not a masked bug. No hidden regression found.
- `ENGINE_METHODS` gains only `ListHubDevices`, `ConfigureDeviceHub` and `TestDeviceHost`, all three used by Settings → Device hub. `settings.engine` checks `ENGINE_METHODS` first, then routes to `device::call`, which checks `device::METHODS` again. `WatchDeviceHub`, `OpenHubDevice` and `SendHubDeviceInput` are not opened to Settings (test `device_hub_s_methods_are_settings_and_go_to_the_hub`). Agent tools (`RunHubDeviceAction`, `DeviceTool*`, the AX tree) are in neither list. Plugins can't reach `device.call` (`plugins/grants.rs` `ACTIONS`).
- Old-engine guards: `EngineInfo` `device-hub-v1` gives `{ outdated = true }`; an `unknown method` error becomes `outdated` (the engine's text is `unknown method: …`, `crates/rpc/src/lib.rs:1063`); `ListHubDevices{inspectOnly}` starts nothing (engine `device_hub/mod.rs:857-870`).
- Nothing in the tests or the mock reaches a real device, microphone or model:
  - The Rust tests use `Mock` directly and a localhost HTTP server for the download.
  - `ZERON_ZGX_MOCK=1` short-circuits every hub call, watch, stream, download and dictation.
  - The Luau tests run on the stubs.
- Wizard parity with gpui `setup.rs:535-580`: Continue and Done need ready and idle; Back needs not busy and idle; Cancel closes; the step tabs are reachable backwards only when idle. Phase parity with gpui `panel_phase` (`mod.rs:160-211`). Device-row gating parity with gpui `pane_tools` (`!has_device`, `device_surface_unavailable`).
- Device off: `follow` lets its watcher go, an open tab's body is replaced (so its watch and stream are cleaned up), the Device hub page leaves the list, and search is gated (`search.luau` `in_order` through `shell.shown`). Agent opens are ignored while off (test).
- The mock stream shows three frames 400 ms apart, then stops (`device.rs:192-203`). A still frame asks for nothing more.
- The model folder and its `verified` marker match gpui (`crates/voice/src/lib.rs:36-75`, `dictation/model.rs:25`). A bad or tampered file is not kept.
- The Rust tests pass. `cargo test -j2 --bin zeron-zgx -- device voice hub_s_methods`: 27 passed, 0 failed, including the device, voice and settings tests the report names.
- The Luau tests pass when run here:
  - "the Device built-in off…" with builtins' door test: 2/2;
  - "dictation: the hold shortcut starts it…": 1/1;
  - "a device the chat's agent opens…": 1/1.
- The report's own statement that recording, H.264, 3D, the hinge, the floating window and reconnect lines are left is accurate.

Not checked: the mock Dev's frame counts and screenshots (no Dev launched, per the brief), the five falsifications (line numbers moved since), and the full UI suite count.
