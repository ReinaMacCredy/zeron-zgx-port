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

## Part 1b: Settings, the rest

Suite tag `u27b`. Base HEAD `96624b4` (part 1 committed). Scope: the `## Settings` rows part 1 left, Usage A first, then B, then the rest the Lead named. Part 1's rows and defaults untouched; U19, U20, U25, U28 rows left alone; palette, PR/Git, pages, dialogs and the app-level update flow not started. Mock only, nothing signed in, no network; the seven variables unset for every run. No `crates/**` change (zeron_theme's library, which already had link, reload, unlink and duplicate, is used from `src/themes.rs`), no zgx core change, no rustfmt.

### What was built

| Section | Rows (usage) | What changed | Proven by | Layer |
|---|---|---|---|---|
| Appearance | Color scheme cards with live miniature (A) | `ds/appearance_picker.luau` exports `Schemes { value, accent }`: setup's own three cards (System, Light, Dark), each a small window drawn in the theme its scheme wears now (`palettes.scheme.*`, so a chosen theme shows in its card), the accent's ring on the chosen one. Appearance's Mode row shows them stacked under its name in place of the Segmented (one door: the Segmented is gone). | Luau themes_in_place "three cards" (falsified) | Luau |
| Themes (theme library) | Linked list, Link to source, Reload; Reveal, Review, Duplicate as editable, Unlink; last known good; Add a theme dialog; mapping review (A) | Host `src/themes.rs`: `themes.analyze` (a source compiled to list its variants and what didn't compile), `themes.add { path, variants, link }` (zeron_theme InstallMode Link or Snapshot, only the variants picked), `themes.reload` (saved even on failure, so the warning and the last known good family stay), `themes.unlink`, `themes.duplicate` (an editable `custom-themes/<id>.zeron-theme.json`), `themes.reveal` (`src/files.rs` `reveal_in_finder`, now `pub(crate)`), `themes.review` (each variant's ImportReport: mappings, fallbacks, dropped, adjustments, warnings, checks); the published entries carry `origin` and `path`. Page `screens/themes/page.luau`: Import theme opens gpui's Add a theme (Source with Browse…, Import a copy or Link to source, Analyze theme, Detected themes with a checkbox each and what didn't compile, Import selected: one button that analyzes, then imports); a linked row's byline "Linked file · path" (or package, or "Editable file · path"); a broken linked one "Using last known good · why"; its ⋯ menu Reload, Reveal, Review mapping, Duplicate as editable, Unlink, then Rename, Remove; the Review mapping dialog. A row's key includes its origin, so an unlinked row is built anew with its menu. | Rust `themes::tests::a_linked_theme_reloads_keeps_its_last_known_good_and_unlinks`, `analyze_lists_a_package_s_variants_and_add_takes_those_chosen`, `a_duplicate_is_an_editable_file_and_review_says_each_mapping` (real files, real library); Luau themes_in_place "Import theme…", "Add a theme: a package's variants…", "a linked theme reloads…" (fixture stubs) | Rust, Luau |
| Providers | Auto-resume after usage limits (B) | The engine says it only on WatchLimitResumes, so host `settings.auto_resume` (`src/settings.rs`) opens that stream, takes its first LimitResumes and lets go; `SetAutoResumeLimits` added to `ENGINE_METHODS` (returns LimitResumes, so the switch shows what the engine saved). Row on Providers after the cards, this computer's only (hidden while another device's agents show, as the stream is this engine's); an old host without the action: no row (`pcall`). Searchable. | Luau settings_in_place "Providers: Auto-resume…" (falsified); Rust allowlist test | Luau, Rust |
| Routing | All 13 rows (`-`, quota cell B) | New `screens/settings/routing.luau` under Devices after Tools (zh-Hans name key in `screens/shell/settings.luau`). `ENGINE_METHODS` + Get/SetRoutingSettings, Get/SetDelegationSettings. Host `routing.harnesses` (`src/chat/review.rs`: the agents the pickers offer, ACP left out as gpui, each with its levels and short name) and `settings.routing_preview` (PreviewRoutes read with zeron_proto's own `fallback_line`, `multiplier_text`, `short_name`: each role's fallback line and multiplier, each agent's quota, the base model, the guidance). Page: page line as gpui's; Roles (each role a row: name, its fell-back badge and line or its meaning, then Harness (Off (agent decides), Same as parent, each agent), Model (Default, the agent's models), multiplier, Reasoning (Default, the model's levels else the agent's), and the quota bar with "Codex 42% · resets …" or "Claude: no quota data"); When out of quota (policy select with each detail, Native "(Recommended)"; Fallback list numbered with Remove and Add fallback; Mid-run Ask / 10 s / 30 s); Claude Code native sub-agents (policy select; What agents are told in mono); Delegation (depth 1 to 5, tasks per chat 1 to 32, steppers). Each change goes to the engine at once; what it saves stands; a refusal puts the last back with its words. | Luau `settings_routing.test.luau` (2, round trip falsified); Rust `settings::tests::routing_s_methods_are_allowed_and_its_preview_reads_as_gpui_s` (allowlist both ways, preview reading, falsified) | Luau, Rust |
| Shortcuts | Key rule hint, focused pane note, Appshots notice (`-`) | gpui's rule is the Appshot hotkey's: Appshots' recorder says "Use Control, Option or Command with a letter, number, function key or navigation key." in place of "Press a shortcut…" when a key without a modifier is pressed. Next and Previous session say "Navigate within the focused pane." Taking Appshots' hotkey for a shell shortcut is refused: "… is already assigned to Capture Appshot in Settings → Appshots." (Voice is U28's.) | Luau appshots "records a new shortcut" (the refusal; the test's last line is a Linux baseline red, cmd reads as ctrl here), settings_in_place "Shortcuts lists…" | Luau |
| Billing | Finish in your browser notice, Dismiss (`-`) | Stale row: already there (`billing.luau` `settings.billing.pending`, cloud_billing test). | read | - |

Test windows: the scheme cards make Appearance about 100 px taller, so the two tests that reach its New chat section at 1800 tall now use 2000 (`settings_in_place` "a new chat's picture…", `plugin_settings` two Appearance tests). Routing's nav line did not push any nav item a test reads under the clip (full run below). The Routing tests use a 2000-tall window so the whole page is in view.

### Tests and falsification

New: Luau `settings_routing.test.luau` (2); themes_in_place +3 (Add a theme package, linked theme, scheme cards), the import test rewritten for the dialog; settings_in_place +1 (auto-resume), "Shortcuts lists" extended; appshots "records a new shortcut" extended. Rust: `themes::tests` +3, `settings::tests` +1. Stubs: `ui/settings_stub.luau` answers Get/SetRoutingSettings, Get/SetDelegationSettings, SetAutoResumeLimits, `routing.harnesses`, `settings.routing_preview`, `settings.auto_resume`; `ui/themes_fixture.luau` answers analyze, add, reload (breaking on `break_source`), unlink, duplicate, review.

Falsified, each restored and green again:
- **Settings round trip (Routing).** `SetRoutingSettings` replaced by a call nothing answers: "Routing: each role…" failed `expected 0 to be 1` (no write reached the engine).
- **Link to source (Rust).** `add` installing a snapshot when linked: `a_linked_theme_reloads…` failed `left: (Some("imported"), …) right: (Some("linked_file"), …)`.
- **Routing preview (Rust).** The multiplier given whatever the row's source: `routing_s_methods…` failed (a fell-back row's multiplier must be null). This first passed broken, so the assertion was added, then seen red, then green.
- **Last known good (Luau).** The "Using last known good" branch removed: "a linked theme reloads…" failed at line 258.
- **Auto-resume.** The write to the engine dropped: "Providers: Auto-resume…" failed at line 268 (off again when the page opens again).
- **Scheme cards.** A card picked setting "system": "three cards" failed `expected "system" to be "dark"`.

### Suite comparison

`/tmp/cloud/full.sh u27b` on the final tree (logs `/tmp/cloud/u27b-ui.log`, `u27b-host.log`, `u27b-compare.txt`):
- **UI 1325 passed, 41 failed: no new red.** 31 are "script exceeded its time budget" flakes, each rerun alone by `compare.sh` and green; the other 10 are the Linux baseline. Six baseline reds passed this run (five appearance_frame, `a model's name rolls into place`).
- **Host 636 passed, 12 failed: no new red** (the 12 are the baseline; 4 more passing than part 1's 632, the new Rust tests).

An earlier full UI run on this tree (before the window fix above) had two real new reds, both from the taller Appearance page (`a new chat's picture…`, `a plugin's wallpaper…`): fixed in the tests, each green alone after. The Linux baseline red `Settings → Appshots records a new shortcut` stays red at its last line (cmd reads as ctrl here); the refusal check this part added before it passes.

Disk: the host suite took the free space to 579 MB at its end; `apps/zgx/target/debug/incremental` was deleted at once (1.2 GB free after). No build was started below 800 MB.

### Rows left, with reasons

Usage A (part 1's reasons stand, not reopened): Smooth scrolling (zgx core scroll option), Thinking level shortcut, Compact model picker switch, Effort slider style, Needs you binding, Appshots modifier chord and Input Monitoring; Tab bar shade (U11 tabs).

Usage B: Appshots permission walkthrough and its states (not in this part's list); Providers per-account usage states and Refresh usage (part 1: a second refresh door); Routing quota cell PARTIAL: gpui also reads the Usage page's local account snapshot for an agent PreviewRoutes has no quota for; zgx's page shows "no quota data" there.

The rest:
- Source control (C, 6 rows): nothing in zgx acts on them (no Write with AI in `plugins-builtin/git`, the PR chat is the PR plugin's); a setting nobody reads would be a dead door. For the PR/Git part.
- Playbooks (3 rows): playbooks are zeron_engine's (`playbooks::list/create`, the triage one), a crate apps/zgx does not link (its build and disk cost), and there is no engine RPC to list them; Start seeds the composer. For the pages part, or an engine RPC.
- Updates (O): Automatic updates (src/about.rs keeps `automatic: false` on purpose, the fork's feed carries the gpui app: a switch would be inert or install the wrong app, Reina's call); Update everything and Agent CLIs (agent updates stay on Providers' cards, one door; UpdateHarnesses not opened); Devices list (no version per device; a real check, Mac list); "Updates are off in this build" (zgx's dev build still updates its engine).
- Cloud row turn on/off: zgx's recorded design (on for every account that has it, no switch); CloudEnable/CloudDelete go to the edge and turning off deletes every sandbox: not in a mock-only cloud. Presence words: Cloud sandboxes' (CloudSessions), not a Settings row zgx draws.
- Account sync row: zgx's sign-in is the sync (onboarding), no separate setting-up or restart stage.
- Archived Previous/Next: Show more does the job; Prev/Next would be a second way to page.

### Defaults Reina should see at acceptance

- Appearance's Mode is three cards (setup's), not a Segmented; each card's small window wears the theme chosen for its scheme.
- Import theme opens Add a theme (gpui's); a file or folder dropped on Themes still imports a copy of all it holds at once (zgx's drop, kept as the quick way). Linked themes stay under Yours with a "Linked file · path" byline rather than a Linked heading of their own; Reload is manual (gpui's too: no file watch).
- Routing sits under Devices after Tools. Each role is a row with its picks under its name, not gpui's five-column table. Its native sub-agents policy and Providers' per-agent native sub-agents switch are two engine settings; both kept.
- Auto-resume shows on Providers for this computer only.
- Wording drops gpui's em dashes where they appear.

### Mac proof list

- **U27-M9: scheme cards.** Dev 60, Settings > Appearance, both themes, 1200 x 900 and 760 x 900, against gpui Dev 72's Appearance: shot `shots/u27b-scheme-{zgx,gpui}-{dark,light}.png`. Choose Dracula for dark on Themes, back on Appearance: the Dark card's small window is Dracula's. Sample the card fill and the ring against gpui's.
- **U27-M10: theme library.** Dev 60, Settings > Themes > Import theme: Browse… a copy of `apps/zgx/ui/tests/fixtures/themes/Harbor Night.json` in `~/Downloads`, Link to source, Import selected. Edit its `editor.background` on disk, ⋯ > Reload: the window changes. Break the file, Reload: "Using last known good · …", the colours stay. Reveal opens Finder at the file. Review mapping: shot the dialog against gpui's mapping review. Duplicate as editable: a file under the Dev's data `custom-themes/`. Shots of the dialog and the menu, both themes.
- **U27-M11: Routing.** Dev 60 (mock engine), Settings > Routing against gpui Dev 72's Agents > Routing, both themes, 1200 x 900: shot both. Route worker to Codex, a model: the quota bar and line show what the Dev engine's PreviewRoutes says (no real run). Check the select menus' detail lines and the stepper.
- **U27-M12: auto-resume, live.** Dev 60 against its engine: Settings > Providers shows the switch with the engine's value (`settings.auto_resume`'s stream read); flip it, quit, relaunch: kept. Pick another device: the row goes.
- **U27-M13: Cloud on and off.** Only if Reina wants a switch: gpui's Cloud row turning Cloud off (deletes sandboxes) needs a real account; not to be run without Reina.
- **U27-M14: updates.** On the Mac, gpui's Settings > Updates (Automatic updates, Update everything, Agent CLIs, Devices list) against zgx's About & updates and Providers' cards; Reina to say whether zgx should have the automatic switch (today off on purpose).

### Files touched

- `apps/zgx/src/themes.rs` (analyze, add, reload, unlink, duplicate, reveal, review, origins, tests), `apps/zgx/src/settings.rs` (ENGINE_METHODS +5, `settings.routing_preview`, `settings.auto_resume`, test), `apps/zgx/src/chat/review.rs` (`routing.harnesses`), `apps/zgx/src/files.rs` (`reveal_in_finder` `pub(crate)`).
- `apps/zgx/ui/ds/appearance_picker.luau` (`Schemes`), `apps/zgx/ui/screens/settings/appearance.luau`, new `routing.luau`, `init.luau`, `providers.luau`, `shortcuts.luau`, `appshots.luau`, `apps/zgx/ui/screens/shell/settings.luau` (one name key), `apps/zgx/ui/screens/themes/page.luau`, `state.luau`.
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json` (about 120 keys each, merged with the `spend` line kept; no `ds.*` keys, so `ui/ds/locale_en.luau` unchanged).
- `apps/zgx/ui/settings_stub.luau`, `apps/zgx/ui/themes_fixture.luau`; tests: new `settings_routing.test.luau`; changed `themes_in_place`, `settings_in_place`, `appshots`, `plugin_settings`.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (42 verdict cells under `## Settings`), this report.

### v2 copies changed

No. None of the files touched has a copy under `ui/templates/zeron-v2/`.

### Carried settings

None new: every setting this part adds is the engine's (routing, delegation, auto-resume) or the theme library's file, which either app reads.

## Part 2: Palette, shortcuts and menus

Suite tag `u27c`. Base HEAD `66f7b3b` (parts 1 and 1b committed). Scope: in `## Command palette, shortcuts, menus, dialogs, toasts, popovers, links`, the four palette sections, `### Keyboard shortcuts` and `### App menus`; dialogs, toasts, popovers and links (part 5), PR/Git, pages and updates not started. Usage A rows first, then B, then cheap `-` rows. Mock only, nothing signed in, no network; the seven variables unset for every run. No `crates/**` change, no zgx core change, no rustfmt. Known limit kept: in these tests a shortcut reaches no command, so commands are run directly and the real keys are on the Mac list (U27-M15).

### What was built

| Section | Rows (usage) | What changed | Proven by | Layer |
|---|---|---|---|---|
| Palette habit | Open, type, arrows, Enter, Esc, focus returns, results never jump (brief); Escape closes at once and restores focus (-) | Escape at the palette's root closes it at once, typed text and all, as gpui's (root page `escape_closes`, set by `screens/shell/palette.luau`; the footer's Esc says Close there). A page opened over it (New chat in…, New project's steps inside ⌘K) still goes back first; the New project palette (⌘⇧N) keeps its step-by-step Escape. Focus goes back to whatever had it (the composer, a sidebar row): `ui.modal`'s own return. | Luau `palette_habits`: "opens over the composer…", "Escape gives the keys back…", "arrows move the highlight round the ends…", "typing on, a row that stays a hit keeps its place and the card its top" | Luau |
| Palette drag | Lift a thread row; drop on composer, split; unaccepted drop returns, Escape cancels (A, 3 rows) | `ds/command_palette.luau` Item `drag { payload, ended }`; `palette.luau` gives every unarchived session row the sidebar's payload (`{ session = id }`) and sets `split.dragging` while it is carried, so the composer's drop zone (a mention chip) and the split take it as they take a sidebar row. The palette closes once the drag holds the row (`ui.after(0)`: closed inside `on_drag`, the row went before the drag held it and its end went unheard); an accepted drop leaves it closed and forgets the search; one nothing takes (or Escape, zgx's own drag cancel) brings it back with its search, scope and the field's focus. | Luau "a lifted row let go where nothing takes it…" (falsified). The hide and the drop need frames while the pointer moves, which a test's `app:drag` does not give (the modal's scope still holds the composer): U27-M16 | Luau, Mac |
| Palette tabs | Cmd+1 to Cmd+4 outrank session jumps (-) | The menu's `shell.session_N` (which has ⌘1–9 before any field) first asks `CommandPalette.scope_key(n)`, the pattern of ⌘L's `type_path`: open at its root, the palette takes its Nth scope; closed, the jump. ⌘5 is Settings when Files shows. Also in the v2 copy of `screens/shell/init.luau`. | Luau "with the palette open, the menu's ⌘1–⌘4…" (falsified) | Luau |
| Palette sections | Recent Threads, the focused one aside (A) | With nothing typed the chat open is left out (Item `search_only`) and found again by typing, as gpui's `recent_threads`. Sessions already list by last activity under All (six, then Show all). | Luau "the chat open is left out…" (falsified) | Luau |
| Palette results | Child threads found by search (A); thread row branch setting-gated (A) | Side chats (`sessions.now.children`) are session rows found only by search, opened in their parent (`lanes.open_thread`). A row's branch and agent mark follow the sidebar's Show, read from its `ui.shared("sidebar.view")` (the palette loads nothing of the sidebar's: requiring it blew the templates fixture's time budget). | Luau "…side chats come by search alone", "a row's keys follow…" (both falsified) | Luau |
| Palette actions | New chat cap follows the keymap (A); Cmd+K cap at the field's end (-) | Each command row's cap (New chat, New project, Toggle sidebar, Archive session, Settings) is `keys.combo` of its command, so a rebind in Settings → Shortcuts shows at once; the field's end shows ⌘K's own cap (root `shortcut`, rebound too). | Luau "a row's keys follow Settings → Shortcuts…" (falsified) | Luau |
| Palette and Settings | The Lead's ask: entries reach part 1/1b's pages | Every Settings page was a "Settings: <page>" row already (Chat, Tools, Routing, Experimental checked). New: each setting's row in Settings search's index (`screens/settings/search.luau` `rows()`) is a palette row under "In Settings" (title, "Page · Section" hint, its search words), listed only once something is typed, five under All and the rest in the Settings scope; Enter opens Settings at the row, lit, as Settings search does. Shortcuts' rows are left out (their titles are the commands' own). Made once per index revision and locale. zgx's addition: gpui's palette has no setting rows. | Luau "a setting found by its name opens Settings at its row…" (falsified twice: rows dropped; listed with nothing typed) | Luau |
| Shortcuts | Cmd+, toggles (-) | A second ⌘, leaves Settings, back where the chats were (gpui's `toggle_settings`). Also in the v2 copy. `settings_compaction`'s "back on the page" step no longer presses ⌘, inside Settings (it now would leave). | Luau "⌘, opens Settings and a second leaves it…" (falsified) | Luau |
| Shortcuts | Cmd+U, Cmd+;, Ctrl+Tab held switcher, Cmd+W cascade (stale MISSING/PARTIAL) | No change: in `keys.luau`/`init.luau` since U10 to U26, each with its test (appearance_frame, panel_home, session_switcher, session_tabs). Verdicts corrected. | read | - |
| App menus | Edit menu: Undo, Redo, Cut, Copy, Paste, Select All (-, 6 rows) | `src/menu_bar.rs`: an Edit menu after File with zgx-desktop's standard items (Undo, Redo / Cut, Copy, Paste / Select All, then the scripts' Find), in Zeron's bar and its fallback. Their keys are held from the start, so a plugin asking ⌘C goes without it (its Plugins row says it's Zeron's Copy) rather than the platform refusing the whole bar. On macOS zgx-desktop's `edit_keys` gives those keys to zgx's view first; on Linux the standard items bind no key (ctrl+c in a terminal unchanged). | Rust `menu_bar_tests::the_edit_menu_has_the_platform_s_items_and_keeps_their_keys` (falsified) | Rust |

Strings: one new key in each locale (`shell.palette.in_settings`: "In Settings", "在设置中"), written with the `spend` line kept as it was; no `ds.*` key, so `ui/ds/locale_en.luau` is unchanged.

### Tests and falsification

New: Luau `apps/zgx/ui/tests/palette_habits.test.luau` (10 tests); Rust `menu_bar_tests::the_edit_menu_has_the_platform_s_items_and_keeps_their_keys`. Changed: `settings_compaction.test.luau` (one step, above). All green alone.

Falsified, each restored and green again:
- **Focus return (the brief's).** A composer refocus added as the palette closes (`refocus()` when `view.palette` goes false): "Escape gives the keys back to whatever had them, not to the composer" failed at line 81 (`expected false to be true`: the sidebar row lost the keys). Unmounting the palette instead of closing its modal did not break the return (zgx restores focus on a removed scope too), so that is not a risk here.
- **Escape at once.** `escape_closes = false`: "opens over the composer…" failed at line 59.
- **Results never jump.** The card centred instead of top-held: "typing on…" failed `expected 373 to be 318`.
- **Chat open aside.** `search_only` dropped from the open chat: failed ("Write the docs" listed). **Side chats.** `now.children` not read: failed.
- **Setting rows.** Not listed: "a setting found…" failed at line 174; listed with nothing typed (`search_only` ignored): failed at line 175 (the Settings scope's count).
- **Keymap caps.** New chat's cap the literal `cmd+n`: "a row's keys follow…" failed at line 199. **Branch gate.** The branch always given: failed at line 216.
- **⌘1–4.** `scope_key` skipped: failed `expected "/session/a2" to be "/"`. **⌘, toggle.** The leave branch off: failed `expected "/settings/general" to be "/session/a2"`.
- **Drag let go.** The field's refocus removed: "a lifted row let go…" failed.
- **Edit menu (Rust).** The standard keys not held: failed `left: Some("menu accelerators must be unique") right: None`.

### Suite comparison

`/tmp/cloud/full.sh u27c` on the final tree (logs `/tmp/cloud/u27c-ui.log`, `u27c-host.log`, `u27c-compare.txt`):
- **UI 1269 passed, 107 failed: no new red of mine.** 192 "script exceeded its time budget" lines this run (u27b's had 64): a burst of the machine's, not the tree's. Per-test times against u27b's run have a median ratio of 1.015 over 1176 tests, and the palette tests' are unchanged. `compare.sh` reran every new red that hit the budget alone: green, except eleven whose rerun hit the budget again at mount (`mount: shell_fixture.luau: … time budget`); I reran those eleven alone and each passed (`a first launch, nothing saved…`, `a new chat's page stays a card…`, `a pointer at rest under the cards…`, `a press outside the page closes the card too…`, `a rail button opens its section's card…`, `a rename opens what folds its row away`, `a run gone quiet and back…`, `a session's row shows its running subagents…`, `fingers across the page pull the pill in…`, `reordering inside a full Pinned…`, `with both levels on, pinning a session…`). The same budget red at mount happens on HEAD's ui copied aside (`the palette's In Files lists lines…`, once in 12). Five baseline appearance_frame reds passed this run, as in u27b. An earlier full UI run on this tree had one real new red, `settings_compaction` (⌘, now leaves Settings): fixed in the test.
- **Host: not run in full.** The test binaries' link failed (`ld terminated with signal 7 [Bus error]`) with the disk at 519 MB free; I deleted `apps/zgx/target/debug/incremental` (1.3 GB) at once and did not build again (the 800 MB rule). Before that, `cargo test --bin zeron-zgx menu_bar`: 10 passed, 1 failed, the failure the Linux baseline's `menu_bar_tests::two_plugins_with_one_key_the_first_keeps_it`; the new Edit menu test green, and red when falsified. **The Lead needs to run the full host suite**, then `ZERON_V2_BLESS=1` (below). Disk at hand-off: 1.4 GB free, no incremental folder.

### Rows left, with reasons

Usage A:
- Row drag, drop and the return (3 rows): built, PARTIAL until U27-M16 (the hide under the drag and the drop need frames mid-drag; no pointer tool under Xvfb here, no xdotool).
- Capture Appshot chord, Cmd+I tray, Reasoning step keys: part 1's reasons stand (a modifier-chord listener and Input Monitoring; no tray, U26's default; no thinking-level step keys, and Cmd+= and Cmd+- are zoom here).
- Open model menu takes Cmd+digit: PARTIAL. The picker's own ⌘1–9 works when it hears the key, but in the app the menu's session jump has it first. The fix is the palette's deferral on the picker's side: a `scope_key`-like register from `ds/model_picker.luau`'s key handler, which only gets its panel (`choose`) per key press and keeps its open state inside the picker; not done in this part.

Usage B:
- Open usage: "Settings: Usage" opens zgx's Usage page; a separate "Open usage" command would be a second door. PARTIAL, for the pages part.

Usage C (not built): New terminal, New Claude Code CLI, New Codex CLI (⌘J is the terminal's door; the panel has no new-tab or CLI launch call), Open inbox, Open Supervisor, Tasks rows (no Supervisor by design; Inbox and Tasks as palette rows not reached), PR badge and PR search (`sessions.now` chats carry no pull request), Quick Capture as a global key (PARTIAL: app-level ⌘⌥N; a global hotkey is host work like Appshots').

Usage `-`: sink out on close (motion, not reached); key cap on each tab (zgx shows each scope's count there); Searching…/Indexing… words, the search failure texts, Looking for recent files…, No recent files (the file search's state would have to reach the root's `status`/`note`, and a failure has no section to stand beside: not reached); file-type icons, folder rows, mono content lines with ranges, Import and Add action rows, Playbook rows (not reached; Playbooks have no RPC, part 1b); Cmd+S at shell level; Unhandled Tab focus walk and keyboard layouts (UNSURE, Mac); rebinding rows for shortcuts zgx lacks. App menus: About Zeron, Check for Updates…, Settings in the app menu stay PARTIAL: the application menu is zgx-desktop's, so an item there is a zgx core change (`crates/zgx-desktop/src/app_menu.rs`, where the menu with Services and Hide is made, ReinaMacCredy/zgx); What's New (D); Quit blocked by unsaved files (a host quit gate, not reached); Close Window in the Window menu (zgx's is File's Close, ⌘W's cascade).

### Defaults Reina should see at acceptance

- Escape closes ⌘K at once, typed text and all (gpui's); inside one of its pages it goes back a page first; New project's own palette (⌘⇧N) keeps stepping back.
- With nothing typed, the chat open is not listed among Sessions (gpui's recent threads).
- Setting rows in the palette under "In Settings" (zgx's addition; gpui's palette has none): only once something is typed, five under All, the rest in the Settings scope; Shortcuts' rows left out.
- A palette row dragged out hides the palette; a drop nothing takes brings it back as it was.
- A second ⌘, leaves Settings (gpui's toggle).
- An Edit menu after File: Undo, Redo, Cut, Copy, Paste, Select All, then Find; a plugin cannot take those keys.
- With the palette open, ⌘1–⌘5 pick its scopes rather than jumping to a session.

### Mac proof list

- **U27-M15: the real keys.** Dev 60 (`zeron app launch --zgx --mock --n 60`), a mock chat open, its composer focused. ⌘K: the palette opens, its field focused; type "tidy", Esc once: closed, and a letter typed lands in the composer. Again with a sidebar row clicked first: Esc gives that row the keys. ⌘K then ⌘2: the Sessions scope, the window stays on its chat; palette closed, ⌘2 jumps to the second session. ⌘, twice: Settings, then back to the chat. Also ⌘U (a wallpaper), ⌘; (side chat on a browser tab), ⌃Tab held (the switcher), ⌘W (the tab cascade), each against gpui Dev 72. Rebind New chat to ⌘⇧Y in Settings → Shortcuts: ⌘K's New chat row shows ⌘⇧Y; rebind Search: the field's cap follows.
- **U27-M16: palette drag.** Dev 60 with two mock chats A and B, A open. ⌘K, type B's title, drag its row: the palette goes, the row's preview under the pointer. Drop on A's composer: a chip for B, the palette stays closed. Again onto the split's edge: B opens beside A. Again, let go over the sidebar's empty foot, then again pressing Escape mid-drag: each time the palette is back with B's title typed and its field focused. Compare gpui Dev 72's palette drag (memory `zeron-palette-drag`); shot the preview against the sidebar row's, both themes.
- **U27-M17: Edit menu.** Dev 60's menu bar: Edit after File with Undo, Redo, Cut, Copy, Paste, Select All, then Find. In the composer: type, ⌘A, ⌘X, ⌘V, ⌘Z, ⇧⌘Z work, and each menu item does the same; in a focused terminal ⌘C copies (no interrupt); in the code editor its own undo. Against gpui Dev 72's Edit menu. A test plugin asking `cmd+c`: its Plugins row says the key is Zeron's (Copy).
- **U27-M18: palette looks.** Dev 60 and gpui Dev 72, both themes, 1200 x 900: ⌘K's field cap against gpui's; type "follow": the "In Settings" section with "Follow-up behavior" and its "Chat · Composer" hint; Enter lands on the row, lit. Shots `shots/u27c-palette-{zgx,gpui}-{dark,light}.png`; sample the cap's fill and the hint's ink against the Files rows'.

### Files touched

- `apps/zgx/ui/ds/command_palette.luau` (Item `search_only` and `drag`, root `escape_closes`, `scope_key`, the search held across a drag, Settings rows capped under All).
- `apps/zgx/ui/screens/shell/palette.luau` (the open chat aside, side chats, the sidebar's Show, the session drag payload, caps from the keymap, the field's cap, setting rows, `escape_closes`).
- `apps/zgx/ui/screens/settings/search.luau` (`rows()`, `Hit.terms`).
- `apps/zgx/ui/screens/shell/init.luau` and its v2 copy `apps/zgx/ui/templates/zeron-v2/screens/shell/init.luau` (⌘, toggle, ⌘1–9 asking the palette first).
- `apps/zgx/src/menu_bar.rs` (Edit menu), `apps/zgx/src/menu_bar_tests.rs` (test).
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json` (one key each).
- Tests: new `apps/zgx/ui/tests/palette_habits.test.luau`; changed `apps/zgx/ui/tests/settings_compaction.test.luau`.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (24 verdict cells in the palette, shortcut and menu sections), this report.

### v2 copies changed

Yes: `apps/zgx/ui/templates/zeron-v2/screens/shell/init.luau` (the same two changes as `screens/shell/init.luau`). `zeron_v2_is_in_step_with_the_default` is the expected red until the Lead runs `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`.

### Carried settings

None: nothing here is a setting (the palette reads the sidebar's Show and the shortcut keymap, both kept already).

### Incident

`/opt/engmini/quit.sh`, after my one live Dev (pid 21548, launched for a drag check and abandoned: no chats and no pointer tool), also matched another Dev's engine by its command line (`pkill -f`): an app started at 04:36 (pid 31061, data under this session's scratchpad `dev/` folder, not launched by me) restarted its engine at once (pid 21832). Both left alone afterwards; Lead, check that Dev if it is yours.

## Part 2b: Mount cost and part 2's reds

Base HEAD `75813d4`. Mock only, no Dev launched, the seven variables unset for every run. No `crates/**`, zgx core or budget change.

### What grew, per commit

Measured on copies of `apps/zgx/ui` (`git archive <rev> apps/zgx/ui`, tests swapped for a probe that mounts `shell_fixture.luau` ten times), idle VM, Linux, the release CLI with Luau asserts. "Load" is the script's own evaluation, the part `Limits::load` (500 ms CPU) times: `ui.now()` at the fixture's first line and after `shell()` returns, median of 20 to 30 mounts. "CPU/mount" is the process's user+sys over a 10-mount run (mount, first build and teardown), 4 to 6 runs.

| Commit | Load, median (ms) | CPU/mount (ms) | Budget fails, isolated |
|---|---|---|---|
| ac8f8cd (U25) | 404 to 426 | 458 to 482 | 2/60, 0/40 |
| 02d6520 (U26) | 424 | 481 | 1/60 |
| a4e2e03 (U26 after review) | 404 to 414 | 480 | 1/60 |
| e44a2d7 (U26 committed) | 414 | 475 | 4/60 |
| 96624b4 (U27 part 1) | 420 | 489 | 2/60 |
| 66f7b3b (part 1b) | 424 | 490 | 2/60 |
| 75813d4 (part 2) | 419 to 426 | 476 to 483 | 3/60, 1/40 |
| **this part** | **381 to 395** | **432** | 0/40 |

What U26 and U27 added to the load is small and within run-to-run noise: about +10 to 15 ms (3%) from U25 to HEAD, mostly U27 part 1's new Settings pages (Routing 2.0 ms, Tools 1.4, Lab 1.0, Predictions 1.0, Chat 0.3), U26's Tasks store and Quick Capture (2.1), and bigger catalogs (`ds/locale`, +3.8 ms: `ui.i18n` reads both locales' JSON at load). The real finding: the shell's load was already ~83% of its budget at U25 and failed it in isolation at every commit, so a few percent more turned a rare tail into a common one in the suite. The load is 357 modules, about 5 MB of source, costing ~0.063 ms per KB (compile-bound): `@ds` 200 ms (it requires every component eagerly), the shell 115 ms (Settings' pages 41, page 24, panel 22), the sidebar 58 (its pills pull in `ds/transcript`).

### What was made lazy

Settings' pages. `screens/settings/init.luau` no longer requires its 23 page modules: it lists each page by its module's `ID`, `TITLE`, icon and group, with `module = "@app/screens/settings/<name>"`. `screens/shell/settings.luau` (`settings.add`) takes `module` in place of `view` and loads it:
- as the page is first shown: an effect on the route schedules `ui.after(0)`, which runs before the next frame is drawn, and the page's presence waits for it (no empty frame drawn);
- for a search over every page's rows (`settings.load_all()`): when Settings search has a query, or when ⌘K opens (its "In Settings" rows); a few modules a turn, each turn under 12 ms, well inside a call's budget.

Always from a timer, never from a build: a module first required inside a build has its top-level effects and computeds owned by that build, and they stop when the page is put away (falsified below). Archived was loaded that way before (inside the page's build); it is a `module` page now too. Kept at load: `search`, `store`, `chimes`, Cloud and Billing (conditional, indexed by `init`'s own effect), and `screens/language`, which only General required before (the fixture's locale effect). `computer` stays loaded at mount by `chat/row_props`, as before.

Not changed: the Tasks store (the rail's badge reads it at mount; 1.6 ms), the Inbox (already loaded only when its page shows), the palette's rows (built only when it opens). A further lever, measured and not taken: `ds/init.luau` handing out its components lazily (no `ds` module but `material` has top-level effects) saves another ~20 ms of load in a scratch copy; it is outside this unit's files and touches every screen's types, so it is left for the Lead.

### Guard

Added to `tests/settings_motion.test.luau`: "Settings' pages load as they're first shown, not with the shell, and what one follows stays followed once it's put away". After mount Appearance's own state (`settings_reduce_motion`) does not exist; on Appearance it does; with General open, Reduce motion changed, it follows (its module's effect is the script's). Falsified twice: Appearance required by `settings/init` again (fails at line 37, `expected true to be false`); the page's module loaded inside its build (fails at line 47, `expected "system" to be "on"`). A timing guard was not added: on this VM the same tree's load ranges 360 to 490 ms wall between mounts (CPU steal), so any threshold with headroom either flakes or guards nothing.

### Part 2's reds

| Red | Cause | Fix |
|---|---|---|
| compaction settings: gpui's rows with the engine's values | the mount's time budget (`mount: shell_fixture.luau`, line 10) | the mount cut; green alone 3 of 3 and in u27d |
| images past twelve are left off with a word | the same, `tasks_fixture.luau` (it loads the shell fixture) | the same |
| the header's words and the groups' names sit on the cards' text edge | the same (line 15) | the same |
| the palette opens over the composer with the keys, Escape closes it at once… | the same (line 12) | the same |
| the palette's In Files lists lines found… | the same (line 51) | the same |
| the sidebar's foot says what's wrong with the connection… | the same (line 51) | the same |
| host `palette_focus_tests::every_way_the_palette_closes_gives_focus_back` | the test was the stale side: its Typed and KeysTyped closes still asserted "the first Escape clears, not closes", against part 2's recorded default (Escape at the root closes at once, typed text and all) | test updated: after typing, one Escape closes, and focus must be back where it was. Falsified: `escape_closes = false` makes it fail ("closed by Typed: still open", 12 cases) |

One test changed for the lazy pages: `settings_motion`'s `open()` sets Appearance's state right after clicking its tab; it now delivers one frame first (the page's module, and its states, load before the next frame).

### Suite (`/tmp/cloud/full.sh u27d`)

```
UI: 1364 passed, 13 failed
UI new reds:
  flake (time budget, passed alone): a refused start says the engine's words and gives Start back (ui/tests/tasks_page.test.luau)
  flake (time budget, passed alone): keyboard all the way: arrows walk the rows, Enter opens the card, Escape closes it, Space ticks (ui/tests/tasks_page.test.luau)
  flake (time budget, passed alone): ⌘↩ starts the open card's own task alone, and works from its title (ui/tests/tasks_page.test.luau)
UI fixed: (six appearance_frame and chat_actions baseline reds passed)
Host: 636 passed 13 failed
Host new reds:
  RED: plugins::official::tests::zeron_v2_is_in_step_with_the_default
```

Time-budget lines: 6 (3 mounts, all `tasks_fixture`, each green alone), against u27lead2's 142 (71 mounts) and U26's 4. The 10 other UI reds are the Linux baseline's. The v2 red is the expected one for the Lead's bless. An earlier full UI run on the tree had 1363 passed, 13 failed, 6 budget lines, one real new red (`settings_motion`, fixed as above).

### Defaults Reina should see at acceptance

- A Settings page's code loads the first time it opens, before that frame is drawn; ⌘K's first open (or a first Settings search) loads the rest over a few frames.

### Mac proof list

- **U27-M19: Settings and ⌘K open, cold.** Dev 60 just launched, a mock chat open. ⌘, : Settings shows General at once, no empty page first (record `zeron app frames` over the open, and a shot `shots/u27d-settings-cold.png`); click each page down the list once: each shows filled on its first frame. Quit, launch again, ⌘K at once: the open animation runs without a hitch (frames over 1 s against a second ⌘K after Esc); type "follow": "Follow-up behavior" under In Settings. Then 10 s idle: 0 frames.

### Files touched

- `apps/zgx/ui/screens/shell/settings.luau` (`module` pages, the loader, `load_all`, Archived as a module page)
- `apps/zgx/ui/screens/settings/init.luau` (pages by id and module; `screens/language` kept; a search loads every page)
- `apps/zgx/ui/screens/shell/palette.luau` (⌘K open loads Settings' pages for its rows)
- `apps/zgx/ui/tests/settings_motion.test.luau` (the guard; one frame in `open()`)
- `apps/zgx/src/palette_focus_tests.rs` (Escape closes at once)
- this report

### v2 copies changed

No.

### Carried settings

None.

### Left behind

Nothing: scratch copies deleted, `apps/zgx/target/debug/incremental` deleted, no Dev or engine started.

## Part 3: PR and Git

Suite tag `u27e`. Base HEAD `ba8fff5`, tree clean at start. Scope: `## PR page, Git page, Changes pane, history` (all sections) and the six Settings > Source control rows part 1 left. Every row of the PR/Git sections is Usage C except one A row (Changes pane, "Comment card in diff with Edit and Remove"): the A row first, then the C rows that were cheap inside the plugins. Built by extending `plugins-builtin/git` and `plugins-builtin/github`, the SDK every plugin carries, and one host action; no zgx core change, no `crates/**` change, no rustfmt. Mock only: no Dev launched, nothing signed in, no network (GitHub and the device's Git service played by the Rust fixtures).

### What was built

| Section | Row (usage) | What changed | Proven by | Layer |
|---|---|---|---|---|
| Right pane Changes | Comment card in diff with Edit and Remove (A) | Git's Changes (`plugins-builtin/git/changes.luau`): each of this chat's comments still on its draft stands as a card under its last line, in the diff's own band (`ds/inline_block` InlineBlock): the location chip ("src/graph.rs:1–2", "(old)" for an old line), its note, and Edit and Remove on `ds/comment`'s actions group, shown while the pointer or the keys are on the card (gpui's group hover). Edit puts its words back in the writer under the same lines (the card makes way), Save sends it again under its own key; Remove takes it off the draft. A new comment's key now carries a number of its own, so two comments on the same lines are two chips. Plumbing: `zeron.composed()` carries each comment's `note` (`screens/plugins/init.luau`, `ChatShared.plugin_comments` returns `body`); `ChatShared.attach_comment` updates a plugin's chip in place when asked again under its key; new SDK `zeron.uncompose_comment(key)` (pcall: an older host has no such action) over a new host action `plugin.<id>.uncompose_comment` (`src/plugins/mod.rs`, "compose" required, `grants::OWN_ACTIONS`), handled as `ChatShared.remove_plugin_comment`. | Rust `git_s_diff_comments_go_to_the_chat_s_draft_and_mark_their_lines` (extended: cards under the right lines, actions quiet until hovered, Remove heard with its key, Edit reopens under the line and Save resends the same key with the new note); Luau `chat_comments` "a plugin's comments on a diff…" (extended: note told back, asked again updates the chip, the plugin's Remove takes it off) | Rust, Luau |
| PR board | Title with the open count beside it (C) | `github/board.luau`: the total beside "Pull requests" (gpui's `pull_request_count`: GitHub's count or the rows loaded, whichever is more) once the list is GitHub's. | Rust `github_s_board_lists_a_project_s_pull_requests_by_filter_and_opens_one` (extended) | Rust |
| PR board | Refresh spinner (C); freshness tooltip (C) | The refresh button gives way to a ring while a refresh or a quiet re-ask is out. Its name is "Refresh pull requests"; its tooltip says "Loaded just now · Refresh pull requests" or "Loaded Nm ago · …" from the page's `fetchedAt`, worked out as the pointer comes onto it. | tooltip: Rust board test; ring: Mac U27-M21 | Rust, Mac |
| PR board | Kept results on a refused refresh, with gpui's toast (C) | A quiet refresh GitHub refuses keeps the rows and toasts "Couldn't refresh pull requests. Showing the last loaded results." | Mac U27-M21 (the fixture can't refuse it: a refresh within 15 s answers from `pulls.luau`'s cache) | Mac |
| PR board | "N of M pull requests" while searching (C) | The foot says matched of loaded while a search is typed, GitHub's shown of total otherwise. | Rust board test ("1 of 3 pull requests"), falsified | Rust |
| PR board | Load more: remaining count, Loading more…, Try again (C) | "Load N more" (what's left, a page of 30 at most), "Loading more…" while asked (disabled), "Try again" when GitHub refuses the next page, the list kept (before, a refused page took the whole board to its failed state). | Rust board test (a refused page: rows stay, Try again; then the page) | Rust |
| PR board | Empty per filter and no results: Show all pull requests (C, 2 rows) | The empty state's action "Show all pull requests": search cleared, filter All. | Rust board test (no-match path; the filter path is the same action) | Rust |
| PR detail | Copy link with "Link copied" (C) | `github/viewer.luau` header actions: Copy link writes the pull request's URL, then reads "Link copied" with a check for 1.5 s. | Rust `github_s_viewer_merges_closes_and_reviews_a_pull_request` (clipboard, label) | Rust |
| PR detail | Checkout block with Copy checkout command (C) | Summary's last section "Checkout": `gh pr checkout N --repo owner/name` (proto's `checkout_command`) and Copy checkout command (clipboard, toast "Checkout command copied"). | Rust viewer merge test | Rust |
| PR detail | Merge confirm dialog with Cancel and Escape (C) | The merge button asks first: ds Dialog "Merge pull request?", "This merges #1264 into main using squash." (proto's `merge_confirm`), its confirm the method's own label; Escape and Cancel leave it, nothing merged. | Rust viewer merge test (falsified: merging on the button's click fails it) | Rust |
| PR detail | Action toasts (C) | Toasts "Pull request merged", "Pull request approved", "Changes requested", "Review submitted" (gpui's words) on success. A refusal stays in the viewer's banner where it was asked (one door, not also a toast). | Rust viewer merge test (approved, merged) | Rust |
| PR detail Code tab | Copy path per file, Copy diff (C, 2 rows) | A file row's menu (secondary click), at both widths: Copy path, Copy diff (GitHub's whole diff, as gpui's `pr-copy-patch`; zgx's Code tab has no toolbar of its own, so it's the file's menu). | Rust `github_s_viewer_shows_each_file_s_diff_in_code` (extended: both items, clipboard) | Rust |
| Git page | Toasts: Committed, Checked out, Created branch (C) | `git/changes.luau` "Committed abcdef1 to feature/graph" (the service's sha); `git/view.luau` "Checked out main.", "Created x and checked it out.". | Rust `git_commits_and_pushes_and_a_refused_push_pulls_first` (commit, checkout from the branch menu) | Rust |
| Git commit composer | Commit message box, Cmd+Enter (C) | ⌘↵ in the message commits as the button would, refused while the button is disabled. | Rust commit test (falsified) | Rust |
| Git commit composer | Discard: Delete for untracked (C) | One untracked file asks "Delete history.md?", "It is untracked, so this can't be undone.", Delete (gpui's words). | Rust `git_stages_and_discards_after_asking` (extended: the question, Escape leaves it, nothing discarded) | Rust |

Strings: git plugin 10 keys, GitHub plugin 33 keys, each in `locales/en.json` and `zh-Hans.json` of its plugin (written with the files' own two-space format; no app locale and no `ds.*` key changed).

Harness changes in `src/plugins/examples_tests.rs`: the git tab hears `plugin.git.uncompose_comment`; the board's fixture is `board_in()` (the world, to refuse a page mid-test; `board()` wraps it) and hears toasts; the viewer's runs `TestApp::with_desktop` (a clipboard) and hears toasts.

### Tests and falsification

Extended (no new fixture): Rust `git_s_diff_comments_go_to_the_chat_s_draft_and_mark_their_lines`, `github_s_board_lists_a_project_s_pull_requests_by_filter_and_opens_one`, `github_s_viewer_merges_closes_and_reviews_a_pull_request`, `github_s_viewer_shows_each_file_s_diff_in_code`, `git_stages_and_discards_after_asking`, `git_commits_and_pushes_and_a_refused_push_pulls_first`; Luau `chat_comments` "a plugin's comments on a diff…". `cargo test --bin zeron-zgx -- plugins::` 219 passed, 0 failed.

Falsified, each restored and green again:
- **Card's Remove.** `zeron.uncompose_comment` not called: the diff comments test fails at the Remove step (`left: [] right: [key]`).
- **Card's Edit.** Save sending a fresh key instead of the card's own: the same test fails (`key` differs: a second chip, not the first changed).
- **The chip updated in place (Luau).** `attach_comment`'s same-key branch skipped: `chat_comments` fails at line 53 (three comments, not two).
- **Merge asks first.** The merge button merging on its click: the viewer merge test fails at the dialog step (line 1420).
- **Search count.** The matched count dropped: the board test fails at line 1894.
- **⌘↵.** The TextArea's `on_submit` not committing: the commit test fails waiting for the second commit (line 3074).

### Suite comparison

`/tmp/cloud/full.sh u27e` on the final tree (logs `/tmp/cloud/u27e-ui.log`, `u27e-host.log`):

```
UI: 1366 passed, 11 failed
UI new reds:
UI fixed:
  A chat shows the art only with Chat background on, by its placement (ui/tests/appearance_frame.test.luau)
  Advanced look: shut at first, and a search landing past it opens it (ui/tests/appearance_frame.test.luau)
  Appearance: Chat background's tuning shows with it on, its preview among it (ui/tests/appearance_frame.test.luau)
  Appearance: the frame's rows come and go as Zeron's (ui/tests/appearance_frame.test.luau)
  The art's hero is the window's 72%, 760 at most, from the window's top; a plugin's stays in its place (ui/tests/appearance_frame.test.luau)
Host: 637 passed 12 failed
Host new reds:
Host fixed:
```

**No new red in either suite.** The 11 UI reds and the 12 host reds are the Linux baseline's; the five "fixed" appearance_frame tests are the baseline reds that pass on some runs (as in u27b, u27d). Time-budget lines: 0 (u27d had 6). Host: one more passing than u27d's 636 (u27d's one red, `zeron_v2_is_in_step_with_the_default`, is green since the Lead's bless, and no test was added). Disk at its lowest during the host suite: 1010 MB free; no build started under 800 MB.

### Rows left, with reasons

Usage A: none left. The A row is built and proven by tests; its looks wait for U27-M20, so its verdict is PARTIAL (Mac proof U27-M20).

Settings > Source control (C, 6 rows) and what reads them, left:
- Commit message presets, Instruction text, Default model and Reset, and the commit composer's Generate commit message rows (Write with AI, Rewrite, "Writing… Esc to stop"; "Written by model", "Could not write a message"; Instruction and default model to Settings): the engine has GenerateCommitMessage, but a plugin reaching it needs a host action gated on a permission. The engine's vocabulary (`crates/engine/src/plugins/manifest.rs` `KNOWN_PERMISSIONS`) has none for "run a model on a checkout", and that file is off limits; gating a paid model run on an unrelated permission ("service", "compose") would grant it silently. Without Write with AI, a setting nothing reads is a dead door (part 1's reason stands). The change to make: a permission (say `"source_control.ai"`) in `KNOWN_PERMISSIONS` and the consent copy, then host `plugin.<id>.commit_message { session, instruction?, model? }` calling `GenerateCommitMessage` with `chatId`, then the Settings page.
- While an agent is running (and the Git page's Agent busy banner and "An agent is running…" reason rows): the plugin can read its session's status and a `choice` setting from its manifest, but zgx's plugin settings page draws a manifest's labels and options in English only (`ui/screens/plugins/settings.luau` `label_of`, `description_of`), so the policy would not read in zh-Hans; an app Settings page writing a plugin's settings would be a second door to Settings > Plugins > Git. Not built. The fix: plugin settings labels looked up in the plugin's own locales (`settings.<id>.label`), then the setting in `git/zeron-plugin.json`.
- PR chat history, New chat when idle: zgx has no PR chat dock (its 14 rows MISSING, a whole surface).

PR and Git C rows not reached (cost over cheap), by section:
- PR board: repository menu (Recent repositories, owner/name entry, per-row finding), device switcher (gh runs on this computer), sort menu, Needs you and Starred pills, stars, groups and their headers, row glyph tones, title tooltip, CI text with short SHA and its tooltip, row date, row layouts by width, the split list (slide, compact rows, arrows, Esc), a virtualized board list, Choose repository action, Ready when you are, errors by kind, detection timeout, the page dock (Pull requests or Git).
- PR detail frame: full page or split per setting, the "Open pull requests in" setting and links from chat (`plugin_links`, an earlier unit's), title line, Deleted account, repository item, "Loaded Xm ago", the floating pill dock with Back and Hide, digit keys 1 to 3, Esc, skeletons, the device-aware load.
- Summary: labels and reviewers rows and pickers (GraphQL mutations not in `pulls.luau`), the assessment card's Next and commit chip, media placeholders and lightbox retry, Hand off to an agent and its states, Verification.
- Merge, review, comment: a Review menu with Comment as review and its own-PR note, the 60,000-byte check, a docked Activity composer, @-mentions, a draft kept per PR, "Posting comment".
- Code tab: tree keys, Previous/Next file, Expand or Collapse all, skeletons. Activity: the unavailable banner, Resolved/Unresolved words.
- PR chat dock (14 rows): a whole surface.
- PR badges: badge tooltip card, the sidebar setting, title bar tab and composer branch chip badges, the old-device state.
- Git page frame: a Git page of its own per project (project, repository, device and checkout menus, Pick a project), sync menu progress and push confirm, the commit orb and `c` key, Esc order, Cherry-picked toast (zgx's Git has no cherry-pick).
- Commit composer: Staged and Changes sections, Commit all, "Stage files first" tooltip, Stash (button, menu, pop note), Abort cherry-pick.
- Commit panel: resize handle, close button, Open or Fold diff, cherry-pick and its note, checkout of a commit or ref (detached), the Create branch form's checkbox, a11y focus order, the 1000-file feel (UNSURE stays).
- History and graph: the path morph, branch tips view, row motion, expanding search, fuzzy search, columns (header, resize, reorder, menu, right click), author display, ref overflow in place, the Uncommitted row, Load more row states, empties, scroll anchor (UNSURE), persisted widths.
- Changes pane: Expand or Collapse all, Refresh button, stream banners, New file notice, Open in file browser (no plugin route into the files pane), locate_file, "last turn is always known" (engine turn state, core).

### Defaults Reina should see at acceptance

- A comment left on Git's diff shows twice, as gpui's does: a chip on the composer and a card under its lines; Edit and Remove on the card. Two comments on the same lines are two chips (each comment's key is its own).
- Merging a pull request asks first (gpui's dialog); Escape or Cancel leaves it.
- Success toasts for merged, approved, changes requested, review submitted, committed, checked out, created branch. A refusal stays in the banner where it was asked, never also a toast (one door).
- Copy link sits in the viewer's header actions (zgx has no titlebar string); Copy path and Copy diff are a file row's menu in the Code tab (gpui has a Copy path button per header and Copy diff in the Code toolbar).
- Checkout sits as the Summary's last section, with Copy checkout command; gpui's Verification platform tabs beside it are not built.
- One untracked file is asked about as "Delete …?" in zgx's dialog (gpui asks inline under the row).
- The board's refresh says how fresh the list is in its tooltip, its name staying "Refresh pull requests"; a refused next page keeps the list and says Try again on the button.
- Source control settings stay out until something reads them (Write with AI needs an engine permission, the agent-busy policy needs plugin settings in zh-Hans).

### Mac proof list

- **U27-M20: the comment card.** Dev 60 (`zeron app launch --zgx --mock --n 60`), a mock chat in a scratch git folder with one modified file, its panel's Changes tab; gpui `Zeron Dev 72` on the same folder's Changes pane. Leave a comment on a line and one on a range (drag the +): a chip each on the composer, a card each under its last line. Shot `shots/u27e-card-{zgx,gpui}-{dark,light}.png` at 1200 x 900 and in a side pane. Compare: the card's band against gpui's (gpui: ink 0.05 wash and a 35% accent bar; zgx: hairlines, no wash), the location chip, the note's ink, Edit and Remove fading in under the pointer on both (gpui: a bare pen and close-circle at 12 px; zgx: the comment actions group's 24-point buttons on a chip fill): name the size difference. Edit: the writer opens with the words, Save changes the chip's words; Remove: chip and card go. Point at a chip: its lines light, as before.
- **U27-M21: the board's head and refusals.** On the Mac with gh signed in as Reina (read-only calls only), Dev 60's Pull requests page on a project with open pull requests, beside gpui Dev 72's. Shot both heads: the count beside the title (size and ink against gpui's 13 px muted). Hover Refresh: "Loaded just now · Refresh pull requests"; wait two minutes: "Loaded 2m ago …". Press Refresh: the ring stands in the button while it asks. Wait 20 s, turn Wi-Fi off, press Refresh: the rows stay and the toast says "Couldn't refresh pull requests. Showing the last loaded results."; with Wi-Fi still off press Load N more (on a repository with more than 30): the rows stay and the button says Try again. Type a word: "N of M pull requests" under the card.
- **U27-M22: the viewer's new parts.** Dev 60 on a pull request of a scratch repository Reina owns (never zeronsh/zeron: Reina has read only there, memory `zeron-pr-page`), against gpui Dev 72's detail. Copy link: the glyph turns to a check for 1.5 s, the clipboard holds the URL. Summary's Checkout section: shot it (the command is not mono yet: say whether it should be); Copy checkout command: the clipboard holds `gh pr checkout N --repo owner/name`. Merge button: the dialog, shot against gpui's `pr-merge-dialog`, both themes; Escape closes it, Cancel closes it; only on the scratch repository press the dialog's merge and see "Pull request merged". Approve on the scratch repository (another account's pull request): "Pull request approved".
- **U27-M23: Git's toasts and keys.** Dev 60, a mock chat in a scratch git folder, Changes tab: stage a file, type a message, ⌘↵: the commit lands and "Committed abc1234 to <branch>" shows; pick another branch from the branch menu: "Checked out <branch>."; New branch: "Created <name> and checked it out."; a new untracked file's Discard: "Delete <name>?" with "It is untracked, so this can't be undone." and Delete. Compare the toasts' place and look with gpui Dev 72's Git page notices.
- **U27-M24: the Code tab's file menu.** Dev 60 on a pull request in the side pane and at the window's width: secondary click on a file row, Copy path, then Copy diff; paste each into a text editor. Shot the menu against gpui's Code tab (Copy path in each file header, Copy diff in its toolbar).

### Files touched

- `apps/zgx/plugins-builtin/git/changes.luau` (cards, Edit and Remove, keys of their own, commit toast, ⌘↵, Delete for untracked), `git/view.luau` (branch toasts), `git/locales/en.json`, `git/locales/zh-Hans.json`.
- `apps/zgx/plugins-builtin/github/board.luau` (count, ring, freshness tooltip, kept-results toast, matching count, Load more states, Show all), `github/viewer.luau` (Copy link, merge dialog, toasts, Checkout, Copy path and Copy diff), `github/locales/en.json`, `github/locales/zh-Hans.json`.
- `apps/zgx/plugins-sdk/zeron.luau` (`composed()` note, `uncompose_comment`) and its 12 identical copies: `plugins-builtin/{git,github,parallax-scenes}/zeron.luau`, `plugins-dev/{checkout-status,compact-sidebar,focus,md-hello,notes-tool,ping,session-status,session-words,settings-demo}/zeron.luau` (kept byte-identical; `crates/engine`'s scaffold `include_str!`s the SDK, so the engine's next build carries it).
- `apps/zgx/src/plugins/mod.rs` (`plugin.<id>.uncompose_comment`), `apps/zgx/src/plugins/grants.rs` (OWN_ACTIONS), `apps/zgx/src/plugins/examples_tests.rs` (six tests extended, three harnesses).
- `apps/zgx/ui/screens/chat/shared.luau` (`attach_comment` same-key update, `plugin_comments` body, `remove_plugin_comment`), `apps/zgx/ui/screens/plugins/init.luau` (note in `composed`, the `uncompose_comment` request).
- `apps/zgx/ui/chat_fixture.luau` (two commands, `test_plugin_notes`), `apps/zgx/ui/tests/chat_comments.test.luau`.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (28 verdict cells: 22 under `## PR page, Git page, Changes pane, history`, built or left with the reason, and the 6 under `### Source control`), this report.

### v2 copies changed

No. None of the files touched has a copy under `ui/templates/zeron-v2/`.

### Carried settings

None: no setting added.

### Left behind

Removed `apps/zgx/target/debug/deps/zeron_zgx-c4b9496a010cc8e3.tmp53737c1` at the start (560 MB, a half-written link from an earlier crashed build, no other links to it, no cargo running). `apps/zgx/target/debug/incremental` deleted before the full run and again at the end. No Dev or engine started.

## Part 4: Pages

Suite tag `u27f`. Base HEAD `27fcfcc`, tree clean at start. Scope: the SURFACE-CHECKLIST rows of `## New chat page and whole pages` the brief names (New chat canvas, Home cards, Home widgets, Agent updates, Onboarding, What's New, Docs, Skills, Usage, account_usage, Playbooks), Usage A first, then B; C and D left (none was cheap). Mock only: no Dev launched (disk: a debug app build is about 600 MB more), nothing signed in, no network; the seven variables unset for every run. No `crates/**` change, no zgx core change, no rustfmt of `apps/zgx`, `CARGO_INCREMENTAL=0` never set.

Of the 13 non-HAVE A rows on the New chat canvas, 9 were stale cells: U10 (hero height, cutout, frosted 0.84, strip, hand-off, decode) and U18/U19 (Plan chip, device and checkout chips) had built them; they were read and set from the code and tests (HAVE where a test proves them, PARTIAL with a Mac proof id where only a look is left). Two A rows were built (the headline, ASCII on light paper); one A row is left (the Playbook hero: Playbooks are not built). Four B rows outside the Skills and Usage pages were stale too (auto-resume watch, ring source, hover probe, 5-minute poll, optimistic switch).

### What was built

| Section | Row (usage) | What changed | Proven by | Layer |
|---|---|---|---|---|
| New chat canvas | Headline "What should we work on?" (A) | `screens/chat/composer.luau` (and its v2 copy): `#new-chat-headline` over a new chat's composer, gpui's numbers (30 on a 38 line, its foot 18 over the 28 above the pill: `HERO_HEADLINE_*`), centred on the composer and moving with it as a draft grows, there only with a new chat's form, fading out (160 ms) as it sends. `chat.home.headline` in both locales. The plugin slot `chat.home` stays as it was. | Luau `the chat page's parts carry the names plugins place by` (extended: the words, above the composer, centred, gone on a session); falsified | Luau |
| New chat canvas | Effects adapt to light and dark paper (A) | `ds/effects.luau` `ascii` takes the paper (params[0].w) as halftone and scanlines did: on light paper the luminance is turned over, so the dark parts take the glyphs, inked in the sample's colour (60%) over a picture lifted a quarter towards white (gpui `ascii_pixels`). `ds/wallpaper.luau` passes `light()` and names the paper in its key, so a scheme change redraws it. | shader output not testable headless: U27-M27 | Mac |
| Skills page | Route, rail item, filters, title and count, loading and failure, empty, grid, card (B, 8 rows) | New `screens/skills/init.luau` and `store.luau`, loaded as the page first shows (`page.luau`'s built-in pages, `boundary.screen`: nothing new at mount). Rail `#rail-skills` after Tasks (gpui's order), `/plugin/zeron/skills`. Title "All skills" or the agent's name, "N skills" (ICU plural), "Loading skills…", "Could not load skills: …" (an older host without the action says so), "No skills installed for this harness.". Filters: All skills and each offered agent with its mark and count, a row over the cards (zgx keeps its chats' sidebar: default below). Grid: two columns when min(width, 880) - 56 >= 560, else one, built again with a 150 ms fade as the filter or the list changes. Card: 34 tile in gpui's branch ink, title, description, hover wash. | Luau `skills_page.test.luau` (7 tests) | Luau |
| Skills page | Dialog, badges and path, SKILL.md, its three states, Use this skill, More (Open, Reveal, Copy), Escape order, Uninstall and its question, Move to Trash and its toast, Try now (B, 14 rows) | A modal 580 wide: round tile, the switch, More (on disk only), Close; 20 semibold title, "Skill", the description to three lines; a badge per agent; the folder in mono, home as `~`; SKILL.md past its front matter in ds/markdown, in a block 42% of the window tall (160 to 380), or "Loading SKILL.md…", "Could not read SKILL.md: …", "This skill comes from the harness…". The switch turns every copy's path off or on; `$` leaves an off skill out (by path: the host's `$` rows now carry `path`). More: Open (with the system), Reveal in Finder, Copy Markdown with "Copied SKILL.md". Escape: the menu (a panel of its own) first, then the Uninstall question (the modal's `on_close`), then the dialog. Uninstall asks "Moves the skill to the Trash. Every harness that loads it loses it." with Cancel and Move to Trash; done, the card goes and the list is read again; refused, "Could not move the skill to the Trash: …" and it stays. Try now: a new chat on the agent shown if it has the skill, else the new chat's agent if it does, else its first agent (the composer's new `shared.want_agent`), `$name` at the head of the draft, standing for its reference (with that agent's own command where the skill has one). | Luau `skills_page` (dialog, native and menu, switch, trash, try), `chat_invocations` "`$` lists the skills…" (extended) | Luau |
| Skills page | Grouped across agents; the host (B) | New `src/skills.rs`: `skills.list` (ListHarnesses, the offered agents as the model picker offers them, then ListSkills each; byte-equal copies under one name are one skill with every agent and path, gpui's `identity`/`group`; each entry's display name, shown path, reference and per-agent references), `skills.read`, `skills.open`, `skills.reveal`, `skills.trash` (each copy's folder to `~/.Trash` under a free name, gpui's `move_skill_to_trash`). Only a path the last list named is read, opened or moved. `skills.open` and `skills.trash` are refused in a template preview (`plugins/preview.rs` BLOCKED). Each call from the page is guarded with `pcall` for an older host. | Rust `skills::tests::equal_copies_under_one_name_are_one_skill_across_agents`, `a_skill_goes_to_the_trash_as_its_folder_under_a_free_name`; `plugins::preview::tests::every_blocked_action_checks_for_itself` | Rust |
| Usage page | Caption, unpriced note, per-provider rows, chart title, value axis, x labels, refresh, headline (B, 8 rows) | `screens/settings/usage.luau` toward gpui's summary: the headline 36 on a 42 line; "N sessions · API estimate" in dollars, "N sessions" in tokens; the unpriced note on its own line in dollars, in gpui's word ("responses"); a row per agent with any use (dot in Claude's orange, Grok's grey or the text's; mark; name; its sessions; its figure; "N% of cost · X tokens" / "N% of tokens · $X") from the host's new `providers` (`src/usage.rs`, zeron_proto UsageView); the chart named "Daily cost", "Daily processed tokens", "Hourly …"; a value axis on gpui's `nice_scale` (about four steps of 1, 2 or 5 times a power of ten) with labels in a 56 column and a hairline each, the bars scaled to its top; first, middle and last period under it in upper case; Refresh at half opacity while a read is out. The bars stay bars (curves per agent left, below). | Luau `usage.test.luau` "Usage reads the window…" (extended; window 1200 tall for the longer page); falsified | Luau |
| account_usage | Re-probe after a finished turn, 60 s floor; at the next window reset (B, 2 rows) | `src/agents.rs`: `heard_sessions`, fed each WatchSessions frame by `src/sessions.rs`: a session on this device whose `lastCompletedTurn` moved (a first sighting only noted, another device's ignored) looks at this Mac's usage again 5 s later, not within 60 s of the last forced look (account_usage.rs `note_turns`, `TURN_SETTLE`, `TURN_REFRESH_MIN`). Each load schedules the next look at the soonest `resetsAt` ahead of an account in use, plus 3 s; of two looks set, the sooner stands, and one landing within 30 s of a forced look waits (`schedule_device`, gpui's `schedule`). | Rust `agents::tests::a_turn_finished_here_looks_again_but_a_first_sighting_and_another_device_do_not` (also `next_reset`); falsified | Rust |

Stale cells set from the code (no change): New chat canvas Plan switch, Device popover, Checkout chip (HAVE, tests composer_place, composer_habits, chat_where), Composer cutout and Hero height (HAVE, U10), Frosted 0.84, Strip backdrop, Wallpaper hand-off, Decode prewarm, Project picker (PARTIAL with Mac proofs); Agent updates' auto-resume watch (HAVE); account_usage ring source, hover probe, 5-minute poll, optimistic switch (HAVE).

Strings: 35 keys in each of `ui/locales/en.json` and `zh-Hans.json` (`chat.home.headline`, `shell.boundary.screen.skills`, 25 `skills.*`, 8 `settings.usage.*` of which one, the unpriced note, reworded), written by a scratch script that keeps the files' format and the `spend` line; no `ds.*` key, so `ui/ds/locale_en.luau` is unchanged.

### Tests and falsification

New: Luau `ui/tests/skills_page.test.luau` (7) on the new `ui/skills_fixture.luau` (the shell fixture, the Skills host answered there, a `skills.refuse_next` command); Rust `skills::tests` (2), `agents::tests::a_turn_finished_here_looks_again_but_a_first_sighting_and_another_device_do_not`. Extended: Luau `chat_in_place` (the headline), `chat_invocations` (an off skill left out of `$`), `usage` (providers, caption, chart title, axis); `chat_fixture.luau`'s skill row and `usage_stub.luau` carry the new fields. `cargo test --bin zeron-zgx -- skills:: a_turn_finished completion:: preview`: 31 passed.

Falsified, each restored and green again:
- **Headline only on a new chat.** Its `shown_new()` condition dropped: `chat_in_place` fails at line 726 (`expected true to be false`, the headline on a session).
- **An off skill left out of `$`.** The path check in `Invocations.items` dropped: `chat_invocations` fails at line 59.
- **Try now asks for an agent that has it.** `shared.want_agent:set` dropped: skills_page fails (`expected "opus" to be "gpt-5.5"`).
- **Escape one layer at a time.** The modal's `on_close` closing the dialog whatever is up: skills_page fails at line 66 (the question's Escape closed the dialog).
- **Move to Trash takes the card.** The list left as it was after the move: skills_page fails at line 121.
- **The value axis on round steps.** `nice_scale`'s top the peak itself: usage fails at line 39.
- **A first sighting is not a turn's end.** `turns_ended` counting a first sighting: the Rust test fails at line 1767.

### Suite comparison

`/tmp/cloud/full.sh u27f` (logs `/tmp/cloud/u27f-ui.log`, `u27f-host.log`). The UI half ran to its end; the host half did not:

```
UI: 1372 passed, 12 failed
UI new reds:
  flake (time budget, passed alone): a press outside the page closes the card too, and a pick in its own menus does not (ui/tests/tasks_page.test.luau)
  flake (time budget, passed alone): the card saves its title a pause after typing, sets the due day, and deletes from its menu (ui/tests/tasks_page.test.luau)
UI fixed: the five appearance_frame baseline reds and `a model's name rolls into place` (baseline reds that pass on some runs, as in u27b, u27d, u27e)
Host: not run (see below)
```

**UI: no new red.** The 10 other UI reds are the Linux baseline's. Time-budget lines: 4, both mounts of `tasks_fixture` (the shell fixture's load), each test green alone; a `nice cargo check` of mine ran beside the suite for a minute. Nothing was added to the shell's start path but small nodes and states (the headline, the rail entry, `want_agent`, the `skills_disabled` persist); the Skills page, its store and the Usage page load as they first show.

**Host: not run, disk.** The run built the app and its test binary at once, each with its own incremental folder (about 1 GB each), and the volume filled (0 MB free; the test binary failed to compile with "No space left on device"). I stopped building, as the brief says under 800 MB, and deleted `apps/zgx/target/debug/incremental` (1.3 GB free now). What did run on this tree, before the carried setting was added: `cargo test --bin zeron-zgx -- skills:: a_turn_finished completion:: preview`, 31 passed, 0 failed (skills, agents' turn test, completion, the preview guard incl. `every_blocked_action_checks_for_itself`). Not run: `carried_settings::tests::settings_pages_come_across_as_this_app_takes_them` (extended for `disabledSkills` after that run; `cargo check` clean) and the rest of the host suite. Lead: the app binary (`target/debug/zeron-zgx`, 11:01) is current, so only the test binary needs building; `deps/zeron_zgx-c4b9496a010cc8e3` (561 MB) is that binary's stale copy, replaced by the next link, which I left in place. With it removed first, the test build still needs about 1.6 GB (incremental plus link), under the 800 MB line here.

### Rows left, with reasons

Usage A:
- New chat canvas, Playbook hero: shows only for a started playbook, and Playbooks are not built (rows `-`): gpui reads `zeron_engine::playbooks` in-process; zgx's host has no zeron-engine dependency and no playbook RPC. Landing: host `playbooks.list/create/start` reimplementing crates/engine/src/playbooks.rs (parse, the app and project folders, the template), or an engine RPC; then the question and subtitle in `#new-chat-headline`'s place and Settings > Playbooks. Not reached.
- The A rows left PARTIAL wait only for a look on the Mac (U27-M25 to M27).

Usage B:
- Skills, Sidebar swap: PARTIAL by design: zgx keeps its chats' sidebar; the agents are a row of filters over the cards, no Harnesses heading (default below).
- Skills, Pill link opens SKILL.md in the app: a skill's token in the draft opens the composer's own menu; SKILL.md is outside the chat's folder, so it is the Skills dialog or a file viewer on an outside path. Not reached.
- Usage, Chart: filled smooth curves per agent in brand colours, and Chart hover card: the bars stay (one colour a period, a tooltip each); curves per agent need the periods' per-agent figures (proto `PeriodTotal::by_provider`, not sent by `src/usage.rs` yet) and ds/chart's area drawn smooth with a guide line. Not reached.
- Usage, whole-page route and Token usage header: Usage stays a Settings page (the rail ring opens it), as built before; a page of its own would be a second door.
- Usage, Plan limits section, Plan card, Usage blocks, Pace foot, Extra Usage, Details fold, Account switch, Account row reason, Plan usage error: zgx shows plan limits on Settings > Providers' cards and the rail ring's card (one door); a second copy on Usage not built. Model table columns and Period table per-agent columns: the breakdown stays rows; "The engine is not connected." strip: the failure line stands.

Usage C and D, all left (none cheap):
- Needs you, Running, Recent cards (C, 17): zgx has no Home panel; the Inbox page (U26) carries what needs you; three columns under the composer would be a second door to it.
- Home widgets (C, 28): gpui's engine RPCs (`GetGitActivity`, `ListListeningServices`, `GetSystemStats`) opened in ENGINE_METHODS or a host module, the PR card on the GitHub plugin, polling while shown, the grid and its customize popover: a page of its own.
- What's New (D, 33): gpui's release data, pictures and 38 live visuals are its own; the Help menu rows belong with part 5's links.
- Docs route (D, 18): the 53-article corpus is not bundled; Onboarding's "How Tasks and plans work, in Docs" (D) waits for it.
- Agent updates' `-` rows (foot card, Update all dialog, Prepare Restart): not Usage A or B; Update all restarts devices and the app (part 5 owns app updates).
- Playbooks (`-`, 9): see the hero above.

### Defaults Reina should see at acceptance

- Every new chat says "What should we work on?" over its composer, as gpui (zh-Hans "我们来做点什么？"); a plugin's `chat.home` content stays where it was, under it.
- ASCII on light paper inks the dark parts over a picture lifted towards white (gpui's), where before it drew the dark theme's glyphs on a light window.
- Skills: a rail entry after Tasks. The agents are a row of filters over the cards, the chats' sidebar staying (gpui swaps the sidebar for a Skills list with a Harnesses heading). The dialog's Escape closes the More menu, then the Uninstall question, then the dialog; a click outside while the question is up takes back the question first. Move to Trash moves to `~/.Trash` (gpui's path, on Linux too). A skill turned off is left out of `$` on every chat of this computer, by its path (a zgx store key, carried from gpui's `disabledSkills`).
- Try now picks the agent shown on the page if it has the skill, else keeps the new chat's agent if it has it, else the skill's first; it doesn't send.
- Usage: the bars stay bars, now on gpui's value axis; "requests" became gpui's "responses" in the unpriced note; the agents' rows sit under the headline (gpui: a summary column left of the chart).
- This Mac's usage is asked again 5 s after a turn on this Mac ends (not within 60 s of the last ask) and 3 s past a usage window's reset, as gpui; mock chats' turns count too (they end turns like any).

### Mac proof list

- **U27-M25: the New chat headline.** Dev 60 (`zeron app launch --zgx --mock --n 60`) on a new chat in a project, beside gpui `Zeron Dev 72`'s, both themes, at 1200 x 900, 900 x 700 and 1512 x 949, with and without a wallpaper (Settings > Appearance). Shot `shots/u27f-headline-{zgx,gpui}-{dark,light}.png`. Compare: the words' size (30) and ink, their foot's gap to the pill (gpui 46 over the pill's top: 18 plus the 28 of chips), centring over the composer, the place as a long draft grows (its top stays); send a mock prompt: the headline goes as the composer slides (160 ms fade; gpui fades with the new-thread chrome). zh-Hans: "我们来做点什么？". 10 s idle on the new chat: 0 frames.
- **U27-M26: the project picker's list.** Dev 60 with 12 or more projects (rpc seed), the project chip's list against gpui's: rows, search, None and New project under the rule, the list's height before it scrolls (gpui 152) and its scrollbar. Shot both.
- **U27-M27: the wallpaper rows.** Dev 60 and gpui Dev 72, the same picture. (a) Appearance > Effect ASCII, light theme: shot `shots/u27f-ascii-light-{zgx,gpui}.png`, dark parts dense with glyphs over a light picture in both; then dark theme, the same. (b) Frost material on: sample the hero's mean colour on both (gpui 0.84 opacity). (c) Inset card on and off: the band under the tab strip, sampled at x = 600 top row. (d) Chat background on (Hero): send from a new chat, record `zeron app frames` over the send and a slowed look (FADE at 2 s in a scratch copy): the hero leaves as the chat's layer comes, no dark frame between. (e) Quit, launch cold onto a new chat: the picture is there on the first drawn frame (no pop).
- **U27-M28: the Skills page and its dialog.** Dev 60 on the Mac, where `ListSkills` finds the real `~/.claude/skills`, `~/.agents/skills` and `~/.codex/skills`, beside gpui Dev 72's Skills page. Shot the page at 1200 x 900 (two columns) and 700 wide (one), both themes: `shots/u27f-skills-{zgx,gpui}-{dark,light}.png`; compare the card fill (gpui block fill wash 0.045, hover 0.08) and the tile's ink (#c4b4ff / #7f22fe), the filter row against gpui's sidebar list (the zgx default), counts per agent equal to gpui's. Click an agent: the grid fades (150 ms). Open a skill both load: badges, `~/…` path, SKILL.md rendered; shot the dialog against gpui's. More: Open opens SKILL.md in the default editor, Reveal in Finder shows its folder, Copy Markdown puts the file on the clipboard with the toast. Turn Use this skill off, type `$` in a mock chat's composer: it isn't offered; on again: it is. Uninstall only on a scratch skill folder made for the check (`mkdir -p ~/.claude/skills/zgx-scratch && printf -- '---\nname: zgx-scratch\ndescription: scratch\n---\n# Scratch\n' > ~/.claude/skills/zgx-scratch/SKILL.md`): Move to Trash puts it in the Trash, the card goes. Try now on a skill: a new chat on its agent with `$name` in the draft; do not press Enter (a real agent would run). Escape order: menu, question, dialog. 10 s idle on the page and with the dialog open: 0 frames each.
- **U27-M29: the Usage page's summary and axis.** Dev 60, Settings > Usage, beside gpui Dev 72's Usage page, both themes, 30 days in dollars then tokens. Shot `shots/u27f-usage-{zgx,gpui}-{dark,light}.png`. Compare: the 36 headline, the caption, each agent's row (dot colour: Claude #d97757, Codex the text's, Grok grey; its mark; sessions; share line), the axis labels and gridlines against gpui's (the same round steps), the x labels (first, middle, last); press Refresh: the button dims while it reads. Name the remaining difference: bars against gpui's curves.
- **U27-M30: usage asked again after a turn and at a reset.** Dev 60 with a Claude login present on the Mac (read-only usage probes; no model run): send one prompt in a mock chat; within 10 s the Dev engine's log shows `ListAgentAccounts` with `forceUsage: true` (5 s after the turn), and none for a second mock turn within the next 60 s; with an account whose 5-hour window resets in the next minutes, a forced `ListAgentAccounts` about 3 s after its `resetsAt`, the rail ring dropping as gpui's does.

### Files touched

- `apps/zgx/src/skills.rs` (new: the Skills host and its two tests), `apps/zgx/src/main.rs` (module, install), `apps/zgx/src/completion.rs` (`link` pub(crate), skill rows carry `path`), `apps/zgx/src/plugins/preview.rs` (`skills.open`, `skills.trash` blocked in a preview), `apps/zgx/src/usage.rs` (`providers`), `apps/zgx/src/agents.rs` (turn and reset looks, `heard_sessions`, test), `apps/zgx/src/sessions.rs` (WatchSessions frames to `heard_sessions`), `apps/zgx/src/carried_settings.rs` (`disabledSkills`, test extended).
- `apps/zgx/ui/screens/skills/init.luau`, `store.luau` (new); `apps/zgx/ui/screens/shell/rail.luau` (the Skills entry), `screens/shell/page.luau` (the built-in route); `screens/chat/composer.luau` (headline, `want_agent` effect), `screens/chat/shared.luau` (`want_agent`), `screens/chat/invocations.luau` (`disabled`, the `$` filter, `path`); `screens/settings/usage.luau` (summary, providers, axis, chart title, refresh); `ds/effects.luau`, `ds/wallpaper.luau` (ASCII paper).
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json` (35 keys each, one reworded).
- Fixtures and tests: `ui/skills_fixture.luau` (new), `ui/tests/skills_page.test.luau` (new), `ui/chat_fixture.luau` (skill row `path`), `ui/usage_stub.luau` (`providers`), `ui/tests/chat_in_place.test.luau`, `chat_invocations.test.luau`, `usage.test.luau`.
- v2: `ui/templates/zeron-v2/screens/chat/composer.luau`, `ui/templates/zeron-v2/screens/shell/page.luau`.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (51 verdict cells under `## New chat page and whole pages`, and a one-line U27 part 4 note under each section left whole: Home cards, Home widgets, Agent updates, Onboarding, What's New, Docs, Playbooks), this report.

### v2 copies changed

Yes: `ui/templates/zeron-v2/screens/chat/composer.luau` (the headline and the `want_agent` effect, as the default's) and `ui/templates/zeron-v2/screens/shell/page.luau` (the Skills page on the built-in route). The Lead blesses; `zeron_v2_is_in_step_with_the_default` is red until then.

### Carried settings table

| gpui `ui-settings.json` key | zgx `ui.persist` key (module :: name) | Mapping |
|---|---|---|
| `disabledSkills` | `screens/chat/invocations.luau :: skills_disabled` | a list of SKILL.md paths → `{ [path] = true }` |

### Left behind

No Dev or engine started. `apps/zgx/target/debug/incremental` deleted (twice, the second after the disk filled); no `.rcgu.o` leftovers. Scratch files only in this session's scratchpad. The stale test binary named above is still in `target/debug/deps`.

## Part 5: Dialogs, toasts, links, updates and intros

Suite tag `u27g`. Base HEAD `f85f9dc`, tree clean at start. Scope: the SURFACE-CHECKLIST rows of `### Dialogs and confirm prompts`, `### Toasts and notices`, `### Popover mechanics`, `### Links`, `### App updates`, `### Sounds and haptics`, Settings `### Updates` (the rows part 1b left), and the intros (`### Onboarding`, `### What's New`); then the mount headroom task. Mock only: no Dev launched, nothing signed in, no network to Zeron's services or any update server (the update flow runs on `ui/settings_stub.luau`'s `about.check` / `about.apply`, nothing downloads or installs); the seven variables unset for every run. No `crates/**` change, no zgx core change, no rustfmt of `apps/zgx`, `CARGO_INCREMENTAL=0` never set.

Of the Usage A rows in scope, 2 were built (the transcript error chip's Copy, a link outside the chat's folder opening read only), 9 were stale cells (built by U17, U19, U24, U27b, U27 part 4 or the sidebar's earlier units; read and set from the code and tests), and 4 are left with a reason (no hand-off, no length-limited input that takes references, no Claude Code panel on the composer, no Cmd+I tray: each a recorded default or another region's feature). Of the B rows: the skill dialog and toasts are part 4's (set), the computer-use click sound waits for the computer-use host. Then the `-` and O rows that were cheap: the update prompt and its menu command, About & updates' Devices list, a toast's countdown waiting while the window is behind, the deep link notices and hold, Ctrl+N and Ctrl+P in the design system's menus; and three stale What's New Help rows. Every intro row left is Usage D or `-` (below).

### What was built

| Section | Row (usage) | What changed | Proven by | Layer |
|---|---|---|---|---|
| Toasts and notices | Notice chip Copy message (A) | `ds/transcript_rows.luau` `Error`: a 20 pt copy glyph at the header's end (gpui's `notice-copy`, pinned top right), copying the error's words whole. Labelled "Copy error" (new `ds.transcript_rows.error.copy`) so it isn't a second "Copy message" beside the message strip's; its tooltip is gpui's "Copy message". The composer's failure card already had its Copy (stale cell). | Luau transcript_kinds "an error is its chip…" (extended, falsified); "focus coming into a reply…" now steps past the errors' Copy error | Luau |
| Links | Agent markdown link outside the chat's folder opens read only (A) | gpui opens an absolute path no root owns read only through the linking chat (workspace_links.rs `Outside`, shell.rs `open_workspace_file_link`, `open_tool_file`). zgx now does the same: `screens/chat/session.luau` and `lane_tab.luau` (and its v2 copy) open an outside link in the chat's panel by its whole path; `row_props.file_link` counts it as a file link (so its glyph, a tool row's file name and a sole-file row follow, as gpui's); the link menu offers Open (read only) beside Copy path. The engine already reads an absolute path for a chat target as read only (`ReadWorkspaceFile`, `readOnlyReason: outsideWorkspace`, crates/engine workspace_files.rs): `screens/files/workspace.luau` keeps a whole path whole and marks the doc `outside`; `ds/file_viewer.luau` shows "Read-only: outside this chat's folder." (gpui's `outside_read_only_row`, new `ds.file_viewer.outside`) and its editor and task boxes take no edits for such a doc. An older engine that can't read it shows the viewer's error line. | Luau files_in_place "a file outside the chat's folder opens read only and says so; one inside doesn't" (new, falsified: editor not read only, typing marked Unsaved); transcript_kinds, chat_links, link_menus (U24's "outside isn't a link" cases turned to gpui's; falsified with the session's `not r.outside` back) | Luau |
| App updates, Dialogs | Check for Updates… and the update prompt (`-`, O) | New `screens/shell/update_prompt.luau` (gpui shell.rs `render_update_prompt`): a dialog that checks at once and then says what About & updates says, from the same `about` state and `describe` (so the two never disagree), live while open. Buttons as gpui's: Cancel while it checks; Later and the way on (Update, Restart to update, Try again after a failed download) when there's one; Hide while it downloads; Close and Try again when the check failed; OK otherwise (up to date, held). Escape and a click outside put it away. The command `shell.check_updates` "Check for Updates…" is a File menu item (screens/shell/keys.luau, Settings → Shortcuts lists it and can bind it): zgx-desktop's app menu takes no script items. It is declared at load in `screens/settings/init.luau` (zgx keeps only the commands a load declares: one declared in a later module or a build is dropped); the dialog's module loads the first time it's asked for, from a timer, and mounts in `screens/engine/update.luau`'s `Watch` (mounted once at the root, not a v2 copy). | Luau update_prompt.test.luau (3 tests: lazy load, check at once, Cancel; Later/Update, Hide, Restart, a failed download, held; a failed check, Try again, OK, Escape). Falsified: Update asking `about.check` instead of `about.apply` | Luau |
| Settings → Updates, App updates | Devices list (O, `-`) | About & updates gets gpui's Devices section (`render_update_devices`): this device first, "Updated above"; each other with its system, version, Online or Offline, and "Update on that device", "Up to date" or "Version unknown" against the newest release known (the feed's when one is available, else this Zeron's); Cloud's machines left out; "No paired devices." when none. `M.version_newer` ports crates/update `version_newer` (core numbers, then pre-release, a release above its pre-releases). Searchable ("devices"). | Luau settings_in_place "Updates lists each device's Zeron…" (new, falsified with the comparison turned round); `shell_fixture` gains `device_versions` | Luau |
| Toasts and notices | Countdown pauses while the window is inactive (`-`) | `ds/toast.luau`: a toast's timer is held while the pointer is over the stack or `ui.window.active` is false (gpui toast.rs). | Luau toasts "a toast's countdown waits while the window isn't the one in front…" (new, falsified) | Luau |
| Links, Toasts | Bad link, another workspace, unknown chat; held until known (`-`) | `src/links.rs`: a `zeron://` URL that isn't a Zeron link tells the scripts `notice = "bad"` with crates/notify's why ("missing workspace locator"); another workspace's link `notice = "other_workspace"`; a conversation link asks the engine for the open workspace again every 500 ms for up to 30 s instead of dropping it, and goes as `linked`. `screens/shell/route.luau` shows the notices as Info toasts (gpui's), and holds a linked chat until the chats are ready: there, it opens; not there, "The linked conversation was not found". A banner's chat opens as before. | Luau shell_relaunch "a chat's link opens its chat; one that isn't here, another workspace's, or not a Zeron link says so" (new, falsified); Rust `links::tests::banners_and_chat_links_open_where_zeron_s_do` (extended with `refused`) | Luau, Rust |
| Popover mechanics | Menu keys Ctrl+N, Ctrl+P (`-`) | `ds/dropdown.luau` and `ds/context_menu.luau` step with Ctrl+N and Ctrl+P as with the arrows (the palette already did). zgx core's `ui.menu` (a section's menu) keeps its own arrows. | Luau sidebar_shelves "a session's menu walks with Ctrl+N and Ctrl+P…" (new, falsified) | Luau |

Stale cells set from the code (no change): Dialogs: New section and Edit section (ds/sidebar's dialog), Agent profile editor and its Remove (U19), Add a theme and Review mapping (U27b), Model switch dialog (U18), Skill dialog (part 4), Waiting for you card (U17). Toasts: out of Cloud credits with Add credits, Engine not connected, pin errors and Pins are still syncing, the composer's failure card with its Copy, the transcript's error chip (U24), skill toasts (part 4, PARTIAL). Links: inline code naming a file (U24). What's New: the rail's Help menu, its Keyboard shortcuts and Star Zeron on GitHub rows.

Strings: 18 keys in each of `ui/locales/en.json` and `zh-Hans.json` (`ds.file_viewer.outside`, `ds.transcript_rows.error.copy`, `shell.update_prompt.{later,hide,ok}`, `shell.keys.title.shell_check_updates`, `shell.boundary.screen.update_prompt`, `shell.links.{bad,other_workspace,not_found}`, `settings.about.devices_section` and `settings.about.devices.*`), merged with a script that keeps the files' format and the `spend` line; the two `ds.*` keys regenerated into `ui/ds/locale_en.luau` with `tools/i18n.py`'s own `write_fallback` (only those two lines changed). `tools/i18n.py check`: no new problem (its 33 are all in `ui/demos/files_snapshot.luau`).

### Mount headroom

Measured as part 2b did: copies of `apps/zgx/ui` in the scratchpad (`git archive f85f9dc apps/zgx/ui` for the base, the working tree for the others), tests swapped for a probe that mounts `shell_fixture.luau` ten times, `ui.now()` at the fixture's first line and after `shell()` returns ("load", what `Limits::load` times), the release CLI with Luau asserts; "CPU/mount" is the process's user+sys over a 10-mount run, per run. The VM's load swung during the session (the same tree's median moved 370 to 424 between rounds), so each comparison below is from rounds run back to back, interleaved.

| Tree | Load, median (ms), per round | CPU/mount (ms) | Budget fails, isolated |
|---|---|---|---|
| `f85f9dc` (base) | 384, 370; later rounds 408, 397, 366 | 422 to 479 | 1/190 (a probe at 515 ms) |
| this part's rows, eager index (`work`) | 371 (beside base's 370), 390 and 390 (beside the lazy copies) | 424 to 481 | 0/110 |
| every component lazy (first try) | 352, 344, 360 | 417 to 432 | 0/70, but chat_parity red (below) |
| **final** (small components lazy, warm-up) | 384, 358, 355 (beside base's 408, 397, 366) | 438 to 471 | 0/80 |

So this part's rows add nothing measurable to the load (the update prompt, the Devices section and the link hold load later or are a few lines), and the lazy index takes about 25 ms (11 to 39 by round) off it: from about 82% of the 500 ms budget to about 77%. The many small modules, not the few big ones, were most of what part 2b's ~20 ms estimate stood for, so keeping the big ones eager costs little.

What I took: `ui/ds/init.luau` hands out its components lazily, with three guards the measurements forced.
- **Types.** The modules whose types the index exports (mark, surface, member_card, composer, model_picker, status, sidebar, card_wall, onboarding_frame) stay required at the top, so `export type` is unchanged; the return is cast to `typeof(all())`, where `all()` is the index exactly as it was written (its comments with it) and is never called. luau-lsp isn't on this machine (its download was refused here), so `zgx check ui` was not run: Mac list U27-M38.
- **The call budget.** zgx gives a handler or computed 50 ms (release CLI; 500 ms in a debug app), against 500 ms for the load. A first version that made every component lazy saved about 30 ms of load but made `chat_parity`'s three tests red alone: its first build loads the panel inside a computed (composer `bg` → `terminal_open` → `boundary.load` panel), and with FilesPane (21 ms) and InlineBlock (16 ms) now compiling in that call it went past 50 ms. So any module that costs more than about 5 ms to load stays eager: FilesPane, the InlineBlock family, Wallpaper (13 ms), with composer, sidebar and member_card, which were already. What is lazy now are the many small ones (each under 4 ms, inclusive of what it pulls in).
- **Warm-up.** Once the launch is drawn, a timer loads the lazy ones a few a turn (under 8 ms a turn), so a first use seldom compiles one inside its own call; loaded from a timer, a module's top-level states are the script's, not a build's. `material` stays eager (its top-level effects must be the script's, part 2b's finding); no lazy module has a top-level effect, computed or command (checked: `ui.layer_shader` is a plain handle, `LayerShaderUd(Arc<FillShader>)`).

What every screen sees is the same table, field for field (`ds.X` is the module or the field it was; an unknown name is nil as before; nothing iterates `ds`). `CPU/mount` is about the same: the work moved, it didn't go.

### Tests and falsification

New: Luau `ui/tests/update_prompt.test.luau` (3); one test each in `files_in_place`, `settings_in_place`, `toasts`, `shell_relaunch`, `sidebar_shelves`; extended `transcript_kinds` (error chip copy; four U24 cases turned to gpui's outside behaviour), `chat_links`, `link_menus`. Rust: `links::tests::banners_and_chat_links_open_where_zeron_s_do` extended. Fixtures: `ui/files_stub.luau` reads a whole path as the engine does for a chat (read only) and `test_files_show_outside` shows one; `ui/shell_fixture.luau` gains `device_versions`.

Falsified, each restored and green again:
- **Error chip copy.** The copy writes "": transcript_kinds fails at line 366 (`expected "" to contain "Codex exited with status 101"`).
- **Outside file read only.** The editor's `readonly` without `outside`: files_in_place fails at line 190 (typing marks Unsaved). The session's open with `not r.outside` back: transcript_kinds fails at line 42.
- **Update prompt's way on.** Update runs `about.check`: update_prompt fails at line 85 (`expected 0 to be 1`, no `about.apply`).
- **Devices against the newest.** `version_newer(version, newest)`: settings_in_place fails at line 551.
- **Toast held behind.** `held()` without the window: toasts fails at line 95 (the toast gone after 4.5 s behind).
- **Unknown linked chat.** The hold opening whatever came: shell_relaunch fails at line 164 (`/session/gone`).
- **Ctrl+N in a context menu.** Arrow only: sidebar_shelves fails at line 405.
- **Lazy index, call budget.** Every component lazy: chat_parity's three tests red alone (time budget in a computed); the final form green.

### Suite comparison

`/tmp/cloud/full.sh u27g` could not run as written: its host half (`cargo test --no-fail-fast --tests`) relinks the app binary, `target/debug/zeron-zgx`, which the integration tests need, and the volume has no room for it. I did the stepped build: step 2 (`cargo test --no-run --bin zeron-zgx`) took the free space to 426 MB at its peak (back to 1.1 GB after step 3); step 4 (`cargo test --no-run --tests`) filled the volume (0 MB) while linking the app binary and failed ("could not compile"); I deleted its 604 MB temporary link file, `target/debug/incremental` and the `.rcgu.o` leftovers (1.1 GB free again) and stopped building, as the brief says. The old app binary can't free its room: it is hard-linked from `/tmp/zgx-cli-helper-*` (forbidden to touch). So I ran its two halves apart, on the final tree, and `compare.sh` on them (`/tmp/cloud/u27g-ui.log`, `u27g-hostbin.log`, `u27g-compare.txt`):

```
UI: 1377 passed, 15 failed
UI new reds:
  flake (time budget, passed alone): the first press lands on the chat before, … (ui/tests/session_switcher.test.luau)
  flake (time budget, passed alone): the panel's seam double-clicked goes back to the columns split equally (ui/tests/session_tabs.test.luau)
  flake (time budget, passed alone): the sidebar's menu still takes a click with the tabs along the top bar (ui/tests/session_tabs.test.luau)
  flake (time budget, passed alone): your name saves in place, the field and the page staying the same nodes (ui/tests/settings_in_place.test.luau)
UI fixed: the five appearance_frame baseline reds (they pass on some runs, as in u27b to u27f)
Host (the bin's unit tests only): 599 passed 7 failed
Host new reds:
  RED: plugins::official::tests::zeron_v2_is_in_step_with_the_default   (expected: the v2 copy changed, Lead blesses)
```

- **UI: no new red.** The 11 other reds are the Linux baseline's. Time-budget lines: 8 (4 mounts of `shell_fixture.luau`, all at its load, each test green alone), against u27f's 26 (the brief's count) and u27e's 0.
- **Host: the bin's 606 unit tests ran** (599 passed; the 6 baseline reds and the expected v2 red), `links::tests` among them. **Not run: the 16 integration test files under `apps/zgx/tests/`** (they need the app binary relinked; none of their sources changed). Lead: on a volume with about 1.5 GB free, `cargo test --no-run --tests` then the full host run.
- An earlier full UI run of this part (every component lazy) had 1378 passed, 14 failed, with chat_parity's three tests red alone: the call budget, fixed as above.

### Rows left, with reasons

Usage A:
- Dialogs, Claude Code settings popover: the composer region's; zgx has no Claude Code settings panel on the composer (Composer > Claude cards); the agent's settings are a dialog on Settings > Providers.
- Dialogs, Needs you and running tray card: U26's recorded default, no Cmd+I tray (the Inbox page).
- Toasts, handoff failed: zgx has no hand-off (Chat header > Hand off, O): nothing to fail.
- Toasts, "No room for that reference here": no zgx input that takes a reference has a length limit (the composer has none; task inputs take no `@ $ /`, U26's default).
- Toasts, Notice chip action "Log in": PARTIAL as U24 left it (on the header, opens Settings > Providers; U24's default).
- Links, outside-root link: PARTIAL for the rest of gpui's roots: a parent chat's checkout and the project roots aren't tried, so such a path opens read only where gpui opens it editable in its owner's checkout. Needs the chat's parent and this device's project roots in `FileLinks.resolve` and a panel that opens a file in another chat's context.

Usage B:
- Sounds, computer-use click "Tink": no computer-use host in zgx (U25: click sounds stored, inert until it lands).
- Toasts, skill installed and playbook error: no install flow and no Playbooks (part 4).

`-`, O, C, D:
- App updates, the chrome button and its four glyphs: the beta build's own updater is off (src/about.rs `Desktop::start` returns none under `beta`, since the fork's feed carries the gpui app), so a chrome button for it would never show; the rail's Update entry stays the engine's. Advisory labels: the same.
- App updates, Update dialog's blocker with Open download page, Managed and source build: a blocked or unmanaged install shows the engine's updater (About & updates' development-build words), not gpui's three lines.
- Check for Updates… in the app menu: it's in File; the app menu takes no script items (ReinaMacCredy/zgx `crates/zgx-desktop` app_menu.rs: a command naming the application menu). Not made: optional, not needed for the row's function.
- Settings → Updates, Automatic updates: `automatic: false` on purpose (U27b), Reina's call (U27-M14). Update everything, Agent CLIs list and Update all, the Update all dialog, Prepare Restart: they restart devices and the app (UpdateHarnesses, PrepareRestart), not opened in ENGINE_METHODS; agent updates stay on Providers' cards (one door); no mock can stand in for a real restart.
- Toasts, the collapsed stack, the fan on hover, swipe to dismiss: a redesign of the stack's shape (zgx keeps a list with a hover ×), to judge beside gpui on the Mac.
- Popover, `ui.menu`'s Ctrl+N and Ctrl+P (a section's menu), Cmd+Enter and Backspace in menus: zgx core's menu keys (ReinaMacCredy/zgx `crates/zgx-script`).
- Links, `zeron-task:` links (C): no task mentions in replies yet.
- Sounds, connectivity lost and its banner (`-`): not reached. Voice chimes: U28.
- Intros: Onboarding's rows left are `-` (sync handover steps need a real account; step pills and "Step N of 3" are zgx's longer setup's dots) or D (How Tasks and plans work, in Docs: no Docs route). What's New: all D (gpui's release data, pictures and 38 live visuals are its own), save the three Help rows, which were stale.

### Defaults Reina should see at acceptance

- A link to a file outside the chat's folder (markdown, a tool row's name, a code span the host linked) now opens in the chat's panel by its whole path, read only, with "Read-only: outside this chat's folder."; it gets the trailing file glyph like any file link. This reverses U24's "outside isn't a link" (gpui's behaviour). A path in a parent chat's checkout also opens read only (gpui: editable in the parent's).
- The transcript error chip's copy button is labelled "Copy error" for screen readers and keys (the message strip already has a "Copy message"); its tooltip is gpui's "Copy message".
- Check for Updates… is in the File menu (with Settings), not the app menu; no default key; Settings → Shortcuts can give it one. Its dialog uses About & updates' words (gpui's dialog has its own, shorter ones) and calls Download "Update" as About does.
- About & updates lists your devices' Zeron versions under Devices (gpui's Updates page does).
- A toast's countdown waits while another window is in front (gpui's).
- A `zeron://` link that can't be opened, or belongs to another workspace, or names a chat that isn't here, says so in a toast; a chat's link arriving before the engine says which workspace is open waits up to 30 s for it.
- Ctrl+N and Ctrl+P walk the design system's menus (dropdowns, context menus) as the arrows do.
- The design system's index hands out its small components as they're first taken, and warms the rest from a timer after the launch is drawn.

### Mac proof list

- **U27-M31: Check for Updates… in the menu.** Dev 60 (`zeron app launch --zgx --mock --n 60`): File > Check for Updates… is there (under Settings); choose it: the dialog opens in Checking for updates…, Cancel puts it away. Give it a key in Settings → Shortcuts and press it. Compare with gpui Dev 72's Zeron > Check for Updates… and name the menu difference.
- **U27-M32: the update prompt, look and flow.** Dev 60 and gpui Dev 72, both themes, 1200 x 900: the prompt in each state (seed `about` with the Dev's stub or a dev feed only; never a real download in a Dev): Checking, Couldn't check (network off), up to date, available. Shot `shots/u27g-update-{state}-{zgx,gpui}-{dark,light}.png`; compare the card width, the title and body sizes, the buttons' order and tones. Then on a Beta build only if Reina wants it: the live flow (available → Update → Hide → ready → Restart to update) against a scratch release, never the shipping app.
- **U27-M33: Devices under About & updates.** Dev 60 signed in on an account with two or more devices (Reina's own, read only), Settings > About & updates > Devices beside gpui's Settings > Updates > Devices: rows, the status words and their colours (Up to date in the success ink), Cloud's left out. Shot both, both themes.
- **U27-M34: the error chip's copy.** Dev 60 with a mock chat whose turn fails (mock recipe's error), the chip beside gpui's: the 20 pt glyph at the header's end, its hover wash, the tooltip "Copy message"; press it and paste. Shot both, both themes.
- **U27-M35: deep links.** Dev 60 just launched: `open "zeron://open/chat/<a real chat id>?workspace=<this workspace's locator>"` as the window comes up: the chat opens once the chats are there; the same id with another workspace: the toast; a made-up id: "The linked conversation was not found"; `open "zeron://open/chat/x"`: "That link can't be opened · missing workspace locator". Compare gpui's toasts (Info).
- **U27-M36: a file outside the folder.** Dev 60, a mock chat whose reply links `/etc/hosts` (and a tool row naming it): click it: the panel shows it with "Read-only: outside this chat's folder.", typing does nothing, Cmd+S says nothing to save. Shot beside gpui's read-only row.
- **U27-M37: toasts behind another window.** Dev 60: copy a session's link (a toast), switch to another app for 6 s, come back: the toast is still there and goes 4 s later; compare gpui.
- **U27-M38: types and cold opens with the lazy index.** On the Mac with luau-lsp: `cd apps/zgx && zgx check ui`: no new error against `f85f9dc` (ds/init's `typeof(all())`). Then Dev 60 (a release build, 50 ms calls) cold: open the panel (⌘R), a diff with review comments, Settings > each page, a Skills dialog, the model picker, within the first seconds after launch: no "script exceeded its time budget" in the Dev's log; `zeron app frames` over 10 s idle after launch: 0 (the warm-up draws nothing).

### Files touched

- `apps/zgx/src/links.rs` (notices, the wait for the workspace, `linked`, test).
- `apps/zgx/ui/ds/init.luau` (lazy index with warm-up), `ds/transcript_rows.luau` (Copy error), `ds/file_viewer.luau` (`outside`, its line, per-doc read only), `ds/toast.luau` (held behind), `ds/dropdown.luau`, `ds/context_menu.luau` (Ctrl+N, Ctrl+P), `ds/locale_en.luau` (two generated lines).
- `apps/zgx/ui/screens/shell/update_prompt.luau` (new), `screens/engine/update.luau` (the prompt's mount), `screens/settings/init.luau` (the command), `screens/shell/keys.luau` (its line), `screens/settings/about.luau` (Devices, `version_newer`), `screens/shell/route.luau` (link notices and hold), `screens/chat/session.luau`, `lane_tab.luau`, `row_props.luau`, `link_menu.luau`, `screens/files/workspace.luau` (outside files).
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json` (18 keys each).
- Fixtures and tests: `ui/files_stub.luau`, `ui/shell_fixture.luau`; `ui/tests/update_prompt.test.luau` (new), `files_in_place`, `settings_in_place`, `toasts`, `shell_relaunch`, `sidebar_shelves`, `transcript_kinds`, `chat_links`, `link_menus`.
- v2: `ui/templates/zeron-v2/screens/chat/lane_tab.luau`.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (58 cells: App updates, Sounds and haptics, Settings > Updates, Dialogs, Toasts, Popover mechanics, Links, What's New's Help rows, App menus' Check for Updates), this report.

### v2 copies changed

Yes: `ui/templates/zeron-v2/screens/chat/lane_tab.luau` (an outside link opens read only, as the default's). The Lead blesses; `plugins::official::tests::zeron_v2_is_in_step_with_the_default` is red until then (it was red in this run, as expected).

### Carried settings table

None new: the new state is the window's (a toast's timer, a link held) or the engine's (devices, versions); "Check for Updates…" has no default key, and a key given to it is Settings → Shortcuts' existing `shell_keymap`.

### Left behind

No Dev or engine started. `apps/zgx/target/debug/incremental` and `.rcgu.o` leftovers deleted. The test binary `target/debug/deps/zeron_zgx-c4b9496a010cc8e3` is current (built from this tree). The app binary `target/debug/zeron-zgx` is not (11:01, before `src/links.rs` changed): see the suite section. Scratch copies only in this session's scratchpad (`mount/`), deleted at the end.
