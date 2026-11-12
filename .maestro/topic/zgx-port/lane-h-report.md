# Lane H report: gpui Home panel on zgx's New chat page

Branch `lane-h`, worktree `.maestro/worktree/lane-h` (off local main b82ce4a51). Dev 89 (port 49889).

## Setup
- Worktree made, root `target/debug` seeded with `scripts/seed-worktree-target.sh` (161 s), `apps/zgx/target/debug` APFS-cloned from the main checkout's (`cp -cR .fingerprint build deps`).
- Warm `cargo build --bin zeron-zgx` in `apps/zgx` (unchanged tree): OK. Disk 22 GB free before, 13 GB at the end of that build, 15 GB after (other lanes building too).

## Progress

### Slice 1, commit d9dd12d6e
- New `ui/screens/chat/home_panel.luau` (the bordered panel, composer-wide, top = pill foot + 44, `ui.scroll` with 16/16 edge fades, 48 foot room; drives the hero lift), `home_cards.luau` (Needs you / Running / Recent), `home_widgets.luau` (collapse pill + summary, Customize popover, two-column masonry, five widgets, polling). Mounted from `home.luau`.
- Data: Needs you = live_pill's `board.needs` (now exported, the third derivation avoided) + tasks Not sent / Ready to review (as the Inbox lists them); Running = `board.working`; Recent = chats idle or done, newest 3.
- Answer / Review: `waiting.open_at(key)` (new `M.want` state in waiting.luau) opens the composer's "N Waiting" card on that question. Open: the chat (`route.open_session`), or the Tasks page with the task's card.
- Settings: `prefs.home_widgets` (`settings_home_widgets`, gpui `home_widgets`, same defaults, `collapsed = true`). The whole panel follows `builtin_home_widgets`.
- Host: `GetSystemStats`, `ListListeningServices`, `GetGitActivity` added to `ENGINE_METHODS` (src/settings.rs). PRs go through the GitHub plugin's own `plugin.github.github_call` (`repository` per local git project, then `list` authored / reviewing; `pr` for the failing check's name, 3 at most), not a second fetch path.
- Hero: `ds/composer_surface` gets `lift` (0..1, 260 ms out(3)) and `foot` (pill bottom, window points). composer.luau (+ v2 copy) raises the new chat's composer by `lift * 0.2 * (page - pill)` (gpui 0.5 -> 0.3 anchor) and publishes the foot; frame.luau's hero art shrinks to `min(full, foot + 24)` by `lift` (gpui shell.rs 17596).
- Tokens `zeron.home.{panel,card,answer,answer_hover,bar,choice_edge}` in ds/tokens.luau (+ v2 copy), gpui's surface_card #111111 / #ffffff and card_fill white 4.5% / none.
- Icons: gpui's lucide-circle-x, lucide-git-commit-horizontal, lucide-git-pull-request copied into ui/assets/icons/ui, `tools/icon_svgs.py` rerun.
- Locale: `chat.home.cards.*`, `chat.home.widgets.*` in en and zh-Hans (the only two zgx ships).
- Coordinator's bug "Customize shown twice": `ui.popover` mounts its anchor itself, and I had also placed the trigger beside it (same for the two filter menus). Fixed; Dev 89 shot `shots/lane-h/w2-expanded-light.png` has one; test `the Home panel stands under…` asserts `count("#home-customize") == 1` collapsed and expanded (falsified: put the duplicate back, it failed "expected 2 to be 1"; restored).
- Side effect found: `waiting_toasts.test.luau`'s `in_card` read `app:tree()`, which stops at 200 lines; the Home panel's nodes on the fixture's New chat pushed the toasts past it (5 fails). The helper now reads each `role:status[i]` subtree. Same risk for any full-app test that reads `app:tree()` whole while on a New chat: the Lead's full run should look for it.

Checks (CLI `scratchpad/zgx-cli-kf/bin/zgx` from the worktree's apps/zgx):
- `zgx lint ui`: 0 errors, 5 warnings (pre-existing).
- `zgx test ui "the Home panel stands under"` 1 passed; `"a Needs you row opens its chat"` 1 passed.
- Neighbours: "composer place" 9, "a new chat's composer keeps its top" 1, "a draft that would run off" 1, "The art's hero" 1, "waiting" 18 (after the helper fix), "live" 8, "Inbox" 3, "Home widgets" 1: all passed.
- `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` then without bless: ok. `the_design_system_s_icons_are_its_assets_inlined`: ok.

### Dev 89 proof (mock engine, dead edge, never signed in)
Launcher `scratchpad/lane-h/dev89.sh` (root `.maestro/worktree/lane-h/target/zgx-dev89`, port 49889, `ZERON_HARNESS=mock` with `scratchpad/lane-h/mock-script.json`). Two projects (`shop`, 18 dated commits; `atlas`, 4), made with `rpc_probe Mutate createSpace`. Eight mock chats from `seed.sh`: 2 asking, 3 running (one with a background agent), 3 done. `python3 -m http.server 5173` was started in shop to act as a dev server. Shots in `shots/lane-h/`:
- `w1-collapsed-light.png`: collapsed, light (the summary reads "22 commits"; one Customize). (`w1-collapsed-dark.png` is the same light picture, misnamed at capture.)
- `w2-expanded-light.png`, `w4-expanded-dark.png`: expanded. The composer is raised (top 365 -> 250 at 1502x903). The widgets laid out by the masonry: Pull requests, Running services (`:5173 shop Python`, By Zeron), CI failures | Git activity (22, +265 -0, 14 bars with weekday initials, last day lit), This Mac (CPU/Mem/Disk meters).
- `w5-collapsed-dark.png`: collapsed, dark, the composer back at the middle. With the pointer on Needs you, its count gives way to "Mark read", as gpui does.
- `w3-customize-menu-light.png`: the Customize popover's Widgets group (five switches). The popover stands in its own window; I had no popcap, so the shot is a node snapshot (layout only, no backdrop).
- Answer on "Docs for the new API" opened `#pills-waiting-card` with both questions as tabs (tree checked).

### Differences from gpui (read from crates/ui home.rs, shell/triage.rs, shell.rs)
- PR and CI rows: none appear on a Dev. The scratch repos have no GitHub remote, so the widget reads "Nothing waiting on you" and "All checks passing". The rows, scope menu and failing-check lookup are built but not proven with data. I did not sign in, so a real PR list was never fetched.
- A PR row or CI row opens its link through `links.open` (the browser on a New chat; zgx has no PR page outside a session's panel). gpui opens its in-app PR detail.
- A Needs you row that leaves fades out (220 ms) while the rows below slide up (`each` animate, 220 ms). gpui collapses a ghost row's height. Shorter rows close the gap the same way, but the leaving row does not shrink in place.
- "N more in the tray" and the Running card's "N more" open zgx's live pill tray (`shell.toggle_tray`, the same shortcut hint). zgx has no ⌘I tray.
- Supervisor decision rows are left out (Supervisor is out of the port). Task rows Not sent / Ready to review are in, as gpui has them.
- The hero lift uses the composer's own glide, 260 ms out(3), for both the pill and the art height. gpui uses the dock's route spring for the pill and RESIZE (200 ms ease-out) for the art.
- The Customize switches are ds.Switch (40x24); gpui's are 44.8x28.8.
- The collapse pill has no aria description with the summary: a computed `description` crashed. The summary text shows on the pill itself.

### Left / not run
- No full UI suite or host suite (lane rules). Risk for the Lead's full run: any full-app test that reads `app:tree()` whole while on a New chat can lose its tail to the 200-line budget, as `waiting_toasts` did.
- `zeron app frames` over 10 s idle was not measured cleanly. The seeded running chats keep their sidebar rings turning, and the frames dump does not give a count. The widgets re-render only when a poll answer differs. They poll every 3 s (This Mac) and 5 s (services), only while the panel is mounted and `ui.window.active`.
- Once, the first collapse click on Dev 89 seemed to revert: a snapshot showed the grid still open and the setting false. A second click held. I could not reproduce it, and the UI test's collapse/expand passes.
- Dev 89 data is still in `.maestro/worktree/lane-h/target/zgx-dev89` (dcg blocks deleting it). Dev 89 has quit, and its engine and the dev server are stopped.

## Branch
`lane-h` off b82ce4a51: d9dd12d6e (Home panel).
