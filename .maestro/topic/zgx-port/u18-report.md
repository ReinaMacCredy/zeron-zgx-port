# U18 report: 2d model picker and the locked effort slider

Cloud resume, 2026-11-07, Linux. Working tree only, nothing committed. No real model turn was run: every run was the mock harness on the Lead's engmini engine. No Haiku or Luna either.

Proof layers:
- Luau test.
- Rust test.
- A Linux mock Dev under Xvfb with software rendering. Its numbers are Linux's and never stand in for the Mac's.

Colours, pixels, macOS popups, feel and keystroke timing are in the `## Mac proof list`.

## Suites against the Linux baseline

Both suites were run alone with `/tmp/cloud/full.sh u18final2`, after the last edit.

- **UI `zgx test ui`: 1142 passed, 10 failed. No new red.**
  - All 10 are on the Linux baseline list.
  - Six baseline reds passed this run: the five `appearance_frame` tests and `a model's name rolls into place…`. They are Linux-flaky; U18-M9.
  - Baseline: 1124 passed, 16 failed. This unit adds 12 tests (1152 against 1140).
- **Host `cargo test --no-fail-fast --tests`: 589 passed, 13 failed.**
  - The one new red is `plugins::official::tests::zeron_v2_is_in_step_with_the_default`. It is expected until the Lead blesses the v2 copies: `ds/tokens.luau`, `screens/chat/composer.luau`, `screens/chat/lane_tab.luau`.
  - The other 12 are the baseline list.
- **The run before** (`u18final`) had two more host reds. Both are fixed and rerun:
  - `i18n_tests::translations_name_the_arguments_english_does`: the zh string lacked `{n}`.
  - `focus_tests::escape_gives_focus_back_without_a_ring`: it expected the model picker to give the keys back to its chip. The brief and gpui say the draft.
- **Earlier full UI run** (`run1`): reds from load only (time budget while other tests ran beside it). Each passed alone.

## What changed, per feature, and how it was proven

The Lead applied the Paused section's scratch work in place. This session finished it, then did the rest of the brief's "Cloud resume" list.

### The ten failures the paused run left

| Failure | Cause | Fix | Now |
|---|---|---|---|
| `chat_actions:145`, a pick with history | The row is `GPT-5.5`, and after No the picker was closed | The test picks `GPT-5.5`; No now brings the picker back (next section) | passes |
| `chat_in_place:267`, no agents | Same label | The test presses the panel title and finds `GPT-5.5` | passes |
| `composer_place:185`, empty trail | Already fixed by the `ui.show` wrap | none | passes |
| `model_picker_in_place:180`, Devin 304x367 | Already fixed by `test_picker_committed` | none | passes |
| `model_picker_motion` x2, `role:dialog matches 2` | A chip tooltip is a dialog too, and it opens when 30 frames run long under load | The tests read the panel by `.dropdown-panel`; `listed` skips a Tooltip | pass alone and in the suite |
| `model_picker_keys:38` | Opus keeps the chat's Medium | Expectations follow Medium: ← Low, End High, Home Low, → Medium | passes |
| `model_picker_keys:67` | Locator | `textbox "Search"` | passes |
| `model_picker_keys`, ⌘ keys | Key names | Already `cmd+shift+f`, `cmd+3` | passes |
| `model_picker_keys:146`, ranking | "an" is in no fixture name | Query "o": the Opuses by prefix, Sonnet within, Mini by description, no GPT | passes |

The full host run also found `focus_tests::escape_gives_focus_back_without_a_ring` expecting the model picker to give the keys back to its chip, with options showing as it opens.
- The brief's habit and gpui both say the draft takes the keys.
- `src/focus_tests.rs` now opens it on `#model-picker-title` and expects `textbox "Message"` focused.

### Switch dialog: No goes back, Yes gives the keys back

- `screens/chat/model_switch.luau` `use` takes a `back()` callback.
  - No (2, or Escape through ds.Dialog's own close) calls it, and the picker opens again. This matches gpui, whose card stays under its dialog (`cancel_model_switch`).
  - Yes marks itself answered, so it doesn't call it.
  - Why: zgx's picker is a popup window, and it closes as the modal opens. gpui draws the card and the dialog in one window.
- Yes also hands the keys back to the draft 350 ms later.
  - The wait outlasts ds/dialog's leaving and its modal's teardown. Without it, the teardown gives the keys to the chip.
  - On the Linux Dev, before the fix: `button "Model" focused`. After: `textbox "Message" focused`.
  - 140 ms lost to the teardown on the Dev, so the 350 is a measured guess. It is named for Reina's hand (U18-M7).
- Wired in two places:
  - The chat page: `shared.open_model`, `shared.focus`.
  - Each side chat or pane: `chat_lane_model_open_{chat}` passed as `open_model`, and the lane's own field.
- Proven by the Luau test `a pick on a chat with history asks first; yes lands it with its divider`: No brings back `#model-picker-title`, Yes closes it, and the draft is focused after.
- Proven on the Linux Dev, keys only, on a mock chat:
  - ↓ goes to the list; "fab" filters it to Fable 5; Enter brings up the dialog.
  - 2: the picker is back, with the keys on its list.
  - Enter or 1: the chip reads Fable 5, and the transcript reads "Model changed from Mock 1 to Fable 5."
- Falsified: with no `back`, the test fails at :145; with no focus bump, it fails at :162.

### `M.picks` gone, and the v2 copies

- `shared.luau` no longer has `M.picks`: nothing reads it now. The v2 lane tab's `picks()` was a local function, never `M.picks`.
- The v2 copies got the same change by applying the default's own diffs, plus a hand-made close of the composer column. Each copy's added and removed lines equal the default's, line for line.
  - `templates/zeron-v2/screens/chat/composer.luau`
  - `templates/zeron-v2/screens/chat/lane_tab.luau`
  - `templates/zeron-v2/ds/tokens.luau` (done before this session)
- v2 overlaid on a scratch copy of the UI:
  - The `model`, `picker`, `side chat` and `switch` filters pass, except the baseline red `a model's name rolls…` and two v3-only tests.
  - The `composer` filter fails 5 v3-shell tests: pane_floor, session_tabs x3, shell_keyboard. The same overlay of HEAD fails the same 5, so none comes from U18.
- `zeron_v2_is_in_step_with_the_default` fails until blessed, as expected. The Lead runs `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last.

### `compactModelPicker` carried

- `src/carried_settings.rs` carries gpui's `compactModelPicker` into `ds%2Fmodel_picker.luau%3A%3Amodel_picker_compact.json`, only when this app has no value yet.
- Proven by the Rust test `the_sidebar_comes_across_as_it_was`, extended with it. Falsified: without the push, it fails at :232.

| gpui `ui-settings.json` | zgx store |
|---|---|
| `compactModelPicker` (bool, default true) | `ds%2Fmodel_picker.luau%3A%3Amodel_picker_compact.json` |

Stars are not carried: gpui keeps them in `composer-defaults`, in its data folder. This is unchanged from the paused decision.

### New-model notice

- Host (`src/chat.rs`):
  - `Chats::announce` keeps what a listing names new for the first time. That is the engine's `announceIds`, which the engine hands out once across every window.
  - It words each as gpui does: the agent's name and the models' labels. Each is numbered; the last 8 are kept.
  - It is published as `catalog.announced`. The mock seed takes `announceIds` by agent.
- UI (`screens/chat/model_switch.luau`, at module level):
  - Posts gpui's banner through `ui.notify`. Title "New model available" or "New models available"; body "{agent} · {names}".
  - Posts only while desktop notifications are on, read through the existing `notifications.get`, as gpui gates it.
  - Posts once per window. A window that first looks with announcements already standing posts none: they were another window's.
  - gpui posts a system notification here (`shell.rs` `crate::notify::post`), not a toast, so this does the same.
- Proven by:
  - The Rust test `the_picker_has_a_tab_per_agent_and_hears_what_is_new`. Falsified: without the empty-list guard, a listing that names nothing adds one, and the test fails.
  - The Luau test `a model new to the engine is told once, in Zeron's words; one already standing isn't`. Falsified: posting from a window that hasn't looked yet fails at :180.
  - The Linux Dev, with the mock seed: `chat_models_announced` reads `Codex · GPT-6 Sol`, "New model available".
- The banner itself is U18-M5.

### Option rows open on hover

- `ds/model_picker.luau` `option_row`, following gpui's `HoverIntent`:
  - A hover opens the option's choices at once when none is open.
  - With another open, it opens only once the pointer has stayed 300 ms, gpui's grace. This stands in for gpui's pointer-triangle corridor: zgx gives no pointer position for it.
  - A press on a row opened by hover keeps it open.
- Proven by the Luau test `an option's choices open on hover, and a press keeps them`. Falsified: with the hover ignored, it fails at :126.
- Not provable here: in the test harness and on the Linux Dev, an open submenu layer takes the pointer, so a hover on a second row reaches nothing. The crossing grace is U18-M3.
- Named difference: a hover-opened list takes the keys, as a pressed one does.

### Catalog states, rows and hints: tests for what the scratch tree built

`picker_fixture.luau` gains an opt-in `test_picker_more`: a NEW model, a same-named row with a description, an agent still loading, a failed agent, and `on_retry`.

- New test `a new model wears NEW; a listing agent holds its rows, a failed one says why and retries`. Falsified: with the loading state ignored, it fails.
- New test `a new chat's full list opens on its stars with ⌘ hints; same-named rows say which`. Falsified: with the description always shown, it fails.
- `the model picker opens on its panel, the list a press away` now also checks two things: the draft is focused after close, and a press outside closes the picker. Falsified: without the focus return, it fails at :643.

### Lint and locales

- `ds/effort_slider.luau`'s shadows in the level's colour (the halo and the keyboard ring) are now `ui.raw`, with the reason: no token holds a level's colour. The design-lint warning at :633 is gone. No other new lint in the owned files against the baseline log.
- New key `chat.composer.new_models.title` in `en.json` and `zh-Hans.json`. The zh string names `{n}`, as `translations_name_the_arguments_english_does` asks. `spend` is left as it was in both files.

## Linux mock Dev (Xvfb, software rendering, debug build with Luau asserts)

The mock chat follows DRIVE.md's recipe: local checkout, mock harness only. The catalog is `u18-wip/catalog-announce.json`: the 203-model seed plus `announceIds`.

| What | Linux | Brief's bar |
|---|---|---|
| Closed, field unfocused, 10 s | 0 frames | 0 |
| Open at rest, panel, 10 s | 115 frames (11.6 fps), all "5 unnamed" writes; work p50/p95/max 2.30/3.45/5.72 ms | The locked slider rule: 12 fps while the card is open |
| After Escape, draft focused, first 10 s | 16 frames, every 400 or 800 ms, then 0 over the next 10 s | The caret's blink, not the picker |
| After close, field unfocused, 10 s | 0 frames | 0, no watch left |
| Open the panel | 13 frames; first 13.4 ms; script 2.6 ms | Mac U18-M6 |
| Open the list, 205 rows | 16 frames; first 70.7 ms; script 56.7 ms | Mac U18-M6. Every row is built: no virtualization |
| Filter per keystroke "g", "p", "t" (205 rows, then 61, then 21) | Frame 14.2, 8.8, 4.3 ms; script 9.7, 3.4, 0.6 ms | Mac U18-M6 |
| Composer box as the chip changes from Mock 1 to Fable 5 | 344,725 598x81 both times; the chip goes from 124 to 127 wide | The composer does not jump |
| Press outside | The popup closed | It closes |
| Picker open, press the sidebar's Search | The palette's search is focused, not the draft | A press on another field keeps its focus |

## Decisions and differences named

- The picker closes while the switch dialog asks, and No reopens it. gpui keeps its card under the dialog.
- After Yes, focus waits 350 ms.
- A hover-opened option list takes the keys.
- Page swap: the content fades in over 200 ms where gpui resizes with its RESIZE animation (paused decision).
- Light theme slider tint .3 and ring .45, deeper than the locked .14 and .3, for contrast (paused decision; U18-M4 checks it).
- Picks land on the chat at once; a chat with history asks first. The pick held in the draft until a send is gone everywhere: the chat page, a side chat, a pane, v2.
- Too many doors:
  - Fast: the bolt and `f`, both gpui's.
  - Layout toggle: the panel's button. gpui also has a row in Settings → Shortcuts; zgx has no such row, so one door is kept.
  - New-model notice: the banner alone, no toast.
- What an older host sees: no new host action or stream, so no `no host action named …`.
  - `catalog.tabs` and `catalog.announced` read as absent: `c.tabs or c.harnesses`, `announced or {}`.
  - `configure`'s `note` is ignored.
  - `notifications.get` is an existing action.

## Rows left, with reasons

- **Provider instances** (instance tabs, failed instance rows, the instance accent dot): MISSING. It needs:
  - `ListProviderInstances`, then `ListModels` per instance with `instanceId`.
  - A model value that names its instance, carried through `merged_config`, the send, and `sessions.rs`'s model value.
  - The picker's tabs keyed apart from `harness`.

  The engmini engine has no instance to answer, and a mock seed would prove only the UI half. Planned, not started; usage O.
- **Hover config card** on the full layout (Fusion), with its Effort relabel and two-choice switches: left, usage C. The default compact layout puts Lead first in its panel, as gpui's compact path does.
- **Previous-harness mark stack**: left. It is drawn in `ds/sidebar.luau` (excluded) and needs `previousHarnesses` from `src/sessions.rs`.
- **Starred row's provider subline** (full layout): PARTIAL.
- **Not U18's**: profile rows and the profile tab are U19; there are no Tasks or Supervisor places in this port; the title-mode and commit-message pickers are in the settings region.
- **Other pickers**, verified one by one in the checklist:
  - Access note, project tooltip, session footer, terminal toggle: HAVE (U15, U16).
  - Branch list: PARTIAL; "No project selected" was not found.
  - Session branch chip: PARTIAL; it moves the chat to a worktree, never switches a branch in place.
  - Copy chip: U20.
- **Checklist region totals**: the totals at the top of the checklist were not recounted.

## Files touched

- Host:
  - `apps/zgx/src/chat.rs`: `announce`, `catalog.announced`, the mock's `announceIds`, and the test `the_picker_has_a_tab_per_agent_and_hears_what_is_new`. This is on top of the scratch host change committed at 627d3da.
  - `apps/zgx/src/carried_settings.rs`.
  - `apps/zgx/src/focus_tests.rs`.
- UI, from the scratch tree, finished here:
  - `ds/model_picker.luau`, `ds/effort_slider.luau`, `ds/dropdown.luau`, `ds/composer.luau`, `ds/tokens.luau`, `ds/themes/zeron-light.json`, `ds/locale_en.luau`.
  - `screens/chat/composer.luau`, `lane_tab.luau`, `shared.luau`, and the new `model_switch.luau`.
  - `locales/en.json`, `zh-Hans.json`.
- Fixtures: `picker_fixture.luau`, `lanes_fixture.luau`, `chat_fixture.luau` (`catalog_announces`).
- Tests: `chat_actions`, `chat_in_place`, `lanes_in_place`, `session_tabs`, `model_picker_in_place`, `model_picker_motion`, and the new `model_picker_keys`.
- v2 copies changed:
  - `ui/templates/zeron-v2/screens/chat/composer.luau`
  - `ui/templates/zeron-v2/screens/chat/lane_tab.luau`
  - `ui/templates/zeron-v2/ds/tokens.luau`
- Outside the owned list:
  - `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`: verdict cells of the four sections.
  - `u18-wip/catalog-announce.json`: the seed for the Mac.

## After review

Answers to `u18-review.md`, on the working tree over b67bf28. Each fix has a test that was run red before the fix and green after it. Suites: see the end of this section.

| # | Severity | Verdict | Test (red, then green) |
|---|---|---|---|
| 1 | CRITICAL | Fixed | `Escape on the switch dialog says no: nothing lands, the picker is back` (chat_actions) |
| 2 | HIGH | Fixed | `Enter on the switch dialog answers for the option focused: Tab to No, Enter, nothing lands` (chat_actions) |
| 3 | HIGH | Fixed | `a session with no model on an agent not listed yet shows no other chat's model, and its send moves no agent` (chat_actions) |
| 4 | MEDIUM | Fixed | `a chat's model and level, only seen, are not what the next new chat opens on; a new chat's pick is` (model_picker_keys) |
| 5 | MEDIUM | Fixed | `a press outside the open model picker leaves the keys where it landed; Escape gives them to the draft` (composer_in_place) |
| 6 | LOW-MEDIUM | Fixed | `a chat holding only a handoff, or whose transcript hasn't come, has history: a pick asks` (chat_actions); Rust `chat::tests::a_system_entry_reaches_the_transcript_as_a_typed_line`, extended |
| 7 | LOW | Fixed | `a pick on a chat with history asks first; yes lands it with its divider`, extended |
| 8 | LOW | Kept as gpui, named | none |
| 9 | INFO | Checked, nothing to change | none |

Why, one line each:

1. **Escape hang.** `model_switch.luau` `M.use` now calls `back` through `ui.after(0, ...)`, outside `ui.modal`'s own close. It is done once there, so it covers both the chat page (`composer.luau`) and the lane or pane (`lane_tab.luau`).
   - Before the fix, the test never returned: the runner was killed at 60 s.
   - The backdrop goes through the same `on_close`, so the same deferral covers it.
2. **Tab to No, then Enter.** Each option button now answers Enter for itself (`own_keys`), so No says no. The column keeps "1 or Enter is yes" when no option has focus.
   - gpui's keys are `"1" | "enter"` yes and `"2" | "escape"` no (`crates/ui/src/pickers.rs:5372-5373`). Its rows take no Tab focus, so Enter cannot land on No there.
   - Before the fix the test read `sonnet`, a switch.
3. **Model-null chat on an unlisted agent.** `screens/chat/composer.luau`:
   - When `resolve_model` finds nothing, the chip's model and level are set to nil. Before, they kept the last chat's (`opus`).
   - At send, `req.model`, `req.effort` and `req.harness` are filled only from a model whose `harness` is the chat's own.
   - A chat whose agent is listed still shows that agent's first model, as gpui's `default_model` does. The existing test `opening a session never hands it the new chat's model` stays green.
   - `lane_tab.luau` holds its state per chat, so it never had the previous chat's value: unchanged.
4. **Last used, learnt from viewing.** `ds/model_picker.luau`: the effect that wrote `model_last_used` and `model_last_effort` on every change is gone. A new `remember(level)` writes them only when the picker is not `committed()`:
   - the model from `on_choose` (a list pick, ⌘N included), as gpui's `remember_model` (`pickers.rs:3715-3733`);
   - the level from `set_level` (the slider, its keys), as gpui's `remember_reasoning` (`pickers.rs:3847-3862`).
   - Tab to an agent (`go_to_agent`) reads the memory and writes none, as gpui's harness switch writes none.
   - Before the fix the test read `minimal`, from a chat only looked at.
5. **Focus after a press outside.** `ds/dropdown.luau` has a new optional `outside` state: true when the panel closed from outside it, false when it closed by its own hand.
   - Its own hand is its keys (Escape included), a pick, its trigger, `close_with`, or Tab.
   - "Its trigger gone" counts as outside: Settings standing over the page keep their focus.
   - `ds/model_picker.luau` passes it through. `ds/composer.luau` gives the keys back to the draft only when the close was not from outside, as gpui's `dismiss` keeps focus at the clicked destination (`pickers.rs:2678`).
   - Fixture: `composer_fixture.luau` gains a second field, `#elsewhere`. Before the fix, `#elsewhere` lost focus to the draft.
6. **History, as gpui's `chat_has_history`** (`pickers.rs:3783-3794`). `M.has_history` takes `loaded`, and counts more rows:
   - A transcript not come yet counts as history, as gpui's `!transcript_replayed`. The chat page passes `open() ~= nil`; a lane passes `session.state == "ready"`.
   - A `system` row with `line == "handoff"` counts.
   - A `switch` row whose entry carries a handoff part counts. The host now marks it: `apps/zgx/src/chat.rs`, the switch row's new `handoff` field. The Rust test was extended and failed before the field existed.
   - Fixture commands `handed_over` (s5, a handoff row; s6, a handed-over seam) and `transcript_coming`. Each of the three branches was falsified on its own and seen red.
   - Pending echoes need nothing new: zgx pushes the prompt as a `user` row at send, which already counts.
7. **Provider-switch wording.** The provider branch now passes the agent's name for `provider_yes_detail`, `provider_no` and `no_detail`, as gpui's `pick_foreign_model` does: `pending.from` is the provider label (`pickers.rs:3759-3762`, then `crates/proto/src/model_switch.rs:82-100`).
   - On the fixture it reads "No, keep Claude", "Keep Claude for this chat." and "A divider marks where Claude stopped."
   - No locale string changed.
8. **English divider notes.** Kept as gpui's behaviour. The `note` and `note_hint` in `model_switch.luau` are gpui's `zeron_proto::model_switch` words (`crates/proto/src/model_switch.rs:68-100`).
   - They are written into the synced doc, and gpui writes them in English too.
   - They are the only user-visible strings in the file outside `locale`, on purpose, not a missed key.
9. **Info.**
   - New-model banner: gpui also posts only under its master notification switch (`crates/ui/src/shell.rs:4823-4830`, `notifications_enabled`), as an OS notification through `notify::post`. zgx's `v.desktop ~= false` is the same rule. Two windows posting together is on the Mac list (U18-M5).
   - The light slider tint is a paused decision already on U18-M4.

### Live mock Dev (Linux, Xvfb, software rendering, debug)

- Host rebuilt with `cargo build`, then the Dev launched with `/opt/engmini/launch.sh`.
- The steps: chat "hello mock" with its reply; Model; full layout; Fable 5; "Switch model?"; Escape.
- The app kept answering `zgx inspect` at once (4 ms). The dialog went hidden, and the picker came back in its popup with Search focused and "Keep Mock 1" (nothing landed).
- RSS: 398 MB before, 394, 449, then 400 MB about 10 s later. No growth. Before the fix it reached 11 to 12 GB.
- Escape on the picker then closed it. Over 10 s idle with the draft focused: 15 frames at about 800 ms, the caret's blink.
- The Dev was quit: app and engine stopped.

### Files changed after review

- Host: `apps/zgx/src/chat.rs`, the switch row's `handoff` field and its test.
- UI:
  - `ds/dropdown.luau`, `ds/model_picker.luau`, `ds/composer.luau`
  - `screens/chat/model_switch.luau`, `composer.luau`, `lane_tab.luau`
- Fixtures: `chat_fixture.luau` (`handed_over`, `transcript_coming`), `composer_fixture.luau` (`#elsewhere`).
- Tests: `tests/chat_actions.test.luau` (five new, one extended), `tests/model_picker_keys.test.luau` (one new), `tests/composer_in_place.test.luau` (one new).
- v2 copies changed, for the Lead to bless:
  - `ui/templates/zeron-v2/screens/chat/composer.luau`: findings 3 and 6.
  - `ui/templates/zeron-v2/screens/chat/lane_tab.luau`: finding 6.
- No locale, token or `crates/**` change.

### Suites after review

Both suites ran with `/tmp/cloud/full.sh u18fix`, after the last code edit, against the Linux baseline.

- **UI `zgx test ui`: 1147 passed, 11 failed.** This adds 6 tests: 1158 against U18's 1152.
  - Ten reds are on the baseline list.
  - One is new, not caused by this change: `left to the locations, or closed and opened again, a folder's late answer stays out` (new_project).
    - It failed in `mount: shell_fixture.luau` with "script exceeded its time budget", which is load.
    - It passed alone three times out of three.
    - It is in the add-project screen, which this change does not touch.
  - Six baseline reds passed this run, Linux-flaky as before: the five `appearance_frame` tests and `a model's name rolls into place…`.
- **Host `cargo test --no-fail-fast --tests`: 589 passed, 13 failed.**
  - The one new red is `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, expected: the v2 `composer.luau` and `lane_tab.luau` changed, and the Lead blesses them.
  - The other 12 are the baseline list.
  - The extended `a_system_entry_reaches_the_transcript_as_a_typed_line` passes.

## Mac proof list

Common setup for every item:
- zgx: Dev 64 (`u18-wip/launch.sh`, `re.sh`), with `ZERON_ZGX_MOCK_CATALOG=.maestro/topic/zgx-port/u18-wip/catalog-announce.json`.
- gpui: the isolated Dev 72 (`lg.sh`).
- Mock chats only: read a chat's harness before pressing Enter.
- Shots go to `.maestro/topic/zgx-port/shots/u18-*` (zgx) and `u18-g-*` (gpui).
- Real popups are captured with `popcap <pid> <prefix>` (BRIEF-COMMON).

- **U18-M1: shots side by side.** Both themes, with art and without, zgx against gpui each time. Sample the panel fill, the row wash, the selected row and the slider with popcap, compare with U15b's 12 and 36, and name each difference.
  - Each tab of the full layout: Starred, an agent, Fx failed with Retry, Pi loading.
  - Search with results ("gpt") and without ("zzz").
  - The compact panel, the compact list, the full layout.
  - The slider at each level of a five-level model.
  - The context card on Opus 1M: 200K, 600K, Auto.
  - The mid-chat switch dialog, for a model and for a provider.
  - Each place the picker opens: the chat page, a side chat, a narrow split pane at 2 and 3 panes.
  - Long names, all 205 rows scrolled, and no agents (`catalog_empty` on a fixture, or a seed with none).
- **U18-M2: slider motion, frame by frame**, against DECISIONS "2026-11-06, effort slider", with `zeron app frames` during each:
  - The 140 ms `out(3)` settle after a key.
  - The 220 ms crossfade between levels.
  - The 120 ms press layer.
  - With Fast on: the halo's 925 ms breath at 12 fps, and the drift at 2.5 times.
  - Reduced motion: the field stops.
  - Light theme: each level's colour contrast, since the tint .3 and ring .45 are deeper than locked.
- **U18-M3: under a real pointer.**
  - Tab tooltips; the star tooltip ("Add {label} to favorites", with the ⌘⇧F line); a row's blurb after 500 ms; "Back · Esc".
  - The compact strip lit by scroll position, and the viewed tab revealed.
  - With Lead's list open, cross the Sidekick row toward it in under 300 ms: Lead's list must stay. Rest on Sidekick: it switches after 300 ms.
- **U18-M4: colours.** The star's tint (accent in compact, warning in full), the NEW badge, the slider's ring and fill per level, and the popup's tone against gpui's, in both themes.
- **U18-M5: new-model banner.** Launch Dev 64 with `catalog-announce.json`.
  - Settings → Notifications, desktop on: one banner, "New model available / Codex · GPT-6 Sol". A second window opened afterwards posts none.
  - Desktop off: no banner.
- **U18-M6: performance**, on the final tree, release Dev 64, with the load average beside each number.
  - `frames` over 10 s with the picker closed: 0.
  - Open at rest: Linux reads 115 frames, about 12 fps. Also with Fast on: the paused report read 58 per 5 s.
  - After close, with the draft unfocused: 0.
  - Under reduced motion.
  - The 205-row list: first frame, max frame and script. Linux debug: 70.7 and 56.7 ms.
  - Filter per keystroke, g then p then t. Linux: 14.2, 8.8, 4.3 ms.
  - The keystroke bench `u18-wip/keys.py final` at 1, 500 and 5,000 characters, against `u16-report.md` and the paused baseline (load 25.3: script total 11687, 4570, 7051 µs).
- **U18-M7: hand checks.**
  - A real drag on the slider, trackpad included.
  - The chip's glide, frame by frame, from Mock 1 to Fable 5: its width over the frames, and the composer's box unchanged.
  - Focus after Yes: whether 350 ms reads as lag, and whether the draft takes the keys every time.
  - A press outside the open picker on the sidebar's search or a pane's draft: the target keeps focus (it did on Linux, with the palette's search).
  - A mid-chat provider switch from a side chat.
- **U18-M8: upstream PRs to read on the Mac** (`gh pr view N -R zeronsh/zeron`, `gh pr diff`). Name each taken, part or left.
  - #1237: keys taken; the "could not be had" wording was done by U15b.
  - #1164: the usage ring, part.
  - Still to view and classify: #1254, #1225, #1223, #1185, #1182, #1150.
  - Any open PR touching `ds/model_picker.luau`, `ds/effort_slider.luau` or `screens/chat/composer*.luau`. Look for picker keys, catalog error rows, slider changes, the switch dialog.
- **U18-M9: Linux-only reds.** Confirm `a model's name rolls into place…` (650 against 649 on Linux) is green in the Mac's full `zgx test ui`.
- **U18-M10: running Devs.** After Reina installs, read `zeron app errors` on Dev 60 and 61, read only. Their older hosts lack `catalog.tabs` and `announced`, which must read as absent.
- **U18-M11: the switch dialog after review**, on Dev 64 on a mock chat with history. Pick Fable 5 so "Switch model?" shows.
  - Escape: the app keeps answering, the dialog leaves, and the picker stands again in its real popup with nothing landed. Watch the RSS in Activity Monitor for 30 s: flat.
  - Again, then a press on the dimmed backdrop: the same.
  - Again, then Tab to "No, go back" and Enter: nothing lands, the picker is back.
  - A provider pick (Claude Code's model on a Mock chat): the dialog reads "No, keep Mock" and "Keep Mock for this chat." Compare the words with gpui Dev 72's dialog. Answer 2 or Escape, never Yes: Claude Code is a real agent, and a send there would spend Reina's quota.
- **U18-M12: focus after a press outside, under a real pointer.**
  - Split two panes. Open the picker from pane A's composer, then press into pane B's draft. Type: the letters land in B.
  - The same with the side chat's draft, and with the sidebar's Search.
  - Escape on the picker: the keys go back to A's draft.

## Folders left

- `.maestro/topic/zgx-port/u18-wip/`: the paused scratch's durable copy, with `catalog-announce.json` added.
- `/tmp/cloud/u18/`: logs, the v2 overlay copies `v2/` and `v2h/`, the falsify script.
- `/tmp/cloud/dev/`: the Dev's data folder, as launch.sh leaves it.
- The Dev was quit with `/opt/engmini/quit.sh`. Xvfb is still running, as that script leaves it.
- On the Mac, from the paused session: `target/zgx-dev64`, `target/macos-dev72`, and the scratchpad `$S/u18`.

## History: paused on the Mac

Paused 2026-11-07 on the coordinator's word: Reina is leaving with the Mac. A fresh delegate takes over and this section is everything it gets. Nothing is committed. No real model turn was run: none.

#### State of the live tree

- `apps/zgx/ui`: untouched. No U18 file has been installed. It matches HEAD `ccb1b90ee`, so Reina's windows load no half-applied change.
- `apps/zgx/src/chat.rs`: edited in place, uncommitted (`git diff` saved as `u18-wip/chat-rs.patch`, 220 lines). Every change adds to the host and reads as absent to the current UI. `apps/zgx/target/release/zeron-zgx` was built with it. What it does:
  - `listed_models` sets `isNew` from the mock's `newIds`.
  - New `tabs_of(listed, by, errors, done)` publishes `catalog.tabs`, one per harness: `id, label, mark, icon, state` (`ready|loading|error`) and `error`.
  - New `mock_catalog()` reads `ZERON_ZGX_MOCK_CATALOG` (JSON: `harnesses`, `models` by agent, `errors` by agent, `newIds`). It is only read with `ZERON_ZGX_MOCK=1` and is merged in `load_catalog`.
  - `Chats.model_errors: RefCell<HashMap<String,String>>`, and `catalog_of(..., errors)` takes it.
  - `model_value` adds `description` and `new`. The start effort falls back to `levels.first()`.
  - The send path's switch note is now `provider_note(from,to)`, "Provider changed from X to Y." with a hint, replacing "Switched to".
  - `configure` passes `args.note` / `note_hint` into the Mutate `note {text,hint}`. An old UI never sends it.
  - No new host action or stream was added, so there is no `no host action named ...` risk yet.
- `git status --short` at pause: ` M apps/zgx/src/chat.rs`, plus `.omo/`, `.openidea/` and `skills/`, which are not ours and must not be touched.

#### Where the work is

`S=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad`. It sits under `/private/tmp`, which macOS empties on reboot, so a durable copy is in `.maestro/topic/zgx-port/u18-wip/`.

- `$S/u18/tree/ui`: the scratch copy of `apps/zgx/ui` with all U18 UI work (23 MB). It sits under `tree/` because `zgx test ui` needs the `tree/ui` layout. Run tests from `$S/u18/tree`. `$S/u18/tree/tools/i18n.py` is a copy of the i18n tool.
- `u18-wip/ui-scratch-vs-head.patch`: `diff -ruN apps/zgx/ui $S/u18/tree/ui`, 23 files.
  - To rebuild scratch if `/private/tmp` is gone: copy `apps/zgx/ui` to `<new>/tree/ui`, then run `patch -p2` from inside `<new>/tree/ui`. The `+++` lines read `tree/ui/<path>`, so read them first.
  - `u18-wip/pending_edits.py` holds the last batch of edits. It is already applied to scratch and in the patch, so do not run it again.
- `u18-wip/`: copies of the helper scripts. Their paths point at `$S/u18`, so fix `S=` if you move them.
  - `check.sh "<test name substring>"` runs one test.
  - `fullscratch.sh` runs the full `zgx test ui` on scratch and writes `full.log`.
  - `build.sh` does the host release build.
  - `launch.sh <ui dir> [env]` starts Dev 64 on mock: engine port 49864, data `target/zgx-dev64`, dead edge `127.0.0.1:9`.
  - `re.sh` quits Dev 64 and relaunches it on scratch UI with `catalog.json`.
  - `z.sh` runs `zeron app` against "Zeron Beta Dev 64". `g.sh` does the same against gpui "Zeron Dev 72".
  - `lib.py` (zgx) and `g.py` / `gl.py` (gpui) are the drivers. Shots are saved as `u18-*` and `u18-g-*`.
  - `lg.sh` launches gpui Dev 72.
  - `keys.py <tag>` is the keystroke bench at 1, 500 and 5,000 characters.
  - `catalog.json`: the 200-row mock with 203 models. Harnesses: claude-code, codex, cursor, opencode, antigravity, pi, hermes, devin, muse and grok; `fx` errors with "Not signed in to Fx"; `agent` has no models. `newIds` are gpt-6-sol and sonnet-5.
  - `frag.json`: `{}`, for `i18n.py merge`.
  - `t1,t2,t4,t5.py`: Dev drive scripts.
- Shots: 21 files in `.maestro/topic/zgx-port/shots/u18-*` are drive shots from earlier scratch builds. Only `u18-g-panel-dark.png` (gpui compact panel) and `u18-t5-dialog-dark.png` are reference-quality. Retake all final shots.

#### What the scratch tree holds, by file

- `ds/effort_slider.luau`: rewritten to the lock (DECISIONS "2026-11-06, effort slider in U18").
  - Constants: H 36, rail 28 full round, thumb 44x32 fixed, `PAST=14`, `FPS=12`, Fast `to` +.12, `wander` +.1, drift x2.5, halo breath 925 ms.
  - Geometry: `spot(f)=22+floor(f*(W-44)+.5)`, fill to `min(W,x+14)`, ramp ends at `max(1,x-22)`.
  - The fill is keyed by presence and crossfades in 220 ms; the settle is 140 ms `out(3)`. Ticks are 2x6. The press layer is a 120 ms tween. The halo shares the field's 12 fps cadence.
  - Props: `value, levels, on_change, fast, live, highlighted, plain, none, label, keys`.
  - Design lint warning at :633, `shadow = { … }` hard-coded for the halo: move it to a token or name it.
- `ds/dropdown.luau`: the old folding machinery is removed.
  - New props: `take, on_key, rank, row_h, view, list_full, query, offset, highlight, row_note, ghost, no_mark_icon, content_opacity, close_with`.
  - Item `inert` and `tip`. Empty `action` and `skeleton`.
  - The list settles only when the query or the row count changes, so a star keeps the scroll.
- `ds/model_picker.luau`: full rewrite to gpui's `pickers.rs` / `pickers/compact.rs`.
  - Compact panel, 256 wide: header 48/36, the effort over the model, bolt 32, layout toggle, slider, account row, context card, option rows.
  - Compact list: back plus a group strip, search, rows 32+2.
  - Full layout, 304 wide: tabs, search, list, then a tray with the effort card, context and options.
  - Persists `model_favorites`, `model_picker_compact` (default true), `model_last_used` and `model_last_effort`.
  - Keys: ⌘⇧F stars; ↑↓, Enter/Space, Tab, ←→/Home/End, `f` for Fast; a typed character seeds the search; ⌘1-9 picks; Esc goes from the list back to the panel.
  - The chip shows the default on a model-null chat, as gpui does. It has a trail (Fast bolt with a 700 ms mount sheen, usage ring), a loading ghost and a 200 ms reveal.
  - Also: NEW badge, star tooltips, the Cursor Effort option drawn as a slider, and the context card using gpui's HEADROOM 33000 and threshold maths.
- `screens/chat/model_switch.luau` (new): `has_history`, the gpui wording for the provider and model switch prompts, and `M.use(key,{current,history,land}) -> take, dialog` (`#model-switch`, `-yes`, `-no`; keys 1/Enter, 2, Esc).
- `screens/chat/composer.luau` and `screens/chat/lane_tab.luau`:
  - A pick lands on the chat at once through `configure`, with the switch note. The old draft-held `picks` path is removed from these.
  - A chat with history asks first.
  - Sending passes model, effort and harness only while the session model is nil.
  - `close_picker` closes the panel after a dialog answer.
- `screens/chat/shared.luau`: adds `same_pick` and `resolve_model`. `M.picks` is still present because the v2 copy `templates/zeron-v2/screens/chat/lane_tab.luau:290` still uses its own `picks()`.
- `ds/composer.luau`: chip props `model_committed, model_take, model_looking, model_retry, context_tokens, model_close`. Focus returns to the draft when the picker closes, by `ui.after 0` on the falling edge.
- `ds/tokens.luau` (and its v2 copy): new `slider` token block. `ds/themes/zeron-light.json`: slider tint .3 and ring .45 in light. That is deliberately deeper than the locked .14/.3 for contrast; name it in the report.
- Locales: new `ds.model_picker.*` keys and `chat.composer.switch.*`, in `en.json`, `zh-Hans.json` and the regenerated `ds/locale_en.luau`. The `spend` reformat by `i18n.py merge` is undone in both JSONs (checked: no `spend` lines in the diff).
- Fixtures and tests:
  - `picker_fixture.luau` and `lanes_fixture.luau` (a `configure` stub).
  - Changed: `chat_actions`, `chat_in_place`, `lanes_in_place`, `session_tabs`, `model_picker_in_place` and `model_picker_motion`.
  - New: `tests/model_picker_keys.test.luau`.

#### Decisions taken, and why

- Picks land on the chat at once (brief habit 1) instead of being held in the draft. That is why the `picks` store is going away. A chat with history asks first, as gpui's `needs_switch_warning` does.
- Page swap: gpui resizes the panel with a RESIZE animation. Here the popup is a real window, so it takes its size in one step and the content fades in over 200 ms. Name this difference in the report.
- The compact layout is the default, as in gpui. Stars stay per-store in zgx. gpui keeps them in `composer-defaults` in its data dir and they are not carried over.

#### Measures so far

| | Baseline HEAD `ccb1b90ee` | U18 scratch on Dev 64 |
|---|---|---|
| Closed, 10 s | 0 frames, load 44 | not remeasured |
| Open at rest | 119 frames / 10 s; script 2733 us; frame p50/p95/max 950/2718/3756 us; load 36 | 57 frames / 5 s (84.85 ms), work 1.10/3.06/4.41 ms |
| Open at rest, Fast on | n/a | 58 frames / 5 s; the halo shares the 12 fps tick |
| After close, 10 s | 0 frames | not remeasured |

- The U18 open-at-rest rate is the locked 12 fps rule.
- Baseline keystrokes, load 25.3:
  - 1 character: 22 frames, script p50/p90/total 16/613/11687 us, frame 4880/9708/10582.
  - 500 characters: 8 frames, script 634/1006/4570, frame 6816/7820/7820.
  - 5,000 characters (load 23.7): 8 frames, script 1101/1231/7051, frame 6436/9703/9703.
- Final-tree keystroke, 200-row first frame, max frame and filter per keystroke: not yet measured.

#### Rows

- Pressed on Dev 64, on scratch:
  - The chip reads "Mock 1 Medium" on a model-null chat; `Choose…` is gone.
  - Picking Opus lands `claude-code/opus-5-5`.
  - ←→, End and Home work; `f` toggles Fast (`fastMode:on`) and the chip shows the bolt.
  - Tab browses.
  - The compact panel matches gpui's crop (`u18-g-panel-dark.png`).
  - Evidence layer: running Dev, before the last edits.
- Done in code, not yet proven: everything listed under "What the scratch tree holds".
- Left so far, with reasons to confirm or redo:
  - Provider instances (`ListProviderInstances`, per-instance `ListModels`, `instanceId`): not started.
  - Hover config card: not started.
  - Option-row hover intent: partial.
  - Title-mode pickers: in the settings region.
  - Previous-harness mark stack: `ds/sidebar.luau` is excluded.
  - Task/Supervisor rows: no Tasks in this port.
  - "Other pickers" rows: U15 seems to have done most (`access_only`, `tip`, `search_refs`, `detached`). Verify each.
  - New-model notice toast: `announce` is still false.
  - Carried setting `compactModelPicker` -> `ds%2Fmodel_picker.luau%3A%3Amodel_picker_compact.json` in `src/carried_settings.rs`: not added.
- Checklist verdict cells: not yet updated. The sections are at `SURFACE-CHECKLIST.md` lines 2223, 2320, 2338 and 2393.

#### Last full `zgx test ui` on scratch

Result: 1136 passed, 12 failed. The run came before `pending_edits.py`, so it predates `close_with` and the trail wrap. Of the 12, 2 are on the known red list: `a settings link`, `About says`. The other 10:

1. `chat_actions:145` (pick with history asks first) and `chat_in_place:267` (no agents): `role:option "GPT"` is not found. The likely cause is that the fixture label is `GPT-5.5` (`chat_fixture.luau:1559`, the `catalog_grows` step), or that the picker is not on the list page. This is unverified.
2. `composer_place:185`: needed the empty trail to take no gap. The trail is now wrapped in `ui.show`; rerun.
3. `model_picker_in_place:180`, Devin `304x292` against an expected `304x367`. `test_picker_committed=true` is now set before opening; rerun. While it failed it left the compact state unrestored. That probably caused both `model_picker_motion` failures in the full run (`role:dialog matches 2 nodes`); both pass alone.
4. `model_picker_keys`:
   - :38 expects "high" but gets "medium": opus keeps medium, so press End first or expect medium.
   - :67: the `shows(app,"search")` locator is wrong; use `role:textbox "Search"`.
   - :120 and the ⌘3 line: key names are `cmd+shift+f` and `cmd+3`, now fixed.
   - :146: the ranking assert needs rechecking against the fixture's descriptions.

#### Traps hit

- `ui.use_state` works only inside `ui.component`. Use `ui.state(key)` elsewhere: `model_switch.use`, plain `Composer`.
- `gradient` needs literal colours (`ui.theme.get`).
- A `bg` function cannot evaluate `alpha(...)`; a token can, e.g. `"alpha({accent}, 0.16)"`.
- `shadow` takes a token or a table, not a literal string.
- States carried through a computed list in `ui.each` arrive as numbers. Key a map instead (`ask_of(key)`).
- A closed `ds.Dialog` stays in the tree, hidden. Check visibility, not presence.
- Driver key names are `cmd+shift+f`, not `cmd-shift-f`.
- Hot reload on a store with about 1,250 chats hit `script exceeded its time budget` at `ds/sidebar.luau:2706`, and the sidebar collapsed. Relaunch with `re.sh`. This is an incidental finding and was not fixed.
- Dev 64 chats beginning `z-a…` were given claude-code/opus config by picks. Never press Enter on them. Read a chat's harness first and send only on `mock` chats.
- `check.sh` filters by substring, not regex. "0 passed" means the filter matched nothing.
- `tools/i18n.py merge` reformats `"spend"` in both locale JSONs. Undo it each time.

#### Next, in order

1. Run `fullscratch.sh` on scratch and fix the remaining failures above.
2. Give the v2 copies the same change, `templates/zeron-v2/screens/chat/composer.luau` and `lane_tab.luau`; tokens are already done. Then remove `M.picks` from `shared.luau`.
3. Add `compactModelPicker` to `src/carried_settings.rs`, then the new-model notice. Decide whether a Rust test for `tabs_of`, `description` and `new` is warranted, and run the existing catalog tests, e.g. `a_models_options_reach_the_picker_but_fast_is_its_own`.
4. Prove the remaining rows on Dev 64 and gpui Dev 72 (`lg.sh`, mock chats only):
   - Chip glide, the composer not jumping: width over frames.
   - Retry and skeleton on the `fx` tab.
   - Side chat and narrow split pane.
   - The divider note.
   - Focus return, and that it does not steal a click outside that lands on another field.
5. Install in dependency order, by temp file and `mv`, after checking `git status --short`:
   1. Tokens, the theme and locales.
   2. `effort_slider`, `dropdown` and `model_picker` together.
   3. `shared` and `model_switch`.
   4. `composer`, `ds/composer` and `lane_tab`.
   5. Fixtures and tests.
   Then read `zeron app errors` on Dev 60 and 61, read only.
6. Shots side by side with gpui, both themes, with art and without, colours sampled with `popcap`. Then:
   - Motion frame by frame: 140 ms settle, 220 ms crossfade, the halo.
   - Performance: 200 rows, first frame and filter per keystroke; closed 0, reduced motion, no watch after close.
   - Keystroke at 1, 500 and 5,000 characters with load.
   - Falsifications: break, see the check fail, restore.
7. Upstream table:
   - #1237: keys taken; the "could not be had" wording was done by U15b.
   - #1164: part, the usage ring.
   - Still to view and classify: 1254, 1225, 1223, 1185, 1182, 1150.
8. Update the checklist verdict cells.
9. Run the full `zgx test ui` alone, then `cargo test --no-fail-fast --tests` from `apps/zgx`, then last `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`.
10. Write the full report.

#### Running state and folders left

- Dev 64 and its engine are quit, and gpui Dev 72's engine (pid 20351) was stopped. `pgrep` shows no process from `target/zgx-dev64` or `target/macos-dev72`.
- Folders left:
  - `target/zgx-dev64`: the Dev 64 store, seeded mock chats and the catalog knob.
  - `target/macos-dev72`: the gpui reference bundle.
  - `$S/u18`: scratch.
  - `.maestro/topic/zgx-port/u18-wip/`: the durable copy.
