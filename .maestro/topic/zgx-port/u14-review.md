# U14 independent correctness review

Reviewer ran read-only on the uncommitted tree. Finding 1 was read while `title_bar.luau` was deleted by the lead patch mistake; restored since.

## 1. [critical] The app's title bar module is deleted but still loaded
`apps/zgx/ui/screens/shell/init.luau:631` (verified by reading)

Evidence: `apps/zgx/ui/screens/shell/title_bar.luau` is ` D` and absent on disk. `shell/init.luau:60` and `:631` still load `@app/screens/shell/title_bar`, and so does `templates/zeron-v2/screens/shell/init.luau:59,511`. `boundary.load` catches the failed require, so the screen shows a fallback or Failed node in its place.

Wrong result: On any launch there is no `#titlebar` and no `#titlebar-actions`. That removes the sidebar toggle, back and forward, the panel toggle and the window controls drawn there, and plugin placements such as the new `git-toggle-totals` have no target. Nothing writes `art.actions_w` (`shell_titlebar_actions_w`, the state the deleted file passed as `actions_width`), so the page.luau:1834 and :1846 clearance stays 0. `src/plugins/templates.rs:181` `.unwrap()` panics, and the new tests that click `#titlebar >> role:button "Panel"` cannot pass. Probably an accidental delete; I did not establish who made it.

## 2. [high] The v2 staleness guard was blessed before the last edits, and the template copies were not changed
`apps/zgx/ui/templates/zeron-v2/.base.json:6` (verified by computation)

Evidence: I reimplemented `live::hash` (SipHash-1-3, zero keys, length prefix). It reproduces the recorded values for `shell/init.luau` (86515117544ee7a6) and `ds/tokens.luau` (73b23cfdce96f7fb). The current `panel/init.luau` hashes to ac9ac7c3a4b6544d against a recorded a75df42c898c716a. The current `shell/page.luau` hashes to 2db7bfd5a848b78b against a recorded f74907100ba0abae. `.base.json` was written at 20:03; both sources were written at 20:40. No file under `templates/zeron-v2/screens` is modified.

Wrong result: `zeron_v2_is_in_step_with_the_default` (`src/plugins/official.rs`) should fail as it stands. This hash comparison is the only part I checked; the test was not run. The v2 `panel/init.luau` copy also has no `keyboard_back` and no close-tab focus restore: `rg` found no `keyboard_back` under `templates/zeron-v2/screens`. A v2 user who closes a tab from the keyboard keeps the old focus behavior. Whether that was a deliberate 'v3 only' decision is unconfirmed.

## 3. [high] Any OSC 133;D from the shell settles the action's status, and the first one wins
`apps/zgx/ui/screens/panel/terminal.luau:198` (code path verified by reading; fish 4 emitting `133;D` is from memory, unconfirmed)

Evidence: `on_command = ended` takes every `CommandFinished` that zgx parses (zgx-terminal `osc.rs:138-143`), not only the one `RunExit` synthesizes. `ended` (:189-193) writes once because of its `run.code == nil` guard. gpui reads only `COMMAND_EXIT_OSC` 7502 and the process exit (`crates/ui/src/terminal/panel.rs:595-603`, `CommandExit`).

Wrong result: Input: a shell with OSC 133 integration, such as an rc file that emits `133;D;$?` at each prompt, a nested tool that prints it, or (from memory) fish 4. Its `133;D;0` for an earlier line locks `runs[id].code = 0`, so the row shows Done while the action is still running. A later real `7502;1` is ignored and a failed action stays Done.

## 4. [high] An unknown exit is reported as Done
`apps/zgx/ui/screens/panel/terminal.luau:192` (verified by reading)

Evidence: `state.runs:set_key(id, { code = code or 0 })`. `on_command` is documented with `exit_code: number?`, and `osc.rs:142-144` gives None for a missing or non-numeric code. `RunExit::feed` (`src/terminal.rs:291-292`) forwards any UTF-8 between the prefix and BEL or ESC, without validating it. gpui requires digits followed by BEL (`panel.rs` `CommandExit::feed`).

Wrong result: `\x1b]7502;\x07`, `\x1b]7502;abc\x07` or a plain `\x1b]133;D\x07` produces `code = nil`, then 0, and the row shows green Done. gpui ignores these and stays Running. Also, `\x1b]7502;1\x1b[0m` is accepted because any ESC ends the scan, where gpui rejects it.

## 5. [high] The bridge's own exit is recorded as the action's result
`apps/zgx/ui/screens/panel/terminal.luau:199` (verified by reading (`on_exit` receiving the bridge's return code is inferred from the bridge being the terminal's command))

Evidence: `t.command` is the bridge, so `on_exit` hears the bridge's process code. `bridge()` in `src/terminal.rs` returns 1 for a socket Close or read error ('Zeron's connection ended') and for a failed send. It returns 0 for a `done` frame, and 0 when its stdin closes. `item["exitCode"]` also defaults to 0.

Wrong result: Input: an engine restart or relay drop mid-run. `on_exit(1)` shows Failed while the action may still be running on the engine. A `done` frame or a missing `exitCode` shows Done with no result known. The guard then keeps that value, so a later reattach cannot correct it.

## 6. [medium] A run that never starts shows Running forever
`apps/zgx/ui/screens/panel/terminal.luau:115` (verified by reading)

Evidence: `state.runs:set_key(id, {})` runs before `home_api.run_action(...)`. `fail` only sets the page's `failed` state and never settles `runs[id]`. `sidecar.luau:795-796` maps `code == nil` to Running.

Wrong result: Input: `RunProjectAction` rejected (offline device, action deleted elsewhere, engine refusal) or `api.command` failing. The tab shows the failure page while the Sidecar row shows blue Running until the tab is closed.

## 7. [medium] Elapsed and 'ago' values read a frozen clock
`apps/zgx/ui/screens/sidecar.luau:435` (verified by reading)

Evidence: `clock` is a named `ui.state` set once at creation. Only `step` updates it, and `step` runs only while `ticking` is non-nil. The first update comes after `next_change(now - at)` (:453), and the effect never sets the clock when it arms. Row values use `data.clock:get() - v.since` (:193), clamped at 0 by `short_elapsed`. gpui computes `Utc::now()` on each render (`summary.rs:709`).

Wrong result: A: the app opens at 10:00 with nothing running, and at 12:00 you open a chat whose side chat was updated at 11:30. The row shows '0s ago' and stays there. B: at 12:00 you open a chat with a shell started at 10:00. The row shows '0s' for up to an hour, because 2h gives a next_change of up to 3600s. C: child rows never tick on their own when nothing is running, and 'Expired' (:610) only updates on recompute.

## 8. [medium] A leftover Expand flag steals focus later
`apps/zgx/ui/screens/sidecar.luau:1474` (verified by reading)

Evidence: `expanding = true` is set on every Expand press, and only the panel's `on_mount` consumes it (:1176, :1457). Expand does not mount the panel if the column stays railed because `full_w <= 640`, or if `panel_built` is still true during the 150ms flip.

Wrong result: Input: a narrow window, press Expand. It stays a rail, as gpui does, but the flag remains set. Then type in the composer and widen the window. The panel mounts and `#sidecar-collapse` takes the keyboard from the composer.

## 9. [medium] The home trim removes actions the Sidecar does not replace
`apps/zgx/ui/screens/panel/home.luau:904` (verified by reading; whether the sidebar offers these for children is unconfirmed)

Evidence: While `sidecar_holds == sid`, the side and subagent parts return {} (:904, :913) and `info` is dropped (:1016). Sidecar rows (`sidecar.luau:188`) have no `menu`, archive corner or part options. `sidecar.luau:503` shows the branch row only when `p.git`, where `info` showed it for any non-empty branch.

Wrong result: From a lone chat, an unopened side chat's session menu (rename, archive, delete per `panel/init.luau:577-578`), its corner archive, the group '+' that starts a side chat in a chosen project or device, and 'Working first' and 'Mark all read' are gone. So is the project row with its path tooltip. A chat with a branch whose project has `gitDetected=false`, or which has no project, loses the branch name and the `zeron.panel.branch` slot. They return only in a split or with the panel expanded. The branch gating matches gpui; the rest is a loss against zgx before this change.

## 10. [medium] The branch shown differs from gpui's source of truth
`apps/zgx/ui/screens/sidecar.luau:504` (verified by reading)

Evidence: gpui uses `source_context.branch`, else `chat.branch`, when there is no live work tree (`summary.rs:579-587`). zgx uses `c.branch`, built from `workTree.branch` or `branch` (`sessions.rs`), although `source_branch` sits on the same row. `workTree.branch` is also used when the work tree is `removed`, while `work_path` is filtered.

Wrong result: Input: `sourceContext.branch = main`, `chat.branch = feature`, comparison base `origin/main`, ahead 3. zgx shows branch 'feature' and 'sha · 3 ahead of main'. gpui shows 'main' and the sha alone. With only `sourceContext.branch` set, zgx shows 'No branch'.

## 11. [low] A late comparison reply overwrites a newer one
`apps/zgx/ui/screens/sidecar.luau:477` (verified by reading)

Evidence: Requests are not serialized and replies are not checked against `asked[id]`. gpui allows one probe per chat (`summary_git_probes`, `summary.rs:417`).

Wrong result: Head moves from A to B while the A request is pending, and the B reply arrives first. The A reply then writes the old ahead/behind for head B. `asked[id]` already equals the new key, so nothing asks again until the head moves.

## 12. [low] The ticker follows the newest item, not the earliest change
`apps/zgx/ui/screens/sidecar.luau:713` (verified by reading)

Evidence: The variable is named `oldest` but `a.at > oldest` keeps the newest. A single phase comes from it, where gpui takes the `min` of each running agent's next change (`summary.rs:731-735`).

Wrong result: Agent A started 3m50s ago and agent B 3m20s ago. Ticks land on B's minute boundary, so A's label turns to '4m' about 30s late.

## 13. [low] Carrying per file can pair one app's value with the other's picture
`apps/zgx/src/carried_settings.rs:94` (verified by reading; the effect on a real picture depends on `ui.persist` writing only on set, which I assumed)

Evidence: `carry_into` never overwrites an existing file, so no explicit value is replaced. It decides file by file, though, and the keys are related.

Wrong result: A beta user with their own picture who left the effect at zgx's default 'dither' has no `shell_wallpaper_effect.json`, so gpui's 'none' is written and their picture changes on update. The frame and inset keys behave the same way. Separately, the carried `wallpaper_image.path` stays in gpui's `new-thread-backgrounds` folder (`crates/ui/src/settings.rs:96`). gpui replacing or removing its picture deletes that file while zgx still has `shell_wallpaper = image`. zgx's own `forget` is safe, because `forget_wallpaper` refuses paths outside its own folder.

## 14. [low] An unterminated report grows without bound
`apps/zgx/src/terminal.rs:287` (verified by reading)

Evidence: With no BEL or ESC after the prefix, all of `buf[from + at..]` is kept as `tail` and rescanned on each chunk. gpui gives up after 10 digits.

Wrong result: A program that prints `\x1b]7502;` and then a long stream with no 0x07 or 0x1b grows the bridge's memory, and scan cost rises quadratically until one of those bytes appears.

## 15. [low] A trail button focused by keyboard is invisible
`apps/zgx/ui/screens/sidecar.luau:377` (verified by reading)

Evidence: Opacity depends only on `hovered`. The code it replaced in home.luau used `hovered or gear_focused`.

Wrong result: Tabbing to Edit action or Stop gives a focused control at opacity 0, including its ring, and Enter still acts on it.

## 16. [low] The width used for the auto rail ignores the inset setting, and fit ignores the column
`apps/zgx/ui/screens/shell/page.luau:1649` (unconfirmed)

Evidence: `full_w` always subtracts `INSET + WINDOW_EDGE`, but the row's padding is 0 with the inset card off. `fit.panel_room` and `content_split` (page.luau:642, :721-725) budget viewport, sidebar and panel with no room for the 40-wide rail, and `split_area` has `min_w = 0`.

Wrong result: With inset off, the rail flips about 9px early compared with the real column. With the panel open and the chat at its floor, the chat likely renders about 40 below `CHAT_PANEL_MIN`. I did not trace the second effect to a final layout.

## 17. [low] Focus restore can land in a panel that is closing
`apps/zgx/ui/screens/panel/init.luau:672` (unconfirmed; `el:focus()` on a closing box was not traced)

Evidence: The `ui.after(0)` focus attempt runs after `set_files(false)` from `close_with_last`. `focus_panel` checks only that the ref and key exist, and does not check that the panel is shown.

Wrong result: With 'close panel with last tab' on, pressing Cmd+W on the last tab could focus the closing box, so the composer fallback never runs and the keyboard is lost.

## Checked, no bug
- Collapse rule: `collapsed || panel shown || column <= 640` matches `summary.rs:264-266`, and a split or no chat gives no column.
- Timers at idle: the only repeating timer is the ticker, armed only while something running has a timestamp. I found no other timer or effect that keeps drawing at idle.
- `sidecar_holds` cleanup: no exit animation is passed to the presence. I expect immediate cleanup but did not confirm it in zgx, and I found no leftover hold after a split or Settings.
- `previous_open` and `beside_all` are global across chats, as gpui's fields are.
- `slot_session = { session }` is enough for the plugin slots: the SDK reads the records by id, and a slot node rebuilds as its provided state changes.
- Sidecar rows that open a lane also open a shut panel (`M.open_lane_tab`).
- Carried settings: file names match the `ui.persist` keys, and enum values match the camelCase serde names.

## Limits
I ran no app, build or test suite, and made no repo edits. The only script was a read-only hash calculation, kept in the scratchpad at /private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/sip.py.
