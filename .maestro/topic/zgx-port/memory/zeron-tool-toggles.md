---
name: zeron-tool-toggles
description: "Settings > Tools per-tool/per-group switches for zeron mcp tools, merged local main 7c940df7 2026-10-07 not pushed; where state lives, enforcement points, proof recipe"
metadata:
  node_type: memory
  type: project
  originSessionId: af266441-a5b8-49ea-9eec-c9653bf14ae1
  modified: 2026-10-07T06:06:29.484Z
---

Settings > Tools (w179) merged to local main at 7c940df7 on 2026-10-07, not pushed.

- State: `ToolSettings {disabledTools, disabledGroups}` in `harness-prefs.json` (registry), RPC `GetToolSettings`/`SetToolSettings` reply `{settings, disabled}`; `disabled` is computed by `zeron_proto::tools::ToolSettings::disabled(also_off)` (group off, tool off, `needs` dependents). Device hub agent access off folds Devices into `also_off` engine-side. Computer and Devices group switches are `computerControlEnabled` and Device hub `agentAccessEnabled`, never `disabledGroups`.
- Enforcement in `zeron mcp`: filter in `tools()`, refuse non-computer calls in `respond()`, computer calls inside `computer_action` AFTER the request id is registered (checking before it lost cancel notifications; test `a_cancel_notification_reaches_the_engine_while_the_call_is_outstanding` caught it).
- Guidance: `tool_server_for` drops a group's prompt block when `group_live` is false; guidance becomes `None` when no block remains.
- A new zeron mcp tool must be added to `TOOL_GROUPS` in proto/src/tools.rs; test `settings_groups_cover_the_catalog` fails otherwise.
- Proof recipe: Dev bundle with `ZERON_OPEN_ROUTE=settings/tools`, seed with `rpc_probe ... SetToolSettings`, relaunch (page loads once per visit), drive with zeron `computer_click` by window id; end-to-end check: pipe JSON-RPC into `target/debug/zeron mcp --chat x --port <dev port>`.
- `device_panel::stream_view` pinch/3d tests are wall-clock flaky (same binary passed 1 of 3 isolated runs).
