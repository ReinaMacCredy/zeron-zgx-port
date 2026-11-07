---
name: zeron-upstream-integration-v0299
description: "v0.2.99 upstream merge landed on local main 2026-09-30 by fast-forward to df9cf1b8 (not pushed); five semantic trades (reaper cap, outside reads, wizard drafts, Pi, parent_chat_id)"
metadata:
  node_type: memory
  type: project
  originSessionId: 2994bbd4-341a-4f11-ba32-d1f01891a729
  modified: 2026-09-30T09:05:20.550Z
---

Worktree `.maestro/worktree/integrate-v0299` cut from main 1a80c405, merged origin/main ed3b1aae (v0.2.99, 24 commits) as 767ef8c9, fix df9cf1b8, fast-forwarded onto local main. Not pushed.

Trades made in the resolution:
1. Idle reaper: fork `live_subagents` + `background_busy` kept, but upstream #637's bound adopted: with live subagents the window is `subagent_silence` (8x ZERON_SESSION_IDLE_MS, 4h) from the last subagent event, not forever.
2. workspace_files: upstream `resolve_absolute_read` (absolute inside the root stays editable, outside is read-only with EMPTY checkoutId) behind the fork's `resolve_read_target` fallback for chats outside any checkout. Fork `HostFile` removed. Upstream `resolve_workspace_file_link` now returns `Some{outside:true}` for outside absolute paths, so fork callers that relied on `None` must `.filter(|l| !l.outside)` (open_tool_file does).
3. composer: upstream's question-wizard draft preservation ported onto `draft_store`; `sync_draft` returns early while the wizard owns the input.
4. Pi is native RPC now (`crates/harness/src/pi/`). It reads `request.mcp` (drive_run fills it from the fork tool server); destructure RunControls with `..` or the engine `menus_frames` guard counts Pi as a tool-server forwarder. `source == "skill"` -> SlashCommandKind::Skill is unverified against a real pi.
5. Upstream `parent_chat_id` maps to fork `created_by_chat_id` (palette filter, file-link roots).

Chat background keeps its own `FadeIn`; the new-thread hero uses upstream's crossfade `Readiness`. docs/mcp.md stays deleted.

Base failures unchanged on this Mac: acp all_acp_harnesses_use_project_scoped..., codex approval x2, engine terminals long_command_survives....

**How to apply:** next integration starts from main; reuse the trades above and [[zeron-upstream-integration-v0292]] for the MCP seam. Branches/worktrees integrate/v0.2.92..v0.2.98 still exist untouched.
