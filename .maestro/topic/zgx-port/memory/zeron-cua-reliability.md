---
name: zeron-cua-reliability
description: cua reliability F1-F5 + follow-ups + Codex-parity loop (fix/cua-select-open 2026-10-13); Chromium AX quirks incl. background-window limits; selftest needs open -n to send keys
metadata:
  node_type: memory
  type: project
  originSessionId: 06a8dd2a-89f6-4500-9d8c-e3295bb0cf21
  modified: 2026-10-13T13:57:58.678Z
---

F1-F5 computer (cua) reliability work merged to local main 3f302b99 on 2026-10-13, not pushed. A later autonomous loop vs Codex added branch fix/cua-select-open (EUI/AXPress readiness, select repeat, below-fold nodes, page-unit scroll, rich-editor key typing). Report: `.maestro/topic/cua-reliability/report.md`.

Non-obvious Chromium/macOS facts found the hard way:
- Off-screen web AX nodes report a zero-size rect clamped to the viewport edge, so how far off-screen a node is cannot be known from AX. Codex keeps about 2 viewports of neighbors anyway (by document order).
- Chrome 154: writing `AXEnhancedUserInterface` returns kAXErrorNotImplemented but applies; web controls advertise AXPress only about 2 s after enablement and AXPress is inert before that.
- An open native `<select>` menu hangs off the page's `AXScrollArea`; pressing a retained item of a closed select clears the selection.
- AXPress on a web node focuses it first, so react-select options (close on blur) need a real pointer click in the foreground.
- Background Chrome window (not frontmost): no focus events fire; AXPress-routed clicks and keys land, but forced pointer clicks (react-select options) deliver no DOM events, and react-select only opens via `Down`. Codex fails the same way. Earlier tests ran with Chrome frontmost because `open -na` activates it; the harness now uses `open -g` and hands focus back.
- AXValue and AXSelectedText writes into a contenteditable fire no beforeinput/input; `<input>`/`<textarea>` get one input event. `AXInvalid` is in the attribute-name list only for form controls (and aria-invalid editors), though a direct read answers on every node.
- A page that rewrites `document.title` changes its web area's label, part of the ref identity, so a held web-area ref goes stale.
- A re-signed selftest copy of Zeron.app delivers background keys only when started through LaunchServices (`open -n -a <copy> --env ...`).
- Chromium exposes no page-loading state through AX; a read right after a submit can show the old page.
- Wikipedia Special:Search has two "Search" buttons; the first belongs to the header form.

**Why:** these drove the fixes and explain which failures are platform limits rather than bugs.
**How to apply:** check these first when web AX numbering, culling, select menus, typing events or background input misbehave; test with Chrome in the background. Related: [[zeron-cu-hardening]], [[zeron-computer-use-codex]].
