# Suite fix report (main 8e148586b)

Branch `suite-fix` in `/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/suite-fix`, two commits on top of main 8e148586b, NOT merged:
- `cf25ff20c` fixes the lane H test breakage.
- `9db11e4c1` fixes the lane C test breakage.

Scratchpad: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad` (called `$S` below).

## How the failures were bisected

- I ran the failing host tests with `$S/sf-host.sh` at 7 of the 11 first-parent commits:
  - 90108eaa6 (base)
  - d0a59c922 (B)
  - b82ce4a51 (C)
  - 38caf3c48 (G)
  - 759221a2e (A)
  - 7ef487a1c (H)
  - 8e148586b (P)
- Each run gc'd the target, built `zeron-zgx` with `CARGO_TARGET_DIR=apps/zgx/target` and had the ZERON_* env unset.
- The adjacent pass/fail pairs make the attributions conclusive: d0a59c922 passes and b82ce4a51 fails (lane C), and 759221a2e passes and 7ef487a1c fails (lane H).
- I ran the UI pair at all 11 commits.
- Logs: `$S/sf-host-<commit>.log`, `$S/sf-bisect1.log`, `$S/sf-full-host.log`, `$S/sf-full-ui.log`.

| Commit | Result for the 9 host failures |
|---|---|
| 90108eaa6 (base) | fit fails, the rest pass |
| d0a59c922 (lane B) | shortcut tests pass |
| b82ce4a51 (lane C) | `shortcut next_previous` and `any_focus` fail |
| 759221a2e (lane A) | fit and the 2 shortcut tests fail |
| 7ef487a1c (lane H) | the above, plus `command_digits`, `hit_sweep`, `waiting_toast` x3 |

## UI failures

### settings_archived.test.luau:256 and tasks_page.test.luau:295 ("1000" vs "1,000")
- **Cause:** the test runner, not code or a merge. The CLI used for the full run, `$S/zgx-cli-lane-a5`, was installed without cargo features. Without `i18n` there is no locale catalog in the VM. `ui/ds/locale.luau` `M.s` then falls back to `english_of`, which formats `{n}` and `#` with `tostring`, so there is no digit grouping.
- **Controlled check:** I built `$S/zgx-cli-sf/bin/zgx` from zgx `eac1fcf2a` (the rev main pins) with `--features i18n,inspect`.
  - The `thousand` tests pass 3/3 with it.
  - The full UI suite on suite-fix with it gives **1576 passed, 0 failed**.
- **Same split across every CLI in `$S`:**
  - Pass: every CLI whose `.crates2.json` has `i18n,inspect` (710, F, G, d4, kf, qc, up, theme-i18n, sf).
  - Fail: every CLI with no features (lane-a5, H, V, theme-rel, plain zgx-cli).
- **Merges:** with the lane-a5 CLI both tests fail at every merge commit, base included.
- **Fix:** none in code. Run UI suites with an i18n CLI such as `$S/zgx-cli-sf/bin/zgx`.

## Host failures

### shortcut_tests::the_next_previous_and_archive_shortcuts and ::the_shortcuts_reach_their_commands_from_any_focus
- **Merge:** lane C (b82ce4a51), commit 8ef3dd0b2.
- **Cause:** an intended behaviour change. Per lane-c-report item 9b (gpui parity), Ctrl+Tab with nothing held now runs the switcher. It lands at once on its next card, most recent first, instead of the next chat in sidebar order. Lane C updated the Luau twins (`session_switcher`, `session_tabs`) but not these host tests.
- **Cascade:** the any_focus test's `cmd+r` and `cmd+[` "did nothing" lines came from the ⌃⇧Tab step leaving the route off the session. They are gone after the fix.
- **Fix (`9db11e4c1`):** the tests follow the switcher's order.
  - From a new chat, ⌃Tab opens a1.
  - From a3, ⌃Tab goes to a1 and back to a3.
  - ⌃⇧Tab goes to b2. b2 is last because unvisited chats follow the recent ones in sidebar order (`M.order`), not because it was used longest ago.
  - The any_focus loop does ⌃Tab away and back, then ⌃⇧Tab away and ⌃Tab back.
  - The archive half of the test is unchanged.
  - With the old sidebar walk, ⌃Tab from a3 would land on b1, so the test still tells the two behaviours apart.
- **Dependency:** lane C's report keeps a question open with the Lead about 9b. If 8ef3dd0b2 is reverted, revert `9db11e4c1` with it.

### shortcut_tests::command_digits_jump_to_the_sidebars_sessions_in_order (10 vs 5)
- **Merge:** lane H (7ef487a1c).
- **Cause:** the new Home panel (intended) lists the same session titles as buttons. The test scanned the whole `app.tree()` for those titles, so each was counted twice.
- **Fix (`cf25ff20c`):** the rows are read from `#shell-sidebar >> role:button "<title>"` and their bounds.

### waiting_toast_tests x3
- **Merge:** lane H (7ef487a1c).
- **Cause:** `app.tree()` stops at 200 lines, and the Home panel's nodes push the toast cards past that limit. Lane H flagged this risk and fixed the Luau twin.
- **Fix (`cf25ff20c`):** `count`, `review_count` and `button_in_card` read `split_tests::full_tree` (no line limit). This also makes the `count(...) == 0` assertions truthful: before, a truncated tree could pass them.

### hit_sweep_tests::the_sweep_names_a_layer_that_takes_the_pointer
- **Merge:** lane H (7ef487a1c).
- **Cause:** the same 200-line limit. The cover still caught 40 of 41 controls, which the test allows. But `name()` looks ids up in `app.tree()`, and `#hit-cover` was past line 200. So every entry printed as a bare `@1242`, and the `contains("#hit-cover")` check failed. No control is actually unreachable.
- **Fix (`cf25ff20c`):** `sweep` names nodes from `full_tree`.
- **Shared helper:** `split_tests::full_tree` is now `pub(crate)`, and `palette_focus_tests::is_open` uses it instead of its own copy.
- **Not audited:** other host tests that read `app.tree()` whole still pass, but I did not check them for the same truncation risk.

### fit_tests::a_window_resize_moves_everything_one_way
- **Pre-existing.** The same 8 "the file's … moved from the window's right" lines appear at base 90108eaa6 (`$S/sf-host-90108eaa6.log`) and in a Nov 9 log (`$S/host-tests.log`). An `rg -c` gives 8 in each.
- **What the output shows:** the file's "…" button drifts from 12 to -2 points off the window's right edge as the window narrows, then snaps back to 12. That looks like a layout drift in the file pane, not a stale expectation.
- **Not fixed:** it is not caused by a merge, and I did not investigate the layout cause.

### panel_rest_tests::the_panel_at_rest_with_a_terminal_and_a_file_open_runs_no_script (188 vs 187)
- **Pre-existing and intermittent, seen only in full-suite runs.**
- **Before the batch:** the identical 188 vs 187 failure is in `$S/host-tests.log` and `$S/lead-host-full.log` (both Nov 9, before base 90108eaa6, committed Nov 13 03:46).
- **Recent runs:** it failed in today's full run on main and in the full run on suite-fix.
- **Narrow runs:** it passed alone 10/10 on suite-fix, and in the narrow runs at main, 38caf3c48 and suite-fix.
- **Not fixed:** it is not caused by a merge, and I did not dig into why the extra call appears under a full run.

## Verification on suite-fix (9db11e4c1)
- Host, the modules around the changes (`shortcut_tests`, `waiting_toast_tests`, `hit_sweep_tests`, `palette_focus_tests`, `split_tests`, `panel_rest_tests`): 53 passed, 0 failed, 4 ignored.
- After the comment trim, `shortcut_tests` again: 12 passed.
- Host, full `cargo test --bin zeron-zgx` (on cf25ff20c plus the pre-trim lane C commit): 760 passed, 2 failed. The two are `fit_tests` and `panel_rest`, both pre-existing.
- UI, full suite with `$S/zgx-cli-sf/bin/zgx`: 1576 passed, 0 failed.
- Only Rust test files changed, so no v2 template copy and no bless were needed.
- No rustfmt was run.

## Notes
- The `zgx-cli-sf` install put release artifacts in `/Users/reinamaccredy/Code/zgx/.maestro/worktree/lane-a/target`.
- Disk is 28 GB free.
- The worktree and branch `suite-fix` are kept for the Lead to merge.

## Summary
- Of the 9 host failures, 7 are fixed on `suite-fix`:
  - 5 from lane H: the `app.tree()` 200-line limit and the Home panel's duplicate titles, fixed in `cf25ff20c`.
  - 2 from lane C: the intended Ctrl+Tab switcher change, fixed in `9db11e4c1`.
- 2 host failures predate the batch and are left: `fit_tests` (fails every run) and `panel_rest` (full-suite-only flake).
- The 2 UI failures came from a CLI built without `i18n`. With an i18n CLI the UI suite is 1576/0.
- The branch is not merged.
