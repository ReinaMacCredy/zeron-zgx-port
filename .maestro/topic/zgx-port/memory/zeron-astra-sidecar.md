---
name: zeron-astra-sidecar
description: "Pinned summary replaced by Astra's Sidecar column (260px panel / 40px rail / Live state popover, Astra glyph SVGs); merged to local main 68c07301 on 2026-09-26, not pushed; worktree + Dev 31 kept for Reina's review"
metadata:
  node_type: memory
  type: project
  originSessionId: fe2b8d06-946a-4fb0-9b5f-51dc30e27bf4
  modified: 2026-09-25T23:31:35.216Z
---

2026-09-26: `crates/ui/src/shell/summary.rs` is now a port of paseo-fork `Sidecar.tsx` + `sidecar.css`, placed as a sibling after the chat `columns` in shell.rs's `card` (width subtracted from `column` before split math). Titlebar checklist trigger and its `TITLEBAR_FIXED_BUTTON` budget are gone; `UiSettings.summary_collapsed` became `sidecar_collapsed: bool`. Merged to local main at 68c07301, NOT pushed.

- Collapsed = user flag || right pane open (rail opens a frosted "Live state" popover) || column <= 640; width 0 beside a split or without a selected chat. Flip is hand-driven (`SidecarFlip` + `motion_progress`, SIDECAR_LAYOUT 300ms (0.32,0.72,0,1)), not `with_animation`; boot sets the shape without a flip.
- Icons: Astra glyphs extracted from cursor-icons-16.woff2 with fontTools SVGPathPen (`uv run --with fonttools --with brotli`), registered as `icons::ASTRA_*`. Script copy at /tmp/zeron-astra-summary/extract.py (may be gone).
- Rail chevron toggle uses a press note (`sidecar_press_found_popover`) because the popover's mouse-down-out closes it on the same press — same trap as `Popup::note_trigger_press`.
- Popover needs `crate::frost::frosted` behind it; `popover_card` alone is see-through on frost.
- Knobs: `ZERON_OPEN_DIALOG=summary` (expanded) and `=sidecar-popover` (pane open + popover).
- Left for cleanup when Reina is done reviewing: worktree `.maestro/worktree/astra-sidecar`, branch `feat/astra-sidecar`, bundle `target/macos-dev31` inside that worktree (removing the worktree deletes the running Dev 31 binary).

**Why:** Reina wanted Astra's UI + animation exactly, with Astra's icons, instead of the Synara-style popover card.

**How to apply:** new rows go through `sidecar_sections`; supersedes [[zeron-pinned-summary-merged-card]]. Never hand a Dev bundle over with ZERON_MOTION_SCALE set: it was left at 10 once and Reina reported the whole app as slow. See [[zeron-fork-worktree-and-dev-bundle]].
