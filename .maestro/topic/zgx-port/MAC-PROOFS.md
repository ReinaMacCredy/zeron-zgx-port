# Mac proofs from the cloud units (U18 to U27, then the second stretch: M138, U27a onward)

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

Against gpui `Zeron Dev 72` (`scripts/run-macos-dev.sh`, isolated, on a dead edge). zgx: `target/debug/zeron app launch --zgx --mock --n 60` with `ZERON_ZGX_MOCK_CATALOG=.maestro/topic/zgx-port/u19-wip/catalog-profiles.json`. gpui seed: the same four profiles through `rpc_probe` or the picker's Save current; `ZERON_OPEN_PICKER=profile-chip` opens gpui's card at boot. Shots to `.maestro/topic/zgx-port/shots/u19-*`.

- **U19-M1** Split chip, both themes, at 1440×900 and in a narrow pane (6-pane tree, one pane 420 wide): apply Planner to a mock chat. Shoot the chip at rest, with the pointer on each half, and with the card open. Compare: brand mark 16 and its gap, the name's weight and its 96 cap, the 1×12 hairline's ink (zgx `$border`, gpui hairline 0.18), that only the hovered half washes. Files `u19-chip-{dark,light}-{rest,hover-profile,hover-model,open}.png`.
- **U19-M2** Drift dot: change the effort on the Planner chat. Sample the dot's centre pixel in both themes against gpui's `theme.warning`; size 6×6.
- **U19-M3** Chip cap: a 737-wide pill, a long model name, with and without the profile. Measure the chip's width on both apps (gpui 248 / 320); confirm the composer's top edge does not move as the profile half appears (zeron app frames over the apply).
- **U19-M4** Full layout's Profiles tab: its icon, its 5-pt dot accent (Planner as applied) and warning (drifted). Then the swap: press the tab and record the card change (zgx closes one card and opens the other at the same anchor; gpui switches the rail in place). Note whether it reads as one card.
- **U19-M5** Profiles card rows, both themes: badge tile (zgx `$zeron.secondary.bg`, gpui ink 0.06), applied row wash (`$zeron.popup.selected` vs gpui accent_wash 0.5) and the 3-pt bar at the card's edge, Active and Edited tints (0.14 and 0.12 vs 0.16), the drift line's warning ink, "by agent", Revert and Save borders, the pencil on hover, "switch". Sample each tint; name each difference.
- **U19-M6** Edit page: open Planner's pencil, then a chooser, then When to use opened out. Compare header (40), field boxes (30, radius 8, hairline 0.12), the pairs, the folded summary row, the footer, the card's height (gpui uses the card's height; zgx is as tall as the form, scrolling past 420).
- **U19-M7** Settings → Agent profiles and its editor, both themes and zh-Hans: rows (badge 30, by agent, line, notes: zgx second line, gpui italics), arrows and Edit, New profile, the System prompt card, the editor dialog (gpui 460 wide), its selects (gpui with brand marks), Tools opened (groups, badges "off in Settings" and "N of M"), Remove's confirm in red.
- **U19-M8** Frames on the Mac: chip at rest 10 s (0), card open at rest 10 s (the caret only), after Escape 10 s (0); the card's open and the edit page's open timed with `zeron app frames`, against gpui's.
- **U19-M9** Focus with real popups: open the full picker, press Profiles, click Scout: the keys should be on the draft. Then open the card from the profile half, Enter on a row: draft. Then "Switch provider?" Yes: draft after the dialog. Note any path that leaves them on a chip.
- **U19-M10** Keystroke feel: Up/Down through the card's rows, typing in its search, Escape steps on the edit page.
- **U19-M11** (after review) Tab on the edit page with real macOS popups: the card from the profile half, Save current as profile, then Tab from Name through Agent, Model, Mode, Effort, the option fields, When to use and its expand button, Use current selection, More… and Save, and Shift-Tab back to Name. The card stays open throughout, never closes on Tab. With VoiceOver on, note what the card is read as (zgx now names its panel a group, not a listbox, so Tab can walk it) and whether its rows are still read as options; compare gpui `Zeron Dev 72`.
- **U19-M12** (after review) A model-null chat with history (a chat made on an agent the picker doesn't list, so the Model chip names no model): open the full picker's Profiles tab and pick a profile on another agent. Expect "Switch provider?" (gpui asks too), No: nothing changes and the card is back; Yes: the transcript's seam "[mark] From → [mark] To". Shoot `u19-model-null-switch.png`.
- **U19-M13** (after review) The profile half's mark after an agent drift: Planner (a Claude profile) applied, then pick a Codex model from the model half. The profile half should show Codex's mark (the chat's agent, gpui's chip icon), the name still Planner with the drift dot. Shoot both apps: `u19-chip-drift-agent-{zgx,gpui}.png`.
- **U19-M14** (after review, extends U19-M9) Focus after the Profiles tab, with real popups, 10 tries mixing a click on a row, Down then Enter, and a row picked within 100 ms of the tab press: the keys must be on the draft every time. On Linux (fixture and Dev) it never failed in 12 tries; if it fails on the Mac, note which press, and whether the Model chip shows the focus ring.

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

## U21 threads and sub-agents (from u21-report.md)

- **U21-M1 spawn cards.** zgx Dev 64 with the chat fixture seed is not reachable on the Mac app; use a gpui Dev 72 and a zgx Dev 60 on the same mock with `ZERON_MOCK_SUBAGENT=1 ZERON_MOCK_DELAY_MS=400` (two spawns, one running then done). Shots `shots/u21-m1-spawn-{dark,light}-{gpui,zgx}.png` side by side; sample the card's edge, fill, tile and arrow tile at rest and under the pointer, the failed ink (run with `ZERON_MOCK_ERROR=1` if it fails a spawn, else the fixture on `zgx test ui` is the only failed one), the accent edge with its tab open; a narrow pane (panel at 360). Compare with gpui `ink(0.03)` fill, `hairline(0.07)` edge, tile `ink(0.08)`. Also the column's spacing (review 18): gpui rows are 38 high with the 30 card centred (4 above the first card, 4 below the last, 8 between); zgx has `pt = 2`, `gap = 8`. Measure the first card's top, the gaps and the last card's bottom to the next row on both and name the difference. Then the same group with a delegate on its limit: the limit card stands after all the group's cards on both.
- **U21-M2 delegate chip, route badge, native chip.** On a Mac with a mock delegate (`ZERON_MOCK_DELEGATE='[{"task":"Port the parser","harness":"mock","title":"Port the parser"}]'`, which needs the `zeron mcp` the Mac build has), gpui Dev 72 against zgx: harness mark, title, meta, state words, spinner, arrow; routed and fell-back badges' tones (gpui accent, warning, ansi cyan; zgx accent, warning, info). Both themes.
- **U21-M3 limit card.** `ZERON_MOCK_LIMIT_SECS=600` with `ZERON_MOCK_LIMIT_MATCH` on the delegate's task, so the child stops on a limit with an offer; compare the card's warning wash and edge, radios, the countdown bar's motion (zgx steps each second; gpui ticks its bar), Cancel and the act button. Frames during the countdown, and 0 once resolved.
- **U21-M4 child tab marks and owner line.** Open a delegated child, a fork and a side chat as tabs on both apps; the tab glyphs (agent's provider mark, git-branch, side chat). On the delegated child's tab, shot `shots/u21-m4-owner-{gpui,zgx}.png`: "Subagent of {parent} · Open parent" sits between the transcript and the composer on both (zgx: inside the docked composer's slot, above the box); scroll the transcript up and check the line stays readable over what runs behind it (zgx's dock floats over the transcript, gpui's does not), both themes. Then press Open parent with the parent open: on both it changes nothing (the parent is already the open chat); note any place where gpui's does more.
- **U21-M5 `@` threads.** Type `@` in a chat with three other chats, one working: real popup pixels via popcap (`ZGX_POPUP_WINDOWS` default), compare heading, mark, status badge hue, project column with gpui's. Keystroke feel of Arrow, Enter, Tab.
- **U21-M6 thread lines.** Started thread, Message to (if U21-M9 allows), From, wake, Auto-continue: side by side, both themes, hairline tone against gpui's `border.opacity(0.6)`.
- **U21-M7 idle and spinner frames.** `zeron app frames` over 10 s idle on a chat with settled spawns (must be 0), and during a running spawn (spinner only), baseline at `2545a18`.
- **U21-M8 upstream #1171 and #1186, to read.** Whether their transcript block (a reply's subagents as one block with stacked marks; a subagent child kind) and thread rows differ from the cards, delegate chip, Started thread and Message rows built here; whether either changes `sanitize_tool_call` for `send_message`.
- **U21-M9 live Message to.** On gpui Dev 72 with a mock script that calls `zeron.send_message` (`.maestro/topic/zgx-port/u21-wip/threads-script.tmpl.json`, `@PEER@` set to a chat's title): does gpui show "Message to" at all? At this tree the doc drops the call's input, so neither app can; if gpui does on the Mac, its engine differs.
- **U21-M10 live delegate round trip.** With U21-M2's mock delegate: the chip binds to the child, the wake row with Open subagent arrives in the owner, the child's tab shows "Subagent of" and Open parent goes back with the owner's place and draft kept (Back with the real router).

## U22 annotations (from u22-report.md)

- **U22-M1 pill.** zgx Dev 60 (mock, `zeron app launch --zgx --mock --n 60`) beside gpui Dev 72 (`scripts/run-macos-dev.sh`) on a mock chat with a reply ("hello mock"). Drag over the reply's second line on both. Shots `shots/u22-m1-pill-{dark,light}-{gpui,zgx}.png`. Sample the pill fill against gpui's `flatten(ink(0.08), bg)`, the border, the divider and a segment under the pointer. Measure: 30 high, radius 14, 8 over the line, centred on it. Then select the first line right under the view's top: the pill stands 8 under the line on both. Then drag at a narrow pane (window 700 wide): the pill stays 8 inside the view. Scroll with the pill up and check it rides its line. zgx trails by one frame; note whether that shows.
- **U22-M2 comment input.** Same Devs. Add to chat: the input fades in over 125 ms (record frames with `zeron app frames` during it). Shot the input: 296 by 45, radius 22.5, check button 27, placeholder "Add an optional comment...". Type a three-line comment: it grows to 3 lines. The edit card (chip card → pencil): radius 17, trash, Cancel bordered, Save solid. Keystroke feel of Enter, Shift+Enter and Escape.
- **U22-M3 badge, tip, wash.** Annotate two spans on one line and one on another. Shots of the badges: 30, tail bottom-left, white edge, number. Sample the badge fill against gpui's deep accent, in both themes and on a light-accent preset (Settings → Appearance), where gpui clamps lightness to 0.56. Hover a badge with a 50-character comment: the tip is 280 wide and 11.5 over the badge. While an input is open, sample the wash on the text against gpui's (accent at 0.5 dark, 0.28 light, 17 of a 23 line) and name the difference (zgx washes the whole line height).
- **U22-M4 composer chip and card.** Two annotations, one with a comment. Shot the chip (130×32, radius 12, border) and its card (385 wide), both themes. Move the pointer from the chip into the card and back: the card stays (zgx interactive hover card; gpui keeps it while crossing). Real popup pixels via popcap.
- **U22-M5 sent badge.** Send with two annotations and the words "Look". The bubble wears "2 annotations" (24 high, radius 8, ink 6%). Hover it: the card rows show "1. Selected text", the quote and "User comment: …". Compare with gpui's badge card (320 wide, rows with a 2-point bar). Then open the same chat in gpui Dev 72 (one engine): the zgx-sent message shows gpui's badge, not raw text, and a gpui-sent annotation shows zgx's badge.
- **U22-M6 Markdown preview.** Open a `.md` file in the right pane (Files tab, rendered). Select a paragraph, Add to chat, comment. The badge sits at the text column's right inside its 24-point pads. Close the file, then use the composer card's pencil: the file opens again, scrolled to the line, with the edit card open. Compare with gpui (`files/markdown_preview.rs`). Ask in side chat from the preview opens a side chat seeded with the text.
- **U22-M7 side chat.** Open a side chat (Ctrl+;) with a reply. Select in its transcript: the pill shows. Add to chat stages on the side chat's own composer, which takes the keys after Enter. Then Ask in side chat from inside the side chat: it goes to the parent's newest side chat, as gpui resolves the parent.
- **U22-M8 idle frames.** With badges present: `zeron app frames` over 10 s idle with nothing focused (must be 0), then during the pill's appearance and the input's fade. Baseline at `137746c`.

## U23 html_render, html_open, option picks (from u23-report.md)

- **U23-M1 page card live.** Build zgx Dev 60 with a mock engine whose `zeron mcp` works (the shipping engine). Start the mock with `ZERON_MOCK_HTML_RENDER=pick`, then `zeron app launch --zgx --mock --n 60` and send "hi" in a mock chat. Next to it, run gpui Dev 72 (`scripts/run-macos-dev.sh`) with the same env. Shots `shots/u23-m1-card-{dark,light}-{gpui,zgx}.png`. Check the globe (12), the title at 12 muted, the expand (13), the page under a 6 gap, and the page's background clear on the thread. Sample `--background`, `--card` and `--accent` in the page (Web Inspector: `getComputedStyle(document.documentElement)`) on both. Name any difference: zgx's roles map to its tokens (`surface.raised` for card, `surface.sunken` for input). Switch the theme with the card shown: it restyles in place, with no reload.
- **U23-M2 height.** The pick page reports its height: the frame fits it. Then a page with `body{height:1400px}` and `height: 600`: the frame stays 600 and the page scrolls inside it. Wheel at the page's end: does the transcript take the scroll on zgx? Note that zgx has no EDGE handoff.
- **U23-M3 live dev server.** `python3 -m http.server 5391` in a folder with an index.html, and a mock run with `html_render` `url` http://localhost:5391/. The card has its label, Reload, ↗ and expand. Stop the server and press Reload: "localhost:5391 is not responding", then Retry once it runs again. On a chat from another device: "Running on <name>".
- **U23-M4 sheet.** Expand: the sheet covers the conversation (46 top, 24 sides, 96 bottom). Shot it in both themes beside gpui's. Live, Source, Save .html (save to ~/Downloads, open the file: it's the agent's page without the bootstrap), Close, Escape, and a click outside closes it. A live page's sheet has "Open in browser".
- **U23-M5 picks feel and flight.** Click A2, B1, C1, then B2. Each fills or swaps its slot, and the slot lights. Record `zeron app frames` over the click and the light, then 10 s idle after (must be 0). Compare with the mockup's 480 ms flight (`mock/html-pick.html`) and say whether the light alone reads well enough. Under reduced motion it is the same light. Shot the tray: 28-point slots in 3 columns with a 6 gap. Sample the filled slot (pick colour at 14% over the composer) and its edge (45%) in dark and light (#ec83b7, #c0347a on the pink preset). Contrast: tick 3.8, send 5.2, text 12.9.
- **U23-M6 Open in.** Have a reply link `out/demo.html` (a real file). The card shows "Website · out/demo.html" and the page title. Open in → Default browser opens it. The chooser offers Zeron (the file in the panel), Reveal in Finder and Copy path. Delete the file and send again: "no longer on disk", disabled. Compare with gpui's card (its per-app list).
- **U23-M7 page safety by hand.** On zgx Dev 60 with `ZERON_MOCK_HTML_RENDER=pick`, Web Inspector on the card's page:
  - `document.querySelector('[data-zeron-pick]').click()`: nothing lands (`isTrusted`). `window.zgx.postMessage({kind:'zeron.page', pick:{group:'A',code:'A1',label:'x'}})`: nothing lands (no nonce). `document.scripts` and `document.head.innerHTML` don't hold either nonce.
  - The review's two routes, pasted before a real click: `Object.defineProperty(Object.prototype,'nonce',{configurable:true,set(v){console.log('stole',v)}})` and `var s=JSON.stringify;JSON.stringify=function(v){console.log('stole',s(v));return s.apply(this,arguments)}`. Then click A2: A2 lands, and the console prints nothing with a nonce. `JSON.stringify === window.JSON.stringify` stays the original (`JSON.stringify.toString()` is native code). `let JSON = {}` in the console throws (a non-configurable global).
  - A real click on A2 and B1 still lands in the tray, with the mouse and with Tab then Space.
  - A plain `<a href="https://example.com">` in the page: the browser opens it and the card shows its page again. `location.href='https://example.com'` from the console: the card shows its page again (the browser opens it too: zgx can't tell a script's navigation from a click, see U23-M12). A link with `target=_blank` opens the browser.
  - `<img src="a.png">` in a page: nothing is fetched (Web Inspector Network shows no request to any host; the base is `about:blank`).
  - `cargo test --bin zeron-zgx a_pages_own_script` runs, not "node is not on PATH" (the leak test needs `node`).
- **U23-M8 narrow pane.** Split the window to six panes, or a 700-wide window: the tray keeps the codes only, and the card's options stay in two columns (the page's own CSS).
- **U23-M9 gpui builds and its html tests.** `cargo check -p zeron-ui`; `cargo test -p zeron-ui --lib html_render html_open -- --test-threads=1` (the tests in `crates/ui/src/html_render.rs` and `html_open.rs` are unchanged: they now run against the shared code). Then gpui Dev 72 with `ZERON_MOCK_HTML_RENDER=pick`: the card looks as it did before U23 (the same CSS for the same theme).
- **U23-M10 the real WKWebView host by hand** (the decision's "still open"): on zgx Dev 60, scroll the transcript with the page under the pointer, type in a page's field, select text in it, use its context menu, and check that idle stays at 0 frames with a page that animates a little. Compare the feel with gpui Dev 72 (a release build for feel).
- **U23-M11 stale engine.** Keep an engine from before U23 running and the new app installed. Have an agent call html_render with `url` or `path`. The reply names the skew ("older than the app … Restart the engine"), not "missing field html".
- **U23-M12 zgx core: isolate the page's bootstrap (named zgx change, not made in the cloud).** In ReinaMacCredy/zgx, `crates/zgx-desktop/src/native_host/webkit.rs`: run app-supplied page scripts and the `zgx` channel in a `WKContentWorld` of their own (`WKUserScript initWithSource:injectionTime:forMainFrameOnly:inContentWorld:`, the handler added with `addScriptMessageHandler:contentWorld:name:`), and give `ui.webview` a way to run Zeron's bootstrap there (`evaluateJavaScript:inFrame:inContentWorld:` for `web:run`, and the bootstrap as a user script rather than inside the page's HTML). On WebKitGTK, `webkitgtk.rs`: `webkit_user_content_manager_register_script_message_handler_in_world` and a `webkit_script_world_new` world for the same scripts. With it, also a per-view navigation decision for `ui.webview` (`crates/zgx-script/src/node.rs` `guarded_web`, `crates/zgx/src/web_view.rs` `NavigationRequest` with `kind` passed to Luau), so a stored page's link opens in the browser and a script's `location.href` is refused before it loads, as gpui's `page_navigation`. Proof on the Mac after it lands: U23-M7 again, plus the page's own `window.webkit.messageHandlers.zgx` is undefined in the page world. Until then the HTML-card rows stay PARTIAL for this reason.
- **U23-M13 the sheet's page.** Expand the pick card, click A2 in the sheet: the tray fills and the inline card's A2 ticks too; close, the inline card keeps its height (compare with a shot before opening). Switch the theme with the sheet closed, open it again: the sheet's page has the new colours. Send A and B, open the sheet: A and B are locked there too, and the count reads "2/3 sent".

## U24 rest of the transcript (from u24-report.md)

- **U24-M1 upstream #1157, to read on the Mac.** `gh pr view 1157 --repo zeronsh/zeron` (read only). The cloud can't reach it. Check whether it changes anything U24 ported:
  - file links (glyph, sole row, inline code links, line anchors);
  - tool rows by kind (labels, glyphs, action labels, skill open, image previews);
  - the question chip, the error chip or the secret card;
  - Claude Code's cards;
  - the transcript's scroll anchoring.

  For each change, say which zgx file follows it (ds/markdown, ds/activity, ds/transcript_rows, src/chat.rs, src/chat/code_links.rs, src/chat/tool_images.rs) or that it needs nothing.
- **U24-M2 every row kind side by side, both themes.**
  1. zgx Dev 60 (`zeron app launch --zgx --mock --n 60`) and gpui Dev 72 (`scripts/run-macos-dev.sh`), each with `ZERON_MOCK_SCRIPT=$PWD/.maestro/topic/zgx-port/u24-kinds.json` (a copy of `/tmp/cloud/dev24/kinds.json`, kept beside this report) in a mock chat whose folder holds `shots/shell.png`, `src/parse.rs`, `notes.md` and `skills/zgx-port/SKILL.md`.
  2. Send "kinds", answer the two questions, then send "secret" and "fail".
  3. Shot the reply, the questions, the secret card, the error and the tools opened: `shots/u24-m2-<kind>-{dark,light}-{gpui,zgx}.png`.
  4. Sample:
     - the question chip's fill and edge (gpui ink 0.045, hairline 0.08; zgx `$surface.raised`, `$border.subtle`);
     - the error tile's wash;
     - the secret card's fill;
     - the Save securely button (gpui accent_strong; zgx `$zeron.primary.bg`).

  Name each difference; U10's "milky" rule applies.
- **U24-M3 file links.** In the M2 reply:
  - the arrow after "parse.rs": 12 points, 4 in; sample its ink against gpui's `text_faint`;
  - the file row of `[parse.rs](src/parse.rs:2)`: a 20-point well, black 16% dark and white 16% light in gpui, `$hover` in zgx; sample it;
  - the `Cargo.toml` row;
  - the code spans: `src/parse.rs:3` and `notes.md` linked under their names, `src/missing.rs` code.

  Click each: Files opens at the line. ⌘-click each in both apps: a file link opens nothing, a web link opens the default browser (gpui's `LinkAction::External`, refused for files in shell.rs `activate_session_link`; zgx's host test `a_cmd_click_on_a_file_link…` proves it headless). Also a code span naming `Makefile` (no `.`) in the M2 folder: linked, its glyph, and Files opens it.
- **U24-M4 tool rows.**
  - Skill: sample the name (#c4b4ff dark, #7f22fe light) and click it, which opens SKILL.md (inside the folder).
  - The widget, bot and checklist glyphs beside gpui's.
  - "zeron.device_screenshot": does gpui show `zeron · device` on a real chat, as zgx does live, since the doc drops the input? If gpui names the action, find where it reads the input from.
  - A file name: the click opens the file, the row doesn't fold.
- **U24-M5 question, error and secret looks.** Shots as M2, plus "2 questions" with its two lines. At 700 wide and at 6 panes, the chips truncate their answers first.
- **U24-M6 secret round trip.** On zgx Dev 60 with the script's "secret" turn:
  1. type `tskey-test`, then Save securely;
  2. check the engine's private file is written (the mock agent's `cat` of it, or the engine log), and the row reads "Secret saved";
  3. send "secret" again and Decline: "Declined";
  4. stop the engine mid-ask: the card shows the failure in warning.
- **U24-M7 Claude Code cards.** Seed a chat with gpui's notes: gpui Dev 72 on a Claude Code chat, `/cost`, `/doctor`, `/status`, `/model`. This runs Claude Code's local commands, which spend no tokens, but it needs a Claude Code sign-in: Reina's call. Then open the same chat in zgx Dev 60 (the same engine) and compare. The pending card's seconds tick; Copy as Markdown, then paste; a /model pick changes the chip.
- **U24-M8 frames.** On zgx Dev 60, on the M2 chat once settled:
  - `zeron app frames` over 10 s idle (must be 0);
  - during the pending card (one a second);
  - during a scroll of a 2,000-row chat (make one with the script's default turn and `ZERON_MOCK_REPEAT`, or `zeron app` seeding). Record p50 and max frame time against HEAD's build on the same chat.
- **U24-M9 thread mark.** A prompt mentioning a Claude chat and a Codex chat (`@` threads): each chip shows its brand mark (Claude's coral, OpenAI's in the text's ink), the same as gpui. A chat that isn't listed: the chat glyph.
- **U24-M10 sent pasted text.** Paste 6,000 characters, then send. Compare the sent chip with gpui's 28-point pill, and press it: the viewer opens.
- **U24-M11 tool pictures.** Open the M2 read row: the picture shows; check the size against gpui's 560×220 frame. Click it: the lightbox with both. A missing path: "Image unavailable".
- **U24-M12 keyboard.** In a long mock chat of plain prompts and replies (the script's default turn with `ZERON_MOCK_REPEAT=20`), Shift+Tab from the composer, past its own buttons: the last reply's lane takes focus with the ring and its strip shows; Shift+Tab again, the prompt's; Tab: its Copy, Enter copies. Tab out to the composer: the strip goes unless the pointer is on it. Each message is now two stops (its lane, then Copy): judge whether that is too many doors in a long chat (gpui has none).
- **U24-M14 Cmd-C across a file link.** On zgx Dev 60, in the M2 reply, drag-select from "The parser" past "parse.rs", press Cmd-C and paste into TextEdit and a Terminal: no invisible character after `parse.rs` (`pbpaste | xxd | grep -c 'e2 81 a0'` gives 0). zgx at the pinned rev already drops U+2060 in `selected_text` and `selected_html` (`crates/zgx/src/selection.rs` :1527-1561, :2618, :2705, ReinaMacCredy/zgx `zeron-fork`); the host test proves it headless, this checks the Mac's own Copy path.
- **U24-M15 zgx core: a secure field's value in the inspect and accessibility trees.** A change to make on the zgx fork (`ReinaMacCredy/zgx`, `zeron-fork`), not made here: `crates/zgx-script/src/driver.rs` `tree_lines` prints a secure editor's value (`textbox "Secret" ="…"`) and its text child; mask both (dots, or no value), and give the accessibility value of a secure editor the same mask (`crates/zgx/src/` accessibility node building for editors). Then on the Mac: type `tskey-test` in the secret card, run `zeron app tree --target "Beta Dev 60"` and Accessibility Inspector on the field: neither shows `tskey-test`.
- **U24-M16 split pane rows.** zgx Dev 60, two chats side by side (split), the second the M2 mock chat: in the right pane, Save securely on the secret card sends (the turn goes on), Log in on the signed-out error opens Settings > Providers, a `/model` chip changes that chat's model, and `parse.rs` has its glyph and opens. Then the same in a side-chat lane.
- **U24-M13 reading place feel.** In a long mock chat, scroll up to the middle. Have the agent answer a question above the view (the script's ask) and an image load above (a slow `files.chat_image`). Nothing in view moves. Then steer mid-turn: no jump.

## U25 Phase 3 tools: right panel, terminal, review, computer use (from u25-report.md)

- **U25-M1 v2 bless.** `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` after reading the three v2 diffs. They are below; each copy got the same change as its main file.
- **U25-M2 tab dot and badge.**
  1. zgx Dev 60 (`zeron app launch --zgx --mock --n 60`) and gpui Dev 72, each with a mock chat that has a running subagent and a working side chat (the mock script's spawn).
  2. Open both lanes as panel tabs. Shot the strip in both themes: `shots/u25-m2-tabs-{dark,light}-{gpui,zgx}.png`.
  3. Sample the dot (gpui #2b7fff) and the tile's wash (gpui `wash(0.08)` on child tabs only).
  4. Check the mark size, 12 against 14, and say whether zgx's tile on every tab reads right.
  5. Let the subagent finish: the dot goes.
- **U25-M3 chat background under a side chat.** Set a picture as the chat background (Appearance). Open a side chat tab in the panel, then shot the window: does the artwork run on under the side chat as gpui's `right_chat_layer` does? Compare with gpui Dev 72 at 1400×900 and at 1100×800.
- **U25-M4 panel motion and terminal feel.**
  - In a long mock chat scrolled to the middle, open and close the panel (⌘E). The line read stays put through the tween; record `zeron app frames` during it.
  - Open a terminal tab: type at once, no click. Run `vim`, then Esc: vim leaves insert mode and the terminal keeps the keyboard. ⌘K and ⌘J go to the app.
  - Switch to another chat and back: the shell's history is there.
  - Idle `zeron app frames` over 10 s with the panel open, a terminal idle and a file open: must be 0, or the caret's blink only (compare with HEAD's build).
- **U25-M5 review, live, mock only.**
  1. Set the Code review default reviewer to the mock harness (`harness-prefs.json` `review`), so nothing real runs. Do not use Auto, which picks Claude Code or Codex.
  2. Use zgx Dev 60 on a mock chat whose project is a git repository with uncommitted changes.
  3. Expect: the chip "Review +N −M"; a click gives Reviewing; the pill shows the reviewer.
  4. Have the mock reviewer end with a ```` ```zeron-review ```` block of two findings (a `ZERON_MOCK_SCRIPT` turn).
  5. Expect: the chip "2 findings"; a click opens the card, with Bug and Nit, Open, the places.
  6. Fix 2 remaining: two comment chips on the composer. Send: the agent's `resolve_findings` marks one Fixed with a commit and one Skipped with a note, and the card says so.
  7. Dismiss one: it goes.
  8. Scope menu: Latest turn's counts, and the pick follows.
  9. Shot the chip and the card beside gpui's, sample the Bug and Risk inks (Risk "muted red, never yellow", Reina's pick), and compare the card's fill with gpui's card A.
- **U25-M6 html_preview and the agent browser, plan.**
  - On the zgx fork (`ReinaMacCredy/zgx`, `zeron-fork`): a windowless `ui.webview` that loads HTML at a width and gives back a PNG, the content height and the console (`crates/zgx-desktop`, WKWebView on macOS, WebKitGTK on Linux).
  - Then in zgx: `src/previews.rs` (or a new `src/html_preview.rs`) watches `WatchHtmlPreviewHost`. It answers each request with `RespondHtmlPreview`, after gpui's `preview_host.rs` (`CONSOLE_SCRIPT`, `MEASURE_SCRIPT`, `MAX_CAPTURE_HEIGHT`, `MAX_PNG_WIDTH` 1600, the `preview.zeron.invalid` origin).
  - The agent browser host (`browser/automation.rs`, `control_host.rs`, `control_admission.rs`) rides the computer host's registration (M7), with the panel's browser tabs as its targets.
- **U25-M7 computer use, the move plan.** Move these files from `crates/ui` into a new `crates/computer-host` (a root workspace member, a path dependency of apps/zgx under `cfg(target_os = "macos")`):
  - `crates/ui/src/computer/host.rs` and `host/{client,process,seams,support,tests}.rs`;
  - `runtime_ownership.rs`, `desktop_lifecycle.rs`, `cursor_preference.rs`;
  - `browser/control_admission.rs`.

  Fix the paths: `crate::computer::runtime_ownership` becomes `crate::runtime_ownership`, and `crate::browser::control_admission` becomes `crate::control_admission`. The dependencies are `async-trait`, `futures`, `serde_json`, `tokio`, `libc`, `zeron-proto` and `zeron-rpc`. Test with `cargo test -p zeron-computer-host` on Linux (`host/tests.rs` spawns stand-in drivers).

  Then, in this order:
  1. In `crates/ui/src/computer.rs`, replace the `host`, `runtime_ownership`, `desktop_lifecycle` and `cursor_preference` modules with `pub use zeron_computer_host::…`. Make `pub` what `native/*.rs`, `registration.rs` and `lib.rs:236` (`sweep_orphaned_cua_drivers`) use. Run `cargo check -p zeron-ui` on the Mac.
  2. Split the gpui-free half of `registration.rs` (`run_host_registration`, `serve`) into the crate.
  3. In zgx: install and register the desktop host on macOS (`DesktopHost` without `gpui::Global`), then the consent and foreground cards in ds/transcript_rows from zeron_proto `computer::presentation`, then Settings > Computer use.
- **U25-M8 upstream PRs.** None was named in the brief.

Part 2:

- **U25-M20 computer cards, looks.** The engine asks consent only when an agent's computer tool reaches a registered desktop host, which zgx doesn't have yet (M22). Two ways:
  - **Live:**
    1. gpui Dev 72 hosts computer use. In Settings → Computer use, turn Computer control off, so each app asks.
    2. A mock script turn calls `zeron.computer_click` on Ghostty, then on Safari with `foreground`.
    3. Have zgx Dev 60 (`zeron app launch --zgx --mock --n 60`) watch the same engine, if a Dev can be pointed at it.
  - **Fallback:** take the zgx side from the fixture, `zgx test ui "computer: a consent card"`, with a snapshot hook added for the shot.
  
  Then:
  1. Shot both apps' consent and foreground cards, the settled rows and the notes, in both themes: `shots/u25-m20-{consent,foreground,notes}-{dark,light}-{gpui,zgx}.png`.
  2. Sample the card fill (gpui `ink(0.045)` against zgx's `$surface.raised`), the risk border (gpui warning at 0.4, zgx's `$zeron.tone.warning.edge` at 0.28: fix it if it reads weaker), the risk wash (0.12 both), the primary button and the 32 tile.
  3. Check the 28-high buttons, Allow last and filled.
  4. Click Allow: the card becomes "Allowed Ghostty for this task" at once.
- **U25-M21 settings pages, looks and feel.** In zgx Dev 60 on the Mac:
  1. Open Settings → Computer use and Code review beside gpui Dev 72's pages, in both themes, at 1400×900 and 1100×800: `shots/u25-m21-{computer,review}-{dark,light}-{gpui,zgx}.png`.
  2. Check the status line's dot colours, the chips where zgx uses a segmented control, and Fill/Rim with their swatches.
  3. Flip Computer control, then reopen the page and quit and relaunch: it stays as set (the engine's).
  4. Pick Claude Code, then a model and High: StartReview from the review chip uses them. Check the review task's harness and model in the engine's TaskStatus, with a mock reviewer only (as U25-M5).
  5. Run `zeron app frames` over 10 s idle on each page: it must be 0.
- **U25-M22 the zgx desktop host, the plan (step 4).** In this order:
  1. **Move the registration loop.** `crates/ui/src/computer/registration.rs` `run_host_registration`, `run_host_registration_with_reset` and `serve` move into `zeron-computer-host`. They take `&zeron_rpc::Client` (what `EngineHandle::client()` returns) instead of `EngineHandle`, and `crates/ui` passes `engine.client()`. Run `cargo check -p zeron-ui` and `cargo test -p zeron-computer-host`.
  2. **A zgx host module.** New `apps/zgx/src/computer.rs` under `cfg(target_os = "macos")`:
     - build `CuaDriverHost` (`CuaDriverHostOptions::new(bundled cua-driver, bundle id, warm)`), with the driver path as gpui's `computer/driver.rs` `bundled_binary`;
     - run the moved loop on the engine's client. zgx's `engine::get()` would need its `zeron_rpc::Client`, or the loop takes a small trait for `subscribe` and `call`;
     - on startup, call `sweep_orphaned_cua_drivers` (gpui `lib.rs:236`);
     - feed `SetComputerSettings`' cursor colours to the host (gpui `apply_cursor_colors`).
  3. **Native pieces.** Shield, frame tap, Escape monitor, desktop events and status item stay gpui's `native/*` (AppKit and objc2). They are ported or shared only after the host runs: each takes a `seams` trait from the crate.
  4. **Then:** the preview card over `WatchComputerEvents`, and the presence glyphs.
- **U25-M23 macOS-only pieces for the cards and Settings.** A zgx host action reports Accessibility, Screen Recording and Input Monitoring (gpui `appshots::capabilities`, `missing_computer_permissions`). With it:
  - the Setup card names the missing ones, with Set up opening Settings → Computer use's permission rows (gpui's `permission_guide.rs`), else "Computer control is ready";
  - the attention row gets its Set up;
  - Left open's Show gets an `app.activate_named` action (gpui `appshots::activate_app_named`);
  - the cards and the allowed apps get the running app's icon (gpui `running_app_icon`, `presentation_icon`), as PNG data the card's tile shows.
- **U25-M24 `crates/ui` and build checks on the Mac.**
  1. `cargo check -p zeron-ui`: the re-exports, `pub` visibility through `native/*`, and the constant assert in `computer.rs`.
  2. `cargo test -p zeron-ui --lib -- --test-threads=1`, where `computer::host::tests` no longer exists, and `cargo test -p zeron-computer-host` twice in full parallel. If `crates/ui`'s copy was flaky before the move, it was the same tracing cause.
  3. `cargo build` in `apps/zgx` on the Mac: the new macOS dependency compiles zeron-rpc and zeron-sync there. Decide whether to align the 12 lock versions that differ from the root's (`rand 0.8.8`, `generator 0.8.12`, `twox-hash 2.1.5`, `windows-* 0.100.0` and others) with `cargo update -p … --precise`.
  4. Consider moving `CUA_HOST_CALL_TIMEOUT_MS` and `COMPUTER_USER_INTERACTION_QUIET_MS` into `zeron_proto::computer`, so the mirror and its assert can go. That touches `crates/engine` and `crates/proto`, outside this brief.
- **U25-M25 v2 bless.** Nothing to bless for part 2.

## U26 Inbox and trimmed Tasks (from u26-report.md)

- **U26-M1 mockup beside the build, both themes.**
  1. Open `.maestro/topic/zgx-port/mock/tasks-inbox.html` in a browser at 1440×900, Dark, then Light.
  2. Seed zgx Dev 60: `ZERON_ZGX_MOCK=1 ZERON_ZGX_MOCK_TASKS=40 target/debug/zeron app launch --zgx --mock --n 60`.
  3. Shoot Tasks (List), Tasks (Kanban), a task's card, the Inbox and quick capture (⌘⌥N) in both themes: `shots/u26-m1-{tasks,board,card,inbox,capture}-{dark,light}-{mock,zgx}.png`.
  4. Name every difference in layout and words.
- **U26-M2 side by side with gpui `Zeron Dev 72`, Tasks and Inbox.**
  1. Seed gpui Dev 72 with the same tasks: mock harness only, created through the gpui add row, no Start.
  2. Shoot both apps at 1400×900 and 1100×800, in both themes.
  3. Sample these colours in both apps:
     - the row hover wash, and a row's selected wash (gpui `wash(0.08)`)
     - the check ring (`text_faint`) and its done fill (accent)
     - the overdue red
     - the New tag
     - the column dots (To do, Working, Needs you, Done)
     - the board card fill and edge
     - the card's glass (gpui frost 24 radius)
     - the Inbox tile fill (gpui `TILE_RADIUS` 16) and the banner's Open fill (accent 12 %)
  4. Name each difference and fix ours where the cause is ours.
- **U26-M3 quick capture's key from anywhere.**
  1. On Dev 60, type in a chat's composer, then press ⌘⌥N. The capture should open with the keys in it.
  2. Type a line and press Enter. The capture closes, the toast says "Added to To do: …", and the composer has the keys again with its draft intact.
  3. Repeat with Escape: nothing is saved and the keys go back.
  4. Check whether ⌘⌥N clashes with anything on macOS (it types "˜" with Option alone).
  5. Time a keystroke to the open card.
- **U26-M4 frames.** On Dev 60:
  1. `zeron app frames` over 10 s idle on Tasks, the board and the Inbox. Each must be 0.
  2. With 1,000 tasks (`ZERON_ZGX_MOCK_TASKS=1000`, fresh data dir), frames and p50/max frame time while scrolling the list to the end and back.
  3. Compare with gpui Dev 72's Tasks at 1,000.
- **U26-M5 card motion and feel.** Open and close the card by click, Escape and a press outside, 10 times. Compare its slide (200 ms in from 28 pt, 140 ms out) and glass with gpui's (`PANEL_SHIFT_IN` 28, out 20). Judge by hand whether the backdrop press feels right.
- **U26-M6 images on a task.**
  1. On Dev 60, open a task's card, press ＋ Add image and pick two PNGs and a JPG. They upload and their thumbs show on the card, the row and the board card.
  2. The lightbox opens from each thumb, with ← → between them.
  3. Remove one with ×.
  4. A picture that fails to load shows the gallery glyph and "This image could not be loaded".
  5. Picking a non-picture shows nothing in the filter. A failed upload toasts "Couldn't add …".
- **U26-M7 Start and assign on a live mock engine.**
  1. On Dev 60, which has the mock harness and no real model, create a task and press Start (⌘↩).
  2. A new mock chat starts with the task, the row reads Working and then Ready for you, and nothing opens.
  3. On another task, choose Thread, `@` a mock chat, and press Send task. The chat gets the task and the window stays on Tasks.
  4. Link only links without sending. Unassign unlinks.
  5. Read the chat's harness before Start: `mock` only.
- **U26-M8 `@` task rows.**
  1. In a chat's composer type `@`, `@ren`, and `@task ren`.
  2. Shoot the Tasks heading, the row glyphs, and the column word with the project.
  3. Pick a task. Shoot how `[title](zeron-task:<id>)` reads in the draft against gpui's title chip; zgx draws no inline chip.
  4. Send it to a mock chat, and check that the agent sees the link.
- **U26-M9 v2 bless.** Run `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` after reading the two v2 diffs below.

After review:

- **U26-M10: a press outside the card, real popups.**
  1. On Dev 60, open a task's card.
  2. Press the title bar's empty area. The card should close. The tests could not press there, because the drag region takes the press.
  3. Open the card again, open Due and Project (real popup windows) and the ⋯ menu, and pick from each. The card should stay open.
  4. Press a sidebar row. The card closes and the chat opens.
- **U26-M11: the new toasts, both themes.**
  1. On Dev 60 with `ZERON_ZGX_MOCK=1`, start a task on a project of another device to get the engine's refusal.
  2. Add 13 images to a task.
  3. Shoot both toasts in Dark and Light.

## U27 remaining pages (from u27-report.md)

### Part 1: Settings

- **U27-M1: Chat and General against gpui.** Dev 60 (`zeron app launch --zgx --mock --n 60`) and gpui `Zeron Dev 72`, both themes, window 1200 x 900 and 760 x 900. Open Settings > Chat and Settings > General on each; save `shots/u27-chat-{zgx,gpui}-{dark,light}.png`, `u27-general-…`. Compare row order, section titles and the summary line; sample the card fill under "Composer" on both.
- **U27-M2: Appshots page and Preview.** Dev 60, Settings > Appshots: shot `shots/u27-appshots-zgx.png` against gpui Dev 72's. Turn Capture Appshots on: the Enable row says "Listening: press ⌃⌥Space to snap"; change Destination: its reset glyph shows; Restore defaults returns all four. Press Preview: the capture sound plays once (hearing check), same sound as a real capture.
- **U27-M3: Tools page.** Dev 60, Settings > Tools, against gpui's Settings > Tools: shot both, both themes. Name the hero art difference (no wires). Open Threads: mono tool names, switches; turn `read_thread` off and see `wait_thread` (or the real dependent) say "Off while read_thread is off"; turn it back on. Engine on the Dev only: this writes the Dev engine's tool settings.
- **U27-M4: Experimental on a Mac.** Dev 60 on the Mac (the Jev source row shows only there): Settings > Experimental against gpui's Lab > Experimental. Pick Jev · TypeSafe, copy the dummy text `sk-dev-test` and press Paste key: "Key saved in the Keychain."; then Remove key. Dev engine only (its own Keychain account); never a real key. Shot both.
- **U27-M5: Predictions rows.** Dev 60, Settings > General > Predictions against gpui: shot with predictions off and on (Agent, then Custom API). Do not type in a chat while predictions are on with a real harness (a prediction runs the agent's cheapest model); turn them off after the shot, or only use a mock chat.
- **U27-M6: Pause animations in background, frames.** Dev 60 with a mock chat that is working (mock recipe), Pause animations in background on: focus another app, `zeron app frames --target "Beta Dev 60"` over 10 s must read 0 while the working row would animate; off, the same reads its animation's frames. Compare gpui Dev 72 with its switch on.
- **U27-M7: carried settings.** A fresh `target/zgx-dev60` data folder whose engine `ui-settings.json` has `composerSendBehavior: "mod-enter"`, `followUpBehavior: "steer"`, `switcherWindow: "hours12"`, `filesAutosaveEnabled: true`, `soundCompletionEnabled: false`, `appshotDestination: "last-session"`, `transcriptWidth: 736`, `reduceMotion: "on"`, `pauseAnimationsInBackground: true`: first launch shows each on its page (Chat, General, Files, Notifications, Appshots, Appearance). Then change one here, relaunch, and see yours kept.
- **U27-M8: the Mac's full run.** Rerun `cargo test --test archived_list` and the full UI suite on the Mac; `a_rows_wash_runs_edge_to_edge_in_its_card` is expected red until its row lookup is scoped (above). Also look at Settings' list at 900 tall: Archived and About now need a scroll to reach, which a gpui user doesn't (gpui folds its groups).

### Part 1b: Settings, the rest

- **U27-M9: scheme cards.** Dev 60, Settings > Appearance, both themes, 1200 x 900 and 760 x 900, against gpui Dev 72's Appearance: shot `shots/u27b-scheme-{zgx,gpui}-{dark,light}.png`. Choose Dracula for dark on Themes, back on Appearance: the Dark card's small window is Dracula's. Sample the card fill and the ring against gpui's.
- **U27-M10: theme library.** Dev 60, Settings > Themes > Import theme: Browse… a copy of `apps/zgx/ui/tests/fixtures/themes/Harbor Night.json` in `~/Downloads`, Link to source, Import selected. Edit its `editor.background` on disk, ⋯ > Reload: the window changes. Break the file, Reload: "Using last known good · …", the colours stay. Reveal opens Finder at the file. Review mapping: shot the dialog against gpui's mapping review. Duplicate as editable: a file under the Dev's data `custom-themes/`. Shots of the dialog and the menu, both themes.
- **U27-M11: Routing.** Dev 60 (mock engine), Settings > Routing against gpui Dev 72's Agents > Routing, both themes, 1200 x 900: shot both. Route worker to Codex, a model: the quota bar and line show what the Dev engine's PreviewRoutes says (no real run). Check the select menus' detail lines and the stepper.
- **U27-M12: auto-resume, live.** Dev 60 against its engine: Settings > Providers shows the switch with the engine's value (`settings.auto_resume`'s stream read); flip it, quit, relaunch: kept. Pick another device: the row goes.
- **U27-M13: Cloud on and off.** Only if Reina wants a switch: gpui's Cloud row turning Cloud off (deletes sandboxes) needs a real account; not to be run without Reina.
- **U27-M14: updates.** On the Mac, gpui's Settings > Updates (Automatic updates, Update everything, Agent CLIs, Devices list) against zgx's About & updates and Providers' cards; Reina to say whether zgx should have the automatic switch (today off on purpose).

### Part 2: Palette, shortcuts and menus

- **U27-M15: the real keys.** Dev 60 (`zeron app launch --zgx --mock --n 60`), a mock chat open, its composer focused. ⌘K: the palette opens, its field focused; type "tidy", Esc once: closed, and a letter typed lands in the composer. Again with a sidebar row clicked first: Esc gives that row the keys. ⌘K then ⌘2: the Sessions scope, the window stays on its chat; palette closed, ⌘2 jumps to the second session. ⌘, twice: Settings, then back to the chat. Also ⌘U (a wallpaper), ⌘; (side chat on a browser tab), ⌃Tab held (the switcher), ⌘W (the tab cascade), each against gpui Dev 72. Rebind New chat to ⌘⇧Y in Settings → Shortcuts: ⌘K's New chat row shows ⌘⇧Y; rebind Search: the field's cap follows.
- **U27-M16: palette drag.** Dev 60 with two mock chats A and B, A open. ⌘K, type B's title, drag its row: the palette goes, the row's preview under the pointer. Drop on A's composer: a chip for B, the palette stays closed. Again onto the split's edge: B opens beside A. Again, let go over the sidebar's empty foot, then again pressing Escape mid-drag: each time the palette is back with B's title typed and its field focused. Compare gpui Dev 72's palette drag (memory `zeron-palette-drag`); shot the preview against the sidebar row's, both themes.
- **U27-M17: Edit menu.** Dev 60's menu bar: Edit after File with Undo, Redo, Cut, Copy, Paste, Select All, then Find. In the composer: type, ⌘A, ⌘X, ⌘V, ⌘Z, ⇧⌘Z work, and each menu item does the same; in a focused terminal ⌘C copies (no interrupt); in the code editor its own undo. Against gpui Dev 72's Edit menu. A test plugin asking `cmd+c`: its Plugins row says the key is Zeron's (Copy).
- **U27-M18: palette looks.** Dev 60 and gpui Dev 72, both themes, 1200 x 900: ⌘K's field cap against gpui's; type "follow": the "In Settings" section with "Follow-up behavior" and its "Chat · Composer" hint; Enter lands on the row, lit. Shots `shots/u27c-palette-{zgx,gpui}-{dark,light}.png`; sample the cap's fill and the hint's ink against the Files rows'.

### Part 2b: Mount cost and part 2's reds

- **U27-M19: Settings and ⌘K open, cold.** Dev 60 just launched, a mock chat open. ⌘, : Settings shows General at once, no empty page first (record `zeron app frames` over the open, and a shot `shots/u27d-settings-cold.png`); click each page down the list once: each shows filled on its first frame. Quit, launch again, ⌘K at once: the open animation runs without a hitch (frames over 1 s against a second ⌘K after Esc); type "follow": "Follow-up behavior" under In Settings. Then 10 s idle: 0 frames.

### Part 3: PR and Git

- **U27-M20: the comment card.** Dev 60 (`zeron app launch --zgx --mock --n 60`), a mock chat in a scratch git folder with one modified file, its panel's Changes tab; gpui `Zeron Dev 72` on the same folder's Changes pane. Leave a comment on a line and one on a range (drag the +): a chip each on the composer, a card each under its last line. Shot `shots/u27e-card-{zgx,gpui}-{dark,light}.png` at 1200 x 900 and in a side pane. Compare: the card's band against gpui's (gpui: ink 0.05 wash and a 35% accent bar; zgx: hairlines, no wash), the location chip, the note's ink, Edit and Remove fading in under the pointer on both (gpui: a bare pen and close-circle at 12 px; zgx: the comment actions group's 24-point buttons on a chip fill): name the size difference. Edit: the writer opens with the words, Save changes the chip's words; Remove: chip and card go. Point at a chip: its lines light, as before.
- **U27-M21: the board's head and refusals.** On the Mac with gh signed in as Reina (read-only calls only), Dev 60's Pull requests page on a project with open pull requests, beside gpui Dev 72's. Shot both heads: the count beside the title (size and ink against gpui's 13 px muted). Hover Refresh: "Loaded just now · Refresh pull requests"; wait two minutes: "Loaded 2m ago …". Press Refresh: the ring stands in the button while it asks. Wait 20 s, turn Wi-Fi off, press Refresh: the rows stay and the toast says "Couldn't refresh pull requests. Showing the last loaded results."; with Wi-Fi still off press Load N more (on a repository with more than 30): the rows stay and the button says Try again. Type a word: "N of M pull requests" under the card.
- **U27-M22: the viewer's new parts.** Dev 60 on a pull request of a scratch repository Reina owns (never zeronsh/zeron: Reina has read only there, memory `zeron-pr-page`), against gpui Dev 72's detail. Copy link: the glyph turns to a check for 1.5 s, the clipboard holds the URL. Summary's Checkout section: shot it (the command is not mono yet: say whether it should be); Copy checkout command: the clipboard holds `gh pr checkout N --repo owner/name`. Merge button: the dialog, shot against gpui's `pr-merge-dialog`, both themes; Escape closes it, Cancel closes it; only on the scratch repository press the dialog's merge and see "Pull request merged". Approve on the scratch repository (another account's pull request): "Pull request approved".
- **U27-M23: Git's toasts and keys.** Dev 60, a mock chat in a scratch git folder, Changes tab: stage a file, type a message, ⌘↵: the commit lands and "Committed abc1234 to <branch>" shows; pick another branch from the branch menu: "Checked out <branch>."; New branch: "Created <name> and checked it out."; a new untracked file's Discard: "Delete <name>?" with "It is untracked, so this can't be undone." and Delete. Compare the toasts' place and look with gpui Dev 72's Git page notices.
- **U27-M24: the Code tab's file menu.** Dev 60 on a pull request in the side pane and at the window's width: secondary click on a file row, Copy path, then Copy diff; paste each into a text editor. Shot the menu against gpui's Code tab (Copy path in each file header, Copy diff in its toolbar).

### Part 4: Pages

- **U27-M25: the New chat headline.** Dev 60 (`zeron app launch --zgx --mock --n 60`) on a new chat in a project, beside gpui `Zeron Dev 72`'s, both themes, at 1200 x 900, 900 x 700 and 1512 x 949, with and without a wallpaper (Settings > Appearance). Shot `shots/u27f-headline-{zgx,gpui}-{dark,light}.png`. Compare: the words' size (30) and ink, their foot's gap to the pill (gpui 46 over the pill's top: 18 plus the 28 of chips), centring over the composer, the place as a long draft grows (its top stays); send a mock prompt: the headline goes as the composer slides (160 ms fade; gpui fades with the new-thread chrome). zh-Hans: "我们来做点什么？". 10 s idle on the new chat: 0 frames.
- **U27-M26: the project picker's list.** Dev 60 with 12 or more projects (rpc seed), the project chip's list against gpui's: rows, search, None and New project under the rule, the list's height before it scrolls (gpui 152) and its scrollbar. Shot both.
- **U27-M27: the wallpaper rows.** Dev 60 and gpui Dev 72, the same picture. (a) Appearance > Effect ASCII, light theme: shot `shots/u27f-ascii-light-{zgx,gpui}.png`, dark parts dense with glyphs over a light picture in both; then dark theme, the same. (b) Frost material on: sample the hero's mean colour on both (gpui 0.84 opacity). (c) Inset card on and off: the band under the tab strip, sampled at x = 600 top row. (d) Chat background on (Hero): send from a new chat, record `zeron app frames` over the send and a slowed look (FADE at 2 s in a scratch copy): the hero leaves as the chat's layer comes, no dark frame between. (e) Quit, launch cold onto a new chat: the picture is there on the first drawn frame (no pop).
- **U27-M28: the Skills page and its dialog.** Dev 60 on the Mac, where `ListSkills` finds the real `~/.claude/skills`, `~/.agents/skills` and `~/.codex/skills`, beside gpui Dev 72's Skills page. Shot the page at 1200 x 900 (two columns) and 700 wide (one), both themes: `shots/u27f-skills-{zgx,gpui}-{dark,light}.png`; compare the card fill (gpui block fill wash 0.045, hover 0.08) and the tile's ink (#c4b4ff / #7f22fe), the filter row against gpui's sidebar list (the zgx default), counts per agent equal to gpui's. Click an agent: the grid fades (150 ms). Open a skill both load: badges, `~/…` path, SKILL.md rendered; shot the dialog against gpui's. More: Open opens SKILL.md in the default editor, Reveal in Finder shows its folder, Copy Markdown puts the file on the clipboard with the toast. Turn Use this skill off, type `$` in a mock chat's composer: it isn't offered; on again: it is. Uninstall only on a scratch skill folder made for the check (`mkdir -p ~/.claude/skills/zgx-scratch && printf -- '---\nname: zgx-scratch\ndescription: scratch\n---\n# Scratch\n' > ~/.claude/skills/zgx-scratch/SKILL.md`): Move to Trash puts it in the Trash, the card goes. Try now on a skill: a new chat on its agent with `$name` in the draft; do not press Enter (a real agent would run). Escape order: menu, question, dialog. 10 s idle on the page and with the dialog open: 0 frames each.
- **U27-M29: the Usage page's summary and axis.** Dev 60, Settings > Usage, beside gpui Dev 72's Usage page, both themes, 30 days in dollars then tokens. Shot `shots/u27f-usage-{zgx,gpui}-{dark,light}.png`. Compare: the 36 headline, the caption, each agent's row (dot colour: Claude #d97757, Codex the text's, Grok grey; its mark; sessions; share line), the axis labels and gridlines against gpui's (the same round steps), the x labels (first, middle, last); press Refresh: the button dims while it reads. Name the remaining difference: bars against gpui's curves.
- **U27-M30: usage asked again after a turn and at a reset.** Dev 60 with a Claude login present on the Mac (read-only usage probes; no model run): send one prompt in a mock chat; within 10 s the Dev engine's log shows `ListAgentAccounts` with `forceUsage: true` (5 s after the turn), and none for a second mock turn within the next 60 s; with an account whose 5-hour window resets in the next minutes, a forced `ListAgentAccounts` about 3 s after its `resetsAt`, the rail ring dropping as gpui's does.

### Part 5: Dialogs, toasts, links, updates and intros

- **U27-M31: Check for Updates… in the menu.** Dev 60 (`zeron app launch --zgx --mock --n 60`): File > Check for Updates… is there (under Settings); choose it: the dialog opens in Checking for updates…, Cancel puts it away. Give it a key in Settings → Shortcuts and press it. Compare with gpui Dev 72's Zeron > Check for Updates… and name the menu difference.
- **U27-M32: the update prompt, look and flow.** Dev 60 and gpui Dev 72, both themes, 1200 x 900: the prompt in each state (seed `about` with the Dev's stub or a dev feed only; never a real download in a Dev): Checking, Couldn't check (network off), up to date, available. Shot `shots/u27g-update-{state}-{zgx,gpui}-{dark,light}.png`; compare the card width, the title and body sizes, the buttons' order and tones. Then on a Beta build only if Reina wants it: the live flow (available → Update → Hide → ready → Restart to update) against a scratch release, never the shipping app.
- **U27-M33: Devices under About & updates.** Dev 60 signed in on an account with two or more devices (Reina's own, read only), Settings > About & updates > Devices beside gpui's Settings > Updates > Devices: rows, the status words and their colours (Up to date in the success ink), Cloud's left out. Shot both, both themes.
- **U27-M34: the error chip's copy.** Dev 60 with a mock chat whose turn fails (mock recipe's error), the chip beside gpui's: the 20 pt glyph at the header's end, its hover wash, the tooltip "Copy message"; press it and paste. Shot both, both themes.
- **U27-M35: deep links.** Dev 60 just launched: `open "zeron://open/chat/<a real chat id>?workspace=<this workspace's locator>"` as the window comes up: the chat opens once the chats are there; the same id with another workspace: the toast; a made-up id: "The linked conversation was not found"; `open "zeron://open/chat/x"`: "That link can't be opened · missing workspace locator". Compare gpui's toasts (Info).
- **U27-M36: a file outside the folder.** Dev 60, a mock chat whose reply links `/etc/hosts` (and a tool row naming it): click it: the panel shows it with "Read-only: outside this chat's folder.", typing does nothing, Cmd+S says nothing to save. Shot beside gpui's read-only row.
- **U27-M37: toasts behind another window.** Dev 60: copy a session's link (a toast), switch to another app for 6 s, come back: the toast is still there and goes 4 s later; compare gpui.
- **U27-M38: types and cold opens with the lazy index.** On the Mac with luau-lsp: `cd apps/zgx && zgx check ui`: no new error against `f85f9dc` (ds/init's `typeof(all())`). Then Dev 60 (a release build, 50 ms calls) cold: open the panel (⌘R), a diff with review comments, Settings > each page, a Skills dialog, the model picker, within the first seconds after launch: no "script exceeded its time budget" in the Dev's log; `zeron app frames` over 10 s idle after launch: 0 (the warm-up draws nothing).

### After review (u27-review.md)

- **U27-M40: GitHub buttons keep the keys.** Dev 60 with the GitHub plugin on, a project with pull requests (mock `gh`). Board: Tab to Refresh, press Space. The ring shows inside the same button, and once it loads the focus ring is still on Refresh (`zeron app` tree: the button `focused` before and after). Rest the pointer on Refresh for over a minute: the tooltip changes "Loaded just now" to "Loaded 1 min ago" without flicker or missing a hover. Viewer: Tab to Copy link, press Space. It reads "Link copied" with a check, then "Copy link" again after 1.5 s, focused throughout. Shot the ring inside the button against the old 32-point ring, both themes.
- **U27-M41: Themes on an old host.** Hot-load this tree's `ui/` onto a host built before part 1b (Dev 60 or 61 as NOTES has them). Settings > Themes > Import theme > Browse… a VS Code theme `.json`: it comes in as a copy and the dialog closes. Its menu has Rename and Remove, and no Review mapping, Duplicate, Reload, Reveal or Unlink. No runtime error in the Dev's log.
- **U27-M42: a side chat's `zeron://` link.** Dev 60 with a mock chat that has a side chat: copy the side chat's link (its menu's Copy link), open it from another app. The parent opens with the side chat in its panel, and no "not found" toast. Compare gpui Dev 72.

## M138 upstream v0.2.138 merge (from up138-report.md, up138-settle-report.md)

Dev 64 (`zeron app launch --zgx --mock --n 64`, isolated per AGENTS.md), mock chats only, beside gpui `Zeron Dev 72`; shots to `.maestro/topic/zgx-port/shots/m138-*`, both themes, 1200 x 900 unless said.

- **M138-M1: the composer and footer.** A new chat and an existing mock chat: the pill (+, mic, Send), access chip, place line `device › project › branch`, model chip with the ring. Shots `m138-composer-{new,existing}-{dark,light}.png`, against upstream's own build of v0.2.138 where available (gpui Dev 72 for the habits). Check type to focus, paste at once, no jump as the footer changes.
- **M138-M2: Work in and branch search.** The place line's Work in panel and branch search on a git project with 3 branches and a worktree; the ASCII empty state on a project with no branches matching. Shots `m138-workin-*.png`.
- **M138-M3: the model chip opens the U18 picker and slider.** Press the model chip, pick a model, move effort; keys return to the draft on close (U18-M7's timing). Shot `m138-picker.png`.
- **M138-M4: the update stack in the top bar.** Seed `about` with the Dev stub feed (never a real download): the update button stands before the panel toggle; Check for Updates… still opens our gpui-style prompt. Shots `m138-updates-{idle,available}.png`.
- **M138-M5: a side chat open.** A side chat on a mock chat: its composer (upstream's footer, one row), its panel tab's Working dot while a mock turn runs. Shot `m138-sidechat.png`.
- **M138-M6: Organize Inbox and the Inbox page.** Sidebar in Organize Inbox (Working, Settled shelves) and the rail's Inbox page; no Activity view offered anywhere (sidebar menu, Settings, ⌘K). Shots `m138-inbox-{sidebar,page}.png`.
- **M138-M7: idle frames.** `zeron app frames` over 10 s idle on a mock chat at rest and on the new chat page: must be 0; then during one mock turn, against Dev 60 on `5d6c083fa` (the base). Write both numbers.
- **M138-M8: the new project palette.** Rail New chat with no project, Add a project: upstream's palette, a typed folder path, Ctrl+Enter adds it (the cloud proved this flow on Linux under Xvfb: `cloud/DRIVE.md`); a real Finder drop (U13's drop is gone with option A: confirm nothing else regressed). Shot `m138-addproject.png`.
- **M138-M9: iOS build.** `scripts/ios/build-core.sh` then an Xcode build of the app for the simulator: the merge regenerated `Core/Generated/zeron_core.swift` from the host dylib, not the iOS-sim library, and resolved the Swift by reading only (`up138-crates-report.md` "iOS"). Risk in `SessionListController.swift` and `AppModel.swift`. Then the Activity mode toggle (`activityOn`) and the fork's Organize side by side in the simulator.
- **M138-M10: Android build.** `./gradlew assembleDebug` in the Android project: the merge was resolved without a Gradle build (`up138-crates-report.md` "Android"). Then open the session list on an emulator: Waiting reads as Working.
- **M138-M11: crates on the Mac.** `cargo test -p zeron-ui --lib -- --test-threads=1` and `cargo test -p zeron-engine` with the Mac's load: the four load flakes the crates lane saw (`up138-settle` "Root crates") should be green; `agent_context_budget` is red on main too (stale JSON, 56160/1305 against 55063/1309): Reina decides a reviewed re-bless.
- **M138-M12: both suites on the Mac.** `zgx test ui` and `cargo test --no-fail-fast --tests` from `apps/zgx` at the settle commit, against the Mac's main before the merge (1396 passed / 4 failed): every red not on the Linux-only list gets a reason.
- **M138-S1: the session hover card after the settle's fix.** Dev N, the many-sessions mock seed. Rest the pointer on a sidebar row until the card shows, then move straight to the next row: the old card fades where it stood, the new one stands beside its own row, not offset. Then split two chats (drag a row to the page's right edge) and hover the sidebar's edge at its top, middle and bottom: the column-resize cursor each time. Save `shots/up138s-hover-card.png`.
- **M138-S2: a working side chat's tab.** Dev N, a mock chat with a side chat whose turn runs (mock "long" script). The panel tab shows gpui's 7-point Working dot on the badge's corner and upstream's state mark at the tab's end; Reina decides whether both stay. Save `shots/up138s-lane-tab.png`, sample the dot against `$zeron.status.working`.
- **M138-S3: the mention popover habits.** In a mock chat type `/re`, click the transcript: the popover should close (U27e fixes it; confirm). Type `/re`, click `/review` with the mouse, press ←: the caret moves in the draft (U27e; confirm).

## U27a deck 1B (from u27a-report.md)

- **U27a-M1: folded line, both themes, beside gpui.**
  - zgx: Dev 60 (`zeron app launch --zgx --mock --n 60`), with its engine started with `ZERON_MOCK_TODO=1 ZERON_MOCK_DELAY_MS=700`. In a mock chat, send "hello mock", then queue "Then update the changelog" and "Run the tests again" during the turn. Shoot the composer, `shots/u27a-folded-{dark,light}.png`.
  - gpui: Zeron Dev 72 with two queued messages and the todo panel; gpui has no deck. Save `shots/u27a-gpui-queue-{dark,light}.png`.
  - Sample the deck pill's glass against the Scroll to end pill's (they should match: both use `glass.style(…, "menu")`), and the text ink of "2 queued" against the tertiary "·".
- **U27a-M2: open Queue and Plan tabs against gpui's rows and todo panel.**
  - Dev 60, same chat. Open Queue, then Plan. Save `shots/u27a-open-queue-{dark,light}.png` and `u27a-open-plan-{dark,light}.png`.
  - Compare against gpui's queue rows (queue.rs: 32 rows, 12.5 text, 72-wide primary action) and todo panel. Sample the row hover fill and the tab thumb (`$zeron.composer.deck.thumb`).
  - Hover a row: Edit appears. ✕ is at .72 at rest.
  - Name the differences: the "1." number column, Edit under the pointer only, ✕ glyph in place of the trash.
- **U27a-M3: pill row and deck pill stacked.**
  - Dev 60, a chat with a running background shell and subagents (a mock seed with `ZERON_MOCK_BACKGROUND`, or the U17 recipe) plus two queued messages, at 1200 × 900 and at 760 × 900. Save `shots/u27a-stack-{wide,narrow}-dark.png`.
  - Check: no overlap; the Agents tiles, ? Waiting and Shells are unchanged; the Waiting card opens above the raised row.
  - Feel: the row's 36 pt rise eases (180 ms) as the first message queues and as the deck opens or folds; the composer's input does not move.
- **U27a-M4: frames.** Dev 60, deck folded at rest, then the Plan tab open at rest, after the turn ends. `zeron app frames --target "Beta Dev 60"` over 10 s must read 0 each time. Also record the frames during an open or fold. Baseline is the previous commit (no deck: 0 idle). Linux read 0 and 0.
- **U27a-M5: side chat and split.** Dev 60, open a side chat (⌘;) and a split, and queue two messages in each while it works. Check:
  - the folded line fits a narrow composer
  - open rows go to glyph actions (`narrow`)
  - Steer from the side chat's deck
  - Save `shots/u27a-side-{dark,light}.png`.
- **U27a-M6: Steer and ⌘↵ feel.** Dev 60, during a mock turn with two queued messages: Steer row 2 (the turn keeps running), then ⌘↵ with an empty draft (the newest row steers). Steer all with two plain rows and one with a file: the file row stays.
- **U27a-M7: upstream PR #1150 (Steer all), to read on the Mac.** `gh pr view 1150 --repo zeronsh/zeron`. Check whether upstream's Steer all also skips rows with files and needs two or more rows, as ours does (`dock.queue_list` `can_steer_all`), and whether it sits in the header or over the rows.
- **U27a-M8: the pill row rises only where it must, and the conversation makes room.**
- **U27a-M9: notice line under the deck pill.**
- **U27a-M10: side chat and split pairing.**
- **U27a-M11: Edit at rest and the side tab clamp.**

## U27b Review as a built-in plugin (from u27b-report.md)

- **U27b-M1 Header button.**
  1. Launch zgx Dev 60 (`zeron app launch --zgx --mock --n 60`). First set Settings → Code review to Mock.
  2. Open a mock chat in a git project and leave an uncommitted change. Send one prompt; the button shows after the turn.
  3. Shot `#titlebar-actions` in dark and light: `shots/u27b-m1-header-{dark,light}.png`. Compare with mockup section 2 ("◎ Review" beside the header icons) and with Git's `+N −M` toggle beside it.
  4. Sample the label (`$text.secondary`, `$text.primary` on hover) and the hover wash against the panel toggle's.
  5. Check the tooltip reads "Review uncommitted".
  6. Press: "Reviewing" and dimmed. Secondary click: the scope menu, a real popup, captured with popcap. Pick Latest turn and see the menu's check move.
- **U27b-M2 Findings block.** Same Dev:
  1. Run Review with a mock reviewer replying three findings (the fence in `/tmp/cloud/u27b/mock-script.json`, set as the engine's `ZERON_MOCK_SCRIPT`).
  2. Resolve F1 fixed and F3 skipped (`ResolveReviewFindings`, as in the Dev steps above).
  3. Shot the block in both themes: `shots/u27b-m2-block-{dark,light}.png`.
  4. Sample the Bug pill (gpui: danger at 0.14 wash) and the Risk pill (danger at 0.6, never yellow). Sample ✓ Fixed (`$success`) and Skipped (`$warning`) against gpui's `badge_look` from Dev 72's findings card (`ZERON_OPEN_DIALOG=review-findings`).
  5. Check the block's fill (`$surface.raised`) is not milky against the transcript.
  6. Check the window at three heights.
- **U27b-M3 Frames.** `zeron app frames` over 10 s idle with the button and the block shown: must be 0. Then a press through to the block landing, against the previous commit's idle on the same chat.
- **U27b-M4 Built-in switch.**
  1. Settings → Plugins: Review is listed as built-in (U27c draws the group).
  2. Turn it off: the button goes, and the block stays without Fix and Fix all open. On: both come back without a reload.
  3. Reload Zeron: the switch is kept.
- **U27b-M5 Fix to composer.** Fix on one finding gives one comment chip ("1 comment"). Open its list: the finding's `path:line` and "Risk: title". Send, and the agent's turn shows the finding Agent on it while it runs. Fix all open stages only the open ones.
- **U27b-M6 Reload, switch, restart.**
  1. Reload interface (⌘⇧R or the palette): the block stays in place.
  2. Switch to another chat and back: the same.
  3. Quit Dev 60 with the engine kept, then launch again: the block is rebuilt with its outcomes.
- **U27b-M7 v2.** Under the zeron-v2 template, a side chat lane with a review shows its block (RowProps). No v2 file changed.
- **U27b-M8 Auto still reviews with Mock.**
  1. Launch zgx Dev 60 (`zeron app launch --zgx --mock --n 60`). Leave Settings → Code review at **Auto**. Do not set it to Mock: this step proves the fix. Claude Code installed and enabled on the Mac is the case under test.
  2. Make a mock chat with a change in its worktree, and send one prompt.
  3. Press Review. The block's head must read "… · Mock · mock-1" (or "Mock"). No `claude` process may start: `pgrep -fl claude` before and after, compared.
  4. If the engine's note says "Mock is unavailable", stop. Report that the Dev engine lacks `ZERON_HARNESS=mock`; that is the engine row above.
  5. For every other U27b step, still set Code review to Mock first, as a second guard.
- **U27b-M9 Block in a split's other pane after a restart.**
  1. On Dev 60, land a review in chat A.
  2. Split, with chat A in the second pane and chat B in the header.
  3. Quit Dev 60 with the engine kept, then launch it again.
  4. Chat A's pane shows its block with outcomes, without focusing it. Shot: `shots/u27b-m9-split.png`.
- **U27b-M10 Old block during a new run.**
  1. With a landed block, set `ZERON_MOCK_DELAY_MS=20000` on the Dev's engine (or use the 4 s mock script) and press Review again.
  2. The block stays in place: the transcript does not jump, and Fix works.
  3. Shot it while the button reads Reviewing: `shots/u27b-m10-again.png`.
  4. When the run ends, the new block takes the old one's place.
- **U27b-M11 Outdated.**
  1. Commit the chat's worktree after a review with open findings, then end a turn.
  2. Shot the block in dark and light: `shots/u27b-m11-outdated-{dark,light}.png`.
  3. Check the "· outdated" meta, the 0.5 row and "· N outdated" in the head, against gpui Dev 72's findings card (`ZERON_OPEN_DIALOG=review-findings`, its meta at `text_faint`).

## U27d tok/s on the Working row and the ring's card (from u27d-report.md)

U27d-M1, the Working row's look and frames:
- Setup: `zeron app launch --zgx --mock --n 60` with `ZERON_MOCK_USAGE=1 ZERON_MOCK_CHARS=4 ZERON_MOCK_DELAY_MS=20 ZERON_MOCK_REPLY=<about 3,500 characters>` in the engine's environment, on a mock chat.
- Shot the row 6 s into the turn: `shots/u27d-M1-working-row-dark.png` and `-light.png`.
- Expect `Working… 6s · 4x tok/s · 2xx tokens`: tokens and rate in the clock's tertiary ink and size, one gap between them. Sample their ink against the clock's (should match).
- Same turn on gpui Dev 72: compare the rate's position and ink (gpui has no tokens).
- `zeron app frames` during the turn, with and without the tokens: comment out `tokens =` in screens/chat/session.luau `working` to get the without case. Expect the same count within noise.

U27d-M2, the ring's card:
- The mock gives a window only under the compact knob. First run one turn with `ZERON_MOCK_COMPACT=claude` (ring 212K / 1M, persisted in the doc). Relaunch the engine without it, with the M1 knobs, and send one paced turn.
- Hover the ring. Shot `shots/u27d-M2-card-dark.png` and `-light.png` (popcap for the real popup's pixels).
- Expect, under a rule: `Last turn 13 tok/s`, `Output 288 tokens`, `Cache 59:xx left`. Labels tertiary, values primary, rows 22 high.
- Compare the card's fill and edge with upstream's card in gpui (its frame is unchanged, only the part is new).
- Frames: 10 s open (expect about 10), 10 s after it closes (expect 0).
- While a turn runs, the Cache row reads `Refreshing`.

U27d-M3: 10 s idle after a turn ends, 0 frames (Linux read 0 twice).

U27d-M4: the same in a side chat and a split pane. The working row's tokens and the pane's own card (Last turn from that chat) appear; the main chat's card is unaffected.

U27d-M5: the footer has no stats chip at widths 605, 760, 900 and 1100, in a split, and nothing clips in its place.

U27d-M6, mockup copy:
- Reina's mockup writes "1.1k"; the house formatter (`format_tokens`, as gpui's card used) writes "1.1K". I kept "K".
- The mockup's label "Lượt vừa xong" is "Last turn" in en and "上一轮" in zh-Hans.
- Confirm both.

## U27e model chip fit, boundary warning, mention popover habits (from u27e-report.md)

Run each on an isolated Dev bundle (`zeron app launch --zgx --mock --n 60`, or the Dev in BRIEF-COMMON), mock chats only, both themes unless stated. Save each shot under `.maestro/topic/zgx-port/shots/u27e-M<n>-<theme>.png`.

- **U27e-M1, the chip wide and narrow.**
  1. Make a new mock chat.
  2. Pick a long-named model with an effort if the catalog has one (else Mock 1 · Medium).
  3. With the window at about 1400, shoot the composer footer.
  4. Narrow the window step by step until the access chip is an icon, then to the composer's least (a 288 split pane, or the side chat at its least).
  5. Shoot at each step.

  Expect:
  - wide: the chip fits its text, with no clip and no fade;
  - narrowing: the name ends in "…" before "Full access" folds;
  - every width: the effort (for example "Medium") whole, and the ring at its right.

  Sample the effort's ink against the name's: the effort is a step quieter, `$text.tertiary`.
- **U27e-M2, the side chat and a split.**
  1. Open a side chat from a mock chat with the window at about 1000.
  2. Open a split of two mock chats.
  3. Shoot each composer footer.

  Expect "Mock 1 Medium" whole where it fits, never "Mock 1 Mediu", and the access chip folded to its icon rather than clipped. Repeat with the panel opened beside the chat, which narrows the composer at once.
- **U27e-M3, the roll and the footer.** Pick another model from the chip's panel. Watch the name roll, and record frames during the roll with `zeron app frames --since`. Expect the chip to ease once, nothing in the footer to jump, and the frames to stop when the roll ends, back to 0 idle over 10 s. Compare the frame count with the base commit on the same steps.
- **U27e-M4, the log.**
  1. Launch the Dev.
  2. Read its launch log for `boundary.luau:155` and for `page.luau` `#shell-files … zero width`.
  3. Then press ⌘R (Panel) four times, fold and unfold the Sidecar, open a side chat, and open a split.
  4. Read the log again.

  Expect neither line; at the base commit, both are present. Look at the panel's close and open closely: nothing should step at their ends.
- **U27e-M5, mention habits, by hand.**
  1. In a mock chat type `@` and click a file row. Expect the keys to stay in the draft: ← moves the caret.
  2. Type `/` and click a sidebar row or a transcript button. Expect the menu to close, and the click to act.

  Both themes are not needed.

## U27f transcript selection pill (from u27f-report.md)

- **U27f-M1 pill look.** zgx Dev 60 (`zeron app launch --zgx --mock --n 60`), a mock chat with a reply ("hello mock"). Drag over the reply's first line from mid-word to near its end. Shots `shots/u27f-m1-pill-{dark,light}.png`. The pill should be 32 high, 6 under the selection's last line, its right edge at the selection's end, with words of 26 and a hair inset. Sample its fill and edge beside Jump to latest, which uses the same menu glass, and over busy text in both themes. Then turn Settings > Appearance transparency off: the pill turns solid. Name any part that is hard to read ("no hard-to-read transparency"). Then select at the bottom line above the composer: the pill moves over the first line. Then select in a narrow side chat (panel 360 wide): the pill stays 8 inside.
- **U27f-M2 motion.** Same Dev. Run `zeron app frames` during a selection: the pill fades in and rises 4 over 160 ms. Scroll while it shows: it fades out in 90 ms where it stood, with no jump. Select again without clicking elsewhere: the old pill fades as the new one rises. Turn on Settings > Reduce motion: the pill fades with no rise. Record the frame counts beside the Linux numbers (12 for drag plus fade-in, 7 for fade-out). Report the feel to Reina against the mockup `mock/selection-merge.html`.
- **U27f-M3 keys.** After a mouse drag, the pill shows no focus ring. Tab rings Mention, then Add to chat, then Ask in side chat. Enter on Add to chat opens the comment input, focused. Escape puts the pill away and leaves the selection highlighted. Type "a" with the pill showing: "a" lands in the composer, both on the chat page and in a side chat (Ctrl+;), with no character lost.
- **U27f-M4 splits and preview.** Open a split (the tree split) with two chats. Select in the pane that does not have focus and press Mention: the line goes into that pane's chat's draft, its composer takes the keys, and the other chat's draft is untouched. Then press Add to chat there: the badge and chip go on that chat. Open a `.md` in the right pane (Files, rendered), select and press Mention: `> docs/<file>.md: …` lands in the chat's draft.
- **U27f-M5 Mention end to end.** Type "Look at this: why?", click before "why?", select a long reply paragraph and press Mention. The line lands between, with the caret after it. Send on the mock chat. The bubble shows the quote block in full, and the engine's prompt (Dev engine log) has `> Mock 1:` and then the whole passage. Open the same chat in gpui Dev 72: the zgx message reads as a plain `>` quote.
- **U27f-M6 idle.** `zeron app frames` over 10 s idle with a badge and nothing focused, over 10 s with the pill shown, and over 10 s after Escape with the selection kept. All must be 0. Baseline at `3ef8ebb`.
- **U27f-M7 keys after the pill.** zgx Dev 60, a mock chat with a reply.
  1. Chat page. Select in the reply, press Escape, then type "abc" at once: "abc" lands in the composer with no character lost. Do the same after a scroll dismissal, and after Tab to Mention then Escape.
  2. Copy a passage (Cmd+C), select again, and press Cmd+V with the pill showing: it pastes into the composer at once. Do it again after Escape.
  3. Tab to Add to chat and press Space: the comment input opens, and no space is typed in the composer.
  4. Side chat (Ctrl+;): the same three steps; the letters land in the side chat's composer.
  5. Split (two mock chats, a1 focused): select in a1 and press Escape; the focused pane stays a1. Tab to Mention, then Escape: still a1. Then press Add to chat in a1, type "why" and press Enter: the comment gets it, and a1's line gets badge 1.
- **U27f-M8 input method's first key.** Same Dev, Vietnamese Telex.
  1. Select in a reply and, with the pill showing, type "dd": the composer shows "đ".
  2. Repeat after Escape.
  3. Compare with no selection at all (base type to focus). Any difference between the three is the pill's. If all three lose it, that is type to focus's and pre-existing.
- **U27f-M9 a streaming reply.** In a mock chat whose reply streams for a few seconds (the mock harness's long reply), select in an earlier message while the transcript follows the end. The pill goes at once: upstream's "a scroll takes it away", because the follow moves the offset. Show Reina and ask whether to keep this rule or change it to "only a person's scroll", with the pill riding the follow (the review's low 7). Record the choice in DECISIONS.
- **U27f-M10 split Mention.** Split with two mock chats.
  1. Type "hello world" in a1 and click before "world". Select in a1's reply and press Mention: the line lands at the caret in a1's draft, the window composer keeps a1, and a2's draft is untouched.
  2. Select in a2 and press Mention: a2 becomes focused, and the line lands in a2's draft, in the window composer.
  3. Switch back to a1: a1's draft is as left.

## U27c built-in plugins (from u27c-report.md)

- **U27c-M1 The list.**
  1. Dev 60 (`zeron app launch --zgx --mock --n 60`), Settings → Plugins.
  2. Shot dark and light: `shots/u27c-m1-plugins-{dark,light}.png`. Compare with `mock/after-merge.html` section 3: order, words, Built-in tag, switch.
  3. Sample the tag's ink and outline against the version badge, and the row tiles against Git's.
  4. Switch the language to 简体中文 and shoot `shots/u27c-m1-plugins-zh.png`.
- **U27c-M2 Usage off and on.**
  1. On Dev 60, `zeron app mark a`, then turn Usage off: the rail ring and Settings → Usage go.
  2. `zeron app frames --since a` over 10 s idle: must be 0.
  3. Turn it on: the ring is back with no reload (the inspector's `reloads`: none new).
  4. Quit and relaunch Dev 60: an off switch stays off.
  5. Shots `shots/u27c-m2-usage-{off,on}.png`.
- **U27c-M3 Each door, by hand.**
  1. **Review** (set Settings → Code review to Mock first): the header button goes and comes back.
  2. **Appshots:** with Appshots' Enable on, turn the built-in off. ⌃⌥Space captures nothing, Settings → Appshots is gone, and Shortcuts has no Appshot row. On again: the shortcut captures.
  3. **Predictions:** U15's fake local endpoint, with Show predictions on. A ghost text shows; built-in off, it goes, and the engine log shows no further prediction one-shot after a turn.
  4. **Browser annotate:** a browser tab with a page. Off: no Annotate toggle, ⌘⇧I does nothing, the palette has no "Annotate Element", and the View menu item is inert.
  5. **Voice:** off, no mic in a chat's composer and a side chat lane's.
- **U27c-M4 Keep awake.**
  1. Dev 60, with `ZERON_MOCK_DELAY_MS=20000` on its engine. Send on a mock chat.
  2. While it works, `pgrep -fl caffeinate` shows the hold.
  3. Turn Keep awake off: the hold goes within the engine's 30 s tick.
  4. On: it comes back on the next working tick.
  5. Read the Dev's engine `ui-settings.json` (never `~/.zeron`): `keepAwakeWhileWorking` follows the switch.
- **U27c-M5 Frames while switching.** `zeron app frames` across a switch: the knob's slide only, then 0. Compare with the previous commit's idle on the same page.

## U28 Device and Voice (from u28-report.md)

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

## U29 cutover preparation (from u29-report.md)

- **U29-M1: a migrated copy of Reina's real settings opens on a Dev.** Never `~/.zeron` itself; only copies.
  1. `S=/tmp/u29-real; mkdir -p $S/data $S/home`; `cp ~/.zeron/ui-settings.json $S/data/`; `cp ~/.zeron/composer-drafts.json $S/data/ 2>/dev/null; cp -R ~/.zeron/composer-drafts $S/data/ 2>/dev/null` (read only).
  2. Build debug: `cd apps/zgx && ZIG=/opt/homebrew/opt/zig@0.16/bin/zig cargo build` (debug: the switch is read only there). Engine: `cargo build -p zeron --bin zeron-engine` at the root, `cp target/debug/zeron-engine $S/`.
  3. Launch as `scripts/run-zgx-dev.sh` does but with the debug binary and the switch: `env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID HOME=$S/home ZERON_ZGX_SHELL_RUN_DIR=$HOME/.zeron/run ZERON_DEV_APP_NAME="Zeron Beta Dev 61" ZERON_ZGX_ENGINE_PORT=49861 ZERON_ZGX_ENGINE_DATA=$S/data ZERON_ZGX_ENGINE_HOME=$S/home ZERON_ZGX_ENGINE_BIN=$S/zeron-engine ZERON_ZGX_EDGE=http://127.0.0.1:9 ZERON_ZGX_NO_BROWSER=1 ZERON_ZGX_MOCK=1 ZERON_ZGX_MIGRATE=1 apps/zgx/target/debug/zeron-zgx main --inspect 2> $S/app.log`. Never sign in.
  4. Check: `grep migration $S/app.log` (count carried); read `"$S/home/Library/Application Support/zeron-zgx/migrated-from-zeron.json"`: `written`, `no_home`, and `unknown` must be `[]` (an unknown key is a key gpui writes that the table lacks: add its row). Open Settings General, Chat, Appearance, Files, Shortcuts, Appshots, Voice, and compare each value with gpui's Settings (Zeron.app); save `shots/u29-M1-<page>.png` with `zeron app snapshot --target "Zeron Beta Dev 61" --path <abs>`. Confirm `diff ~/.zeron/ui-settings.json $S/data/ui-settings.json` is empty (nothing written back). Quit, relaunch with the same command: no `migration:` line.
  5. With Reduce motion On in Reina's file: the rail shows (the fix above).
- **U29-M2: the cutover feature's identity, a debug build against a scratch engine.** `cargo build --features cutover` (debug). Start an engine by hand on a scratch port and data: `HOME=$S/home ZERON_DATA_DIR=$S/data2 ZERON_IPC_PORT=49862 ZERON_EDGE_URL=http://127.0.0.1:9 ZERON_WORKOS_CLIENT_ID= $S/zeron-engine &` (with a copy of the settings in `$S/data2`). Launch `env HOME=$S/home ZERON_DATA_DIR=$S/data2 ZERON_IPC_PORT=49862 apps/zgx/target/debug/zeron-zgx` (no inspect: the beta reads no arguments). Expect: it attaches (a debug cutover never starts an engine), migrates without the switch (log line, marker under `$S/home/Library/Application Support/zeron/`), About says "Zeron updates itself" only if packaged (here it is not: dev wording) and Version info's Copy says `App: Zeron 0.2.132`. Never sign in; quit both.
- **U29-M3: the packaged identity.** `apps/zgx/scripts/package-zgx-cutover.sh` (ad-hoc signed is enough; a release build: only with Reina's go). Check `plutil -p target/package-zgx/Zeron.app/Contents/Info.plist` (CFBundleIdentifier `sh.zeron.app`, name Zeron, URL scheme `zeron`, LSMinimumSystemVersion 13.0), Finder icon is Zeron's, `open zeron://…` reaches it, a second `open` focuses the one running (single instance), and it attaches to / starts the engine on 27654 with `~/.zeron`. Run it only with Zeron.app (gpui) quit, and only with Reina present: it is the real app and data.
- **U29-M4: a real update.** On the packaged cutover app with an older version in place, Check for Updates… offers the fork's newest release, downloads, Restart to update installs and reopens on it; with `autoUpdate` true in ui-settings.json it downloads by itself and installs on quit; Release notes opens `github.com/ReinaMacCredy/zeron/releases/tag/v<newest>`. Reina's call (it installs over Zeron.app).
- **U29-M5: shots and pixels.** Take U29-M1's Settings pages side by side with gpui's for the same file; sample accent and theme colours; idle `zeron app frames` 10 s on the Dev with a migrated file (expect 0 with nothing focused).
- **U29-M6: the updater on today's feed, no install.**
  1. Launch the packaged cutover app (U29-M3) with `ZERON_AUTO_UPDATE` unset and gpui's `autoUpdate: true`.
  2. Open About & updates and press Check for Updates….
  3. Note what is offered: today it is gpui's next release, which is why the feed must mark zgx builds.
  4. Do not press Download. Wait 2 min: the log has no `updates: … staged` line and About's flow stays idle.
  5. Quit: the log has no `installed … on quit` line.
  6. Reina present; never sign in.
- **U29-M7: the released cutover app owns its engine.** On the packaged app with Reina present (it is the real engine and account):
  - (a) Signed out on a local workspace, sign in. The log says `signed in on a local workspace; starting it again to sync`, and the engine comes back synced.
  - (b) With the app open and idle, replace `Zeron.app/Contents/MacOS/Zeron Engine` with a newer build. Within 60 s the log says `older than the one on disk`, and the idle engine restarts onto the new one. Compare `ps -o lstart -p $(cat ~/.zeron/engine.lock)` before and after.
  - (c) Restart engine from the rail, on an engine the gpui app started: it restarts and is not refused.
- **U29-M8: carried drafts across launches.**
  1. Set up U29-M1 with a real `composer-drafts.json` copy holding at least two chats' drafts.
  2. Launch with `ZERON_ZGX_MIGRATE=1`, then quit without sending. `migrated-drafts.json` lists them.
  3. Relaunch (no `migration:` line): the drafts are back, each once.
  4. Send one and clear another, then quit and relaunch: only the rest come back.
  5. When the last is sent, `migrated-drafts.json` is gone.
  6. Check the marker's `drafts_left` and `not_carried` against Reina's file.
- **U29-M9: the package script's own target dir.**
  1. Note the mtime of `apps/zgx/target/release/zeron-zgx`.
  2. Run U29-M3.
  3. The interface is built at `apps/zgx/target/package-zgx-cutover/release/zeron-zgx`, and `target/release/zeron-zgx`'s mtime is unchanged.
  4. Note the new target dir's size.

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

