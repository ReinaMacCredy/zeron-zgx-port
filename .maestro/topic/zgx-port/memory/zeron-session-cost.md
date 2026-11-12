---
name: zeron-session-cost
description: "Session cost card: Claude reported total wins, every other harness priced from models.dev (engine model_prices.rs, ~/.zeron/model-prices.json); Codex/opencode/Pi token counts fixed for pricing; branch feat/priced-cost fd88a5b1 2026-10-04, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 0998d3ca-4904-4219-93b0-86717c15510b
  modified: 2026-10-04T09:08:54.160Z
---

First version merged local main af489249 (commit 3beee08f, 2026-10-04, not pushed). Layout C demo at untracked `docs/research/session-cost/demo.html`.

- Claude wire: `result.total_cost_usd` is a per-session running total, restored on `--resume` and inherited by `--fork-session`; engine banks deltas via `SessionStats::bank_cost`.
- 2026-10-04 Reina asked to price from public API rates instead of waiting for reports (commit fd88a5b1 on feat/priced-cost). `crates/engine/src/model_prices.rs` loads `<data_dir>/model-prices.json`, refreshes from https://models.dev/api.json when older than 24h. `record_session_stats` takes `(HarnessId, run model)`: segment with Cost banks the reported total, otherwise estimates and sets `cost_estimated`; no price -> `unpriced_turns`. `Harness::reports_cost` was removed. UI: "≈ $x" estimated, "≥" partial, "No known price".
- Token fixes needed for honest pricing: Codex `last` is ONE request and `inputTokens` includes `cachedInputTokens` -> `UsageTally` sums `total` growth per turn and emits PromptCache; opencode has one assistant message per model step (verified in ~/.local/share/opencode/opencode.db), `output` excludes `reasoning`; v2 step usage keyed by event id; Pi used to fold cacheRead/cacheWrite into input.
- Validation: estimate formula reproduces opencode's own message cost exactly with the price in effect then (Kimi cache_read was 0.10, models.dev now 0.08).
- Gotchas: new test binaries get "Bad file descriptor" on TCP connect (network filter) though curl works; probe the parser with a curl'd /tmp/modelsdev.json. Codex `approvals_round_trip_as_input_requests` and `approval_no_answer_becomes_decline` fail at base. Not modeled: context-tier prices (>200k/272k), Codex fast tier, Claude 1h cache-write rate, subagent tokens, interrupted opencode turns (usage dropped), no backfill for old unpriced stats.

Related: [[zeron-session-stats-chip]], [[zeron-fork-fmt-and-test-gotchas]].
