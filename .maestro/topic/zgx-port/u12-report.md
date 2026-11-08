# U12: the sidebar

Base: HEAD `2caaed6aa`. Working tree only, nothing committed, no version bump, no push. The zgx fork was not touched.

Layers: **Dev** = Zeron Beta Dev 62 (release host, `--mock`, dead edge, UI from a scratch copy of the tree, driven through the inspect socket). **gpui** = Zeron Dev 72 (debug, mock, dead edge). **Luau** = `zgx test ui`. **Host** = `cargo test` from `apps/zgx`.

## Result

Rows of `## Sidebar` from `### Sidebar header row` through `### Project actions`, verdict cells updated in `SURFACE-CHECKLIST.md`: **161 HAVE, 4 PARTIAL, 12 MISSING, 2 UNSURE**. `### New project picker` is U13 and was not touched. `### Message badges and route badge` are transcript surfaces: not worked, each row says so, verdicts unchanged.

Every row with its evidence is in the checklist; each worked row's evidence cell was rewritten (not appended) and starts `u12:`. This report names what is not HAVE and what is HAVE but different.

### Rows left, with the reason

| Row | Verdict | Reason |
|---|---|---|
| Step threads, folded lead rollup, N more steps, mission mark, click a mission lead, lead chevron, Add plan, Expand steps (8 rows) | MISSING | No Mission Control on zgx (BRIEF-COMMON); U26's Tasks. |
| Triage word on the row | MISSING | Needs-you reasons come from Mission Control. |
| Computer use presence glyph | MISSING | Device and Voice land last. |
| Diff counts +N -N | MISSING | gpui reads `state.reviews` per chat; zgx watches no such thing per row, and a watcher per row is work a 1,000-session list should not carry unasked. |
| Send-truth states (Queued, Failed on undelivered, Expired) | MISSING | The per-chat outbox exists only for the open chat on zgx. |
| Asking 1/2, Plan ready | PARTIAL | `chat.asks` holds the kind only: the row says "Asking". |
| Thread links by creator | PARTIAL | Side chats nest and the "by" line shows; forked chats stay top-level (acceptance list). |
| Collapsed floating rail (zgx only) | PARTIAL | Unchanged, flag off. |
| Thread search scoring | PARTIAL | The palette owns it. |
| Archive pill follows a still pointer, overscroll bounce | UNSURE | Synthetic input cannot show them: Reina's hand. |

One checklist row was wrong: "Toggle tooltip names peek state". gpui's tooltip is the constant `ShortcutId::ToggleSidebar.label()` (`crates/ui/src/shell.rs:11708`), with no peek state. Marked HAVE.

## Differences against gpui, by name

Compared at sidebar width 242 on both: Dev 72's `sidebarWidth`, and Dev 62 for the status, compact, rename, peek and matrix shots (`#sidebar` 226 wide, rows 59 to 285). `u12-zgx-light-status`, `u12-zgx-peek-held-by-menu` and the section shots after the seam test are at 256. Shots: `u12-gpui-status` / `u12-zgx-status`, `u12-gpui-compact` / `u12-zgx-compact-status`, `u12-gpui-hover-card` / `u12-zgx-hover-card`, `u12-gpui-menu` / `u12-zgx-menu`, `u12-gpui-viewmenu` / `u12-zgx-viewmenu`, `u12-gpui-rename` / `u12-zgx-rename`, `u12-gpui-drag` / `u12-zgx-drag-dropped`, `u12-gpui-drafts` / `u12-drafts`, `u12-gpui-empty` / `u12-zgx-empty`, `u12-zgx-empty-onelist`, `u12-zgx-loading`, the tone matrix below, `u12-zgx-peek`, `u12-zgx-collapsed`, `u12-zgx-seam`, `u12-zgx-seam-max`, `u12-zgx-section-dialog`, `u12-zgx-section-edit`, `u12-zgx-section-menu`.

- Row left 59 against 54, page card at x 297 against 288: the wrapper's gap and the shell chrome's card. Kept, shell chrome is decided.
- "Local" foot kept (U9). Rail's rows and the tab strip are other units'; gpui's rail has more entries.
- Card's time line is zgx's only. "Move to" in the menu is zgx's only. Both kept by name.
- Compact working glyph: a dashed ring against gpui's braille dots.
- Peek slide 120 ms as gpui, not the 260 ms `motion.sidebar`.
- Row icon tooltip: one string "project · device", default delay, against gpui's two lines at 350 ms.
- Toggle tooltip words: "Toggle sidebar" against "Toggle left sidebar" (`keys.luau`, shell chrome's, left).
- "Approval" kept for zgx's approval status, which gpui folds into Asking.
- Same-second ties order groups by rank on zgx: its times are in seconds.
- Escape with the composer focused does not dismiss the peek: the composer takes it first.
- A pin refused as "still syncing" only when signed in, as gpui's `remote`.
- zgx's Working goes to Done after the host's quiet window (45 s `STALE_SECS`): a pre-existing host rule. `errored` no longer goes stale, so Failed stays.
- Side-chat panel rows no longer share the sidebar's geometry; `sidebar_panel_parity` is rescoped to grouping (the panel is not owned here).
- Text size: gpui's `uiFontSize` 16 is not carried to `text_size` 16; 13 on zgx is the same scale (U11's note).

### Off sidebar tone, the carried row

Decision: **no sidebar tone change**. Shell chrome's A2 keeps rail, sidebar and window one tone around the page card, and the brief says not to reopen the rail. Sampled, gpui / zgx (`u12-{gpui,zgx}-{off,dark}-inset{true,false}-{dark,light}.png`):

| Frame | Inset | Theme | Rail | Sidebar | Foot / band | Card low |
|---|---|---|---|---|---|---|
| Off | on | dark | 32 / 8,8,10 | 17 / 8,8,10 | 32 / 8,8,10 | 12 / 12,12,14 |
| Off | on | light | 232,232,234 / 245,245,246 | 255 / 245,245,246 | | 255 / 254 |
| Off | off | dark | 13 / 32 | 13 / 8,8,10 | | 20 / 12,12,14 |
| Off | off | light | 243,243,245 / 232,232,234 | 243,243,245 / 245,245,246 | | 240,240,241 / 254 |
| Dark | on | dark | 16,14,14 / 15,15,19 | 12,11,11 / 15,14,17 | 13 / 11,11,13 | 12 / 12,12,14 |
| Dark | on | light | | 211,210,209 / 219,218,220 | 215 / 218 | |
| Dark | off | dark | same as Off inset off | | | |
| Dark | off | light | 243,243,245 / 232,232,234 | 243,243,245 / 245,245,246 | 243,243,245 / 245,245,246 | |

What is ours and could move: nothing without undoing one-tone. What stays: light Off sidebar 245 against gpui's 255, dark Off 8 against 17. On the acceptance list.

## 1,000 sessions

`zeron app frames` on a mock store of 1,020 sessions, 1512x949, HEAD export against final code on the same host, warm (scrolled and hovered before the mark), `perf.py` (24 wheel steps; 14 rows hovered twice; 6 rows dwelt 300 ms). Frame ms and script ms. With 14 to 24 frames, p95 is the worst frame or next to it.

| | Compact HEAD | Compact now | Regular HEAD | Regular now |
|---|---|---|---|---|
| Idle, 10 s, before and after | 0 frames | 0 frames | 0 frames | 0 frames |
| Scroll frames | 17 | 19 | 20 | 23 |
| Scroll frame p50 / p95 | 12.71 / 27.47 | 12.07 / 37.67 | 10.50 / 31.37 | 7.01 / 16.11 |
| Scroll script p50 / p95 | 2.76 / 12.18 | 1.97 / 4.18 | 2.32 / 16.35 | 1.10 / 2.12 |
| Hover frames | 22 | 69 | 22 | 76 |
| Hover frame p50 / p95 | 2.97 / 6.03 | 14.34 / 19.23 | 3.12 / 7.31 | 13.88 / 19.36 |
| Hover script p50 / p95 | .06 / .07 | .01 / 1.18 | .06 / .07 | 0 / 1.13 |
| Dwell frames, p50 | 5, 5.24 | 55, 13.99 | 4, 6.16 | 43, 14.24 |

Reading:

- Scroll is better than HEAD at p50 and in script time in both views. Regular's p95 halves.
- Compact's worst frame is worse: 37.67 ms against 27.47. It is the first frame of the run: the driver's first input brings `zgx.window.active`, `settings_focus_told` and three `chat.catalog` (script 16.9 ms, present 11.0). The next worst is 20.36. HEAD's worst frame was a list binding with no activation in it, so this is not like for like; it is not a scroll cost. An earlier run of compact on a Dev just relaunched read 16.20 / 58.10 with the same cause; `after2c-*`.
- A scroll frame measures more nodes afresh than HEAD's (about 2,300 against 1,900 in compact): rows carry card, compact and slim through a presence, the badges slot and the second line. It does not show in p50.
- Hover and dwell have more frames than HEAD because the card opens at 150 ms, where HEAD's longer delay was not reached in the same dwell. They are paint-only, no script. Their p50 of ~14 ms is display-link wait ("ready early": present ~15 ms, paint ~.5 ms).
- A row's hover measures 73 nodes afresh in ~100 µs: the two rows concerned, list not re-laid (HEAD 20).
- Idle 0 frames with no row hovered: hover card and peek do no work at rest.

Files: scratch `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u12/perf/` (`base-*`, `after3c-*`, `after3r-*`, earlier runs `after-*`, `after2*`).

## Falsifiers

Each breaks the code in the scratch copy and runs the named test. All fail as they should, on the final code unless said.

| Broken | Test | Result |
|---|---|---|
| Peek edge has no width | "pointer at the left" | fails, :91 |
| Peek never closes | same | fails, :99 |
| Toggle while floating does not pin | "toggling the sidebar" | fails, :118 |
| Drafts section dropped | "words held" | fails, :74 |
| Inbox ignores the shelf | "Organize: Inbox" | fails, :26 |
| Working and Settled start open | "shelves start folded" | fails, :65 |
| Rename reveal removed | "a rename opens" | fails, :135 |
| Pin cap removed | "a pin past" | fails, :154 |
| Seam double click removed | "double click on the seam" | fails, :164 |
| Compact statuses unlabelled | "state, title and arrival" | fails, shell_in_place:73 |
| Section menu without keys (a popover) | "Create Section" | fails, :186 |
| New section accepts no name | "Create Section" | fails, :177 |
| `errored` goes stale (Rust) | `states_follow_the_shipping_app` | fails, sessions.rs:1647 |
| `sidebarHoverEnabled` not carried (Rust) | `the_sidebar_comes_across_as_it_was` | fails, carried_settings.rs:116 |
| Card heights wrong, group head gap lost | no test | passes: pixel layout, proven by shots, per the repo rule |

## Tests

On the final code, one after another, nothing else building.

| Suite | Command | Result |
|---|---|---|
| Luau | `zgx test ui`, from `apps/zgx` | 935 passed, 2 failed: `a settings link (About's rows)` and `About says which Zeron this is`, both on the known red list |
| Host | `cargo test --no-fail-fast --tests` | 5 failed: `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`, `fit_tests::a_window_resize_moves_everything_one_way`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`: exactly the known red list. Main binary 525 passed, 1 failed, 20 ignored |
| v2 | `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` | ok, `.base.json` rewritten |

Must-stay-green, all pass in the runs above: `the sidebar's toggle and the window's fit never reach Settings' list`, `the bar stands still going into Settings and out of it, frame by frame`, `the_sidebars_view_options_ride_its_end_and_never_cross_the_toggle`, `sidebar_tree`, the swipe and Ctrl+Tab tests. `no_debugging_left_in_ui`'s `screens/shell/sidebar.luau:113` is the `sidebar-probe` print, left as the brief says. The v2 template ran on Dev 64 without script errors (`u12-v2-template`).

Regressions the full run caught, fixed before this report:

- `ui.shared("menu.held")` in `ds/context_menu`: the plugins' VM has no such thing, 30-odd `plugins::examples_tests` failed. Now `Menu.held` and `Menu.hold_while` in `ds/menu`, which also merges the copy in the view menu and holds the peek for the section menu.
- `sessions.warm` fired in the load's own turn, before the host's or a fixture's actions were back: a runtime error on reload. Now deferred a turn, and the action is in `tests/reload.rs`'s list.
- The adjoined split pair moves the list's order with the pair showing, so `shell.next_session` could circle and never reach a chat (`each tab opened is in view`). One walk now keeps the order it began on, and starts over from the live list if the next chat has left (`screens/shell/init.luau`). gpui's Ctrl+Tab is the MRU switcher, zgx's too; this is the fallback when no switcher is held.
- The section menu's arrows did nothing (it was a popover). Now `ui.menu`, in HEAD's place under the "…" (`u12-zgx-section-menu`).
- `Sessions 0` under "No sessions yet" in Organize: None. Hidden with no sessions at all.

Tests changed because they asserted the old sidebar, each named:

- `sidebar_row_ink`: at rest and under the pointer in `text.primary` (an opacity over it at rest, as gpui); a group's header `text.secondary`; no "Projects" heading.
- `the_sidebars_headers_keep_their_height`: "Borealis" for "Projects".
- `a_dropped_session_lands_in_one_motion`: on a chat, as a new chat's page now dims rows to .45.
- `a_reload_keeps_the_panel_where_it_was_scrolled`: reads the tree with a bigger budget. `app.tree()` is capped; the longer sidebar pushed the file rows past the cap (15 rows against 17 at HEAD, both cut by "… N more"). Found by running it at HEAD in a worktree, then putting my files back over HEAD one at a time: only `ds/sidebar.luau` flips it.
- Luau: `appearance_frame`, `new_project`, `panel_home`, `shell_in_place`, `sidebar_empty_projects`, `sidebar_groups`, `sidebar_in_place`, `sidebar_jump_hints`, `sidebar_panel_parity`, `sidebar_tree`. New: `sidebar_shelves.test.luau`.

## Settings carried

gpui `ui-settings.json` key to zgx store key, `apps/zgx/src/carried_settings.rs`, written only where zgx has no value yet. `sidebar::` = `screens/shell/sidebar.luau::shell_sidebar_`.

| gpui key | zgx store key | New in U12 |
|---|---|---|
| sidebarCompact | `sidebar::compact` | |
| sidebarShowProjectIcon | `sidebar::show_project_icon` | |
| sidebarShowHarness | `sidebar::show_harness` | |
| sidebarShowBranch | `sidebar::show_branch` | |
| sidebarShowPullRequest | `sidebar::show_pr` | |
| sidebarShowProjectFilter | `sidebar::show_project_filter` | |
| sidebarShowArchived | `sidebar::show_archived` | |
| sidebarShowProjectLabel | `sidebar::show_location` | yes |
| sidebarWorkingShelf | `sidebar::show_working` | yes |
| sidebarActiveFirst | `sidebar::active_first` | yes |
| sidebarWidth | `sidebar::width` | |
| sidebarSort | `sidebar::sort` | |
| sidebarOrganization | `sidebar::organize` and `sidebar::inbox` | inbox yes |
| sidebarHoverEnabled | `screens/shell/view.luau::shell_sidebar_hover` | yes |
| sidebarCollapsed | `screens/shell/view.luau::shell_collapsed` | |

Defaults moved to gpui's: compact off, Archived on, project filter on. `ui/shell_fixture.luau` pins the old view for the fixtures written against it.

## Upstream PRs, read only, nothing commented

All open: #1235 "every page shares one layout" (ds/sidebar, shell/init, shell/sidebar); #1233 side panels, the sidebar's words fade and line up (session_row, ds/sidebar, shell/sidebar, v2 sidebar; I also fade a section's lifted title); #1225 "v3 on Windows" (ds/sidebar, sidebar_icon); #1182 "questions agents ask" (session_row, ds/sidebar, shell/sidebar). All will conflict in `ds/sidebar.luau`, whose diff is large. #1119 and #1091 are crates only.

## An incident to read

On Dev 72, gpui, a seed I reran queued "DOWORK" on a chat configured `claude-code`. After I restarted that engine it resumed the run with the real harness: a real Claude CLI turn on Opus 5.5, about 2026-11-06 03:14 UTC, read-only (`pwd`, `ls`, `maestro ready`, `rg`, ToolSearch) in Dev 72's scratch folder. It ended on its own. It spent Reina's quota and changed nothing I could find. I stopped Dev 72, moved its data to `target/macos-dev72/data.incident`, and made seeds mock-config only (`seed.py`); no real harness ran from a Dev after that (checked the `claude --print` processes). Lesson: the engine resumes interrupted runs on restart, with the chat's configured harness.

## Acceptance list, decisions only Reina can make

Safest default matching gpui picked in each.

1. **Sidebar Organize: Inbox built.** The checklist keeps page, Supervisor feed and sidebar organization separate, and Reina's real `sidebarOrganization` is `inbox`. Earlier advice was to cut it to U26; I built it because dropping it loses Reina's own setting.
2. Off sidebar tone stays one with the window: 245 light and 8 dark, against gpui's 255 and 17.
3. Forked chats stay top-level; gpui nests them.
4. Card's time line and "Move to" stay as zgx's own.
5. Shelves `inbox:working` and `inbox:settled` start folded, as gpui's first run.

## Needs Reina's hand

Real trackpad feel of peek and drag; overscroll bounce; archive pill under a still pointer; seam bounce's feel; real signed-in sync notices; real harness marks, worktree badges and remote and Cloud rows; the offline glyph. None reachable on a mock on a dead edge.

## Not run

- gpui's hover peek: it asks `window.is_window_active()` and a Dev in the background never is. Values compared from `crates/ui/src/shell/sidebar_peek.rs` (EDGE 14, 120 / 300 / 120).
- A mid-drag shot on zgx: its driver's `drag` has no hold. gpui's is `u12-gpui-drag`. The end of a drag is driven and shot.
- Refusals from a real engine ("Couldn't save sidebar changes"): code and toast only.
- zh-Hans read by eye: keys merged through `tools/i18n.py`, not looked at on screen.

## One unexplained miss

On a Dev 62 launched seconds before, the first click on a section's "…" showed no menu 0.4 s later (`u12-zgx-section-menu-page`, one run). After a relaunch: 6 of 6 clicks opened it at 89,133, ArrowDown moved focus to Archive all, Escape closed it. Not reproduced, cause not found. If Reina sees a first click on "…" do nothing, this is it.

## Incidental

- `layout: boundary.luau:155 switch · column: zero width (0 × 902)`: the closed right panel, also on Reina's Dev 60 and 61, not sidebar.
- `ds/sidebar.luau:4781` says a row overflows its clip by 71 during a density change: the fold's clip, harmless, in `zeron app errors`.
- `python3 tools/i18n.py check` reports 33 problems, all named in `ui/demos/files_snapshot.luau`, not touched.

## Folders left

`target/zgx-dev62`, `target/zgx-dev63`, `target/zgx-dev64`, `target/macos-dev72` (with `data.incident` and `data.seeded`). dcg blocks removing them; nothing runs from them. Devs 62, 63, 64 and 72 quit. Scratch: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/`. The HEAD worktree for the bisect is removed. Running app and Reina's Devs carry old host code until a rebuild; their Luau hot-reloaded with the tree.

## After review

Fixes on top of the first delivery, working tree only, nothing committed. All samples and frame numbers below are from mock Devs 62, 63 and 64 on `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/ui`.

### Two defects the review did not name, both mine

- The project filter's panel listed "All projects" and nothing else: `screens/shell/sidebar.luau` called `ds.ContextMenu`, which `ds/init.luau` does not export, so `wrap_item` threw on the first project row. In the tree since the first delivery; the Luau suite stayed green because no test looked at the rows. Found in `zeron app errors` on Dev 62. Now `require("@ds/context_menu")`. Proof: Dev 62 lists proj, atlas, borealis, cedar, right-click gives "Edit project…" and "Remove…" (`u12-filter-project-menu`); "the peek stays…" now asserts the row and fails with the old call.
- My first fix for finding 16 left `peek_enabled` indexing a nil `view.sidebar_hover`, so v2 threw `sidebar.luau:1994` in an effect. Found on Dev 64 before any suite run, fixed with `hover_setting`, Dev 64 then reports no errors.

### Findings

1. Fixed. The order effect skips archived rows. Test "the keys never reach an archived row"; falsified.
2. Fixed. Frozen snapshot built on leaving Home, row selected and stays. Test "a held draft's row stays"; falsified. Checklist cell rewritten, stays HAVE.
3. Fixed. `toggle(level)` under Inbox sets only that level. Test "leaving Inbox for a level"; falsified.
4. Fixed. `in_filter` compares repository groups, as the list does. New test "a rename under the project filter"; falsified with the old compare.
5. Fixed. A rename no row can take clears `session_renaming` and falls back to the dialog; a row leaving the index clears it too. Test "a rename no row can take"; falsified.
6. Fixed. Show N more opens only if the row is not showing after the folds open. Dev 63, by-project at 1,020 sessions: rename of visible `s-0997` left "Show 795 more" shut; rename of past-page `s-0300` opened it and the row took the edit. Driven only, no test.
7. Fixed, one part of the finding not reproduced. Filters to live chats as gpui and calls `route.new_chat()`. Dev 62: route `/session/c-n2` to `/`, chat gone from the section, no toast. With my route move removed the route still reached `/` on Dev 62 and the test still passed, because `session_tabs.luau` moves off a closed tab, so "the route stays on the archived chat" does not reproduce on today's tabs and the test does not pin the move. Kept the move to match `M.archive`. Toast trace: one `setChatArchived` per id, a rejection counts as lost. `crates/doc/src/workspace.rs:370` returns `Ok(false)` for a missing row, so that path does not reject; I did not find an id that does. Filtering removes archived and stale ids regardless.
8. Fixed. Row brightness on Dev 62 Home, peak luma: chosen project or composer-only project, loose rows 114 and project rows 237; chosen `none`, project rows 114, atlas and borealis headers 86 and 73 against 169 and 148, loose rows 237. Deleted chosen id with the composer on atlas behaves as the composer's project. Shots `u12-home-dim-loose`, `u12-home-dim-project`. Driven only, no test (opacity is not in the tree).
9. Fixed. A walk holds only while `walk_key()` matches. Test "a walk with the keys ends"; falsified.
10. Driven, fixed. A popup row is not inside the wrapper: pointer on the filter's row gave `shell_sidebar_peek` false and `peek_inside` false. Portals do not reach an ancestor's `on_hover`. `ds_menu_held`, now also set by `ds/dropdown` and `ds/context_menu`, holds it; after the fix peek true, inside false (`u12-zgx-peek-held-by-filter`). Test "the peek stays" moves the pointer onto the option; falsified by dropping `menu_held` from `peek_held`.
11. Fixed with one limit. Pressed and keys holds added, Escape moves focus to the composer if the panel had it; falsified for the focus. Limit: zgx gives Luau no focus-within signal, so Tab leaving the panel is not seen; the keys' hold ends at the next press or Escape. For Reina's acceptance list.
12. Fixed. `can_place` on Move to, New section, section create, edit, delete and reorder, with the notice; a reorder inside Pinned is no new pin. Tests "a section can't be made", "reordering inside a full Pinned"; both falsified.
13. Fixed with 2. `discard_draft_of("")` clears text, cargo, quotes and chosen. Falsified in the draft test.
14. Rejected, measured. 20 single-key `type` calls at 1,020 sessions, two chats split, focused pane: frame p50 7.65 ms, p95 11.86 ms, script 0.21 ms per key (4.4 ms total). No `projects` or `unsent_ids` run in the frame's run list. The writes are `chat.composer.text`, `chat_split_draft_<id>`, `line_w`. `chat.composer.drafts` is not written per key, because the focused pane is `here` and takes the `here == key` branch; clicking a pane moves `here` to it. Only click-then-type was measured: a pane reached another way, if `here` stayed elsewhere, would write `kept` per key, and I did not find or drive such a path. Files `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u12/perf/type-p3.txt` and `type-p1.txt`. No change.
15. Fixed. Hover card tile uses `project_glyph`, the row's seed, mono, src and emoji. Dev 62: cedar's card tile matches its header (`u12-zgx-hovercard-tile`). A sibling checkout's tile not looked at on screen.
16. Fixed, the smaller one: the setting is hidden on v2, which has no peek. Dev 64 Advanced look has no `#setting-sidebar_hover`, Dev 62 has it; no script errors on either.
17. Fixed. Test "the project filter hides a draft"; falsified.
18. Fixed. Dev 62 under Inbox, a pinned chat settled through the menu: hover says "Un-settle thread", menu says "Unsettle". Before settling: "Settle thread" and "Settle". Driven only, no test.
19. Fixed, it can happen. `sessions.rs` loops rows per chat, and a chat can hold several. `fresh_over_old_error` keeps a live row over an old errored one, asserted in the states test (`sessions::` 19 passed). The assert was not run against the old code.
20. Partly disagree, with evidence. gpui has two values: `MENU_GAP = 2` (`crates/ui/src/popover.rs:290`) and `SIDEBAR_LIST_GAP = 1` (`shell.rs:2325`). `zeron.list.gap` also spaces menus, so a default of 1 would move every menu. Kept `gap = 2`, added `zeron.list.sidebar_gap = 1`, and `list_gap()` reads it, so a theme can set it. Code and defaults only, no theme override driven.
21. Fixed. `spaceFilter` carried to `sidebar("project")`, test asserted (`carried` 3 passed). Working and Settled fold on each launch, because gpui's `sidebar_collapsed_groups` lives in memory (`shell.rs:4384`), so an existing `shell_sidebar_folded` file no longer shows them open. Test "start folded".

### Rail tone

`zeron.rail.off` and its `#app-rail-fill` are gone from `ds/tokens.luau`, `templates/zeron-v2/ds/tokens.luau` and `screens/shell/rail.luau`. The sidebar reads no token: it is transparent over the shell's backdrop. `{zeron.window}` read 14,14,16 dark and 246,246,247 light, no match, so deriving from a token would have kept a step. No fill is what gives one tone. This disagrees with "prefer deriving it from the token", for that reason.

| State | x 22, 44, 46, 47, 48, 60, 100 at y 700 | gpui beside it |
|---|---|---|
| Frame Off, Inset off, dark | all 8,8,10 | all 13,13,13 |
| Frame Off, Inset off, light | all 245,245,246 | all 243,243,245 |
| Frame Dark, Inset off, dark | all 8,8,10 | - |
| Frame Dark, Inset off, light | all 245,245,246 | - |

Shots `u12-zgx-off-insetfalse-{dark,light}` and `u12-zgx-dark-insetfalse-{dark,light}` beside `u12-gpui-off-insetfalse-*`. Other uses: sidebar hidden `u12-zgx-rail-hidden-{dark,light}`; expanded panel, sidebar hidden `u12-zgx-rail-hidden-panel-{dark,light}`, art under the rail 19,18,22 and 246,245,248; Settings flat `u12-zgx-rail-settings-{dark,light}` 8,8,10 and 245; split `u12-zgx-rail-split-dark` rail 8,8,10, x 46 36,34,40, x 47 28,27,33, a straight edge. v2 blessed.

### Items the review could not reach

- PeekEdge: 46,42 14x907, the same bounds with the peek open. It ends at x 60 and rows start at x 63, so under the panel it covers padding only. Over the page it takes the first 14 pt, as gpui's `.occlude()` (`shell.rs:21143`). The driver has no x,y click on zgx, so a press there was read from code, not driven.
- Stale `peek_edge` or `peek_inside`: toggle closed under a still pointer gives edge true and peek true, as gpui with the pointer in its edge; moving away gives both false. Not stale.
- Section Dialog under a hidden ancestor: from a peek, the peek closes and the dialog stays, takes typing, and Save renamed "Later" to "Later soon". No errors. `ui.modal` is fine there.
- First click on "…": not reproduced. 3 fresh launches, clicked as soon as the header existed, menu open each time. The section menu has moved to `ui.menu` since the one miss, so this neither explains nor rules it out. Stays unexplained.

Driving note: a Dev in the background has `ui.window.active` false, so the peek stays shut unless `zgx.window.active` is set.

### Numbers

| Scroll at 1,020 sessions | HEAD | First delivery | Now, two runs |
|---|---|---|---|
| Regular frame p50 / p95 | 10.50 / 31.37 | 7.01 / 16.11 | 7.93 / 10.99, 7.90 / 13.55 |
| Regular script p50 / p95 | 2.32 / 16.35 | 1.10 / 2.12 | 1.12 / 1.85, 1.09 / 2.19 |
| Compact frame p50 / p95 | 12.71 / 27.47 | 12.07 / 37.67 | 13.64 / 21.91, 15.30 / 34.05 |
| Compact script p50 / p95 | 2.76 / 12.18 | 1.97 / 4.18 | 1.90 / 4.07, 2.15 / 18.04 |

Compact's frame p50 is 1 to 2.6 ms above HEAD on 18 to 21 frames each; script stays under HEAD at p50. I did not find the cause and did not chase it inside that sample size. Regular is better than HEAD on both.

Idle over 10 s: Dev 63 on a chat, 0 frames. Dev 62 on Home, 20 frames, 0 writes and 0 runs each, 2 per second. That rate fits the composer's caret; inferred, not confirmed.

### Tests

Run one after the other, nothing else building, Devs quit.

| Suite | Result |
|---|---|
| `zgx test ui` | 946 passed, 2 failed: `a settings link (About's rows)`, `About says which Zeron this is`. Both on the known red list. |
| `cargo test --no-fail-fast --tests`, apps/zgx | 565 passed, 5 failed, 20 ignored: `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`, `fit_tests::a_window_resize_moves_everything_one_way`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`. All on the known red list. |
| `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` | ok |

`no_debugging_left_in_ui` names `screens/shell/sidebar.luau:114`, the `sidebar-probe` print, kept as told.

### Incidental, added

`layout: screens/shell/init.luau:668 presence · column: zero size (0 × 0) with a child`: the hover card's zero-size anchor, `overflow = "visible"`, in HEAD too; the card paints (`u12-zgx-hovercard-tile`). `People` in `ds/sidebar.luau` and `TITLE_H` in `screens/shell/init.luau` are unused at HEAD as well; left alone.

### Corrections to the report above

- `screens/shell/rail.luau`, `ds/tokens.luau` and `templates/zeron-v2/ds/tokens.luau` are now touched, at the coordinator's request. So are `screens/chat/shared.luau`, `ds/menu.luau`, `ds/context_menu.luau` and `ds/dropdown.luau`.
- The section menu is `ui.menu` under the "…" rather than `ds/context_menu`, so the arrows work on it.
- The filter panel's project rows were not working in the first delivery, see above.
- Checklist cells rewritten: Archive all, frozen snapshot, Move to, Peek held, Escape, Pin write notices.

### Files that are new and mine

`apps/zgx/ui/tests/sidebar_shelves.test.luau`, and 15 icons in `apps/zgx/ui/assets/icons/ui/`: `lucide-archive`, `lucide-bot`, `lucide-check`, `lucide-chevron-down`, `lucide-circle-alert`, `lucide-circle-check`, `lucide-circle-dashed`, `lucide-corner-down-right`, `lucide-folder-plus`, `lucide-list-filter`, `lucide-message-circle-question`, `lucide-monitor`, `lucide-square-pen`, `lucide-undo-2`, `lucide-x`.

### For Reina's acceptance list

- v2 has no peek, so the setting is hidden there.
- Working and Settled fold on every launch, as gpui.
- Tab leaving a peek is not seen; its hold ends at the next press or Escape.
- New token `zeron.list.sidebar_gap` beside `zeron.list.gap`.

### Not reached

Drag gap maths in Inbox and with the Drafts row. View submenu keys beyond the tests.

### Left behind

Devs 62, 63 and 64 quit, engines stopped. Folders: `target/zgx-dev62`, `target/zgx-dev63`, `target/zgx-dev64`, `target/macos-dev72` (with `data.incident` and `data.seeded`). dcg blocks removing them.
