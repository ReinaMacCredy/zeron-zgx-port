---
name: zeron-upstream-integration-v02107
description: v0.2.107 merged into local main 42fbe809 2026-10-09 not pushed; upstream adapter hardening replaced fork live_reasoning with SteerMessage.config + reconfigures_in_place
metadata:
  node_type: memory
  type: project
  originSessionId: 5aa90bf6-41cb-4d72-860f-6077ba16ee3f
  modified: 2026-10-09T05:27:41.827Z
---

origin/main 1074bc54 (v0.2.107+3) merged in `integrate/v0.2.107` as 992552c3, then `git merge` into main (main had moved to 4e0868bc) as 42fbe809 on 2026-10-09. Not pushed. Worktree + branch removed. 52 conflicted files, ~200 hunks, resolved by three parallel Opus sub-agents (harness / engine+doc+sync / ui) against a fixed DECISIONS.md.

Seams now:
1. `SteerMessage { attachments, config: Option<Box<RunRequest>> }`; fork `reasoning` field and `Harness::live_reasoning` deleted. Engine routes via upstream `same_runtime` / `reconfigures_in_place`, and additionally requires equal permission_mode + computer_control for every harness (`same_launch`). Routing runs before branch/resume injection.
2. `RunControls` = fork `tool_server` + `stop_tasks` (per-task stop) + upstream `turn: TurnControl`.
3. Claude `launch_args` carries the fork's permission-mode mapping (incl. auto) and `--replay-user-messages`; env vars and resume/fork/branch flags stay in build_command. `effort_request_line` removed. Skill rewrite + ultrathink apply to steers.
4. Idle reaper: fork 4h cap + background-shell guard + upstream background-work deferral, all kept.
5. ui: upstream `ToolFileOpener` gates the file badge, click goes to fork's Diff/Files target; fork 1s shell ticker replaced by upstream deadline redraws (side-chat 24h expiry in `clock_deadlines`); upstream `answer_cap` dropped for fork `wizard_input_height`.
6. `crates/mcp/src/tools.rs` stays deleted; zeron-mcp not an engine dep (engine example `mcp_standalone_smoke` is base-red for that reason).

Known overlaps left: Claude background work reported both via fork event and TurnControl; workspace_host has fork edge-None fold_pending and upstream set_local_only; sidebar may show both fork bg ring and upstream subagent pill.

Checks: workspace `cargo check --all-targets` clean; on main ui lib 2521 ok, touched crates build. Flaky under load ~230: client auth refresh_is_single_flight, engine fs_watch x3, e2e interrupt_stamps_streaming_entry_aborted, runtime_survival a_steer_sent_before_stop. Disk hit 564 MiB free mid-run (worktree targets ~170G each, APFS clones).

**How to apply:** next integration starts from main and reuses these seams; reports were in .maestro/topic/integrate-v0107/.
