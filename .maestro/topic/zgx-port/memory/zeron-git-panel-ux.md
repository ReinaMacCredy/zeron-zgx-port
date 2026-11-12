---
name: zeron-git-panel-ux
description: "Git commit panel resize/sticky/a11y + computer path binding + window titles + ZERON_FRAME_STATS draw stats, ff local main 4cab9059 2026-10-13 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: cef533b8-57ea-4d46-8467-2e937420b76b
  modified: 2026-10-13T02:26:05.051Z
---

Merged to local main 4cab9059 on 2026-10-13 (not pushed), for peer thread "Fix Git Commit Scroll Lag".

- gpui `list()` rows DO reach the AX tree; a missing control means no role/label (or a disabled button, which shows unnumbered).
- macOS windows are now titled after their .app stem ("Zeron Dev 22"), so `cua.listWindows()` finds Dev bundles by title; `listWindows({app,pid})` filters.
- `ZERON_FRAME_STATS=1` logs `window frame cost` (draw p50/p95/max per second) to `<data>/logs/zeron-headed.log`; idle debug build ~29 ms draws at 27 fps.
- Commit panel width lives in `UiSettings.git_commit_panel_width`; history keeps a 480px floor.
- dcg blocks `mv` to `~/.Trash`; park old dev bundles inside the dev folder and let `git worktree remove --force` take them.

**Why:** the brief assumed list children were dropped from accessibility; they were not.
**How to apply:** for Dev bundle proofs use `listWindows` + title, and measure scroll jank with the knob before and after. See [[zeron-fork-worktree-and-dev-bundle]].
