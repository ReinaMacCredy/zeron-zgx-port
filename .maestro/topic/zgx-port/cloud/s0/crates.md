## Root crates (Lead, run alone, CARGO_TARGET_DIR=/opt/engmini/target)

| Test | At HEAD (5e362b5) alone | At 5d6c083fa | Verdict |
|---|---|---|---|
| `zeron-client auth::tests::refresh_is_single_flight_and_reported` | green 4 of 4 | not run (green at HEAD; `crates/client/src/auth.rs` byte-identical) | flake under the lane's parallel load, not the merge |
| `zeron-engine diff_sync::turn_snapshot::tests::snapshot_writes_nothing_into_the_checkout_object_database` | green | not run | load flake |
| `zeron-engine plugins::git_service_tests::a_linked_worktree_is_told_of_its_own_branch_and_index` | green | not run | load flake |
| `zeron-engine plugins::tests::plugins_watcher_re_signs_own_plugin_on_save` | green | not run | load flake |
| `zeron-engine --test agent_context_budget` | red: toolListJsonBytes 56160 / deferredNamesBytes 1305 against committed 55063 / 1309 | red, the same numbers | pre-existing on main (stale budget JSON), not the merge; re-bless is a reviewed change left to Reina |
