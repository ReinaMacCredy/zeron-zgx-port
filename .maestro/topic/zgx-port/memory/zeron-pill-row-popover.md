---
name: zeron-pill-row-popover
description: "Composer pill row: subagent roster + question tray float above a fixed pill row, close on outside click/Esc/re-click, slide in; long subagent titles truncate; merged local main da5c083f 2026-10-15 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: bb2ea354-6b0b-4e02-a170-af9a4b11fc5a
  modified: 2026-10-15T11:57:20.547Z
---

Reina's three picks 2026-10-15 (mocks + decisions in `.maestro/topic/composer-pill-tray/`, q1/q2/q3 html, decisions.md): layout B (card floats above a pill row that stays put; open pill shows active), overflow A (subagent title truncates first, floor 140px, then the question title, floor 120px; "· Working"/"· Input" tails never cut), motion B (open SIDECAR_POPOVER_SLIDE 10px + SIDECAR_POPOVER_FADE, close MENU_OUT fade + 4px drop; pills fade in 150ms, question pill fades out when answered). Commit 5447f676, merge da5c083f on local main, not pushed.

Non-obvious mechanics:
- The card must sit OUT of flow (`absolute().bottom_full()` on a `relative()` wrapper around the pill row + sidechat tab, composer.rs render). In flow it grew the bottom stack the shell measures for transcript clearance (shell.rs `bottom_stack` canvas), so opening it scrolled the chat up by the card height. Same pattern as the dock target selectors.
- Popup exit timing uses real `Instant::elapsed`, not the test clock: a gpui test that reopens a card after closing it must `std::thread::sleep(MENU_OUT + 30ms)` AND `advance_clock`, then notify + run_until_parked (`finish_exit` helper in background.rs/ask_pill.rs tests). Debug selectors "background-roster"/"ask-tray" mark only the LIVE card, so "closed" asserts hold during the exit.
- Pills in one flex row cannot overlap each other; without truncation they overflow under the sidechat tab instead. The overlap test asserts against `composer-sidechat-tab` bounds; asserting agents.right <= ask.left alone passed even with the fix removed.
- Esc: shell.rs `on_key_down` asks `composer.dismiss_corner_card` before the stop-agent Escape; the ask tray's own wizard Esc stops propagation first.
- Dev proof: `.maestro/topic/composer-pill-tray/dev50.sh` (Zeron Dev 50 bundle, mock subagents, `SCALE=10` env sets ZERON_MOTION_SCALE), driven with `mcp__zeron__computer` bound by absolute .app path; frames via `screencapture -l <cg window id>` loop. Mock harness only spawns TWO subagents ("2 Working"), so the single long-title case is test-only.

Not done: agents/shells pill exits are not animated (they vanish at prompt send); a pill press during the 100ms exit counts as "still open" (Popup semantics, same as the shells menu).

**Why:** the in-flow card and the real-time Popup exit each cost a debug cycle and look correct in code review.
**How to apply:** any new floating card near the composer goes out of flow above the row; any test that reopens a Popup-backed card waits out the exit with a real sleep.

Related: [[zeron-ask-pill]], [[zeron-tray-row-detail]], [[zeron-sidechat-composer-tab]], [[zeron-floating-surface-needs-frosted]].
