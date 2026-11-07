---
name: zeron-split-polish
description: "Split-view polish (× on double-chip halves, in-place sidebar pair card, resizable seam with UiSettings.split_ratio) from feat/split-polish 158305d4, MERGED to local main 2026-09-22 after fix/split-on-draft (not pushed); seam drag + chip hover unproven by input, proof surface is Zeron Dev 22 (port 49810); CGEvent drags do not reach a Dev bundle even on the stock sidebar seam"
metadata: 
  node_type: memory
  type: project
  originSessionId: 2058ad20-7ca0-4227-a466-3bc43487413e
  modified: 2026-09-22T05:31:18.552Z
---

State as of 2026-09-22.

- Branch `feat/split-polish` (worktree `.maestro/worktree/split-polish`, own
  `target/`): 2b14540c feature + 158305d4 tests. Merged to local main on
  2026-09-22 right after fix/split-on-draft (f9d9c465) and the appshots commit
  488a75ad; all three merged textually clean and `cargo test -p zeron-ui --lib
  --test-threads=1` gave 1188 pass. A draft+chat pair shows no sidebar card
  (adjoin/join_split_rows return early when a member is not a chat row); that
  is the intended degrade, not a bug. Not pushed; worktree still present.
- Design locked by Reina from `docs/research/split-view/sidebar-and-chip-close.html`
  (untracked mock, variant "C tại chỗ"): the pair's later sidebar row moves up
  beside the earlier one (`SplitPair::adjoin`, same rule as the strip's double
  chip), joined into one card with a "Split" caption whose × dissolves the pair;
  a pinned member keeps its pin slot, no card. Chip-half × = `close_session_tab`
  (same as middle-click); the pane-header × stays "unsplit, keep both tabs".
- `UiSettings.split_ratio` = LEFT pane share (0.2..0.8, default 0.5); the seam
  is `resize_handle` with `PaneResizeKind::Split`, 320px floor per pane, ±14px
  snap to center, double-click resets. `ZERON_OPEN_DIALOG=split` opens a split
  at boot; editing `splitRatio` in the bundle's `ui-settings.json` and
  relaunching is the input-free layout proof (30/70 verified).
- Seam drag PROVEN by input 2026-09-22 on Dev 24: `open <app> && sleep 1 &&
  (cgdrag x1 y1 x2 y2 5000 40 &)` in ONE Bash command (re-activate right
  before the press, the same trick the cgkey memory records), captured
  mid-drag with `screencapture -l`. The earlier Dev 22 attempt without the
  re-activate did nothing. Still budget one attempt.
- Resize size badge (2026-09-22, local main d5326ffa, not pushed):
  `render_split_size_veil` in split.rs mounts a scrim + `W × H` badge over
  each pane while `pane_resize_dragging == Split`; widths come from
  `column`/`main_content_width` in the Ready render (targets, not `_now`, so
  a drag started mid-sidebar-tween is a few px off for a frame). Mock:
  `docs/research/split-view/resize-size-badge.html`. Not ported from the
  mock: the ◁ ▷ seam glyph, the % line, the dim toggle. 8049dc4a: archiving
  the SELECTED pair member now dissolves the pair (prune_split's selected
  exception is only for a chat with no row yet).
- Dev 24 recipe: `/tmp/zeron-tools/mkdev24.sh` (N=24, port 49812, mock
  harness, `ZERON_OPEN_DIALOG=split`, data copied from Dev 20 plus one
  rpc_probe chat so the knob has a partner). Hover-× on chip halves / card
  still unproven by input.

**Why:** the next session must not repeat the "drags never arrive" rule now
that a re-activated drag landed.

**How to apply:** for a seam/drag proof, `open` the bundle in the same command
as `cgdrag`, capture mid-hold. See [[zeron-fork-worktree-and-dev-bundle]], [[zeron-draft-proof-knobs-and-timing]].
