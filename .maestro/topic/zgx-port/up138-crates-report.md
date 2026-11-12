# up138 merge, root workspace half: report

Worktree `.maestro/worktree/up138` (branch `up138`), merge of `origin/main` (`accccc852`, v0.2.138) into `main`, base `cb5f813bb`. Owned paths only: `Cargo.toml`, `Cargo.lock`, `crates/**`, `apps/ios/**`, `apps/android/**`. Nothing committed, aborted, stashed, reset or checked out. Every path below is staged with `git add <path>` (deleted ones with `git rm <path>`); no `UU`/`DU` is left outside `apps/zgx/**`.

## Decisions to look at first

1. **Version stays 0.2.132 (ours), not upstream's 0.2.138.** The base had 0.2.136; the fork moved it back to 0.2.132 at the v0.2.136 merge (memory note: "Cargo stays 0.2.132, so the 0.2.137 entry is hidden until a bump"), and AGENTS.md forbids a version bump without Reina's approval. That counts as a fork reason under the brief's rule. To flip it: change one line in `Cargo.toml`, and the `zeron-*` `version = "0.2.132"` entries in `Cargo.lock` re-resolve on the next build.
2. **Fork's parked "held by subagents" Working vs upstream's Waiting.** Both now say "the turn ended but background work is still running". Both are kept. Where upstream's applies (a runtime that wakes its agent: Claude Code, Muse, with agents/processes it waits on), upstream wins: the turn parks into a `ParkedWait` (Idle + `waiting`), and the fork's re-publish of Working while subagents live is skipped while a `ParkedWait` holds (`idle_since.is_some() && wait.is_none()` in `drive_run`). Everywhere else the fork's hold works as before. The fork's other subagent path, the last tagged subagent settling (`live_subagents.remove(..) && is_empty()`), only restarts the idle clock and marks no completion, so it cannot end a wait early. Related: `zeron_proto::background::sidebar_ring` now also shows the idle background ring for a Waiting chat. Without that, a Waiting chat with background tasks lost the ring it showed as Idle before the merge.
3. **Waiting is shown as "Working"** in every fork-only label and switch (gpui shell tone and switcher, `chat_mentions`, the doc tree, Android, iOS Live Activity, the MCP `status_of`). This follows upstream's own final gpui rule (cbb8ab416 "Waiting wears working's ring").
4. **iOS: upstream's Activity mode was added beside the fork's front page** (Organize/Sort/Inbox, Settled shelf, PR row, Today). Activity is upstream's opt-in toggle (`activityOn`), so the two coexist. Not built (see below).

## Per conflicted file

Legend: ours = local `main`, theirs = upstream.

### Root
- `Cargo.toml`: ours (version, see Decision 1).
- `Cargo.lock`: started from `main`'s lock, and `cargo build` re-resolved it. The only change is `libc` added to `zeron-update` (upstream's new `cfg(unix)` dependency). No other versions changed. Upstream's lock diff was only version bumps plus that `libc` line.

### proto
- `entities.rs`: union. `ChildRoute` keeps ours (`table`, `reason`, `resets_at`, `wait_until`). Upstream's `ChatSleep`/`SleepState` added. `sleep: Option<ChatSleep>` appended to our `Chat`; upstream's `parent_chat_id`/`child_kind` were not reintroduced (the fork replaced them with `sidechat_source_chat_id`/`created_by_chat_id`/`delegation`). `Session` keeps `compact_plan` plus upstream's `waiting`, `SessionWaiting`, `WaitingOn`, `WaitingKind`.
- Not conflicted, but needed to compile: `background.rs` (Waiting -> `RunState::Working`; `sidebar_ring`'s idle arm includes Waiting; fixture), `chat_mentions.rs` (Waiting -> "Working").

### doc
- `workspace.rs`: union. The raw chat row keeps our fields and gains upstream's `sleep_until`/`slept_at`/`sleep_woke_at` -> `Chat.sleep`. The raw session gains `waiting`. Fixtures are ours plus `sleep`/`waiting`.
- `registry/tests.rs`: ours plus `sleep: None`.
- Not conflicted, but needed to compile: `tree.rs` (Waiting reads Working / `TreeStatus::Running`).

### harness
- `lib.rs`: union. Ours `compacts_in_place`/`compaction_keeps_last_reply`/`compaction_summary` plus upstream's `steer_stops_tool`. Added `ToolServer::waits_on_background()` (reads `McpServer::WAITS_ON_BACKGROUND_ENV`) next to the existing `side_chats_only()`.
- `claude/mod.rs`: imports are ours. Upstream's `build_command` was dropped because the fork's `Launcher` replaced it. Upstream's `WAIT_ON_BACKGROUND_NOTE` is ported into `Launcher::command`'s `tool_server` branch and joined with the server's guidance into one `--append-system-prompt`. Ours `compacts_in_place` is kept plus upstream's `steer_stops_tool`. Upstream's `same_runtime` was dropped (ours, built on `reconfigures_in_place`, stands). Upstream's test `a_chats_run_is_told_when_to_say_it_waits_and_nothing_else_is` was rewritten on the Launcher/ToolServer seam, and covers guidance+note joined, guidance alone, and neither.
- `mock.rs`: took upstream's `ZERON_MOCK_LONG_TOOL` block and dropped the stale `/fanout` comment (the fork removed fanout). `long_tool_run`'s `BackgroundTask` gained `..Default::default()` (the fork added `kind`/`output_path`).

### engine
- `sessions.rs` (10 hunks):
  1. Ours `background_work`/`restart_ends_work`, plus upstream's `await_background`/`stop_waiting`. Upstream's duplicate `stop_background_task` was dropped; ours sits earlier in the file.
  2. Ours `runs.insert(run)`. Upstream's new `RunHandle` fields (`steer_stops_tool`, `open_tools`, `redeliver_on_stop`, `redeliver`) are set in our `PreparedRun` literal.
  3. and 4. Ours `steer`/`steer_with`/`steer_at`, which already carried attachments and `computer_control`. Upstream's `steer_now` was adapted to call `steer_at` and gained a `computer_control` parameter. The recorded steer request keeps its attachments (`attachments.to_vec()`, upstream's intent).
  5. Fixture `waiting: None`.
  6. Ours `was_active = is_active(entry)`, plus upstream's `was` and the reset of `waiting` on any non-Idle status.
  7. and 8. Upstream's `side_chats_only` + `zeron_mcp` + `request.mcp` stamping were dropped; the fork's `tool_server_for` is the seam. `tool_server_for` gained `waits_on_background` (passed `harness.wakes_on_background()`) and sets `WAITS_ON_BACKGROUND_ENV=1`. `request.mcp` already mirrors the tool server's env, so Muse and the other `request.mcp` drivers see it too.
  9. Ours work-tree tool notes, plus upstream's open-tool tracking.
  10. Ours `held_by_subagents` argument, plus upstream's `outcome`.

  The `ParkedWait` completion calls gained `held_by_subagents = false`. For the subagent hold, see Decision 2.
- `rpc.rs`: union. The command enum keeps our task variants and adds upstream's `SetChatSleep`. The `forward_deadline` test keeps ours' asserts but replaces `APPLY_HARNESS_UPDATE == 20 min` with upstream's `> UPDATE_TIMEOUT`, since upstream's `APPLY_REPLY_DEADLINE` is what the function returns now.
- `doc_host.rs`: the queued-steer doc comment is a union. Took upstream's `missing_row_attachments` guard. Both steer call sites now use `steer_now(..., Some(computer_control), ...)`, so a queued or explicit steer is read at once, as upstream intends, and keeps the fork's computer flag.
- `workspace_host.rs`: ours chat literal plus `sleep: None`; ours task methods plus upstream's `set_chat_sleep`/`wake_chat`; fixture `waiting: None`.
- `diff_sync.rs`: ours `sync_listener` plus upstream's gated capture.
- `lib.rs`: modules are a union (`triage`, `turn_clock`, `update_trial`). Ours `resume_schedule` setup, plus upstream's `in_trial()` -> `hold_work()` branch around `recover_stale`.
- `rpc/agent_gate.rs`: ours checks (full access, tool switches, project Actions, agent profile) are closed off, then upstream's `AWAIT_BACKGROUND` chat stamping follows.
- `session_activity.rs`, `tests/workspace_sync.rs`: fixtures.
- Not conflicted, but needed to compile:
  - `workspace_host.rs`: 3 fork `Chat` literals (side chat and fork creation) gained `sleep: None`.
  - `doc_host_delegation.rs`: fixture.
  - `sessions.rs`: upstream's `bg_process` test helper gained `..Default::default()`.
  - Upstream's new `tests/queue_attachments.rs` and `tests/steer_now.rs`: `RunRequest` gained the fork's fields, and `.steer()` gained `&[]`.

### mcp (modify/delete: `jsonrpc.rs`, `tools.rs`, `zeron.rs`)
Our deletion stands. The fork serves the thread tools from `crates/mcp/src/lib.rs` (`ThreadTools`, `zeron mcp --chat --port`, `BindRun` in `apps/zeron/src/lib.rs`). Upstream's diff was ported into `lib.rs`:
- **`wait_on_background` tool.** It uses upstream's description, schema, `AWAIT_BACKGROUND` call and reply messages. It is listed and callable only when the server's env has `WAITS_ON_BACKGROUND_ENV=1` (the field is read in `ThreadTools::new`). Otherwise the call answers "unknown tool", as upstream's does.
- **Wait-through-chat.** `status_of` reads a live wait (`view::waiting`) as `"working"`, so `wait_threads`, the `create_thread` wait and `watch_threads` keep waiting through a wait. This is the fork's equivalent of upstream's `wait_for_turn` change.
- **Not ported: upstream's MCP `initialize` instructions text.** The fork's server sends no instructions (an existing test asserts that). Claude gets the note through `--append-system-prompt`, and every runtime gets the tool description.
- **Tests added:** `wait_threads_waits_through_a_turn_that_ended_into_a_wait` and `wait_on_background_is_offered_only_where_the_runtime_wakes_its_agent`. To falsify the first, I disabled the `status_of` wait check: it went red. Restored, it is green.
- All three files were removed with `git rm`.

### client, cli, mobile
- `client/client.rs`: ours chat literal plus `sleep: None`; ours `set_session_settled`/`set_sidebar_view` plus upstream's `sleep_session`/`stop_waiting`.
- `client/cloud.rs`, `tests/live.rs`: ours plus `sleep: None` (upstream's `parent_chat_id`/`child_kind` dropped).
- `client/demo/fixtures.rs`: union of imports, `DemoChat` fields and defaults. The chat literal is ours plus `sleep: None`; upstream sets sleep afterwards through `set_chat_sleep`. The session literal is ours plus upstream's `waiting`.
- `client/demo/mod.rs`: ours plus `waiting: None`.
- `client/workspace/view.rs`: `SessionRow` keeps ours `classifying` and adds upstream's `sleep_until_ms`/`woke_at_ms`/`waits_on_process` (struct, hash, derive).
- `client/tests/demo.rs`: both sides' appended tests; no duplicate names.
- Not conflicted, but needed to compile: `demo/composer.rs`, `demo/missions.rs`, `session/tests.rs` (fixtures).
- `cli/lib.rs`: ours `Triage`, plus upstream's `UpdateWatchdog`. The local-only arm lists `Update`, `UpdateWatchdog`, `Daemon`, `Ui` and `Triage`.
- `mobile/client_ffi/mod.rs`: ours `set_session_settled`/`set_sidebar_view` plus upstream's `sleep_session`/`stop_waiting`.

### ui (gpui)
- Fixture-only unions (`sleep: None` / `waiting: None`): `links.rs`, `change_requests.rs`, `settings/archived.rs`, `composer.rs`, `pull_requests.rs`, `shell/spaces.rs`, `state.rs`, `transcript.rs`, `examples/macos-resource-profile.rs`, `sync/tests/registry_{client,edge}.rs`.
- `changes.rs`: ours `diff_relative_path` plus upstream's `RemoteDiffWatch`; fixture.
- `pickers.rs`: ours. The fork had deleted the side-chat favorites and provider-switch tests; upstream's only change there was `waiting: None` in their helper.
- `shell.rs`: status label `Working | Waiting` -> "Working" (upstream), keeping the fork's "Asking" for AwaitingInput; fixtures.
- `background_tray.rs` (DU): upstream's diff is two fixture lines, so there was nothing to port. Removed with `git rm`.
- `shell/session_info.rs` (DU): upstream moved the session card's `WATCH_CHECKOUT_DIFFS` onto `RemoteDiffWatch`, which sends `chatId` with `targetDeviceId` so the host keeps scanning a viewed chat. Our card was dropped in f2ed4db60, and the only `WATCH_CHECKOUT_DIFFS` watcher left is `changes.rs`, which the auto-merge already moved onto `RemoteDiffWatch`. Nothing to port. Removed with `git rm`.
- Not conflicted, but needed to compile:
  - `app_update.rs`: 2 `UpdateStatus` literals gained upstream's 6 new fields (all `None`).
  - `shell.rs` `chat_status_tone` and `shell/switcher.rs`: Waiting maps as Working.
  - Fixtures in `account_usage.rs`, `composer/ask_pill.rs`, `composer/background.rs`, `composer.rs`, `pickers.rs`, `shell/split.rs`, `shell/summary.rs`, `shell/tabs.rs`, `shell/triage.rs`, `transcript.rs`.

### Android
- `SessionsScreen.kt`: ours `ListEntry` wrapping, plus upstream's `WAITING` in the Working filter. The fork-only header spinner check and the ring line also count `WAITING`, per upstream's 37430f156 rule.

### iOS
- `Core/Generated/zeron_core.swift`: **regenerated**, not hand-merged. I built `zeron-mobile` (host, dev profile, `--features bindgen`) and ran `target/debug/uniffi-bindgen generate --library target/debug/libzeron_mobile.dylib --language swift`, the same generator `scripts/ios/build-core.sh` runs, but on the host library instead of the iOS-sim one. The diff against `main`'s file is exactly upstream's additions: `sleepSession`, `stopWaiting`, `sleepUntilMs`/`wokeAtMs`/`waitsOnProcess`, and `ChatIndicator.waiting`.
- `apps/ios/CoreFFI/zeron_coreFFI.h`: also regenerated. It was not conflicted, but the auto-merge left it as upstream's header verbatim, and `main`'s copy was already stale: it lacked fork FFI such as `chat_usage`, `limit_card`, `move_section` and `needs_you`. The generated `module.modulemap` matched and is unchanged. `build-core.sh` refreshes both on the next Xcode build anyway.
- `SessionCell.swift`: ours `settled`/`expired`/`depth`/`childCount`/`childrenOpen`, plus upstream's `waiting`/`canStopWaiting`/`sleepUntil`/`wokeAt`/`lastActivity`. Declaration order matches the `vm()` call.
- `AppModel.swift`: ours needs-you observers, plus upstream's `sweepIdle` auto-archive. Its active set also takes `frontPage.groups`, because the fork's By project / By device organizations put rows there. The `vm()` initializer is a union. `createSession` keeps the fork's `newSession(draft)` and applies upstream 922aea4cc: a worktree only for a git project, and a branch sent only when there is no worktree.
- `MoreViewController.swift`: ours, since the fork's `SettingsRow` already has `disabled`. `didSelect` routes both `liveActivity` (ours) and `activity` (upstream).
- `SessionListController.swift` (13 hunks): Activity mode alongside the fork's front page.
  - Item enum: ours plus doc.
  - Collapsed default: ours `["settled"]`, plus upstream's `openShelves`.
  - Header count: ours.
  - The `.more` row runs on the fork's `hiddenRows`/`showMore`, which now also cover Activity's Archived shelf (10 shown, then 25 more a tap), and reconfigures through `changed`.
  - `isCollapsed`/`setCollapsed`: upstream's (shelf-aware), plus ours `closedLeads`/`withChildren`.
  - Swipes and context menu: the fork's `swipes` guard, upstream's per-row `isArchivedRow`, the fork's preview, and upstream's Activity menu (Sleep/Wake, Stop Waiting) when `activityOn`, ahead of the fork's Settle menu.
  - Nav bar: ours (PR button, What's New).
  - `activitySections` also gathers `frontPage.groups`.
  - `headerMenu` skips recent, settled and the Activity list.
  - Options menu: upstream's Activity toggle and Activity Settings first, then the fork's Organize/Sort and the fork's New Section / Collapse All / Archived.
  - Not taken: upstream's Group by Project toggle and its Activity-aware disabling of New Section and Collapse All, because the fork replaced grouping with Organize. Collapse All in Activity mode therefore does nothing.
- Not conflicted, fork file: `LiveActivity/SessionActivityController.swift`. Waiting is now shown as working; before, it fell to `default: continue` and dropped out of the Live Activity.

## Builds and tests (from the worktree, `CARGO_TARGET_DIR=$PWD/target`, the seven ZERON_* variables unset for every test)

- `scripts/gc-target.sh`: run before the build and again before the tests (the second run removed 10.0 GiB).
- `cargo build` (whole root workspace): **Finished, exit 0** (4m12s). The warnings shown (`TOOL_GROUPS` unused, `harness`/`event` unused, `register_preview`) are in lines this merge did not touch.
- Per-crate `cargo check --tests` reported no errors for proto, doc, rpc, harness, engine, mcp, client, cli, mobile and ui during the resolution.
- After the build, `Cargo.lock` has no unstaged diff, no unmerged path is left outside `apps/zgx/**`, and everything I staged is under the owned paths. Files that were not conflicted but needed a compile fix (listed above as "Not conflicted, but needed to compile") are staged too.

### Test results

| Command | Result |
|---|---|
| `cargo test -p zeron-ui --lib -- --test-threads=1` | **2799 passed, 0 failed**, 1 ignored. Run twice; the second run came after the last `background.rs` edit. |
| `cargo test -p zeron-proto` | ok: 451 lib tests plus the other suites, 0 failed (re-run after the last edit) |
| `cargo test -p zeron-doc --no-fail-fast` | exit 0 |
| `cargo test -p zeron-harness --no-fail-fast` | exit 0, every suite ok |
| `cargo test -p zeron-mcp --no-fail-fast` | exit 0 (lib 122 passed, the 2 new tests included) |
| `cargo test -p zeron-cli --no-fail-fast` | exit 0 |
| `cargo test -p zeron-mobile --no-fail-fast` | exit 0 (118 passed) |
| `cargo test -p zeron-sync --features mock-server --no-fail-fast` | exit 0 |
| `cargo test -p zeron-client --no-fail-fast` | 1 red: `auth::tests::refresh_is_single_flight_and_reported` (see below). Everything else is green, including upstream's new `activity_sleep_wake_and_stop_waiting` (demo 43/43, live 9/9). |
| `cargo test -p zeron-engine --no-fail-fast` | 4 red (see below). Lib: 2592 passed, 3 failed. All 7 of upstream's new wake/wait tests (`wake_rig`) pass, as do upstream's new `steer_now` and `queue_attachments` suites. |

Each red, and which side it belongs to:
- **`zeron-client auth::tests::refresh_is_single_flight_and_reported`** (asserts 1 refresh, got 2). Run alone it passed 2 of 3 times, then failed once more in a quiet full run. The test and everything it calls live in `crates/client/src/auth.rs`, which is byte-identical on `main`, `origin/main` and the merge. That makes it a race in the test, not caused by the merge. This is reasoned from the diff; I did not run it on `main`.
- **`zeron-engine diff_sync::turn_snapshot::tests::snapshot_writes_nothing_into_the_checkout_object_database`** (an extra `maintenance.lock` from git auto-maintenance), **`plugins::git_service_tests::a_linked_worktree_is_told_of_its_own_branch_and_index`** and **`plugins::tests::plugins_watcher_re_signs_own_plugin_on_save`**: each passed 2 of 2 times run alone. They failed only in the full parallel run, under load.
- **`zeron-engine --test agent_context_budget`**: measured `toolListJsonBytes` 56160 / `deferredNamesBytes` 1305 against the committed 55063 / 1309. The measurement reads only `zeron_mcp::tool_list()` plus routing/html/device guidance. The merge changed none of what `tool_list()` returns: the new `wait_on_background` is added per server in `tools()`, not to the static list. On `main`, `crates/mcp/src` changed after the budget JSON was last committed (6d1b6ea1b, 2026-11-05) in d6692a36c (the ui_driver rename to app_inspect/app_drive), 263a9bb18, 187555a88, f524bbdf2 and 5df80fd1e. So this is a stale budget on `main`. Reasoned from the history, not run on `main`. I did not re-bless the JSON.

## Not built or run

- **iOS: no Xcode build.** The Swift was resolved by reading the code only. Symbols were checked by grep, not compiled: `sweepIdle`, `ActivityList`, `sleepMenu`, `stopWaiting`, `activityOn`, `isArchivedRow`, `SettingsRow` fields, `GroupVM.sessions`, `NewSession.branch` (a `var`). `SessionListController.swift` and `AppModel.swift` carry the most risk. The bindings came from the host dylib, not from `build-core.sh`'s iOS-sim library.
- **Android: no Gradle build.**
- No live or real-model test was run. The `*_live` suites are `#[ignore]` and stayed ignored.

## Left open, for Reina or the parent

- **Version line.** 0.2.132 is kept (Decision 1). Flip it if this merge should ship as 0.2.138.
- **`agent_context_budget.json` is stale on `main`.** It needs a reviewed re-bless; I did not touch it.
- **Not ported: upstream's MCP `initialize` instructions for `wait_on_background`.** The fork's server sends none. Muse gets no prompt text for it beyond the tool description, because on this fork Muse reads only `request.mcp`, never the tool-server guidance. Claude gets `WAIT_ON_BACKGROUND_NOTE`.
- **`client/workspace/view.rs`: the background ring label is still computed only for `Working`.** A Waiting chat now gets the idle ring count but not the label. This is cosmetic; I left it as is.
- **iOS Activity-mode gaps.** Collapse All does nothing in Activity mode, and upstream's Group by Project setting has no counterpart (the fork's Organize replaces it).
- **Unchecked: iOS and Android compile.** Neither was built (see "Not built or run").
- **Scratch files** (ledger, hunk dumps, generated bindings, test logs) are in `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/up138-crates/`. Nothing was left in the repo.
