---
name: zeron-worktree-awareness
description: "Chat.work_tree (agent-made worktree attribution, ↑N/✓ badges, footer branch popover) committed 1d52c3285 + 4b086004c local main 2026-11-02 not pushed; settings search-in-sidebar merged bbb8c2ed9 same day; residual fixes 8b9124ac2"
metadata:
  node_type: memory
  type: project
  originSessionId: 05892bf7-ba00-4f2e-a363-c960d37dbf6d
  modified: 2026-11-02T10:59:07.284Z
---

w447 (slices w448-w450). Brief, mockup, report and captures in `.maestro/topic/worktree-awareness/`.

- Engine owner: `crates/engine/src/work_trees.rs`. Attribution comes from completed tool calls in `sessions.rs` `drive_run`: a write under a linked worktree, or a new worktree after an Exec whose command names its folder. The registry row `workTree` is written only when the value changes. diff_sync keys checkout identity on `work_tree.path`.
- Gap found in the Dev proof: diff-sync never watched the main folder when no chat sat there, so a merge done by hand outside Zeron left `↑1` forever. Fixed with `watch_base`, an FsWatch on `<main>/.git` (non-recursive) plus `refs/heads` (recursive), with a 300 ms debounce. The recursive refresh call has to go through a `BoxFuture` (`refresh_boxed`), or tokio::spawn cannot prove Send (an auto-trait cycle).
- The footer's "· removed" suffix must sit inside the footer_label shell (a sibling with ml(-4) overlapped the branch chip); the shell's max_w goes up to 240 when removed.
- Ref popover rows are not in the a11y tree; drive them by typing a filter plus Enter.
- Sidebar card branch text and the sidecar Live state (path, branch; commit line dropped) follow `work_tree` when it is set.
- Residuals fixed 8b9124ac2 (2026-11-02): turn snapshot follows `Chat::work_path()` and a mid-turn worktree takes its HEAD tree as base (`note_turn_moved`); `source_context` is captured from the worktree and re-stamped by `WorkTrees::record`, so the PR watch keys on the worktree branch; Merged needs a reflog `commit`/`cherry-pick`/`revert`/"Merge made by" subject, so a fast-forward stays Fresh. Still open: shell attribution matches folder names by substring.
- `rustfmt --check` on stdin is not a cleanliness test; compare `git show HEAD:f | rustfmt` against HEAD byte for byte.
- A Dev bundle draws no frames while the Mac is locked (`ioreg -n Root -d1 -a | rg -A1 CGSSessionScreenIsLocked`); engine state can still be read with rpc_probe `WatchChats`. rpc_probe needs `env -u ZERON_IPC_TOKEN -u ZERON_IPC_TOKEN_FILE ZERON_DATA_DIR=<bundle data>`, or the bundle answers 401.

**Why:** Reina runs many threads in agent-made worktrees and could not tell where each one works or whether its branch was merged.
**How to apply:** extend `work_trees.rs` for worktree-state work. Do not add new watches in diff_sync. See [[zeron-fork-worktree-and-dev-bundle]].
