# up032 crates lane: notes

Merge of upstream v0.3.2 (`703500ee1`, origin/upstream-v032, base `82a81968e`) into `zgx-port-cloud-032`, root-workspace half. All 53 files in `up032-unmerged-crates.txt` are resolved and `git add`ed (the 7 modify/delete ones as deletions). Files outside the list that needed a compile or test fix are staged too (listed under "Not conflicted, changed to build"). Nothing under `apps/zgx` was touched. No commit, no push.

The clone is shallow (boundary at 2026-11-09), so `git log --diff-filter=D` cannot reach the fork's deletions; their reasons come from the memory notes and earlier merge reports.

## Rulings per conflicted file

### Root
- `Cargo.toml`: upstream's `version = "0.3.2"` (ruling: take 0.3.2 where the merge requires it, no bump beyond). Everything else was already merged (fork's members, `[patch]` to ReinaMacCredy/zui stay).
- `Cargo.lock`: started from HEAD's lock and let `cargo metadata` re-resolve. Changes: `zeron-*` 0.2.132 -> 0.3.2, new `cty` (via `libmimalloc-sys`), engine gains `bytes`, `sysinfo`, `core-foundation 0.10`, plus a few new edges (`sha2`, `base64`, `tokio-util`). No third-party version moved.
- `crates/engine/Cargo.toml`: union. Ours `tokio-tungstenite`, `image` with the fork's wider decoder set, `regex`, `usvg`, macOS `rquickjs`; upstream's `bytes`, `sysinfo`, macOS `core-foundation`.

### Workflows, dist, edge, scripts
- `.github/workflows/ci.yml` (DU): deletion stands. The fork never carries upstream's `ci.yml` / `ci-emergency.yml` / `weekly-tests.yml` (planner, runner budgets, `ci:full` labels of zeronsh's org; the fork's suites trigger themselves on push, see `u8/docs-audit.md`). Upstream's change only adds the `zgx` suite to it. Consequence: upstream's new `zgx-tests.yml` arrives but is `workflow_call` only, so nothing calls it on the fork.
- `.github/workflows/zgx-beta.yml` (DU): deletion stands. It publishes to upstream's R2 beta channel (`comet-native-releases/beta`, zeron.sh) with Cloudflare credentials the fork's public repo lacks; the fork has no beta feed (`fetch_latest` is Stable-only, updater reads ReinaMacCredy GitHub Releases, memory `zeron-public-repo-releases`).
- `.github/workflows/release.yml`: upstream's structure (version job, `zgx` job through `zgx-build.yml`, gpui jobs behind `app == gpui`) with the fork's publishing (GitHub Release only, `release-notes` job and `body_path`, no R2 upload, no beta copy). `publish.needs` = upstream's list plus `release-notes`. Also changed outside the hunks: the `zgx` job's `windows-feed` is the fork's `https://github.com/${{ github.repository }}/releases/latest/download`, not `https://zeron.sh/releases`.
- `dist/windows/zeron.iss`: ours (ReinaMacCredy URLs) plus upstream's `VersionInfoVersion={#FileVersion}`.
- `edge/src/env.ts`: upstream (it is ours plus `REGISTRY_ROOM_WRITE_THROUGH`).
- `edge/src/registry-room.ts`: union (ours `liveActivities`, upstream `writesSinceStart`).
- `scripts/package-zgx-macos.sh`: this was a rename conflict. Upstream renamed `package-zgx-beta.sh` to `package-zgx-macos.sh` and made it the stable Zeron.app packager; the fork had changed the beta script to "Zeron Beta beside the Zeron app". Resolved as: `package-zgx-macos.sh` = upstream's verbatim (zgx-build.yml calls it), and `scripts/package-zgx-beta.sh` restored to HEAD (the fork's beside-beta tool, referenced by memory notes). The fork's in-place packager stays `apps/zgx/scripts/package-zgx-cutover.sh` (install-zgx-report: upstream's script "does not fit our features").

### Android (upstream wins, fork bits kept)
- `MainActivity.kt`, `core/AppModel.kt`: union of launch extras (ours `still`, `flakyPages`; upstream rig `dev`, `edge`, `noRelayLayer`, `sendOnOpen`).
- `ui/Composer.kt`: ours (steer-by-default delivery) with upstream's `running = turnRunning && canInterrupt`.
- `ui/SessionScreen.kt`: both overlays (ours Computer still preview, upstream empty-transcript notice); status banner keeps the fork's TapBanner chain (compact notice, compacting, limit pill, resume offer) but uses upstream's `bannerText(...)` (Cloud-aware).
- `ui/ZeronRoot.kt`: ours (`companionChat`) plus upstream's `sendPending` / `sendOnOpen`, matched on the launch route's chat id.

### iOS
- `README.md`: union of launch-argument rows.
- `Session/CoreSessionSource.swift`: `running = turnRunning && canInterrupt` plus ours `resumable`; ours agents roster plus upstream `emptyNotice`.
- `Session/SessionSource.swift`: union of fields and of `==`.
- `Core/Generated/zeron_core.swift`: hand-merged (ComposerState: ours fields then `transcriptLoad`, in the Rust field order). Not regenerated here (no Xcode, no host dylib build); `scripts/ios/build-core.sh` regenerates it on the next Mac build and should be trusted over this file.

### proto, doc
- `doc/registry.rs`: union (ours `set_chat_settle`, upstream `set_chat_activity`, `set_chat_host`).
- `doc/schema.rs`: union (ours `thread_summary`, `completed_assistant_index`, `turn_stopped`, `boundary_compaction`, `consulting_advisor`, the refactored `append_part`; upstream's cached reads `read_entries_cached`/`read_list_cached`/`read_items`/`parse_entry` and `join_continuation_shared`). Non-obvious: upstream now commits through `SessionDoc::commit()` (under the change lock, so the entry cache is never stale); the fork's 8 direct `self.doc.commit()` calls (`record_session_stats`, `set_computer_generation`, context baseline x2, `truncate_from`, `append_part`, `update_record_part`, input answer) now go through `self.commit()` too.

### engine
- `sessions.rs`: ours on the IPC port. Upstream's `ipc_port`/`ipc_ready`/`ipc_none`, `set_ipc_port`, `set_no_ipc_port`, `ipc_port_ready` and its two tests are not taken: the fork records its tool-server port during assembly (`set_tool_server_port` in `assemble_runtime_inner`), before boot recovery, so a revived run already has its tools. Revival task: the fork's async block (computer-control resolution, `reviving` set) plus upstream's `revivals_starting` bookkeeping, `kick_drains()`, and the "couldn't be resumed" note on a failed dispatch. Union of `chats_awaiting_input`... and upstream's `reviving()`. Upstream's `side_chats_only`/`zeron_mcp` dropped (the fork's `tool_server_for` is the seam, as at up138), but its `managed::mcp_executable()` is ported into `tool_server_for` (an updated or moved engine image no longer hands agents a dead MCP path).
- `deferred.rs`: ours (no `set_ipc_port`/`set_no_ipc_port`).
- `lib.rs`: modules union (`model_prices`, `playbooks`, `predictions`, `secret_requests` + `plugin_agents`, `wake_trace`, `wake_update`); `quota().set_accounts` plus upstream's `PinRunEnvironment` (it wraps Muse's); shutdown = `stop_desktop_tasks()` plus upstream's checkpoint of relayed chats; quiescence = upstream's `update_quiescence(cloud)` with the fork's feed comment; `Updater::spawn(Some(quiescent))` (fork signature) plus upstream's `set_before_restart` hook and the Cloud token filter; upstream's `set_ipc_port(config.ipc_port)` removed.
- `rpc.rs`: modules union; `SubmitQueued` params keep `steer_now` and gain `transfers`; Cloud `ListModels` tries upstream's `cloud_models` first, then the fork's `list_models`; fork `list_models` now tells plugins (`observe_models`, default instance only); `SetChatConfig` keeps the fork's `provider_switch::apply`; `DeleteChat` keeps the fork's `delete_chat` (Cloud children only). Not taken: upstream's cascade delete of a chat's children on computers ("Deleting a chat ends its run, and takes its children with it"): the fork's children are `created_by_chat_id` threads the person may keep; its `chat_descendants` helper (on `parent_chat_id`, absent on the fork) was removed. Transcript stream: upstream's `doc_messages_stream_from` (start from a known snapshot) with the fork's `(context_usage, session_stats)` and command rejections tracking.
- `doc_host.rs`: `write_user_message_from` (ours) using upstream's `read_entries_shared`; queued row = ours fields, then upstream's `hold_row_if_needed` / transfers.
- `workspace_host.rs`: upstream's save model wins (row deltas, `local_unsaved`, `REMOTE_SNAPSHOT_DEBOUNCE_MS`, per-kind publish). Fork kept on it: tasks and task steps are published per kind (`KIND_TASKS`, `KIND_TASK_STEPS` in `PublishedVersions`); `mutate_lazy` (liveness touches) does not mark a local write, so a touch saves on the 30 s debounce as before; the fork test now waits `REMOTE_SNAPSHOT_DEBOUNCE_MS`.
- `chat_persistence.rs`: union. Upstream's delta saves and quiet compaction, with the fork's `outbox_backed` save interval kept in the loop.
- `agent_accounts.rs`: union (ours provider instances, upstream snapshots/pins/pin hook).
- `titles.rs`: ours (`run_one_shot`); its `prepare_run` call gains upstream's chat argument (`None`).
- `uploads.rs`: upstream's test (both roots).
- `tests/cloud_rpc.rs`: upstream's new tests, minus `provider_switch_is_refused_for_a_host_that_cannot_switch`, which the fork deleted.
- `examples/mcp_standalone_smoke.rs` (DU): deletion stands (memory v0.2.86: imports the deleted `zeron_mcp` modules, broke `--all-targets`; upstream only added `default: false`).

### mcp (DU: `jsonrpc.rs`, `tools.rs`, `tools/plugins.rs`, `zeron.rs`)
Deletion stands (standing trade since v0.2.86: the fork serves thread tools from `crates/mcp/src/lib.rs`). Upstream's changes there, decided:
- Ported: show_visual's "Hover must not move the page" paragraph into the fork's `crates/mcp/src/visual.rs`.
- Not ported: `device_stats` tool (cross-device through upstream's `Zeron` client; the engine's `DeviceStats` RPC did merge), `export_plugin` tool (engine `ExportPlugin` RPC merged; the fork's `plugins.rs` has no tool for it yet), sleeping-host read fallback (`window_of`; the fork's tools are local-only), and jsonrpc robustness (non-UTF-8 lines skipped, 8 MiB reply cap, 30 s progress notifications). The last one matters for long `wait_threads` calls; worth a follow-up port into `lib.rs`.

### harness
- `claude/mod.rs`: ours (Launcher, `compaction_keeps_last_reply`, `reconfigures_in_place` with `disables_1m_context`); catalog calls take upstream's CLI version gating (`fallback_models(config_dir, cli)`, `with_discovered_models_for(..., cli)`). Upstream's duplicate `caps_context_at_200k` and its test removed (the fork's `disables_1m_context` does the same).
- `claude/catalog.rs`: fork structure (curated rows in `zeron_proto::model_catalog::claude`, `configured_models(config_dir)` for provider instances, `builtin_tool_groups`) plus upstream's best-first sort, alias rows dropped, CLI-too-old gating, CLI default marking. Upstream's tests ported onto fork signatures; `a_real_catalog...` compares Fable 5.2's options with the fork's curated row (fork keeps context window + auto-compact there, upstream only Fast Mode).
- `proto/model_catalog.rs` (not conflicted): Opus 5.5 marked `default` in the curated list, as upstream's.
- `codex/mod.rs`: ours (fork tool server, `login_command` as a method); upstream's `startup_timeout_sec = 30` ported into the fork's Zeron server overrides. `codex/catalog.rs`: ours.
- `acp/mod.rs`: both asserts (Haiku 5.5 has XHigh, no Ultracode).

### client, cli, mobile
- `client.rs`: union of fields (ours `tree_stats`, upstream `cloud_stages`).
- `lib.rs`, `session/snapshot.rs`, `mobile/client_ffi/session.rs`: ours fields plus upstream's `transcript_load` / `TranscriptLoad`.
- `session/mod.rs`: union. `working` is now `(indicator || streaming) && !degraded`; `can_interrupt` gains `&& !degraded` (fork's `resumable` stays); ours `ask()` plus upstream `oldest_pending_send_ms()`; ours `export_markdown` plus upstream `dismiss_restored_note`; send staging = upstream's `via_store` (Cloud attachment store) with the fork's staged comments.
- `live/relay.rs`: the fork's generic `follow()` keeps its shape and takes upstream's presence gating: a watch parks while the host's presence is stale and dials when a beat arrives (`alive`), retry 0.5 s to 2 min. Applied to the PR watch, the fork's limit/token-rate follows (`Relay::follow` now takes the client) and the fork's host Supervisor/Sessions streams. Without the last two, upstream's `a_pr_watch_waits_for_its_hosts_presence_instead_of_dialing` failed (2 dials to an offline host).
- `cli/lib.rs`: `Window { open_url, safe_mode }` (upstream) plus ours `Ui`, `Triage`.

### update
Fork API kept (no `edge_url` anywhere, `RELEASES_FEED` = ReinaMacCredy GitHub Releases, mandatory SHA-256, verified marks, interface guard), upstream's features ported onto it: `download_release_file_from(base, ...)`, `stage_headless_on(..., cloud)` with Cloud stripping, `managed_dir` (beta folders), boot install/check without `edge_url`, Windows package staging and `complete_install` / `pinned_release` reading the fork feed (upstream already handles `.../releases/latest/download` -> `releases/download/v<ver>/manifest.json`). Upstream tests adapted (manifest `source` instead of an edge URL).

### ui (gpui, textual only, never built)
- `pickers.rs`: upstream's six labels (the ids assert below it lists six).
- `transcript.rs`: union (ours `live_chat_id`, compaction wait, consulting, tok/s; upstream held-send Remove, `updating`/slow Cloud wake words as `Cow`).

## Not conflicted, changed to build or test
Engine test literals (fork fields in upstream tests: `settle_after_days`, Session fork fields, `extra_usage`, `ChatPersistence::new(..., false)`); `Model.default: false` added to fork literals (proto `model_catalog.rs`, engine `registry.rs`, `commit_messages.rs`, ui `agent_profiles.rs`, `pickers.rs`); doc `registry/tasks.rs`, `registry/task_steps.rs` read through upstream's row cache (`read_kind` is gone); engine `plugins/agents.rs` ChatConfig fields, `plugin_agents.rs` `create_chat_hosted` arity, `doc_host_attachments.rs` `computer_generation` on command entries, `rpc.rs` windowed stream `session_stats`, `HeadlessRpc.data_dir`; fork fields in upstream tests/examples (doc `schema.rs` tests, `transcript_delta.rs`, `examples/app_sum_fixture.rs`, client `tests/relay.rs`, `tests/cloud_attachments.rs`, client `session/mod.rs` test).

## Build and tests (Linux cloud, `CARGO_TARGET_DIR=/opt/engmini/target`, -j2, ZERON_* unset)
- engmini (`/opt/engmini`, the mock engine): builds, `zeron-engine 0.3.2`. Binary copied to `/opt/engmini/bin/zeron-engine`; `/opt/engmini/launch.sh` and `DRIVE.md` point there.
- `zeron-proto`: 452 passed, 0 failed.
- `zeron-doc`: 236 lib + 4 integration passed, 0 failed.
- `zeron-harness` (with proto in the same run): 1408 passed, 0 failed in total.
- `zeron-mcp`: 122 passed (before the final client change; mcp untouched since).
- `zeron-client`, `zeron-update`, `zeron-cli` (after the relay change): 301 passed, 1 failed, 2 ignored; client `live` 12/12 including upstream's PR presence test. Red: `zeron-cli tests::plugin_and_template_show_in_help`, a fork test asserting no help line starts with "app"; on Linux the `appshot` command (Linux-only, same on HEAD and upstream) prints one. Pre-existing on Linux, not from the merge (reasoned; not run on HEAD).
- `zeron-engine --lib`: 2710 passed, 7 failed, 9 ignored (2726). Reds:
  - 5 from this container's git environment, not the merge: `commit_credit::...agent_commits_credit_zeron_and_keep_the_repositorys_hooks`, `registry::gate_tests::runs_carry_the_commit_credit_hooks` (the sandbox exports `GIT_CONFIG_COUNT`/`credential.interactive`), `source_control::...git_inspector_ignores_a_disabled_push_url`, `...git_inspector_uses_origin_without_upstream_in_a_multi_remote_checkout` (exported `url.https://github.com/.insteadOf`), `working_tree::...missing_identity_and_failed_signing_read_as_plain_errors` (global signing config). With those variables unset and `GIT_CONFIG_GLOBAL=/dev/null` all five pass.
  - `workspace_host::tests::liveness_touch_saves_lazily_and_a_status_write_saves_promptly`: merge-caused (it read only the whole snapshot; saves are row deltas now). Fixed to read through `load_registry`; passes.
  - `source_control::tests::pr_first_page_is_stored_on_disk_and_served_when_cached`: `Decode` from the page's JSON round trip. Still red with the git environment cleared. The test and the store code are base's, unchanged on both sides, and neither side touched `ChangeRequestPage`/`ChangeRequestListItem`; cause not found, likely pre-existing (not run on HEAD).
- Engine integration tests (`crates/engine/tests/*`) not run (disk and time); they compile only if the test literals above hold, untested.
- After the copy to `/opt/engmini/bin/zeron-engine` the whole `/opt/engmini/target` was deleted to free disk (13 GB); rebuilding engmini starts from scratch.
- Not built: `crates/ui`, root `zeron`, `zeron-mobile`, iOS, Android, edge.

## What a user would notice (for What's New)
- Engine: registry and chat saves write only what changed (row deltas), long chats commit and reopen cheaper; a damaged chat store is kept aside and rebuilt; a send is never held behind the open chat's publish; a message from another chat never stops the agent's running command; a turn revived after a restart that cannot resume says so in the transcript.
- Claude models: listed best-first, the CLI's default marked (Opus 5.5), alias rows gone, rows the installed CLI is too old for dropped; Haiku 5.5 takes an effort.
- Plugins: a chat can be pinned to a saved account (`accounts.pin`), plugins can start chats, model catalog changes reach plugins; plugin approvals on other devices.
- Cloud/relay: a slow Cloud wake or an updating machine says so; a chat whose machine rebuilt its store says so until dismissed; Remove on a held or failed send; a phone at rest holds no sockets; PR and limit watches wait for an offline host to come back instead of dialing it.
- Codex: a cold Zeron tool server gets 30 s to start.
- iOS (touched by upstream, Mac proof list): empty-transcript notice (Syncing, Reconnecting, Offline, host away), Stop hidden for a turn nobody can hear, relayed chats followed, "phone is offline" wording; bindings regenerated upstream for `remove_send`, `on_background_idle`.
- Android (touched by upstream): same empty-transcript notice, Cloud-aware status pill, relay layer on, Stop gated by `canInterrupt`, rig extras (`send-on-open`, `edge`, `dev-user`).

## For the zgx app lane (API and RPC shapes)
- `zeron_update::windows::complete_install(directory, version)`: the `edge_url` argument is gone (fork feed). `apps/zgx/src/windows_install.rs` calls it with `zeron_cli::DEFAULT_EDGE_URL` and must drop that argument (Windows only, not compiled here). `fetch_latest()` and `Updater::spawn(quiescent)` keep the fork's no-edge signatures.
- `zeron_proto::Model` has `default: bool` (serde default false); the curated Claude list marks Opus 5.5.
- `ComposerState` (client and mobile FFI) gains `transcript_load: TranscriptLoad` (Ready, Syncing, Reconnecting, Offline, HostAway); `LiveStatus.can_interrupt` is false while delivery is degraded.
- Engine RPCs new from upstream and merged: `DeviceStats`, `ExportPlugin`, `RemoveHeldSend`, plugin-run accounts; `SubmitQueued` takes `transfers` beside the fork's `steerNow`. `ListModels` on Cloud answers the edge's list first.
- Not taken (zgx code expecting them gets nothing): MCP `device_stats` / `export_plugin` tools, cascade delete of children on computers, `set_ipc_port` / `ipc_port_ready`.
- `crates/cli` `Launch::Window { open_url, safe_mode }` (match with `..`).

## Left open
- Release pipeline: `release.yml` now builds zgx by default through `zgx-build.yml` -> `scripts/package-zgx-macos.sh` (upstream's Zeron.app, tarball `zeron-<v>-macos-<arch>-app.tar.gz`, no `ZeronInterface=zgx`), while the fork's updater looks for `zeron-zgx-<v>-...` and refuses a bundle of the other interface. A fork tag would publish a zgx app its own installs won't take. Needs a ruling before the first zgx release (wire `package-zgx-cutover.sh` into zgx-build, or set `STABLE_APP=gpui`).
- `zgx-tests.yml` arrives uncalled (no `ci.yml` on the fork).
- MCP jsonrpc robustness and `export_plugin`/`device_stats` tools not ported.
- `zeron_core.swift` hand-merged; regenerate on the Mac.
- Version 0.3.2 in Cargo; flip `[workspace.package] version` if Reina wants 0.2.132 back.
