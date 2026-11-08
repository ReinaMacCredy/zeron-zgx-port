---
name: zeron-sidebar-hover-peek
description: "Upstream PR #460 Arc-style collapsed-sidebar hover peek merged into local main 55a8bd71 2026-10-11, not pushed; fork fixes + open low findings"
metadata:
  node_type: memory
  type: project
  originSessionId: b50bd148-a788-413f-912a-de30d4ae8391
  modified: 2026-10-11T10:41:38.391Z
---

Upstream zeronsh/zeron#460 (head 923d0c7f, still open upstream on 2026-10-11) merged into local main as 9b1e5121 + fix 55a8bd71, not pushed. Code lives in crates/ui/src/shell/sidebar_peek.rs; setting `sidebar_hover_enabled` (default on).

Fork-side changes on top of the PR: `sidebar_content(window)` carries the fork's a11y non-cached path; peek gated on `sidebar_pinned_open()` (was `sidebar_collapsed`, so it mounted over the Settings nav); `sidebar_peek_focus` counts as parked in `shell_focus_parked` (a sidebar click otherwise stranded focus and killed type-to-focus and PR page shortcuts).

**Why:** when upstream later lands #460 its version will conflict with these two fixes; keep the fork's.
**How to apply:** on the next upstream integration, re-check that sidebar_peek.rs still uses sidebar_pinned_open and that the parked check includes sidebar_peek_focus. Open low findings (not fixed) are listed in .maestro/topic/pr-460-review/correctness.md: section_menu/section_dialog missing from the menu hold, modal list missing branch_modal/voice stage etc., Escape dismisses peek before stopping an agent, 14px occluding edge strip on every route, stale reorder animations after a hidden period, Windows caption controls always deferred.

Installed: /Applications/Zeron.app rebuilt from 55a8bd71 on 2026-10-11 (package-macos.sh signs with Apple Development G7APTPBM8W by itself; staging ~/.zeron/app-staging/Zeron-0.2.111-55a8bd71.app; /tmp/zeron-tools/swap-relaunch-55a8bd71.sh started via python3 Popen start_new_session since macOS has no setsid; result in /tmp/zeron-relaunch.log).

Related: [[zeron-upstream-integration-v02111]]
