---
name: zeron-upstream-integration-v02102
description: "v0.2.102 upstream merge landed on local main by fast-forward to 9fb73e37 2026-10-03 (not pushed); settings merge_changes replaces sync_independent_settings, harness_locked -> harness_is_committed, inline rename surface rule"
metadata:
  node_type: memory
  type: project
  originSessionId: a1f187a3-db9b-4f45-a241-97ed9d299c99
  modified: 2026-10-03T08:54:04.246Z
---

Worktree `integrate-v0102` cut from main ddae47cd, merged origin/main 9e1a1115 (v0.2.102 + 25, 39 commits) as b0c206e2, test fix 9fb73e37, fast-forwarded onto local main; worktree and branch removed. Not pushed.

Trades:
1. Upstream #591 replaced the per-field `sync_independent_settings` allowlist with `UiSettings::merge_changes` (three-way, exhaustive destructure) + `Shell::pull_settings`. Fork-only fields were added to the merge list; a new UiSettings field now fails to compile until listed there. This retires the old gotcha in [[zeron-shell-settings-allowlist]].
2. Upstream #749 compact picker browses all providers: `harness_locked` mapped to the fork's `harness_is_committed` (committed chat = one-provider rail, viewed_harness still browses).
3. Upstream #751 inline rename replaced the rename dialog. Fork lists every chat in the sidebar, so rename uses the sidebar row unless the chat's `created_by_chat_id` parent is active with the explorer footer visible. `sidebar_group_key` carries the fork's "no ByProject header under a space filter" rule, which also shapes `reveal_sidebar_chat`. Archived list drops upstream's parent filter.
4. Upstream #706 MCP device/project create: modules + docs/mcp.md stay deleted (standing trade), its device_routing test `mcp_standalone_session_executes_on_the_selected_device` removed. Device selection for fork create_thread not ported.
5. Composer: upstream async `stage_in_background` (BMP->PNG #739) syncs draft_store when the key is current; dictation (#591) coexists with draft_store, presence observer, computer strip; todo panel (#707) sits after the background corner.
6. Scripts: run-macos-dev uses upstream cargo-metadata TARGET_DIR + fork cua-driver; app signed with dist/macos/Dictation.entitlements.

Base/flaky failures seen: harness opencode stalled_prompt, acp project_scoped, codex approval x2 (known); new upstream `executable::version_probe_bounds_hangs_and_rejects_nonzero` fails under suite load (3s bound), passes alone.

**How to apply:** next integration starts from main and reuses these seams plus [[zeron-upstream-integration-v02101]].
