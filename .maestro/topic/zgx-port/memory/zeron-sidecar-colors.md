---
name: zeron-sidecar-colors
description: Sidecar status/value colors (mockup A) merged local main 45845be8 2026-10-16 not pushed; chat_status_tone shared with sidebar; action status via project_action_tabs
metadata:
  node_type: memory
  type: project
  originSessionId: 0186ee33-b294-44a1-a01e-c1c2be3a97e9
  modified: 2026-10-16T11:51:32.715Z
---

Reina picked mockup A (color only on values/status, icons stay neutral) on 2026-10-16. Merged to local main 45845be8 by fast-forward, not pushed.

- `chat_status_tone(ChatIndicator, &Theme)` in shell.rs is the one status->(label, icon, color) map; sidebar card and sidecar sidechat rows both use it.
- Action Running/Done/Failed: `Shell.project_action_tabs` maps (chat id, action id) -> drawer tab key, recorded in `run_project_action`; state comes from `TerminalPanel::exit_codes`. Matching by tab title would break, since `display_title` swaps in the OSC title.
- Neither terminal panel (drawer, right pane) was observed by Shell before; `observe_terminal_exits` notifies only when exit codes change (the panel notifies on every output chunk).
- Usage uses `accounts::usage_color` (accent at normal level, pink on Reina's theme) plus a 36px meter; branch label violet c4b4ff/7f22fe; instructions file in theme.warning.
- Proof gap: prod data had only Expired sidechats, so Done/Working colors on screen are covered by tests (sidechat_rows_carry_the_sidebar_status, actions test), not a screenshot.
- `asset_http::...follows_redirects` failed once in a full run and passed alone: flaky local-socket test.

Related: [[zeron-astra-sidecar]], [[zeron-sidebar-inbox-design]]
