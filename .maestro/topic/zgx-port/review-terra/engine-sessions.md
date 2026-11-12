# engine-sessions review

| id | severity | file:line | claim |
| --- | --- | --- | --- |
| S1 | medium | crates/engine/src/sessions.rs:10158 | Parking into a background wait skips the fork's computer-turn cleanup. |
| S2 | medium | crates/engine/src/sessions.rs:8821 | A wait ending without a wake can leave a live subagent displayed as idle. |

## S1: Waiting skips computer-turn cleanup

When a computer-enabled turn finishes while it waits on background work, the new wait branch continues at line 10158 before the ordinary parked-turn path calls `inner.computer_turn_ended(&chat_id, run_computer.end_turn())` at line 10175. The first parent calls that cleanup when parking; the merge's wait branch bypasses it. The run's turn mark and computer runtime's turn-ended notification therefore persist after the turn ended, including for a wait that later expires without a wake. Move the cleanup before the wait branch's `continue`, preserving the normal path's one-time cleanup.

## S2: Wait exit loses the subagent hold

A turn has a live tagged subagent and waits on a background process; the process ends or the person selects Stop waiting, but the subagent is still running and sends no further event during the grace period. The grace branch clears waiting and publishes Idle with `held_by_subagents = false` even though `live_subagents` remains nonempty. The fork normally publishes `parked_status(&live_subagents)` and the hold when parking, and its tagged-event refresh is suppressed while the wait exists. Consequently the chat reads finished until another tagged event arrives, even though the subagent still runs. Restore the parked status and hold from `live_subagents` when the wait exits, including the analogous parked Done path at lines 9534-9542.

## Coverage

Read the brief, previous partial reviews, relevant merge report and decisions, and the combined diff in 400-line pages through its end. Compared the wait and subagent-hold paths and turn cleanup with both merge parents; did not independently trace every large fork-only hunk through all its callers. No tests, builds or app were run.

Last combined diff line reached: 2182
