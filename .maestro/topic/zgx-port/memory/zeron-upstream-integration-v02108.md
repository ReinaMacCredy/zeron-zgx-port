---
name: zeron-upstream-integration-v02108
description: "v0.2.108 + PR page redesign fast-forwarded to local main ab3b18a5 2026-10-11, not pushed; upstream PR page won, fork Git tab/actions/AI chat ported onto it, D1-D12 in .maestro/topic/integrate-v0108/DECISIONS.md"
metadata:
  node_type: memory
  type: project
  originSessionId: 80d46764-f954-4ba7-9b5a-c99450c1c2bd
  modified: 2026-10-11T04:06:40.230Z
---

origin v0.2.108 (344436ef) merged on integrate/v0.2.108, then 11 follow-up branches, fast-forwarded to local main ab3b18a5 on 2026-10-11. Not pushed. Gate on main: touched crates build, zeron-ui lib 2590 ok.

Owner decisions D1-D12 (full text in .maestro/topic/integrate-v0108/DECISIONS.md, reports phase-a..k):
- Upstream's PR page (board, pull_request_*.rs, upstream ChangeRequest types/RPCs) is the base. Fork PR page, right-pane PR/Git surfaces, Create PR were dropped.
- Ported onto it: Git tab (pull_requests/git.rs), PR actions (source_control_actions.rs + pull_request_actions.rs: merge, labels, reviewers, review, thread reply/resolve), PR AI chat (pull_request_chat.rs + shell/pr_chat.rs).
- Bottom UI: [PRs | Git] dock; PR tabs in a slim pill above it with a tuck arrow (tuck not persisted, any PR click untucks); AI orb (D6) and Git commit orb (D8, commit glyph) via dock_orb.rs; composers float as one card, orb toggles.
- Page opens as full board; split list|detail only on click; ✕/Esc closes (D11).
- Git sidebar removed: history full width, commit composer behind the orb.
- Owner kept the dock centred on the page in the split (not under the detail pane).

Engine tests: 6 failures all pre-existing on main or inherited from upstream (engine-tests-verdict.md); mcp_standalone_smoke example still base-red.
Gotchas: disk hit ENOSPC mid-run with ~10 worktrees; remove merged worktrees as you go. ZERON_OPEN_ROUTE=pull-requests used for captures confused the owner ("why does it open on PRs"): relaunch Dev bundles plainly after captures.

**How to apply:** next integration (v0.2.111: tabbed cmd+K #856, session card + folder-tree titlebar toggles, shared-width panels #677) starts from main ab3b18a5 and keeps these seams. Related: [[zeron-upstream-integration-v02107]], [[zeron-pr-page-chat-style]] (superseded).
