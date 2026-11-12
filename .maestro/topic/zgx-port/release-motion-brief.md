# Brief: first-launch handoff + What's New in the zgx app

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/release-motion-report.md`, written as you go.

Mockup Reina chose: `.maestro/topic/zgx-port/release-motion-mockup.html` (open it in a browser, section 2 option B and section 1 option A; every timing below is in its CSS/JS). Work in the main checkout `/Users/reinamaccredy/Code/zeron-fork` on `main` (no other thread is editing; run `git status --short` before the first edit and each commit, commit only your own paths). Read `AGENTS.md` first.

## 1. First launch after moving from the old app (mockup "Lần đầu mở" B)

When the zgx app starts on a run where migration carried something from the gpui app (`apps/zgx/src/migration.rs`, its marker: carried settings, drafts, what was left out), and only that once:
- The app frame enters from scale 1.02 and transparent to its rest in 400 ms, ease-out-quint (cubic-bezier(.22,1,.36,1)); opacity over 300 ms. If zgx can blur the frame cheaply, 8 px to 0 over the same 400 ms; if not, skip the blur and say so. The gpui window itself can't be shown, so the mockup's fading old frame is dropped.
- 450 ms later a pill rises 8 px and fades in (260 ms ease-out-quint / 180 ms) centred over the composer, about 14 pt above it, frosted like the app's other floating pills: a spinner and "Moving your settings… n/N", counting to the marker's real number, then a green check and "Moved N settings and M drafts" (use the marker's real counts; leave out a zero part) with a "What's new" link that opens the What's New dialog of part 2. It leaves after 5.2 s (160 ms ease-in, 6 px down), or on the link, or when the person types.
- Reduced motion (zgx's setting, if any): the frame cross-fades in 150 ms, the pill appears without rising.
- Never on a run that carried nothing, nor on a debug build without `ZERON_ZGX_MIGRATE=1`, nor twice.

## 2. What's New (mockup section 1 option A)

The gpui app has it (`crates/ui/src/whats_new.rs`, `crates/ui/src/shell/whats_new.rs`, entries in `crates/ui/assets/whats_new`); the zgx app has none (`migration.rs` maps `whatsNewSeenVersion` to "no What's New card here"). Build it in zgx reading the same entries file, so one entry serves both apps:
- After an update to a version that has a released entry and onboarding is done, a card springs up at the bottom left of the sidebar 500 ms after launch: rise 14 pt, 420 ms cubic-bezier(.34,1.56,.64,1), then a shine across its gradient hero over 900 ms ease-in-out. Hero shows the version; title and one line from the entry; a close button. When part 1's pill shows, the card waits until the pill leaves.
- Clicking it opens a 480 pt dialog over a scrim (180 ms fade; dialog from scale .96, 240 ms ease-out-quint): header "What's new in <version>" with a Highlights | Changelog segmented switch; Highlights lists the entry's features, each entering 10 pt up over 360 ms ease-out-quint, staggered 80 ms, then the improvements; Changelog lists versions. Esc and the scrim close it. A Help menu item (or wherever zgx keeps "What's New…") opens it too.
- Seen state in `whatsNewSeenVersion` (the gpui key, so a person going back and forth isn't shown it twice); update `migration.rs` so the key carries over instead of being dropped.
- Feature heroes: the gpui app draws per-feature animated visuals in Rust that zgx can't reuse; use the entry's image if it has one, else the gradient hero. Don't port the 34 gpui visuals.
- Do not write the 0.3.0 entry content and do not bump the version: that is the release step. A test entry in a fixture is fine.

## Verify

- zgx UI tests for the new screens (extend nearby tests: onboarding, settings, migration), `zgx check` not above main's 1261 errors, host tests (`cd apps/zgx && cargo test`) at the 5 known reds only (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`). CLI: `$S/zgx-cli-up/bin/zgx` if present (`S=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad`), else build one from `~/Code/zgx` at the rev in `apps/zgx/Cargo.toml` with `--features inspect,i18n` into the scratchpad.
- Proof on zgx Dev 74 (`zeron app launch --zgx --mock`, its own `ZERON_DEV_ROOT`, never signed in, mock only), seeded with a gpui-style data dir so migration carries something: captures at about 1/3, 2/3 and the end of the frame entrance and the pill, the card's spring, the dialog open, in light and dark, saved under `.maestro/topic/zgx-port/shots/release-motion/`. Quit the Dev by pid when done.

## Rules

Mock only, never a real model. Never drive Dev 60-63, 66, 68, 69, 72; never port 27654; never write under `~/.zeron`. Do not rustfmt `apps/zgx`. No comments except a one-line why. Strings in both zgx locales (`en`, `zh-Hans`). The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push, no version bump.
