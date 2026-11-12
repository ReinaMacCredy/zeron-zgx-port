---
name: zeron-upstream-integration-v02106
description: "v0.2.106 merged clean, ff local main 4e55301b 2026-10-08 not pushed; 3 upstream commits, no fork seams touched"
metadata:
  node_type: memory
  type: project
  originSessionId: d2f62586-c85b-44b5-aa7c-dc9c15f6ebc1
  modified: 2026-10-08T00:46:37.937Z
---

origin/main 916cb1cc (v0.2.106) merged into `integrate/v0.2.106` from main d600d365 as 4e55301b, no conflicts; main fast-forwarded 2026-10-08. Not pushed. Worktree + branch removed.

Upstream content: Claude dated snapshot IDs fold into curated model rows (`crates/harness/src/claude/catalog.rs`), voice helper compat with Codex 0.161 (`voice-media/src/lib.rs`, `codex/realtime.rs`), version bump.

Checks: voice-media tests 5 ok, harness `claude::` lib 61 ok, harness voice integration 2 ok, `cargo build -p zeron-harness -p zeron-voice-media` on main ok. App not rebuilt; /Applications still runs 0.2.105.

**How to apply:** next integration starts from main; seams as [[zeron-upstream-integration-v02105]].
