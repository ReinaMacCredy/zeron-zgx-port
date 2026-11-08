---
name: zeron-list-threads-links
description: "list_threads newest-first with time|id cursor, parentId/spaceId filters, delegatedByChatId/pendingInput rows; task_status reads other chats' tasks read-only; 7cc99e99 local main 2026-10-09 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: b6a4598c-8a2a-4a22-a1c8-7e1105850a97
  modified: 2026-10-09T04:03:35.008Z
---

2026-10-09: an agent hunting a Grok delegate_task child that was asking permission called `list_threads {status: awaiting_input}`, got `[]` (the child flaps between inputRequested/inputResolved), and the row had no owner link (`createdByChatId` is only for create_thread), so it grepped `~/.zeron/profiles/local/journals`.

Fixed on local main (not pushed): 532a0aa2 (rows carry delegatedByChatId, delegationStatus, pendingInput for awaiting rows; filters parentId incl. "self", spaceId) and 7cc99e99 (sort by updatedAt desc, id tiebreak, cursor `<rfc3339 nanos>|<id>`; task_status on a task another chat delegated calls TASK_STATUS as the owner with acknowledge:false and adds ownerChatId; task_cancel stays owner-only).

**Why:** delegate_task children (`Chat.delegation`) were invisible as children, and id order (random UUIDs) made the default 50-row page arbitrary.

**How to apply:** read-only probes of the live engine are safe with a worktree binary: pipe initialize + tools/call into `target/debug/zeron mcp --chat <id> --port 27654`. Never point create/send at it ([[zeron-thread-tools-lab-and-sweep-gotchas]]). Session status serde is camelCase (`awaitingInput`) in test fixtures, while the tool's status strings are snake_case.
