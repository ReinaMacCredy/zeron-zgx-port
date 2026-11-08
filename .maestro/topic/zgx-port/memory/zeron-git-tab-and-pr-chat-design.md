---
name: zeron-git-tab-and-pr-chat-design
description: Git tab (graph, stage, commit, AI message, discard/stash, push/PR, commit detail) and PR-page mini chat BUILT 2026-10-05, local main dc839995 after review fixes, not pushed; slice reports in tmp/*-report.md
metadata:
  node_type: memory
  type: project
  originSessionId: 5878ff13-72f5-4876-9bb9-c791c183edf3
  modified: 2026-10-05T03:37:30.886Z
---

Reina asked (2026-10-05) for a Git graph/commit surface with model-generated commit messages and a mini chat on the Pull Requests page; designed as HTML mocks first (`docs/research/git-graph/demo.html`, `docs/research/pr-chat/demo.html`, untracked).

Locked:
- Git lives as a second tab on the PR page: `Pull Requests | Git`, one shared project picker; commit panel on the RIGHT (not bottom dock). Checkout picker lists main checkout + agent-thread worktrees. Branch refs with a PR get a badge that jumps to the PR tab; commit on a branch without a PR offers a "Push + tạo PR" card (runs only on click).
- AI commit message = one-shot throwaway model run like `crates/engine/src/titles.rs` TitleGenerator, input staged diff + last 20 subjects, only fills the box, never commits.
- Commit message instruction is a user-editable Settings field (Settings > Git > Commit message), default short: "Write a short commit message for this staged diff."; default model set there (Haiku 4.5), the chip beside the button overrides per commit only.
- Git extras all locked in: Push/Pull (push confirms), Stash (stash all + list with Pop/Delete), per-file Discard with confirm, diff-on-click inline in the panel.
- Chat history is a setting: Keep per PR (default, sessions menu + bubble count on PR rows) or Fresh every time.
- All of these live in a NEW Settings section `Source Control` (add to SettingsSection in crates/ui/src/shell.rs): commit instruction + presets, default commit model, mini chat style, chat history. In-place entry points (model menu in the Git tab) deep-link to the same values.
- Build plan: tmp/git-tab-pr-chat-plan.md (S0 seams + S1 settings, then Track A git A1-A7 and Track B chat B1-B5). Reina resolved: mini chat forced to Ask mode; chat-session index device-local in UiSettings; git writes while an agent runs = Settings policy (SafeOnly default / BlockAll / AllowAll); English UI copy.
- PR mini chat: styles Floating (default) and Bottom bar, chosen in Settings > Pull Requests > Mini chat; backed by the existing side-chat system (`crates/ui/src/shell/side_chats.rs`); GitHub writes appear as suggestion cards that run only on click.

Existing code to build on: `crates/ui/src/history.rs` already has the lane graph + paging, `GitHistoryCommit.parent_shas` exists; no stage/commit write RPC exists in the engine yet.

Status 2026-10-05: all slices S0, S1, A1-A7, B1-B5 merged to local main (last b33f570f), not pushed; per-slice reports tmp/{s0,s1,a1..a7,b1..b5}-report.md. Scratch git lab /tmp/gitlab-lab (bare remote.git + repo). Gotchas found: GIT_LITERAL_PATHSPECS breaks `git stash push -u` (untracked left on disk); working-tree revision must include size+mtime; GetCheckoutDiff overflowed the debug worker stack (moved to its own task, 3a193d0d); harness title entry forces the title system prompt, so commit messages use a separate one-shot path. Never live-run `gh pr create`; fake gh only. Not live-verified: card buttons, promote, Esc paths, busy-policy banners with a running agent, release builds, remote devices.

Overnight 2026-10-05/06: 4-lens review (tmp/review/*.md) -> 33 findings all confirmed and fixed (fix-*-report.md), plus push opt-in and A8 (dashed Uncommitted row, tab counts, narrow bar); local main dc839995, not pushed. Decisions to remember: push follows push.default=simple and the Git tab publishes a branch under its own name with setUpstream (never onto a differently named upstream); PR mini chat allows only Claude Code + Codex (Pi/Cursor ignore permission mode, OpenCode depends on its own config); only Fresh-created chats auto-delete; Escape on the Git tab closes the tab's open thing first.

**Why:** later sessions must not re-ask placement or rebuild the graph from scratch.
**How to apply:** build after the PR filter/scroll branch (fix/pr-filter-scroll) lands, since both touch `crates/ui/src/pull_requests.rs`. Related [[zeron-pr-page]].
