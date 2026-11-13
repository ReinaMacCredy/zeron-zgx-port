# up032 review: merge 9ed4317f (upstream v0.3.2 into the zgx port) and 1c32b76b

Read-only review of HEAD `1c32b76b`. First parent `4365f814` (fork), second `703500ee1` (upstream), base `82a81968e`. Nothing was built, compiled or tested. The evidence is the three-way diffs, upstream commit messages and the parents' files. Some checks used read-only scripts (Luau require resolution, `tools/i18n.py check`, identifier and duplicate-key scans). Line numbers are in the merged tree.

## Findings, most severe first

### 1. A fork tag publishes a zgx app that runs as the fork's "Zeron Beta" identity, under the gpui app's asset name (HIGH, release)

The notes already flag the asset name. Reading the scripts shows the problem is wider than the name.

- `scripts/package-zgx-macos.sh:89` (upstream verbatim, the script `zgx-build.yml:107` calls) builds apps/zgx with `--features beta`. The same holds for `scripts/package-linux.sh:62` and `scripts/package-windows.ps1:107`. In upstream, `beta` is its stable app. On the fork, `beta` selects `identity::Build::Beta` (`apps/zgx/src/identity.rs:69-78, 94-100`), which means:
  - name "Zeron Beta";
  - application id `sh.zeron.app.zgx`, while the bundle's Info.plist says `sh.zeron.app` (`zgx-build.yml` inspect step asserts that);
  - `ui.persist` folder `zeron-beta`, not `zeron`, so the person's settings and drafts are absent;
  - `engine: Production { starts: false }` (`src/engine/manager.rs:186-188`): it only attaches and never starts an engine;
  - `updates_itself: false` and `migrates: false`.

  Only `cutover` (`apps/zgx/Cargo.toml:32`) is "the Zeron app itself".
- `scripts/package-zgx-macos.sh:50` names the tarball `zeron-<v>-macos-<arch>-app.tar.gz`. Lines 129-136 write the plist without `ZeronInterface`.
- The fork updater (`crates/update/src/lib.rs:206-235`) has two consequences:
  - A fork zgx install (cutover packaged, `ZeronInterface=zgx`) asks for `zeron-zgx-<v>-…-app.tar.gz` and finds nothing.
  - A fork gpui install asks for `zeron-<v>-…-app.tar.gz`. It finds the zgx tarball, reads the missing key as `Gpui`, and `ensure_same_interface` passes. The gpui install is silently swapped to the Beta-identity zgx app, which then waits for an engine nobody starts.
- Upstream's packager also lacks the fork's cua-driver (computer use). `apps/zgx/scripts/package-zgx-cutover.sh:73-76, 113` builds and signs it.
- `release.yml:242-245` (version guard) requires `macos-arm64-app.tar.gz` under the gpui name.

Smallest fix, before any tag:

1. Stopgap with no code change: set the repository variable `STABLE_APP=gpui`. A tag then publishes the gpui app under its own names. Gpui installs update as before. zgx installs still get no update, which is today's state.
2. Real fix in `scripts/package-zgx-macos.sh`:
   - line 89: `--features beta` becomes `--features cutover`;
   - line 50: `APP_TARBALL="$OUT_DIR/zeron-zgx-$VERSION-macos-$ARCH-app.tar.gz"`;
   - after line 134: `plutil -replace ZeronInterface -string zgx "$PLIST"`;
   - add the cua-driver build and sign steps from the cutover script.
3. In `release.yml:243`, when `APP=zgx`, guard on `zeron-zgx-$ver-macos-arm64-app.tar.gz`.
4. Make the same `beta` to `cutover` change in `package-linux.sh:62` and `package-windows.ps1:107`, after checking that cutover's identity (bundle id `sh.zeron.app`, D-Bus name, `zeron://`) is what those platforms want.

The alternative is to wire `package-zgx-cutover.sh` into `zgx-build.yml`. That script makes no dmg and sets no `ZeronVersion`/`ZeronEngineVersion`, so the inspect step and the guard would need changes too.

### 2. Eight engine integration test files no longer compile (HIGH, blocks `cargo test -p zeron-engine`)

The crates lane dropped upstream's `set_ipc_port`, `set_no_ipc_port` and `ipc_port_ready`, which the fork replaces with `set_tool_server_port`. It also dropped the cascade delete and `ChildKind`, which the fork's proto lacks. Upstream's auto-merged tests still call them. The lane ran only `--lib`.

- `set_no_ipc_port()`:
  - `crates/engine/tests/adapter_chaos_live.rs:93`
  - `cloud_attachments.rs:330`
  - `cloud_killed_turn.rs:276, 297, 479, 516`
  - `cloud_wake_update.rs:131`
  - `message_queue.rs:276`
- `set_ipc_port(27699)`: `restart_resume.rs:152, 1031` and `run_recovery.rs:278, 837`.
- `delete_ends_run.rs` (new upstream file):
  - line 24 imports `zeron_proto::ChildKind`, which does not exist on the fork;
  - lines 164-178 call `create_chat_hosted` with 8 arguments, but the fork's takes 7 (`workspace_host.rs:1218-1227`, `created_by_chat_id`);
  - lines 355-380 test the cascade the merge did not take.

One failing test target fails the whole `cargo test -p zeron-engine` invocation (integration tests included). That is the suite the other lane is running.

Fix:
- Replace `set_ipc_port(27699)` with `set_tool_server_port(27699)`.
- Delete the `set_no_ipc_port()` lines. The fork never waits for a port, so they have no meaning there.
- In `delete_ends_run.rs`:
  - drop `ChildKind`;
  - make `create_chat` pass `parent.map(|(p, _)| p)` as `created_by_chat_id` (7 arguments);
  - delete `deleting_a_parent_deletes_its_local_children_and_ends_their_runs`, or keep it with its assertions inverted to the fork's ruling (children survive, their runs go on).

### 3. "Delete session?" says the chat's subagents and side chats go with it, but the fork's engine keeps them (HIGH, misleading destructive dialog)

- The app took upstream's counting: `apps/zgx/src/sessions.rs:567` `deleted_with`, the host action at line 977, `ui/account/sessions.luau:238` and `ui/screens/shell/sidebar.luau:1416, 1639-1648` (locale `also_deletes_*`). It counts every descendant on computers through `parentChatId`, which `with_parent` derives at `sessions.rs:2057` from delegation, sidechat source and `createdByChatId`. A local root's local children are included.
- The engine kept the fork's `delete_chat` (`crates/engine/src/rpc.rs:1516-1556`). It deletes only a Cloud chat's direct Cloud children. Upstream's `chat_descendants` cascade (9290078c) is ruled out in `up032-notes-crates.md`.
- Result: deleting a local chat with two side chats says "This also deletes its 2 side chats." They stay, and become top-level rows (Openers).
- `ui/tests/sidebar_delete_children.test.luau` passes only because the shell fixture answers `deleted_with` itself.

Fix, one of:
- **(a)** Keep the fork's ruling and make `deleted_with` mirror `delete_chat`: (0, 0) unless the root is on Cloud, and then only its direct Cloud children by `is_child_of`. Adapt the `sessions.rs` test near line 2700 and the Luau test.
- **(b)** If Reina wants upstream's behaviour, port `chat_descendants` onto `Chat::is_child_of` in `rpc.rs`.

The crates lane's ruling (the fork's children are threads a person may keep) is not in DECISIONS. It needs Reina's word either way.

### 4. Closing a device tab in the panel no longer records the dismissal (MEDIUM)

- `apps/zgx/ui/screens/panel/init.luau:921-922`: the fork's device arm `Device.close(tab, k)` was moved into upstream's new `let_go(tab)` (line 916). There, `k` is not in scope. The fork had it inside `close_now(k, id)`.
- At runtime `k` is a nil global, so `screens/device/panel.luau:210-218` skips `dismissed[...] = true`.
- An agent opening the same device again re-opens a tab the person closed (the fork's port of gpui's `dismissed`). No test covers it.

Fix: `local function let_go(k: string, tab: Tab)`, called as `let_go(k, tab)` at line 971 and `let_go(l.key, l.tab)` at line 1831.

### 5. Split panes: `lane_tab.luau` sets `aside` and `on_pill_width` twice; upstream's pairing is dead code (MEDIUM-LOW)

- In `apps/zgx/ui/screens/chat/lane_tab.luau`, the `ds.Composer { ... }` constructor sets:
  - `aside` at line 929 (upstream, `Shared.pill_width_of("jump", name)`) and again at line 1240 (fork, `jump_w`);
  - `on_pill_width` at line 932 (upstream, `Shared.pill_teller("waiting", name)`) and again at line 1243 (fork, `deck_w`).
- Luau keeps the later key, so the fork's per-lane pairing wins and upstream's lines are inert.
- Upstream's other half, the transcript's `beside`/`on_jump_width` through `Shared` (upstream lane_tab 1149-1154), was not taken.
- This is the cause of the two red `split_pills` tests and the visible overlap of a focused pane's "Jump to latest" with the window composer's pill, which the notes record (x 619 against 639).

Fix: delete lines 925-932, then either port upstream's `Shared.pill_width_of("waiting", if split and focused_now() then "window" else lane)` into the transcript's `beside`, or record the overlap as accepted.

### 6. `ds/model_picker.luau` sets `say` twice; upstream's `say = named` never runs (LOW)

- Line 2296 (`say = named`, upstream: the engine's `model_label` when the catalog can't name the model) is overridden by line 2324 (the fork's function).
- The notes claim upstream's behaviour was carried. It was not: a chat running a model the catalog doesn't list shows no engine label.

Fix: in the fork's function, return `named()` first when it is non-nil, and drop line 2296.

### 7. `ds/tokens.luau` sets `zeron.tab` twice (LOW)

- Line 103 (upstream: `w`, `gap`, `size`, `selected`, `hover` for the tab strip) is replaced by line 548 (fork: `{ working = "#2b7fff" }`) in the same table.
- Nothing reads the lost keys today, because the TabStrip was not taken and `palettes.luau:371-372` defines `selected`/`hover` separately. They are silently gone if the strip is taken later.

Fix: one entry, `tab = { w = 112, gap = 3, size = 11.5, selected = …, hover = …, working = "#2b7fff" }`.

### 8. `touch_session` can write a status row for a deleted chat (LOW)

- Upstream (9290078c) guards `record_session` with `chat_deleted` (`workspace_host.rs:1117-1120`, present).
- The fork's lazy path `touch_session` (line 1127) has no guard. A heartbeat between a delete and `follow_chat_deletions` ending the run re-adds a session row for a tombstoned chat. The upstream invariant is "no status row for a deleted chat".

Fix: add the same `if self.chat_deleted(&session.chat_id) { return; }`.

### 9. Upstream changes dropped with recorded rulings that need follow-up (LOW)

- **`zgx-tests.yml`** arrives `workflow_call` only, and nothing calls it on the fork (`ci.yml` deleted). zgx tests do not run in CI on push.
- **MCP JSON-RPC robustness** (upstream `jsonrpc.rs`: skip non-UTF-8 lines, 8 MiB reply cap, 30 s progress notifications), `device_stats`, `export_plugin` and the sleeping-host read fallback are not ported into `crates/mcp/src/lib.rs`. The progress notifications matter for long `wait_threads` calls.
- **Cloud machine alerts** (upstream `screens/chat/cloud_machine.luau`) reach only the deck, which is off, so a Cloud chat's "move to a bigger machine" shows nowhere (open question in the app notes).

## Rulings checked and agreed

- **Registry save model** (`workspace_host.rs`, `crates/doc/src/registry.rs`). Every fork task and task-step write goes through `enqueue_ops`:
  - `tasks.rs:298/332/433`, `task_steps.rs:191/265/307/320/389`.
  - That path records the row in the row cache (`touch_ops`) and in the unsaved set that `delta_bytes` saves.
  - `publish_lists` versions `KIND_TASKS` and `KIND_TASK_STEPS` (`workspace_host.rs:2063-2073, 2149-2161`).
  - Loads apply deltas kind-agnostically.

  No path loses a Tasks write. `mutate_lazy` leaves `local_unsaved` false, but its ops sit in `pending`, and `pending_len() > 0` keeps the 1 s debounce until the room acks (`workspace_host.rs:2554-2556`). A touch is therefore no less durable than before.
- **`chat_persistence.rs`.** Upstream's delta saves are intact. The fork's `outbox_backed` stretches only the first-save deadline, only for docs on an edge (`doc_host.rs:2371`), and `chat2_host.rs:60` passes `false`.
- **`crates/doc/src/schema.rs`.** Non-test code makes no direct `self.doc.commit()` outside `SessionDoc::commit` (schema.rs:2510/2528 are inside tests). Engine writes to the loro doc outside tests go through `SessionDoc`.
- **Engine IPC port.** The fork sets `tool_server_port` during assembly, before `recover_stale` (`lib.rs:362-364` before 440), which replaces upstream's ten-second wait. `follow_chat_deletions`, `chat_deleted` in claim, dispatch and `record_session`, and `managed::mcp_executable()` in `tool_server_for` were all taken.
- **The zgx app's RPC surface.** All method names the app calls exist in `crates/rpc` (checked mechanically). `QueueMessage` takes `steerNow` and `transfers` (`rpc.rs:400-418, 6020-6033`).
- **Luau requires.** Every `require`/`boundary.load` in `apps/zgx/ui` resolves to an existing file, apart from `demos/files_snapshot.luau` and the v2 overlay, which resolves against `ds/`. Nothing still requires the deleted `ds/dictation`. The new `ui/voice_stub.luau` is committed.
- **i18n.** `tools/i18n.py check` finds no missing key outside `demos/files_snapshot.luau`.
- **Fork features.** I compared identifiers introduced by the fork (absent from base and upstream) with the merged files. The only ones lost are those the notes explain:
  - `cloud_git` became `git`;
  - lane A's chip `humanize`/`skill_fill`/`command_fill` gave way to upstream's invocation chips;
  - the edge bounce gave way to upstream's seam;
  - the U28 dictation stack was replaced by upstream's;
  - `play_file` went to `system_sound`;
  - the fork's `save_urgent`/`LAZY_SNAPSHOT_MS` went to upstream's save model.

  Pill row, roster, BTB sidecar, html picks/references, RFA chips, Home panel (`home_panel.luau` via `home.luau`, `raised_by` in `screens/chat/composer.luau:2007-2059`), footer chips, 14A collapse, 15A move draft (`chat.move_draft`/`chat.send_new`), `carry_next`, the switcher, the U18 picker and slider, predictions, the limit card, `on_open_pasted` and `footer_status` are all present and wired.
- **up138 Lead rulings stand.**
  - `lanes.typing_takes` rename (`lanes.luau:257`, `typing.luau:20`, `panel/init.luau:770`);
  - `context_usage.Card` exists (`context_usage.luau:269`);
  - a send returning false keeps the draft (`ds/composer.luau:1334-1336`);
  - Check for Updates is ours;
  - Activity off.
- **gpui.** The merge deletes nothing in `crates/ui` or `apps/zeron` relative to upstream. The 10 files absent there were deleted on the fork before this merge and are untouched upstream.
- **`crates/update`.** The fork's mandatory SHA-256 holds on both Windows paths: `expected_checksum` plus `download_release_file_from`'s check.
- **Workspace version 0.3.2** matches CLOUD-HANDOFF-3 line 29.
- **`release.yml`** keeps the fork's GitHub-Release-only publishing and its `windows-feed`. `zgx-beta.yml` and `ci.yml` deletions are reasoned.
- **The 1c32b76b fixes.** Split send through `Lanes`, the panel edge's double double-click, and the `side_key` for a side chat's two rows are correct as read.

## Not verifiable without running code

- Whether the engine integration tests compile once finding 2 is fixed, and whether other upstream-added tests (`registry_writes_live.rs`, `restart_hook.rs`, `terminal_query_order.rs`, `misc/self_presence.rs`) pass on fork semantics. Their method calls resolve; their behaviour is unchecked.
- Luau scope errors beyond finding 4: there is no luau-lsp here and `zgx lint` does not type-check. A full `zgx check` in strict mode would also catch `Unknown global 'k'`.
- CI fetching the zgx dependency at `ReinaMacCredy/zgx` `cd9e7b754`, which so far lives only in `zgx-up032.bundle`. Every zgx CI build fails until it is pushed.
- The relay presence gating now applied to the fork's host Supervisor and Sessions streams (`crates/client/src/live/relay.rs`): whether a slow presence beat parks a stream the fork's app needs.
- The hand-merged `apps/ios/Zeron/Core/Generated/zeron_core.swift` and the Android unions. These are not built here; regenerate and build on the Mac.
- The visual items in the app notes' Mac proof list (menu and composer tints, chip looks, split overlap, dictation permission).
