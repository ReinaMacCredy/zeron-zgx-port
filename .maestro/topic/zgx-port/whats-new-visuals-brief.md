# Brief: What's New visuals in zgx, animated like gpui's

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/whats-new-visuals-report.md`, written as you go.

## Why

Reina opened What's New in the zgx app and every feature shows only a flat gradient block ("whatnew sao lại trống không thế animation như mấy cái trước đâu"). In gpui each feature (and some improvements) has an animated visual: `whats_new.toml` entries carry `visual = "<id>"` / `hero_visual`, drawn by `crates/ui/src/shell/intros` (`since_visual(id, theme, clock)`, `is_since_visual`, `VISUAL_HEIGHT`) and framed in `crates/ui/src/shell/whats_new.rs` (`visual_frame`, `visual_stage`, the card's hero). The first zgx build (commit 405420a59, `apps/zgx/ui/screens/shell/whats_new.luau`, `apps/zgx/src/whats_new.rs`) skipped them on purpose; Reina now wants them.

## What

- Rebuild in zgx Luau (ui.canvas / anime / ds parts, theme tokens so light and dark both work) the visuals of every feature and improvement the dialog can show for the current version (0.2.132's entry), and the card's hero visual. Match gpui's: what is drawn, layout, motion, timing, loop. Read each gpui visual's Rust and port it faithfully; look at gpui captures for reference (the gpui Dev bundle route in `docs/app-api.md`, a Dev N not in 60-63, 66, 68, 69, 72, mock only, never signed in), or the existing What's New docs images.
- Key them by the same visual id the toml uses, in one registry, so a later entry (0.3.0) adds its visual by id. A feature whose id has no zgx visual keeps the gradient.
- Visuals animate only while visible (dialog open / card shown) and stop when closed: idle frames must be 0 with the dialog closed. Reduced motion: a still frame.
- If a gpui visual can't be expressed in zgx at all, say which and why in the report; don't fake it with a static image unless Reina's gpui one is static too.

## Where and how

Main checkout `/Users/reinamaccredy/Code/zeron-fork` on `main` (read `AGENTS.md`; `git status --short` before the first edit and each commit, commit only your own paths). zgx CLI: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli-up/bin/zgx`. Strings in both locales if any.

## Verify

- `zgx test ui` (main: 1540/0), `zgx lint ui` adds no finding under `ui/screens` or your files, host tests at the known reds (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`; `a_thought_being_written_fades_its_words_in` fails under load only).
- Proof on zgx Dev 74 (`zeron app launch --zgx --mock`, own `ZERON_DEV_ROOT`, never signed in): for each visual, a capture beside gpui's at a matching moment, light and dark, under `.maestro/topic/zgx-port/shots/whats-new-visuals/`, plus a contact sheet. Quit the Dev by pid.

## Rules

Mock only, never a real model. Never port 27654, never write under `~/.zeron`, never touch `/Applications` or pids 11702/11743. Do not rustfmt `apps/zgx`. No comments except a one-line why. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push, no version bump.
