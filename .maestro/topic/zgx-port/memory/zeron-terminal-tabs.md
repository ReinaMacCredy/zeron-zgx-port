---
name: zeron-terminal-tabs
description: "Full-terminal titlebar tabs (shell/Claude Code/Codex) + Terminal background setting, merged local main 1a157469 2026-10-10 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 6304d0b3-fce8-435c-aab9-8dcc319bb2a7
  modified: 2026-10-10T09:02:33.736Z
---

Terminal tabs (bundle terminal-tabs, w198-w202, d106-d110) merged to local main as 1a157469 (branch commit 54a67d25) on 2026-10-10. Not pushed.

- Tab ids are `term:<engine terminal id>`, engine scope chatId `"term"`, `Route::Terminal`; code in `crates/ui/src/shell/terminal_tabs.rs`.
- The main column owns a separate `TerminalPanel` (`new_scoped`), because one panel has a single geometry.
- Tab ✕ detaches; sidebar ✕ kills; closing an exited tab kills.
- `terminals_synced` gates pruning of stored `open_tabs` until ListTerminals answers.
- `UiSettings.terminal_background` {SameAsChat | Custom | Off}.
- Capture knobs: `ZERON_OPEN_DIALOG=terminal|terminal-claude|terminal-codex|new-tab-menu`.
- Gotcha: launch Dev bundles with `env -i` when proving CLIs, or Claude Code inherits CLAUDE_* from this session and warns "Transcript saving is off".
- Gotcha: shell tests that count engine RPC requests must set `shell.terminals_synced = true`, or they also receive the boot ListTerminals call.
- Gotcha: zeron `computer` tool scroll works on Dev bundles (getApp by bundle id `sh.zeron.app.devN`, scroll by `[x,y]`), unlike CGEvent typing.

Related: [[zeron-sidecar-terminal-dock]], [[zeron-footer-terminal-button]].
