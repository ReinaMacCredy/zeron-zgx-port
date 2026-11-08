---
name: zeron-app-perf
description: "App-speed pass merged local main 7acb084c 2026-10-16 (not pushed); gpui root re-renders on any descendant notify, only .cached() children reuse; bench harness in topic app-perf"
metadata:
  node_type: memory
  type: project
  originSessionId: f105b7ac-5156-40c9-ae1e-bf920d08f679
  modified: 2026-10-15T17:49:55.527Z
---

Speed pass F1-F8 merged to local main as 7acb084c (--no-ff, not pushed). Results and the per-fix
commit table live in `.maestro/topic/app-perf/RESULTS.md`; bench scripts (bench-headed/live,
ab.sh, make-bundle.sh, screens.py, split.py) and measurement patches (`patches/measurement/01-06`)
are in the same topic dir. Bench branch `perf/app-speed` kept unmerged for Reina.

- gpui (zui 361ff20): `cx.notify(view)` and `request_animation_frame` dirty the view and every
  ancestor, so the root Shell re-renders on any tick; only `.cached()` children are reused, and they
  re-render on their own notify, accessed-entity notify, focus change (refresh) or bounds change.
- The transcript was cached by 9294a95b and silently uncached by #341 (dd3193ec); F8 restored it via
  `shell::cached_unless_a11y` (also used by the sidebar pane). Shell notifies still reach it through
  `observe_self` forwarding.
- F4 removed `runtime_shaders`: gpui_macos build.rs now runs `xcrun metal` and errors without the
  Metal Toolchain; the Cargo.toml features line also conflicts on zui rev bumps during upstream
  integrations. One-line revert.
- F2 (engine bootstrap before the window) was dropped: assembly 180 ms earlier but no first-content gain.
- Remaining idle cost with agents working: the 30 Hz tab-strip spinner (tabs.rs mini_glyph_spinner)
  repaints the whole Shell tree; 15 Hz is Reina's call.
- "Cold" window opens (>150 ms) come in bursts across runs and are not caused by sandbox or real HOME
  (0/12 control); A/Bs must interleave arms and report the cold count per arm.
- Pre-existing test failures at b1c272d1: engine `pr_first_page_is_stored_on_disk_and_served_when_cached`,
  harness `stalled_prompt_post_has_a_bounded_timeout`.

**Why:** the next perf pass should start from these facts instead of re-deriving them.
**How to apply:** re-use the topic-dir harness; build variants with `CARGO_PROFILE_RELEASE_STRIP=none`
into `target/perf`, wrap in `.app` bundles for startup numbers. See [[zeron-fork-worktree-and-dev-bundle]].
