---
name: zeron-thread-mention
description: "Thread mentions in the composer (zeron-thread: scheme, @ picker Threads section, drop on the composer pill) merged to local main aec65a95 on 2026-09-22, not pushed; what the design locked and what is still unverified"
metadata:
  node_type: memory
  type: project
  originSessionId: 3ac9a6be-2ee9-4247-9d0f-29977ac93bcb
  modified: 2026-09-25T06:46:54.735Z
---

Merged to local main `aec65a95` (feature commit `9a07fe83`) on 2026-09-22, NOT pushed.
Worktree `.maestro/worktree/thread-mention` + branch `feat/thread-mention` still exist.

Locked with Reina:
- Payload = link only: `[title](zeron-thread:<chat_id>)` goes to the harness raw; the
  agent is expected to call the zeron MCP `read_thread`. Label frozen at insert time.
- Rendering (Synara-style "plain" token, composer AND sent echo): no wash, brand mark
  painted over a 5-NBSP slot (`THREAD_ICON_SLOT`), title in `theme.accent` at MEDIUM
  weight. Reina rejected both the `@title` mono chip and the tinted pill on the echo.
- Drop target is the composer pill itself (`composer-surface` on_drop + accent ring via
  typed `drag_over`); the split overlay's halves stop above the pill (spacer from
  `surface_bounds().top()`), not a separate band. Self-drop -> failure banner.
- Threads section above Files in the `@` popup, local filter, same device only.
- 2026-09-25 (merge e1ca470c, not pushed): thread rows carry the sidebar status badge
  (spinner/Working, check/Done, dot Input/Failed, subagent ring), read at render from
  `display_status_for`; send-queue overrides (Queued/Expired) deliberately left sidebar-only.
  Input-free proof: mock Dev bundle, seed chats via rpc_probe, relaunch with
  `ZERON_OPEN_ROUTE=new ZERON_DRAFT_TEXT=@ ZERON_MOCK_DELAY_MS=4000`, QueueCommand one chat.

Still unverified: that a live Claude/Codex session actually calls `read_thread` on
seeing the link. If it doesn't, add one sentence to the `read_thread` description in
`crates/mcp/src/lib.rs` rather than growing the prompt.

**Why:** three rounds of visual correction happened on Dev 16; the next session should
not re-propose the chip/pill looks or the band.

**How to apply:** treat `zeron-thread:` as a sibling of `zeron-file:` in
`crates/ui/src/composer.rs` (`MentionLink` enum); Dev 16 = `target/macos-dev16`,
IPC 27654 attaches to the prod engine. See [[zeron-fork-worktree-and-dev-bundle]].
