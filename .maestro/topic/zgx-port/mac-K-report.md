# Lane K: Settings > Appshots, the fork's AppSnap page on zgx

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. zgx Dev 77, gpui Dev 85.

Status: DONE. Commits on `mac-stretch`: `aee672ae2` (the port), `504ecd383` (two layout fixes seen on Dev 77), `e0e11d61a` (Quick capture read as gpui; type check clean), `c45a6177c` (chip's remove disc opacity). No zgx-fork change, no rev bump, no v2 file touched.

## 1. Differences, zgx (upstream's page) vs gpui fork (main, after 488a75ad and later commits)

gpui sources read: `crates/ui/src/settings/appshots.rs`, `settings/permission_guide.rs`, `appshots.rs`, `appshots/shortcut.rs`, `appshots/macos.rs`, `composer.rs` (`render_appshot_strip`), `shell.rs` (`receive_appshot`), `lib.rs` (`start_appshot_service`), `settings.rs` (`migrated`). Later fork commits that changed it: 7dda82a7d (Quick capture chord row on this page), c405c64b0 (Appshots intro sheet removed), 8cd90017e, 8c46b0cf4.

| # | Area | zgx today (upstream) | gpui fork | Verdict |
|---|---|---|---|---|
| D1 | Page head | title + description, Restore defaults in trail | page note "Capture another app's frontmost window directly into a session.", Restore defaults | port (copy) |
| D2 | Intro | Settings row, gallery icon | card, screen-capture icon in a 32 px bordered well, title "Take an Appshot to show your agent another app's window", body "Press your hotkey while any app is frontmost..." | port |
| D3 | Capture rows order | Enable, Sound, Shortcut, Destination | Enable, Hotkey, Destination, Capture sound | port |
| D4 | Enable status line | Off / Listening: press X / Allow Screen Recording / unavailable | adds "No hotkey selected", Input Monitoring line, "Listening — press ⌘ + ⌘ to snap" | port |
| D5 | Enable switch | sets the setting only | also asks macOS once for the first missing grant (Input Monitoring if a chord, then Screen Recording) and opens that pane's guide | port |
| D6 | Hotkey control | key recorder (default ⌃⌥Space), Carbon hot key, Ready/Set up badge | macOS: dropdown ⌘ + ⌘ (default), ⌥ + ⌥, ⇧ + ⇧, None; one flagsChanged event tap; description "Press both ⌘ keys simultaneously"; refuses the chord Quick capture holds | port (host tap + Luau menu) |
| D7 | Old combos | n/a | a recorded non-chord combo on macOS reads as the default (settings.rs `migrated`) | port |
| D8 | Destination control | Select | three choice chips beside the description | port, as zgx's Segmented under the description (beside it, ds Settings.Row keeps 350 pt of text and drew the chips over the words) |
| D9 | Automatic destination | the open session, else a new chat | Synara's 60 s affinity: last interaction within 60 s wins, else the previous snap's session within 60 s, else a fresh session | port |
| D10 | Sound | switch + Preview, sound plays as soon as the capture is staged | outline Preview + switch; sound after the flash fades, right before delivery | port |
| D11 | Permissions | Window capture + Application text, Ready/Required badges, Allow then Open System Settings, "Check again" | macOS permissions card: Input Monitoring / Screen Recording / Accessibility, badge Granted / Denied / Not requested yet, Grant (asks, deep-links, expands a three-step guide, 2 s poll while open, auto-closes with "Permission granted. X is ready for Appshots."), Hide steps; Permission status row with Recheck permissions (Rechecking… then "Permissions unchanged..." notice) | port |
| D12 | Guide's Restart Zeron button | none | shown when running from an .app (`can_restart_app`) | left: zgx has no relaunch-after-exit host action outside the updater; listed below |
| D13 | Quick capture card | none | "Quick capture to Tasks" row with the same chord menu (⌥ + ⌥ default on Mac), sharing the tap | port: the chord brings zgx forward and toggles zgx's existing quick capture (`screens/tasks/capture`), not gpui's floating bar over another app |
| D14 | Capture flash | none | white 34% flash panel over the captured window, 35 ms in / 170 ms out, skipped on Reduce Motion | port |
| D15 | Composer chip | 208x128, 4 px inset, bottom gradient, icon + "title / app" | same, remove disc 0.7 resting / 1.0 on hover | already the fork's, compared in code; the one delta (zgx disc 0.56 / 0.8) ported in `c45a6177c`. No live chip shot: the mock Dev has no project, so no composer to land on (the chip renders in the Luau capture tests) |
| D16 | Welcome sheet | none | was one-time in 488a75ad, removed by c405c64b0 | nothing to port |
| D17 | Storage | `ui.persist` keys `appshots_*`, carried once from ui-settings.json | `ui-settings.json`: `appshotsEnabled`, `appshotSoundEnabled`, `appshotDestination` (automatic / last-session / new-session), `keymap.captureAppshot` | port (in place, both apps read the same file) |
| D18 | Linux recorder | n/a (zgx host is macOS-only for Appshots) | Linux keeps the recorder | keep-upstream: zgx Appshots host has no Linux backend |
| D19 | Gate | Builtins.on("appshots") and enabled | enabled only | port (lane J takes it out of Plugins) |

## 2. Items (worktree, uncommitted until the commit line below)

### Host (`apps/zgx/src/appshots/`)
- Carbon hot key, `Shortcut` parser and the layout keycode lookup are gone; in their place the shipping app's `ChordKeys` / `ChordWatch` / `ModifierChordTap` (copied from `crates/ui/src/appshots/macos.rs`: zgx doesn't link `crates/ui`). One listen-only flagsChanged tap serves the Appshot and Quick capture chords; a tap that can't install (no Input Monitoring) is retried at every `appshots.refresh` (the page's 2 s poll while a guide is open). `ChordWatch::flags_changed` returns whether the event completes the chord, so it's testable without the channel.
- Input Monitoring: `CGPreflightListenEventAccess` / `CGRequestListenEventAccess`; state carries `input`.
- Flash: `play_capture_flash` ported (34% white panel, 35 ms in / 170 ms out, skipped on Reduce Motion); `Captured`/`Staged` carry the window's `bounds`. Order as gpui's `start_appshot_service`: capture, flash and wait for the fade, sound, publish, foreground.
- Storage in place: `Prefs` reads `appshotsEnabled`, `appshotSoundEnabled` (falling back to `soundEnabled` as gpui's loader), `appshotDestination`, `keymap.captureAppshot`, `keymap.quickCapture` from the engine's `ui-settings.json` (a non-chord hotkey reads as the default, gpui's `migrated`). A change writes only the keys that changed, merging into the existing `keymap` object (every other shortcut kept), through `settings::write_settings_at` (now `pub(crate)`). Nothing is written until the file has been read (`loaded`), so a launch can't overwrite Reina's choices with defaults. A chord equal to the other hotkey is refused host-side too.
- `appshots.state` now: `{ app, platform, loaded, enabled, sound, hotkey, quick_capture, destination, shortcut_ready, capture, text, input }`; `appshots.quick` counts Quick capture chords; actions `configure`, `refresh`, `request {which, open}`, `open_settings {which}`, `capture`. `app` is the bundle's display name (the name System Settings lists).
- `migration.rs` / `carried_settings.rs`: the three Appshots keys are `Home::InPlace`, the old `appshots_*` persist carry and its tests are gone, a Mac Quick capture chord is no longer "left" (read in place).

### Luau
- `screens/chat/appshots.luau`: choices are `ui.state`s synced both ways with the host (host to here when `loaded`; a change here sends only the changed keys). `M.active()` is `M.enabled:get()` (lane J takes Appshots out of Plugins; agreed by message). Automatic destination ported as `M.resolve_automatic` (60 s, interaction vs last snap, newer wins; a new chat is no target). Interaction = going to a session or the new chat, and typing in a composer. Quick capture chord opens `screens/tasks/capture`.
- Incidental fix: a capture is pushed into the destination's own draft (`shared.push_cargo(key, ...)`); before, `shared.cargo:push` put it in the draft still shown, so New session and Last session (and Automatic going back) staged into the wrong draft. Also upstream compared `route.current.name` with `"new"`, a name the route never has (the new chat page is `"home"`).
- `screens/settings/appshots.luau` rewritten to gpui's page: page note, intro card with the screen-capture icon in a 32 px bordered well, Capture (Enable with status line, Hotkey chord menu, Destination as a segmented control, Capture sound + Preview), Quick capture to Tasks, macOS permissions (three rows, dot badge Granted / Denied / Not requested yet, Grant / Hide steps, the three-step guide with Open X settings, the watching line with a spinner, the stale-grant note; folds with "Permission granted. X is ready for Appshots."), Permission status with Recheck (350 ms Rechecking…, then "Permissions unchanged..." when Input Monitoring for a chord or Screen Recording is missing), per-row resets and Restore defaults.
- `screens/settings/shortcuts.luau`: the Appshot row shows the chord ("⌘ + ⌘"); the shell-shortcut conflict check against the Appshot combo is gone (a chord can never equal a key combination).
- Locales: `settings.appshots.*` replaced in en and zh-Hans; icon `screen-capture` added (`ui/assets/icons/ui/screen-capture.svg` from `crates/ui/assets/icons`, regenerated `ds/icon_svgs.luau`).

## 3. Proof

### Tests (worktree `apps/zgx`, env cleaned)
- Rust `cargo test --bin zeron-zgx -- appshot migration carried_settings declarable icons`: 42 + 1 passed. New: `appshots::macos::tests::a_chord_fires_once_both_keys_are_down_and_again_only_after_a_release` (the tap's chord logic: one key, both, held, release one, re-press, both released, another modifier's key, a disabled tap's reset, Shift vs Command keys), `appshots::tests::the_choices_are_read_as_the_shipping_app_keeps_them`, `a_change_is_written_in_place_and_keeps_every_other_shortcut`, `the_appshot_chord_is_watched_only_while_on`.
- Falsified: chord latch never re-armed -> chord test panics at macos.rs:1359; keymap written without the file's other keys -> the in-place test panics at mod.rs:941; Automatic ignoring the last snap -> Luau `Automatic: ...` fails at appshots.test.luau:119; the chord refusal off -> Luau hotkey test fails at :93. Each restored, green again.
- Luau `zgx test ui Appshot` 9/0 (7 page tests rewritten to the new page: intro + Enable line states, chord menu + refusal both ways, resets + Restore defaults, Grant/guide/fold on grant/Hide steps, Recheck "Permissions unchanged", Enable asking for the first missing grant, Preview), `capture` 12/0, `Automatic:` 1/0 and `New session:` 1/0 (new, chat_fixture), `Shortcuts` 4/0 (the Appshot row shows the chord).
- Full `zgx test ui` (before `504ecd383`): 1518 passed, 15 failed, none Appshots': appearance_frame Choose folder clip, builtins `commands` missing method, device_tab x3 (lane H's device work), plugins_in_place "Usage" switch (lane J's Plugins work), settings_archived thousands, tasks_page x2, transcript_kinds x3, voice `key_down` x3. Not chased (other lanes' files or harness methods).
- The brief's literal `zgx test ui appshot` matches nothing (0 passed, 0 failed): the filter is case-sensitive and the tests say "Appshot"/"Appshots:"/"capture"; run as `Appshot` (9/0), `capture` (12/0), `Automatic:`, `New session:`.
- `zgx check` on the two Appshots modules: no errors (after `e0e11d61a`). `zeron_v2_is_in_step` passes unblessed (no v2 file touched).
- Full `cargo test --tests` not run (Lead's).

### Dev 77 (zgx) and Dev 85 (gpui), mock, never signed in
Shots in `.maestro/topic/zgx-port/mac-K/`: `gpui85-light.png`, `gpui85-dark.png`, `zgx77-light.png`, `zgx77-light-enabled.png`, `zgx77-light-permissions.png`, `zgx77-dark.png`. Same rows, order and words; differences named:
- Destination: gpui chips beside the description, zgx Segmented under it (D8).
- gpui's head has its title's subtitle "Show your agent another app's window." and the page note as a separate line; zgx has one description line (the page note).
- Colours (sampled): card light gpui #f5f5f5 vs zgx #fdfdfd, page #ffffff vs #fbfbfc; dark card #101010 vs #161617, page #060606 vs #0e0e10. These are the theme-wide card/page levels already recorded as "Colors named, not fixed" (mac-F U28-M12), not this page's.
- gpui's dash in the intro and in "Listening — press" is ":" / ";" in zgx, as zgx's existing strings had it.
- Live on Dev 77 through the real host: Enable switch -> `data/ui-settings.json` gained `"appshotsEnabled": true`, the line read "Listening: press ⌘ + ⌘ to snap" (the tap installed); picking ⇧ + ⇧ in the menu wrote `"keymap": {"captureAppshot": "shift-shift"}` and the line followed. Same keys and spellings gpui Dev 85's file holds (`appshotsEnabled`, `appshotSoundEnabled`, `appshotDestination`, `keymap.captureAppshot`). Both apps on one data folder at once was not run (each Dev has its own); the shared-file claim rests on the key names and the Rust read/write tests.
- Launch reads the file without the page: relaunched Dev 77 (file holding enabled + `shift-shift`), opened only Settings > Shortcuts: its Capture Appshot row showed and `appshots.state` was `loaded: true, enabled: true, hotkey: "shift-shift", shortcut_ready: true`. Then Restore defaults wrote `appshotsEnabled: false`, `captureAppshot: "command-command"` back before quitting.
- TCC: Dev 77 reported all three Granted. The zgx launch returns `bundleId: null`, so these are the launching process's grants, not a bundle's; nothing was changed by me. gpui Dev 85 shows Input Monitoring missing ("Allow Input Monitoring..." under Quick capture). No Grant was clicked on either Dev. The guide, Denied badge and fold-on-grant are proven only in the Luau tests: with every grant present the live guide folds at once.
- Idle frames: 10 s on Dev 77's Appshots page = 10 frames (1 per second, two bindings `@961`/`@443` reading a state), and 10 on Settings > General too. Unattributed: the chat Appshots module loads app-wide, so General's count doesn't clear this change, and the baseline at the previous commit was not measured (needs a second build). Worth a look by the Lead.
- Hotkey keypress: CGEvent input doesn't reach Dev bundles; the chord logic is proven by the Rust test only. The live double-⌘ (and double-⌥ Quick capture) press, the flash over the captured window and the sound order are Reina's to check.
- The open chord menu's pixels: the popcap helper isn't in this scratchpad, so no popup shot; the menu is ds.Select's.

## 4. Settings table

| gpui `ui-settings.json` key | zgx store |
|---|---|
| `appshotsEnabled` | same key, in place (src/appshots `Prefs`) |
| `appshotSoundEnabled` (falls back to `soundEnabled`) | same, in place |
| `appshotDestination` (`automatic`/`last-session`/`new-session`) | same, in place |
| `keymap.captureAppshot` (`command-command`/`option-option`/`shift-shift`/`none`) | same, in place, keymap merged |
| `keymap.quickCapture` | same, in place, keymap merged |

Gone: the `screens/chat/appshots.luau::appshots_enabled|sound|destination|shortcut` persist keys (now unread; a store that had them keeps the files). `appshots_last_session` stays a zgx persist key (gpui keeps it in memory).

## 5. Left, assumptions, findings

- D12 Restart Zeron in the guide: not ported (no relaunch action outside the updater).
- gpui writes its whole settings file from memory; with both apps running on one data folder, gpui's next save would put back its own copy of these keys (gpui doesn't watch the file). zgx re-reads only once per launch (`loaded`). Same limit the other in-place keys have.
- Interaction for Automatic = route to a session / new chat, and typing in a composer; gpui counts any key or click in the window. A click in a transcript without typing doesn't refresh affinity here.
- `src/plugins/settings.rs` `appshots_page_is_declarable` still carries upstream's old page as a JSON fixture ("Capture Appshots", "Global shortcut"); it's a declarability fixture, not the live page, so left.
- Lane J: `builtin_appshots` persist key is now unread (J's note). `screens/settings/voice.luau:165-172` (lane J's file, mid-edit) still checks `a.shortcut` for a dictation-key clash with the Appshot shortcut; with chords that branch is dead (`a.shortcut` is nil). Left for its owner.
- Incidental, fixed in `aee672ae2`: upstream's landing pushed into the draft shown, so New session / Last session (and Automatic going back) staged into the wrong draft; it also compared route name with "new", which the route never has.
- Folders left: `target/zgx-dev77`, `target/macos-dev85` in the worktree (Devs quit, engines stopped).

## Files touched
apps/zgx/src/appshots/{mod,macos}.rs, src/settings.rs (3 fns pub(crate)), src/migration.rs, src/carried_settings.rs, ui/screens/chat/appshots.luau, ui/screens/settings/{appshots,shortcuts}.luau, ui/tests/{appshots,settings_appshots_page,settings_in_place}.test.luau, ui/locales/{en,zh-Hans}.json (settings.appshots only), ui/ds/{icon,icon_svgs}.luau (screen-capture only), ui/assets/icons/ui/screen-capture.svg. v2 files: none.
