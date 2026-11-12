# Shell chrome report: A2 + B2 + C1

Base `c0983f61e`. Working tree only, nothing committed, no zgx fork change, no version bump. Dev 62 for the build, Dev 63 for HEAD readings where a baseline was needed with the same 12 chats (run from a HEAD export of the UI, no file swap in the tree). Shots: `.maestro/topic/zgx-port/shots/shell-chrome-*`, all via `zeron app snapshot` at 2x. Samples: `shots/shell-chrome-samples.txt`. Layers named below: Dev (running Dev bundle), Luau (`zgx test ui`), Rust (`cargo test`).

Numbers are at 1512x949 unless named.

## What changed, in one paragraph

The card now owns its full height and lives at the root. `#shell-page-card` moved from `page.luau` into `frame.View()`, in window coordinates, first child of `#shell-chats`, under the rail, sidebar and page row. It clips with `$zeron.inset.radius`. Its child `#shell-card-picture` counter-positions by the same tweens, so the picture stays fixed in the window while the clip moves. `band_view` is gone. The folder tab no longer has its own art: `#shell-bar-shade` is a layer shader that darkens the bar and leaves a folder-shaped hole, so the selected tab's art is the card's own picture. `folder_tab.luau` is down to the stroke outline. `page_origin`, `art_left`, `M.Layer`'s `left` and `tab_fade` props are gone; every layer is window-sized, so `layer_height` and the hero's `cutout` have one coordinate space. The pane `#shell-page` stays at y 42, transparent, with its content coordinates unchanged. This is one layer fewer than before, not a third one.

Re-derived before removing:
- `band_view` existed only because the card stopped at the bar's foot. Card owning its height means no band.
- The folder tab's art existed to continue the picture across the bar's shade. A hole in the shade gives the same pixels from one layer.
- `page_origin` and `art_left` translated between the pane's space and the window's. With the picture in window space, nothing needs translating.
- `layer_height` kept the picture as tall as the window from a pane that starts at y 42. Now always window-sized.

## Behaviors

| # | Result | Evidence (Dev unless named) |
|---|---|---|
| 1 | Done | (See "Review findings" below: this table is the first pass, corrected there.) Card `311,4 1196x940` open (sidebar 256), `297,4 1210x940` at sidebar 242, `50,4 1457x940` hidden. Rail, sidebar, window all 8,8,10 dark, 245,245,246 light (frame Off); card low 14,14,16 / 253. Crops: `corners-after.png`. |
| 2 | Done | Clip holds both top corners (`corners-after.png`; falsifier below). Bar's shade ends at the bar's foot at y 42: beside the tab (27,24,42)→(38,32,63) dark, (223,220,238)→(204,199,230) light. |
| 3 | Done | Folder stroke stays (`folder_tab.luau`). The tab's art IS the card's picture. Join column in tab, y 38-46: dark (39,34,68)…(41,35,68), light (205,200,233) continuous, no step, same in Off, Dark, Glass. Falsifier below. |
| 4 | Done | Hidden: card left 50 (rail 46 + gap 4). Toggle 88, Back/Forward 120 on top of the card's top left. Bar ink changed: `frame.bar_theme` sets `text.secondary` to `$text.primary` over art, because it was 2.77:1 on white. Now dark white 4.69, dark black 16.61, light white 16.49, light black 6.35. |
| 5 | Done | Same top and corners in `after-frameoff-{chat,chat-noart,hero,settings}-*`, plugin page `after-plugin-page-framedark-dark` (card `297,4`). Plugin wallpaper now sits in the card and rises with it (change named). |
| 6 | Done | `after-framedark-*`, `after-frameglass-*`: same silhouette, framed fill and edge, frame's picture behind rail at y 500 20,19,25. Card's own picture lines up with the frame's: sampled across the seam, see "Item 6" under the review findings. |
| 7 | Done, one choice named | No line under the bar. Fade 88 high from the window top, mask full to y 35.2, transparent at 88, as the mockup's 40% stop. The brief says "46 below the foot" (y 88); top differs from a plain reading, end matches. White art flat x 700: max row jump 2 at 2x. |
| 8 | Done | Settings flat: rail 32 / 232, list one tone y 10-500, page one tone, dark and light (`after-settings-sample-flat-*`). No step at 42. Inset too: rail = list 8,8,10 / 245, page 14 / 253 at y 10, 41, 43, 800 (`after-settings-sample-inset-*`). `settings.luau` not edited: the theme override lives on `#shell-settings` in `init.luau`. |
| 9 | Done | Art reaches x 0 (`#page-art` x 0), rail transparent, `#shell-rail-scrim` 72 wide `$zeron.window` .72→0 full height. No edge: column continuous (37,32,49)… vs falsifier. Rail icons, worst on white art: dark new 4.23, pulls 3.77, usage 4.76; light usage 3.28; black art light new 5.97, pulls 5.32. All at or above 3. Reina's picture dark: `after-c1-reina-dark`. Rail ink is `$text.primary` over art. |
| 10 | Done | Temp x20 slowdown (restored): region x 1330-1500, y 60-300 maxdiff [0,0,0] at every sampled frame, flat close and open, inset close and open. Flat↔inset: 9,7,13 only at about 23 ms (the shade's opacity), then 0. `motion.txt`, `motion-*`. Falsifier: picture riding the card gave 29-54. |
| 11 | Done | Flat open: rail 32 / 232, sidebar 8,8,10 / 245,245,246 opaque, art starts past the sidebar. Sidebar wrapper's `zeron.inset.bg` set transparent so the card's left does not double up. Frosted run in the shots from Reina's look. |
| 12 | Done | Flat no art: rail 32,32,32 / 232,232,234 (new token `zeron.rail.off`, also in v2's tokens). Page x 1495 y 2-60 no step: 14,14,16 / 253. U12's Off sidebar tone untouched. |
| 13 | Done, timing measured | Token 260 ms `(.2,.8,.2,1)` (grant), the same text as the mockup's CSS. Corners, opacity 180 ms ease-out `cubicBezier(0,0,.58,1)`. Rail fill opacity 180 ms ease-out. Measured span 290-315 ms against the 260 token, the rest is first and last frame latency (`motion.txt`). Against the mockup's Chậm x4: see "Against the mockup's Chậm x4" below. |
| 14 | Done | Into and out of Settings at the new timing, sidebar 242. Folded: toggle 88, nav 120, tabs 208 on a session (182 on home, the new-tab button adds 26); open: toggle 88, nav 301, tabs 363, seam 293, list `51,42 242x902`, Settings card `297,4 1210x940`. Same going back. Test `the bar stands still going into Settings and out of it, frame by frame` passes (Luau). 355ca1a66 holds: draft with chats folder 1458 / draft 1466 / X 1581 w24, alone folder 363 w232 / draft 371 / X 558-582 (`draft-*`). |
| 15 | Done, one exception named. Live change: see finding 13 | `motion_reduce` + reload: Inset toggle 159-161 ms span (120 fade + frame latency). Sidebar span 225 ms, from one remaining run: `ds/sidebar_icon.luau:48`, the toggle glyph's own 220 ms binding. It does not read these tokens and is not in the owned scope. Card, rail, tabs land within two frames. `reduced-frames.txt`. The "reduced" lines in `motion.txt` (406-967 ms) are raw spans that take in unrelated later frames, with script at 0-14 µs a frame; they are not the transition's length. The first pass called the build-time rule existing behavior; that holds for the older parts, but the card is new and long-lived, so finding 13 fixes it there. |

## Motion token grant

`M.sidebar` is 260 ms `cubicBezier(.2,.8,.2,1)`. `M.column(from, to)` keeps its signature, no caller edited; `_from` is now unused by name. Before: `M.sidebar` 180 ms `(.25,.1,.25,1)`, `M.column` 180 to 240 ms by the square root of the distance on the same curve. So a column no longer takes longer for a longer move: every width moves in 260 ms.

**For Reina's acceptance list, other moves that changed speed because they share these tokens**, each now 260 ms on the new curve:
- Sidebar column, ds/sidebar via `motion.column`.
- v2's sidebar (`templates/zeron-v2/ds/sidebar.luau:381`) and v2's panel column (`templates/zeron-v2/screens/shell/page.luau:608`).
- The dock in `demos/files_snapshot.luau:24154`.
- Title bar island's top and height (`ds/title_bar.luau`).
- `#session-header` left and `TitleBar.follow`.
- `#title-seam` opacity.
- Page `card` and `pl` in `page.luau`, and `screens/shell/sidebar`'s gap `pl`.
- `top_bar` `reveal` (wordmark fade, nav) and the new-tab room.

Unchanged: `motion.panel` 280 ms, `M.BASE`/`M.duration` readers in ds/sidebar, session_row FOLD, tab SLIDE 150.

Reduced motion: `motion.tween` lands at once, `faded_in` is 120, title bar island 120 (`motion.FADE`). Measured above.

Panel seam reading `motion.sidebar` in `page.luau`: seam opacity now only when the sidebar is shown, flat and no art. It moves with the token. Bar held into and out of Settings at the new timing: item 14.

## Against the mockup's Chậm x4

The mockup was driven headless with Chậm x4 on and its transitions sought to the mark: `mock-x4-{flat-open,inset-open,to-flat}-*.png`, beside the x20 Dev frames `motion-*` at the same names. Read one pair at each of two marks (Inset 64, flat 120), the rest are saved and not read one by one.

| Mark (ms of 260) | Mockup, share of the sidebar opened | Dev, share opened |
|---|---|---|
| Inset open, 64 | .76 (188 of 247) | .81 (card 249, from 50 to 297) |
| Flat open, 120 | .93 (230 of 247) | .99 (edge 286, from 46 to 288) |

Dev reads ahead of the mockup at the same name. Likely cause: the file name is the time the snapshot was asked for, and the frame lands after that (`slow.py`, at x20 a one second capture is 50 ms of label). Inferred from the script, not measured. The curve itself is pinned by `the_columns_move_as_zerons_do` (Rust, tolerance 1.5). The shape of the move is the same: picture holds, clip opens, tabs and nav ride the edge.

## Frames

Script is ms, layout is ms. Toggle runs, Dev 62 against HEAD on Dev 63, same 12 chats.

| Run | HEAD frames | HEAD script p50/p90 | HEAD script total | HEAD layout p90/total | After frames | After script p50/p90 | After script total | After layout p90/total |
|---|---|---|---|---|---|---|---|---|
| Off, close | 40 | 0/.351 | 4.21 | 1.74/13.5 | 19 | .275/.45 | 4.85 | 1.51/16.4 |
| Off, open | 39 | .107/1.749 | 17.0 | 1.89/17.3 | 30 | .30/.399 | 9.94 | 1.71/23.9 |
| Dark, close | 12 | .312/.393 | 3.41 | 1.75/13.6 | 12 | .331/.457 | 4.16 | 1.39/14.8 |
| Dark, open | 60 | .036/.316 | 10.3 | 1.57/37.1 | 29 | .316/.473 | 9.70 | 1.73/21.1 |
| Flat, close | 11 | .301/.346 | 3.11 | 1.93/16.8 | 18 | .337/.479 | 6.37 | 1.45/22.4 |
| Flat, open | 13 | .225/.293 | 5.68 | 1.41/15.7 | 34 | .312/.438 | 10.9 | 1.75/29.4 |
| Inset toggle | 16 | .073/.134 | 1.60 | .65/7.07 | 18 | .104/.214 | 2.45 | 1.2/12.7 |

Plain reading:
- **The brief's "no script or layout per frame beyond the baseline" is not met.** Script per frame rose about 0.1 ms at p90: 0.29-0.39 at HEAD (also 0.27-0.44 on the 4-chat baseline, `base-frames.txt`), 0.40-0.48 now. Attributed, not isolated by a toggle run with it off: the Strip's shade effect runs up to 3 times a frame, over `top_bar.sliding`, which runs by script over the now longer move. An earlier form through a state cost 115 µs a frame; it is now a direct `anime.utils.set`. **Superseded below**: see "Toggles, final numbers" under the review findings.
- Layout per frame at p90 rose in Dark open (1.57→1.73) and flat open (1.41→1.75), and fell in the other four sidebar runs. Inset toggle's layout p90 rose .65→1.2, its script .134→.214, per frame still under a quarter of a millisecond of script.
- Base 12 runs are noisy (the mock streams), so the frame counts should not be read as gains or losses. A longer tween means more frames and a larger script total in flat. Off and Dark open totals came down, likely noise.
- Compositor tweens versus script: card, picture, corners, opacity, rail fill and scrim are bindings. The script running per frame is `top_bar.sliding` (existing, longer) plus the shade effect (new).
- **Idle, 10 s: 0** ("nothing ran") on chat in Off, Dark, flat, Settings; hero 0 on recount, one settling frame in the first read.
- **Blurred art key**: `shell_art_baked` before and after toggles in Glass `[]` and `[]`. That only shows no new key; at blur 10 the Dev produced no bake during this check, so it does not show a baked key surviving a toggle. By code the key is path and radius only, never geometry, so a toggle has nothing to re-bake on.

## Corner crop

`corners-after.png`: top left and top right at 4x at 1512x949, 1287x803, 1287x804 and a zoom with a fractional height of 862.73 pt. Round. Box corner pixel is the window's 8,8,10. Foot rows 14→23→8, right columns hairline only, no bright line. Compared with `reina-shell/2-upstream-corner.png` by eye only.

## Falsifiers (Dev, temporary edit, restored)

- Art clip off: box corner (55,55,57) against (8,8,10). `falsify-corner.png`, `falsify-noclip-dark`.
- Rail fill on over art: x ≤ 44 (32,32,32), hard change at x 46 to (35,29,49); C1 continuous. `falsify-rail-column-dark`.
- Hole removed: join (28,25,45)→(41,35,68) step against continuous.
- Picture riding the card: stillness region maxdiff 29-54 against 0.

Each temporary edit hot-reloaded Reina's Dev 60 and Dev 61 for the moment it was in the tree, as did every working save. All restored. The last one, the shade effect off in `session_tabs.luau` for about a minute to isolate the full-screen test, came after the final suites; it was restored from a copy and compared byte for byte, so the suites ran on the tree as handed back.

## Side by side against the mockup, each difference

`side-{dark,light}-{inset,flat}-{open,hidden,settings}.png`: mockup left, zgx right.

1. Right and bottom gap 5, mockup 4. It is the row's `WINDOW_EDGE`, which the list and panels depend on. Kept. Reina can see the number here, the eye cannot.
2. Hidden: card left 50, pane 50 after finding 14. Over Settings folded the list keeps its 51, as c0983f61e pins.
3. Fade starts at y 35.2 as the mockup; the brief's text reads 46 below the foot. Followed the mockup, which ends at the same y 88.
4. A2 selected tab keeps `tab_fade`'s continuation below the bar. Mockup: flat shade, white .08 overlay and a step at the foot. Ours is continuous, without the white overlay. That is what item 3 asks. Effect to look at: the selected tab is told by a 0.5 pt hairline (the same stroke and token as HEAD) and its missing shade, so over a dark part of a picture it reads quieter than the mockup's. Compare `base-frameoff-chat-open-dark` with `after-frameoff-chat-open-dark`.
5. Flat selected tab head radius. **The first pass here was wrong**: it said `$radius.lg`, and the head actually rendered square (finding 1). Now round at the token's value; the mockup's is 10.
6. Settings list has no right hairline in flat, mockup has a 1 px inset line. In flat the page now starts at 293, past a 5 pt window gap, as a flat chat's does (finding 12).
7. Going to Settings the card's left snaps; the mockup tweens. No art there and the list appears at once. The tween still runs behind a clip (finding 8).
8. Seam is gone in Inset and whenever there is art.
9. Rail ink is primary over art, mockup's is its own muted tone. Needed for 3:1.
10. The real picture's opacity is .418 with its own dim; the mockup uses a dim gradient. So art tones differ across the whole picture, on purpose.
11. Settings list width 242, mockup 247.
12. Traffic lights are not in snapshots (native).
13. Tabs stop at the page card with a right panel open, so no tab stands over the panel. Not in the mockup, my decision (below).
14. While the sidebar opens, the mockup's rows are anchored right, so their left side comes out from behind the rail ("arch", "the shop"). Ours keep the column's existing behavior: content stays put at full width, its right side is revealed (`⌘K` and the times come last). `motion.luau`'s header documents ours as intended, and it was not asked to change. Reina can see this at Chậm x4 and may want it either way.
15. Sidebar tone: mockup 14,14,16 in dark, Inset and flat; ours 8,8,10, the app's window token. Light 245,245,246. Flat rail matches at 32,32,32. U12 owns the Off sidebar's tone, so left.

Stress decisions not in the mockup: with a panel open, page card rises, panel card stays at y 42, toggle and Expand stand on the window's tone over the panel.

## Stress

| Case | Result | Shot |
|---|---|---|
| Split 2, 3 | Bar strip with art, rounded top, panes as cards, art clipped to bar. Only the leftmost pane draws its art: reproduced at HEAD, not ours | `stress-split2-*`, `stress-split3-*`, `base-split3-frameoff-dark` |
| Right panel | Page card rises, panel at y 42, strip limited (scroll 521 wide) | `stress-panel-*` |
| Panel expanded | Card hidden; frame strip remains in framed | `stress-panel-expanded-framedark-dark` |
| Sidecar | `#session-lanes` over art; its card reads thin over art | `stress-sidecar-*` |
| 12 tabs, long titles | Holds | `stress-12tabs*` |
| Narrow 806x540 | Card `311,4 490x531` | `stress-narrow-frameoff-*` |
| Full screen | Toggle 12, nav 54 hidden, card `50,4`; card still rises | `stress-fullscreen-*` |
| Ctrl+Tab switcher | Thumbnails keep art, since `el:snapshot` crops the window's last frame | `stress-switcher-frameoff-dark` |
| Step slide | Slowed: content at 287 slides, card 297 still. `cmd+[` only, no swipe gesture | `stress-step-slide-frameoff-dark` |
| Tab drag | Rider forced through its state, since the replay tape never started a drag. Real drag logic only via Luau "reorders by a drag" | `stress-tab-drag-riding-dark` |
| Plugin page | Card `297,4` | `after-plugin-page-framedark-dark` |

Matrix: `after-{frameoff,framedark,frameglass,flat}-{chat,chat-noart,hero}-{open,hidden}-{dark,light}.png`, `after-*-settings-open-*`; baselines `base-*`. Frame shots use a scratch copy of Reina's wallpaper plus generated white, black and bright pictures. Reina's look applied from `~/.zeron/ui-settings.json` (read only).

## Tests

Final tree, after the review round. Luau first and alone, then cargo. After the Luau run only Rust test files and `.base.json` changed. After the cargo run one comment in `page.luau` changed, then `.base.json` was re-recorded and `zeron_v2_is_in_step` re-run green; the full suites were not run again for that comment.

`zgx test ui` (Luau): **926 passed, 2 failed**, both on the known red list: `a settings link (About's rows)`, `About says which Zeron this is`. Includes `the bar stands still going into Settings and out of it, frame by frame`.

`cargo test --no-fail-fast --tests` (Rust): bin **525 passed, 1 failed**, 20 ignored. 4 targets failed, all five failing tests on the known red list:

| Test | State against HEAD |
|---|---|
| `fit_tests::a_window_resize_moves_everything_one_way` | Red, same lines (the file's … from the window's right) |
| `the_controls_slide_to_the_lights_place_in_full_screen_and_back` | Red, 18 script runs while they slide, 16 at HEAD (verified at HEAD through `ZERON_ZGX_TEST_UI`). Not new runs: the same two a frame, for one frame more in the window. See "Full-screen test" under the review findings |
| `no_debugging_left_in_src` | Red, `src/main.rs:206`, not ours |
| `no_debugging_left_in_ui` | Red, seven leftovers, none in a file this work added to (`composer_mentions`, `transcript`, `chat/init`, `shell/sidebar`) |
| `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled` | Red, `no host action named chat.catalog_on`, a heading not found |

Tests edited because they pinned old geometry or timing:
- `ui/tests/appearance_frame.test.luau`: first test now reads "The frame runs under the whole window with art on the page and nothing without it; the page's card rises on every look"; `#page-art` x 0; `.art-scrim` under `#shell-page-card`.
- `src/drop_tests.rs`: `zerons` 260 ms `(.2,.8,.2,1)`, tolerance 1.5.
- `src/fit_tests.rs`: `EASE_STEP` 68.
- `src/window_buttons_tests.rs`: `#shell-page-card`, `frames(30)`.
- `ZERON_V2_BLESS=1`: `ui/templates/zeron-v2/.base.json` for the v2 token, and re-recorded after the review round: `page.luau`'s changes are to the root card, which v2 does not have, so nothing was brought over.
- `src/shell_tests.rs`, `src/split_tests.rs`, `ui/tests/shell_in_place.test.luau`: a folded page is 1 pt wider, gap 4 beside the rail instead of 5 (finding 14).

Added in the review round: two, see "Tests added and changed in this round". Spacing and geometry otherwise stay proven by shots per AGENTS.md.

## Review findings (`shell-chrome-review.md`)

Each reproduced on Dev 62 before any fix, unless the line says otherwise. Shots: `rv-<n>-*-before.png`, `rv-<n>-*-after.png`. Layer is Dev unless named.

**1. Corners. Reproduced.** Inset off, the selected tab's head was square in dark and light (`rv-1-flat-head-*-before`). Cause as the review says: a token on a single corner renders 0. Fix: `tab_box` gives all four corners numbers read from the theme, through `ui.raw`; the pane uses `rounded = "$zeron.inset.radius"` with numeric `rounded_tl/tr = 0`, the pattern zgx's own test pins. Proof: `rv-1-flat-head-*-after`, head round, foot open; `rv-1-hover-wash-dark-after`, wash round. Those were before the corners went through `ui.raw` to quiet the design lint, so reshot on the final code: `rv-1-flat-head-*-final-after`, `rv-1-hover-wash-dark-final-after`, the tab's box corner pixel is the bar behind it, (28,25,45) / (223,220,238), against (55,52,69) / (253,252,254) inside. The pane's foot clip was not sampled on its own: it is the same pattern. This also corrects my report's difference 5.

**2. Split, then Settings. Reproduced.** Inset on, two panes, Settings: no card, `#shell-page-fill` hidden, page 245 in light (`rv-2-split-settings-*-before`). Fix: `art.split` is false while Settings shows. Proof with frame Off and Dark, both themes (`rv-2-split-settings-{off,dark}-{dark,light}-after`): card `297,4 1210x940`, fill shown, window 8,8,10 / 245,245,246 at x 296, card 14,14,16 / 253 at x 300. Luau: new test "a split's tab has the page's card under Settings", which fails on a scratch copy with the fix taken out.

**3. Inset off, hidden, art, split. Reproduced.** Rail column bare window tone below y 42 with a hard edge at x 46: x 44 (8,8,10), x 47 (25,22,30) at y 500 (`rv-3-flat-hidden-split-*-before`). Fix: `art_under_rail()` is false in a split and under the expanded panel. The picture can't run under the rail there, so the rail takes its Off tone. Proof: x 10-44 is (32,32,32) / (232,232,234) at y 30 and y 500, card `46,0` (`rv-3-*-after`). Expanded panel in the same look: x 10-44 (32,32,32) / (232,232,234), page beside it (`rv-3b-flat-hidden-expanded-*-after`). A straight rail edge at x 46 remains in those two states by design: it is the no-art rail, not the C1 look. Named for Reina.

**4. Inset on, split, no art, light. Reproduced.** Selected tab was an outline over 245 (`rv-4-split-noart-light-before`). Fix: in a split the bar's part of the card always has the card's fill. Proof: strip 253 / 14,14,16, window 245 / 8,8,10 (`rv-4-split-noart-*-after`). Remaining tone: the focused pane under it reads 245 in light, the existing `zeron.inset.active` token. I left it; Reina may want to look at the white strip over the paler panes.

**5. Hole across the strip's edge. Reproduced, cause direct, fixed.** A selected tab pushed across the strip's end: its art stopped at a hard vertical line while the face faded (`rv-5-tab-at-edge-dark-before`). Fix: the shader feathers the hole over the strip's own fade bands, passed as two more params. Proof: `rv-5-tab-at-edge-dark-after`, no line. State set by writing the scroll offset, since the driver can't wheel to it.

**6. A dragged-out tab's slot. Reproduced, cause direct, fixed.** Slot kept 2 pt (`Tab chat 2` 2x32). Fix: its `border_sides` are all 0 while riding. Proof: 0x32, the next tab 4 pt on, at the tab gap. Drag state forced through its store: the replay driver does not hold a tab out.

**7. Corners' timing. Reproduced from code, fixed.** `radius` used `moved` (260 ms). Fix: `faded_in`, 180 ms ease-out, 120 reduced. Not separately measured on pixels: the corner's change in the 260 vs 180 ms window is under what a capture can show, and I did not build a special slow run for it.

**8. Flat, hidden, art, into Settings. Reproduced.** Card went 242→288, its fill sliding under the transparent list. Fix: the card sits in a clip whose left snaps to the list's edge on Settings; the tween may run behind it, nothing shows. One plain div more, no per-frame work. Proof, token slowed x20 for one read, restored: at 600 ms real the card's box is at 269 yet x 60, 120, 250, 285, 290 are all 8,8,10, and x 296, 300 are 14,14,16 (`rv-8-into-settings-mid-dark-after`).

**9. Plugin wallpaper under the bar. Reproduced.** `parallax-scenes`: `#shell-bar-shade` hidden, bar (247,168,199) (`rv-9-plugin-wallpaper-*-before`). Fix: `shows_art()` and `bar_theme()` include a plugin's wallpaper on a new chat. Proof: bar (119,83,98) dark, (246,211,225) light (`rv-9-*-after`). Controls' contrast, computed from those samples against a nominal primary ink, not read from the rendered glyph: dark 5.67-8.01, light 9.68-12.14. Not done: a plugin wallpaper does not run under the rail in C1's look, it stays right of it.

**10. Plugin pointer. Reproduced, cause direct, fixed.** Bigger than the review's 43 pt: at (400,50) the fractions were .085, .009; of the window that point is .265, .053. x was off by about 270 pt with the sidebar open. Fix: the page writes the pointer as a fraction of the window, which is the box the wallpaper now has. Proof: .2646, .0527 at (400,50); .5291, .9484 at (800,900). `ds.wallpaper.follow` keeps its one other caller, v2's page, so it stays.

**11. Panel glide and edge drag. Reproduced, tabs fixed.** See "Panel, measured". Tabs re-laid out on 18 of 19 frames of the glide. That was mine: the strip's `right` read the panel's width each frame. Now it reads where the panel rests, and only as an edge drag ends. The card's `right` is given `open_w` itself as a state (`art.panel_w`), and the 4 pt gap goes on the clip, set only when it changes. `shell_files_shown_width` moved to `screens/shell/art.luau`. Luau: new test "the tabs take their room as the panel starts to glide", which fails on a scratch copy with the old line.

**12. Inset off, Settings, sidebar open. Reproduced.** Seam 293, tone step 288 (`rv-12-flat-settings-open-*-before`), content already at 293. Fix: `page_x` is rail + 5 + list on Settings in both looks, so the card starts at the seam. Proof: `#shell-page-card` 293; x 286-292 window tone, x 293 onward page tone at y 500; seam at 293 at y 20; dark and light (`rv-12-*-after`). Bar stays put between a flat chat and flat Settings: toggle 88, Back 301, tabs 363 in both. My `after-flat-settings-open-*` shots were indeed folded; they are redone from these.

**13. Reduce motion in a running window. Reproduced, fixed for the new parts.** Inset off after turning it on live: card 297 still at once, 294 at +100 ms. A binding that reads the setting isn't possible, since `ui.tween`'s timing is fixed as it's made and a prop can't switch bindings. What is cheap: a `ui.presence` keyed on the setting, which makes the card and the rail's fill again only when it flips. Proof: live, card at 293 at once. Not fixed: `pl`, `pb`, `pr` on the page's row, the title bar's tweens and ds/sidebar decide at build as everywhere else in the app, and need a reload. I did not wrap the page's row, as a rebuild there loses the chat's state.

**14. Hidden: pane 51 against card 50. Reproduced, on a user collapse as well as on fit, not only on fit.** `pl` was 5 whenever the sidebar was folded. Fix: 4 on a chat, so pane 50 = card 50. On Settings folded it stays 5, because the list must not move: first attempt moved it and `the sidebar's toggle and the window's fit never reach Settings' list` caught that. Luau: `shell_in_place` page width now 1145 at 1200 wide (was 1144), test updated.

**Stale props.** `art` and `window_x` removed from `folder.Shape`.

### Panel, measured

Same sidebar, frame Off, Inset on, 8 tabs on Dev 62, Dev 63 on the HEAD export. Per frame, µs. The "before" row was in a split, so only its tab count compares.

| Run | Frames | Script p50/p90 | Layout p50/p90 | Frames with a tab run |
|---|---|---|---|---|
| Open, HEAD (two runs) | 19-20 | 193-228 / 291-346 | 776-1050 / 1077-1277 | 1 |
| Open, before the fix | 19 | 422 / 623 | 1876 / 2577 | 18 |
| Open, now (two runs) | 20-22 | 134-156 / 154-202 | 662-767 / 720-1042 | 1 |
| Close, HEAD (two runs) | 21 | 139-143 / 245-250 | 678-698 / 759-1102 | 1 |
| Close, now (two runs) | 18-19 | 129-150 / 292-327 | 714-803 / 977-1006 | 1 |

What's left per frame of the glide that HEAD didn't have: one binding, `#shell-page-card`'s `right`, about 25 µs. A state given as a prop still runs a binding when a script effect writes it. `#shell-files` pays the same at HEAD.

Edge drag: `zeron app drag` on zgx presses, moves and releases without frames between, so a held drag frame by frame was **not** observed. Per whole drag: one tab run, at release. That the strip holds still while held rests on the `drag_held` guard, read from code.

### Toggles, final numbers

8 tabs, frame Off, Inset on, µs, two runs each.

| Run | Frames | Script p50 | Script p90 | Layout p50 | Layout p90 |
|---|---|---|---|---|---|
| Close, HEAD | 10 | 410-413 | 483-498 | 1674-1735 | 1989-2067 |
| Close, now | 14-16 | 545-635 | 610-760 | 1551-1968 | 1652-2134 |
| Open, HEAD | 10 | 306-329 | 3848-4135 (one frame builds the sidebar's list) | 1449-1555 | 1858-1965 |
| Open, now | 15 | 343-364 | 757-771 | 1500-1556 | 1917-2025 |

**The brief's "no script per frame beyond the baseline" stays unmet**: about 0.13-0.2 ms at p50 closing, 0.04 opening. The shade's effect is the new per-frame run, 85-90 µs, sometimes a second cheaper run in the frame. It now skips Inset off and sets only what changed, which did not visibly lower it. The toggle's frame count is the 260 ms grant. `run_list` holds 5 runs per frame, so run counts aren't comparable across builds, only the phases are. That tab bindings show up on a few toggle frames here is not new: at HEAD tab width goes 144→152.25 the same way, those runs were just under the cap.

Idle 10 s on chat: "nothing ran" (final code, again in Off, Dark, flat via `after2-frames.txt`, taken before the last two small edits to the shade's effect and `pl`). Item 10 re-run on the final geometry (x20, restored): maxdiff 0 over all frames flat and Inset, 11-13 only at about 25-32 ms going flat↔inset (shade's fade). Draft with chats still folder 1458, draft 1466.

### First frames of a toggle (review's "not reached")

No lag. Temporary Luau test, stepping one frame at a time through both directions, 22 frames each: card x = pane x = sidebar's right + 4 on every frame (`311/311/307`, `243/243/239` … `50/50/46`). Test harness, not the window: real frame pacing is not covered by this.

Other "not reached" items, not run: Glass `fades()` during toggles, drop-zone overlay shapes, third-party templates that copy `ds/tokens` without `zeron.rail.off`.

### Item 6

Checkerboard picture, 64 px, placement full, on both sides of the card's edge at 2x. Edges found along x = card-2 and card+2 for y (13 edges on each side), and along y 2 and y 6 for x (24-29 edges).

| Frame | Sidebar | Largest y offset | Largest x offset |
|---|---|---|---|
| Dark | open / hidden | 0 / 0 | 0.5 / 0 device px |
| Glass, blur 0 | open / hidden | 0 / 0 | 0.5 / 0 |
| Glass, blur 10 | open / hidden | 0 / 0 | 0.5 / 0 |

Half a device pixel is the sampling's own step. Sidebar look `plain`. Glass at blur 10 shows the same edges as blur 0, which agrees with the earlier note that the Dev did not bake a blur, so this does not prove alignment of a baked copy. Shots `rv-6-seam-*`.

### Full-screen test, 16→18

Not two new script runs. Per-frame calls from a temporary test, current tree and HEAD export (via `ZERON_ZGX_TEST_UI`): both are 2 calls a frame while they slide, then 0, on the same x values. Mine starts one frame later, so nine frames of it fall in the test's window against eight. Those two per-frame calls are `ds/title_bar.luau:402` and `:426` (read from a real full-screen run on both Devs), existing at HEAD, and why the test is on the known red list. On scratch copies: bringing `M.sidebar` back to 180 ms moves it back; removing the shade effect, the bar wrapper's theme or the frame's card does not. So it comes from the granted 260 ms token, how it does is not traced. Nothing of mine to remove. In a real full-screen run the shade's effect adds 3 to 4 runs to the whole transition, not one per frame.

### Tests added and changed in this round

Added: two in `session_tabs.test.luau`, named above, each falsified. Changed: `shell_in_place.test.luau` page width. Temporary tests removed.

## Not run, rows left, assumptions

- Needs Reina's hand: real window resize feel, the look on Reina's actual wallpaper at acceptance.
- Upstream corner compared by eye only.
- Real pointer tab drag mid-shot not captured. Swipe gesture not driven. Windows untested.
- Held panel edge drag frame by frame not observed, see "Panel, measured".
- Glass blur re-bake: see Frames, proof is weak on Dev.
- gpui side-by-side not done: the brief makes the mockup the reference for these three.

## Incidental, not fixed

- In a split only the leftmost pane draws its art (HEAD too, `base-split3-frameoff-dark`).
- New chat past many tabs: the draft tab lands outside the strip, auto-scroll is stale (HEAD too: draft 1865 at 12 tabs). A small hole wedge at the strip's end shows now.
- `ds/sidebar_icon.luau:48` runs 220 ms under reduced motion.
- Past about a strip of tabs, a chat clicked in the sidebar leaves its selected tab out of view: `Tab chat 1` at x -458, offset unmoved, at HEAD on Dev 63 and now on Dev 62 alike (-162). Wider than the first pass's note about the draft tab; same place.
- A split's tab shows its panes' tiles overlapping its title by about 2 pt: tiles end at 408, title starts near 406 (`rv-4-split-noart-light-after`). `face_row`, not touched by this work; not checked at HEAD.
- In a split, the right pane's upper part is the art's scrim over nothing, down to the hero's foot, then the pane's own tone: a horizontal step (`rv-3-flat-hidden-split-dark-before`). The same root as the leftmost-pane incidental.
- `#session-lanes` Sidecar card reads thin over art.
- During slides the strip's `split_ref` lags: folder stroke and hole differ by one frame. Split-pane art swims one frame in motion (card_ref origin).
- Layout warnings `boundary.luau:155` and `init.luau:638` (was 625), presence zero-size, pre-existing. The `shadow` design lint warning moved to `frame.luau`.
- Reduced motion only applies after a rebuild.

## Folders left

`target/zgx-dev62`, `target/zgx-dev63` (dcg blocks the move). Scratch: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/sc/` and `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/mockwalk/`. `sc/bis/` is the last scratch copy of the UI used to falsify and bisect. Dev 62 and Dev 63 are quit, their engines stopped. Reina's running Dev 60 and Dev 61 hot-reloaded this work. Zeron Beta and `/Applications` carry the old code until rebuilt.
