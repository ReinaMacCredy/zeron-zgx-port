---
name: zeron-session-stats-chip
description: "Session statistics chip after the branch label (turns/steps/tok/s + prompt-cache TTL countdown, hover card) merged to local main aab0d57c 2026-10-03, not pushed; engine TurnClock, meta.sessionStats, ZERON_MOCK_USAGE knob, hover proof via /tmp/zeron-tools/cgmove"
metadata:
  node_type: memory
  type: project
  originSessionId: 333226ba-6b59-40bc-84d3-e21569db6984
  modified: 2026-10-03T10:30:48.969Z
---

Merged to local main aab0d57c (2026-10-03, not pushed; commits 20c05d7d + 22ffe94d). Demo + live proofs in untracked `docs/research/session-stats/`.

- Engine: `crates/engine/src/turn_clock.rs` splits each drive_run segment into llm/tool/waiting time (wall-clock union, open questions not billed, LIVE_PLAN chip excluded from steps). Rule: every `segment_started = now_ms()` reset pairs with `clock.start`/`settle`; stats land in doc `meta.sessionStats` (one JSON string, read-merge-write, never cleared) at Done/quiesce/Steered/Compacted.
- Claude cache: the `result` frame's usage carries `cache_read_input_tokens`, `cache_creation_input_tokens`, `cache_creation.ephemeral_1h/5m_input_tokens` (verified in harness fixture live-2.1.228); emitted as `AgentEvent::PromptCache` before Usage. Assistant frames repeat usage per content block, so do not sum those.
- UI: `crates/ui/src/session_stats.rs` `StatsChip` is its own entity that ticks every 10s. Notifying Pickers instead re-runs Composer's pickers observer (`on_input_edited` + slash prefetch). Hover card is a gpui `.tooltip` view with a 1s tick.
- Proof recipe: `ZERON_MOCK_USAGE=1` makes the mock harness report usage + 1h cache; `/tmp/zeron-tools/mkdev41.sh`, rpc_probe createSpace on a git repo (footer needs git) + createChat mock + QueueMessage, relaunch with `open --env ZERON_OPEN_CHAT=<id>`; `/tmp/zeron-tools/cgmove x y` (CGEvent mouseMoved) DOES trigger gpui hover tooltips in Dev bundles.
- Known gaps: non-git chats get no chip (render_footer returns None before it); stats update at segment end only; Codex reports no cache so hit rate/TTL hidden; iOS/client snapshot not plumbed.
- Engine base failure not in older lists: `computer_run a_question_the_agent_withdrew_does_not_hold_awaiting_input` fails at 9fb73e37. `cargo test -p zeron-engine` stops on the broken `mcp_standalone_smoke` example; use `--lib --tests`.

Related: [[zeron-fork-worktree-and-dev-bundle]], [[zeron-draft-proof-knobs-and-timing]], [[zeron-fork-fmt-and-test-gotchas]].
