---
name: zeron-upstream-integration-v0286
description: "v0.2.86 upstream integration (2026-09-25, e9b34fc9 local main, not pushed): standing trades (fork zeron mcp kept, created_by_chat_id kept, upstream rich composer as base, docked Files column), and the techniques that made a 48-file/230-hunk merge tractable"
metadata:
  node_type: memory
  type: project
  originSessionId: d6182ff9-5a48-461f-ba4c-ca748b44cb0b
  modified: 2026-10-15T10:44:18.375Z
---

Merged origin/main c2230f07 (past v0.2.86) via integrate/v0.2.86-0925 -> 0d0851ad, into main as e9b34fc9; follow-ups landed at cc458bd6 (local main, not pushed). Bundle `.maestro/bundle/upstream-v0286` holds decisions d49-d55, VERIFY and sub-agent reports; w96 DONE: thread tools now 12 (list_projects/harnesses/models, interrupt_thread, respond_to_input which refuses computer consent; create_thread project/cwd/wait; no sandbox option since harnesses read only permission_mode). w97 DONE: rows drag only SidebarSessionDrag; split zones, sections, pinned shelf and composer all accept it (SessionRowDrag deleted).

Standing trades for the next merge: upstream built its own `zeron mcp` (tools.rs/zeron.rs/jsonrpc.rs, `*_chat` tools, parent_chat_id, hides children) 2.5 days after the fork's; the fork's thread-tools server stays and upstream's modules/`docs/mcp.md` are deleted each time, plus `crates/engine/examples/mcp_standalone_smoke.rs` (upstream #706, removed 4b37624b 2026-10-15 after b0c206e2 let it in and broke `--all-targets`; keep the deletion on modify/delete conflicts). `created_by_chat_id` replaces `parent_chat_id`. Upstream composer is the base (`$`/`/` via its completion; thread mention rides FileMentionLink with prefix '#'). Picker's upstream `harness_locked` stays removed (breaks provider switch). OpenCode keeps fork Ask/Auto/Full over upstream #533 always-once. Agent-accounts usage cache and Claude model discovery are upstream's. 

Techniques: `git merge-tree --write-tree --name-only` sizes it first; rebuild a file from one side's stage (`git show :2:`/`:3:`) and hand-port the other side's small diff (claude/mod.rs, shortcuts.rs, preview.rs) instead of hunk-by-hunk; regenerate markers with `git merge-file -p` from the three stages (dcg blocks checkout -- path); `cargo check --tests --keep-going` or fail-fast hides whole test binaries; struct fields added on both sides (SessionMessageEntry, RunRequest, SlashCommand.kind) need a field-adder pass over upstream's new tests; upstream `action_button` now sets hover, so any extra `.hover()` panics at render ("hover style already set"), only caught by UI tests/visual boot; `ZERON_OPEN_ROUTE=settings/<section>` in the Dev plist boots each settings page for a no-input liveness check. Sub-agents cannot write report files; relay their text. Helpers lived in /tmp/zeron-tools (hunks.py, addfield.py), may be gone.

**Why:** the next upstream release hits the same files (composer, shell, pickers, transcript, harness discovery) and the same forks.
**How to apply:** reuse the d49-d55 rulings unless Reina reopens them; see [[zeron-upstream-integration-v0279]] for the older drag/pin trade and base-failure list.
