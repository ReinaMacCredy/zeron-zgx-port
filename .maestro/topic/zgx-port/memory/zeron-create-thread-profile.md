---
name: zeron-create-thread-profile
description: "create_thread no longer copies the creator's profile; optional profile arg; b1a2ace4 local main 2026-10-15 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 7c947ab4-f89e-476b-9788-ebf88ea78c87
  modified: 2026-10-15T05:13:00.794Z
---

create_thread used to clone the caller's whole ChatConfig, so a chat on the Orchestrator profile spawned orchestrators. Fixed at b1a2ace4 on local main (2026-10-15, not pushed).

Both create_thread and delegate_task now go through `derived_config(from, harness, model, reasoning, &ProfileParams)` in crates/engine/src/doc_host_delegation.rs; mcp side shares `run_settings` in crates/mcp/src/lib.rs.

**Why:** the rules are deliberate. profile_id + instructions are dropped unless a profile is named (same as the picker's "No profile"). disabled_tools keep the caller's and union the profile's (no tool escalation). model_options are inherited, replaced only by a same-harness profile. permission_mode only narrows.

**How to apply:** any new tool that opens a chat from another chat should build its config through derived_config + ProfileParams, never `from.config.clone()`.

Pre-existing engine test failures at 068cf431 (not from this change): computer_run a_question_the_agent_withdrew, local_first online_runtime_shutdown, workspace_sync x2; examples/mcp_standalone_smoke does not compile. Related: [[zeron-agent-profiles-design]], [[zeron-delegate-task]].
