---
name: zeron-usage-page
description: "t3-style Usage page (tokens + API-priced cost from CLI transcripts) at 2eace41a local main 2026-10-14, not pushed; engine usage.rs + GetUsageSummary, ZERON_OPEN_ROUTE=usage; deviations from t3 and the .zst Codex gap"
metadata:
  node_type: memory
  type: project
  originSessionId: f7835d0b-9e14-4d2f-a020-320fe71e1582
  modified: 2026-10-14T14:14:50.715Z
---

Merged (fast-forward) to local main 2eace41a on 2026-10-14, not pushed. Reina asked for "Usage page show token + tiền như bên t3". Spec + screenshots in `.maestro/topic/usage-page/`.

- Engine `crates/engine/src/usage.rs`: scans `~/.claude/projects/**/*.jsonl`, `~/.codex/sessions/**/*.jsonl`, `~/.grok/sessions/**/updates.jsonl` with t3/ccusage rules; per-file in-memory cache by (len, mtime). Cold 90d scan of 2.8 GB was 1.8 s debug, warm 0.25 s, so no disk cache. Prices via `model_prices::price` (models.dev), not LiteLLM.
- Deviations from t3, all deliberate: Claude `usage.iterations[]` with `type: "advisor_message"` (Fable advisor calls) are counted (t3 drops them; matched ccusage $377.00 exactly); hourly = wall-clock hours; zero-token records skipped; "Uncached input" tile includes cache writes; no Limits tab, price overrides or environment filter.
- Gap: Codex archives rollouts as `.jsonl.zst` (2829 files / 4.6 GB in 90 days here); only plain `.jsonl` is read, so Codex looks near-empty. Reading them needs a `zstd` crate, left to Reina.
- Shared formatters `session_stats::tokens` (B tier) and `usd` (thousands grouping) became pub(crate); this also changes the session cost card.
- Proof gotchas: `rustfmt` on a `lib.rs` or `shell.rs` recurses into every child module and reformats the whole crate, so format only leaf files. CGEvent clicks via `/tmp/zeron-tools/cgev click x y` (window points) DID reach the Dev bundle this time; `/tmp/zeron-tools/winid <pid>` lists window ids.

Related: [[zeron-session-cost]], [[zeron-fork-fmt-and-test-gotchas]], [[zeron-fork-worktree-and-dev-bundle]].
