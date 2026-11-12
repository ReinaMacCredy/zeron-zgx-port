---
name: zeron-spinner-paint-only
description: "Spinner ticks re-rendered the whole Shell (gpui dirties all ancestors); fixed with paint_animated_quad from the ReinaMacCredy/zui fork, merged local main 5cd63589 2026-10-16, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 04c7b461-0db3-47cb-8980-7ee89137a0c6
  modified: 2026-10-17T06:07:38.204Z
---

2026-10-16. gpui `mark_view_dirty` dirties every ancestor and `draw_roots` always re-renders the root, so any `cx.notify` from a spinner re-renders the whole Shell; caching more subtrees only shrinks it. Fix needed gpui (zeronsh/zui, upstream-owned, pinned rev 361ff20).

- zui commit 553aead "Paint-only quad animations" (QuadAnimation + Window::paint_animated_quad; scene keeps animated quads through sort and replay; present() re-evaluates opacity; frame loop re-presents every interval without drawing) is on the public fork github.com/ReinaMacCredy/zui, branch paint-only-animation (Reina approved the fork + push).
- Zeron Cargo.toml keeps direct deps on zeronsh/zui 361ff20 and a `[patch."https://github.com/zeronsh/zui"]` redirecting all 20 zui crates to the fork rev; the patch form is needed because gpui-base pins zeronsh/zui itself.
- **Every upstream zui rev bump** (also in upstream integrations) must rebase 553aead onto the new rev, push to the fork, and bump the patch rev; otherwise the patch silently keeps the old gpui.
- Merged local main 5cd63589 (commits 0e8c5272 build, 5af7cef1 loaders), not pushed.
- Result: visible chat idle + 3 background working: main CPU 11% -> 1-2%, Shell renders 30/s -> ~1/s. Visible chat working: 15% -> 12-14%; residual is the per-second working-timer digit roll (roll_text 550 ms x 1.3), not covered (translate animation).
- 2026-10-17 bug: once a browser pane or inline HTML page calls `enable_scene_overlay`, macOS `draw_layered` replays the presented scene into base/overlay scenes; replay rebuilt animated quads from unanimated paint ops, so every spinner froze at full opacity. Fixed in fork commit a71b1bf (Scene.animated_at carried through replay, re-applied in finish), patch rev bump fast-forwarded to local main f6bdc832 (not pushed). Proof rig: `.maestro/topic/spinner-paint-only/overlay/shots.sh` (two mock runs, ZERON_MOCK_HTML_RENDER enables the overlay); any visual proof of paint-only animation must run with the overlay on.
- Flaky under load in the full UI suite, pass alone and on main: `fork_chat_follows_new_sidechat_and_forks_from_panel_and_rail`, `asset_http::...pull_request_production_asset_transport_follows_redirects_and_bounds_downloads`.

Related: [[zeron-app-perf]], [[zeron-cua-driver-standalone-bench]].
