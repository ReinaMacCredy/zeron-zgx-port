# Shell chrome review (independent, read only, nothing run)

Lead's note: 1 confirmed on shots (square selected tab head, Inset off). The rest come from code paths; confirm on Dev.

1. HIGH. `session_tabs.luau:535-547`, `page.luau:192-193`. `rounded_tl/tr/bl/br` given `$radius.*` tokens render as 0. zgx: `lit()` node.rs:2420 makes `Lit::Token`; `token_field` lower.rs:1498-1536 has no single corners; `refine_corners` lower.rs:8234 matches only `Lit::Num`. Working pattern: `rounded = token` plus numeric single corners (tests/theme.rs:399). Tab hover and drag washes square, Inset off selected tab head square, `#shell-page` clips square at the foot.
2. HIGH. `frame.luau:518-520, 564-566, 581-583`, `init.luau:417`, `page.luau:143-148, 920-925`, `route.luau:365-371`. Inset on, a tab with 2+ split panes, open Settings. `route.chat` stays held, so `art.split` stays true: page fill and edge at opacity 0, band transparent, Settings' own fill themed transparent. No card (245 in light, bare glass when frosted). Direction: `art.split` false on Settings.
3. MEDIUM. `frame.luau:340-342, 552-563`, `rail.luau:641`, `frame.luau:498-510`. Inset off, sidebar hidden, art on, split: `art_under_rail()` ignores split, rail fill 0, picture and scrim clipped to top 42, so below y 42 the rail is bare window tone with a hard edge at x 46. Same cause: panel expanded in that look (card opacity 0, `frame.luau:535-537`).
4. MEDIUM. `frame.luau:564-566`, `folder_tab.luau:32-44`. Inset on, split, no art, light: selected tab is an outline over 245, not a tab joined to a white card.
5. LOW. `frame.luau:65-67`, `session_tabs.luau:881-882, 959`. Selected tab scrolled across the strip's edge with art: the hole stops hard at the strip's edge while the face fades.
6. LOW. `session_tabs.luau:548-550, 737-746`. `border_sides` beats `row.border = 0`, so a dragged-out tab's slot keeps about 2 pt and tabs right of it stand off.
7. LOW. `frame.luau:515-517`. Corners tween with `moved` (260 ms) instead of 180 ms ease-out (item 13, mock line 22); `CORNER_FADE` exists.
8. LOW. `frame.luau:369-374, 525-526`. Inset off, hidden, art, open Settings: `page_x` snaps while `ml` tweens -46 to 0, so the card's fill slides under the transparent list for 260 ms.
9. LOW. `frame.luau:345-347, 399-401, 463-482`. New chat with a plugin wallpaper: it now runs under the bar, `shows_art()` false, so no shade and no ink change; a bright one can drop bar controls under 3:1.
10. LOW. `page.luau:174`, `frame.luau:463-482`, `ds/wallpaper.luau:94-104`. Plugin wallpaper `pointer` is a fraction of `#shell-page` (from y 42) but drawn on a window-tall box: up to about 43 pt off near the top.
11. LOW. `page.luau:905-913, 1753-1757`, `session_tabs.luau:816-826, 866-885`. Panel glide or edge drag: `art.page_right` set per frame rebinds the card's `right`, changes the strip's `pr` and `view.width`, and can re-lay out every tab with the shade effect. `page.luau:893-895` says these must not run per frame. Cost not measured; the report's cost list covers sidebar and Inset toggles only.
12. LOW. `page.luau:1696-1710`, `top_bar.luau:50-56`, `frame.luau:349-354`. Inset off, Settings, sidebar open: seam at 46 + list_w + 5, tone step at 46 + list_w. `shots/shell-chrome-after-flat-settings-open-light.png` is named open but shows the bar folded, so this state looks unproven.
13. LOW. `frame.luau:357-363`, `rail.luau:640-642`. Reduce motion turned on in a running window leaves the card's tweens long, because `frame.View` and Rail are built once.
14. LOW. `page.luau:1685-1690`, `frame.luau:369-372`. Hidden for fit: `pl` 5, pane at 51 against card 50; a user collapse has `pl` 4.

Non-behavioral: `session_tabs.luau:974-977` still passes `art` and `window_x` to `folder.Shape`, which no longer reads them.

Nothing found in: `page_origin`, `layer_height`, hero `cutout`; split pane Layers; stale references; Settings card x with Inset on; shade params and 355ca1a66; c0983f61e by code; title bar wrapper input; motion callsites; Ctrl+Tab thumbnails; swipe pill anchor; zeron-v2 layout (two visible changes: Off rail tone, 260 ms columns).

Not reached: a frame of lag between `art.page_left` and the sidebar's layout on the first frames; Glass `fades()` alignment during toggles; drop-zone overlay shapes; third-party templates that copy `ds/tokens` without `zeron.rail.off`.
