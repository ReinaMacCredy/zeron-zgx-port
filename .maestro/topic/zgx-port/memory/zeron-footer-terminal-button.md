---
name: zeron-footer-terminal-button
description: "Terminal toggle at the right end of the session composer footer, merged local main 8b7aeaa4 2026-10-10, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 5f898986-025d-4569-baa3-6cd5723c124e
  modified: 2026-10-10T03:45:40.831Z
---

Reina picked mockup A (2026-10-10): a "Terminal" ghost button at the far right of the session composer footer, after the account usage rings. It dispatches the existing `ToggleTerminal` (Cmd+J bottom drawer). It shows a kbd hint on hover and turns accent with the wash when the drawer is open. Commit 90c2b3b7, merge 8b7aeaa4, not pushed.

- State flows Shell::render_main -> `Pickers::set_terminal_open(Some(open))` on the MAIN composer only. Split partners, sidechats and the PR chat keep `None`, which hides the button, because on the PR route `ToggleTerminal` toggles the PR chat dock instead.
- The composer places the button in the trailing cluster (composer.rs, after `account_usage`), not inside `render_footer`. That makes the "Local checkout"/branch labels truncate sooner on narrow columns.
- Usage-in-footer (account %, like the reference shot) was asked about and not answered; not built.
- Test: shell/navigation_tests.rs `the_footer_terminal_button_toggles_the_drawer`.

**Why:** the user wants a one-click way to open the terminal, as in the reference screenshot.
**How to apply:** for follow-ups (icon-only when narrow, usage in the footer), extend `pickers::terminal_button` and the composer trailing cluster. Related: [[zeron-session-stats-chip]].
