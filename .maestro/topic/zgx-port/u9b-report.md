# U9b report: bringing the rail to a committable state

Working tree only, nothing committed. No version bump, push or tag.

## Totals

| Suite | Command, from `apps/zgx` | Result |
|---|---|---|
| Host, working tree | `ZIG=... cargo test --no-fail-fast --tests` | **558 passed, 6 failed, 20 ignored** |
| Host, upstream `cb5f813bb` | same, in a detached worktree | 554 passed, 5 failed, 20 ignored |
| Luau, working tree | `zgx test ui` | **864 passed, 2 failed** |
| Luau, upstream `cb5f813bb` | same, in that worktree | 852 passed, 5 failed |

Nothing left red was caused by the rail, except the `zeron_v2` bless left to you.

### Every remaining failure

| Test | At upstream? | Attribution |
|---|---|---|
| `fit_tests::a_window_resize_moves_everything_one_way` | fails | Upstream's. After the rail fix its 8 fault lines match upstream's exactly: the file's "…" moves from the window's right around 932 → 880. |
| `full_screen_titlebar::the_controls_slide_to_the_lights_place_in_full_screen_and_back` | fails | Upstream's. Same message: `no script runs while they slide`, left 16, right 0. |
| `leftovers::no_debugging_left_in_src` | fails | Upstream's. The same one finding, at `src/main.rs:206` here and `:188` upstream, so the fork moved the line and did not add it. |
| `leftovers::no_debugging_left_in_ui` | fails | Upstream's. The same 7 findings in the same files. `ds/transcript.luau` is at 240/237 here and 236/233 upstream. `screens/shell/sidebar.luau:107` is by Wing (`git blame`). The fork added no `print(`, so I removed none. |
| `reload::a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled` | fails | Upstream's. Same message: `nothing matches role:heading "Links"`, with `no host action named chat.catalog_on` above it. |
| `plugins::official::tests::zeron_v2_is_in_step_with_the_default` | passes | Expected, left for your bless. See item 4. |
| `a settings link (About's rows): Open, as its click, and Copy link` | fails | Upstream's. Same line, `link_menus.test.luau:206`. |
| `About says which Zeron this is, and that this app isn't what updates` | fails | Upstream's. Same line, `settings_in_place.test.luau:499`. |

I did not diagnose the upstream failures; the brief says to report them and leave them.

Upstream's Luau run also had 3 failures that the working tree did not: two in `shell_relaunch` and one in `sidebar_device_new_chat`. All three said `script exceeded its time budget`, and that run was under load average 50-60. I read them as load flakes, not as upstream defects, and did not re-run them.

## Items

**1. Host tests: done.** All listed tests pass.
- `fit_tests.rs`: a new `RAIL` const. `a_resize_walk...`, `the_sidebar_opening...` and `a_window_resize...` now resize to `w + RAIL`, with `w` still the room the policy fits.
  - **Meaning change:** `w` in these messages is now the viewport beside the rail, not the window.
  - `a_window_resize...` was not on your list. I widened it too, so its faults could be compared with upstream's.
- `split_tests.rs`:
  - `the_side_opened_wins` resizes to `1100 + RAIL`.
  - `what_is_being_read` resizes to `room + RAIL`.
  - The new-chat card asserts `W - RAIL - 10`.
- `shell_tests.rs`:
  - `collapsed_alone` wants `W - RAIL - 2*EDGE`.
  - **Meaning change:** `the_places_plugins_target_are_there` now asserts Search is in `#sidebar-actions`, New chat is not, and New chat is in `#app-rail`.
- `hit_tests.rs`, `route_motion_tests.rs`: New chat is targeted at `#app-rail`.
- `plugins/examples_tests.rs`: clicks `#open-pull-requests`. The page-survives-reload proof is unchanged.
- `tests/pointer_cursor.rs`: `resize(1400. + 46., 860.)`.
- No assertion was loosened.

**2. `elements.rs`: described, not declared.** `#sidebar-actions` now reads "Search and plugins' pages, at the sidebar's top."
- Your brief said Search only, but plugins' other pages still live there (`app_rail.test.luau:55`).
- `#app-rail` is **not** declared. It is not one line: `screens/plugins/words.luau` carries a matching map ("the host's map says the same"), so it would also need a new `plugins.words.place.*` key in both locale files. Your call whether to add it.

**3. `min_size`: done, not exercised in a window.** `main.rs:1175` is now `(806., 500.)`.
- No matching limit elsewhere, from `rg '\b760\b'` over `src`, `tests`, `ui`, `docs`, `scripts`:
  - `fit` has no such constant.
  - `fit.test.luau:122` lists viewports for a pure function.
  - `reload.rs:1116` walks to 760x480, already below the old height minimum, so it is not bound to this limit.
  - `main.rs:1204` is the gallery window.
- `settings_in_place.test.luau:368` resizes to 760 headless, as a node-stability check; I left it.
- I reworded the comment at `settings_in_place:272` to match the new minimum.

**4. Zeron v2 patch: applied.** `git apply` was clean, 5 insertions and 1 deletion in `templates/zeron-v2/screens/shell/init.luau`. Not blessed. `zeron_v2_is_in_step` says:

> The default's ["ds/sidebar.luau", "screens/chat/composer.luau", "screens/shell/init.luau"] changed since Zeron v2 was last brought in step with it (and [] left v2).

So the bless covers three files, not only `composer.luau`. `ds/sidebar.luau` is the rail's own change (`card_x`, `no_new_row`), and v2's copy has neither. v2 therefore keeps its second New chat door, as U9 reported.

**5. Dead code: done.**
- `M.Notice` is now only the `old` chip, and `M.Old` is folded into it. `screens/shell/sidebar.luau`'s foot calls `update.Notice()` again.
- `which` is now `M.which`, for the rail.
- Removed: `engine.update.short` (en and zh-Hans, line edits only) and the `control` require in `sidebar.luau`, whose only user was the Star banner. Nothing else of the Star banner or the chip is left in `screens/shell/sidebar.luau`.
- Kept: `$zeron.tone.accent.wash` and its family, because `provider_card.luau:154` builds those names.
- `ui/engine_update_fixture.luau` now mounts `rail.Rail()` beside `Watch` and `Notice`. `engine_update.test.luau` proves on the rail's entry:
  - none while current or idle;
  - shown with its label, `#app-rail >> role:button "Restart to update"` and `"Zeron's engine is out of date"`;
  - restart on click;
  - gone once asked;
  - theirs never restarts;
  - `#engine-update` absent for ours and theirs, the rail entry absent for old.
- **Falsified:** with `update.restart()` removed from the rail's click, `stale, this app's and busy` fails at line 61. Restored; it passes.
- **Meaning change:** the short label "Engine out of date" no longer exists. The test reads the rail's label instead.

**6. `shell_in_place`: restored, with a limit.** `bare("#sidebar-drag")` runs again.
- `app:click` only lands at a target's middle (zgx `test_runner.rs:387`, `driver::reach`), and the harness has no point click. So the test sets `shell_sidebar_width` from the measured gap between "…" and `#session-tabs-scroll`, clicks there, then restores 256.
- At a plain width of 420, the middle was covered by `#session-tabs-scroll`, which is why the width is computed.
- **Limit:** like the original, this proves the strip is reachable and takes a press. `reach` also passes on a node that does not listen, so it does not read the gesture. "Moves the window" is proven by `shell_tests::the_title_bar_moves_the_window_across_its_width`, which reads `take_window_gesture` across the strip from x=2. That test passes.

**7. Icons: done.**
- `ui/assets/icons/ui/lucide-circle-help.svg` and `usage-chart.svg`, copied from `crates/ui/assets/icons` under gpui's names.
- Registered through `tools/icon_svgs.py`, which added 2 lines to `ds/icon_svgs.luau`, and through `ds/icon.luau`'s `Name` type.
- `rail.luau` uses `ds.Icon`, and its `svg` helper is gone.
- `the_design_system_s_icons_are_its_assets_inlined` passes.
- Seen on Dev 73: `.maestro/topic/zgx-port/shots/u9b-rail.png` shows the help and chart glyphs drawn.

**8. Pre-rail failures: all upstream's.** All seven named failures fail at `cb5f813bb`, listed above. I fixed none. The worktree `.maestro/worktree/u9b-base` was seeded by cloning `apps/zgx/target/debug`, because `seed-worktree-target.sh` only knows the root `target/`. It has been removed with `git worktree remove --force`.

## What was not run

- The 806 minimum on a real window: `zeron app set` has no `size` on a zgx app, and I did not use System Events.
- `zgx check`: `luau-lsp` is not installed. `zgx lint` on the changed scripts gave 0 errors, 7 `unknown-token` warnings; they name `$zeron.*` tokens declared outside the files linted.
- The Help Star row and the rail's real restart were not clicked on a Dev.
- After the two full runs I trimmed comments in `fit_tests.rs`, `split_tests.rs`, `shell_tests.rs`, `ds/icon.luau`, `engine_update.test.luau` and `shell_in_place.test.luau`. Afterwards I re-ran only `strip moves the window`, `offered, restarted`, `the_places_plugins`, `a_new_chat_s_page_stays_a_card` and `the_design_system_s_icons`, and all pass. I also changed `pointer_cursor.rs`'s comment into `1400. + 46.` and re-ran `cargo test --test pointer_cursor`: 2 passed. The full suites were not repeated.

## Handback

**Status:** DONE

**Claim:** every host and Luau failure the rail caused is gone, except `zeron_v2_is_in_step`, which is left for your bless. The seven failures that were red before the rail are all upstream's and fail at `cb5f813bb` with the same messages. Items 1-8 each have a result.

**Proof:**
- Rust harness layer: `cargo test --no-fail-fast --tests` gave 558 passed, 6 failed, against upstream's 554 passed, 5 failed.
- Luau harness layer: `zgx test ui` gave 864 passed, 2 failed, against upstream's 852 passed, 5 failed.
- Mutation: removing the rail's restart fails the moved test.
- Running app layer: `zeron app tree` and a node snapshot on Zeron Beta Dev 73 (mock), with the rail's entries and glyphs present. `zeron app errors` showed only the `boundary.luau:155` zero-width switch column, which U9 reported as there before the rail.

**Assumptions not verified:**
- `min_size` 806 holds on a real window.
- The upstream `shell_relaunch` and `sidebar_device_new_chat` failures are load flakes; they passed here and I did not re-run them at upstream.
- Upstream's failures have not been diagnosed.

**Residual risks:**
- The full suites predate the comment-only trim above.
- The `#sidebar-drag` click depends on "…" and the tabs staying apart with a gap. If they ever touch, that test fails and needs another point.
- If you later bless v2, its second New chat door and U9's note on the rail hiding over Settings still stand.

**Incidental findings:**
- New changes I did not make, appearing during this run: `crates/mobile/src/layout/tests.rs`, `crates/ui/examples/{browser-annotation,computer,computer-preview,computer-settings,pull-request,right-panel,session-card,subagent-fold,tool-images}-fixture.rs`, `crates/ui/src/shell.rs`. All are under `crates/`. Everything else outside my scope is as the brief listed. `apps/zgx/ui/locales/{en,zh-Hans}.json` carry both the rail's edits and the peer's `didnt_send_why`, so commit those by hunk.
- `SURFACE-CHECKLIST.md` was not touched.
- More dead code the rail left, outside my scope, so not edited: no screen under `ui/screens` or v2's passes a settings button to the sidebar or the account row any more. `providers.luau:333`'s `on_settings` belongs to `provider_card`. That leaves these with no caller in screens, from `rg on_settings`, and worth a cut if you want them gone:
  - `ds/sidebar.luau`: props at `:202-203` and the branch at `:4162` and `:4181-4210`, and the same in v2's copy.
  - `ds/account_row.luau`: `:23-24` and `:32-52`.
- Dev launches now use an isolated `HOME` (`scripts/run-zgx-dev.sh`, the peer's uncommitted edit).

**Left behind:**
- `target/zgx-dev73`: dcg blocks removing folders.
- Logs in `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u9b/`.

Dev 73 and its engine (77700) have stopped. Beta, Dev 66, port 27654 and `.omo/`, `.openidea/`, `skills/` were not touched.

**Rollback:** revert by hunk. Peers have edits in the locale files. New files to delete: `ui/assets/icons/ui/{lucide-circle-help,usage-chart}.svg`, then re-run `tools/icon_svgs.py`.
