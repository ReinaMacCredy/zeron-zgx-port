# Mac proofs from the cloud units (U18 to U27)

Everything the cloud could not run: shots, colour samples, live frame counts, keystroke timing, feel, real popups, hand checks, and tests that are red only on Linux. One Mac session runs them all, in unit order. Each unit's own list is in its report under `## Mac proof list`; this file collects them. Rules for the run: BRIEF-COMMON (Dev numbers, gpui `Zeron Dev 72` reference, popcap, mock only).

## Baseline: tests red only on Linux

Confirm each is green on the Mac at the final tree (they were red on Linux at 627d3da before any cloud work, so they say nothing about the units):

- UI `A chat shows the art only with Chat background on, by its placement (ui/tests/appearance_frame.test.luau)`
- UI `About says which Zeron this is, and that this app isn't what updates (ui/tests/settings_in_place.test.luau)`
- UI `Advanced look: shut at first, and a search landing past it opens it (ui/tests/appearance_frame.test.luau)`
- UI `Appearance: Chat background's tuning shows with it on, its preview among it (ui/tests/appearance_frame.test.luau)`
- UI `Appearance: the frame's rows come and go as Zeron's (ui/tests/appearance_frame.test.luau)`
- UI `Settings → Appshots records a new shortcut, and Escape keeps the old one (ui/tests/appshots.test.luau)`
- UI `Settings → Appshots says what each permission needs, and nothing once granted (ui/tests/appshots.test.luau)`
- UI `Shortcuts shows the Appshot hotkey while Appshots are on, as set, and sends you to change it (ui/tests/settings_in_place.test.luau)`
- UI `The art's hero is the window's 72%, 760 at most, from the window's top; a plugin's stays in its place (ui/tests/appearance_frame.test.luau)`
- UI `a model's name rolls into place: the chip eases once, and nothing moves as the roll lets go (ui/tests/chat_actions.test.luau)`
- UI `a plugin's page is listed under Plugins while it's on, and goes when it's off (ui/tests/plugin_settings.test.luau)`
- UI `a settings link (About's rows): Open, as its click, and Copy link (ui/tests/link_menus.test.luau)`
- UI `editor menu: a secondary click in an editor opens the design system's menu (ui/tests/editor_menu.test.luau)`
- UI `the pages are one tab list: the open one selected, the arrows between them; the search's hint reads as one (ui/tests/settings_in_place.test.luau)`
- UI `thousands archived: only the rows the page shows are built, to the very last (ui/tests/settings_archived.test.luau)`
- UI `with nothing holding the keys a letter or Cmd+V goes to the composer; an arrow or another chord doesn't (ui/tests/shell_keyboard.test.luau)`
- Host `a_thought_being_written_fades_its_words_in`
- Host `editor_menu::tests::each_item_acts_on_the_selection_the_menu_opened_on_the_first_time`
- Host `editor_scroll_tests::a_sideways_swipe_brings_back_what_the_caret_scrolled_away`
- Host `menu_bar_tests::two_plugins_with_one_key_the_first_keeps_it`
- Host `shortcut_tests::a_rebound_shortcut_takes_effect_at_once`
- Host `shortcut_tests::the_shortcuts_reach_their_commands_from_any_focus`
- Host `the_engine_s_subcommands_run_in_the_helper_beside_the_app`

## U18 model picker (from u18-report.md)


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

## U19 agent profiles (from u19-report.md)
`.

## U20 compaction and context (from u20-report.md)


- **U20-M1: side by side with gpui Dev 72** on the same mock (`ZERON_MOCK_COMPACT=claude`, `ZERON_MOCK_COMPACT_MS=30000`, `ZERON_MOCK_CONTEXT=212000`):
  - Send, then `/compact`.
  - Shots in both themes at 1100 and at a 2-pane narrow width: the wait row, the chip, and Compacted.
  - Sample the rule hairline, the tag edge (40%), the label and meta inks, and the panel fill (`$surface.raised` against gpui `surface_card` 0.85), and name the differences.
  - Save under `shots/u20-*` and `u20-g-*`.
- **U20-M2: rule animation frame by frame.** `zeron app frames` during Checking, Compacting and settle on both apps.
  - Check: the sweep streak travels out from the label, the green fill runs from the label outward over 320 ms and fades by about 900 ms, and the icon crossfades.
  - Idle must be 0 over 10 s after the settle.
- **U20-M3: the open panel's look.** A fixture or a real classifier row with stage2 (Settings > Lab is gpui-only, so use gpui to produce one, then open the same chat on zgx). Compare the sections, the mono boxes, and the First/Second look with the accent edge.
- **U20-M4: the ring and its card.** A chat with an idle plan (`ZERON_IDLE_COMPACT_MIN_TOKENS=1` on a Claude mock, if available):
  - Shoot the dot, the accent and busy inks, the section rows, and the Prompt cache ticking (10 to 11 frames in 10 s while open, 0 closed).
  - Shoot the copy chip's warning wash.
  - Shoot the resume card's colours on a real 70-minute idle Claude chat, read only. Never press Compact on Reina's chats.
- **U20-M5: the `/context` card.** Run a real Claude Code `/context` in a Dev chat only if Reina allows a real Claude run. Otherwise compare against a gpui card fed the same note. Check the series colours and the legend at 50%.
- **U20-M6: Settings > Compaction.** Shots against gpui's Agents > Compaction in both themes, and the segmented controls.
