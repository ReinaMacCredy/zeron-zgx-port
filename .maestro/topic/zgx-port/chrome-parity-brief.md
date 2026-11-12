# Brief: the zgx window chrome over a wallpaper matches gpui's

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/chrome-parity-report.md`, written as you go.

## Why

Reina, on the zgx app with a wallpaper (an anime art picture) behind the window: the top bar is broken ("đứt"), not smooth like gpui. In her capture (`/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/images/17.png`) the strip holding the traffic lights, sidebar toggle and back/forward arrows has a tinted, blurred band that ends in a hard vertical edge where the tab strip ("New session" tab) begins, and a hard line under the bar. In gpui the same area reads as one continuous, smoothly fading surface. She asked to check it and make sure the port is complete, not half.

## What

1. Find why: in zgx `apps/zgx/ui/screens/shell/frame.luau` (art scrims, `zeron.art_scrim.*` tokens, the rail gradient around line 612), the titlebar / tab strip (`screens/shell/` tabs, `ds/` tab parts), the sidebar header; in gpui the wallpaper path (`crates/ui/src/shell.rs`, `rail.rs`/`app_rail.rs`, the tab strip, the scrim/blur/frosted code, `crates/ui/src/theme*`). Port gpui's actual layering: which surfaces draw a scrim, blur or tint over the art, their gradients, stops, opacities, and where edges fade instead of cut.
2. Then sweep the rest of the window chrome over a wallpaper the same way, side by side with gpui on the same picture and size, in light and dark, sidebar open and collapsed, with 1 and several tabs, frame Off/Dark/Glass (Settings > Appearance): titlebar, tab strip, rail, sidebar, frame/inset edges, the composer area's scrim, Sidecar if open. Every visible difference is fixed or listed with the reason it can't be.

## Where and how

The main checkout has another agent editing What's New (`apps/zgx/ui/screens/shell/whats_new.luau`, visuals). Work in a worktree: `git worktree add .maestro/worktree/chrome-parity -b chrome-parity main`, `scripts/seed-worktree-target.sh` from it before any build, `CARGO_TARGET_DIR=$PWD/target`. Do not merge: the Lead does. zgx CLI: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli-up/bin/zgx`.

## Verify

- `zgx test ui` (main 1540/0); `zgx lint ui` adds no finding under `ui/screens` or `ui/ds` files you touch; host tests at the known reds (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`; `a_thought_being_written_fades_its_words_in` flakes under load).
- Proof: zgx Dev 75 (`zeron app launch --zgx --mock`, own `ZERON_DEV_ROOT`) beside a gpui Dev bundle (`docs/app-api.md`, pick an N not used: never 60-63, 66, 68, 69, 72, 74), same wallpaper, same window size; native-resolution captures, before and after, pairs under `.maestro/topic/zgx-port/shots/chrome-parity/`. Quit both by pid.

## Rules

Mock only, never signed in, never a real model. Never port 27654, never write under `~/.zeron`, never touch `/Applications` or pids 11702/11743. Do not rustfmt `apps/zgx`. No comments except a one-line why. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push, no version bump. Keep disk above 10 GB (41 GB free now).
