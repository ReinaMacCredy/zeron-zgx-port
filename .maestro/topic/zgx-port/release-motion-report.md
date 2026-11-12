# Release motion: first-launch handoff + What's New in zgx (report, written as I go)

Brief: `release-motion-brief.md`. Main checkout, `main`. `git status --short` before the first edit showed only `.omo/`, `.openidea/`, `skills/` (not mine, untouched).

## Status

Done. Committed on local `main` as `405420a59` (not pushed, no version bump). The running app keeps the old code until Reina rebuilds.

## What changed

Rust (`apps/zgx`):
- `Cargo.toml`/`Cargo.lock`: depends on `crates/docs` (`zeron-docs`), the crate gpui's `crate::whats_new` re-exports. One parser and the same `resolve`/`released` rules read `crates/ui/whats_new.toml` for both apps. Lock gains `zeron-docs`, `toml 0.8`, `toml_edit`, `toml_datetime`, `toml_write`, `serde_spanned`, `winnow`; cargo also re-unified some Windows-only `windows-sys` pins (0.59/0.60 to 0.61) while resolving, which I left as cargo wrote it.
- `src/whats_new.rs` (new): at the main window's opening, `whats_new::install` resolves the launch's card exactly as gpui `boot_card` does (show / advance silently on a fresh install or an update without an entry / nothing), reading and writing `whatsNewSeenVersion` in the engine data dir's `ui-settings.json` (the gpui file, so going back and forth shows a release once). It gives the scripts `whats_new = { version, card?, highlights?, releases }` and the action `whats_new.seen` (marks the running version seen unless a newer one is). Feature and hero images come from gpui's bundled jpgs (`zeron_docs::images::IMAGES`), written once to `<app data>/whats-new/<name>` and shown by path; only the card's and the Help menu's entry get files.
- `src/migration.rs`: `whatsNewSeenVersion` is now `Home::InPlace` (read and written where it is) instead of `Home::None("no What's New card here")`. `at_launch` also returns what the run carried (`{ settings, drafts }`, settings = written keys + 1 for the themes), only on a run that carried something (`Ok`), never on a run refused as done, broken or partial.
- `src/main.rs`: `open_main` sets `migration.carried` when there is something, and installs What's New.

Luau (`apps/zgx/ui`):
- `screens/shell/arrival.luau` (new): the first-launch frame entrance and the pill.
- `screens/shell/whats_new.luau` (new): the sidebar card and the dialog.
- `screens/shell/init.luau` (+ v2 copy): the chats column takes the entrance props; `shell.whats_new` command; the dialog mounted beside the palette.
- `screens/shell/keys.luau`: `What's New…` in a `Help` menu (no key; Settings → Shortcuts can give one).
- `screens/shell/sidebar.luau`: the card in the sidebar's foot, above the connection line (a plain `require`, not a `boundary.screen`: the boundary's wrapper covered the foot's Access/Local rows in `hit_sweep_tests::every_control_takes_the_pointer_where_it_is_drawn` at 720 pt wide, found by the full host run and fixed)
- `screens/chat/composer.luau` (+ v2 copy): the pill, inside the composer's box, 14 pt over its top, centred.
- `locales/en.json`, `zh-Hans.json`: 14 keys each.
- v2 copies changed alike and `.base.json` blessed (`ZERON_V2_BLESS=1 … zeron_v2_is_in_step`).

## Decisions

- Blur: zgx has `blur` (CSS `filter: blur()`, a cached layer), so the frame blurs 8 → 0 over the same 400 ms. It is bound only on a launch that carried something (`fresh` at load); every other launch gets the chats column's props untouched, so no layer and no bindings.
- Count: "Moving your settings… n/N" counts to settings + drafts, 45 ms a step in at most 9 steps (step = ceil(N/9)), then 120 ms to the check, as the mockup paces it.
- Done text leaves out a zero part: three messages (`moved`, `moved_settings`, `moved_drafts`), ICU plurals.
- Typing: the pill leaves when the composer's text (`chat.composer.text`) changes after it shows.
- Card waits on the pill: it springs 500 ms after it is due and the pill has gone (`arrival.waiting()`).
- Dialog: built on `ui.modal` directly (ds Dialog's own motion is 200 ms `out(3)` from .98), with its own 240 ms `cubicBezier(.22,1,.36,1)` scale from .96 and a 160 ms fade. The scrim is zgx's modal backdrop: its fade is zgx's, not settable to 180 ms from Luau (named as a difference).
- Help menu: zgx-desktop makes any menu label a menu, so "Help" is a new menu holding only What's New….
- Reduced motion (`ds/motion` `reduced_now`, Zeron's setting or the system's): frame cross-fades 150 ms with no scale or blur; pill appears without rising (fade only); card appears at once (no spring, no shine); dialog fades 150 ms, features at rest.

## Found on the Dev, fixed

- The launch does one host-asked full reload (`zeron app reloads`: `#1 full: the host asked for it`), which drops `ui.after` timers and animations under way while keeping states. First Dev run: the pill stuck on "Moved 89 settings and 2 drafts" (its 5.2 s timer gone). Fix in `arrival.luau`: the run's times are kept in states (`arrival_started_at`, `arrival_moved_at`) and a reload resumes from where it stood (pill still due, still counting, its remaining stay, a leave under way finished); the frame's props are bound for the whole migrating run (not only before `played`), and a cut entrance finishes in 150 ms. `whats_new.luau` likewise lands a card mid-spring and re-arms one whose 500 ms timer was dropped. Proven: the save itself hot-reloaded the stuck Dev, the pill left and the card sprang.
- The dialog's scroll took 240 pt whatever its content (a `grow` scroll in an auto-height modal); it is now `min(460, content)`, so the dialog reaches 513 pt (480 x 513 on the Dev).

## Proof

Layers:
- Luau `ui/tests/release_motion.test.luau` (shell_fixture, 6 tests): pill timing (absent at 333 ms, counting at ~580 ms, "Moved 9 settings and 2 drafts", still up at ~5.5 s, gone by the end of its leave), card held while the pill is up then springing after, zero part left out ("Moved 3 settings", "Moved 1 draft"), never twice (a second `migration.carried` on the same run shows nothing), typing sends the pill away, the pill's link opens the dialog on Highlights with features and improvements, Changelog lists 0.2.132, Escape closes and `whats_new.seen` is told once, card x is seen and dismisses, `shell.whats_new` is in the `Help` menu and opens the dialog, the card opens the dialog, no card without one.
- Rust: `whats_new::tests` (card once, seen written into the gpui key keeping other keys, never lowered; fresh install records silently; released entries newest first), `migration::tests::the_launch_s_pill_is_told_only_what_was_carried`.
- Falsified: dropping `arrival.waiting()` from the card's gate fails "the card waits for it" (line 60); dropping `seen()` from dismiss fails "it's seen" (`expected 0 to be 1`). Both restored.
- Dev 74 (`target/zgx-dev74`, port 49874, debug `zeron-zgx` because `ZERON_ZGX_MIGRATE` is a debug-only switch and `run-zgx-dev.sh` builds release; launched by `$S/rm/dev74.sh` with the same env as `run-zgx-dev.sh` plus `ZERON_ZGX_MIGRATE=1`, mock, dead edge, never signed in). Seed: `tests/fixtures/migration/v0.2.132.json` as `ui-settings.json` (whatsNewSeenVersion 0.2.131) and a 2-draft `composer-drafts.json`. Log: `migration: carried 88 settings and the themes and 2 drafts`; pill said "Moved 89 settings and 2 drafts". Second launch (marker removed, file reseeded): `carried 2 settings and 2 drafts` (the rest already held), pill gone, card up with no help. Closing the dialog wrote `"whatsNewSeenVersion": "0.2.132"` into the Dev's `ui-settings.json`.
- Shots `shots/release-motion/` (light and dark each): `frame-1of3`, `frame-2of3`, `frame-end`, `pill-1of3`, `pill-2of3`, `pill-end`, `card-1of3`, `card-2of3-overshoot`, `card-shine-mid`, `card-end`, `dialog-highlights`, `dialog-changelog`; `sheet-light.png`/`sheet-dark.png` put nine together. The in-between frames are the animation's own states set to the eased value at that time (frame 1/3: scale/blur ease 0.867, opacity 0.69; 2/3: 0.992/0.988; pill 1/3: rise 0.867, fade 0.73; card 1/3: rise 0.957, fade 0.868; 2/3: overshoot 1.085), not timed captures: a CLI snapshot can't land within 133 ms.
- Frames: launch with migration, 9 s: 201 frames, p90 2.4 ms; entrance frames 7-13 ms; one 806 ms frame is the launch's host reload (`script 786 ms`, debug build), not this work. Card shown, then 10 s idle: `nothing ran`. Dialog open, 2 s: 19 frames, median 3.8 ms, max 17 ms; then 5 s idle: `nothing ran`. No baseline at the previous commit (would need a second debug build); the idle 0 and the non-migrating path (props untouched) are the comparison.
- Full `zgx test ui`: 1540 passed, 0 failed. `zgx check ui`: 1261 errors (main's 1261, same set after normalising paths). Full `cargo test --no-fail-fast --tests`: only the 5 known reds (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`) after the hit-sweep fix (rerun green alone); `zeron_v2_is_in_step` green after the bless.
- Dev 74 quit by pid (app 47334, then a later app and its engine); `target/zgx-dev74` left in place (dcg blocks recursive deletes and moving folders to the Trash).

## Differences and things not done

- Scrim: zgx's modal backdrop, not a 180 ms fade of ours. The dialog has no exit animation (the modal leaves at once).
- The Dev has no project, so the new-chat page shows "Add a project" and the composer itself is hidden; the pill sits where the composer's top would be (inside its box), over the empty state. Its place over a visible composer is not shot.
- The card's shine band shows faint vertical edges at its ends mid-sweep (`card-shine-mid-light.png`); not chased.
- The count reads "Moving your settings… n/N" with N = settings + drafts.
- Not sampled against gpui (no gpui reference Dev shot); this surface is new to zgx, the mockup is the reference.
- The 19 MB of gpui's What's New jpgs now link into the zgx binary through `zeron_docs::images::IMAGES` (only the shown entry's are written to disk). A build-script filter to the newest entry's images would cut it; not done.
- Reduced motion paths are covered by code reading only (no test or shot with reduced motion on).
