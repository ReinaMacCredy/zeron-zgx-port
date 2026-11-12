## Native hosts

Search scope for every MISSING below is the brief's: `apps/zgx/ui/screens`, `ui/ds`, `ui/account`, `src`, `plugins-builtin`.

### Computer use

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Computer tools work at all with only this app open (desktop host registers with the engine) | crates/ui/src/computer/registration.rs:155 | MISSING | empty: `WATCH_COMPUTER_HOST_REQUESTS`, `computer_`, `cua` in zgx src; only hits are `computer-modern` (math font) and `computers` (machines) | engine? | B |
| Task consent card: "Allow Zeron to use {app}?" or "Allow Zeron to use this Mac?" | crates/ui/src/transcript.rs:13914 | PARTIAL | apps/zgx/src/chat.rs:3338 `if is_approval(questions)` is false for these options, so it falls to the generic question picker in the composer; no card, only reachable while a gpui app hosts Computer | core? | B |
| Call consent card: "Approve this tool call?" | crates/proto/src/computer/cards.rs:268 | PARTIAL | same generic question path as the task card; tool and params not shown as a card | core? | B |
| Consent card app icon, or cursor tile when unknown | crates/ui/src/computer/cards.rs:260 | MISSING | empty: `running_app_icon`, `consent` in zgx src and ds; generic question has no icon slot for it | core? | B |
| Elevated Risk banner with per-app reason (terminals, messages, browsers, files) | crates/ui/src/computer/cards.rs:318 | MISSING | empty: `Elevated Risk`, `elevated_risk`, `risk` for consent in scope | core? | B |
| First-use disclosure line on the card | crates/ui/src/computer/cards.rs:349 | MISSING | empty: `COMPUTER_FIRST_USE_DISCLOSURE`, `Computer use lets Zeron` in scope | core? | B |
| Consent buttons: Allow this conversation or Allow once, Always allow (verified bundle only), Deny | crates/proto/src/computer/cards.rs:286 | PARTIAL | generic question shows the option labels as sent, so "Always allow Safari" reads as a raw option; no primary or bundle-verified logic on the client | core? | B |
| Settled consent row: "Allowed X for this task", "Always allowed X", "Declined X", "Cancelled" | crates/ui/src/transcript.rs:13875 | MISSING | empty: `consent_event_label`, `Allowed` for tools in src/chat.rs; the ask leaves no row | core? | B |
| Consent send failure line on the card | crates/ui/src/transcript.rs:13852 | MISSING | no consent card to carry it; generic ask failure not compared | core? | B |
| Foreground approval card: "Bring {app} to the front?", Allow for this turn, No | crates/ui/src/transcript.rs:14010 | PARTIAL | same generic question path (apps/zgx/src/chat.rs:3338); no app icon or detail line | core? | B |
| Foreground outcome row: "You allowed X to come to the front" or "You kept X in the background" | crates/ui/src/transcript.rs:2505 | MISSING | empty: `foreground_outcome_label`, `come to the front` in scope | core? | B |
| Revoked row: "Desktop access revoked by you", with "(Esc)" when Escape stopped it | crates/ui/src/transcript.rs:14057 | MISSING | apps/zgx/src/chat.rs:2558 `"system" =>` reads only a `switch` or handoff part and returns nil otherwise (`?` at line 2565), so the note never reaches the page | core? | B |
| Paused row: "Paused while you used X" | crates/ui/src/transcript.rs:14064 | MISSING | same system-note drop at apps/zgx/src/chat.rs:2558 | core? | B |
| Left-open row: "Left 2 Ghostty windows open" with a Show action that raises the app | crates/ui/src/transcript.rs:14067 | MISSING | same system-note drop; empty: `activate_app_named`, `windows open` | core? | B |
| Unavailable card: "Computer is unavailable for this turn" with hint | crates/ui/src/transcript.rs:14086 | MISSING | same system-note drop | core? | B |
| Control-denied card: "Computer is off for ordinary turns", Use for this request (prefills /computer-use) | crates/ui/src/transcript.rs:14095 | MISSING | empty: `Use for this request`, `capability_denied`, `COMPUTER_DENIED` in scope | core? | B |
| Setup card: "Computer control needs {permissions}" with Set up | crates/ui/src/transcript.rs:14132 | MISSING | same system-note drop; no Computer setup page to open | core? | B |
| Ready card: "Computer control is ready" once permissions land | crates/ui/src/transcript.rs:14121 | MISSING | empty: `Computer control is ready` in scope | core? | B |
| Tool row label: "Click", "Type in Ghostty", "Open an app" (one title per tool) | crates/ui/src/transcript.rs:14909 | PARTIAL | apps/zgx/src/chat.rs:3161 `("exec", "Used".into(), Some(format!("{}.{tool}"` shows "Used zeron.computer_click"; no action words | core? | B |
| Tool row driven-app icon, cursor glyph otherwise | crates/ui/src/transcript.rs:15458 | MISSING | generic tool row uses kind `exec`; empty: `COMPUTER_CURSOR`, app icon for tools in src/chat.rs | core? | B |
| Tool detail rows, batched JS action labels, hidden output for screenshots and clipboard | crates/ui/src/transcript.rs:1118 | MISSING | empty: `computer_call_rows`, `computer_output_hidden` in zgx src; zeron-proto is a dep (apps/zgx/Cargo.toml:97), so the logic is callable | core? | B |
| `/computer-use` prefix and "Add a request after /computer-use." error | crates/ui/src/composer.rs:10835 | MISSING | empty: `computer-use`, `parse_computer_invocation` in `ui/screens/chat/zeron_commands.luau` and src | core? | B |
| Send preflight: missing permission jumps to Computer setup instead of sending | crates/ui/src/composer.rs:10890 | MISSING | empty: `OpenComputerSetup`, `preflight` for computer in scope | engine? | B |
| Effort tip card: "Desktop actions are faster at Medium effort", Use Medium, Dismiss tip | crates/ui/src/composer.rs:13686 | MISSING | empty: `Desktop actions are faster`, `computer_effort_hint` in scope | core? | B |
| Preview card, live window frame over the transcript's top right | crates/ui/src/computer/preview_card.rs:564 | MISSING | empty: `ComputerPreview`, `WatchComputerEvents`, `GetComputerStillFrame` in src; stills via RPC exist, live frames come from the host | core?/engine? | B |
| Preview placeholder: "Connecting to {app}..." with spinner | crates/ui/src/computer/preview_card.rs:95 | MISSING | no preview card | core? | B |
| Preview "Screen Recording is off" line with Set up pill | crates/ui/src/computer/preview_card.rs:654 | MISSING | no preview card | core? | B |
| Preview status pill: "Click · Calculator · Background action" or "Temporary foreground", "Live" | crates/ui/src/computer/preview.rs:284 | MISSING | no preview card | core? | B |
| Preview badge: "Agent controlling this computer", "Another conversation is controlling" (with why), "Input paused", "Reconnecting to desktop", "Desktop unavailable" with failure history | crates/ui/src/computer/preview.rs:222 | MISSING | no preview card; empty: `Input paused`, `Agent controlling` in scope | core? | B |
| Preview hover controls: menu, pop out or dock, hide | crates/ui/src/computer/preview_card.rs:814 | MISSING | no preview card | core? | B |
| Preview menu: Hide for this task, Hide for all active tasks, Move to floating window, Move to sidebar | crates/ui/src/computer/preview_card.rs:438 | MISSING | no preview card | core? | B |
| Preview drag to float, clamped to window, grab cursor | crates/ui/src/computer/preview_card.rs:297 | MISSING | no preview card | core? | B |
| Preview green check flash when the task ends | crates/ui/src/computer/preview_card.rs:393 | MISSING | no preview card | core? | B |
| Transcript column insets for the docked preview | crates/ui/src/computer/preview_card.rs:102 | MISSING | no preview card | core? | B |
| Sidecar preview thumbnail under the Computer row, click pops it out | crates/ui/src/computer/thumbnail.rs:46 | MISSING | empty: `thumbnail` for computer in `ui/screens/panel`; the Computer row itself (shell/summary.rs:666) is cl-right-side's | core? | B |
| Driving glyph on sidebar row (accent, warning when paused) | crates/ui/src/computer/presence.rs:228 | MISSING | empty: `presence`, `COMPUTER_CURSOR`, `computer` in `ui/screens/shell` | core? | B |
| Driving glyph on the title bar tab | crates/ui/src/shell/tabs.rs:639 | MISSING | same search; tabs region should not count it twice | core? | B |
| Status menu item: cursor plus stacked driven-app icons, pulses while driving | crates/ui/src/computer/native/status_item.rs:232 | MISSING | empty: `NSStatusBar`, `statusItem` in zgx src; zgx docs list no status item either | engine? | B |
| Status menu: header "Computer Use Controls", "No Active Sessions" | crates/ui/src/computer/status_menu.rs:12 | MISSING | no status item | engine? | B |
| Status menu: "Stop Using {app}" per app, across every chat driving it | crates/ui/src/computer/status_menu.rs:94 | MISSING | no status item; empty: `ComputerRevokeDesktop` in src | engine? | B |
| Status menu: "Open chat" or "Open chat · {title}" | crates/ui/src/computer/status_menu.rs:107 | MISSING | no status item | engine? | B |
| Overlay ring and agent cursor on screen | vendor/cua-driver/crates/cursor-overlay (driven from crates/ui/src/computer/host.rs:1809) | MISSING | empty: `set_agent_cursor`, `cua-driver` in zgx src; `cua-driver` is not spawned here | engine? | B |
| Agent cursor colors applied (fill, rim, shadow) | crates/ui/src/computer/cursor_preference.rs:18 | MISSING | empty: `CuaCursorStyle`, `AgentCursorColors` in scope; picker UI is cl-settings's | engine? | B |
| Activation shield: panel over the window, "Zeron is activating this window" | crates/ui/src/computer/native/shield.rs:33 | MISSING | empty: `shield` except the `shield-check` icon (templates/consent.luau) | engine? | B |
| Escape kill switch stops the task, with its notice | crates/ui/src/computer/native/escape_monitor.rs:25 | MISSING | empty: `escape_monitor`, `CGEventTap` in zgx src | engine? | B |
| Take-over: using the driven window pauses input, resumes after | crates/ui/src/computer/preview.rs:953 | MISSING | empty: `takeover`, `user_takeover`, `TakeoverEvent` in zgx src | engine? | B |
| Permission Set up opens the right System Settings pane, per grant | crates/ui/src/computer/native/permissions.rs:185 | MISSING | apps/zgx/src/appshots/mod.rs:35 has the capture and accessibility URLs for Appshots only; no Input Monitoring URL, no Computer path | core? | B |
| Set-up failure text: "Move this app to Applications and reopen", "Quit the other copies..." | crates/ui/src/computer/native/permissions.rs:313 | MISSING | empty: `permission_setup_identity_mismatch` in scope | engine? | B |
| Native browser tool label "Use the Zeron browser" and its host | crates/proto/src/computer/presentation.rs:51 | MISSING | empty: `computer_zeron_browser`, `browser_control` in zgx src; host is shell/browser_control.rs (cl-right-side or browser region) | engine? | B |

### Device panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Device as a right-panel tab, added from the tab menu | crates/ui/src/shell/device_tabs.rs:104 | MISSING | empty: `HubDevice`, `device_hub`, `simulator`, `emulator`, `simctl`, `adb`; `settings/devices.luau` is machines, not simulators | core? | D |
| Device tab unavailable reasons: only from a thread, chat's own computer, engine too old | crates/ui/src/shell/device_tabs.rs:19 | MISSING | same search | core? | D |
| Device tab title with description tooltip | crates/ui/src/shell/device_tabs.rs:236 | MISSING | same search | core? | D |
| Device tab Rename in its menu, inline input, Escape reverts | crates/ui/src/shell/device_tabs.rs:318 | MISSING | same search | core? | D |
| Agent-opened device auto-opens a tab, or floats | crates/ui/src/shell/device_tabs.rs:429 | MISSING | same search; empty: `WatchDeviceHub` in src | core? | D |
| Picker: simulators and emulators grouped by platform, Running or Stopped, Open or Start | crates/ui/src/device_panel/mod.rs:861 | MISSING | same search; empty: `ListHubDevices` in src | core? | D |
| Picker empty and failed lines, "No Android virtual devices found...", Refresh devices | crates/ui/src/device_panel/mod.rs:876 | MISSING | same search | core? | D |
| Host note lines per host in the picker | crates/ui/src/device_panel/mod.rs:968 | MISSING | same search | core? | D |
| Dismissable device error line | crates/ui/src/device_panel/mod.rs:1159 | MISSING | same search | core? | D |
| Banners: host detail, "Starting X... This can take a minute." | crates/ui/src/device_panel/mod.rs:1037 | MISSING | same search | core? | D |
| Loading screen: "Step 1 of 2: open device", "Step 2 of 2: connect video", progress segments | crates/ui/src/device_panel/loading.rs:29 | MISSING | same search | core? | D |
| "Powering off device..." message | crates/ui/src/device_panel/mod.rs:1106 | MISSING | same search | core? | D |
| "Saved screenshot to ..." toast | crates/ui/src/device_panel/mod.rs:712 | MISSING | same search | core? | D |
| Setup wizard: "Set up devices", three steps with step indicator | crates/ui/src/device_panel/setup.rs:619 | MISSING | same search; empty: `ConfigureDeviceHub` in src | core? | D |
| Setup step 1: "Enable the device hub" switch with progress | crates/ui/src/device_panel/setup.rs:433 | MISSING | same search | core? | D |
| Setup step 2: "Check simulator support", Xcode and Android status, Check again | crates/ui/src/device_panel/setup.rs:454 | MISSING | same search | core? | D |
| Setup step 3: "Allow agent control" switch | crates/ui/src/device_panel/setup.rs:477 | MISSING | same search | core? | D |
| Setup footer: Cancel, Back, Continue, Done | crates/ui/src/device_panel/setup.rs:539 | MISSING | same search | core? | D |
| Host update card with Retry | crates/ui/src/device_panel/setup.rs:654 | MISSING | same search | core? | D |
| Stream view: live video of the device | crates/ui/src/device_panel/stream_view.rs:1581 | MISSING | empty: `WatchHubDeviceFrames`, `native_surface` in zgx src; zgx-desktop has `native_surface` (docs/native-surfaces.md, CoreVideo to Metal) but no Luau-level call here | engine? | D |
| Touch by pointer, scroll wheel, trackpad pinch on the screen | crates/ui/src/device_panel/stream_view.rs:1897 | MISSING | same search; empty: `SendHubDeviceInput` in src | core? | D |
| Typing into the device from the keyboard (`DeviceScreen` keys) | crates/ui/src/device_panel/stream_view.rs:1705 | MISSING | same search | core? | D |
| Reconnect button, "Input disconnected, reconnecting...", "Connecting video...", no-video and decoder lines | crates/ui/src/device_panel/stream_view.rs:1820 | MISSING | same search | core? | D |
| Rail: Home, plus Rotate on iOS or Back, Recents, rotate menu on Android | crates/ui/src/device_panel/rail.rs:92 | MISSING | same search; note `ui/ds/rail.luau` is a scrollbar | core? | D |
| Rail: light or dark flip | crates/ui/src/device_panel/rail.rs:390 | MISSING | same search | core? | D |
| Rail: Device tools drawer toggle, Save screenshot, Capturing | crates/ui/src/device_panel/rail.rs:421 | MISSING | same search; empty: `HubDeviceScreenshot` in src | core? | D |
| Rail: Device text size popover | crates/ui/src/device_panel/rail.rs:453 | MISSING | same search | core? | D |
| Rail: Rotate menu, Portrait, Landscape | crates/ui/src/device_panel/rail.rs:539 | MISSING | same search | core? | D |
| Rail: More menu: Float over chat, Close panel, Power off | crates/ui/src/device_panel/rail.rs:631 | MISSING | same search; empty: `ShutdownHubDevice` in src | core? | D |
| Rail: Flat view and Restore 3D view; "Turn off accessibility frames to use 3D" | crates/ui/src/device_panel/rail.rs:236 | MISSING | same search | engine? | D |
| Fold controls: Fold shape, Device stance, Fold and Unfold; Android fold pill | crates/ui/src/device_panel/rail.rs:266 | MISSING | same search; empty: `HubDeviceFold`, `SetHubDeviceHinge` in src | core? | D |
| Hinge poses: Closed, Book, Open, Laptop, Tent | crates/ui/src/device_panel/fold.rs:40 | MISSING | same search | core? | D |
| 3D device scene: per-model body shape, live screen, drag to orbit, snap to views | crates/ui/src/device_panel/scene3d.rs:363 | MISSING | empty: `scene3d`, `metal` in zgx src; zgx has GPU views (docs/gpu-views.md), visuals use wgpu | engine? | D |
| Duo view: two leaves on a hinge in 3D | crates/ui/src/device_panel/duo3d.rs:15 | MISSING | same search | engine? | D |
| Floating device window over the chat | crates/ui/src/device_panel/float.rs:531 | MISSING | same search | engine? | D |
| Float handle: Open in right panel, Close floating preview, grip | crates/ui/src/device_panel/float.rs:379 | MISSING | same search | core? | D |
| Tools drawer, docked when the panel is wide, overlay when narrow | crates/ui/src/device_panel/mod.rs:743 | MISSING | same search | core? | D |
| Tools App: Foreground, Terminate, Relaunch, Open URL, Launch bundle or package | crates/ui/src/device_panel/tools.rs:687 | MISSING | same search; empty: `RunHubDeviceAction`, `WatchHubDeviceAppState` in src | core? | D |
| Tools Simulator: Appearance, Text size, Liquid Glass, Color filter, accessibility toggles | crates/ui/src/device_panel/tools.rs:755 | MISSING | same search | core? | D |
| Tools Emulator: Appearance, Text size, Rotate to, Reduce Motion, Network | crates/ui/src/device_panel/tools.rs:893 | MISSING | same search | core? | D |
| Tools Location: city presets, Latitude, Longitude, Set, Clear | crates/ui/src/device_panel/tools.rs:1005 | MISSING | same search | core? | D |
| Tools Permissions: app id, each permission, Grant, Reset, Revoke | crates/ui/src/device_panel/tools.rs:1061 | MISSING | same search | core? | D |
| Tools Push notification: alert text, Send | crates/ui/src/device_panel/tools.rs:1113 | MISSING | same search | core? | D |
| Tools Event log, "No events yet." | crates/ui/src/device_panel/tools.rs:1132 | MISSING | same search; empty: `WatchHubDeviceEvents` in src | core? | D |

### Voice

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Footer Start voice mic, tooltip "Start voice · Codex orchestrator", hidden without Codex | crates/ui/src/shell/voice_stage.rs:130 | MISSING | empty: `StartVoice`, `Start voice`, `orb`, `VoiceV2` in scope; no voice crate in apps/zgx/Cargo.toml | engine? | D |
| Footer live orb, tooltips "Voice is live · open" and "Hide voice · Esc" | crates/ui/src/shell/voice_stage.rs:179 | MISSING | same search; no orb file (`rg --files apps/zgx/ui` for orb, voice, waveform is empty) | engine? | D |
| Failed start popover, warning dot, Dismiss; next press retries | crates/ui/src/shell/voice_stage.rs:215 | MISSING | same search | engine? | D |
| Rejection reasons: Codex required, ChatGPT sign-in, official installer, microphone, Busy | crates/ui/src/voice.rs:389 | MISSING | same search; words live in crates/ui, enum in zeron-proto | engine? | D |
| Voice stage: full window, blooms out of the footer | crates/ui/src/shell/voice_stage.rs:352 | MISSING | same search | core? | D |
| Stage orb reacting to microphone and speaker levels | crates/ui/src/orb/orb.rs:336 | MISSING | same search; `zeron_orb` is gpui-free, painter is not | core? | D |
| Stage caption: live words veil in, old turn fades out | crates/ui/src/shell/voice_stage.rs:489 | MISSING | same search; `zeron_veil` not a zgx dep | core? | D |
| Call bar: clock and host name ("This device") | crates/ui/src/shell/voice_stage.rs:580 | MISSING | same search | core? | D |
| Call bar: Mute, key M | crates/ui/src/shell/voice_stage.rs:617 | MISSING | same search | core? | D |
| Call bar: Transcript, "Codex is asking you something" when waiting | crates/ui/src/shell/voice_stage.rs:642 | MISSING | same search | core? | D |
| Call bar: End | crates/ui/src/shell/voice_stage.rs:678 | MISSING | same search | core? | D |
| Stage: Back to chats, Esc keeps the call running | crates/ui/src/shell/voice_stage.rs:710 | MISSING | same search | core? | D |
| Composer orb above the orchestrator chat, Open voice | crates/ui/src/shell/voice_stage.rs:279 | MISSING | same search | core? | D |
| Call start and end sounds | crates/ui/src/voice.rs:138 | MISSING | empty: `play_voice`, voice sound in zgx src | core? | D |
| Hidden orchestrator chat stays off the sidebar | crates/ui/src/voice.rs:1 | HAVE | apps/zgx/src/sessions.rs:473 `if id.starts_with(ORCHESTRATOR)`, filters the chat list with prefix `voice-orchestrator-` (line 82) | - | D |
| Remote or chosen voice device: this device streams audio to Codex there | crates/ui/src/voice/remote.rs:1 | MISSING | same search; `zeron-voice-media` and `zeron-voice-session` are not zgx deps | engine? | D |
| Microphone permission flow | crates/ui/src/voice/permissions.rs:1 | MISSING | empty: `microphone` outside ds; no `AVCapture` in zgx src or Cargo.toml | engine? | D |
| Composer mic button, hold to talk, labels "Hold to dictate", "Release to transcribe" | crates/ui/src/composer.rs:12643 | PARTIAL | apps/zgx/ui/ds/composer.luau:1385 draws the mic with `on_click = props.on_dictate`, always shown (line 1936); no screen passes `on_dictate` (`rg dictat ui/screens` empty), so the button is dead | engine? | D |
| Hold shortcut, default Cmd+D, with assistive tap | crates/ui/src/settings.rs:2277 | MISSING | empty: `toggle_dictation`, `mod-d` in zgx ui and src | core? | D |
| Status line: Getting ready, Listening, Transcribing, No speech, Dictation unavailable, Dictation stopped | crates/ui/src/composer.rs:12832 | MISSING | ds has only the word "Listening" on its track (composer.luau:1557); empty: other states in locale_en | core? | D |
| Dismiss or Cancel dictation button | crates/ui/src/composer.rs:12803 | PARTIAL | apps/zgx/ui/ds/composer.luau:1208 `on_click = props.on_cancel_dictation`, ds only, not wired | core? | D |
| Listening track: glass plate, live waveform from mic level, morph in and out | crates/ui/src/composer.rs:12943 | PARTIAL | apps/zgx/ui/ds/composer.luau:1518 `voice_track()` with shader bars, ds only, not wired; its bars are not driven by audio | engine? | D |
| One minute limit and warning clock | crates/ui/src/dictation.rs:186 | PARTIAL | apps/zgx/ui/ds/composer.luau:323 `VOICE_LIMIT, VOICE_WARN = 60, 10`, ds only, not wired | core? | D |
| Escape cancels dictation | crates/ui/src/composer.rs:4573 | PARTIAL | apps/zgx/ui/ds/composer.luau:1832 `if dictating() and e.key == "Escape"`, ds only, not wired | core? | D |
| On-device transcription (Parakeet), text lands in the draft | crates/ui/src/dictation.rs:76 | MISSING | empty: `parakeet`, `zeron-voice` in apps/zgx/Cargo.toml | engine? | D |
| Settings card: Dictation switch with download progress and cancel | crates/ui/src/dictation/model.rs:494 | MISSING | no Voice page in `ui/screens/settings/init.luau`; empty: `Downloading`, `dictation_enabled` | engine? | D |
| Settings card: Microphone select, System default, Disconnected microphone | crates/ui/src/dictation/model.rs:516 | MISSING | same search | engine? | D |
| Settings card: Shortcut row, "Hold to talk, release to transcribe" | crates/ui/src/dictation/model.rs:561 | MISSING | same search | core? | D |
| Settings card: Speech model Parakeet v3, Remove, its errors | crates/ui/src/dictation/model.rs:580 | MISSING | same search | engine? | D |
| Settings card: Codex voice device, "End the call to change devices", unavailable device | crates/ui/src/dictation/model.rs:373 | MISSING | same search | core? | D |
| Settings card: Codex voice style | crates/ui/src/dictation/model.rs:340 | MISSING | same search | core? | D |

### Appshots

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Global shortcut captures the front window while another app has focus | crates/ui/src/appshots/macos.rs:531 | PARTIAL | apps/zgx/src/appshots/macos.rs:117 `fn RegisterEventHotKey(` works for key plus modifier only; default is `ctrl+alt+space` (mod.rs:44), comment there says "the shipping app's", which is wrong on macOS | core? | - |
| Default macOS hotkey: press both Command keys; also both Option, both Shift | crates/ui/src/appshots/shortcut.rs:7 | MISSING | empty: `chord`, `command-command`, `double` in src/appshots and settings; `Shortcut::parse` (mod.rs) requires a named key | core? | - |
| Input Monitoring grant the chord needs | crates/ui/src/appshots/macos.rs:498 | MISSING | settings page has only capture and text; empty: `input_monitoring` in zgx | core? | - |
| "None": no hotkey at all | crates/ui/src/appshots/shortcut.rs:124 | MISSING | apps/zgx/ui/screens/settings/appshots.luau `combo_of` always yields a combination; no clear path | template? | - |
| Capture flash animation over the captured window | crates/ui/src/appshots/macos.rs:1018 | MISSING | empty: `flash` in apps/zgx/src/appshots and ds | core? | - |
| Capture sound | crates/ui/src/appshots.rs:36 | HAVE | apps/zgx/src/appshots/mod.rs:539 `include_bytes!("../../../../crates/ui/assets/sounds/appshot.wav")`, same wav, played on success when on | - | - |
| ScreenCaptureKit first, CoreGraphics fallback, full-screen Spaces work | crates/ui/src/appshots/macos.rs:662 | HAVE | apps/zgx/src/appshots/macos.rs:393 `ScreenCaptureKit Appshot failed ({error}); using CoreGraphics`, same order | - | - |
| Window text via Accessibility, sent as untrusted observed content | crates/ui/src/appshots.rs:756 | HAVE | apps/zgx/src/chat.rs:1346 `crate::appshots::with_appshots(&words, &shots)`, full path from send to engine | - | - |
| Zeron comes forward after a capture | crates/ui/src/appshots/macos.rs:1128 | HAVE | apps/zgx/src/appshots/mod.rs:528 `macos::foreground_after_capture();` on success | - | - |
| "Switch to another app to capture an Appshot." and other capture errors | crates/ui/src/shell.rs:4780 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:150 `toast.show` with the host's message; a toast where gpui uses the composer's error line | - | - |
| Permission error points to Settings > Appshots (words, not a link, in both) | crates/ui/src/appshots.rs:592 | HAVE | apps/zgx/src/appshots/mod.rs:81 same text, "Open Zeron Settings → Appshots" | - | - |
| Composer chip: window picture with app icon on its corner | crates/ui/src/composer.rs:9220 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:464 `elseif item.kind == "appshot" then`, pushed by screens/chat/appshots.luau:129; a chip's size rather than gpui's strip tile | - | - |
| Chip tooltip: "{title} / {app}", title dropped when it echoes the app | crates/ui/src/composer.rs:714 | PARTIAL | apps/zgx/ui/screens/chat/appshots.luau:67 name is title or app, meta `{app} · Appshot`; no echo rule | template? | - |
| Chip click previews the picture | crates/ui/src/composer.rs:9314 | HAVE | apps/zgx/ui/ds/composer.luau:1636 `(c.kind == "image" or c.kind == "appshot")` feeds the lightbox; line 1653 uses it since screens pass no `on_open_cargo` | - | - |
| Chip hover remove | crates/ui/src/composer.rs:9264 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:171 `local function cross(item`, remove from the cargo strip | - | - |
| Chip entrance animation | crates/ui/src/composer.rs:8147 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:771 `enter = { opacity = { 0, 1 }, scale = { 0.9, 1 }`, generic to chips | - | - |
| 96 MB staged limit with message | crates/ui/src/composer.rs:8137 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:39 `M.MAX_STAGED = 96 * 1024 * 1024`, toast at line 112 | - | - |
| Destination: Automatic, Last session, New session | crates/ui/src/shell.rs:4711 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:110 `function M.land(shot: any)` routes on the persisted destination | - | - |
| Automatic picks the session you just used or just sent to, within a recent window | crates/ui/src/appshots.rs:273 | PARTIAL | apps/zgx/ui/screens/chat/appshots.luau:121 is open session, else new chat; no recency window or last-interaction memory | template? | - |
| Sent message card: picture, "{App} · Appshot", window title | crates/ui/src/transcript.rs:10471 | HAVE | apps/zgx/ui/ds/user_message.luau:265 `local shot = a.appshot`, tagged by apps/zgx/src/chat.rs:2503 | - | - |
| Sent card app icon | crates/ui/src/transcript.rs:10570 | MISSING | apps/zgx/ui/ds/user_message.luau:269 column has the picture and two lines; no icon in it | template? | - |
| Sent card states: "Uploading Appshot...", "Loading Appshot...", "Appshot unavailable" | crates/ui/src/transcript.rs:10536 | MISSING | empty: `Uploading Appshot`, `Appshot unavailable` in locale_en and user_message | template? | - |
| Context block hidden from the shown message | crates/ui/src/appshots.rs:1071 | HAVE | apps/zgx/src/chat.rs:2484 `crate::appshots::split_appshots(&words)` before display | - | - |
| Queued message keeps its Appshots | crates/ui/src/appshots.rs:805 | HAVE | apps/zgx/ui/screens/chat/store.luau:90 `appshots: { any }?` on the queued message, filled by screens/chat/composer.luau:783 `Appshots.of_cargo(carried)` | - | - |
| A failed send restores its Appshots to the composer | crates/ui/src/composer.rs:8792 | UNSURE | apps/zgx/ui/screens/chat/composer.luau:801 says "the draft stays"; settle by failing a send with a staged Appshot and checking the chip stays | core? | - |
| Linux portal window picker, "Select window" | crates/ui/src/appshots/linux/portal.rs:222 | MISSING | apps/zgx/src/appshots/mod.rs:31 `#[cfg(target_os = "macos")] mod macos;` only; no Linux backend. macOS has no picker in either app | core? | - |
| Linux X11 capture and AT-SPI text | crates/ui/src/appshots/linux/x11.rs:294 | MISSING | same; empty: `atspi`, `x11` in src/appshots | core? | - |
| `zeron appshot` command captures in the running app | crates/ui/src/appshots.rs:672 | MISSING | apps/zgx/src/main.rs:208 `Appshots from the command line aren't in this app yet` | core? | - |

### UI driver

The brief calls the zgx driver uncommitted. `git log` shows `apps/zgx/src/app_api.rs`, `crates/mcp/src/ui_driver/zgx.rs` and `scripts/run-zgx-dev.sh` landed in d6692a36c and `git status --short` shows only `.omo/`, `.openidea/`, `skills/`, so these rows read committed code. The rename `zeron ui` to `zeron app` also landed there (`zeron ui` still works, hidden). `zgx-script` below is the zgx git dependency at rev 99a50ad (apps/zgx/Cargo.toml:45), read in `~/.cargo/git/checkouts`. Every zgx row needs `--inspect`, which a beta build never passes (docs/app-api.md:20); gpui observe works in every build.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Descriptor, `zeron app list`, `--target` | crates/ui/src/ui_driver/server.rs:188 | HAVE | apps/zgx/src/app_api.rs:48 `protocol: UiDriverProtocol::Zgx`; same run-dir descriptor, written at main.rs:827 under `--inspect` | - | O |
| `app_inspect` and `app_drive` reach the app | crates/mcp/src/ui_driver.rs:589 | HAVE | crates/mcp/src/ui_driver.rs:590 `return zgx::request(app, request).await;`, and a test keeps the drive refusal for the caller's engine | - | O |
| `launch` and `quit` of a Dev app, `--mock` | crates/mcp/src/ui_driver/launch.rs:100 | HAVE | crates/mcp/src/ui_driver/launch.rs:101 `(ZGX_SCRIPT, "zgx-dev", "Zeron Beta Dev")`; scripts/run-zgx-dev.sh sets `ZERON_ZGX_MOCK=1` | - | O |
| `tree` | crates/ui/src/ui_driver/tree.rs:1 | HAVE | crates/proto/src/ui_driver.rs:18 `"tree"`, passed through by crates/mcp/src/ui_driver/zgx.rs:102 as `cmd` | - | O |
| `snapshot`, PNG file, works on a locked Mac | crates/ui/src/ui_driver/capture.rs:67 | HAVE | crates/mcp/src/ui_driver/zgx.rs:129 `fn kept_snapshot(` copies to `~/.zeron/run/shots` or `path` | - | O |
| `state` | crates/ui/src/ui_driver/mod.rs:377 | PARTIAL | zgx-script inspect.rs:791 `"state" =>` lists named script states; gpui's gives route, windows, clock. Different content, same name | core? | O |
| `wait` | crates/ui/src/ui_driver/selector.rs:1 | HAVE | zgx-script inspect.rs:1233 `"wait" =>`, listed in crates/proto/src/ui_driver.rs:29 | - | O |
| `frames` | crates/ui/src/ui_driver/frames.rs:1 | HAVE | zgx-script inspect.rs:1059 `"frames" =>`, where each frame's time went | - | O |
| `frames` or `track` with `during` | crates/ui/src/ui_driver/frames.rs:1 | MISSING | crates/mcp/src/ui_driver/zgx.rs:11 `during` is in `NATIVE_FIELDS`, refused before sending | core? | O |
| `track` | crates/ui/src/ui_driver/frames.rs:1 | MISSING | docs/app-api.md:43 "Not on zgx until a port needs them: `clock`, `compare`, `audit`, `track`, scenario files" | core? | O |
| `audit` (accessibility rules) | crates/ui/src/ui_driver/audit.rs:1 | MISSING | docs/app-api.md:43; zgx `lint` is a script linter, not this | core? | O |
| `compare` against an HTML mockup | crates/ui/src/ui_driver/compare.rs:1 | MISSING | docs/app-api.md:43; refused by zgx.rs `wire` | core? | O |
| `record`: a person's clicks and keys into a scenario file, secrets redacted | crates/ui/src/ui_driver/record.rs:1 | PARTIAL | zgx inspect `record` plus `replay` tape a scroll gesture only (zgx docs/agents/inspect.md:172); no clicks, no scenario file | core? | O |
| `zeron app scenario` file runner | crates/mcp/src/ui_driver.rs:1 | MISSING | docs/app-api.md:43 | core? | O |
| `clock`: pause and step animations | crates/ui/src/ui_driver/clock.rs:1 | MISSING | docs/app-api.md:43; gpui's `motion_clock` has no zgx call found | core? | O |
| Drive: `click`, `drag`, `scroll`, `key`, `type`, `set` | crates/ui/src/ui_driver/input.rs:1 | HAVE | crates/proto/src/ui_driver.rs:36 `ZGX_DRIVE_COMMANDS`, test at crates/mcp/src/ui_driver/zgx.rs confirms the mapping of `node`, `to`, `keys` | - | O |
| Drive: `move` | crates/ui/src/ui_driver/input.rs:1 | HAVE | crates/proto/src/ui_driver.rs:38 `"hover"` does the job under another name; `move` itself is refused | - | O |
| Drive: `press`, `action` (AccessKit action on an element, gpui action by name) | crates/ui/src/ui_driver/input.rs:1 | MISSING | crates/mcp/src/ui_driver/zgx.rs test: `(json!({ "action": "press" }), "has no `press`")`; `command` is the nearest | core? | O |
| Selectors: role, name, ref, `select`, `nth`, coordinates | crates/ui/src/ui_driver/selector.rs:1 | PARTIAL | crates/mcp/src/ui_driver/zgx.rs:11 refuses `ref`, `select`, `nth`, `x`, `y`; zgx's own `node` grammar (`#id`, `"Name"`, `role:button`, `@12`) replaces them | core? | O |
| Reading and driving pages inside a web view | crates/ui/src/ui_driver/web.rs:61 | UNSURE | crates/ui/src/ui_driver/web.js has no zgx port; zgx inspect docs do not mention web views. Settle by running `tree` on an open HTML pane | core? | O |
| Observe on a release build | crates/ui/src/ui_driver/server.rs:193 | MISSING | docs/app-api.md:20 "`--inspect`, never a beta build"; a beta cannot be observed at all | core? | O |

### Other

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `ZERON_FRAME_STATS=1` frame cost logging (a log, not an overlay; no visible surface in gpui) | crates/ui/src/frame_stats.rs:8 | PARTIAL | zgx-script inspect.rs:1059 `"frames" =>` gives frame time on demand; no always-on log | core? | - |
| PR page floating chat orb: count, working, dot marks | crates/ui/src/dock_orb.rs:49 | MISSING | empty: `\borb\b`, `chat_float` in plugins-builtin/github and git; `dock` there is a commit dock. Not a voice surface; callers are pull_request_chat.rs:151 and pull_requests/git.rs:4761 | plugin? | C |

### Coverage notes

- Files with no user-visible surface of their own:
  - crates/ui/src/computer.rs: module root plus the `ZERON_CUA_PROBE` proof knob.
  - crates/ui/src/computer/driver.rs: finds the bundled binary.
  - crates/ui/src/computer/desktop_lifecycle.rs: cleanup on quit.
  - crates/ui/src/computer/runtime_ownership.rs: driver runtime directory marker.
  - crates/ui/src/computer/protected_surfaces.rs: tracks whether a consent or setup card is showing, read by shell/browser_control.rs:112 and the host.
  - crates/ui/src/computer/host/client.rs, crates/ui/src/computer/host/process.rs, crates/ui/src/computer/host/seams.rs, crates/ui/src/computer/host/support.rs, crates/ui/src/computer/host/tests.rs: cua-driver process and protocol, tests.
  - crates/ui/src/computer/native.rs, crates/ui/src/computer/native/desktop_events.rs, crates/ui/src/computer/native/escape_classifier.rs, crates/ui/src/computer/native/frame_tap.rs, crates/ui/src/computer/native/probe.rs, crates/ui/src/computer/native/release_held_input.rs, crates/ui/src/computer/native/window_frame_stream.rs, crates/ui/src/computer/native/window_info.rs: event, frame and window mechanism behind the rows above.
  - crates/ui/src/device_panel/geometry.rs: layout math.
  - crates/ui/src/device_panel/h264.rs, crates/ui/src/device_panel/metal3d.rs: decode and Metal rendering for the stream and 3D rows.
  - crates/ui/src/dictation/glass.rs, crates/ui/src/dictation/meter.rs, crates/ui/src/dictation/waveform.rs, crates/ui/src/dictation/permission.m: the listening track's plates, level envelope, bars, and the microphone permission call.
  - crates/ui/src/orb/mod.rs, crates/ui/src/orb/paint.rs: re-export and painter for the orb row.
  - crates/ui/src/appshots/linux/mod.rs, crates/ui/src/appshots/linux/atspi.rs: Linux backend wiring, covered by its rows.
  - crates/ui/src/ui_driver/mod.rs, crates/ui/src/ui_driver/server.rs, crates/ui/src/ui_driver/tree.rs: dispatch and socket, covered by rows; crates/ui/src/ui_driver/web.js is the web.rs page script.
  - crates/ui/src/window_capture.rs: pixels only, used by shell/switcher.rs:42 (frame-nav's card) and ui_driver/capture.rs:67, web.rs:61.
- Control-on disclosure card: `render_computer_notice` has a branch, but transcript.rs:1964 returns no row for `Disclosure`, so it is not visible and has no row.
- Landing, shared host code, measured by `gpui` count per file:
  - Free of gpui, can lift to a shared crate rather than be rewritten: computer/host.rs and host/*, native.rs and native/*, driver.rs, runtime_ownership.rs, desktop_lifecycle.rs, cursor_preference.rs; device_panel/h264.rs, duo3d.rs; dictation/meter.rs; voice/remote.rs, voice/permissions.rs; appshots/linux/atspi.rs, portal.rs, mod.rs. status_item.rs is gpui-free but consumes status_menu.rs's model, which has only `App` and `Entity` to strip. scene3d.rs has 9 gpui mentions, not separated further.
  - zgx deps today are zeron-cli, proto, launch, notify, update, visual, plugin-guard (apps/zgx/Cargo.toml:96), not zeron-ui or zeron-engine; `zeron-ui` itself cannot be a dep without gpui. So `engine?` in these rows means move the host out of crates/ui, not add a new RPC: the engine methods exist (crates/rpc/src/lib.rs:424 hub, :543 Computer host, plus `*VoiceV2`).
  - Must be redrawn in Luau: preview_card.rs, thumbnail.rs, cards.rs, device_panel/mod.rs, stream_view.rs, tools.rs, rail.rs, setup.rs, float.rs, shell/device_tabs.rs, shell/voice_stage.rs, dictation/model.rs, orb painter.
  - Device video: zgx-desktop has `native_surface` for CoreVideo BGRA and NV12 on Metal (zgx docs/native-surfaces.md), so h264.rs to a CVPixelBuffer could land without a CPU readback, but no Luau call exposes it in this app; rg of apps/zgx/src is empty. The 3D scene would go through zgx GPU views (docs/gpu-views.md), not read further.
  - Status item, shield, overlay ring and Escape tap are AppKit or cua-driver and live outside the drawn UI, so zgx's renderer is not the limit for them; empty in zgx-desktop too for `NSStatusBar`.
  - Nothing here is `plugin?` except the PR orb: apps/zgx/src/plugins/grants.rs has no Computer, simulator or Voice grant (`zeron.devices` is machines), and these need host calls.
- Could not fully check:
  - Generic question path for consent was read, not run; the labels shown there are inferred from `ask_value`.
  - Web pages under the zgx driver, and failed-send Appshot restore (see UNSURE rows); not run because of the read-only limit.
  - zgx GPU view fit for the 3D scene: named from the zgx docs list only.
- Belongs to another region:
  - crates/ui/src/settings/computer.rs, settings/device_hub.rs, settings/appshots.rs, settings/devices.rs: in cl-settings's file list, including per-app Always allow list (settings/computer.rs:1001), action history, cursor colors, preview size and placement. Against zgx: `screens/settings/appshots.luau` exists, no Computer page, no Device hub page.
  - crates/ui/src/shell/summary.rs:666 Sidecar Computer row and summary.rs:676 device rows ("You", "Agent"): cl-right-side.
  - crates/ui/src/transcript.rs:14909 `device_chip_content`, device tool rows: cl-transcript.
  - crates/ui/src/computer/cards.rs `computer_card` and `computer_event_row` are shared renderers: crates/ui/src/transcript/secret_card.rs:133 (cl-transcript) and the composer's resume compaction card at crates/ui/src/composer.rs:13640 (cl-composer-pills) use them.
  - Settings > Voice rows come from crates/ui/src/dictation/model.rs, my file, and are in the Voice table here: cl-settings should not repeat them.
  - crates/ui/src/dock_orb.rs callers pull_request_chat.rs:151, pull_requests/git.rs:2626 and 4761: cl-pr-git should reference the orb row above.
  - crates/ui/src/appshots.rs:657 `start_quick_capture` and the chord's Quick capture half (settings/appshots.rs:77): quick capture, cl-tasks-supervisor or cl-palette-chrome.
  - apps/zgx/ui/screens/settings/shortcuts.luau:109 Appshot row and crates/ui/src/settings/shortcuts.rs:883: cl-settings.
- Usage: `.maestro/topic/zgx-port/thread-usage-report.md` has no Appshots line, so those rows stay `-`. Section 5 of it names the zgx driver as the first thing to port, which is a stronger signal than its O tag.
- Inventory coverage (`.maestro/topic/integrate-v02136/zgx-inventory.md`): line 60 Appshots, line 92 and 293 settings page (cl-settings), line 194 Computer use, line 195 Device panel, line 232 Dictation, line 233 Voice and dock orb (dock orb is the PR page's, not voice), line 302 UI driver (stale: `ui_driver` now reaches zgx), line 393 host only in gpui. Line 98 and 297 Devices are machines.
