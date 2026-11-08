---
name: zeron-pinned-summary-merged-card
description: "Pinned summary card regrouped Synara-style (Environment / Threads / Sources / Project + usage footer), merged to local main 2d03935e on 2026-09-22, not pushed; what was deferred (Repository slug, Open in editor, Commit, Notepad), where the data comes from, and that on-disk fold persistence was not observed in the Dev bundle (one contradictory write), only in tests"
metadata: 
  node_type: memory
  type: project
  originSessionId: ed3968cf-6a9e-42d4-a6a4-57d7253e6a7d
  modified: 2026-09-22T06:12:37.440Z
---

2026-09-22: `crates/ui/src/shell/summary.rs` rewritten from Outputs/Sidechats/Subagents/Sources
into Environment (Changes with working-tree counts, Local Servers unfolding to the browser tabs,
branch + short head sha) / Sidechats (+ New sidechat) / Subagents (Reina rejected the merged Threads group, split back at the follow-up commit) / Sources / Project
(instructions file, open File surfaces) / footer (View all + the chat harness's most-used usage
window). Folds persist in `UiSettings.summary_collapsed`. Merged to local main at 2d03935e, NOT
pushed. Research demo with the old-vs-new mapping: `docs/research/pinned-summary/synara-env.html`
(untracked).

- Changes counts come from a `Changes` entity's watch (`working_tree_counts`), so they only show
  once a Diff tab exists; the row itself opens one (`focus_changes`). The diff watch lives in the
  Changes entity, not in AppState.
- Instructions file: `WorkspaceFilesClient::read_file("AGENTS.md" | "CLAUDE.md")` relative to the
  checkout root (engine resolves chat cwd -> checkout), probed each time the card opens, cached in
  `Shell::summary_instructions`. Works for remote chats too (relay-forwarded).
- Deferred, need engine work: Repository slug (`parse_github_remote` exists in
  `engine/src/repos.rs` but only for commit-author lookup; expose on `Space`), Open in VS Code
  (needs a device-side RPC), Commit (no git write action in the UI; Push deliberately dropped per
  fork rule), Notepad (persist decision open).
- Proof path: `ZERON_OPEN_DIALOG=summary` + `ZERON_IPC_PORT=27654` (prod engine) shows real data
  in a Dev bundle. The first two guarded CGEvent clicks after boot landed (Local Servers unfold,
  Threads fold); later clicks found the card already closed (unexplained, `(unverified)` whether
  `open <app>` re-activation closes it). One contradictory write was seen: Threads visibly folded
  at 13:02:32, then ui-settings.json was written at 13:02:38 with `summaryCollapsed: []` and
  `filesTreeSidebarHidden` flipped; also a Diff tab and an AGENTS.md file surface appeared that no
  click asked for. Fold persistence is covered by the in-process gpui test
  `summary_fold_regressions` (settings store init like tabs.rs `strip_regressions`) and
  `settings::tests::round_trip`, NOT observed on disk in the bundle.
- `rustfmt --edition 2024 crates/ui/src/shell.rs` reformats every `shell/*.rs` child module
  (tabs.rs got 294 lines); format child files individually and restore tabs.rs from `git show`.

**Why:** the card is now the "where is this session" surface; the deferred rows are the natural
next slices and each needs a proto/engine change, not UI.

**How to apply:** for the next slice pick one deferred row, add its RPC, and drop it into the
matching section (Repository + Open in editor -> Project; Commit -> Environment). See
[[zeron-fork-worktree-and-dev-bundle]] for the bundle and merge-gate routine.
