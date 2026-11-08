---
name: zeron-session-status-and-subagent-sinks
description: "In zeron-fork the sidebar dot is derived purely from engine Session.status; a parked (post-Done) persistent session now holds Working while any subagent sink is live (feat/subagent-working, 2026-09-18); e2e.rs has a module-level ControlledHarness for hand-fed event ordering tests"
metadata: 
  node_type: memory
  type: project
  originSessionId: a51761ea-8b56-4642-9fc8-e8c4dfd8a872
  modified: 2026-09-23T06:44:29.770Z
---

Learned 2026-09-18 on `feat/subagent-working` (sidebar showed a session idle while a
background sub-agent was still running).

- The sidebar/tab dot has no UI-side logic to change: `zeron_proto::view::effective_indicator`
  maps `Session.status` straight to the dot, so status bugs are fixed in
  `crates/engine/src/sessions.rs::drive_run`, never in `crates/ui`.
- `drive_run` parks a completed turn (`idle_since = Some`, status Idle) at two sites: the
  quiesce watchdog and the Done branch. Subagent traffic (`AgentEvent::Subagent`) is routed
  BEFORE the parked gate into per-subagent sinks (`subagents` map). The fix: `parked_status()`
  returns Working while that map is non-empty, and the routing branch re-evaluates it after
  every tagged event while parked. A tagged `ContextUsage` never mints a sink (the fold
  ignores it; `context_usage_settles_after_done_without_reopening_the_turn` guards this).
- SUPERSEDED 2026-09-23 (201358ff, local main, not pushed): the idle reaper counted from
  the parent Done and killed the child with its background subagents at exactly +30:00
  (Claude logs them as "[Request interrupted by user]"). Now a `live_subagents` set (not
  the sink map) drives parked_status, held_by_subagents and the reaper guard; the clock
  restarts at the last settle; a run ending with live sinks writes a "Stopped:" error part.
  A subagent whose tagged Done never arrives now holds the child indefinitely; a tagged
  UserMessage alone (the seeded spawn prompt, also sent for refused spawns) does not
  count as live (9fdabbbf).
- Tool diffs: "+0 −0" plus "Couldn't load full diff" on big files = the 64 KB
  DIFF_TEXT_CAP cut both sides to the same prefix; the "full diff" is served from the
  host run journal (`journaled_tool_diff`, R2 sidecars parked since 2026-08-10), and an
  empty-hunk diff makes `tool_detail` None, which the UI labels as a load failure.
  Fixed at e02046fb by `capped_diff` windowing + `ToolDiff.line_offset`; chips recorded
  before that stay +0 −0. Wire check
  on CLI 2.1.280: foreground spawns also get `task_notification`, so both kinds settle.
  Time-based tests: engine dev-dep has tokio `test-util`, use `start_paused` and
  `tx.is_closed()` on the ControlledHarness sender as the "reaped" probe.
- Follow-up 2026-09-20 (`feat/parked-send`): that subagent-held Working made the composer
  queue every prompt and the drain hold it until the last subagent finished.
  `Session.held_by_subagents` (proto, serde default; mirrored in both `upsert_session`s
  and `RawSession`) is set at the three park sites via the extra
  `set_status_with_completion` arg and cleared by any other status write. Engine
  `is_active`/`turn_in_flight` exclude it (`any_active` does not: the updater must not
  restart under running subagents); the UI reads it through `AppState::turn_in_flight`,
  which `Composer::run_live` uses for the Send/Queue button. Consequence: Stop/Interrupt
  on a held session no-ops (same as before the dot change). A remote/older client without
  the field still queues.
- Full-suite gotcha: `TMPDIR` must be the real `/private/var/folders/<x>/T` path; a wrong
  `TMPDIR` makes every engine test binary fail at link ("clang: unable to make temporary
  file"), which looks like a flaky linker.
- Test scaffolding: `crates/engine/tests/e2e.rs` now has a module-level `ControlledHarness`
  (unbounded mpsc the test feeds by hand). Use it, not `ScriptedHarness`, whenever the
  assertion sits BETWEEN two events; `ScriptedHarness` step delays make that racy.
  Pattern: `live_subagent_holds_a_parked_session_working`.

**Why:** the first instinct is to patch the sidebar; the status is engine-owned and mirrored
to every device through the workspace doc, so a UI patch would only fix one screen.

**How to apply:** for any "dot shows X but should show Y" report, read `set_status*` call
sites in `drive_run` first, write the ordering test with `ControlledHarness`, and prove it
fails on the base `sessions.rs` (`git show HEAD:path > path`, run, `git apply` the diff back).
See [[zeron-fork-fmt-and-test-gotchas]] and [[zeron-fork-worktree-and-dev-bundle]].
