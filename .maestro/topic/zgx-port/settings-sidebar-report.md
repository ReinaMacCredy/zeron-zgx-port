# Settings' list and the sidebar toggle

Base `63efb40da`; HEAD moved to `355ca1a66` (the coordinator's `session_tabs.luau` commit) while this ran. Nothing committed. No zgx fork change.

Readings are from Dev 67 unless marked. I started on Dev 61 as briefed and moved when its route and fold state changed between my calls; the coordinator says Reina was most likely using it. Dev 60 was never driven. Dev 61 readings used here: the HEAD rects for the open sidebar at width 256, and the shots `after-chat-open-dark` and `fullscreen-state-dark`. Everything else was re-taken on Dev 67.

## Result

| What was asked | Result | Layer |
|---|---|---|
| List keeps its place and width through the toggle | Done: `#settings-nav 51,42 242x902` through ⌘B and a press on the toggle, open and folded | Dev, Luau |
| Same when the sidebar was folded before Settings opened or when it closes | Done: same rect in both; list x no longer differs by 1 | Dev, Luau |
| Leaving Settings, the sidebar is as its toggle left it | Done: folded stays folded, open stays open | Dev, Luau |
| No jump in or out | Done: Back/Forward, tabs, toggle identical frame by frame; seam identical on Dev | Luau, Dev |
| Narrow window as gpui | Done: list stays whole, page narrows | Dev, Luau |
| Toggle as gpui on Settings | Done: stays in place, muted and inert | Dev, Luau |
| Full screen | Done: real full screen driven, bar and list hold in both states | Dev |

## What gpui decides

- `crates/ui/src/shell.rs:5410-5414`: `toggle_sidebar` returns early on `Route::Settings | Route::Skills`, with the comment that flipping would only change what the chat route shows after Back. Dev 72 confirms it: ⌘B on Settings reports handled, `sidebarCollapsed` stays `true`.
- `shell/panel_layout.rs:150`: `sidebar_pinned_open` is true on Settings. `fit()` on any non-chat route returns the sidebar shown at `settings.sidebar_width`, so no fit hides it.
- `shell.rs` `render_settings_page`: the nav is `flex_none` at 238, the page `flex_1 min_w_0`. A narrow window takes room from the page and the nav never hides.
- The title-bar cluster is painted before the Settings backdrop (`inset_0`, `occlude`, 45% scrim), so its toggle is dimmed and unreachable, not removed. From the code; not clicked on Dev 72. Its glyph still reads `sidebar_collapsed`.

## What changed

- `screens/shell/settings.luau`: `M.View` loses `collapsed`, `list_open`, its animation and its `hidden`. The list is `M.list_w()` wide. Its row's left padding now cancels the page's 4 or 5, so the list is at x=51 in both states (it was 51 or 52).
- `screens/shell/init.luau`: `shell.toggle_sidebar` does nothing on Settings. The root's Escape leaves Settings when nothing holds focus.
- `screens/shell/title_bar.luau`, `ds/title_bar.luau`: new `can_toggle` prop; on Settings the toggle is disabled and its glyph drawn at 0.45.
- `screens/shell/top_bar.luau` (approved addition): `list_past()` and `page_edge()` are the one source for the edge; `nav_left` and `options_x` read `page_edge()`. `art.page_left` itself is untouched.
- `screens/shell/page.luau` (approved addition): `#title-seam` `left` reads `top_bar.list_past`. The expanded panel's room subtracts `settings.list_w()` whenever Settings shows. That read sits inside the `if expanded()` branch, so nothing wakes it while not expanded. No card or art geometry changed.
- `templates/zeron-v2/screens/shell/init.luau`: same ⌘B guard and same Escape; `.base.json` blessed. v2's Settings is a full window and passes no `collapsed`, so its only other change comes from the shared files.
- `tests/settings_in_place.test.luau`: two tests.

Two things beyond the brief's wording:
- **Escape fallback.** A press on a disabled bar control clears focus, and Escape then did nothing on Settings. The same already happened with a disabled Forward at HEAD. Now that Reina can press the muted toggle it would be easy to hit, so I fixed it in the root handler.
- **`page_edge` reads `rail.W` directly** rather than `art.page_left + past`. `page_left` updates after layout, so adding to it would be wrong during the entry.

## The bar, entering and leaving (x in points)

1512x949, sidebar width 242 (Reina's). Folded measured first.

| State | Page | Toggle | Wordmark | Back/Forward | Tabs | Seam | List |
|---|---|---|---|---|---|---|---|
| Folded | chat | 88 | none | 120 | 182 | 46, hidden | |
| Folded | Settings | 88 disabled | none | 120 | 182 | 46, hidden | 51, 242 wide |
| Folded | Settings after ⌘B + press | 88 disabled | none | 120 | 182 | 46, hidden | 51, 242 wide |
| Folded | back on chat | 88 | none | 120 | 182 | 46, hidden | |
| Open | chat | 88 | 122 | 301 | 363 | 293 | |
| Open | Settings | 88 disabled | 122 | 301 | 363 | 293 | 51, 242 wide |
| Open | Settings after ⌘B + press | 88 disabled | 122 | 301 | 363 | 293 | 51, 242 wide |
| Open | back on chat | 88 | 122 | 301 | 363 | 293 | |
| Full screen, folded | chat and Settings | 12 | none | 54 | 116 | 46, hidden | 51, 242 wide |
| Full screen, open | chat and Settings | 12 | 46 | 301 | 363 | 293 | 51, 242 wide |

At HEAD with the sidebar open (Dev 61, width 256), opening Settings moved Back/Forward 315 to 120, on top of the wordmark at 122-160; tabs 377 to 182; seam 307 to 46, into the traffic lights.

**Folded, nav by the traffic lights above the pinned list:** nothing overlaps. The bar's controls end at y=33 and the list's card starts at y=42, under "Back to chats". There is no wordmark when folded. Shot: `settings-sidebar-after-folded-dark.png`.

## Muted toggle against a disabled Forward

Sampled from the shots: darkest or brightest pixel in each control's box, background beside it.

| Theme | Background | Toggle at 0.45 | Disabled Forward |
|---|---|---|---|
| Dark | 8,8,10 | 73,73,75 | 75,75,77 |
| Light | 245,245,246 | 167,167,168 | 170,170,170 |

Within 3 levels. `SidebarIcon` draws in `$text.secondary` directly, so the disabled colour does not reach it; hence the opacity.

## Expanded panel on Settings

| State | Code | Panel | List |
|---|---|---|---|
| Folded | this change | 297..1507 | 51..293 |
| Open | this change | 297..1507 | 51..293 |
| Folded | old condition restored | 51..1509 | 51..293, covered |

The falsifier shows the panel covering the whole list, not running far past the window: the row shrinks it to start at 51. Its right edge is 1509, past the window's 1507 gutter by 2, and inside the window. The same 1458x902 box is what the panel has on the chat when folded. Shot: `settings-sidebar-expanded-folded-oldcondition-dark.png`.

## Narrow window

gpui has no narrow case for Settings: the nav never hides or shrinks. Measured at 190% zoom, which gives 796 points wide, just under zgx's 806 minimum.

| State | List | Page | Panel |
|---|---|---|---|
| Open | 51, 242 wide | 298, 492 wide | closed |
| Folded | 51, 242 wide | 298, 492 wide | closed |
| Panel open | 51, 242 wide | 298, 113 wide | 416, 375 wide |

With the panel open at this width the fit hides the sidebar on the chats, so the bar stands closed up on both pages and does not move. The Luau test also resizes to 500 wide and the list holds.

## Frames

| Measure | Result |
|---|---|
| ⌘B + press on Settings, open | `nothing ran` |
| ⌘B + press on Settings, folded | 1 frame from the 4 input events, 1 binding on `#shell-settings` (focus), nothing from the list |
| Same toggle at HEAD | frames from `shell_top_bar_reveal` and the `#settings-nav` binding, running with the list's fold |
| Entering Settings, folded | 1 frame, 4 runs |
| 10 s idle, chat | `nothing ran` |
| 10 s idle, Settings | `nothing ran` |

One earlier idle reading showed a single 407 ms frame. That was a full script reload from a save to a Luau file, not idle work; the repeat above is clean.

## Falsified

Each was broken, the test run, then restored. All failed as expected.

| Broken | Test failure |
|---|---|
| ⌘B guard off | `the command, open: folded true` |
| Button guard off | `the button, open: folded true` |
| Escape fallback off | route stays `/settings/general` |
| List follows the fold | `folded first: 51,42 0x853` |
| List hides for the fit | `folded first: 51,42 0x853` |
| `list_past` returns 0 | `open in 1: nav 120,9 … tabs 182,0` against `nav 315,9 … tabs 377,0` |

The "hides for the fit" mutation fails at the folded check, before the test's 500-wide resize, so that resize assertion was not separately falsified. Narrow is also proven by the Dev table above.

## The coordinator's conditions

- One source for the edge: `top_bar.list_past()` feeds `page_edge()`, which `nav_left` and `options_x` read, and `#title-seam` reads `list_past` directly.
- `options_x`: uses the same function. Its button lives in `#shell-sidebar`, hidden on Settings, so there is nothing to measure there.
- Edit 3: subtracts `settings.list_w()`, the width the list really has. The note that the page's room is read only while expanded still holds, since the read is inside the `expanded()` branch. The comment that Settings' list stands where the sidebar does, in this row, still holds and is now true in both states.
- `art.page_left`, `#shell-page-card`, the card origin, `art_left` and `frame.luau` are untouched.
- v2's `page.luau` has no `#title-seam` and no `top_bar`, and its Settings is a full window with no panel beside it, so neither `page.luau` edit applies there. `.base.json` was blessed without carrying them over.

## Differences from gpui

- **Shape.** gpui's Settings floats as a centred card over a scrim, with the title bar dimmed underneath and its own Close. zgx's stands in the page's place under a live top bar. This predates this unit. Back, Forward and tabs stay usable over Settings on zgx.
- **Toggle look.** gpui's is dimmed by the scrim along with everything else. zgx mutes that one control and leaves the rest of the bar live. Traffic lights stay bright on zgx.
- **List width.** gpui's nav is a fixed 238. zgx's is the sidebar's width, shared and draggable, as before.
- **Panel beside Settings.** gpui has none. zgx's panel still takes its room beside the list, down to the 113-wide page above.
- **Skills.** gpui's guard also covers `Route::Skills`. zgx's guard covers Settings only; no Skills route was checked here.

Reference shots: `settings-sidebar-gpui-folded.png`, `settings-sidebar-gpui-open.png`. The sections differ (gpui on Appearance, zgx on General), so these show structure and are not pixel comparisons.

## Tests

Run with the seven variables unset, nothing heavy alongside, on my diff over `355ca1a66`.

- `zgx test ui`: 924 passed, 2 failed. Both are on the known red list: `a settings link (About's rows)` and `About says which Zeron this is`.
- `cargo test --no-fail-fast --tests`: 5 failed, all on the known red list: `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`, `fit_tests::a_window_resize_moves_everything_one_way`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`.
- I read each failure's message. None names a line this change added: the leftovers are `print(`s in other files, the fit failure is a file's … in a resize, the reload failure is `chat.catalog_on` having no host action, and the slide failure is 16 script runs against 0. Since that one tests the bar I edited, I ran it with my six Luau files swapped to `355ca1a66`: also `left: 16, right: 0`. So the failure is inherited and the toggle's opacity adds no script runs to the slide.
- `zeron_v2_is_in_step` passes after the bless.
- New tests: `the sidebar's toggle and the window's fit never reach Settings' list`, `the bar stands still going into Settings and out of it, frame by frame`.

## Shots

In `.maestro/topic/zgx-port/shots/`, prefix `settings-sidebar-`:
- Before, Dev 67: `before-open-dark`, `before-collapsed-dark`, `before-open-light`, `before-collapsed-light`.
- After, Dev 67: `after-open-dark`, `after-folded-dark`, `after-open-light`, `after-folded-light`, `after-chat-open-dark` (this last from Dev 61).
- Others, Dev 67: `expanded-open-dark`, `expanded-folded-dark`, `expanded-folded-oldcondition-dark`, `narrow-open-dark`, `narrow-folded-dark`, `narrow-panel-dark`, `fullscreen-open-dark`, `fullscreen-folded-dark`.
- gpui, Dev 72: `gpui-folded`, `gpui-open`, `gpui-after-cmdb` (taken on the chat route by mistake; shows nothing about Settings).
- `fullscreen-state-dark` is a leftover from Dev 61; ignore it.

## Not run, left, assumptions

- gpui's toggle being unreachable under the scrim is from the code. I did not press it on Dev 72.
- Full screen was driven through a temporary `ui.command` in `init.luau`, removed after, with the file diffed against its saved copy.
- During proofs I swapped my six Luau files to HEAD three times, to take before-shots, compare layout warnings and run the slide test at base, and restored them each time. Those saves hot-reloaded Dev 60 and Dev 61 as well.
- I set Dev 61's zoom, theme and sidebar width to 242 before moving off it, and reset zoom. Theme and width were left as set, dark and 242, and Reina may have seen these change.
- The Dev 61 window was not quit: Reina may be using it.
- Folders left: `target/zgx-dev67`, `target/macos-dev72`. Both Devs quit. I stopped Dev 72's engine.

## Incidental, not fixed

- A press on a disabled Back or Forward clears focus. Escape now still leaves Settings, but other key handling that relies on focus there is unchanged.
- The expanded panel's right edge differs by page: 1509 on the chat folded, 1508 on the chat open, 1507 on Settings. The chat cases are outside this change.
- Layout warning `boundary.luau:155` (a zero-width switch) shows the same at HEAD. `page.luau:1702` (`#shell-page` overflows its clip by 42) showed on a new chat with art after my edits; I did not compare that one at HEAD, and this change does not touch that page's content.
- On Dev 61, `shell_collapsed` went true across a `shell.toggle_files` call; this was most likely Reina's hand in that window and did not reproduce on Dev 67 or in later Dev 61 tries.
