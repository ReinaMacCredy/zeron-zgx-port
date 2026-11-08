# U15b report: the composer looks like gpui's, in real popups

Working tree only on `main`, nothing committed. No zgx fork commits. No new settings. All proofs on `Zeron Beta Dev 64` (mine) against isolated `Zeron Dev 72` (gpui). Shots: `.maestro/topic/zgx-port/shots/u15b-*`.

## What the first finding was

The brief's first hypothesis (popups go solid to `surface.overlay`) was false: `system.popups_blur` is true on macOS (`src/transparency.rs:28`), so the tint path ran. The real cause: a menu's fill `#111113a6` is translucent, so zgx's `popup_window.rs` `Material::of` puts AppKit's Menu/Popover material behind it. Captured alone the popup read 35 (flat material), composited on screen 20-22. gpui has no such layer: its fill is a 15% tint over its own 16 pt blur of its own page, which lands on 12.

Fix: a new glass kind `popup` that is opaque with gpui's landed tone (`zeron.popup.tint` 12 dark, 254 light; `zeron.popup.solid` 39,39,42 and 255 with frost off). An opaque fill gets no AppKit material, so what is captured alone equals what is on screen, and no art can show through.

## Menu tone against gpui

Real popup windows, no `ZGX_POPUP_WINDOWS=0`. zgx sampled from `popcap2` (window alone and composited; the two are now the same). gpui sampled in its own window. Fill, then selected row. Art and no art gave the same numbers on zgx; gpui varies by 1 either side with what is behind.

| Surface | Frost on dark: gpui | zgx | Frost on light: gpui | zgx | Frost off dark: gpui | zgx | Frost off light: gpui | zgx |
|---|---|---|---|---|---|---|---|---|
| Slash | 12 (11-13) / 36 | 12 / 36 | 254-255 / 240 | 254 / 239 | 39,39,42 / 61,61,63 | 39,39,42 / 61,61,63 | 255 / 241 | 255 / 240 |
| `@` | 12 / 36 | row 36 | 254-255 / 240 | row 239 | 39,39,42 / 61,61,63 | row 61,61,63 | 255 / 241 | row 240 |
| `$` | 12-13 | 12 | 255 | 254 | 39,39,42 | 39,39,42 | 255 | 255 |
| Access | 12 / 36 | 12 / 36 | 254 / 240 | 254 / 239 | 39,39,42 / 61,61,63 | 39,39,42 / 61,61,63 | 255 / 241 | 255 / 240 |
| Model (door only, U18 builds it) | 12 | 12, inner card 3 | 254 | 254, inner card 241 | 39,39,42 | 39,39,42, inner card 9,9,10 | 255 | 255, inner card 242 |
| Branch and session place | 11-12 / 36 | 12 / 36 | 254 / 240 | 254 / 239 | 39,39,42 / 61,61,63 | 39,39,42 / 61,61,63 | 255 / 241 | 255 / 240 |
| Tooltip (Plan, Side chat) | as menus | 12 | as menus | 254 | as menus | 39,39,42 | as menus | 255 |
| Context menu (tab, row), sidebar view and filter | 16 over the sidebar, 12 over the page, 27-34 with a hover card under it | 12 | 243-248 with a hover card under it | 254 | 39,39,42 | 39,39,42 | 255 | 255 |
| New chat project list | not separately sampled | 12, dark only | | | | | | |

Before, frost on dark, same captures (`u15b-pop-base-*`): alone 35, on screen 20-22, `@` row 41.

Named differences left:
- A gpui context menu takes on what is behind it, since it blurs its own page: 12 to 34 in dark, 243 to 254 in light in my shots. zgx is a fixed 12 and 254, in a popup that can no longer pick up the backdrop. Over a hover card that is up to 22 levels darker in dark, 11 lighter in light.
- The light row is 1 level darker than gpui's (239 against 240).
- A popup's corner and shadow are still AppKit's window, so outside the panel there is no change.

No menu shows sharp art through it: all are opaque on zgx (sheets `u15b-pair-menus-{art,noart,art-opaque}-{dark,light}.png`, zgx left, gpui right).

**In-window hover card.** The session card over the page is not a popup; it is in the window on both apps. It read 223 against gpui's 252 in light and 18 against 22 in dark, because the menus' deep shadow draws under a see-through surface. New kind `surface` (the pill's tint and blur, as gpui's `surface_bg` at `shell.rs:14851`, no shadow on frost; frost off it keeps the pill's shadow, where gpui's card sets none): now 246 against 252 light, 24 against 22 dark, 24,24,27 and 255 frost off (`u15b-pair-art-sessioncard-*`).

**Tokens.** No non-popup surface's number moved. `menu` kind keeps its numbers for what floats in the window (toast, jump pill, sidebar drag cards, file tree notes, switcher, swipe, dialog, palette, island). The selected row, which needed `#ebebeb1c` for gpui's 36, has its own `zeron.popup.selected`, read by `ds/dropdown.luau` and `ds/composer_mentions.luau`; `zeron.menu.selected` is back at HEAD's `#ebebeb17` for its in-window readers (`ds/command_palette.luau`, `ds/sidebar.luau:970`, `screens/shell/add_project.luau:1576`). The theme's `popover.bg` moved to the popup tone for string tooltips; its other reader, the browser panel's overlay, now reads `zeron.browser_overlay` with the old value. Slash, `@`, `$`, access, model, branch, tip, tab menu and Side chat tip re-sampled on the installed tree after this split: the table holds. Row context menu and filter were sampled before it; they read no changed token.

## The pill and the fold

`ds/composer.luau`: paperclip, Plan, draft, access, model with effort, send, on one line; the footer below holds the place. Same `ds.Composer` for the chat page, v2, side chat, split pane, new chat.

| Measure at full width | gpui | zgx |
|---|---|---|
| Attach | 28 | 28 |
| Plan with word | 72 | 71 |
| Access with label | 86x24 | 87x24 |
| Model with effort | 125x32 | 124x32 |
| Send | 28 | 28 |
| Pill width | 737 | 660 (decision 5, carried) |

Fold steps, as `composer.rs:14187` and its neighbours:

| Step | gpui | zgx |
|---|---|---|
| Plan's word and access's label go | below 720 of pill | below 645 (720 scaled to the carried 660; on an open pill below 375) |
| Effort goes before the model's name | flex_shrink 1000 | `shrink = 1000`, same |
| Model's cap | 45% of the surface | 45% |
| Opens out to two lines | under 200 for the draft, with 32 hysteresis | same 200, kept across open state, and always below 490 of pill |
| Very narrow | gpui's Plan and Access overlap at a 259 pill (`u15b-g-size-605.png`) | glyphs from 375, no overlap: a difference I kept on purpose |

Widths: `u15b-pair-widths-{art,noart}-{dark,light}.png`, gpui then zgx per window width (1512 to 504). zgx at 1008 keeps its Sidecar where gpui has folded it, so the pill is narrower there than at 864; that is the Sidecar's rule, not this unit's.

Split pane: `u15b-z-{art,noart}-split-{dark,light}.png`, three panes each 394 wide. Second and third panes show no Plan: gpui is the same, since `main_composer()` (`composer.rs:7433`) is false with `chat_override`, which is how a pane binds its chat. gpui has no split in its seed, so its narrow reference is the window strip.

**Height.** Label change on Dev (Full access to Supervised, both widths, both themes): Message bounds, footer position identical (`u15b-pair-*-label-sup-*`). Same after zoom 1.5, 2 and 3. Caveat, same as gpui: a draft within a chip's width of the line's capacity can flip to two lines when a longer label takes the room.

**Footer.** Session: place label, branch; no stats and no toggle yet, room left at the left after the branch and at the far right where the ring stands. New chat: pill holds clip, project, plan; footer holds device, branch, checkout (`u15b-z-art-newproj-*`, `u15b-pair-*-new-*`), as gpui, replacing the Work in panel.

**Paperclip and Plan.** Paperclip from Zeron's icon pack, Plan switch with its word as gpui; the door (one Plan switch) unchanged. Knob dark as gpui.

**Plan on.** Found while comparing: gpui's pill carries a violet wash from `plan_glow`'s second shadow through its translucent fill. zgx read 12,12,14 against 43,40,69 in dark and 254 against 223,219,248 in light. Added: `zeron.composer.plan_glow` with gpui's numbers, on a layer under the pill that fades 300 ms. Now 37,32,45 dark and 237,232,246 light; 0 frames idle with plan on. The remaining difference is the accent itself, below.

## Decisions in the U15 report

| # | Result | Why |
|---|---|---|
| 1 | Stands | One Plan door, as gpui |
| 2 | Overruled, done | The brief |
| 3 | Overruled, done | The brief |
| 4 | Left | The brief names it; Settings page, not composer |
| 5 | Left | The brief names it; carried width |
| 6 | Left | The brief names it; Reina's PR. With the header gone, Steer all stands as a row above the queue |
| 7 | Taken | Queue tray headless, rows always open, no accordion for it; `ds/composer_dock.luau` |
| 8 | Nothing to change | U15's claim was wrong: gpui dims to .55 and the row stays, `queue.rs:699`, `:1372` "The row remains visible and inert". zgx already dims |
| 9 | Left | Bare letters reach the draft, the habit in BRIEF-COMMON; it is not a look |
| 10 | Left | The brief names it |
| 11 | Left | An inline chip on one line needs the fork's editor span and slot; not contained |
| 12, 13 | Left | Same: fork editor work; optional polish |
| 14 | Taken | "No worktree for name" says itself under the list and the list stays open, as `pickers.rs:3398`, `:6902`. New `on_choose` returning false, in `ds/dropdown.luau` |
| 15 | Left | `/computer-use` U25; `/diff` no changes tab on zgx; tasks in `@` no Tasks; dictation Voice last; limit words no window from host |
| 16 | Left | U18 |
| 17 | Stands | As gpui |

Taken beyond the list, each a place where only zgx's look kept it:
- Tray behind the footer over art removed: gpui has none. `over_art` prop gone, chat page and v2.
- Dead mic hidden when `on_dictate` is nil, as gpui hides it.
- Send stays white on an empty draft, as gpui.
- `Work in` panel replaced by separate chips.
- Access rows and chip use gpui's glyphs (`checklist`, `bot`, as `permission_icon`, `pickers.rs:62`), in place of a raised hand and a pencil.

## Keep

- Plugins: `hook="chat.composer.toolbar.start"` on the leading row and `.end` on the trailing row, positions move with the chips, `#composer-toolbar` still the footer. Test "plugin slots" in `composer_place.test.luau` contributes to both and is measured on the line; falsified.
- Private text, templates, themes, zh-Hans (`ds.composer.project.tip` added in both locales; `ds.composer.work_in` and `ds.composer_dock.queued` removed, hand-edited so `"spend"` is untouched), 6-pane tree (`pane_floor` tests pass).
- v2: `ds/tokens.luau`, `screens/chat/composer.luau` and the three `ds/sidebar.luau` popups carry the same change. Blessed last.

## Files outside the owned list, and why

- **`ds/sidebar.luau`, excluded by the brief, 3 words** at `:2078` (fly), `:5739` (submenu), `:5793` (view menu), `"menu"` to `"popup"`, plus the same in v2's copy. Those three stand in real popups and are named in the row ("context menus"). Drag cards left on `menu`. No other edit there.
- `screens/panel/browser.luau:339`: one line, keeps its number when `popover.bg` moved.
- `ds/look.luau`, `ds/palettes.luau`, `ds/themes/zeron-{dark,light}.json`: the tone.
- `ds/menu.luau`, `ds/hover_card.luau`, `ds/context_menu.luau`, `ds/composer_mentions.luau`, `ds/session_card.luau`: which kind they wear.
- `screens/chat/session_place.luau`: decision 14's note.
- `composer_place_fixture.luau`: tint reads the popup tone, efforts added, `over_art` gone, plugin slots, and the `test_place_hot_radii` branch dropped since only the deleted test set it.
- Tests: `src/focus_tests.rs`, `src/popups_tests.rs`, `src/split_tests.rs`, `tests/hover_cards.rs`, `tests/reload.rs`.
- **`tests/composer_tray.rs` deleted.** It had one test on `.composer-tray`, the tray removed above. Nothing else read it.

Tests changed because they pinned the old layout:
- `chat_where`, `chat_where_cloud`, `composer_place`, `composer_habits`, `lanes_in_place`, `pane_floor`: chips in their new places.
- `focus_tests`, `popups_tests`: the panel they opened is gone; each now opens the branch list.
- `hover_cards`: `"popup"`.
- `reload.rs` `end_gap` and the end sweep of `a_resize_keeps_the_reading_place`: measured from the composer's top. The pill now opens as a window narrows, so the last line rises with it and stays clear; the gap to the composer is what stays constant. Passes per frame in the three sweeps.
- `split_tests` `what_is_being_read`: now reads near the top of the conversation, where it read near the end. From the end, the taller composer of a 430 pane put the anchor on a paragraph that does not rewrap in 36 pt; the reading place itself stood still. The scenario did change. Reading during a drag elsewhere stays covered by `a_dragged_edge_reflows_the_page_live_keeping_the_reading_place`, unchanged, passing in the final run.

## Keystroke

1,000 seeded sessions, chat `sc-empty` (mock), 12 keystrokes, no target. Frame p50 / p95 / max, then script total, all in microseconds. Two runs on the final tree: load 9.9 to 11.9, and 8.8 to 8.1. U15's table was at load 33.

| Chars | U15 final | U15b run 1 | U15b run 2 |
|---|---|---|---|
| 1 | 2881 / 5989 / 6182, 4581 | 3033 / 8820 / 8820, 8696 | 2696 / 4620 / 4620, 4848 |
| 500 | 4212 / 8188 / 15125, 6783 | 3468 / 7514 / 13011, 4926 | 3674 / 10219 / 14629, 4837 |
| 5,000 | 4165 / 10964 / 13643, 12575 | 4555 / 9325 / 9864, 10190 | 4177 / 9984 / 12702, 7660 |
| 1 MB set in the field | 300 ms band | 346851 / 380085 / 380085 | 319814 / 381281 / 381281 |

Run 1's 1 character carried one 40.8 ms call right after a relaunch; run 2 and the run before the last install (3858 / 5436 / 5436, 4950) do not. These ran before the last two UI edits (access glyph names, the selected-row token split), neither of which reads the draft. Worst frame in any of them, 1 MB aside, 14.6 ms. Script per keystroke does not grow with the chips: the chips' cost sits in the same band as U15's. Layer: running Dev.

## Frames

| Measure | Result | Baseline |
|---|---|---|
| Idle 10 s, parked, empty | 0 | U15: 0 |
| Idle 10 s, parked, draft | 0 | U15: 0 |
| Idle 10 s, parked, plan on | 0 | not measured on base |
| Plan flip on and off | 87 and 85 frames, max 14.7 and 16.0 ms | base, same run conditions: 90, max 16.7 ms |
| `/` open and close | 53 and 35 frames, max 11.7 and 9.8 ms | base 53, max 14.3 ms |
| Pill opens and closes | 48 and 50 frames, max 18.2 and 17.1 ms | base 43, max 20.0 ms |

Load during these 20 to 35, with cargo running. One base measure I am not using: base with the caret in the field read 69 frames in 10 s right after the bench, where U15 and this tree read about 20; it was not parked and I did not chase it.

## Falsified

Break, see it fail, restore. Luau tests unless noted.

| Break | Result |
|---|---|
| Start slot off the leading row | Plugin slot test fails |
| Labels never fold | Fold test fails |
| Line room not kept across open | "a short draft folds back" fails |
| Narrow not opened | Same test, narrow case fails |
| zgx `menu.bg` back to the old tone | Test fails |
| Queue rows not always open | 5 tests fail |
| Effort shrinks after the name | "efforts first" fails |
| Model not capped | Cap test fails |
| List closes on a refused pick | "stays open" fails |
| Paperclip back to `+` | No test fails, shots only |
| `popup` kind's tone translucent | No test fails, proved by capture |

Also pressed on the Dev: draft flip open and back; zoom 1.5, 2, 3; label change at each. Without the two late additions the numbers are above (plan wash 12 to 37, session card 223 to 246).

## Tests

- `zgx test ui` on the final UI tree: 1086 passed, 2 failed, exactly the known two.
- `zgx lint ui`: 0 errors, 7 warnings, the base's.
- `tools/i18n.py check`: nothing naming my keys.
- `cargo test --no-fail-fast --tests` from `apps/zgx`, seven variables unset, final tree: bin 540 passed, 1 failed, 20 ignored; failures across targets are exactly the known five (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`).
- Earlier full run, under load 35: also `chat::tests::a_reload_moves_nothing` (a clock word read 2s then 4s) and `every_subcommand_s_help` (a helper killed, status 9). Both passed alone and in the later full runs. The rest of that run's reds were the old-layout tests listed above.
- `ZERON_V2_BLESS=1` last, after every other edit; `zeron_v2_is_in_step` passes without the variable afterwards.

## Side by side

- Menus: `u15b-pair-menus-{art,noart,art-opaque}-{dark,light}.png`
- Empty, long, label, plan on: `u15b-pair-{art,noart}-{empty,long,label-sup,plan-on}-{dark,light}.png`, gpui above, zgx below
- Side chat, new chat: `u15b-pair-{art,noart}-{side,new}-{dark,light}.png`, zgx left
- Widths: `u15b-pair-widths-{art,noart}-{dark,light}.png`
- Split: `u15b-z-{art,noart}-split-{dark,light}.png`
- New chat with a project: `u15b-z-art-newproj-{dark,light}.png`
- Session card: `u15b-pair-art-sessioncard-{dark,light}.png`

Differences named from those:
- **Accent.** gpui's default 136,125,238 dark, 87,68,223 light; zgx's theme 146,119,176 (`#9277b0`), 122,85,196 (`#7a55c4`). App-wide theme token, seen on U13 too, not moved here. Plan's word, ring and wash all follow it.
- New side chat keeps its project chip in the pill, device, branch and checkout pickers below, and "Ask the side chat…". gpui's is minted at once, with a fixed footer and "Do anything…". Kept: U15's "over there" start on zgx depends on it.
- Each press of the Side chat button adds another "New side chat" tab while earlier ones sit empty. Not compared properly with gpui, seen in my runs only.
- Access menu: gpui has a `PERMISSIONS` heading and a check on the current row; zgx has neither. Tooltip stands above the chip where gpui's stands below. `$` empty line reads "No skills available for this project" against "This agent does not advertise skills". `@` lists no threads (checklist's Composer row). The new chat page has no heading or Home grid on zgx (not this unit).
- Model chip's mark on Mock is a small coloured glyph on zgx, gpui's starburst on gpui. The mark's source was not traced (unverified).
- Placeholder tone slightly different, not sampled.
- No `/diff` in the slash list (decision 15).

## Assumptions, not run, left

Assumptions:
- Scaling gpui's 720 to 645 for the carried width was my call, advised, rather than keeping 720 on a 660 pill, where the labels would never show.
- Only macOS was run. On Windows `popup` is opaque too, where it used to be `$zeron.menu.solid`; not run.

Not run:
- A long branch or project name in each chip at each width beyond the seeds'.
- A real gpui split pane: the seed has none.
- Mention panel in a side chat in each theme.
- Drag previews: still `menu`, and they still get AppKit's material.

Dev state:
- Dev 64's own store: `ds/look.luau::text_size` set to 13, it had 16 persisted from an earlier unit; `accent` set to default, it had pink persisted. Sidebar open.
- Dev 64 and Dev 72 quit, their engines stopped. Dev 72's `ui-settings.json` restored from my keep file after the quit: `surface` frosted, `accent` themeDefault, no `theme` key.

Saving: scratch first, temp then `mv` in dependency order. Read-only `errors` on Devs 60, 61, 62, 69 after the last install: 61, 62, 69 show only the layout warning below. 60 also shows `no host action named sessions.warm` from `screens/shell/sidebar.luau:1149`, a host older than the tree; I have no edit in `screens/shell`. Nothing driven.

v2: not launched in a Dev. An overlay of v2's copies on the tree (`/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u14/v2overlay.py`), `zgx test ui` by word: `chip` 26 passed, `plan` 6, `queue` 12, `side chat` 27, all with no failure. `composer` 45 passed, 4 failed and `new chat` 21 passed, 8 failed: the failures are in `session_tabs`, `shell_in_place`, `sidebar_shelves`, and the one split pane test, surfaces v2 does not have, the same class U15 reported; I did not compare each with U15's list.

## Folders left behind

- `target/zgx-dev64`
- `target/macos-dev72`
- `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u15b`
- `.maestro/topic/zgx-port/shots/u15b-*`

## Incidental, not fixed

- `layout: screens/shell/boundary.luau:155: switch · column: zero width`, on every Dev, before this unit.
- `layout: ds/dropdown.luau:360 .dropdown-fold overflows by 66`, while a panel folds; the fold is at base too.
- `chat.catalog_on` missing on the `reload.rs` test host, printed in the known red's stdout.
- `access-supervised`, `access-edits`, `access-full` in `ds/icon_svgs.luau` and the `Icon.Name` union in `ds/icon.luau` now have no caller outside `demos/files_snapshot.luau`, the first two because of this unit. Icon files are outside my scope: named, not removed.
- `SURFACE-CHECKLIST.md` verdict cells not updated; optional under the rules and the lead holds the list.
