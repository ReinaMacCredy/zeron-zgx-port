---
name: zeron-slp-profiles
description: "SLP Supervisor/Lead/Peer saved as Zeron agent profiles (slp-supervisor, slp-lead, slp-peer) 2026-10-10 from vhlam.com's SLP article; parentThreadId in orchestrator_capabilities is the CALLER's own thread, not its owner"
metadata:
  node_type: memory
  type: project
  originSessionId: b82bff4b-d7ce-4ce8-a268-bc0d5cd9b89a
  modified: 2026-10-10T03:52:24.252Z
---

2026-10-10: Reina asked for an "optimal SLP profile" based on https://vhlam.com/article/agent-orchestration-multi-agent-slp. Saved three Zeron agent profiles through `agent_profiles upsert` (byAgent until she saves them in Settings): `slp-supervisor` (Opus 5.5 high, full), `slp-lead` (Opus 5.5 high, full), `slp-peer` (Opus 5.5 high, auto, delegate_task/create_thread/interrupt_thread/set_thread_archived off). Zeron-native, not the maestro Herdr-pane pack in `~/maestro/SLP.md`.

Channels used: Peer objection = `ask_user` (wakes the owning Lead, which answers with `respond_to_input`); rulings to other Peers = `send_message_to_thread` on their childThreadId; Supervisor -> Lead -> Peer fits `maxDepth: 2` (engine check `depth > max_depth` in doc_host_delegation.rs).

Gotcha found by a smoke-test child: `orchestrator_capabilities.parentThreadId` is the calling chat's own id (the parent of children it would spawn). A child cannot learn its owner from it, so each seat writes its own thread id into the brief it hands down ("Lead thread: <id>", "Supervisor thread: <id>").

**Why:** the first draft told Peers to message "parentThreadId", which would have pointed them at themselves.
**How to apply:** any profile or prompt that needs a child to reach its owner must pass the owner id in the task text. See [[zeron-agent-profiles-design]], [[zeron-delegate-task]], [[zeron-child-input-wake]].
