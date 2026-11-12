# Brief: U28, Device and Voice as built-in plugins

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
SPEC: `.maestro/bundle/zgx-port/SPEC.md` "U28: Phase 6 Device and Voice" ("Ask Reina before dropping. Check #1223."). Reina's word (CLOUD-HANDOFF): Device and Voice become plugins, two of U27c's nine built-ins. Port gpui's Device panel and Voice into zgx behind those plugins. Simulators, real devices and the microphone exist only on the Mac: build what tests and mock can prove, and put every live check on the Mac list. Upstream PR #1223 cannot be read here (no access to `zeronsh/zeron`): put it on the Mac list as "to read on the Mac", with what to look for (anything it changes in the device panel or voice that this port should follow).
Memory: `memory/zeron-device-panel.md` (the t3code Device panel clone, hub guard, hinge facts), `memory/zeron-codex-cu-mcp-and-probe.md` only if relevant. gpui: `crates/ui/src/device_panel/**`, `crates/ui/src/shell/device_tabs.rs`, `crates/ui/src/settings/device_hub.rs`, `crates/ui/src/dictation/**`, `crates/voice*`. Engine RPCs: `ListHubDevices`, `WatchDeviceHub`, `WatchHubDeviceFrames`, `SendHubDeviceInput`, `ConfigureDeviceHub` (grep `crates/engine`, `crates/proto`).
Rows: `SURFACE-CHECKLIST.md` `### Device panel`, `### Device hub`, `### Voice` (both the settings and the composer voice rows: grep "Voice" and "dictat"). Update verdict cells. U27c's report says how built-ins are made and gated: follow it.

## Behavior to deliver, in this order (finish each part with tests green before the next)

1. **Device plugin, Settings > Device hub**: the hub switch, tool rows, versions and Update, platform support and Refresh, agent device access, auto-show floating preview, device hosts list with Test connection and Remove, Add host form with its checks, as gpui, over the engine's RPCs (open the needed ones in `src/settings.rs` `ENGINE_METHODS`, guarded for an old host).
2. **Device panel as a right-panel tab** (added from the tab menu as gpui's `device_tabs.rs`): unavailable reasons, title with tooltip, Rename, the picker (simulators and emulators by platform, Running or Stopped, Open or Start, empty and failed lines, Refresh, host notes), banners, the loading steps, the setup wizard (three steps, footer), the error line, Saved screenshot toast. The live stream view, touch, keyboard, hinge and 3D: build the frame path where zgx can draw an image stream (a `ui.image` fed from `WatchHubDeviceFrames` frames, or name the zgx core change, `native_surface` in zgx-desktop, and leave the row PARTIAL); input as far as the engine RPC goes. Mock: a fixture hub (a stub in the Luau fixtures, and a mock in the host behind `ZERON_ZGX_MOCK=1` returning a fixed device list and a few PNG frames from the repo) so the picker, tab and stream can be proven without a simulator.
3. **Voice plugin**: Settings > Voice (dictation switch and model download progress, microphone select and disconnected, shortcut row, speech model and Remove, Codex voice device and style selects as gpui), and the composer's mic button (upstream's pill already has a mic: wire it to dictation when Voice is on, hide it when off). Recording and transcription need the microphone and the model: build the state machine and UI over the engine or host calls gpui uses, prove it with a fake audio source / fake transcript in tests, and list live recording as Mac proofs.
4. Device and Voice switches in Settings > Plugins (U27c) gate all of the above.

Defaults you choose (where gpui and the mockups are silent) are written in the report under "Defaults to record" for NOTES' acceptance list.

## Keep

Everything earlier units landed. No real devices, no microphone, no real model. Idle 0 frames with the device tab open on a still frame. Reina's habits.

## Owned scope

`ui/screens/settings/**` (device hub, voice pages), `ui/screens/panel/**` (the device tab), `ui/screens/device/**` (new), the composer mic wiring in `ui/ds/composer.luau`, `src/*` (new `src/device.rs`, `src/voice.rs` as needed; never split `shell.rs`, `transcript.rs`, `composer.rs`, `pickers.rs`), `src/settings.rs`, `plugins-builtin/` per U27c, fixtures, tests, locales, v2 copies. `crates/**`: only a gpui-free move of logic the zgx host needs (as U25 made `crates/computer-host`), and only if the host cannot reach it otherwise; name it in the report; never build `crates/ui` or the root `zeron` package.

## Proof

Luau tests per part (settings round trips, picker states, tab open and rename, wizard steps, mic states with a fake source, gating). Rust tests for new host actions, the mock hub and old-host guards. Falsify two. Mock Dev: open the device tab on the mock hub and see the frames; turn Device off and see the tab entry go. Every live device, simulator, hinge and microphone check to the Mac list with exact steps.

Report: `.maestro/topic/zgx-port/u28-report.md`, `## Mac proof list` U28-M1... Working tree only, nothing committed.
