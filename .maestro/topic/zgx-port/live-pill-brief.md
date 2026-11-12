# Brief: the titlebar live pill (option B), zgx native

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/live-pill-report.md`, written as you go.

## Why

Reina stays in one thread and wants to glance up to see how the others are doing. gpui has a triage pill and tray (`crates/ui/src/shell/triage.rs`, NeedKind Asking, PlanReady, Failed, Decision, Task); zgx has none. Reina picked option B of a mockup built in zgx's own pill language, the Updates button (`apps/zgx/ui/screens/shell/updates.luau`): `.maestro/topic/zgx-port/live-pill-native.html` (open it, click the pill, wait ~12 s for a thread to finish), shots in `shots/live-pill-native/{dark,light}/` and `pill-zoom-{dark,light}.png`.

## What (the mockup is the spec; where it and gpui disagree on data, gpui's data wins, the mockup's look wins)

- **Pill**, on the titlebar left of the Updates button, built from the same parts as `updates.Button` (lift the shared stack/tile/crescent/button into a ds piece both use, do not copy): 28 high, radius lg, hover `$hover`, open `$zeron.selected.flat.bg`. Up to 3 agent-mark circles (20, step 15, crescent cut 2.5): threads that need Reina first, then working ones. Then a count chip (16 high, radius full, white digits): blue `$`ask/info tone = how many need Reina; when none do, accent/working tone = how many are working. Then the glyph: working spinner (`status.StatusIcon working`) while anything runs, check when all are done. Nothing working or waiting: the pill hides, as Updates does.
- **Finish moment:** when a thread finishes, its mark comes to the front with a pop and the glyph is a green check for 3 s, then back.
- **Tray** = `Menu.panel` popup like Updates', ~360 wide: a 44 head (left "N working · M need you" tertiary, right "Seen all" secondary pill when there are done rows); groups Needs you / Working / Done since you left (xs tertiary labels); rows 52 like Updates rows: 28 mark tile with a status dot, name (current thread gets "· viewing"), one line (the question in info tone, the plan line, the error in danger, or the live current tool + model + child-agent count for working rows, elapsed time tabular on the right with a small spinner, or done summary + "2m ago" + green check). Actions as Updates' Skip/Update pair: Asking "Open" + "Answer" (Answer expands the options as pills under the row, answering in place); PlanReady "View" + "Approve"; Failed "Dismiss" + "Retry"; clicking a row opens that thread. Footer line: background shells count and usage limits per provider. Scrolls with edge fades past ~420. Cmd+I toggles, Esc collapses an expanded answer first, then closes.
- Data from what gpui's triage uses (engine session status, pending ask_user/plan/failed, child sinks, background shells, usage); port what zgx lacks. Answer/approve/retry go through the same calls gpui's triage makes.
- Strings in `en` and `zh-Hans`.

## Where and how

The main checkout is free of other agents now, but `chrome-parity` (worktree, owns the titlebar tab strip and frame) and `quick-capture` (worktree, composer tokens) are running, and the titlebar is shared with chrome-parity: work in a worktree. `git worktree add .maestro/worktree/live-pill -b live-pill main`, `scripts/seed-worktree-target.sh` from it before any build, `CARGO_TARGET_DIR=$PWD/target`. Keep titlebar edits to inserting the pill (one line beside `updates.Button`), so the merge with chrome-parity stays clean. Do not merge: the Lead does. zgx CLI: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli-up/bin/zgx`.

## Verify

- `zgx test ui` (main 1542/0), `zgx lint ui` adds no finding in files you touch, host tests at the known reds (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`; `a_thought_being_written_fades_its_words_in` flakes under load).
- Idle cost: with the tray closed and nothing changing, the pill draws no frames except the spinner's own paint; with the tray open, elapsed times tick once a second, no 60 fps.
- Proof on a zgx Dev you pick (`zeron app launch --zgx --mock`, own `ZERON_DEV_ROOT`, never signed in; not 60-63, 66, 68, 69, 72, 74-78): mock threads in each state (working with a child, asking, plan ready, failed, done), captures of the pill and the open tray in light and dark beside the mockup shots, the finish moment (two frames), an answer given from the tray landing in its thread. Under `.maestro/topic/zgx-port/shots/live-pill/`. List every visible difference from the mockup, fixed or with its reason. Quit the Dev by pid.

## Rules

Mock only, never a real model; lab chats need explicit mock config. Never port 27654, never write under `~/.zeron`, never touch `/Applications` or pids 11702/11743. Do not rustfmt `apps/zgx`; other Rust per file through stdin. No comments except a one-line why. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push, no version bump. Keep disk above 10 GB.
