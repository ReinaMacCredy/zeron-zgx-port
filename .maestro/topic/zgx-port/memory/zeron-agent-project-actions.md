---
name: zeron-agent-project-actions
description: "zeron mcp project_actions tool (list/upsert/delete, caller's project only) at afa005ef local main 2026-10-06, not pushed; real-engine proof recipe and registry race"
metadata:
  node_type: memory
  type: project
  originSessionId: 1768927e-aca9-4a3e-b8c6-33469e2f3612
  modified: 2026-10-06T14:49:05.051Z
---

`project_actions` in crates/mcp/src/lib.rs lets an agent save the project Actions (Add action dialog), including the `runOnWorktreeCreate` setup Action. Fast-forwarded to local main afa005ef 2026-10-06, not pushed.

**Why:** Reina wanted agents to set up worktree bootstrap themselves instead of running setup by hand.

**How to apply:**
- Scoped to the calling chat's own space on purpose: UpsertProjectAction has no chat/space ownership check, so a free `project` arg would let one project's agent write setup commands into another.
- Setup fires only when Zeron creates the worktree (CreateWorktree RPC or a Run carrying WorktreeSpec), never on a shell `git worktree add`.
- The UI Actions menu refreshes on open, so an agent's save shows on the next open.
- Real-engine proof: copy crates/engine/tests/worktree_on_run.rs, add `zeron-mcp.workspace = true` to engine dev-deps temporarily, drive `ThreadTools::new(memory_client(core.rpc_service()), chat)`; restore Cargo.toml AND Cargo.lock after. A chat created right before the tool call can miss the WATCH_CHATS snapshot ("not in the registry"), so retry until list succeeds. See [[zeron-thread-tools-lab-and-sweep-gotchas]].
