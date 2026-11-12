# Chrome parity over a wallpaper: report

Worktree `.maestro/worktree/chrome-parity`, branch `chrome-parity` off `main` 448d4c046. Not merged (the Lead merges).

Commits: 7715b512c (one surface, option A, island), 22d123fa6 (card at the bar's foot always, one strip), 38a840209 (UI tests), fb408b5cb (host tests).

## Cause of the seam

zgx drew the top bar inside the page card; gpui does not.

- **gpui** (`crates/ui/src/shell.rs` `card()`, `top(TITLEBAR_HEIGHT)`): the card always starts at the bar's foot.
  - **Framed** (Inset on, frame Dark or Glass, art): the bar is the frame. That is the art under the frame's shade, one surface with the rail column. Only the selected tab carries the card's surface up into it (`shell/tabs.rs` `folder_tab_backdrop`: fill, art, `tab_fade`). The flat 55% "tab shade" band is drawn only when not framed (`shell.rs` ~16352, `framed.is_none()`).
- **zgx before:** the card started at y 4 and held the bar. The bar was the card's sharp art under a flat 55% window-tone band (`BAR_SHADE`), with a step at y 42.
  - Left of the card's edge was the frame, a different surface.
  - Result: a hard vertical edge where the lights' band met the tab strip, and a hard line under the bar (17.png).
  - The same cut showed with the sidebar collapsed: the rail column and the band formed an L of flat tone against the art (Reina's 26.png).
- **zgx also hard-coded gpui's island off:** the frosted glass behind lights, toggle and arrows on New chat, sidebar collapsed, over art (`screens/shell/title_bar.luau`).

## What changed

All Luau, under `apps/zgx/ui`.

| Piece | Before | After |
|---|---|---|
| Card top (`frame.luau` `card_view`) | y 4 with Inset on, y 0 off; the bar inside the card | Always y 42, the bar's foot, as gpui's. Navigating between a framed page and an unframed one never moves it. Its edge has no top side. |
| Card top corners | always rounded | Rounded when framed, as gpui's. Square when not, because the strip above is the card's top and carries the corners. |
| Bar, framed | card art + flat 55% band | The frame. Over it, option A's strip: the frame's band blurred 28 under the accent tint, fading in from the strip's start (`STRIP_IN`), so the frame runs into it with no edge. |
| Bar, not framed (no art, frame Off, Inset off) | card art + 55% band, or card fill | Option A's strip. No art: `mix(zeron.window, accent, 18% light / 16% dark)`. Art: the card's fill and picture blurred 28 under the accent tint. It shares the card's left and right edges and its top corners. |
| Sidebar away | strip from the card's edge | The strip runs from the window's edge, under the lights, to the window's top, so lights to tabs are one surface in every look. The rail column joins at the card's corner. |
| Selected tab | a hole in the 55% band; an outline stroke (flare 8, 32 tall) | The card's own surface cut to the tab (`#shell-tab-surface`): fill, picture and tab shade. 36 tall, top radius 10, concave 10x10 feet, no outline in any mode. `folder_tab.luau` deleted (unused). |
| Tab fade under the bar | `BAR_SHADE` shader | A plain gradient in the card (`tab_fade`); the shader and `art.shade` are gone. |
| Other tabs | `$text.secondary`; hover `$hover` box with a transparent border | Ink at 72% (light) or 70% (dark). A 30-point hover pill (light `#ffffff59`, dark `#ffffff14`). A 1-point rule between tabs (light `alpha(text.primary,.18)`, dark `#ffffff24`), hidden beside the selected or hovered tab and during a drag. |
| Vertical line | tab content 3-4 pt under the lights | The tab reaches the strip's foot (y 6 to 42). Its content, pill and rules are centred on the lights' line, y 21. |
| Island | always off | gpui's condition (`frame.island()`): sidebar folded, New chat over art. |

New tokens `zeron.strip.*` (`frame.luau`) derive from `{accent}`, `{zeron.window}` and `{text.primary}`, picked per scheme by `frame.strip_token`. The hover and rule whites are literal, as the spec gives them.

## Proof: Dev 75 (zgx) beside Dev 76 (gpui)

**Setup**

- **zgx Dev 75:** main's release `zeron-zgx`, with `ZERON_ZGX_UI` pointing at this worktree's `apps/zgx/ui`. "before" runs on `git archive HEAD` of the UI. Mock, dead edge, root `target/zgx-dev75` in the worktree.
- **gpui Dev 76:** main's `target/debug/zeron`, bundled without a build. Mock, dead edge, root `target/macos-dev76` in the worktree.
- **Same picture on both:** Reina's wisteria art, `new-chat-reina.png`, 2047x1447. Same window, 1502x903.
- **Chats:** seeded with `rpc_probe`: one project, three mock chats.
- **Reina's values on both:** Inset on; frosted, tint 0.96; frame Dark, shade 0.38, blur 10, look Darker, Whole; chat background Hero, 0.418, blur 0, scrim on; tab shade 0.55.

**Shots** are under `.maestro/topic/zgx-port/shots/chrome-parity/`.

- `gpui-<state>.png`, `before-<state>.png`, `after-<state>.png`: native 2x.
- `3x/<state>.png`: the top-left at 3x, gpui over before over after.
- States: dark and light × art and no art × sidebar collapsed and open × New chat and chat, plus `-hover` on an unselected tab.
- Also: frame Off, frame Glass, Inset off (collapsed and open), split (`after-dark-art-split.png`, `after-light-noart-split.png`) and Settings (`after-zgx-settings-*.png`).
- `mockup-vs-zgx.png`: option A mockup rows beside zgx, light and dark, with and without art.

**Reina's scene** (`3x/dark-art-collapsed-home.png`):

- Lights, island, toggle and arrows sit on the frame band, which runs into the strip with no vertical edge.
- The only edge is the card's rounded corner at the bar's foot, as gpui's.
- The rail column is the same frame.

**The Lead's open-sidebar points** (`3x/dark-art-open-chat.png`):

- The strip's left is the card's left.
- Tab text is on the lights' line.
- The selected tab is the card's surface with feet.

**Sampled colours, gpui / zgx after** (6x6 point means, `samp.py`):

| Point | gpui | zgx | Note |
|---|---|---|---|
| Rail column | 47,41,56 | 44,38,53 | dark, art, collapsed |
| Card hero | 34,12,21 | 36,10,19 | |
| Card foot | 14,14,14 | 16,16,19 | |
| Composer area | 12,12,12 | 14,14,16 | |
| Bar right of the tabs | 39,34,90 | 31,23,73 | |
| Strip, light chat over art | 212,211,221 | 195,185,220 | option A's lavender, not in gpui |

Strip with no art, against the spec:

| Scheme | Spec | zgx | Note |
|---|---|---|---|
| Light | 221,215,236 | 217,210,232 | zgx's window tone is #eeeef0, the mockup's #f3f3f5 |
| Dark | 36,32,43 | 35,31,42 | |

**Contrast of an unselected tab's ink over art:**

| State | Contrast |
|---|---|
| Dark, New chat | 7.2:1 |
| Dark, chat | 7.1:1 |
| Light, New chat | 4.3:1 |
| Light, chat | 5.2:1 |

All are above 3:1, since the ink stands on the tinted strip, not on raw art.

**Frames and memory** (Dev 75, dark, art, sidebar open, same machine load):

| | HEAD UI | branch UI |
|---|---|---|
| Idle 10 s, settled | 0 frames (earlier run: "nothing ran") | 0 frames ("nothing ran") |
| Sidebar toggle ×3, frames | 45, 26, 33 | 41, 23, 26 |
| Toggle work p50 | 6.8 to 8.6 ms | 7.5 to 10.0 ms |
| Toggle present p50 | 5.5 to 6.9 ms | 5.1 to 7.0 ms |
| Tab switch frames | 30 | 30 |
| Tab switch work p50 | 7.7 ms | 7.5 ms |
| GPU layers | | 3 (strip, tab surface, strip box), 1.5 MB each live, 4.4 MB in all |

Both "idle" lines printed right after a relaunch show startup work, not idle cost.

## Checks

- `zgx lint ui`: 0 errors, 10 warnings, none in a touched file (all in `ds/material.luau` and `ds/mention_tokens.luau`).
- `zgx errors` on Dev 75 after the final reload: none. A 4-point overflow warning from an earlier layout of the strip is gone.
- Tests changed (commit 38a840209):
  - `appearance_frame.test.luau` now expects the card at y 42 on every look, as gpui's.
  - `shell_in_place.test.luau` "the foot's you opens your profile": it read `app:tree()`, which is cut at the tree's budget ("… 69 more"). The strip's three nodes (`#shell-strip`, `#shell-tab-surface`, `#shell-tab-art`) pushed the Account heading past that cut, although Settings had opened on Account. It now reads `app:tree("#settings")`. It passes on the base UI and failed 3 of 3 on the branch before the change.
- `zgx test ui` on the final UI: 1539 passed, 1 failed (the profile test above). After the test change, both changed tests pass alone. The full suite was not re-run after that test-only edit.
- Host tests (`cargo test --no-fail-fast --tests` in `apps/zgx`): `--bin zeron-zgx` 752 passed, 7 failed; the other targets as follows.
  - The five known reds, as before: `fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`. `a_thought_being_written_fades_its_words_in` passed.
  - `plugins::examples_tests::the_design_system_s_icons_are_its_assets_inlined` ("tasks.svg isn't inlined"): red at this branch's base 448d4c046; main fixed it in 52d87896d, which the branch does not carry.
  - Five were this branch's, fixed in fb408b5cb by measuring what option A puts there:
    - `shell_tests::the_title_bar_moves_the_window_across_its_width`, `window_buttons_tests::beside_the_traffic_lights_nothing_moves`, `beside_windows_caption_buttons_zerons_controls_start_at_the_left_on_their_line`, `the_panels_strip_clears_windows_caption_buttons_on_their_line`. They read the tab's box centre; the box now reaches the strip's foot (y 6 to 42, or 1 to 37 on Windows), and its title sits on the line (21, or 16 on Windows). They now read the title. The first tab starts 22 past New tab, not 20: the feet are 10 against the flare's 8.
    - `window_buttons_tests::the_cards_corner_follows_the_windows`: it read the card's uniform `radius`. The card now has per-corner radii, so it reads the bottom corner, which still follows the window's (8 gives 4, 0 gives 0).
  - After the fix, `window_buttons_tests` and the title-bar test: 9 passed, 0 failed. The full host suite was not re-run, because disk was down to 11 GB from other lanes' builds.

## Differences left, with reasons

- **Saturate.** Option A's `saturate(1.4)` is not done: zgx has no backdrop saturate. The strip's frost is a host-baked blur copy (radius 28), so it costs no frame time.
- **Selected tab over art is quieter than in the mockup.**
  - The mockup's page is frosted white or black glass over the art.
  - zgx's page is the art itself (Hero at 84%, chat at Reina's 41.8% under the scrim).
  - The tab reads by texture, sharp page against blurred strip, more than by tone. Light framed chat is the weakest case.
- **Bar height.** zgx's bar is 42, gpui's 44 (known).
- **First tab position.** It starts 2 points further right than before, because option A's feet are 10 points where gpui's flare was 8.
- **Rail and sidebar tone, predating this unit** (U10):
  - Light, no art: rail column 245 against gpui's 224.
  - Dark, no art: sidebar column 11 against gpui's 26.
- **gpui's wedges.** gpui paints a 55% shade into 8-point flare boxes beside the selected tab. zgx draws option A's concave feet instead, by spec.
- **Plugin wallpaper.** The strip is the tint only: a plugin's live drawing can't be baked into a blur. Its selected tab shows the card's fill, not the plugin's drawing.
- **Frame Off and Inset off.** gpui shows the art plus 55% shade in the bar, and starts the art at the card's left. zgx shows option A's strip (by spec), and the card's art stays anchored to the window (zgx's existing choice).
- **Settings.** The strip shows across the bar with no selected tab, where the card's fill used to be.
- **Not driven:**
  - A tab drag: the rider keeps its hole through the same shader parameters, code-level only.
  - An overflowing strip: the hole's edge fades are the old parameters, kept.
  - Glass with Fade blend.
  - A fractional window size at the y 42 join.
- **Sidecar.** The before and after Sidecar shots differ because the `sidecar_collapsed` state wasn't loaded when first set. No gpui Sidecar shot.
- **Native traffic lights** are not in zgx snapshots. The tab icons and order differ by data.

## Incidents

- **Look settings flipped.** On Dev 75 and Dev 76 the look settings flipped to light and the wallpaper was cleared, twice. gpui deleted its kept picture; I copied it back. Reported to the Lead.
- **Dev 75 stopped answering** once: 0% CPU, idle event loop, inspector silent. I relaunched it. Not reproduced since.
- **Background limit.** A background launch and three test runs were stopped by the background-task limit or by me after mid-run edits. The numbers above come from a run on the final UI files.
- **Dev 76 (gpui)** quit by pid (app 63867, engine 54502). **Dev 75** stays up for Reina, per the Lead, who quits it at the merge.
- **Folders left** in the worktree: `target/zgx-dev75`, `target/macos-dev76`, `target/cp-proj-75`, `target/cp-proj-76`, and the APFS clone `apps/zgx/target/debug`. Scratch scripts are in the session scratchpad `cp/`.
