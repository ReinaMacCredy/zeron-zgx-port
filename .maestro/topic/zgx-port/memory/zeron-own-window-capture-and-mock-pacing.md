---
name: zeron-own-window-capture-and-mock-pacing
description: "In zeron-fork: CGWindowListCreateImage on the app's own NSWindow returns real BGRA pixels with no Screen Recording grant (verified macOS 27, 2026-09-17); nominal-resolution + IgnoreFraming gives viewport-aligned 1px/pt; ZERON_MOCK_DELAY_MS keeps mock runs Working for a proof; ZERON_OPEN_DIALOG=switcher tours into the Ctrl+Tab switcher; rpc_probe QueueCommand needs harness:mock in the request"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1e804a46-b497-477a-b25d-991fdb602cf4
  modified: 2026-09-17T12:33:12.275Z
---

Learned 2026-09-17 building the Ctrl+Tab session switcher (crates/ui/src/shell/switcher.rs).

- `core_graphics::window::create_image(CGRectNull, kCGWindowListOptionIncludingWindow, windowNumber,
  kCGWindowImageNominalResolution | kCGWindowImageBoundsIgnoreFraming | kCGWindowImageShouldBeOpaque)`
  on our own NSWindow (`NSApplication::sharedApplication(mtm).keyWindow()`) returns real pixels
  without Screen Recording permission. Bytes are BGRA, which `gpui::RenderImage` consumes as-is
  (no channel swap). The image is the window content at 1px per point, so the conversation
  column crop is `x: sidebar_now..width - right_now`, `y: TITLEBAR_HEIGHT..height`.
  The first Ready render may run before any NSWindow exists; retry rather than give up.
- The frame you capture is the LAST PAINTED one: snapshot before changing selection
  (top of `open_chat`), never after an overlay is up.
- Proof path without a keyboard: `ZERON_OPEN_DIALOG=switcher` waits 4s, opens the next visible
  tab, waits 4s, opens the switcher. Sessions must be non-idle to be on the strip: launch with
  `ZERON_MOCK_DELAY_MS=5000`, then `rpc_probe ws://127.0.0.1:<port> QueueCommand` with
  `"harness":"mock"` inside `request` on two or three chats right after boot; they stay Working
  for ~30s. Selecting a chat marks it seen, so a merely "unseen" chat turns idle and leaves the
  strip the moment the tour opens it.
- `screencapture -x -o -l <winid>` with `/tmp/winid <pid>` works from the Claude shell.
- rpc_probe seeding (split-view session, 2026-09-17): `Mutate` payloads are tagged `"op"`
  (`{"op":"createSpace",...}`), not `"kind"`; `createSpace` on a path the data dir already
  registered fails and the next `createChat` reports "no such space", so reuse the existing
  space or use a fresh `ZERON_DATA_DIR`. `ZERON_OPEN_DIALOG=split` polls the sidebar for up to
  15s and opens the first non-selected session as the split view's secondary pane (Right).
  A CGEvent drag (`/tmp/cgdrag x1 y1 x2 y2 hold`) did not reach Dev 9 at all; the drag gesture
  has no input-free proof path.

**Why:** the whole thumbnail design rested on own-window capture working without a permission
prompt; an hour of guessing was avoided by a 30-line spike behind a knob.

**How to apply:** for any "preview of another view" feature in this app, capture the window and
crop; for an in-app proof, pace the mock harness instead of trying to type. See
[[zeron-fork-worktree-and-dev-bundle]].
