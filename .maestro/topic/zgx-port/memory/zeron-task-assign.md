---
name: zeron-task-assign
description: "zeron mcp `tasks` tool + task card @ assign (option A), MERGED local main 60f3d7f8 2026-10-18 not pushed (zeron-ui 2777 green); worktree reused for feat/task-center"
metadata:
  node_type: memory
  type: project
  originSessionId: 5eeb5828-6053-4116-b73c-1e18ceb608d9
  modified: 2026-10-18T14:50:28.847Z
---

Reina asked (2026-10-18, Vietnamese) for agents to create tasks and for a task to be assignable to a thread via @. She picked mockup A (a separate "or assign to a thread" row under Hand it to an agent) and "both" for send vs link (a Send the task / Link only toggle).

- Engine: `MutateParams::AssignTask {taskId, chatId, send, fromChatId}` in rpc/tasks.rs links `chat_id`, inherits the chat's space when the task has none, reopens a done task, refuses a chat on another device and a self-send. Send goes through `DocHost::queue_thread_message`, whose sender is now `Option<&str>` (None = the person; steers a running turn).
- MCP: `tasks` tool (list/create/update/assign/unassign/delete) in the Workspace tool group; create defaults to the caller's project (`projectId: ""` = none); assign defaults `send` to true except for the caller itself, and spends the send budget. Adding a json! schema entry hit the macro recursion limit, so lib.rs now carries `#![recursion_limit = "256"]`.
- UI: reuses composer `thread_matches` (made pub(crate)); Unassign is a text action and the linked block names the thread.
- Icon gotcha (fixed 8046a1f2 on the same branch): gpui `Svg::paint` draws only when the svg's OWN `text.color` is set; a parent's `text_color` never reaches it, so `icon(X).size(..)` with no `.text_color` is invisible. Ten sites had it (task card close, pasted_text, usage, queue, ask_pill, composer/background x2, browser/view, shell.rs). That commit also touches shell.rs, which a peer had dirty on main.
- Proof: Dev 91 (worktree target/macos-dev91, port 49891, mock harness), rpc_probe seeding, JSON-RPC driver + transcript + shots in main checkout `.maestro/topic/task-assign/`. The native `computer` driver's `setValue` reaches the gpui text field in a Dev bundle (typeText did not).
- Residual: link lands before the send, so a failed send leaves the task linked but unmessaged; one thread per task, reassigning moves it.

**Why:** the gate first refused (peer composer.rs/shell.rs), then passed once the peer committed; merged as 60f3d7f8.

**How to apply:** the follow-up Tasks center (orchestrated tasks) builds on branch feat/task-center in the same worktree. Related: [[zeron-synara-shell]], [[zeron-thread-mention]], [[zeron-tool-toggles]], [[zeron-in-app-docs]].
