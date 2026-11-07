---
name: zeron-swipe-nav
description: "Two-finger trackpad swipe back/forward (w219), merged to local main 9e6ff79f 2026-10-15, not pushed; gpui wheel dispatch facts and the Dev proof path"
metadata:
  node_type: memory
  type: project
  originSessionId: 13e057af-2e2e-4b1e-b059-bcc3e2ec0e1d
  modified: 2026-10-15T11:24:06.647Z
---

Two-finger swipe through NavHistory with an edge pill (decisions in `.maestro/topic/swipe-nav/decisions.md`, mockups mockup.html + threshold.html). Branch feat/swipe-nav commit da9e16ad, merged to local main as 9e6ff79f on 2026-10-15, not pushed.

- gpui facts it rests on: div/list scroll listeners never stop propagation; a capture-phase `stop_propagation` skips every bubble listener; listeners registered first run first in capture and last in bubble. So `swipe::wheel_layer` (a canvas painted before the page) decides in bubble after nested scrollers ran, and owns a live swipe in capture. gpui_macos maps three-finger NSEventTypeSwipe to MouseDown(Navigate) (already worked before this); two-finger arrives as ScrollWheel phases, with momentum and NSEventPhaseCancelled both as `Moved`.
- Nested scrollers keep a gesture via `swipe::claim_scrollable(&handle)`; scrollers without a handle use `claim_any` (blocks swipe even when they fit). Transcript tables got `Transcript.table_scrolls` for this. An event that never reaches bubble (inner stop_propagation) makes its touch content.
- Entrance animation runs from `Shell::step_history` (titlebar, mouse 4/5, swipe), deliberately not from `navigate_back` (close_pull_request uses that).
- Dev proof: `ZERON_OPEN_DIALOG=swipe` plays scripted gestures; `screencapture -l` bursts can stall ~10s per frame, so confirm commits from `select_chat ... caller=crates/ui/src/shell.rs` lines in the bundle log; `ZERON_MOTION_SCALE=15` to catch the entrance. Tools in `.maestro/topic/swipe-nav/tools` (mkdev30/capture30/seed30).
- Open: thresholds 110px / 500 px/s / 24px and the natural-scrolling-off direction still need Reina's real-trackpad check.

**Why:** the dispatch-order facts took source reading to establish and decide where any future wheel gesture must hook in.
**How to apply:** reuse `wheel_layer`/claims for any window-wide wheel gesture; add `claim_scrollable` to new horizontal scrollers. See [[zeron-fork-worktree-and-dev-bundle]].
