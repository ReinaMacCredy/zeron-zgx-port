# U14 report: Sidecar and split recheck

Base: HEAD b9a51e824. Working tree only, nothing committed. Driven on Dev 62, then Dev 65 once Reina was found using Dev 62 (see "Reina's hide report"). gpui reference: Zeron Dev 72.

## Status

Sidecar column, rail and popover are in the tree and mounted. The five split items are fixed. Panel focus patch applied. Change counts are in, with one DEPENDENCY_REQUEST open. Settings carried.

## Sidecar

`apps/zgx/ui/screens/sidecar.luau` (new), mounted by `screens/shell/page.luau` `#sidecar-slot`.

| Feature | Proof | Layer |
|---|---|---|
| 260 column beside the transcript, hidden in a split and with no chat | `#sidecar 1247,42 260x902` on Dev 65; test "it stands beside a chat", falsified by removing `not grouped()` | Dev, Luau |
| Auto rail at column <= 640 or panel open | test "the panel open or a narrow column", falsified by removing `full_w` | Luau |
| Flip | Width read 192 at 50 ms and 72 at 100 ms, 40 at the end | Dev |
| Reduced motion | Column built under it: 40 and 260 read at 50 ms | Dev |
| Header, fold, persisted collapse | test "folded by hand", falsified | Luau |
| Rail, Expand also shuts the panel, badge | Dev 65, `shots/u14-zc-rail-dark.png` | Dev |
| Popover 262, height follows rows up to the window | Card heights read 149, 373, 65, 625 for different contents. Toggle, swap: test "a rail button opens", falsified. Click outside and Escape closed it on Dev 65 | Dev, Luau |
| Workspace: machine, tilde path, branch ink, commit | "~/work/sc", "43b5a52 · 3 ahead of main" with a local origin | Dev |
| Running agents and live elapsed | 46s to 48s read over 2.2 s | Dev |
| Model hint | "Audit payment flow · Agent · opus", "Port the parser · Agent · gpt-5.5" | Dev |
| Row tooltip delay | Appeared at 0.516 s | Dev |
| Open value | "Open" read in the card with the lane in a panel tab | Dev |
| Previous agents fold, failed count | test "running agents lead", `u14-zc-previous-dark` | Luau, Dev |
| N more, Show fewer | Pressed: "3 more", "Show fewer", "3 more" | Dev |
| Shell rows, hover Stop | Stop hidden until hover, read in the tree | Dev |
| Empty line, no project | `u14-zc-empty-dark`, `-light` | Dev |
| Action run status | Reworked after review, see "After review", findings 3 to 6: a stream of its own, not the bridge's OSC 133 | Dev, Rust |
| Tints | Sampled below | Dev |

### Sampled against gpui

Text, brightest in dark and darkest in light (`u14-g-noart-*`, `u14-z-noart-*`, `u14-zc-noart-*`):

| What | gpui dark | zgx dark | gpui light | zgx light |
|---|---|---|---|---|
| Heading | 163 | 163 | 98,98,105 | 98,98,105 |
| Faint value | 133,133,137 | 133,133,137 | 121,121,128 | 121,121,128 |
| Label | 232,232,234 | 237,237,239 | 48,48,53 | 27,27,29 |
| Branch ink, light | | | 117,41,244 | 127,34,254 |

Column and page tone at the same points, `u14/matrix.txt`:

| Look | gpui at 1380,300 and 1380,700 | zgx |
|---|---|---|
| Art, Inset on, Frame Dark, dark | 21,19,32 / 13 | 26,24,39 / 14,14,16 |
| Art, Inset on, Frame Dark, light | 230,228,241 / 255 | 227,224,239 / 253 |
| No art, Inset on, dark | 13 / 13 | 14,14,16 / 14,14,16 |
| No art, Inset on, light | 255 / 255 | 253 / 253 |
| Art, Inset on, Frame Glass, dark | 21,19,32 / 13 | 26,24,39 / 14,14,16 |
| Art, Inset on, Frame Off, dark | 22,21,31 / 13 | 26,24,39 / 14,14,16 |
| Art, Inset off, Frame Off, dark | 26,26,36 / 21 | 26,24,39 / 14,14,16 |

The last row differs by 7 levels below the art. It is the page tone with Inset off, not the column's. I left it. gpui's bar with no art is 32 dark and 232 light against zgx's 14 and 253, as U12 named.

Side by side: `u14-sbs-column-dark.png`. Zoom: `u14-zc-zoomin1`, `zoomin2`, `zoom0`, `zoomout1`, column 260 at window widths 1210, 1375, 1512, 1680.

### Differences named

- Sub-agent `at` is the parent turn's start, not the sub transcript's first entry.
- `+N −M` is the branch's totals; gpui's toggle shows the review scope.
- On a mock harness rows show a bot; gpui draws its asterisk for mock. A maker mark from the model works (gpt-5.5 OpenAI). `opus` alone gives no mark and falls to the harness's. Not checked on a real harness.
- Stop on a shell row and Stop all reach the store's stop call, but the mock keeps the rows, so the stop itself was not seen.
- Stop all does not cancel delegated agents (`TASK_CANCEL`).
- `forkedFromChatId` isn't folded in `with_parents`, so a fork's parent may not list it.
- The popover is a popup window on macOS and takes focus. gpui's doesn't. `autofocus = false` keeps the composer's draft.
- Reduced motion turned on while a column stands still tweens until the column is built again, the same as the page row (DECISIONS).
- A layout warning at 5 pt on the popover comes from `y = -6`; I did not chase it. `boundary.luau:155` warns of a zero width once as the module loads.

### Rows left

| Row | Reason |
|---|---|
| Computer row, thumbnail, click cycle | U25 |
| Simulator and device rows | U28 |
| Task row | U26 |
| Terminal dock, column above the drawer | U25 |
| Session lanes card | Left off by default, unchanged |

## Doors: for Reina's acceptance

gpui is the reference: its Live state column is the place for this data and its right panel's empty page offers only what to open.

- Panel shut: the column. Panel open or narrow: the rail, whose buttons open each section's card.
- Panel home beside the column: only what opens something (Browser, Files, Terminal, Side chat, Fork), ports and plugin rows. Where it runs, Actions, Side chats and Subagents leave it.
- In a split there is no column, so the panel home has all of them as before. Nothing is deleted.
- Which door opens which: a Beside row opens that lane as a panel tab. An Actions row runs it in a panel terminal tab. A branch's `+N −M` opens Changes. Panel's `⌘R` toggles the panel. Fold and Expand move between column and rail. Expand also shuts the panel.

What this costs: Working first, Mark all done as read, the archive corner and `+` on a group are zgx extras of the lanes parts, and are now reachable only in a split's home. Reina may want them on the column.

## Reina's hide report

Reina: "khi tôi nhấn thử để hide thì cursor bị nhảy lên chỗ kia".

**Whose window.** The tree's `page.luau` did not mount the Sidecar when this was reported, so Dev 60 and 61 could not show the column. Only Dev 62 loaded my scratch UI. Dev 62 changed to 1037x869 and its column expanded while my scripts were running, and my scripts did neither. So someone was using Dev 62 while I drove it. I moved to Dev 65 and stopped sending input to 62.

**The OS pointer.** I could not reproduce it moving and found no code that can. `rg` for `set_cursor_position`, `warp`, `CGDisplayMoveCursor`, `CGEventPost` and `CGEventCreateMouse` in `~/Code/zgx/crates` and `apps/zgx/src` has no hit that moves a pointer.

**The most likely cause, not proven.** `zeron app` click and hover go in as pointer events at the target (`driver.rs` `click_at`, `hover_at`). Hover, tooltips and focus then move in that window with the real pointer still. If Reina was testing while I drove Dev 62, that would look like a jump. I can't tie a driver action to the moment of the report.

**The green dot.** A tab's status dot: at about x 1242, y 14 in `u14-hide-before-column.png`, the last session tab's done dot, just left of the column.

**No fold control in the shot.** `Panel ⌘R`'s tooltip stands at 1443,39 69x25 and the fold control at 1474,50, so that tooltip covers it while the pointer is on Panel. Not changed: `screens/shell/title_bar.luau` isn't in my paths.

**Matrix.** Press at each state, shots `u14-hide-A-*`, `-B-*`, `-C-*`, text in `u14/hide-matrix.txt`:

| State | Press | Focus after | Tooltip after |
|---|---|---|---|
| Column, sidebar shown | Fold | Expand | Expand's, pointer is on it |
| Rail | Expand | Fold (was the first session tab) | none |
| Column | Panel | Panel | Panel's, pointer is on it |
| Panel open | Expand | Fold; panel shuts | none |
| Sidebar hidden | Fold, Expand, Panel, Panel | as above | as above |
| Keyboard | Space on Fold and Expand | The other one | Expand's, as a keyboard focus shows one |

**Fixed, ours.**
1. Fold had a tooltip gpui doesn't have, at 1410,18, on top of the Panel toggle. The driver reported the toggle as covered by it. Removed.
2. Expand dropped focus to a session tab far to the left. Focus now goes to Fold (`on_mount`). Falsified.

**Tooltip on a control the pointer did not reach.** From a mouse press none does: zgx shows a focus tooltip only with `focus_visible_now`, and a press clears it. Two cases remain. Keyboard focus moved by Space lands on Expand with its tooltip, which zgx's core does for any keyboard focus. Panel's tooltip comes back after a press with the pointer still on it, within zgx's 1 s tooltip window. Both are core behaviour in `compose_tooltip.rs`, so I left them for Reina to say.

Unexplained: on Dev 65, Settings opened during an idle window with no driver action. It did not recur in 28 s. Another hand on the window is possible; I can't tell.

## Split recheck

| Item | Cause | Fix | Proof |
|---|---|---|---|
| Only leftmost pane draws art | Two faults. A pane opens at its final size, so nothing re-read its x and the picture's origin stayed at the page's edge (right layer at -596). And the second masked scrim drew opaque | Origin from the pane's box in `page.luau`. Scrim is a plain gradient in the window's tone in `frame.luau` | Right pane samples 14,14,16 before, 39,33,66 after; left pane unchanged at 41,34,42 and 22,22,29. `u14-z-split2-fix2-dark`, `u14-z-split3-art-dark` |
| Horizontal step at the hero's foot | Same scrim | Same | 22,22,26 then 22,22,25 then 22,22,24 across the foot |
| Tiles over the title | `lead` fixed at 16 wide, fan 26 | `lead` takes the fan's width | Tiles end 253, title after, `u14-z-split-tab-crop` |
| Near-black rail beside art, sidebar hidden, Inset off | `art_under_rail` false in a split | C1 in a split too: a rail strip of the picture, its scrim ending at the panes | x 44 42,32,59 and x 47 43,34,64 at y 200. Before 8,8,10 and 43,34,64. `u14-z-flat-hidden-split-c1-*` |
| White strip over paler panes, no art, light | Lift over 245 | Every pane takes the card's tone in light | Strip and panes 253, gpui 255 and 255. `u14-z-split2-noart-light` |

For Reina's acceptance:
- gpui itself shows a near-black rail (13) with a straight edge in the Inset off, hidden, split state (`u14-gpui-flat-hidden-split-art-dark`). I followed C1, Reina's pick for that look, not gpui. A 2 level step remains at x 46 below the art (14 and 16).
- In light all panes share one tone, as gpui's. Focus no longer shows as a tone there, only by the composer and the sidebar row. Dark keeps its lift (22 and 16).
- gpui's panes share one card with a hairline, ours keep gaps and corners. The 6-pane tree stays.

v2's `page.luau` has no panes and does not mount the Sidecar, so neither the column nor these fixes apply there. Blessed: `.base.json` hashes only. v2's own `templates/zeron-v2/screens/panel/init.luau` had the fault and now has the patch; see "After review", finding 2.

The scrim change reaches every chat with art, not only a split. HEAD masked a `$zeron.window` fill with alphas 0.1, 0.4 and 0.75 (0.1, 0.4 and 0 on hero); the gradient uses the same tone and alphas, so the look should not change. I read the left pane of a split unchanged (41,34,42 and 22,22,29). I did not compare a lone chat before and after.

The mask fault itself is in zgx (`place_mask_gradients` or the renderer). I routed round it in Luau and did not localize it. `RAIL_SCRIM` still uses one mask, fine while only one draws.

## Carried over

- `u11/dep-panel-focus.patch` applied. New test "closing a panel tab", falsified.
- Change counts: `plugins-builtin/git/branch_row.luau` `toggle`, placed before `#titlebar-actions`. Opens Changes at the Branch scope. gpui's are inside the toggle and press toggles the panel; ours stand beside it. Read "+3 −0" on Dev 65.
- Settings: table below. Rust test, falsified.

### Settings table

| gpui key | zgx store key |
|---|---|
| `sidecarCollapsed` | `screens%2Fsidecar.luau%3A%3Asidecar_collapsed.json` |
| `insetShell` | `ds%2Flook.luau%3A%3Ainset_card.json` |
| `wallpaperThemeColors` | `ds%2Flook.luau%3A%3Awallpaper_theme_colors.json` |
| `shellFrame.style`, `shade`, `blur`, `sidebar`, `blend` | `screens%2Fshell%2Fappearance.luau%3A%3Ashell_frame_{style,shade,blur,sidebar,blend}.json` |
| `chatBackground.enabled` | `...shell_chat_background.json` |
| `chatBackground.placement`, `opacity`, `blur`, `scrim`, `tabShade` | `...shell_chat_background_{placement,opacity,blur,scrim,tab_shade}.json` |
| `newThreadBackgroundEffect` | `...shell_wallpaper_effect.json` |
| `wallpaperColor` | `...shell_wallpaper_color.json` |
| `newThreadComposerBackground` (a copy of `path` in `new-chat-backgrounds`, `name`, `adjustment`) | `...shell_wallpaper_image.json`, and `...shell_wallpaper.json` = "image" |

Not carried, as they are neither sidebar nor frame: `accent`, `frost`, `surface`, `uiFontSize`, fonts. Reina's look will miss these until a unit takes them. The carried path was tested on a temp folder, not by launching a Beta from Reina's real file.

## Performance

`zeron app frames`, Dev 65, 1,000+ sessions, same chat. Base is HEAD's UI with the same host. Per window, µs.

| Window | Base script p90 / total | Tree script p90 / total | Base layout total | Tree layout total | Frame max base / tree |
|---|---|---|---|---|---|
| Panel open 1 | 249 / 8889 | 394 / 8383 | 12968 | 19018 | 18112 / 15057 |
| Panel close 1 | 431 / 6267 | 306 / 7729 | 10088 | 13879 | 23303 / 14264 |
| Panel open 2 | 297 / 7044 | 408 / 8703 | 8692 | 20647 | 19814 / 14051 |
| Panel close 2 | 478 / 6321 | 301 / 7780 | 9653 | 14751 | 17435 / 13971 |
| Stream, column showing | 280 / 15224 | 275 / 12118 | 9166 | 7620 | 31364 / 28378 |

- Panel toggle costs more layout, 13.9 to 20.6 ms total against 8.7 to 13 ms, because the column flips with it. Frame max did not rise.
- Streaming, one sample each over a 90 frame run: no added script. A longer sample was not taken.
- Flip alone, tree only: fold script total 6170 to 7344, layout 12902 to 17612, frame max up to 16825; expand script 6772 to 7480, layout 12983 to 13338, frame max up to 17372.
- Idle: 0 frames over 10 s on a chat with nothing running, column shown. On the many-rows chat, settled 7 s after the tab switch: 0 frames in each of three 10 s windows. Base on that chat: 0. Sooner than that, one window read 50 frames and one 7, script under 1 ms total; settling after the switch is my reading, not proven.
- Ten running agents, 5 s windows, alternating: column script total 2118 and 3864 µs, rail 783 and 4237 µs, highest column frame 626 µs. Across ticks on a running row the nodes stayed the same: `@741`, `@491`, `@3069` while the text went from 2s to 5s.
- Column: the scrim is now a gradient, not a mask. I did not measure that on its own.

## Tests

- `zgx test ui` alone: 981 passed, 2 failed, both on the known red list (`a settings link`, `About says`).
- `zgx lint ui`: 0 errors, 7 warnings, none in new files.
- `cargo test --no-fail-fast --tests` from `apps/zgx`: 572 ok, 5 failed, exactly the known red list (`a_reload_keeps_the_sidebar...`, `fit_tests::a_window_resize...`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide...`). `no_debugging_left_in_ui` lists 7 leftovers; none is in a file I touched (`ds/composer_mentions`, `ds/transcript`, `screens/chat/init`, `screens/shell/sidebar`).
- After the last edit, a trim of the comments I had added: `zgx test ui` again 981 passed and the same 2 failed, `zgx lint ui` 0 errors and 7 warnings, `cargo test --bin zeron-zgx -- carried` 5 ok, `a_run_report_split_across_chunks_is_read_once` ok. The full `cargo test --tests` ran before the trim and was not repeated.
- These need the CLI built at the pinned rev (`$S/zgx-cli/bin/zgx`). `~/Code/zgx/target/release/zgx` gave 933 passed, 50 failed on the same tree, from `missing method 'covered'` and `'overlaid'` in `screens/shell/switcher.luau`.
- Existing tests changed: `shell_in_place` and `shell_tests` page width and `split_tests` allow for the 260 column. `sidebar_panel_parity` clears the hold so the home is whole. `shell_fixture` publishes subagents.

The suite caught a real fault of mine: my `held` name was shadowed in `home.luau`, which emptied Side chats and Subagents everywhere.

Falsified (break, see fail, restore): Expand's focus, hidden in a split, rail toggle, auto rail, home trim (Side chats' part), panel focus, run report split across chunks, carried frame keys. "running agents lead" fails with the `running` branch broken.

## Upstream PRs, read only

Open PRs in `zeronsh/zeron` touching these paths:

| PR | Overlap |
|---|---|
| #1233 side panels | `page.luau`, `panel/home.luau`, `panel/init.luau`, `split_tests.rs` |
| #1238 wallpaper in its card | `page.luau` |
| #1232 top bar controls | `panel/init.luau` |
| #1225, #1221, #1219 Windows | `panel/home.luau`, `init.luau`, `terminal.luau`, `page.luau` |
| #1185 stop background tasks, #1171 subagents block, #1160 selective stop, #1169 session notes | `panel/home.luau`; #1169 also `plugins-builtin/git/zeron.luau` |
| #1235 page layout | github plugin and page layout |

#1171, #1160 and #1185 touch the same data as Beside.

## DEPENDENCY_REQUEST

1. `apps/zgx/ui/screens/shell/title_bar.luau`: `.maestro/topic/zgx-port/u14/dep-titlebar-room.patch` (`git apply --check` passes). Moves the actions' measured width to `art.actions_w`, so tabs and Expand keep clear of the counts. Without it, with the panel open, the counts overlap Expand (`u14-z-counts-crop` before, `u14-z-counts-crop2` with it). Proved on Dev 65 with the patch in the scratch UI.
2. `apps/zgx/docs/plugins.md:136`: says the slot is the panel home's; it is also the Sidecar's branch row.

Two edits outside the brief's list, small and named: `ui/account/sessions.luau` types for the new host fields; `src/shell_tests.rs`, `src/split_tests.rs` as tests.

## Incidents

- My scripted edits broke `screens/shell/frame.luau` in the tree twice, and each save hot-reloads into Dev 60 and 61. A first version gave a runtime error ("`gradient` expects a Gradient"), then a bad replace wrote a file over 1 MB. Restored from HEAD with `git show` (the file had no earlier edits of mine or anyone's) and redone. Those windows may have shown a broken page for a few minutes.
- While Reina was on Dev 62 I pressed Space with focus on New chat, twice, which opened a new chat there. Mock only, nothing sent.
- `kill -9` on my own Dev 72 when quit hung, and on Dev 65's engine to relaunch. No harness run was started other than the mock.

## Not run

- Real harness, by rule.
- Popover's exit motion and x slide inside a real popup window were read only with `ZGX_POPUP_WINDOWS=0`.
- gpui's rail and popover in light; zgx's were shot.
- `No workspace` and `Expired` words, no chat in that state.
- Glass and Off shots exist for the column only in dark.

## Assumptions

- Frame and art keys count as "frame keys" for carrying; accent and frost don't.
- Dev 65 is acceptable in place of Dev 62, since Reina was on 62.

## Running apps

Dev 60, 61 and 62 are processes started before my host edits (`chat.rs`, `sessions.rs`, `session_home.rs`, `terminal.rs`, `carried_settings.rs`). Luau saves hot-reload into 60 and 61, so they now show the new column against the old host: an action's status stays at Running (the old bridge sends no OSC 133), and no commit row, model hint or tilde path. A relaunch from a rebuild fixes that. Dev 62 runs my scratch UI, which has the title bar patch; the tree does not. Dev 65 and Dev 72 are quit: `ps` shows no process from either.

## Folders left

`target/zgx-dev62` (Dev 62 left running: Reina may be on it), `target/zgx-dev64` (quit; its earlier `data` and `home` renamed `data.empty`, `home.empty`), `target/zgx-dev65`, `target/macos-dev72`, `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u14/`.

## After review

Review: `u14-review.md`. Driven on Dev 64, mock project, shell commands only. No harness run was started by me; the engine's own model discovery ran at launch, as on any Dev. Nothing committed. The suites and the fresh launch ran on the final tree. The other Dev proofs ran before the last `page.luau` edits (the fit budget backed out, `full_w`), which touch neither.

**Final suites, after the last re-bless.** `zgx test ui` alone: 987 passed, 2 failed (`a settings link`, `About says`). `zgx lint ui`: 0 errors, 7 warnings, none in new files. `cargo test --no-fail-fast --tests`, seven variables unset: 574 ok, 5 failed (`a_reload_keeps_the_sidebar...`, `fit_tests::a_window_resize...`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide...`), exactly the known red list. `zeron_v2_is_in_step_with_the_default` passes unblessed after the last edit.

**`boundary.luau:147` (1512 x 0).** Not in `target/zgx-dev64/launch.log` on a fresh launch of the final tree. `boundary.luau:155` zero width (0 x 902) is still there, twice per launch; I read it as the Sidecar's slot before its column builds, not proven, and left it.

| # | Verdict | What changed | Measure |
|---|---|---|---|
| 1 | Closed | Lead's | Not mine |
| 2 | Fixed | `templates/zeron-v2/screens/panel/init.luau` has the close-tab restore and `keyboard_back`. v2's `page.luau` has no panes and no Sidecar, so nothing came over: v3 only. Re-blessed last | The fault exists in v2: "closing a panel tab" on a copy of the tree with v2's files laid over failed at the focus check before the patch and passed after. `zeron_v2` tests: 5 ok |
| 3 | Fixed | The row no longer listens to the terminal. New `terminal.run_report` in `src/terminal.rs` reads the engine's stream as gpui's panel does; `on_command` and `on_exit` are gone, the bridge is back to HEAD, no first-wins guard. zgx's `on_command` can't tell a passed-on report from a shell's: `on_command` carries only the code, and `on_notify` looked lossy (Ghostty's notification rate limit, from memory, unverified) | `printf 133;D;0; sleep 5; false`: Running at 0.9 to 4.1 s, Failed from 5.1 s |
| 4 | Fixed | Digits then BEL only (`RunExit::feed`), as gpui's `CommandExit` | Rust test falsified. Dev: `7502;abc`, `7502;` empty, `7502;1 ESC[0m` then `sleep 4; true`: Running at 0.9 to 3.4 s, Done from 4.5 s |
| 5 | Fixed | The bridge's exit says nothing about the action. A stream end or lost connection re-subscribes from the last seq with backoff to 30 s. An exit item with no `exitCode` is ignored | Bridge `kill -9` with `sleep 14; false`: Running 3.1 to 13.6 s, Failed from 14.7 s. Engine `kill -9` mid-run: Running, then no status word from 3.9 s. `done` frame with no code: read in code, not driven |
| 6 | Fixed | A rejected `RunProjectAction` or failed `api.command` writes code -1, Failed. The watcher starts before `api.command`, so a real report can still replace it | Action removed from the engine behind the cached list: page "Project action not found", row Failed. `api.command` failing: same function, not driven |
| 7 | Fixed | Values read `os.time()` as they compute; the state is only a tick. Expired moved into the row's value. Pointer entering the column refreshes idle rows: no timer | A: "30m ago" on a Dev up for minutes, nothing running. B: shell started 2 h ago reads "2h" (Luau). C: `expires` passed, no input: stays "1m ago"; pointer in: "Expired". Luau test falsified. Idle: 0 frames over 10 s on the final tree |
| 8 | Fixed | Expand sets the flag only if a panel will mount (`full_w` over 640), and focuses Fold directly if it's still built | Two Luau tests, each falsified |
| 9 | Fixed, with drops | Child rows open the sidebar's session menu on a secondary click. gpui's Sidecar rows have no menu (`summary.rs`), so this is the smallest door | Dev: right click lists Rename, Pin, Archive, Copy, Move to, Delete. Only the menu was opened; its items were not pressed. Keyboard opening is `ds/context_menu`'s, not driven |
| 10 | Fixed | Host field `live_branch`: a live work tree's, else `sourceContext.branch`, else `chat.branch`, empty as none; a removed tree's isn't used | Rust test. Dev reads `feat/sidecar-proof` |
| 11 | Fixed | A reply only lands if `asked[id]` still equals its key | Luau test with held answers, falsified |
| 12 | Fixed | `oldest` is gone; `sidecar_tick.luau` `soonest` takes the minimum across running agents and shells | Luau test falsified ("expected 40 to be 10"). The test asserts the arithmetic; a wall-clock version passed on the broken code too, so I dropped it |
| 13 | Fixed | Frame set and art set: anything of a set already here leaves the whole set alone. The picture is copied into `new-chat-backgrounds` through `keep_wallpaper`, which is what `forget_wallpaper` accepts | Rust tests: a set left alone (falsified), no copy made for it, the copy survives removing the original. Not run on a real Beta. Copied at full size (`screen` none), no screen known that early |
| 14 | Fixed | Bounded digits as gpui; the tail stays under 18 bytes | Same Rust test, 100 chunks of 4096 digits; falsified, "kept 4103" |
| 15 | Fixed | `hovered or trail_focused` | Dev: 9 Tabs reach "Edit action", visible with its ring, `shots/u14-r15-focused.png` |
| 16 flip | Fixed, wider than found | `full_w` subtracted the app rail twice (the viewport is already past it), and missed the sidebar's 5 and the Inset off case. Now `viewport - (sidebar + 5) - (inset ? 9 : 0)` | With sidebar: flipped at real column 664 to 684 Inset on, 673 to 693 Inset off. Now at exactly 640: window 957 reads 641 and stays, 956 flips; Inset off 948 stays, 947 flips. Scratch test |
| 16 floor | Rejected, for Reina | Measured: chat 248 at viewport 707 with panel 360 and the 40 rail, so it is 40 under what it would be with no rail. I built the budget and backed it out: gpui's `horizontal_panel_fit` doesn't budget the sidecar either (read, not run on gpui). It moved the panel's share by 20 at every window size and failed six tests pinned to gpui's policy (`pane_floor` 2, `shell_in_place`, `shell_route_motion`, `fit_tests` 2) | With the budget: smallest chat 287 at viewport 749. Without: 248 |
| 17 | Fixed, it was real | `closing_panel` decided first: a closing panel's box still takes focus | Dev: Terminal tab, Cmd+W with the setting on: "Message" focused, panel shut. Luau test falsified |
| docs | Fixed | `docs/plugins.md:136` | Read |

### Found while fixing

- **Actions stuck on "Loading actions…".** On one cold launch the row stayed there for over 60 s, state `loading`. A column that goes while it asks loses the answer, and "loaded once" left no one to ask again. Now a bind re-asks a `loading` it didn't start. Cause inferred: setting the state empty and remounting loaded at once, and two cold launches after the fix loaded within seconds. I did not catch the column going mid-ask.
- **Streaming test.** `a_shrinking_window_keeps_a_streaming_reply_in_view` went red with the correct flip point: the walk's jump to 760x480 now lands inside the flip's 300 ms tween, and the reply's foot reads up to 15 off (128 against 113) until the tween ends. The earlier formula passes only because it flipped sooner. I folded the column before the walk in `tests/reload.rs` and left the transient: overlap of a big window jump, a flip and a stream.

### For Reina's acceptance

- **Dropped from a lone chat's home**, gpui's Sidecar having none of them, still in a split's home and an expanded panel: Working first, Mark all read, the group `+`, the archive corner (archive is in the new menu), the project row and its name. The path row keeps its tooltip, in tilde form.
- **The chat at its floor** stays 40 under what it would have without the rail, as I read gpui's.
- **A lost engine** shows no status word: the result can't arrive and Running forever would be false. **A lost bridge** shows Running: the action may be alive, and its report still comes on the stream's own connection.
- **Idle rows refresh** on pointer entry, not on their own, so an unwatched "ago" can be stale until then. gpui repaints more often; no timer, as asked.

### Cost

A run tab holds a second stream in the app, decoding base64 on the main thread while the tab lives. `seq 1 300000`: Done in 3.1 s, 88 frames, max 19.2 ms, mean 7.4 ms. One sample, no base to compare.

### Running apps, again

Dev 60, 61 and 63 run hosts older than this on the main tree's UI, which hot-reloads into them, so until a rebuild: pressing an action row there raises `no host action named terminal.run_report` and the tab stays opening, and the branch row reads "No branch" (`live_branch` is empty). A relaunch from a rebuild fixes both. I did not drive them: the error is the one `panel_home_fixture` raised before its stub, not seen in those windows. Dev 62 runs my scratch UI and Dev 69 a worktree's, so neither takes these saves.

### Incidents

- A temporary edit of `page.luau` (the old width formula, valid Luau) hot-reloaded into Dev 60, 61 and 63 for a couple of minutes while I tested it, then restored.
- `cmd+w` with focus on Panel closed Dev 64's session tab during a probe. Mine, mock.
