---
name: zeron-sidecar-terminal-dock
description: "Terminal dock runs under the sidecar (Reina picked mockup A over rail-collapse), d8404229 local main 2026-10-10 not pushed; knob ZERON_OPEN_DIALOG=sidecar-terminal"
metadata:
  node_type: memory
  type: project
  originSessionId: 135bdac7-9e1c-43d5-a256-367349b6f727
  modified: 2026-10-10T05:57:55.811Z
---

2026-10-10: with the sidecar open, the Cmd+J terminal dock used to be clipped to the chat column while the sidecar ran full height beside it. Reina chose mockup A (the dock spans chat + sidecar, and the sidecar ends at the dock's top) over B (the sidecar collapses to the rail while the terminal is open). Fast-forwarded to local main at d8404229, not pushed.

- The dock stays inside `render_main`'s bottom chrome stack, because the composer/terminal shared-height machinery in `terminal/dock.rs` depends on it. `render_terminal_container` wraps it in `mr(-sidecar_width)`. `render_sidecar` wraps its root in `dock::above_terminal`, so it shortens on the same frame as the dock tween.
- `render_main` gained a `sidecar_width` param (tests pass 0). Test: navigation_tests `the_terminal_dock_runs_under_the_sidecar` (host `setup_with_sidecar`), selector `terminal-dock`.
- rustfmt on shell.rs follows `mod` decls and reformats tabs/spaces/pull_requests plus unrelated shell.rs hunks; hand-format instead. See [[zeron-fork-fmt-and-test-gotchas]].

**Why:** Reina reported that the sidecar crowded out the terminal.
**How to apply:** if the dock ever moves out of the main column, drop the negative margin and the `above_terminal` wrapper together. Related: [[zeron-astra-sidecar]], [[zeron-footer-terminal-button]].
