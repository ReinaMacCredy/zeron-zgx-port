# Brief: shell chrome, page card corner, tab band, rail

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`.
Spec: `.maestro/topic/zgx-port/mock/shell-chrome.html` (Reina's pick, locked; read its CSS and JS for sizes and timings; renders in `mock/shots/lock/`). The rejected options are in `mock/shell-chrome-options.html`, do not build from them.
Option: A2 + B2 + C1.

What Reina reported, images in `.maestro/topic/zgx-port/reina-shell/`: upstream zgx has a window-continuous sidebar and a page card rising to about 4 pt from the window top with a real round top-left corner, tab title inside the card. Ours in Inset card begins the art with a hard vertical edge and a square corner right of the sidebar's "...". With Inset off and the sidebar hidden, the rail is a solid black column and the art starts at a hard edge at x 46. Reina has seen this since the gpui app, so gpui is not the reference for these three; the mockup is.

## Behavior to deliver

Geometry: rail 46, gap 4 (`zeron.inset.gap`), radius 12 (`$zeron.inset.radius`), bar 42, tab fade 46.

### A2, Inset card on
1. The page card rises to 4 pt from the window top, with all four corners at `$zeron.inset.radius`. Rail, sidebar and window stay one continuous tone around it; there is no hard vertical edge and no square corner at the card's top left, at any sidebar state.
2. Art and tab bar are one block inside that card. The art is clipped by the card's rounded shape, both top corners included. The bar's shade (`chat_tab_shade`) ends at the bar's foot as today.
3. The selected tab stays the Dia folder tab joined to the card (`folder_tab.luau`), not a pill. Its art lines up pixel for pixel with the card's art below and beside it.
4. Sidebar hidden: card left is rail + gap. Lights and toggle stand over the card's top left, as the mockup's "Sidebar: ẩn". Reina saw this state and picked it. Controls stay readable on the shade.
5. The card rises on every page in Inset card: no art, chat background off, New chat hero, Settings, plugin pages. Same top, same corners.
6. Frame Dark and Glass (`frame.framed`, Reina's real setting is Dark): same silhouette. The frame's art stays behind rail and sidebar, the card rises over it with its framed fill and edge. The card's own picture lines up with the frame's picture.

### B2, tab band with Inset off
7. Chat: no line under the bar. The band's shade fades over 46 pt below the bar's foot instead of ending at a hard edge.
8. Settings: no art (already so) and no line. The list column runs to the window top in one tone, so no horizontal step at y 42 over the list, and the page's area runs under the bar in one tone. Check light theme, the step shows there.

### C1, rail with Inset off and the sidebar hidden
9. With art on the page: the art reaches the window's left edge, the rail is transparent over it, and a scrim on `$zeron.window` runs from .72 at x 0 to 0 at x 72, full height, under the rail icons. No vertical edge anywhere. Rail icons keep at least 3:1 against what is behind them; measure at the brightest spot of Reina's picture.
10. The picture does not shift or rescale as the sidebar toggles: it stays fixed in window coordinates while the clip opens, as in the mockup.
11. Sidebar shown with Inset off: art starts at the sidebar's edge; nothing shows through the sidebar, frosted included.
12. No art on the page (Settings, chat background off, showing "none"): rail is gpui's Off tone, 32 in dark and 232,232,234 in light, measured in `u11-report.md`; today it is 11 and 245. This moves here from U12. The Off sidebar tone stays in U12.

### Motion
13. Sidebar toggle, Inset toggle: left, top and width move over 260 ms `cubic-bezier(.2,.8,.2,1)`, the existing `motion.sidebar` if its curve matches; corners and opacity over 180 ms ease-out. Rail's fill fades over 180 ms ease-out, it does not snap. Check with the mockup's "Chậm x4".
14. Going to and from Settings: bar does not jump; this was fixed in the Settings sidebar unit and must stay.
15. Reduced motion: every transition above becomes at most a 120 ms crossfade.

## Mechanism

Read first: `screens/shell/frame.luau` (`band_view` is the hard-edged piece to remove or reshape, `framed_view`, `M.Layer`), `screens/shell/page.luau` (`#shell-page-card`, `page_origin`, `art_left`, `card_shown`), `screens/shell/folder_tab.luau`, `screens/shell/art.luau`, `screens/shell/rail.luau`, `screens/shell/top_bar.luau`, root fill in `screens/shell/init.luau`.

Think through what each layer is for before patching (the band exists only because the card stopped at the bar's foot). If the card owns its full height, the band and the folder tab's art may reduce to one layer in one coordinate space. Prefer that over a third layer. `layer_height`, the hero's `cutout` and `page_origin` must still be right if the origin moves.

Tweens must run in zgx's compositor where they do today: no script or layout per frame beyond the baseline. A blurred art key must not re-bake during a toggle. If a clip with rounded corners over a wallpaper needs a zgx change, make it on the fork per the common rules.

## Owned scope

`apps/zgx/ui/screens/shell/{frame,page,folder_tab,art,rail,top_bar,session_tabs,init}.luau`, `apps/zgx/ui/ds/title_bar.luau`, `apps/zgx/ui/ds/tokens.luau`, the matching `ui/templates/zeron-v2/` copies, tests that assert the old geometry. Fork of zgx only if needed.
Excluded: `screens/shell/settings.luau` beyond the list's fill and top for item 8, `crates/**`, `.maestro/bundle/**`.

## Proof

Base is HEAD at start; the Settings sidebar unit is committed before this starts. Run on your own Dev, n 62, never Dev 60 (Reina's) and never 66. Apply Reina's real look from `~/.zeron/ui-settings.json` (read only, mapping table in `u10-report.md`): accent pink, text size 16, shellFrame dark, insetShell true, frosted surface. Reina's wallpaper can be read from the path in that file for the look on a Dev, as on U10; also try a bright generated picture, the brightest case is the hard one.

Matrix, each in dark and light, at 2x native capture via `zeron app snapshot`, set beside the mockup's state (`mock/shots/lock/` or a fresh `shot.sh`), differences listed one by one:
- Inset on, frame Off: sidebar open, sidebar hidden, chat with art, chat without art, New chat hero, Settings.
- Inset on, frame Dark and Glass: the same six.
- Inset off: sidebar open, sidebar hidden, chat with art, chat without art, New chat hero, Settings.
- Corner crop at 4x of the card's top left and top right in Inset on, compared with upstream's corner: no square corner, no art outside the curve, no 1-point bright line at any of three window heights including a fractional one.
- Stress: split with 2 and 3 panes, right panel open, Sidecar expanded, 12 tabs, long titles, narrow window, full screen (lights gone, the card still rises), Ctrl+Tab switcher and swipe slide over the new card, tab drag.

Sample pixels: rail in every state, the tone across the join of selected tab and card, the band's fade. Name each difference.
Motion: `zeron app frames` over 10 s idle (must be 0), and frames during sidebar toggle and Inset toggle, against the baseline at the base commit. Capture frames at 0, 60, 130, 260 ms of the toggle and check the picture holds still (item 10).
Falsify: art clip removed shows a square corner in the crop; rail fill restored shows the black column.
Tests: full `zgx test ui` alone, then `cargo test --no-fail-fast --tests`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies.
Needs Reina's hand: real window resize feel, the look on Reina's actual wallpaper at acceptance.

Report: `.maestro/topic/zgx-port/shell-chrome-report.md`, shots in `.maestro/topic/zgx-port/shots/shell-chrome-*`. Working tree only, nothing committed.
