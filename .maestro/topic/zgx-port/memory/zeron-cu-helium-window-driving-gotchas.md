---
name: zeron-cu-helium-window-driving-gotchas
description: "Driving a Helium web page as an app window via the zeron `computer` tool (2026-10-09 ttgshop buildpc demo): ambiguous \"Close\" closed the window, only on-screen buttons get numbers, screenshots can stop returning"
metadata:
  node_type: memory
  type: project
  originSessionId: eb43ff0f-9b63-435d-b436-76f1f9ffce13
  modified: 2026-10-09T07:21:05.313Z
---

Seen on 2026-10-09 driving ttgshop.vn/buildpc in demo Helium profile `helium-demo2` (pid 88456) via `cua.getApp({windowId})`:
- A web popup's "button Close" and the tab's "button Close" both appear in the AX tree, and their numbers swap between reads. The tab one is nested under the `radio button (selected) <tab title>` line. Clicking the wrong one closed the only tab and the window. Pick the Close above the tab radio line.
- Recovery when the window closed but the profile process lives: rerun `Helium --user-data-dir=<same dir> <url>`; it opens a new window in the same pid. `cua.createBrowserTab` fails with "no open window" and page-level `listTabs` asked consent, which was denied.
- Only buttons currently on screen get element numbers; repeated labels further down the list are unnumbered. Scroll by coordinates and re-read until the target's button has a number.
- Repeating the same scroll in a loop trips `repeated_unverified_action`; scroll once, verify via AX, then scroll again.
- Native `<select>` popups refuse background clicks (`background_popup_unavailable`).
- After a click + `pressKey("End")`, `getScreenshot` stopped returning for that window for the rest of the turn while AX reads kept working.

**Why:** each cost a round, and the window close broke the "only this window" instruction.
**How to apply:** check these before driving a web page as a window; related [[zeron-computer-use-codex]], [[zeron-cu-browser-dialogs]].
