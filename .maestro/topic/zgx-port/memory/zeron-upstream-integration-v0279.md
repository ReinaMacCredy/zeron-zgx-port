---
name: zeron-upstream-integration-v0279
description: "How upstream zeronsh/zeron releases are merged into the fork's local main (integrate/<ver> worktree, 'merge: integrate vX while preserving local UI'), and the standing trade made at v0.2.79: split drag wins over upstream's pin drag on sidebar rows, sidebar_compact defaults off, drafts sit below the pinned shelf"
metadata: 
  node_type: memory
  type: project
  originSessionId: 02ab42d6-055d-41d7-9644-221dfd178f2c
  modified: 2026-09-19T16:07:26.477Z
---

Done 2026-09-19 for v0.2.78+v0.2.79 (merge commit 7887d748 on local main, not pushed;
origin = zeronsh/zeron, so main is always "ahead N" and a merge is pull-side only).

- Pattern (same as 14fffb8a for v0.2.77): `git worktree add .maestro/worktree/integrate-v<ver>
  -b integrate/v<ver>-<date> main`, own CARGO_TARGET_DIR, `git merge --no-commit origin/main`,
  resolve, verify, commit `merge: integrate v<ver> while preserving local UI`, then
  `git merge --ff-only` from the shared checkout. `.maestro/.gitignore` now hides
  `maestro.db*` and `worktree/`; root `.gitignore` hides `xcuserdata/`.
- Conflict hot spots: `shell.rs::render_chat_row` and `render_chat_sidebar`,
  `spaces.rs::sidebar_visible_order`/`render_active_rows`, engine `rpc.rs` SetChatConfig
  (local has a `note` field + switch path) and `sessions.rs::drive_run` (local prompt wrap
  runs first, upstream's Cursor unstarted-history bridge after). Rebuilding
  `render_chat_row` from upstream's body plus local additions (harnesses Vec, created_by,
  expired, unsent pen, split drag) was faster than hunk-by-hunk.
- Standing decisions: gpui allows ONE `on_drag` per element (debug_assert), and the split
  view is only reachable by dragging a sidebar row, so `split_drag` wins on every
  non-archived row and upstream's pin drag (`SidebarSessionDrag`) only attaches where the
  split drag does not; three upstream `pinned_session_tests` are `#[ignore]`d for that
  reason. `sidebar_compact` defaults to false on the fork (upstream: true). Draft rows are
  spliced at `pinned_count`; only regular groups run `nest_linked_chats`.
- Known-failing at base on this Mac (reproduced at 21192ac0): codex approval x2 +
  pagination, `shell_env` hang fallback; `local_first` shutdown and
  `zeron-preview --test leak` hang/fail only while a Zeron app has the checkout open (leak
  sat 19 min on one loopback connection; kill it, run from /tmp). `cargo test --workspace`
  needs `--no-fail-fast` or it stops at the first failing binary.

**Why:** the next upstream release will hit the same files and the same drag/pin fork;
re-deriving the trade or the base-failure list costs an hour each time.

**How to apply:** follow the worktree pattern, keep the split-drag rule unless the split
zones learn to accept the pin payload, and compare failures against the list above before
bisecting. See [[zeron-fork-worktree-and-dev-bundle]] and [[zeron-fork-fmt-and-test-gotchas]].
