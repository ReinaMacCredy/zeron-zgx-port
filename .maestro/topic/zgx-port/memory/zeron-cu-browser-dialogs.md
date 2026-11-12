---
name: zeron-cu-browser-dialogs
description: "Computer-use fix pass for browser dialogs, typeText and createBrowserTab merged to local main 99f33d1d 2026-10-09, not pushed; how Chromium exposes a JS alert to AX, token staleness, and how to live-test it"
metadata:
  node_type: memory
  type: project
  originSessionId: bff1ab93-0f8b-42c0-9da4-93b1bab2d7fd
  modified: 2026-10-09T03:24:53.184Z
---

Merged to local main by fast-forward to 99f33d1d on 2026-10-09; not pushed. The report and run recordings are in `.maestro/topic/computer-use-browser-issues/REPORT.md`. The running app carries the old code until Reina rebuilds, including the bundle's `cua-driver`.

**Facts that cost rounds to find:**
- **Chromium JS alert (Helium) in AX.** The alert is its own top-level `AXWindow` (subrole AXUnknown, AXModal false). Its `AXApplicationDialog` group is also nested inside the browser window's root `AXGroup`, so the browser window's state lists the alert's buttons. The OK button's own `AXParent` chain goes alert window -> application, never through the browser window. The driver proof is `element_in_attached_window` in `platform-macos/src/ax/exact_target.rs`: a bounded search of the target window's subtree for the element's top container. It is admitted for semantic presses only.
- **Driver element tokens die on the next snapshot of the same window.** Two `getAXState` calls in one script make the first read's refs stale (`stale_element_token`).
- **Browser windows have two text fields** (the address bar and the page's field). A window-only typeText used to fall back to a keyboard-focus write that Chromium ignored. The fix resolves the focused field from fresh state.
- **Codex `cua_repl` `getApp` on macOS binds by app only.** With two instances of one bundle it cannot pick the scratch one.
- **Live tests need the right signing identity.** Dev bundle ids do not inherit Accessibility or Screen Recording. Live tests use a release copy re-signed as `sh.zeron.app` with its own data dir and port (recipe in [[zeron-computer-selftest-harness]]), driven by a real Claude chat over rpc_probe. A standalone `cua-driver serve` from the shell has no grant, and its permission gate tries to open System Settings.
- **The driver's stderr is not logged.** Zeron keeps only a 20-line tail. For AX diagnostics, temporarily append to a file in the topic folder.

**Why:** a failed real session on ttgshop.vn (agent left an alert open in Reina's Helium).
**How to apply:** check these before touching computer dialogs, typeText or browser attach. Related: [[zeron-computer-use-codex]].
