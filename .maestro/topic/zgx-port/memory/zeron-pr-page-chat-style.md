---
name: zeron-pr-page-chat-style
description: "PR/Git page now renders in the chat column (sidebar kept, strip tab, right pane allowed) plus Pull Requests/Git right-pane surfaces and Zeron pack header icons; merged local main 4720c210 2026-10-07, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: a096c9a2-1158-4a27-b883-65075850fab9
  modified: 2026-10-07T06:35:23.414Z
---

Merged to local main 4720c210 on 2026-10-07 (w178), not pushed. Supersedes the full-window takeover in [[zeron-pr-page]] and decision d77 (PR page vs thread-side panel).

- `PullRequestsPage` has `PageMode::{Page, Surface(PageTab)}` and `set_layout_width` (the host passes the column/pane width; window width only as fallback). Below 760px: PR detail replaces the list, Git stacks the commit panel over the graph (`GitTab::set_compact`).
- A Surface instance pins its tab in memory; `update_prefs` writes back the stored tab so a pane Git surface never flips the page's tab.
- Shell: `Route::PullRequests` renders through the chat layout (`render_pull_requests_column`), split/sidecar off on that route; `pull_requests_tab_open` drives the strip tab; `sync_pull_requests_visibility` / `sync_pull_request_surfaces` run each frame so hidden pages stop polling. `RightSurface::{PullRequests, Git}` with `Shell::pr_surfaces`.
- Capture knob: `ZERON_OPEN_DIALOG=pr-surface|git-surface` (with `ZERON_OPEN_ROUTE=pull-requests[/git]` and `ZERON_OPEN_CHAT`). Raw `target/debug/zeron` with its own ZERON_DATA_DIR/IPC port worked for proofs; `screencapture -l <winid>` picks the window with height > 500.
- Gotchas: rustfmt on shell.rs reformats child modules and the base is not fmt-clean; strip churn with `git merge-file -p <mine_fmt> <head_fmt> <head>`. gpui `flex_shrink` takes an f32. Clicking right after a sidebar toggle in gpui tests misses (tween moves the target between down and up): settle `tween_active` first.

**Why:** next PR/Git page or right-pane surface change needs these seams.
**How to apply:** new pane surfaces go in both the empty picker and the `+` menu (right_plus); Git surfaces gate on `git_surfaces` (git space + active chat).
