---
name: zeron-upstream-integration-v0292
description: "v0.2.92 upstream merge (2026-09-26) on branch integrate/v0.2.92 (f601c576 + 2 fixes), NOT merged to main because the gate hit a dirty peer file; RunRequest.mcp is filled from the fork's tool server; base-failure list for this Mac"
metadata:
  node_type: memory
  type: project
  originSessionId: 3729d470-b69a-4882-9927-04d41b3fcdfe
  modified: 2026-09-26T09:54:11.814Z
---

origin/main 68ef78bb (v0.2.92, upstream #498 side chats + Zeron MCP injection, #508 projectless explorer) merged into integrate/v0.2.92 in `.maestro/worktree/integrate-v0292`: merge f601c576, fix 4791a371 (steer_queued_now keeps the mid-turn steering guard when a turn is in flight, else thread messages to a busy non-steering peer dispatch instead of holding), a05775ab (sidebar test flipped per d50). Gate step 1 refused: main checkout had crates/harness/src/acp/subagent.rs dirty (byte-identical to upstream's change); left for Reina.

New trade beyond d49/d50: keep upstream `RunRequest.mcp`, but drive_run overwrites it from the fork's `tool_server_for` (args `mcp --chat <id> --port <p>`); Claude/Codex/ACP session/new keep the fork's tool_server path, OpenCode/Cursor/pi read request.mcp. Upstream's set_ipc_port/zeron_mcp, mcp_config_arg, codex_mcp_overrides, acp_mcp_servers and their tests removed. fork_history_prompt (upstream side-chat bootstrap) requires a Fork seam part because created_by_chat_id also marks agent-opened threads. Both right-pane side-chat systems coexist (fork `Sidechat`, upstream `SideChat`) plus upstream header "+"/fork buttons: an open product question.

Base failures on this Mac at 15e872d9 (same after merge): harness acp all_acp_harnesses_use_project_scoped_session_command_updates, codex approval_no_answer_becomes_decline + approvals_round_trip_as_input_requests; engine lib terminals long_command_survives_delayed_shell_startup; e2e generated_image_is_materialized...; local_first online_runtime_shutdown...; project_action_commands manual_and_setup...; workspace_sync two_engines_share_a_workspace + legacy_workspace_doc_migrates...; m5_repos_diffs_terminals stack overflow; device_routing relay tests and worktree_on_run hang (exclude them or the suite never ends). UI computer handshake risk test flakes under load.

**Why:** the next merge hits the same MCP and side-chat seams; knowing the base failures saves a baseline worktree build.
**How to apply:** reuse the trades above with [[zeron-upstream-integration-v0286]]; /tmp/zeron-tools/fillfields.py adds fork struct fields to upstream literals from cargo's E0063 output.
