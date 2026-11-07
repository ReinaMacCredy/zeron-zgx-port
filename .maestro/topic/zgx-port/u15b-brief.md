# Brief: U15b, the composer looks like gpui's, in real popups

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`. Refer to Reina by name or as they/them. Base is HEAD at start. Context: `u15-report.md`, especially "Decisions for Reina's acceptance".

## What the lead found on the final U15 tree

Two shots to open first: `.maestro/topic/zgx-port/shots/u15-g-slash-dark.png` (gpui) and the real popup capture below.

1. **Menu tone.** A menu in a real popup window draws at 35,35,36 where gpui draws 12,12,12: 23 levels lighter, and Reina called 8 levels "milky". Capture: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u15lead/win-12987.png`. U15's shots missed it because popups were drawn inside the window, at about 14. The cause to check first: `ds/glass.luau` `menu` and `material.menus_see_through()` go solid to `$zeron.menu.solid` (`{surface.overlay}`) in a popup that cannot blur, on Reina's look or on Off. Find the real cause; do not assume this one.
2. **Chips.** gpui's composer holds the access chip, the model chip and effort inside the pill, on one line with the draft: paperclip, Plan switch with its word, draft, `Full access`, `Mock 1 Medium`, send. The footer under it holds Local checkout, branch and the stats. zgx has them in the footer. Decision 2 in the U15 report kept that. Overruled: Reina types in gpui all day.
3. **Attach and Plan.** gpui's paperclip against zgx's `+` (decision 3), and gpui's word `Plan` beside the switch, absent on zgx at this width. Take gpui's, using the icon from zgx's Zeron pack.

## Behavior to deliver

- Every menu that stands in a real popup and belongs to Zeron (slash, `@`, `$`, access, model, branch, session place, dropdowns, context menus, tooltips and hover cards as gpui has them) has gpui's tone, sampled from real popups, in both themes, with art and without, frost on and off. Name each surface and its number against gpui. A readable result is the bar: no menu shows sharp art through it. If gpui's own menus differ from one another, follow each one.
- gpui's one-line pill, with gpui's fold steps as the pill narrows (`crates/ui/src/composer.rs` fold logic, `pickers.rs`): what folds first, what goes to the footer or a glyph, down to a narrow split pane. The composer's height does not change when a chip's label changes or folds.
- The footer holds what gpui's holds in gpui's order; leave room for the stats chip that U16 adds on the left and terminal toggle on the right, without building them.
- Paperclip and the word Plan as gpui, its door unchanged.

Also read each of the other decisions in the U15 report against gpui. Where the only reason a difference stayed is that it was zgx's existing look and changing it is a contained edit, bring it to gpui (for instance 7, 8, 11, 14 in that list), and say which you took. Leave Steer all (Reina's named PR), 5 (carried width), 4, 10, and what needs fork work unless a fork change is contained. Say why for each left.

## Keep

U15's behaviours, with its tests as they stand except those that pin the old layout. `ds.Composer` still serves the v2 template and the side chat, split pane and new chat page: all get the same pill. The model chip's door stays as U15 left it; U18 builds its menu. zgx's strengths: private text, plugins and their slots (`chat.composer.toolbar.*`: slot positions move with their chips, and plugins keep working), templates, themes, zh-Hans, the 6-pane tree.

## Owned scope

`apps/zgx/ui/ds/composer*.luau`, `ds/glass.luau`, `ds/material.luau`, `ds/tokens.luau`, `ds/dropdown.luau`, `screens/chat/composer*.luau`, `screens/chat/lane_tab.luau`, their v2 copies, tests, locales. Other files only when a row needs it; say which. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`, `screens/sidecar.luau`, `screens/shell/**` beyond a one-line need, which you name. Menu tone is a token change that reaches every surface: if a token also feeds a non-popup surface, do not move that surface's number.

## Saving into a tree Reina's windows load

Every save hot-reloads into Reina's running Devs. Three earlier incidents broke their windows. Prove each change on a scratch copy of `apps/zgx/ui` first, then install by temp file and `mv`. A change spanning several files goes in by dependency order so that no state between two moves is broken: first what adds a thing, then its callers, then the removal of the old one. Before any `git apply`, read the patch's `+++` lines.

## Proof

Your Dev is n 64, gpui reference isolated `Zeron Dev 72` with a mock chat. Dev 60, 61, 62, 63, 66, 69 are not yours: never drive them. Do not run with `ZGX_POPUP_WINDOWS=0` for any proof of colour. Send only on a chat whose harness is `mock`; check before pressing Enter.

Real popups and how to see them are in BRIEF-COMMON. Sample colours from real popup captures and from gpui; name the differences in a table. Shots side by side, both themes, with art and without: empty, long draft, each menu, each chip's label, several widths down to a narrow split pane, side chat, new chat page.

Keystroke at 1, 500, 5,000 characters on your final tree against the U15 numbers in `u15-report.md`, on a many-sessions seed, naming the load average at the time: moving chips into the pill puts them on the keystroke path, so they must not read draft state. Idle 0 frames over 10 s. Falsify the behaviours that could regress.

Tests: full `zgx test ui` alone, then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies, last, after every other edit.

Report: `.maestro/topic/zgx-port/u15b-report.md`, shots `.maestro/topic/zgx-port/shots/u15b-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind.
