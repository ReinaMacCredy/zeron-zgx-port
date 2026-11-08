---
name: zeron-cu-hardening
description: "Second computer-use pass (branch fix/cu-hardening, 2026-10-09): cold-start budget, ref rebinding rules, Helium page tool, DOM route for signed-in tabs; non-obvious driver/macOS facts"
metadata:
  node_type: memory
  type: project
  originSessionId: bff1ab93-0f8b-42c0-9da4-93b1bab2d7fd
  modified: 2026-10-09T09:32:54.579Z
---

Merged to local main 5c09ce67 2026-10-09 (ff), not pushed; /Applications/Zeron.app rebuilt from 5c09ce67 the same day (staging ~/.zeron/app-staging/Zeron-0.2.107-5c09ce67.app, swap /tmp/zeron-tools/swap-relaunch-5c09ce67.sh, result in /tmp/zeron-relaunch.log); merged worktrees removed, SHAs in .maestro/topic/computer-use-hardening/removed-worktrees.txt; integrate-v0296 kept (uncommitted side-chat icon edit not in main); demo4 built the 30M PC with 0 host-call failures. Report: `.maestro/topic/computer-use-hardening/REPORT.md`. Follows [[zeron-cu-browser-dialogs]].

**Facts that cost live rounds:**
- **The first call pays for starting the driver.** The engine's 35 s request clock includes the lazy driver start (spawn, handshake, session; inner limits ~70 s). Calls get 80 s until the host answers once.
- **Every `get_window_state` expires the window's previous tokens.** The post-action re-read used to rebind only 60 refs, so later refs went stale.
- **Ref identity is (window, role, label, ordinal).** Among same-label siblings an ordinal shift silently moves a number to another control: a tab's Close took a gone popup's Close and the click closed the window. Same-label refs now require the same frame to be reused or rebound.
- **Browser stills break page refs.** `get_browser_state` with a screenshot takes a snapshot and expires the agent's page refs, so the live preview broke refs between calls. Use `screenshot_only`.
- **Trusted CDP input raises a standalone browser's window.** The driver refuses it in the background, so signed-in tabs need `input_route: "dom_event"` for click, type and Enter (Enter was added to the DOM route).
- **Browser action refusals come back as `effect: "refused"`, not `status: "refused"`.** The prelude must check both, or a refused click reads as success.
- **Helium setup page.** Helium uses Chrome's `chrome://inspect` labels, but the omnibox shows `helium://inspect/#remote-debugging`. Its "Allow remote debugging?" sheet has Allow / Cancel / Turn off in settings.
- **The consent sheet is listed twice.** It is reached both as a window child and as a top-level child. Dedupe with CFEqual.
- **Window sharing flicker.** While a window is captured, macOS swaps its traffic-light buttons for a "Window sharing" menu button.
- **QuickJS dead names.** A failed top-level `let` leaves its name uninitialized for the whole chat, so top-level declarations are rewritten to `var`.
- **`computer_input_paused` is not a hang.** Live runs stall with it while Reina uses the Mac.
- **A takeover used to outlive a window switch.** The host keyed takeovers per task and cleared them only on a re-read of the touched window, so one touch of Reina's Helium blocked a chat's scratch window for 7 minutes (demo3). Now only actions aimed at the touched pid are refused (`State::task_takeover`). The host logs `computer_physical_input` only when a pause starts, so one log line does not mean one input.
- **`getApp(name)` with twins.** It took the first running instance (Reina's). It now refuses and lists window ids.
- **Harness that worked.** A `target/selftest-demo` re-signed `sh.zeron.app` copy on port 49911, `newchat.py` plus `auto_allow.py` (scoped to the scratch pid), and scratch Helium profiles. Never let an approver answer for pid 814, Reina's real Helium.
