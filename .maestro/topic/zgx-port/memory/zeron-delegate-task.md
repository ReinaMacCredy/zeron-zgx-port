---
name: zeron-delegate-task
description: "T3-style delegate_task (owned cross-harness child chats) merged to local main 5c11a712 2026-10-03, not pushed; d67-d70; how it binds chips, settles children and wakes owners; lab recipe; open gaps"
metadata:
  node_type: memory
  type: project
  originSessionId: 833df76a-38e7-4d97-adb1-1f9be5f91c4e
  modified: 2026-10-03T14:48:18.810Z
---

Built 2026-10-03 (w140, bundle delegate-task, decisions d67-d70) as a clone of T3 Code PR #2829's `delegate_task`, merged to local main as 5c11a712 (not pushed).

- Child = real chat with `Chat.delegation` (registry field `delegation`, owner in `delegatedByChatId`); `createdByChatId` stays d29 grouping-only. Hidden via `AppState::visible_chats` + palette/tab/sound predicates; opened by `open_child_chat_tab` (writable right pane, owner line above composer).
- Tool outputs never reach the doc, so the chip is bound engine-side: `SessionsEngine::bind_delegate(owner, task, child)` and the run loop stamps `subagent_ref` on the `delegate_task` part whose input `task` text matches, when its ToolCall/ToolResult folds.
- A session reads Idle BEFORE a fresh turn starts: never end a child on status alone. `child_outcome` needs an assistant reply after the latest user entry (`reply_status`). The startup sweep must only judge children older than boot (`booted_at`), or it kills brand-new children.
- Wake = QueuedMessage with `delegated_tasks`, at the steer slot; `dispatch_queued` marks Delivered and writes the entry with `from_chat_id = first child`; UI parses ids from the text (`wake_task_ids`).
- Lab: `/tmp/zeron-delegate-lab/lab.sh` (headless engine port 27793 + rpc_probe seed + real claude/codex). A Dev bundle attaches to an existing engine by `ZERON_DEV_IPC_PORT` (UI probes the port before embedding one). Claude spills >~25k-token MCP results to a file: keep capabilities output small (model ids only).
- GPUI divs without `.role(Button).aria_label(..)` have no AX ref and background clicks on them may not land; add roles to make Dev-bundle proofs clickable.
- F3 FIXED b11da3cd local main 2026-10-03 (not pushed): `SessionsEngine.reviving` holds chats recover_stale re-dispatches until the run starts or fails (then `sessions_tx.send_modify` nudges the watcher); the sweep skips them; boot sweep is `settle_delegations_after_boot()` called in lib.rs AFTER recover_stale. Crash test recipe: phase A in its own tokio Runtime with a stalling harness, `flush_all` + `workspace.flush()`, `shutdown_background()`, drop core, reassemble on the same dir (thread_tools `a_child_revived_after_a_crash...`).
- Open gaps: chip elapsed is render-time; held wake rows show raw text in the queue panel; Codex/ACP guidance delivery unproven live.

**Why:** the binding and Idle-before-start traps each cost a debug cycle.
**How to apply:** extend delegation from these seams; fix F3 before trusting restart recovery. See [[zeron-thread-tools-lab-and-sweep-gotchas]], [[zeron-fork-fmt-and-test-gotchas]].
