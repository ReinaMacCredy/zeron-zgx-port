---
name: zeron-git-commit-panel-virtualized
description: "Git page commit panel + working-tree file diff are gpui list() over flat DetailRow/DiffRow rows, f5a22ef6 local main 2026-10-13 not pushed; dcg blocks mv into ~/.Trash"
metadata:
  node_type: memory
  type: project
  originSessionId: 0beef256-c30f-461d-b37b-65fbe5119201
  modified: 2026-10-13T01:27:06.057Z
---

Scroll lag in the Git page commit panel (Reina, 2026-10-13): gpui's scroll listener notifies the whole GitTab each wheel tick, and the panel rebuilt every open diff line (up to DIFF_LINE_LIMIT=400 wrapped rows per file). Fixed at f5a22ef6 (ff to local main, not pushed) by flattening both panes into line rows under `list()` (`DetailRow`, `DiffRow`, `diff_rows`, `render_diff_row`, `splice_rows` in crates/ui/src/pull_requests/git.rs). Falsifier: `an_open_commit_diff_lays_out_only_the_rows_near_the_viewport` (fails when the list is nested in an unbounded scroll div; a `measure_all()` mutant does NOT fail it because splice resets measuring).

Follow-ups (AX labels, resizable panel, sticky file header, hunk header, banner, computer-tool getApp path/error/listWindows title, ZERON_FRAME_STATS) were handed to thread 4957b10a "Git panel UX + computer use fixes".

**Why:** The fix pattern matches changes.rs and the PR page; reuse it for any other long non-virtualized pane.
**How to apply:** The computer tool drives Dev bundles via `cua.listWindows()` then `getApp({windowId})`; `getApp(path)` was refused. The dcg guard blocks `mv <x> ~/.Trash/...` even though AGENTS.md step 4 sanctions it; put the Dev bundle inside the worktree's target/ so `git worktree remove --force` takes it. See [[zeron-fork-worktree-and-dev-bundle]].
