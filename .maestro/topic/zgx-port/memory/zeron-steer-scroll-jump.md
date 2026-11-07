---
name: zeron-steer-scroll-jump
description: "Steer in a long chat jumped to the first message; fixed at b2fe9bd2 local main 2026-09-25 (not pushed); transcript runway tests are Linux-only, use #[gpui::test] + add_window_view to reproduce scroll bugs on macOS"
metadata:
  node_type: memory
  type: project
  originSessionId: e0176617-1049-4f22-a6b7-2c1d59b12a3e
  modified: 2026-09-25T06:49:20.102Z
---

Steer in a long chat scrolled from the first user message (fixed at b2fe9bd2 on local main, 2026-09-25, not pushed).
Cause: the Claude driver emits `Steered` as soon as it forwards the steer, so the steer's user row and `finish_segment(Complete)` land in one doc commit. The splice leaves the reply rows unmeasured, and `promote_materialized_queued_turn` → `on_own_send` → `materialize_scroll_anchor` ran in that same sync. Its glued fallback read content=1 < viewport and did `scroll_to(0, -799)`. The fix defers promotion to the post-layout `step_own_turn` through `promoted_queued_turn`.

**Why:** the `mod user_fold_scroll` runway tests in transcript.rs are `#[cfg(target_os = "linux")]`, so they never run on this Mac. A test written there silently runs 0 tests.
**How to apply:** reproduce transcript scroll bugs on macOS with a `#[gpui::test]` fixture (`cx.add_window_view`, `simulate_resize`, call `sync` and then `step_own_turn`/`step_spring` by hand between `window.refresh()` + `run_until_parked`). See `queued_steer_in_a_long_followed_chat_stays_near_the_tail`. A bug of this kind needs a frame that splices away most of the measured tail. Appending rows alone does not trigger it.
