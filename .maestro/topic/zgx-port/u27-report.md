# U27 report: Phase 5 remaining pages

Base: HEAD `e44a2d7` (U26 committed). Cloud, Linux. U27 runs as five delegates, one per part of the brief (Settings; palette and shortcuts; PR and Git plugins; pages; dialogs, toasts, links, updates and intros); each appends its part below. Nothing committed or pushed by a delegate: the Lead commits. Mock only, no sign-in, no network; the seven variables unset for every test and launch. No `crates/**` change, no zgx core change, no rustfmt of `apps/zgx`, `CARGO_INCREMENTAL=0` never set.

## Part 1: Settings

Suite tag `u27a`. Scope: the `## Settings` sections not owned elsewhere (Appearance, General, Chat, Files, Notifications, Shortcuts, Appshots, Providers, Tools, Routing, Source control, Lab, Updates, Cloud, Billing, Archived, Playbooks, Account), Usage A rows first, then B. U19 Agent profiles, U20 Compaction, U25 Computer use and Code review, U28 Voice, Device hub and Devices were left alone (U20's Compaction page only gained exports for Lab, below). Parts 2 to 5 were not started.

### What was built

| Section | Rows (usage) | What changed | Proven by | Layer |
|---|---|---|---|---|
| Lab | Lab page, Compact ahead, Compact new tasks, Classifier source, Classifier model, Jev key (A); Agents use the full token (-) | New `screens/settings/lab.luau`: "Experimental" under a new "Lab" heading (after Organization), gpui's summary, a Beta badge at the title. Compaction: Compact ahead of time, Reminder/Classifier, the classifier's source (Agent model, Jev · TypeSafe, Jev · OpenRouter; macOS only, as gpui, since the key lives in the Keychain), the classifier model (catalog models, "Session agent" default) while the source is the agent, and the key row (Paste key from the clipboard as write-only `jevApiKey`, Remove key, "Key saved in the Keychain." or the source's "No key. Get one at …") while it is Jev. Agent access: "Agents use the full token" (`agentsUseFullToken` through SetToolSettings). It runs on Compaction's own states (`compaction.luau` now exports `settings`, `tools`, `save` (with a `clear` list, so a field can be dropped), `engine_switch`, `engine_choice`, `says`, `load`), so the two pages always agree. No new engine method: Get/SetCompactionSettings and Get/SetToolSettings were already allowed. | Luau `settings_lab.test.luau` (3) | Luau |
| Chat | Page exists on its own (A); Follow-up behavior and its helper (A, stale rows) | New `screens/settings/chat.luau`, under Personal after General, as gpui's Chat: Composer (Send messages with, Follow-up behavior, Stop agent with Escape), Transcript (Compact mode), Thread naming. The rows moved out of General (one door each); thread naming's engine half stays in `general.luau`, exported as `thread_naming_row` and `load_titles`. | Luau `settings_chat.test.luau` (3); `language.test.luau` and `settings_in_place.test.luau` now read General's own rows | Luau |
| General | Session switcher shows, at most, Ctrl+Tab cycles tabs (A) | The three switcher rows moved from Shortcuts to General, as gpui has them (`shortcuts.luau` exports `switcher_section`, Shortcuts no longer lists it: one door). General gets gpui-like summary "Language, switching, privacy, worktrees and commits." | Luau `settings_chat.test.luau` (search lands on General at `key_switcher_cycles`; Shortcuts no longer shows it) | Luau |
| General → Predictions | Show predictions, Predict with, Agent model with Reset, Custom API fields, Paste key / Remove key / Save / key status (B) | New `screens/settings/predictions.luau` section on General after the switcher, on the engine's `GetPredictionSettings` / `SetPredictionSettings` (added to `ENGINE_METHODS`, with a one-line why). zgx's composer already shows predictions (`WatchComposerPrediction` in `src/chat.rs`), so the switch is live. Agent or Custom API is local until a custom API is saved; going back to Agent drops `custom` (gpui's). Fields save on commit or Save, unchanged values are not resent. | Luau `settings_predictions.test.luau` (2); Rust `settings::tests::tools_lists_proto_s_groups_with_their_live_counts` asserts the four methods are allowed | Luau, Rust |
| Tools | Status headline, Turn all, group row, state tag, tool switch, both notes, page line and error strip (-); hero art and linked groups PARTIAL | New `screens/settings/tools.luau` under Devices after Code review (zgx keeps the agent pages there). New host action `settings.tool_groups({ disabled })` in `src/settings.rs`: zeron_proto's `listed_tool_groups` (the App API group never listed), each group's tools and its live counts from proto's own `received`, so no counting logic is copied into Luau. The page: a status card (Saving…, Every tool is live, N of M tools on, No Zeron tools, with SAVING / ALL LIVE / PARTIAL / OFF and Turn all on / Turn all off), then each group with its icon, summary, mono count (`n/m` while partial, actions after), switch and a chevron that opens its tools; each tool's switch; "The whole group is off…" and "Off while X is off". Computer's switch is Computer use's: read-only here, with "Same switch as Settings > Computer use" and Open. Device hub's group gets its note only (U28). An old host without the action shows the page as Loading (guarded with `pcall`). Shares Compaction's tool state, so the `compact` switch agrees. | Luau `settings_tools.test.luau` (3); Rust test above | Luau, Rust |
| Appshots | Overview hero (A), status line Listening (A), Capture sound Preview (A), Reset glyph per row and Restore defaults (A) | Intro row ("Take an Appshot to show your agent another app's window" with gpui's body, and "Appshots are available only in the desktop app." off a supported platform). The Enable row's line follows gpui's `enable_status`: Off, "Listening: press ⌃⌥Space to snap", the shortcut unavailable, Screen Recording needed, or the platform line. Reset glyphs on Enable, Capture sound, Global shortcut and Destination while each is off gpui's default; Restore defaults in the page's trail, disabled at the defaults. Preview beside the sound switch invokes host `sound.play("appshot")`, which now plays Appshots' own capture sound (`src/appshots/mod.rs` `play_sound` made `pub(crate)`). | Luau `settings_appshots_page.test.luau` (3) | Luau |
| Appearance | Pause animations in background (A); Reveal sidebar on hover (A, stale) | `ds/motion.luau`: `pause_in_background` (persist `motion_pause_background`, off by default as gpui) makes `motion.reduced()` and `reduced_now()` true while `ui.window.active` is false: gpui's mechanism (`motion.rs`, reduced while not active), so every move that honours Reduce motion holds still in the background. Row under Reduce motion, searchable, opened past Advanced look by a search hit. The hover-peek switch already existed (U12): stale row. | Luau `settings_motion.test.luau` (1); feel U27-M6 | Luau |
| Carried settings | Chat, switcher, Files, chimes, Appshots, motion, width | `src/carried_settings.rs` `carried_prefs`: see the table below. Each key is carried only as a value this app takes; an unknown word or an out-of-range number stays at the default. | Rust `carried_settings::tests::settings_pages_come_across_as_this_app_takes_them` | Rust |
| Shortcuts | Random wallpaper, Side chat (stale) | No change: both are in `shell/keys.luau`'s list already (U10, U21). | read | - |

Settings' list in zh-Hans: `screens/shell/settings.luau` gets three `TITLE_KEYS` (chat, experimental, tools) and one `GROUP_KEYS` (Lab), one line each, so the new pages read in Chinese in the list. That file is the Settings shell's, not one of my sections: named here.

### Tests and falsification

New tests, all green alone:
- Luau: `settings_lab.test.luau` 3, `settings_chat.test.luau` 3, `settings_predictions.test.luau` 2, `settings_tools.test.luau` 3, `settings_appshots_page.test.luau` 3, `settings_motion.test.luau` 1.
- Rust: `carried_settings::tests::settings_pages_come_across_as_this_app_takes_them`, `settings::tests::tools_lists_proto_s_groups_with_their_live_counts` (also the ENGINE_METHODS allowlist for tool and prediction settings).
- Stub: `ui/settings_stub.luau` answers `settings.tool_groups` (three groups, one tool needing another, Computer off), keeps a Jev key and a prediction key as the engine would (`hasJevKey`, `hasApiKey`, logged `jev_key:` / `prediction_key:`), and computes `disabled` from the tool settings (explicit tools, off groups, Computer, dependents).

Falsified, each restored and green again:
- **Settings round trip (the brief's).** `prefs.follow_up` made a `ui.state` instead of `ui.persist`: `Chat's choices land at once and are there at the next launch` failed with `expected "queue" to be "steer"` at the second launch.
- **Lab's write to the engine.** Compact ahead set locally instead of through `compaction.save`: `Experimental: each change goes to the engine …` failed `expected 0 to be 1`.
- **Tools group write.** The group's `disabledGroups` insert skipped: `Tools: a group or a single tool turned off …` failed `expected true to be false` after the page was opened again.
- **Appshots status line.** The "unavailable" branch removed: `Appshots: the intro, and the Enable row's line …` failed (line 39).
- **Carried switcher window.** `hours12` mapped to `1h`: the Rust test failed `left: "1h" right: "12h"`.

### Suite comparison

`/tmp/cloud/full.sh u27a` on the tree before the fix below (logs `/tmp/cloud/u27a-ui.log`, `u27a-host.log`, `u27a-compare.txt`):
- UI 1310 passed, 50 failed: 32 new reds, 8 time-budget flakes (each green alone), the rest the Linux baseline.
- Host 630 passed, 14 failed: 2 new reds (`archived_list`), 12 the baseline.

Cause of the 32 UI reds and the 2 host reds: Settings' list is four lines longer (Chat, Tools, the Lab heading, Experimental), so at the tests' 1200 x 900 window the pages at its foot (Archived, About & updates, Billing, Cloud, a plugin's page) sit under the list's clip, and the driver refuses a click there ("scroll it into view first"). One more (`settings_agent_profiles`, "by agent") read the whole window's tree, which stops at 200 lines. Fixed in the tests, not the product (gpui's own list folds its groups, the Settings shell row this part does not own): the windows of `settings_archived`, `cloud_billing`, `settings_in_place`'s `open` and `tests/archived_list.rs` are 1100 tall, `plugin_settings` 1200, `shell_in_place`'s "a settings page chosen in the list opens at its top" 980 (from 840), and the profiles check is scoped to `#settings-page`.

After the fix (`/tmp/cloud/u27a2-ui.log`, `u27a2-compare.txt`): **UI 1340 passed, 20 failed: no new red** (9 time-budget flakes, each green alone; 11 baseline; 5 baseline appearance and `a model's name rolls` reds passed this run). Each of the 32 was also rerun alone and passed.

Host: `cargo test --test archived_list` after the fix: `a_reload_puts_the_page_back_with_the_same_rows_in_the_same_places` green; **`a_rows_wash_runs_edge_to_edge_in_its_card` stays red, explained**: it finds rows by reading the whole window's tree (`TestApp::tree`), which stops at 200 lines, and with four more list lines fewer than four archived rows are left inside it (`rows in view` panics at `nth(3)`; the second row is half under the page's edge, so its hover wash cannot be read). U26 hit the same line budget with a rail button. The fix is in the test: a page-scoped tree (`zgx_script::driver::tree_lines` with the page's root, which `TestApp` does not expose at the pinned rev) or reading rows with `TestApp::row` on the list. I did not rerun the whole host suite after this (disk: the host rebuild took the free space to 671 MB once; I deleted `apps/zgx/target/debug/incremental` twice, now 2.2 GB free); the rest of the host suite was unchanged by the fix. Lead: please rerun the host suite.

### Rows left, with reasons

Usage A:
- Appearance, color scheme cards with live miniature preview: not reached (template work, visual; the Segmented works).
- Appearance, Smooth scrolling: zgx's `ui.scroll` has no wheel smoothing to switch; needs a zgx core option on the scroll container (ReinaMacCredy/zgx, `crates/zgx-script`); a switch alone would change nothing. Row MISSING.
- Appearance, theme library (Linked list, Link to source, Reload; Reveal, Review, Duplicate, Unlink; last known good; Add a theme dialog's variants; mapping review): need a theme link with a file watch and a mapping report on the host (`src/themes`), not reached.
- Appearance, Tab bar shade: not reworked (U10/U11 state stands).
- General, Thinking level shortcut: zgx has no thinking-level step keys (gpui's `step_reasoning`, modifier with − or +); the modifier choice would be inert, and Cmd+= / Cmd+- are the browser's and the file viewer's zoom here. The keys belong to the composer region first.
- General, Compact model picker switch: U18's recorded default is one layout door (the picker's own button). `compactModelPicker` is already carried.
- General, Effort slider style: Reina locked one slider form (DECISIONS 2026-11-06); a Stepped style is a design for Reina to ask for.
- Shortcuts, Needs you and running: zgx has no Cmd+I tray (U26's default), nothing to bind.
- Appshots, modifier chord hotkey and Input Monitoring: a bare-modifier chord needs a host listener for modifiers alone (`src/appshots`, macOS) and Input Monitoring; the recorder takes a combination, as gpui's Linux build does. PARTIAL / MISSING.

Usage B:
- Appshots, permission walkthrough and its states (Granted, Denied, Checking…): not reached.
- Providers, Auto-resume after usage limits: the value is only on `WatchLimitResumes` (a stream; `src/chat.rs` watches it per open chat), so Settings needs a host read for it before `SetAutoResumeLimits` can be offered; not reached.
- Providers, per-account usage states and Refresh usage: zgx's only refresh is `agents.load` (the whole page); a second button doing the same is a door; not built.
- Routing, quota cell: with the Routing page below.

Usage `-`, C, O (not reached, in this order of cost): Routing (13 rows: needs `GetRoutingSettings`/`SetRoutingSettings`, `GetDelegationSettings`/`SetDelegationSettings` opened in `ENGINE_METHODS` and a page), Source control (C, 6 rows: gpui keeps them in its own settings and reads them in the Git plugin; needs the plugin side), Playbooks (3 rows, plugin), Updates (O: Automatic updates, Update everything, Agent CLIs list, Devices list), Cloud (turn on/off, presence words), Billing ("Finish in your browser" notice), Account (sync row states), Archived (Previous/Next: zgx's Show more does the job), Shortcuts' small notes (key rule hint, "Navigate within the focused pane", Appshots/Voice notice), Thread naming Reset, worktree Browse and Reset. Lab's App API switch is left on purpose (acceptance list: App API on Beta stays off) and its Zeron Beta row too (this app is the Beta). Settings shell rows (BETA badge in the nav, groups that fold) are not this part's section.

### Defaults Reina should see at acceptance

- Chat is its own page under Personal after General, as gpui; General keeps zgx's Language, Close the panel with its last tab and Privacy, and gains the Session switcher (moved from Shortcuts: one door) and Predictions.
- Lab is a heading of its own after Organization with one page, "Experimental", a Beta badge beside its title (gpui's BETA sits on the nav's group). App API and Zeron Beta rows left out.
- Tools sits under Devices after Code review (zgx keeps the agent pages under Devices; gpui has an Agents group). Computer's switch on Tools is read-only with a link to Computer use (gpui flips it from there too); Turn all on and off leave Computer and Device hub alone; the hero's wire art is a plain status card.
- Predictions: the Agent or Custom API choice stays local until a custom API is saved; custom fields save on commit or Save.
- Appshots wording drops gpui's em dashes: "Listening: press ⌃⌥Space to snap" (gpui "Listening — press …"), and the intro's dash becomes a semicolon.
- Pause animations in background is part of Reduce motion's own switch (`motion.reduced()`), as gpui's: every move that honours Reduce motion holds still while another window has the keys.
- Settings' list is four lines longer (Chat, Tools, Lab, Experimental): at 900 tall its foot (Archived, About & updates) needs a scroll; gpui folds its groups instead (Settings shell row, not this part's).
- Carried settings: each key on its own (not as a set); the conversation width is clamped to 560 to 1200 (Reina's 736 arrives as is); gpui's switcher limit is carried as its number even where the select has no such option.

### Lead after part 1

Lead fixed `a_rows_wash_runs_edge_to_edge_in_its_card` in the test: it now finds a row wholly inside the 1100-tall window by name (`#settings-page >> role:group "Chat <n>"`) instead of reading the 200-line window tree. `cargo test --test archived_list` 2/2. Full host suite after it: 632 passed, 12 failed, no new red (`/tmp/cloud/u27a3-host.log`). U27-M8's archived expectation no longer applies: the test is green.

### Mac proof list

- **U27-M1: Chat and General against gpui.** Dev 60 (`zeron app launch --zgx --mock --n 60`) and gpui `Zeron Dev 72`, both themes, window 1200 x 900 and 760 x 900. Open Settings > Chat and Settings > General on each; save `shots/u27-chat-{zgx,gpui}-{dark,light}.png`, `u27-general-…`. Compare row order, section titles and the summary line; sample the card fill under "Composer" on both.
- **U27-M2: Appshots page and Preview.** Dev 60, Settings > Appshots: shot `shots/u27-appshots-zgx.png` against gpui Dev 72's. Turn Capture Appshots on: the Enable row says "Listening: press ⌃⌥Space to snap"; change Destination: its reset glyph shows; Restore defaults returns all four. Press Preview: the capture sound plays once (hearing check), same sound as a real capture.
- **U27-M3: Tools page.** Dev 60, Settings > Tools, against gpui's Settings > Tools: shot both, both themes. Name the hero art difference (no wires). Open Threads: mono tool names, switches; turn `read_thread` off and see `wait_thread` (or the real dependent) say "Off while read_thread is off"; turn it back on. Engine on the Dev only: this writes the Dev engine's tool settings.
- **U27-M4: Experimental on a Mac.** Dev 60 on the Mac (the Jev source row shows only there): Settings > Experimental against gpui's Lab > Experimental. Pick Jev · TypeSafe, copy the dummy text `sk-dev-test` and press Paste key: "Key saved in the Keychain."; then Remove key. Dev engine only (its own Keychain account); never a real key. Shot both.
- **U27-M5: Predictions rows.** Dev 60, Settings > General > Predictions against gpui: shot with predictions off and on (Agent, then Custom API). Do not type in a chat while predictions are on with a real harness (a prediction runs the agent's cheapest model); turn them off after the shot, or only use a mock chat.
- **U27-M6: Pause animations in background, frames.** Dev 60 with a mock chat that is working (mock recipe), Pause animations in background on: focus another app, `zeron app frames --target "Beta Dev 60"` over 10 s must read 0 while the working row would animate; off, the same reads its animation's frames. Compare gpui Dev 72 with its switch on.
- **U27-M7: carried settings.** A fresh `target/zgx-dev60` data folder whose engine `ui-settings.json` has `composerSendBehavior: "mod-enter"`, `followUpBehavior: "steer"`, `switcherWindow: "hours12"`, `filesAutosaveEnabled: true`, `soundCompletionEnabled: false`, `appshotDestination: "last-session"`, `transcriptWidth: 736`, `reduceMotion: "on"`, `pauseAnimationsInBackground: true`: first launch shows each on its page (Chat, General, Files, Notifications, Appshots, Appearance). Then change one here, relaunch, and see yours kept.
- **U27-M8: the Mac's full run.** Rerun `cargo test --test archived_list` and the full UI suite on the Mac; `a_rows_wash_runs_edge_to_edge_in_its_card` is expected red until its row lookup is scoped (above). Also look at Settings' list at 900 tall: Archived and About now need a scroll to reach, which a gpui user doesn't (gpui folds its groups).

### Files touched

- `apps/zgx/src/settings.rs` (ENGINE_METHODS + Get/SetPredictionSettings, `settings.tool_groups`, `sound.play("appshot")`, test), `apps/zgx/src/carried_settings.rs` (`carried_prefs`, test), `apps/zgx/src/appshots/mod.rs` (`play_sound` `pub(crate)`).
- `apps/zgx/ui/screens/settings/`: new `chat.luau`, `lab.luau`, `predictions.luau`, `tools.luau`; changed `general.luau`, `shortcuts.luau`, `appshots.luau`, `appearance.luau`, `compaction.luau` (exports only), `init.luau`.
- `apps/zgx/ui/ds/motion.luau` (pause in background), `apps/zgx/ui/screens/shell/settings.luau` (four name keys).
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json` (111 keys each, through a scratch merge that keeps the `spend` line as it was; no `ds.*` keys, so `ui/ds/locale_en.luau` unchanged).
- `apps/zgx/ui/settings_stub.luau`; tests: new `settings_lab`, `settings_chat`, `settings_predictions`, `settings_tools`, `settings_appshots_page`, `settings_motion`; changed `language.test.luau`, `settings_in_place.test.luau` (General's own rows instead of the moved ones, `open` 1100 tall), `settings_archived`, `cloud_billing`, `plugin_settings`, `shell_in_place`, `settings_agent_profiles` (window heights, one scoped check), `apps/zgx/tests/archived_list.rs` (window height).
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (44 verdict cells under `## Settings`), this report.

### v2 copies changed

No. None of the files touched has a copy under `ui/templates/zeron-v2/`.

### Carried settings table

| gpui `ui-settings.json` key | zgx `ui.persist` key (module :: name) | Mapping |
|---|---|---|
| `composerSendBehavior` | `screens/settings/prefs.luau :: settings_send_with` | `enter` → `enter`, `mod-enter` → `mod_enter` |
| `followUpBehavior` | `prefs.luau :: settings_follow_up` | `queue`, `steer` |
| `escapeStopsActiveAgent` | `prefs.luau :: settings_escape_stops` | bool |
| `transcriptCompactMode` | `prefs.luau :: settings_compact_transcript` | bool |
| `openWebLinksInZeron` | `prefs.luau :: settings_open_links` | true → `zeron`, false → `external` |
| `filesAutosaveEnabled` | `prefs.luau :: settings_files_autosave` | bool |
| `filesAutosaveDelayMs` | `prefs.luau :: settings_files_autosave_delay` | 100 to 60000 ms |
| `filesWordWrap` | `prefs.luau :: settings_files_word_wrap` | bool |
| `filesShowAll` | `prefs.luau :: settings_files_show_all` | bool |
| `soundEnabled` | `prefs.luau :: settings_sounds` | bool |
| `soundCompletionEnabled` | `prefs.luau :: settings_sound_done` | bool |
| `soundInputEnabled` | `prefs.luau :: settings_sound_request` | bool |
| `soundAttentionEnabled` | `prefs.luau :: settings_sound_attention` | bool |
| `transcriptWidth` | `prefs.luau :: settings_conversation_width` | clamped 560 to 1200 |
| `switcherWindow` | `screens/shell/switcher.luau :: shell_switcher_window` | `all`, `hours1` → `1h` … `hours24` → `24h`, `days3` → `3d`, `days7` → `7d` |
| `switcherLimit` | `switcher.luau :: shell_switcher_limit` | number |
| `switcherCyclesTabs` | `switcher.luau :: shell_switcher_cycles_tabs` | bool |
| `appshotsEnabled` | `screens/chat/appshots.luau :: appshots_enabled` | bool |
| `appshotSoundEnabled` | `appshots.luau :: appshots_sound` | bool |
| `appshotDestination` | `appshots.luau :: appshots_destination` | `automatic`, `last-session` → `last`, `new-session` → `new` |
| `reduceMotion` | `ds/motion.luau :: motion_reduce` and `motion_follow_system` | `system` → false/true, `on` → true/false, `off` → false/false |
| `pauseAnimationsInBackground` | `ds/motion.luau :: motion_pause_background` | bool |

Not carried: the Appshot hotkey (gpui's is a modifier chord on macOS, zgx's a combination), engine-held settings (Predictions, Lab, Tools: the engine keeps them for either app).
