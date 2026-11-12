# up138 merge: apps/zgx Rust half (report)

Worktree `.maestro/worktree/up138`, merge of `origin/main` (`accccc852`, v0.2.138) in progress. Owned: `apps/zgx/src/**`, `apps/zgx/Cargo.toml`, `apps/zgx/Cargo.lock`. Nothing committed, aborted, stashed, reset or checked out.

Status: resolved, built, unit tests green, staged (`git add`) for the paths below. Nothing committed.

## src/shortcut_tests.rs (1 hunk)

- Took upstream's two ⌘W tests (`command_w_closes_the_visible_panels_tab_then_the_chats_tab_then_the_window` looping over Nothing/Composer/Sidebar/Editor focus, `command_w_leaves_a_hidden_panels_tabs_intact`) and upstream's `command_w_active_tab_preserves_visibility_and_unsaved_file_gates`.
- Our rule folded into the loop's last step: from `/` (a new chat's page) ⌘W leaves the window open and stays on `/`; then Settings ("Local" in the sidebar) and ⌘W closes the window. Our settings step kept, per focus.
- The doc comment auto-merged to ours ("only off the chats, the window").
- The Luau side of ⌘W (`ui/screens/shell/keys.luau`) is the parent's; these tests mount `ui/`, so they can only pass once that lands. `command_w_active_tab_preserves_...` runs Luau tests under `ui/` by name ("closing the active tab", expects 3): parent's Luau.

## src/sessions.rs (12 hunks)

Upstream replaced the hand-rolled live state with proto's typed `Session` (`live_sessions` picks per chat the row that says most), `status_of` via `zeron_proto::view::display_status_from` with `SeenMarks`, waits (`waiting`), sleep (`sessions.sleep`, `sleep_of`, `next_wake`), and heartbeat suppression (`shown_live`/`shown_devices`, `shows_the_same`, `look_again`, `devices_value`). Ours added `stale`, `errored`, `started`, `tasks`, fan tiles, openers/parents, settle, place_failed, sync stall, `live_heard`, `heard_sessions`, `home`, and more.

| Hunk | Resolution |
|---|---|
| Sessions fields | both: our `settle_after_days`, `place_failed` + upstream's `shown_live`, `shown_devices`, `published` (test). |
| RowWith | both: our `stale` + upstream's `waiting`, `sleep`. |
| `heard` Live/Devices arm | upstream's merged `Slot::Devices \| Slot::Live` arm, with ours inside it: on Live, `live_heard` and `crate::agents::heard_sessions` first; the first live frame always publishes (`!first` guards both the unchanged return and the heartbeat return), so `live = true` still reaches the scripts. |
| side-chat RowWith | both (`stale: false`, `waiting: None`, `sleep: None`). |
| top-level RowWith | upstream's (`status`, `waiting`, `sleep`, `running_subagents` from proto) + our `stale` now `zeron_proto::view::session_stale(s, at)`. Our `started`/`tasks`/`fan`/`errored` lines (auto-merged) ported off the old `Live` onto `Session`: `started(s, at)`, `Tasks::of(s, at)`, fan count from `view::running_subagents`, `errored(s)` (last turn outcome `DoneStatus::Errored`). |
| row fields | both: our `fan` + upstream's `waiting`, `sleep_until`, `woke`. |
| value: devices | upstream's `("devices", devices)` (from `devices_value`) + our `home`. |
| value: tail | our `stalled` + upstream's `shown_live` stamp and `value` return. |
| `Live` struct | upstream's fields (indicator, waiting, subagents, outcome, last_completed_turn) + ours that a row shows (`stale`, `started`, `tasks`), so a heartbeat that changes only those still publishes. `Tasks` gets `Debug`. Our `Tasks`/`Openers`/`earlier_marks` kept. `Tasks::of` now reads `Session` (`held_by_subagents`, `background_tasks[].kind`), empty once the row is quiet (as before). |
| old `live_states` vs `next_wake`/`live_sessions` | upstream's. Ours' "an errored row keeps its word past the quiet window, never over a live row" is covered by upstream's `says` ranking (errored never goes stale in proto; a fresh working row on another host wins on `updated_at`). |
| status test rows | upstream's (with `deviceId`) + our `e` (errored, stale) and `m` (errored stale on host a, working fresh on host b). |
| status test asserts | upstream's + ours: `e` reads `failed`, `m` reads `working`. Our `assert!(live["old"].stale ...)` dropped here (it would only test proto); `a_row_gone_quiet_while_active_says_so` still proves `stale` end to end. |

Upstream's call taken where both changed one behaviour: a working row gone stale reads no status at all (ours read `done` when unseen); our `stale` field still says it went quiet.

Also: our errored live frame in the `with_children` row test gained `deviceId` (proto's `Session` requires it). Upstream's `a_heartbeat_that_shows_nothing_new_publishes_nothing` seeds `s.live` by hand, so it now also sets `live_heard` in its setup: with our rule the first live frame always publishes (it flips `live` to true, which `shows_the_same` doesn't track).

## src/chat.rs (14 hunks)

| Hunk | Resolution |
|---|---|
| host actions block | ours (`chat.queue` already routed with `pick`, `steer_all`, `prediction_consume`, `limit`, `compact`, `answer_computer`, `answer_secret`, `set_work_tree`, `read_text`, `stat_files`) + upstream's routed `chat.retry`/`queue_edit`/`queue_finish` (`let pick = which.clone()` in place of our `view.clone()`). |
| WatchChats | both: `by_field(crate::sessions::with_parents(item), "id")`. |
| keep_let_go | upstream's guard (`heard && !stepping`, not while rows are on the worker) + our `LetGo` fields (`stats`, no `context`). |
| `probe_compaction` vs `look_ahead` | both functions. |
| heard frame: pending retain | upstream's per-chat `View.pending` + our alias rule (a steered-all row's alias id also clears it). |
| build_in_steps | our `code_links::opening(true)` + upstream's worker folding. |
| publish_messages head | our `code_links::opening(false)` + upstream's `RowContext`. |
| after the row loop | both: our `merge_compaction_rows` + upstream's subagent collection (`subagents` now set after the pending rows, see below). |
| send: pending push | upstream's `View.pending` entry + our `command`/`alias` fields + our Cloud `follow_machine` + upstream's `publish_messages`. |
| send: config write | ours (agent switch first with its provider note), `mark_failed` on upstream's new signature `(chat, message, retry)`. |
| `forget_pending` vs `send_run`... | both: upstream's `forget_pending`, then our `send_run`, `set_refused`, `fail_rejected`, `expect_turn`, `expect_delivery`, ported to `View.pending`. |
| build_context | upstream's `Rc<RowContext>` + our `code_links::set_root`; `RowContext` gains `cwd` (see 2 below). |
| subagents_of vs subagents_in/Subagents | upstream's incremental collection, carrying our `pills::subagent_row` fields and `recent` (see 3 below). |

Cross-cutting changes the union needed (all in owned paths):

1. Pending prompts moved to `View.pending` by chat (upstream's fix: a first prompt survives switching chats). Every `open.pending` of ours ported: `queue_shown`, `unshow` (now clears the id in any chat), `steer_all_shown`, `steer_all`'s `shows_whole` and failure, `send_run`, `fail_rejected`, `expect_delivery` (keeps its chat id), `retry`. A `View::sending(id)` helper replaces the `open.pending` reads: `Chats::turn_in_flight(open, sending)` and `session_value(chats, open, offline, sending)` take it as an argument; `follow_machine` asks each view. Tests adjusted: `the_chips_refreshing_follows_gpuis_turn_in_flight` passes `sending`; `session_value(.., false, false)`.
2. Code links on folded rows: our code-span links read a thread-local chat folder set by `build_context`. Upstream's folded rows are opened later, whenever a script reads them, when that folder may be another chat's. `RowContext` carries `cwd`; `FoldedEntry::unfold` builds inside `code_links::with_root(cwd, device.is_none(), ..)` (new in `src/chat/code_links.rs`, puts the previous folder back). The worker thread's rows have no folder, which is harmless: only whether a row shows and its subagents survive from them, and `pills::subagent_row` reads no thread state.
3. Subagents' `recent` (ours: spawned at or after the latest prompt): kept on upstream's incremental list. `subagents_in` builds with `pills::subagent_row` (call, model, kind, agent, reasoning too); `SubagentOff` carries those words across the worker; `Subagents::row` marks a prompt (user row without answers), and `rows()` stamps `recent = false` on the ones before it (`with_fields` replaces the key). Pending prompts count, as before (they were in the list `subagents_of` read). Test `only_the_latest_prompt_s_spawns_are_recent` ported to the new API.
4. Folded rows are never opened by a publish: `is_prompt` and `merge_compaction_rows` read every row's `role`/`line` on each publish, and zgx opens a folded row on any field but `id` (`kept.get_or_init`), which would undo upstream's memory saving. `kept_whole(entry)`: user prompts and classifier/compaction entries are never folded (not by `built_for`, not sent to the worker); `merge_compaction_rows` and `is_prompt` treat a folded row as neither.

`chat_pending_tests.rs` (upstream's, new): its `View` literal gains our fields (`stats`, `token_rate`, `on_screen`, `predicts`).

## Cargo.toml, Cargo.lock, main.rs

Parent's resolution (our zgx fork rev `0f65313a`, `zeron-computer-host` kept; `raise_open_files`). Lock re-resolved by cargo at build.

## Other file

- `src/updates.rs` (upstream's, new): `agent_name` match lacked our `HarnessId::Acp`; added `HarnessId::Acp => "ACP agent"` (proto's own display name). Only compile error in the build.

## Build and tests (from `apps/zgx`, seven ZERON_* unset, `ZIG=zig@0.16`)

Waited (background poll) until `git diff --diff-filter=U -- crates Cargo.toml Cargo.lock` was empty.

- `cargo build --bin zeron-zgx`: ok (after the `updates.rs` arm). Cargo.lock re-resolved, no markers.
- `cargo test --bin zeron-zgx --no-run`: ok after two test literals of `View` (`one_rate_stream_for_each_chat_on_screen` and the one after it) gained `pending`, and `chat_pending_tests.rs`'s `Sending` type took our `send`'s `Result<Option<String>, Outcome>`.
- `cargo test --bin zeron-zgx -- sessions::`: 27 passed (incl. upstream's heartbeat, sleep, device-beat tests and ours: stale, fan, delegate rows, live heard, stall).
- `cargo test --bin zeron-zgx -- chat::`: 88 passed, including upstream's `pending_tests` (3: first prompt survives switching chats; failed-away send keeps its retry; saved prompt stays after the sending grace), the folding tests, and our `only_the_latest_prompt_s_spawns_are_recent`.
- `cargo test --bin zeron-zgx -- shortcut_tests::command_w`: 3 passed (these mount `ui/`; they pass on the worktree's Luau as it stands now).
- Falsified: with `Subagents::row` never marking a prompt, `only_the_latest_prompt_s_spawns_are_recent` fails; restored, passes.

Warnings left are pre-existing on main or origin/main (`sessions.rs` unused `a` in `set_project_icon`, `Row::moved` never read, `agents.rs`/`themes.rs` unused imports, `loading_tests.rs` mut).

## Staged

`git add` on: `apps/zgx/Cargo.toml`, `Cargo.lock`, `src/main.rs`, `src/chat.rs`, `src/sessions.rs`, `src/shortcut_tests.rs`, `src/chat_pending_tests.rs`, `src/chat/code_links.rs`, `src/updates.rs`.

## Not run / left

- Full `cargo test --no-fail-fast --tests` and `zgx test ui`: not run here; most UI-mounting tests depend on the parent's Luau merge (7 `ui/` paths still conflicted when I finished).
- No running-app proof (the parent's Dev 64 step).
- Incidental, not fixed: `zgx_script::Value::field` on a folded row opens and keeps it; any other per-publish reader of transcript rows beyond the two handled here would undo folding the same way. None found in `src/chat.rs`; Luau readers of `chat.messages` are the parent's to judge.
