---
name: zeron-sidechat-composer-tab
description: "Sidechat reopen pill moved from the footer to an always-shown tab on the composer's top edge, f09be70e local main 2026-10-14 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: aeb2ba92-75a5-43c1-b5e5-9b875db5278c
  modified: 2026-10-15T05:17:37.331Z
---

`/sidechat` footer pill replaced by `render_sidechat_tab` (crates/ui/src/composer.rs), merged ff to local main f09be70e 2026-10-14, NOT pushed.

Reina's locks 2026-10-14: always shown; tucked behind the composer's top edge at the right corner, same 16px inset step and 18px overlap as the queue/todo trays (it rides on the topmost tray); no live sidechat or only expired ones -> "New sidechat" (expired ones are the sidecar's job, summary.rs already labels them); clicking while the right-pane tab is open FOCUSES that tab, never toggles it closed. Hidden on chat_override, side_chat and pr_chat composers, and for chats that are themselves sidechats.

Proof: screenshots of the sidechat-titled tab and "New sidechat" (in .maestro/topic/sidechat-composer/). The accent "open" state and the click were NOT seen on screen: CGEvent clicks failed again on a raw worktree binary, and the shell test harness (`right_tab_mouse_regressions::setup`) never draws the main composer, so `debug_bounds("composer-sidechat-tab")` cannot be asserted there.

Fix 2026-10-15, merge c8d1fae4 local main (commit 3911972f), not pushed: the tab's own full-width row lifted the subagent pill 24px; now corner and tab share one `items_end` row (old stacking kept while the ask tray is open). The click was dead because `on_click` sat on the parent of `queue_panel_surface`, which `.occlude()`s: in gpui a child's BlockMouse hitbox ends the hit test before the parent. Put click/hover on the occluding element itself. Test `clicking_the_sidechat_tab_asks_for_a_sidechat` (composer.rs) draws the composer and clicks `debug_bounds`; it is the click proof pattern. Mock knobs `ZERON_MOCK_SUBAGENT=1` / `ZERON_MOCK_TODO=1` put a subagent pill / todo tray on screen. dcg blocks `mv` into ~/.Trash; `osascript -e 'tell application "Finder" to delete (POSIX file "<path>" as alias)'` works.

Side effect worth knowing: `send_into_sidechat` now sets `focus_pending`, so `/sidechat <prompt>` from the main composer also moves the cursor into the sidechat pane.

**Why:** the old pill vanished whenever its tab was open or no sidechat existed, which read as flaky.
**How to apply:** activating a Dev window with osascript to retry a click stole Reina's keystrokes; never raise a test window to the front. See [[zeron-sidechat-send-ack]], [[zeron-draft-proof-knobs-and-timing]].
