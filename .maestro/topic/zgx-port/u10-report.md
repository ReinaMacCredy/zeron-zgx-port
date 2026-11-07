# U10 report: window frame, glass and wallpaper

Working tree only, nothing committed. No version bump, no push, no zgx pin change. `crates/**` untouched.

## Result in one paragraph

Off, Dark and Glass frames, the three frame sidebar looks, Whole and Fade, Chat background Hero and Full, the wallpaper folder with Shuffle and Cmd+U, Match wallpaper colors, the Glass select and its tint and dimming, Inset card, three-way Reduce motion, the Advanced look disclosure and the Adjust dialog's new buttons and states are in, and match gpui closely in both themes (region table below). Idle stays 0 frames in every look. Blur is baked by the host, so it costs no frame work; the frame itself costs about 3 ms of GPU per frame during a sidebar toggle. No row needed a zgx change.

## Rows left, with the reason

| Row | Verdict | Why |
|---|---|---|
| Tab bar shade: the selected tab's own fill | PARTIAL | Setting built, the fade into the page and the Off band are painted. The tab's fill waits for U11's chat tabs. |
| Glass control plates | PARTIAL | Left on purpose. gpui uses `glass::` plates only on the dictation button and track and on the compact effort slider (`composer.rs:12703,12973`, `pickers/compact.rs:1379-1469`, `pickers.rs:9360`). gpui's Settings switches do not use them (`settings/widgets.rs:907`), so the checklist's "switch and slider fill" overstates it. Those surfaces belong to Voice and the effort picker. |
| Terminal background and tuning, Terminal font family and size | MISSING | Usage C, excluded by the brief. |
| Reveal sidebar on hover | MISSING | U12. |
| Pause animations, Smooth scrolling, Color scheme cards, theme library rows | unchanged | Not in the brief's list. |

Checklist: verdict cells of both sections updated. Three font rows were stale (pickers and search already existed, `ui/tests/appearance_fonts.test.luau`), now HAVE.

## zgx changes needed

None required. Two would improve a row, neither blocks it:

| zgx file or API | Behaviour wanted | Why Luau or the host can't reach it | Today |
|---|---|---|---|
| `ui.image` / image cache (`crates/zgx-script`) | a `ui.preload(src)` that decodes a picture ahead without drawing it, for gpui's lookahead of 3 | no script API decodes without a node | `decode = "sync"` on wallpaper pictures: one main-thread decode at each swap, no blank |
| `fade` prop | a smoothstep curve option | `fade` is linear, and a layer shader per copy costs an isolated layer | the card's hero uses a shader with smoothstep, the frame's and chat's copies use linear `fade`. Hard to see once blurred and shaded. |

Possible zgx bug, not diagnosed further: a node with `fade`, inside a clip much shorter than it, draws nothing. Hit by the Off band (art 683 high in a 42 high `overflow = "hidden"` box; removing the clip or the fade each brought it back). Worked around with `unfaded` in `frame.luau`.

## What changed, how it is proven

Layers: **Dev** running Dev 60 or 72; **Luau** `zgx test ui`; **Rust** `cargo test`. New test file `ui/tests/appearance_frame.test.luau`, 16 tests.

| Feature | Where | Proof and layer |
|---|---|---|
| Frame Off, Dark, Glass, painted under tab bar, rail and sidebar | `screens/shell/frame.luau` (new), mounted first in `#shell-chats` | shots (Dev), "The frame runs" (Luau) |
| Shade, blur on Glass only | `settings/appearance.luau`, `frame.luau` | "the frame's rows" (Luau), `shell_frame_*` persisted (Dev) |
| Frame sidebar Plain, Darker, Glass; blend Whole, Fade | `frame.luau` `look_blur`, `extra_shade`, `fades` (Fade 260 pt, gpui's `SIDEBAR_FADE_WIDTH`) | shots (Dev), Luau |
| Card lifted, stronger edge, opaque fill while framed | `page.luau` `CARD_LIFT`, `ds/tokens.luau` `framed_bg`, `framed_edge` | shots (Dev) |
| Title bar seam | `page.luau` `#title-seam` | shots (Dev) |
| Chat background, Hero and Full, follows the card, split panes | `frame.Layer` in `page.luau` | "A chat shows" (Luau), shots (Dev). Split panes: tree only, no shot. |
| Placement, Opacity, Blur (step 4), Scrim, Tab bar shade, live preview | `settings/appearance.luau`, `#chat-background-preview` | Luau, `u10-zgx-settings-chatbg*.png` (Dev) |
| Wallpaper folder, Choose folder | `settings/wallpaper.luau`, `src/settings.rs` `wallpaper.folder` | "Choose folder" through the harness's `pick_folder` (Luau), `a_wallpaper_folder_lists_its_pictures_alone` (Rust). System dialog not exercised. |
| Shuffle, cooldown, damaged file skipped, Cmd+U | `ds/shuffle_order.luau`, `wallpaper.shuffle`, `keys.luau` | 12 live presses: w4 w6 w5 w1 w3 w4 w2 w5 w6 w3 w1 w4, no repeat within 4 (Dev). Real key stroke `cmd+u` moved w3 to w2 (Dev). Luau tests. |
| Crossfade 180 ms, no blank | `ds/wallpaper.luau` `FADE`, `decode = "sync"`, `wallpaper.luau` `FORGET_AFTER` | Sampled the card's and sidebar's mean brightness after each press, also with FADE slowed to 2 s (Dev). See "Two bugs found". |
| Hero shape, crop, composer cutout | `frame.luau` `hero_height`, `ds/wallpaper.luau` `ART_MASK`, `ds/composer_surface.luau` | 72%, 760 max: "hero is the" (Luau); shots (Dev) |
| Match wallpaper colors, accent helper line | `ds/look.luau`, `src/settings.rs` `main_color`, `wallpaper.color` | Luau, Rust, `"#fcc778"` from a real file (Dev) |
| Glass select, Glass tint, Dim bright backdrops, Backdrop brightness | `ds/material.luau`, `ds/glass_tint.luau` | Luau; 0.8 over 0.3 gives 0.94 coverage, gpui's numbers |
| Inset card switch | `ds/look.luau`, `page.luau` | "The frame runs" (Luau), `u10-sbs-dark-inset-off.png` (Dev) |
| Reduce motion three-way | `ds/motion.luau` `choice`, `choose` | "Reduce motion" (Luau), `settings_in_place` |
| Conversation width Reset | `settings/appearance.luau` | Luau |
| Adjust: Reset, Zoom in, Zoom out, Background changed, Preparing preview | `settings/appearance.luau`, `wallpaper.adjust_blocked` | "Adjust" (Luau) |
| Advanced look, opened by a search hit | `settings/appearance.luau` `ADVANCED` | "Advanced look" (Luau) |
| Missing-font warning | `settings/appearance.luau` `font_gone` | Luau |

### Two bugs found by the live checks, both fixed

1. **Dark flash between pictures.** Card brightness dropped from 110 to 28 during a swap. Two causes: `decode = "async"` left the new picture blank, and `wallpaper.forget` deleted the old file at once, which removed the old picture instead of letting it fade. With FADE at 2 s the old one vanished on the first frame. Now `decode = "sync"`, and the forget waits 1 s. The slowed trace then showed a real dissolve.
2. **Off band was black.** Art under the tab bar did not draw with frame Off (the `fade` under a clip above). Inset card off also lost the band; gpui keeps it, starting at the sidebar's edge and unshaded (top row at x=600: gpui 215,176,121, zgx 208,156,92). Both fixed.

## Side by side, gpui left, zgx right

`.maestro/topic/zgx-port/shots/u10-sbs-{dark,light}-{off,dark,glass,plain,darker,fade,chat-hero,chat-full}.png`, plus `u10-sbs-dark-inset-off.png`; the singles are `u10-gpui-*` and `u10-zgx-*`. Same picture, same 1512x949 window.

Mean colour per region, `gpui / zgx`:

| Shot | top band | sidebar upper | sidebar foot | card hero | card foot |
|---|---|---|---|---|---|
| dark off | 81,47,27 / 79,45,26 | 17,17,17 / 16,17,19 | 17,17,17 / 16,16,19 | 139,84,48 / 140,76,38 | 17,17,17 / 16,16,19 |
| dark dark | 78,47,26 / 75,44,25 | 32,22,17 / 28,19,17 | 16,16,16 / 12,12,14 | 144,86,49 / 145,80,39 | 13,13,13 / 22,22,24 |
| dark glass | 78,47,26 / 75,43,25 | 32,22,17 / 29,19,17 | 16,16,16 / 12,12,14 | 144,86,49 / 145,80,39 | 13,13,13 / 22,22,24 |
| dark plain | 85,51,28 / 82,47,26 | 34,23,18 / 29,19,17 | 17,17,17 / 11,11,13 | 144,86,49 / 145,80,39 | 17,17,17 / 22,22,24 |
| dark darker | 59,36,21 / 54,33,22 | 23,16,13 / 23,17,17 | 12,12,12 / 13,13,15 | 144,86,49 / 145,80,39 | 13,13,13 / 22,22,24 |
| dark fade | 85,51,28 / 82,47,26 | 32,22,17 / 34,22,18 | 16,16,16 / 13,13,15 | 144,86,49 / 145,80,39 | 13,13,13 / 22,22,24 |
| dark chat-hero | 25,20,16 / 25,19,16 | 15,14,14 / 15,14,15 | 16,16,16 / 12,12,14 | 34,25,19 / 42,33,28 | 15,15,15 / 22,22,24 |
| dark chat-full | 23,19,16 / 24,18,16 | 17,14,13 / 19,16,16 | 15,13,11 / 20,17,16 | 40,29,20 / 48,35,29 | 22,19,15 / 29,25,23 |
| light off | 217,184,162 / 223,188,168 | 255,255,255 / 244,245,245 | 255,255,255 / 245,245,246 | 199,144,106 / 206,140,100 | 252,252,252 / 245,245,246 |
| light dark | 223,192,170 / 232,199,180 | 229,219,214 / 232,222,218 | 244,244,245 / 246,246,247 | 204,146,107 / 216,150,109 | 252,252,252 / 253,253,253 |
| light glass | 223,192,170 / 232,199,179 | 229,219,214 / 232,222,218 | 244,244,245 / 246,246,247 | 204,146,107 / 216,150,109 | 251,251,251 / 253,253,253 |
| light plain | 221,188,164 / 231,195,173 | 226,215,210 / 230,219,215 | 244,244,245 / 245,245,247 | 204,146,107 / 216,150,109 | 255,255,255 / 253,253,253 |
| light darker | 229,206,190 / 236,216,203 | 238,231,228 / 237,230,228 | 248,248,249 / 245,245,246 | 204,146,107 / 216,150,109 | 252,252,252 / 253,253,253 |
| light fade | 221,188,164 / 231,195,173 | 229,219,214 / 229,217,213 | 244,244,245 / 245,245,246 | 204,146,107 / 216,150,109 | 252,252,252 / 253,253,253 |
| light chat-hero | 237,232,228 / 241,233,230 | 246,244,244 / 243,242,242 | 244,244,245 / 246,246,247 | 245,236,230 / 238,228,222 | 253,253,253 / 252,252,252 |
| light chat-full | 235,230,227 / 238,232,229 | 244,241,239 / 240,236,235 | 249,247,245 / 244,241,240 | 242,231,223 / 236,223,215 | 250,247,244 / 246,242,239 |

### Remaining visual differences

From this unit:
- **Dark card is lighter while framed:** 22 against gpui's 13 to 17. It follows zgx's "card lighter than the window" token, and the chat shots inherit it (card hero 42 against 34).
- **Dark sidebar foot is darker:** 12 against 16, from zgx's `zeron.window` colour.
- **Light Off:** the sidebar is 245 grey in zgx, white in gpui, because zgx's sidebar sits in its own card with a gap where gpui's shares one. This predates U10.
- **Blur quality:** `fast_blur` on a 640 px copy, against gpui's own blur. Soft and close, not identical, and the effect is dropped on blurred copies as in gpui.
- **Frame and chat copies** fade linearly (see zgx changes).
- **Off has no card lift, Fade reaches a 5 pt strip** past the sidebar at the bottom.

Not from this unit, visible in the shots:
- zgx's top bar is 42 high, gpui's 44.
- No selected tab fill (U11).
- zgx's new chat has no "What should we work on?" heading and no widgets.
- Sidebar row content differs, and traffic lights are native so zgx's snapshot does not draw them.

Readability: text over frame and artwork read clearly in every shot in both themes, and tab and sidebar text stayed legible at default shade. The owner's own eye has not seen it.

`u10-zgx-settings*.png` show the Settings rows in dark and light. I did not get a gpui Settings shot to set beside them (the click path fell back to New chat); rows and copy were compared against `crates/ui/src/settings/appearance.rs` by reading it.

## Frames

`zeron app frames` over a mark, Dev 60 at 1512x949, release build. HEAD's UI ran the same binary on Dev 61 with `ZERON_ZGX_UI`, alternating with the working tree, so load matched (load average 12 to 30, other agents building). Toggle is sidebar collapse then open; three toggles each, two rounds for the first four rows.

| Look | Idle 10 s | Toggle frames | Interval ms | `present` p50 ms |
|---|---|---|---|---|
| HEAD, wallpaper, no frame | **0** | 53, 35, 36, 54, 37, 37 | 11.6 to 14.3 | 7.9 to 11.5 |
| Off | **0** | 49, 30, 28, 50, 33, 28 | 12.2 to 18.3 | 9.0 to 14.1 |
| Dark | **0** | 32, 30, 29, 30, 29, 28 | 14.1 to 17.8 | 11.7 to 13.9 |
| Glass, blur 28 | **0** | 31, 31, 28, 28, 28, 28 | 15.8 to 18.0 | 12.9 to 14.3 |
| Dark, Fade | **0** | 31, 28, 27 | 16.3 to 18.0 | 13.3 to 14.6 |
| Chat, Hero | **0** | 43, 26, 25 | 15.4 to 23.4 | 10.9 to 15.5 |
| Chat, Full | **0** | 28, 26, 25 | 16.0 to 21.1 | 12.9 to 16.5 |
| Session, Chat background off | **0** | 35, 35, 31 | 12.6 to 16.2 | 8.6 to 12.2 |

What it costs:
- **Blur per frame: nothing measurable.** Glass and Dark are within noise of each other. The blur is a 640 px PNG of about 130 KB, drawn as a plain image. An earlier version with the `blur` prop ran at 33 ms p50 and went past the 88 MiB layer budget; that is why it is baked.
- **Bake:** once per picture and radius, off the main thread. Cmd+U to the new picture showing: longest frame gap 87 to 105 ms in 3 of 4 trials, 847 ms in one under load. That covers the copy, the bake and the sync decode. The old frame art holds until the bake lands.
- **Frame during a toggle:** about 3 ms more GPU per frame, 29 frames against 36 in the same window, so about 60 fps where HEAD reached about 75 on this loaded machine. Work is in `present`; script, layout and paint stayed under 1 ms p50.
- **Off** also resizes its art each frame during a toggle, as gpui does, which adds about 2 ms of paint. Keeping the crop still would change the settled picture against gpui, so I kept gpui's look.
- **GPU memory:** 2 to 3 layers, 14 to 35 MB, nothing "degraded" in `errors` after the bake.

## Falsified

Each change was made, the check run, the change restored.

| Broken | Check that failed |
|---|---|
| Shuffle order ignores history | `Shuffle's order` line 57 |
| Cmd+U passes empty history | `⌘U picks` line 98 |
| Damaged picture stops the shuffle | `⌘U picks` line 111 |
| `frame.View` draws nothing | `The frame runs` |
| Frame ignores Inset card off | `The frame runs` |
| Band dropped on Inset off | `The frame runs` |
| Hero height uncapped | `hero is the` (864 against 760) |
| Chat art with the switch off | `A chat shows` |
| Full placement ignored | `A chat shows` (576 against 800) |
| Search doesn't open Advanced | `Advanced look` |
| Reduce motion On still follows the system | `Reduce motion` |
| Glass select not synced with the switch | `Glass: the select` |
| Shuffle shown with no folder | `Choose folder` |
| Conversation default changed | `Conversation width resets` |
| Folder lists non-pictures (Rust) | `a_wallpaper_folder_lists_its_pictures_alone` |
| `shell_frame_style` as `ui.state` instead of `ui.persist` | relaunch on Dev 60 read `"dark"` instead of the `"glass"` it was set to |

Persistence (Dev 60, set, quit, relaunch, read): `shell_frame_style/shade/blur/sidebar/blend`, `shell_chat_background` and its five, `shell_wallpaper_folder/history/source/color`, `surface`, `frost_tint`, `frost_dim_backdrop`, `frost_backdrop_brightness`, `wallpaper_theme_colors`, `motion_follow_system`, `settings_conversation_width` all came back as set. `inset_card` was read after relaunch but not changed before it.

## Suites

| Suite | Command, from `apps/zgx` | Result | u9b |
|---|---|---|---|
| Host | `ZIG=... cargo test --no-fail-fast --tests` | **560 passed, 6 failed, 20 ignored** | 558, 6, 20 |
| Luau | `zgx test ui` | **880 passed, 2 failed** | 864, 2 |

Run on the final tree, with no Dev running. The same 6 and the same 2 are red as in u9b, no new names.

Known red list: `u9b-report.md`.

- Rust reds: `fit_tests::a_window_resize_moves_everything_one_way`, `full_screen_titlebar`, `leftovers::no_debugging_left_in_src`, `leftovers::no_debugging_left_in_ui` (same 7 findings), `reload::a_reload_keeps...`, and `zeron_v2_is_in_step_with_the_default`.
- Luau reds: `a settings link (About's rows)`, `About says which Zeron this is`.
- **`zeron_v2_is_in_step` needs a decision.** It now names `ds/sidebar.luau`, `ds/tokens.luau`, `screens/shell/init.luau`, `screens/shell/page.luau`. I did not bless it. v2's own `screens/shell/init.luau` got `shell.random_wallpaper`. The rest doesn't apply: v2's layout never mounts `frame.View`, so `frame.framed` stays false there (`drawn`) and the new tokens and `card_bg` are unread.

Existing tests changed because rows moved behind Advanced look or gained rows, none weakened: `settings_in_place` (picture rows, Reduce motion is now a select, hairline counts up by 2 for the folder and Chat background rows), `plugin_settings` (opens Advanced, hairline count). `zgx lint ui`: 0 errors, 6 warnings, none added (`appearance.luau` conversation width label is HEAD's line, moved; the other five are fixtures). `tools/i18n.py check`: its 33 problems are all in `ui/demos/files_snapshot.luau`.

## Settings map

Nothing carries these from gpui yet: `src/carried_settings.rs` covers the sidebar only. It is outside this brief, and this table is what extending it needs.

| Setting | gpui `ui-settings.json` | zgx store key | Values, default |
|---|---|---|---|
| Window frame | `shellFrame.style` | `shell_frame_style` | off, dark, glass; dark |
| Frame shade | `shellFrame.shade` | `shell_frame_shade` | 0 to 0.8; 0.58 |
| Frame blur | `shellFrame.blur` | `shell_frame_blur` | 0 to 40; 28 |
| Frame sidebar | `shellFrame.sidebar` | `shell_frame_sidebar` | plain, darker, glass; glass |
| Sidebar blend | `shellFrame.blend` | `shell_frame_blend` | whole, fade; whole |
| Chat background | `chatBackground.enabled` | `shell_chat_background` | false |
| Placement | `chatBackground.placement` | `shell_chat_background_placement` | hero, full; hero |
| Opacity | `chatBackground.opacity` | `shell_chat_background_opacity` | 0.2 |
| Blur | `chatBackground.blur` | `shell_chat_background_blur` | 24 |
| Scrim | `chatBackground.scrim` | `shell_chat_background_scrim` | true |
| Tab bar shade | `chatBackground.tabShade` | `shell_chat_background_tab_shade` | 0.55 |
| Wallpaper folder | `wallpaperFolder` | `shell_wallpaper_folder` | path, "" none |
| Wallpaper source | `wallpaperSource` | `shell_wallpaper_source` | path, "" |
| Wallpaper history | `wallpaperHistory` | `shell_wallpaper_history` | list, 8 at most |
| Wallpaper colour | `wallpaperColor` | `shell_wallpaper_color` | "#rrggbb", "" |
| Match wallpaper colors | `wallpaperThemeColors` | `wallpaper_theme_colors` | false |
| Glass | `surface` (themeDefault, frosted, opaque) | `surface` (theme, frosted, opaque) | gpui themeDefault; zgx carries over from `frosted` |
| Glass tint | `frost.tint` | `frost_tint` | 0.5 to 1; 0.8 |
| Dim bright backdrops | `frost.dimBackdrop` | `frost_dim_backdrop` | true |
| Backdrop brightness | `frost.backdropBrightness` | `frost_backdrop_brightness` | 0.1 to 1; 0.3 |
| Inset card | `insetShell` | `inset_card` | true |
| Reduce motion | `reduceMotion` (system, on, off) | `motion_follow_system` + existing `motion_reduce` | system |

Existing keys unchanged: `shell_wallpaper`, `shell_wallpaper_image` (gpui `newThreadComposerBackground`), `shell_wallpaper_effect` (`newThreadBackgroundEffect`), `settings_conversation_width` (`transcriptWidth`). The kept picture's path differs: gpui's `new-thread-backgrounds/`, zgx's `new-chat-backgrounds/`.

## Assumptions and decisions to check

- **Theme default comes to Frosted:** zgx's themes carry no recommendation, so "Theme default" can't ask for opaque.
- **Conversation width default stays 660** and Reset goes there. gpui's is 736. That is an existing zgx default; say if it should change.
- **Advanced look closes most of Appearance** on first open, as gpui. Fonts stay outside; math moved inside.
- **Glass window against a real desktop:** `zeron app snapshot` draws the window's own pixels, so frost over what's behind was compared against a snapshot only, not by eye with a bright window behind.

## Not run

- The system folder dialog (`ui.open_folder`), only the harness's `pick_folder`.
- Hover on split panes with Chat background on, and a split shot.
- Windows and Linux. `decode = "sync"` and the host actions are not platform-specific in my code, but nothing was run there.
- A real Glass Dim comparison with bright windows behind.
- `rustfmt`: `apps/zgx` files were not formatted, per the brief.

## Residual risks

- **Deferred forget:** the old kept copy goes 1 s after a swap. Quit within that second and the copy and its blurred files stay in `new-chat-backgrounds/` forever. Harmless size, no cleanup exists.
- **Sync decode** stalls the main thread once per swap and once per first paint on a large picture. Kept copies are capped at screen size, so it is bounded. Opening New chat with art on Dev 60: longest frame gap 54 to 65 ms, paint max 29 to 39 ms, three trials. No HEAD number to set beside it, since HEAD decoded off the main thread.
- **`baked` cache** is by path, so a kept path reused after being forgotten would point at a deleted blur. Real kept names are unique; I only hit this by reusing a name by hand in a proof.
- **Zeron v2** shows the frame's rows in Settings but draws no frame. Ran once on Dev 61 with `ZERON_ZGX_UI` set to the default's UI with v2's overlay copied over it: New chat with its own wallpaper and Settings → Appearance opened with no script error and no `#shell-frame`. Not the real template install path.
- **Module header doc lists** (`src/settings.rs`, `shell/appearance.luau`, `shell/art.luau`, `settings/wallpaper.luau`) were not extended with the new actions, following the no-comment rule, so they are now incomplete.

## Incidental, not fixed

- `zeron app errors` on Dev shows `column #shell-page: content overflows its clip vertically by 42` on a new chat with art. That one is mine (the art layer starts at the window's top), a diagnostic only, nothing visible. `boundary.luau:155` and `init.luau:604` layout warnings are present on HEAD's UI too.
- `zeron app quit` left the engine running on both kinds of Dev (`target/zgx-dev60/zeron-engine`, Dev 72's `Zeron Engine`), so the next launch said "not free" until I stopped it. Docs say quit sends SIGTERM to the engine in `engine.lock`.
- `zgx test ui` filters by test name, not file: `zgx test ui appearance_frame` reports `0 passed`.
- Dev 72 (gpui) reads real usage logins (`Usage: Claude Code · 5h 7%` in its tree), as already noted in memory.

## Folders left behind

`target/zgx-dev60` (includes generated `wallpapers/w1..w6.jpg` and kept copies), `target/zgx-dev61` (the HEAD baseline and the v2 run), `target/macos-dev72` (its `ui-settings.json` now has a background, `shellFrame`, `insetShell: false`). All apps I launched are quit. Scratch, including HEAD's UI export, is under `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u10`. The dcg guard blocks removing these, so they stay.
