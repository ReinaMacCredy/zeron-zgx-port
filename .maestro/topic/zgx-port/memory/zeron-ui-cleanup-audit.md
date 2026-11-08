---
name: zeron-ui-cleanup-audit
description: "2026-11-01 safe-cleanup pass after the UI refactors, 25 commits fast-forwarded to local main 3c95bc3e7, not pushed; open item and the fork-vs-upstream deletion rule"
metadata:
  node_type: memory
  type: project
  originSessionId: 71013f97-69f0-473c-a519-476283418dd7
  modified: 2026-10-31T20:56:08.467Z
---

The dead-code cleanup after the answer-pill, UX-bloat and triage refactors landed on local main 3c95bc3e7 on 2026-11-01. It was a fast-forward from 0bc3593dd: 64 files, +336 / -1315, not pushed. Notes, the scope and per-batch reports are in `.maestro/topic/cleanup-audit/` (SCOPE.md, batch1-5.md).

Still open for Reina: item 1, the git-history PR badges (`set_ref_badges`). It lost its caller in upstream merge 9a913030b and was left in place.

Rule that made the scope safe: delete a symbol only when a fork commit removed its last caller, or when it was born in the fork and never called. If the caller went in an upstream merge, the symbol stays, because the next integration would conflict or bring it back.

**Why:** Deleting upstream-born code in a fork turns every later `integrate/vX` merge into a conflict.

**How to apply:** For each dead candidate, find the commit that removed its last caller (`git log -S`). If that commit came in through an upstream merge, leave the symbol and only flag it.

Dead-code finder that worked: temporarily switch `pub mod` to `pub(crate) mod` in `crates/ui/src/lib.rs` (except `appshots`), then run `cargo check` plain and with `--profile test`. Rustc groups its warnings differently between the two profiles, so judge each candidate from the code, not from a diff of the warning lists.

Failures that already happen at base, so they are not regressions:
- mobile `whats_new_has_features` (the 0.2.131 entry has no static hero);
- harness acp `all_acp_harnesses_use_project_scoped_session_command_updates`;
- harness claude `shared_skill_colliding_with_builtin_keeps_file_delivery`;
- the `--all-features` examples build (duplicate `fixture_open_browser`).

Not done yet:
- `/config` does not open under the mock harness, so `claude-config-panel.jpg` was not recaptured.
- `sessions-sidebar.md:23` still says "bot icon" while the row draws "● N".

Related: [[zeron-answer-pill]], [[zeron-ux-bloat-audit]].
