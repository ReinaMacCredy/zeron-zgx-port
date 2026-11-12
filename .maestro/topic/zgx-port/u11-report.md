# U11: title bar, chat tabs, navigation

Base: HEAD `2a5d25c98`. Working tree only in this repo, nothing committed. zgx fork moved to `6d20b0de` (pushed to `ReinaMacCredy/zgx`, branch `zeron-fork`, base unchanged).

Layers: **Dev** = running Beta Dev 60 (release binary, `--mock`, 30 chats, dead edge), driven through the inspect socket. **Luau** = `zgx test ui`. **Rust** = `cargo test`.

## Result per section

Usage A and B rows of `### Title bar`, `### Title bar tab strip`, `### Navigation`, after this unit: 69 HAVE, 5 PARTIAL, 7 MISSING. All verdict cells are updated in `SURFACE-CHECKLIST.md`.

Rows left, with the reason:

| Row | Verdict | Reason |
|---|---|---|
| Triage pill, tooltip, tray, hide with takeover (4 rows) | MISSING | U17 owns them. |
| Change counts +N/-N in the panel toggle | MISSING | Needs `apps/zgx/plugins-builtin/git`, outside my paths. See DEPENDENCY_REQUEST 3. |
| Panel focus remembered; closing a panel tab puts focus back (2 rows) | MISSING | Needs `screens/panel/init.luau`, outside my paths. Patch ready, DEPENDENCY_REQUEST 1. |
| Tab leading glyph | PARTIAL | Mark, working ring and grip are there. The computer-use cursor glyph is left: zgx session rows carry no computer presence. |
| Close an empty draft discards it | PARTIAL | `close_draft` keeps a held draft for the next new chat. No sidebar row for it: U12. |
| Lift out 30 below the bar | PARTIAL | Slot closes and the card is held by its top (`left_band`, `lifted_card`). The 160 ms morph is left: `drag_preview` shows in a popup window with no clock. The popup cannot be snapshotted, so the card's paint is not proven by a shot, only its build (150x92). |
| Double-click a seam; Seam drag past a limit | PARTIAL | Panel seam done (`page.luau`). Sidebar seam needs the rest of `ds/sidebar.luau`, patch ready, DEPENDENCY_REQUEST 2. The panel's bounce moves by a transform, not layout. |

## Per feature

| Feature | What changed | Proof | Layer |
|---|---|---|---|
| Each opened chat stays a tab (Dia) | `split.luau`: a focused chat with no tab gets a new leaf at the end; `add_tabs`, `drop_lone`, `set_order`. `tab_rules.luau`: seed, run-start edges, prune | Tests "each chat opened keeps its tab", "a chat starting a run"; 29 tabs in order across a relaunch | Luau, Dev |
| Tab status and face | `session_tabs.luau` `lead`, `corner`, `tree_badge`, `pen`; `sessions.rs` row fields `preview`, `tree` | Tests "a tab's corner", "wears how far ahead" | Luau, Rust build, Dev |
| Title size | Tabs and draft tab at `$font.size.sm`: 12 at the default text size, as gpui's `px(12)`, and scaling with Reina's text size. `xs` is 11 and cut "Tab chat 23" | `u11-side-top-*`: "Tab chat 23" fits and reads | Dev |
| Close rules | `close`, `neighbour`, `shell.close` (home too, never the window from a chat), menu rows Close others, right, left, idle | Tests "closing a tab goes to the next", "Close tab", "Close others", "Close to the left", "Close idle tabs"; `cmd+w` on the draft on Dev | Luau, Dev |
| Drag | Rider tab, slot closes, width frozen, 150 ms sibling slide; let go off the strip restores the order (`landed`) | Test "reorders by a drag"; pointer tape: tab w 144 frozen, out: slot 0, let go off strip restored. `u11-drag-riding.png`, `u11-drag-lifted.png` | Luau, Dev |
| Open and close motion, overflow | `SLIDE`, slot animation, `bands` edge fades, keep-selected-in-view | Test "each tab opened is in view"; two fingers across the strip: offset 2005 to 2085, no history step; frames below | Luau, Dev |
| Selected tab joins the card (U10's Tab bar shade row) | `folder_tab.luau`: folder shape by layer shader over the art, `window_x`, stroke canvas | `u11-side-*` framed and Off, Dark and Light | Dev |
| New tab, draft tab | `titlebar-new-tab`, `top_bar.new_tab`; `DraftTab` | Test "Back and Forward stand over the page"; `u11-draft-tab.png`; draft tab on `cmd+n` | Luau, Dev |
| Ctrl+Tab switcher | `switcher.luau`: recent order, thumbnails (40 kept at 440 px), card without a picture, foot, recency window, cap, cycle tabs; Settings > Shortcuts section | Tests "Ctrl+Tab held up", "each press moves on", "a click on a card goes to it", "the cards' order". On Dev with the new `key "hold ctrl"`: cards, highlight 2, then 3, release lands on the third, cards gone. `u11-switcher.png` | Luau, Dev |
| Back and Forward, page enter | `route.stepped`, `page.luau` effect: 32 px + fade, 260 ms outQuint; reduced: fade 150 | `cmd+[`, `cmd+]` on Dev; focus lands in the composer | Dev, Luau |
| Draft in history | `home` is the entry, zgx has one canvas draft | `cmd+n`, a chat, `cmd+[` lands on the canvas with draft tab; swipe tape same, forward returns | Dev |
| Two-finger swipe and edge pill | Fork `on_swipe`; `swipe.luau` (Pill, haptic, watchdog); `swipe_tracker.luau` (ARM 110, Zeron's numbers) | Tape: slow 60 stays; held 60 center 37.05 lit 0; past arm 49.2 lit 1; far 53.998; commit back; forward returns; nothing to go to: center 2.6, way -1, no step; flick commits. Tests in `swipe.test.luau`, `navigation_swipes.rs`. `u11-pill-track/armed/peek.png` | Dev, Luau, Rust |
| Title bar | `ds/title_bar.luau` `wordmark`, `new_tab`, `nav_left`, `#titlebar-nav` row; `options_x` at the sidebar's end | Tree on Dev: toggle 88, wordmark 122, Back 301 | Dev |
| Full screen | `follow`, `nav_closed_up` | `AXFullScreen` on Dev 60: toggle 88 to 12, wordmark 122 to 46. Sidebar closed: Back 120 to 54, tabs start 208 to 142. And back. `u11-zgx-fullscreen*.png`, `u11-zgx-window-closed.png` | Dev |
| Focus after a move | `refocus.luau` | Test "a step back lands in the composer", "leaving settings"; click on chat text: focus none, a letter goes to the composer | Luau, Dev |
| Panel seam | `panel_most`, `panel_bump`, `ds/motion.luau edge_bounce`, double click | Luau test "the panel's seam double-clicked"; Rust `the_panels_edge_run_into_its_limit_gives_a_little_and_comes_back`; on Dev, drag to 924 wide, double click back to 612 | Luau, Rust, Dev |
| Title bar drag and double click | `#shell-drag`, and `window_drag` on the strip band | Rust `the_title_bar_moves_the_window_across_its_width` (every point on the bar but the controls and tabs, in four states); `a_double_click_on_the_strip_asks_for_the_title_bars_double_click`. The library's native handler then follows the system setting; that last step is not driven | Rust |
| 6-pane split with tabs | Split tree kept, one strip tab per tree | `session_tabs` tests with splits; `panel_corner` | Luau |
| `inset.bg` | Same as `framed_bg` (dark `{zeron.window}`, light over raised), so an Off card is no longer lighter than gpui's | Off card low dark 19 before, 14 now, gpui 13; light 245 before, 253 now, gpui 255 | Dev |

## gpui versus zgx

Shots: `shots/u11-side-{dark,off}-{dark,light}.png` (full window, gpui on top) and `shots/u11-side-top-*.png` (top 130 pt). gpui is isolated Zeron Dev 72 on the same wallpaper, same opacity and blur. Samples in `u11/colors.txt`.

| Theme, frame | Part | gpui | zgx | Difference |
|---|---|---|---|---|
| Dark, framed | band | 27,21,17 | 27,20,18 | none to speak of |
| | card top (x 700) | 33,23,17 | 38,25,19 | +5 R, +2 G, +2 B |
| | card low | 13,13,13 | 14,14,16 | +1, blue +3: zgx's window colour |
| Light, framed | band | 244,239,235 | 243,235,232 | -4 G |
| | card top | 242,231,225 | 241,228,221 | -3 |
| | card low | 255 | 253 | -2 |
| Dark, Off | band | 22,15,12 | 28,20,18 | +6: **named, ours** |
| | card top | 31,22,17 | 35,23,19 | +4 R |
| | sidebar | 17 | 14,14,16 | -3 |
| | rail | 32 | 11,11,12 | -21: rail not mine, incidental |
| Light, Off | band | 248,242,238 | 244,236,232 | -4 to -6 |
| | card top | 239,230,225 | 237,226,221 | -2 to -4 |
| | card low, sidebar | 255 | 253 | -2 |
| | rail | 232,232,234 | 245,245,246 | +13: rail not mine, incidental |

Column at x 500, 700 and 1000 in Dark shows the art offset is uniform down the card (+4 to +5 R, +1 to +2 G, +3 B). So the selected tab reads the same offset: at its x it samples 43,30,23, and the card right under it 44,30,21, continuous. It comes from the art over zgx's bluer window colour, not from the tab. Below the 8 levels that read as milky; left as is and named.

Other differences, named:
- Card top is 2 pt higher (43 versus 44 card edge, strip 40 versus 44), controls' line 21 versus 22. Moving them needs a fork option for the strip height: optional polish.
- The mock agent has a dot, not a brand mark (`agents::glyph` has none for mock); real agents show their mark.
- Sidebar widths differ, so Back stands at 301 versus 310.
- Long titles fade (`ds.FadeText`) rather than end in "…": the design system's own way.
- Close label is "Close tab", gpui's "Close {title}".
- The switcher's cap is a Select, gpui's a stepper.
- Snapshots do not draw native traffic lights.

Sizes: `shots/u11-size-*`: 1100x700, 900x620, 806x540 (the window's minimum), 1287x803, 1287x804, 1512x949. No bright row at any size: every row scan found only text rows, and the bottom and right edge read 11,11,12 throughout. Tabs, Back and "…" keep their places.

Dev 60's store held `text_size` 16 and a System Font from an earlier probe; it made every title look cut. Set back to 13 and the default font before these final shots. Reina's real setting is not read or changed.

## Frames (`zeron app frames`, 30 tabs, 1512x949)

Files: `u11/frames-base.json` (HEAD `2a5d25c98`), `u11/frames-final.json`, `u11/frames-final-switcher.json`, `u11/frames-final-swipe.json`. Gaps near 250 and 500 ms are the scripts' sleeps.

| Case | Frames | Median interval | Work median | Work p95 | Work most | Longest real gap |
|---|---|---|---|---|---|---|
| Idle 10 s, base | 0 | | | | | |
| **Idle 10 s, now** | **0** | | | | | |
| Switch 8 from sidebar, base | 50 | 15.19 | 10.23 | 21.89 | 36.30 | |
| Switch 8 from sidebar, now | 47 | 12.24 | 10.23 | 31.96 | 36.48 | |
| Close 3, base | 20 | 12.81 | 10.61 | 21.87 | 22.12 | 29 |
| Close 3 tabs, now (with their animation) | 49 | 8.49 | 6.40 | 11.28 | 12.74 | |
| Switch 8 by tab, now | 29 | 17.56 | 10.99 | 32.06 | 35.99 | |
| Switch 8 again, now | 14 | 29.26 | 14.52 | 29.03 | 29.03 | |
| Open 3 tabs, now | 60 | 9.35 | 7.51 | 15.61 | 30.71 | |
| Drag a tab across, now | 89 | 10.90 | 6.74 | 12.28 | 17.09 | 37 |
| Ctrl+Tab hold, step, release, now | 6 | | 8.81 | 35.59 | 35.59 | |
| Swipe back commit, now | 28 | 21.07 | 8.52 | 16.04 | 43.02 | |

The base had no chat tab strip of this kind for open, drag or Ctrl+Tab, so those have no baseline number. Reading: switching most-work is unchanged (36.30 to 36.48), p95 goes from 21.89 to 31.96, and there is one frame at about 36 ms per switch both before and after. The 43 ms on a swipe commit is its page mount.

With the composer focused, 10 s reads 21 frames at 646 ms: the caret's blink. Click off the composer and it reads 0 (Dev, measured). Not new code, but note that Back, Forward and Ctrl+Tab now put focus in the composer, as gpui does, so this state is reached more often.

## Falsifications

Each was broken, seen to fail, restored (`falsify.py`, `falsify.log`):

| Broken | Check that failed |
|---|---|
| Close lands on a neighbour | `session_tabs.test` line 401 |
| Drag let go | line 352 |
| Control release commits | `session_switcher.test` line 43 |
| Tab shift steps | line 65: 5 versus 3 |
| Arm distance | `swipe.test` line 19 |
| Flick | line 34 |
| Window swipe | line 98 |
| Pill peek | line 73: 44 versus 6 |
| Idle tabs row | `session_tabs.test` line 457 |
| Focus after Back | line 767 |
| Back over the page | line 49 |
| Run-start edge | line 691: expected true to be nil |
| Drag off the strip restores | Dev tape: FAIL with restore removed, PASS restored |
| Panel seam `edge_bounce` | `the_panels_edge_run_into_its_limit`: x flat at 597 on every frame |
| "…" clamped past the toggle | `the_sidebars_view_options_ride_its_end`: 109 crosses the toggle (to 112) |
| Cmd+W on a new chat | `command_w_closes...`: "⌘W on a new chat closed the window" |
| `window_drag` on the strip band | `the_title_bar_moves_the_window`: dead points across the strip |
| Tabs start past New tab | `beside_the_traffic_lights`: tab at 190, under New tab's end |

## zgx commits

`6d20b0de68087934be31692b33d7331ab6e3044a` on `zeron-fork`, pushed: "A view can follow a two-finger swipe step by step, a script hold modifiers, and an element keep named pictures". `input.rs` SwipeStep, `compose.rs` `View::on_swipe`, `elastic.rs` (slop 8, ratio 1.5, scrollers first), `zgx-script` `on_swipe`, `element:snapshot(max_width, name?)`, driver `hold`, `release`, `gesture`, `scroll` dx; inspect `key "hold ctrl"`, `"release"`, `scroll dx`.

Tests: `crates/zgx/tests/navigation_swipes.rs` (3 new, 8 pass), `crates/zgx-script/tests/ui.rs on_swipe_hears_a_two_finger_swipe_step_by_step`. The library's `zgx` tests pass in a clean environment except `every_test_file_is_listed` (fails at the base too, `list_keys_read`) and `idle_gc::a_long_list_s_rows_are_no_copy_of_it_in_the_vm` (debug-build timing, not attributed with certainty).

## Settings

| gpui `ui-settings.json` | zgx store key | Values |
|---|---|---|
| `switcherWindow` | `screens/shell/switcher.luau::shell_switcher_window` | gpui kebab enum (`all`, `hours1`...); zgx `all`, `1h`, `2h`, `4h`... An import needs the mapping |
| `switcherLimit` | `screens/shell/switcher.luau::shell_switcher_limit` | number, 0 no cap |
| `switcherCyclesTabs` | `screens/shell/switcher.luau::shell_switcher_cycles_tabs` | bool |

No import code written here. Other new stored state, not a setting: `shell_tabs_seeded`, `shell_session_tabs_recent`; tab order stays in `inset_split_trees`.

## Tests

Rust tests this unit rewrote, because they pinned the upstream design it replaces. Reina should check these four rulings against gpui, each read from `crates/ui`:

| Test (`apps/zgx/src`) | Old rule | New rule, and the source |
|---|---|---|
| `drop_tests::the_sidebars_view_options_ride_its_end_and_never_cross_the_toggle` (was `..._never_pass_under_the_title_bars_controls`) | "…" parked, the sidebar's edge clipping it | Rides the sidebar's end, fades with it, never left of the toggle: `shell.rs` `render_sidebar_options_titlebar` |
| `shortcut_tests::command_w_closes_the_panels_tab_...` | Cmd+W on a new chat with no chat left closes the window | Stays: `tabs.rs` `close_focused_tab`, "the chat route always consumes it", and its test asserts it on the empty canvas. Added: from Settings it closes the window |
| `shell_tests::the_title_bar_moves_the_window_across_its_width` | Took the first tab only, no New tab | Every tab and New tab count as controls. No new dead point |
| `window_buttons_tests::beside_the_traffic_lights_nothing_moves`, `beside_windows_caption_buttons_...` | Tabs 8 past Forward | Tabs past New tab by 20 (12 + the strip's pad 8). gpui's `+` stands in the cluster when the sidebar is shut |

New: `drop_tests::the_panels_edge_run_into_its_limit_gives_a_little_and_comes_back`.

The numbers below are the first round's; the Fix round's final run supersedes them.

First round's run (Dev proofs and frames ran just before a last pass that only deleted comments; one comment line in `session_tabs.luau` was reworded while this run was going):

- `zgx test ui`: **903 passed, 2 failed**: `a settings link (About's rows)`, `About says which Zeron this is`. Both on the known red list.
- `cargo test --no-fail-fast --tests`: bin **522 passed, 1 failed, 20 ignored**: `fit_tests::a_window_resize_moves_everything_one_way`. Test binaries, 4 more reds: `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`. All five are the known red list, nothing else. The first full run on this code had 5 more in the bin; they are the rewrites above.
- `the_controls_slide...` is red for the same reason as before, "no script runs while they slide", but its count is up: 56 script calls over 16 frames now, 16 in an earlier log in my scratchpad (`cargo-tests.log`; which tree that run was on is not certain). Back, Forward and the tabs' start now follow the controls through states. It is a 200 ms slide on entering full screen. Named, not fixed.
- `no_debugging_left_in_ui` lists no line this unit added (`screens/shell/sidebar.luau:108` was there before).
- `zgx lint ui`: 0 errors, 6 warnings, none in this unit's files.
- `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`: ok; rewrites `ui/templates/zeron-v2/.base.json`. v2 does not mount the tabs, so nothing of this applies to its copies; the blessed differences in `ds/tokens` and `ds/sidebar` are this unit's token and prop, which v2 ignores.
- Fork library: above.

## DEPENDENCY_REQUEST

1. **`apps/zgx/ui/screens/panel/init.luau`**: `.maestro/topic/zgx-port/u11/dep-panel-focus.patch`. `keyboard_back`, and focus back after closing a panel tab or surface. Closes rows "Panel focus remembered" and "Closing a panel tab". Proven by tests while it was in my tree; they were dropped when the patch moved out. `refocus.luau` already uses `panel.keyboard_back` if present.
2. **`apps/zgx/ui/ds/sidebar.luau`** beyond `options_x`: `.maestro/topic/zgx-port/u11/dep-sidebar-seam.patch`. Sidebar seam bounce and double-click, for the two seam rows. U12 likely holds the file.
3. **`apps/zgx/plugins-builtin/git`**: change counts on the panel toggle. Place at `#titlebar-actions`, reuse `branch_totals`, session from `ui.shared("zeron.page_session")`. Not written.

Out-of-list path I did touch: `apps/zgx/ui/account/sessions.luau`, 4 lines, type fields for `preview` and `tree`.

## Usage C and D rows, not worked

Title bar: New tab menu rows; Terminal button in the panel header; Handoff button and Tasks or tree view switches; Bar swaps on the PR route.

Strip: Drag a tab to a split zone; Split double chip; Task group box; Collapsed group; Lead tab; Group hidden-asks dot; Group hover menu; Grouped tabs do not drag; `term:` tab; Stored terminal tabs reattach; Terminal column with artwork; Close detaches a live terminal; Sidebar Terminals section; Device tabs (D).

## Upstream PR #1203

Open, read only (`zgx/linux-menubar`, menus in the title bar and window controls). Overlap: it edits `ds/title_bar.luau` heavily and puts ☰ before the sidebar toggle; this unit also changed `ds/title_bar.luau` (`#titlebar-nav`, `nav_left`, `wordmark`, `new_tab`). Expect a conflict there. Not pre-implemented.

## Merge cost of the Dia model

Upstream's strip is one tab for a chat alone. This replaces that model: `session_tabs.luau` is rewritten (about 1000 changed lines), `split.luau` opens a leaf for each focused chat. Every upstream merge touching these two will conflict by hand. A person's persisted `inset_split_trees` carries over: lone leaves become tabs, `shell_session_tabs` stays read as `old_order`.

## Not run

- A real trackpad: swipes are proven by tapes through `on_swipe` with Zeron's numbers, and the feel is not. Same for the haptic tick.
- A real double click on the bar and a real window drag reaching macOS: the gestures are proven up to what the window is asked (Rust), the native zoom and move are not driven. A pointer tape on `#shell-drag` left the window at 1512x949.
- Middle click: the tools press the primary button only. `on_aux_click` as the panel's tabs.
- `Cmd+C` on Dev: it writes the real clipboard. `shortcut_tests` cover the route.
- The lifted card's paint in its popup.
- gpui's reaction to a vertical wheel on the strip, compared: zgx does not move on a vertical wheel (2085 to 2085). gpui's not driven.

## Assumptions not verified

- Own Luau swipe tracker over `on_swipe`, instead of AppKit's amount; the feel on a real trackpad is what would disprove it.
- The thumbnail's cost per switch is not isolated from the switch's own frames.

## Folders left behind

Scratchpad `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/`: `zgx-cli-target`, `zgx-cli-new`, `zgx-base-target.old`, `base-tree`. In the repo: `target/zgx-dev60`, `target/macos-dev72`. The dcg guard blocks removing them by hand.

## Incidental findings, not fixed

- Off rail tone: 32 gpui versus 11 zgx in dark, 232 versus 245 in light (rail, not this unit).
- Layout warning `screens/shell/boundary.luau:155` "switch · column: zero width", printed on Dev.
- Art at the same settings sits about +5 R over gpui in Dark, uniform (U10's layer).
- Caret blink draws about 1.5 frames per second while the composer holds focus.
- `shell_fixture.luau` carries commands other tests lean on (`tree_ahead`, `tree_merged`, `start_a3`, `finish_a3` are mine).

## Optional polish, listed, not done

- A fork option for the Inset strip's height, for gpui's 44/22 line.
- Lift-out morph (needs a clock in the drag preview's popup).
- Stepper for the switcher's cap.

## Fix round

Findings from `u11-review.md`, each reproduced before any change. "Red" means the test failed on the unfixed tree (`fix-red.log` in my scratchpad) and passes now, which is also its falsification. The fork moved twice more: `8f056bf3` and `8ecb04d3`, both pushed to `zeron-fork`; `apps/zgx` pins `8ecb04d3`. This section supersedes the fork rev above.

| # | Finding | Reproduced | Fix | Proof |
|---|---|---|---|---|
| 1 | Picture of the overlay or hover card as the thumbnail | Yes: the coordinator's `shots/u11-lead-switcher.png` shows the hover card in a thumbnail. The landing case is shown by the mutation in Proof | Fork `Ui::covered`, element `:covered()`: the frame last prepared has an overlay over the node, counting one shut since. `picture_of` also refuses with the session card up or gone within 100 ms, with the pill showing, and off the chat route. A refused picture keeps the older one | Rust `shell_tests::no_picture_of_a_chat_has_what_lay_over_it`: 2 mutations fail ("landing from the cards", "with the card over the page"). Fork `a_node_is_covered...`. Dev: `shots/u11-fix-switcher-after.png` has clean pictures, `u11-fix-switcher-card.png`, taken with the session card up: Tab chat 25, just left under it, is text; 27 and 29, left earlier, carry clean pictures |
| 2 | Pointer at rest takes the highlight | Yes, red: 3 vs 2 | `on_pointer_move` for `on_hover`: only real motion | `session_switcher` "a pointer at rest". Dev: pointer parked under the cards, highlight stays 2 |
| 3 | Chats before Live reopen closed tabs | Yes, red | Host publishes `live`; `tab_rules` waits for it, as gpui's `sessions_synced` | `session_tabs` "chats heard before the live states"; Rust `the_live_states_count_as_heard...`. Dev: closed tab stays closed over a relaunch, 28 tabs, same order. No chat was active in that Dev run, so the frame order itself is proven only in the Luau test |
| 4 | First press skips or does nothing | Yes, red, all three triggers | Current chat always a candidate and always first (gpui's strip keeps the focused tab); a plugin page goes home first, as gpui | 3 `session_switcher` tests |
| 5 | Focus loss with Control held navigates | Yes, red | gpui does not decide it (it commits only on a modifier event; delivery on deactivation unverified), so cancel: `ui.window.active` false closes the cards. The host sets active before it clears modifiers (`application.rs:4234`) | `session_switcher` "the window losing focus". Driven by the state, not by a real app switch |
| 6 | Swipe over a modal steps history | **No.** Palette on Dev (over the panel, the backdrop, the dock), switcher on Dev, palette in Luau: route unchanged; the same tape with no modal steps. Left unchanged | None | Guard test `swipe` "a swipe over an open modal"; it never failed, so it is not falsified. The add-project dialog was not swiped |
| 7 | Deleted chat: tabs, Back, swipe | Yes, red: route stayed on it, history kept it | `splits.reconcile` moves off it (rest of its tab, else new chat, as gpui's vanished selection); router `set_history` prunes it. A commit on a card deleted since goes nowhere | 3 tests; 2 mutations fail. Only a chat once seen counts as deleted while showing, so a just-sent one and a launch's are left alone |
| 8 | Quiet run returning reopens a tab | Yes, red | Host row `stale`; baseline kept, as `tabs.rs:1098` | `session_tabs` "a run gone quiet"; Rust `a_row_gone_quiet`, mutation fails |
| 9 | Failed snapshot frees a used slot | Yes, by reading; no harness takes pictures of a chat with a failing host | `switcher_pictures.luau`: a failed `take` changes nothing, eviction only on success | 2 `session_switcher` tests; mutation fails |
| 10 | Tabs and split disagree after a delete | Yes, red: B and C. A follows from the same cause, not run on its own | `reconcile` prunes every tab's tree, collapsing, dropping empties | 2 tests; mutation fails |
| 11 | Divider drag error on a changed shape | Yes, red: `split.luau:667` arithmetic on nil | Reached by the reconcile: the stored tree now matches the shown one. `col(row(a,b),c)` not run | `session_tabs` "dragging a divider" |
| 12a | Pill spring-back fights a new swipe | Yes, red | Settle whatever is moving on a new track; clear `moving` on complete | `swipe` "a new swipe during the pill's spring back" |
| 12b | Ctrl+Tab under other overlays | Yes, red (add project) | Fork `:overlaid()`: a focus scope the page is outside | `session_switcher` "under another overlay"; palette on Dev. A composer picker not driven |
| 12c | Plain navigation plays Forward slide | Yes, red | Fork `router.last_move`; the follower reads it instead of guessing from the history | `session_tabs` "a plain navigation"; mutation fails |
| 14 | Duplicate key | Not acted on: nothing at HEAD writes `shell_session_tabs` but the clear, so I could not build that store | None | |

Weak spot: the mutation dropping the first-Live publish from `Slot::Live` still passes `the_live_states_count_as_heard...`: that test proves the flag, not that the frame publishes.

Named costs:
- **Full-screen slide:** a regression of this unit, fixed. `nav_closed_up` no longer animates while the sidebar is open, since nothing shows it: back to 16 script calls, the count at the previous commit. The test stays on the red list at 16. With the sidebar shut it still slides by script, for those 200 ms; rerun on Dev after this change, by `AXFullScreen`: toggle 88 to 12, Back 120 to 54, tabs 208 to 142, and back; sidebar open again, Back 301.
- **Thumbnail capture:** not removed; the host still reads and scales on the main thread, which gpui does off it. A chat shown under 300 ms now takes no picture. 8 tab switches on Dev, worst frame: 32.47 ms 0.5 s apart, 24.99 ms 0.12 s apart, so about 7.5 ms per settled switch, none going through them fast.

New behaviour to know:
- Leaving a chat by the sidebar with its hover card up takes no new picture, so the older one or the text stands. The card's over the page in that frame.
- A chat passed through in under 300 ms keeps the picture it had.
- Toasts: `#host-toasts` is a layer, so a toast over the page counts as covering by what it holds. Read from the code and the fork test on layers; no toast was shown over a switch on Dev.

Final run on this tree:
- `zgx test ui`: 922 passed, 2 failed, both known red.
- `cargo test --no-fail-fast --tests`: bin 525 passed, 1 failed; 4 more in test binaries; those 5 are exactly the known red list.
- `zgx lint ui`: 0 errors, 6 warnings, none in this unit's files.
- `zeron_v2_is_in_step`: ok, re-blessed (`.base.json`).
- Idle 10 s on Dev after a relaunch: 0 frames. With the composer focused the caret's blink still draws, as above.
- Fork library `cargo test -p zgx`: no failures.

Dep patches not applied, as asked. Dev 60 and Dev 72 are quit. `target/zgx-dev60`'s store now has text size 13 and the default font; its wallpaper look is unchanged from Reina's.
