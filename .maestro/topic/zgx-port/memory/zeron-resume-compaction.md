---
name: zeron-resume-compaction
description: "t3code-style \"Resume with less context\" card merged to local main 7ad341f7 2026-09-29, not pushed; ZERON_OPEN_CHAT boot knob; Don't-ask-again setting deferred"
metadata:
  node_type: memory
  type: project
  originSessionId: 98827348-99c9-4b22-a9ed-240e675f2448
  modified: 2026-09-29T00:57:51.989Z
---

Merged to local main 7ad341f7 on 2026-09-29 (not pushed), work card w117. Ported from t3code #8144 (`ContextWindowMeter.logic.ts`, `packages/shared/claudeCompaction.ts`). Mock at docs/research/resume-compaction/demo.html.

- Gate lives in `composer.rs` `resume_compaction_due`: harness ClaudeCode, `ContextUsage.tokens` >= 100_000, `Chat.last_message_at` >= 70 min old, plus `compact_disabled_reason` is None. `last_message_at` is bumped by the engine's `note_message` on every persisted message, so it stands in for the end of the last turn.
- Keep full history hides the card for one `(chat_id, last_message_at)` pair only. The global "Don't ask again" setting promised in the demo notes was NOT built (deferred, Reina not yet asked).
- The card only re-evaluates on render (no minute tick like t3code's `useNowMinute`), so a chat left open in front never grows the card until something re-renders.
- Proof recipe: `ZERON_OPEN_CHAT=<id>` in a Dev bundle's LSEnvironment lands on that chat. Attach the bundle to the prod engine (`ZERON_IPC_PORT=27654`) and pick a qualifying chat with read-only `rpc_probe WatchChats` + `WatchDocMessages` (contextUsage lives only in the doc-messages stream). Never click Compact there: it compacts Reina's real chat.

**Why:** a later session touching the composer card stack or compaction should know what exists and what was deferred. **How to apply:** check here before extending the card or adding the off switch. Related: [[zeron-fork-orphans-and-compacting]], [[zeron-fork-worktree-and-dev-bundle]].
