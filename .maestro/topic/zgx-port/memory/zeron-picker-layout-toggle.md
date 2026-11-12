---
name: zeron-picker-layout-toggle
description: "In-picker compact/full toggle + compactEffortSlider (glass|stepped) merged local main 57baf14e 2026-10-02, not pushed; Dev bundle proof via zeron computer_click AX refs"
metadata:
  node_type: memory
  type: project
  originSessionId: 2b66f215-7fe4-4d08-ae23-34774db3cfd8
  modified: 2026-10-02T09:10:39.231Z
---

Merged to local main 57baf14e on 2026-10-02 (not pushed). Follow-up ddae47cd: Reina expected the Glass/Stepped setting to drive the FULL picker's effort card too ("glass doesn't sync"); `render_glass_effort_slider(highlighted, window, cx)` is now shared, `render_traits_sections` pre-renders the effort card and hands it to `render_setting_rows` (hover-card path has no window), glass card drops its pb so the tray height budget is unchanged. `toggle_compact_layout` in pickers/compact.rs re-primes picker state (model_rail via `primed_model_rail`, compact flags, effort tweens, search). `UiSettings.compact_effort_slider` (EffortSliderStyle Glass|Stepped, default Glass) only affects the compact panel; Stepped reuses the fork `render_effort_track`, and only for reasoning ladders (Cursor option ladders keep glass). Compact `pick_compact_effort` routes reasoning picks through `pick_effort_index` so stepped keyboard steps snap.

Proof recipe: Dev bundle with its own engine + `ZERON_HARNESS=mock` (`/tmp/zeron-tools/mkdev35.sh`). The zeron computer_get_state on the Dev window exposes AX buttons ("Switch to full picker", "… · Change model"); computer_click by ref works in the background. A coordinate click is refused (`computer_denylist_refused`) when a System Settings window sits under the point; do not retry.

**How to apply:** open question for Reina: the full picker's tab row is nearly full at 10 harness tabs, so more tabs could crowd the toggle. See [[zeron-upstream-integration-v02101]], [[zeron-effort-slider-card]].
