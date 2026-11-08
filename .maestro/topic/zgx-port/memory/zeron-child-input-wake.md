---
name: zeron-child-input-wake
description: "Owner/watcher wake when a thread blocks on a question or tool approval; approval-only-at-Full guard; watch_threads. Merged local main fbf8d5c0 2026-10-09, not pushed. Grok in auto/ask mode did not ask for a plain curl, so live proofs use a Claude child in ask mode"
metadata:
  node_type: memory
  type: project
  originSessionId: 859c4e85-b6cf-42f4-80f7-77b66357fce0
  modified: 2026-10-09T05:34:52.138Z
---

Built 2026-10-09 on branch feat/child-input-wake (62a9c7a6), merged to local main fbf8d5c0, not pushed. Decisions and notes: `.maestro/topic/child-input-escalation/{DECISIONS,NOTES}.md`, lab script `lab.sh` there (scratch engine 27795).

Trigger: Reina's Claude main chat delegated to Grok; Grok's ACP permission prompt sat unseen because owners were only woken on child completion, and the ask pill hides while the background roster is open (ask_pill.rs `!self.roster_open()`, still open).

- Locked by Reina: (1) every delegating owner is woken, not only the Orchestrator profile; (2) peers too, via durable `watch_threads` (`thread-watches.json` in the profile store root); (3) a tool approval may only be granted through respond_to_input by a chat at Full access.
- `UserInputQuestion.approval` tags tool approvals (Claude permission_question, Codex approval_question, OpenCode permission, ACP tool_permission for Grok/Devin/Hermes/Antigravity). Pi dialogs stay questions; Cursor never asks.
- `QueuedMessage.input_request` (Loro key `inputRequest`): dispatch skips the "[Message from thread ...]" peer framing and drops the row if `SessionsEngine::awaits_input` is false.
- Live proof that worked: lead claude-code at Full, child claude-code haiku in permission mode ask; Grok 1.0.46 ran `curl` without asking even in ask mode.
- Disk: the Mac hit 229 MB free mid-build (peers + 175G worktree target). `cargo clean` in the worktree target freed 24 GB; guard builds with a df check that kills only its own process tree.

**Why:** the wake, the framing skip and the stale drop each surfaced only in tests or live runs.
**How to apply:** extend input escalation from `offer_input_wakes` in doc_host_delegation.rs; see [[zeron-delegate-task]], [[zeron-ask-pill]], [[zeron-ask-user-multiselect]].
