---
name: zeron-live-tps
description: "Live tok/s on the working row for every harness, merged local main 41ec932e 2026-10-04 not pushed; engine token_rate.rs (oh-my-pi TokenRateMeter port), WatchTokenRate RPC, per-harness signal survey and the Codex/opencode Usage undercount"
metadata:
  node_type: memory
  type: project
  originSessionId: 6c169013-9d29-4eb0-aaae-a142637cb29f
  modified: 2026-10-03T23:28:50.557Z
---

Merged to local main 41ec932e (2026-10-04, not pushed; w144). Working row reads "Percolating... 12s · 41 tok/s".

- Engine: `crates/engine/src/token_rate.rs` ports oh-my-pi `packages/coding-agent/src/utils/token-rate.ts` (decayed sums, half-lives 5s/20s/80s, gate 200 tokens + 4s). No tokenizer: chars/4, corrected by billed `Usage` as a hidden-token rate. Fed from drive_run next to `clock.observe`; empty reasoning heartbeats call `meter.stream` before they are dropped. Subagent-wrapped events never counted.
- Transport: `Inner.token_rates` map + `WatchTokenRate {chatId}` -> `{rate}` stream (forwardable), throttled 500ms. Never written to the doc (write-amplification lesson, see [[zeron-registry-write-amplification]]). UI `AppState.token_rate` follows the selected chat.
- Survey of per-harness signals: `docs/research/live-tps/harness-survey.md` (untracked). Slice 2 not built: per-call exact counts (Claude `message_delta` usage, Codex `tokenUsage.last`, opencode `step.ended`) and live hidden counts (Claude `system/thinking_tokens` frames, Cursor `token-delta`), all dropped by the normalizers today.
- Found, not fixed: Codex and opencode overwrite `pending_usage`, so `Usage` is the last call only; session-average TPS in the stats chip undercounts for them.
- Proof recipe: `/tmp/zeron-tools/mkdev44.sh` (mock, `ZERON_MOCK_CHARS=4`, `ZERON_MOCK_DELAY_MS=20`, long `ZERON_MOCK_REPLY`); real delivery is ~25ms/event, so expect ~42 tok/s, not 50.

Related: [[zeron-session-stats-chip]], [[zeron-fork-worktree-and-dev-bundle]].
