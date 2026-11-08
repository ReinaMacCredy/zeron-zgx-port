---
name: zeron-provider-switch-design
description: "How the mid-chat provider switch works in zeron-fork (local main through 239b2d70 on 2026-09-19, not pushed: switch, packet line, mark stack, unsent-switch fold) and the two traps it guards - a parked child's Done re-remembers the old session id, and journal anchors from the old harness must never feed a fork/rewind branch"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1d722050-0220-4dd4-b63a-8558487d955c
  modified: 2026-09-18T17:57:14.418Z
---

Built 2026-09-18 on branch `feat/provider-switch` (worktree `.maestro/worktree/provider-switch`,
commits 18889b9f + 87343596, merged to local main as af1ce76c, not pushed). Reina picked "option 1, switch in place" over "continue in a new
chat" after seeing both in `docs/research/provider-switch/demo.html`.

- Trigger: `Mutate setChatConfig` whose `config.harness` differs from `doc_host.harness_for(chat)`
  calls `SessionsEngine::switch_harness` = `interrupt` then `tombstone_harness_session`.
  Interrupt first is mandatory: a parked steerable child emits `Done { session_id }` on teardown and
  `remember_harness_session` would overwrite the tombstone with the OLD harness's id, which the new
  harness would then receive as `--resume`/`thread/resume`.
- Replay: `Inner::harness_prompt` (sidechat wrap first, else) wraps the first run after an explicit
  empty-string tombstone with `<provider_switch>` + `<previous_conversation>` built by
  `bounded_source_copy` (48k chars, system entries skipped, the current user entry excluded by id).
  Do NOT key replay on `resume == None`: forks and cwd moves also start fresh and must not get it.
- Anchors: `AgentEvent::SessionTombstoned {}` is a journal-only record published by every
  tombstone; `Inner::anchors()` now returns `Anchors { live, dead }`. Fork refuses a dead reply
  ("previous provider"), rewind onto a dead reply takes the tombstone path.
- UI: `harness_locked` is gone; `Pickers::viewed_harness` browses a tab without committing
  (`config.harness` stays None on an existing chat, otherwise `resolved()` would send the new
  harness on the next Run before any confirm); `pick_foreign_model` parks
  `PendingModelSwitch { harness: Some(..) }` behind the same dialog as the model switch.
- Chip trap (87343596): a chat keeps its draft id, so canvas picks in `Pickers::config` survive into the
  existing chat and outrank the row; `update_chat_config` now clears them after stamping the row.
- Packet card (2026-09-18, ef202d84, fast-forwarded into local main 2026-09-18, not pushed): `drive_run` appends
  `MessagePart::Handoff { harness, text }` (doc kind `handoff`, body field `handoff`, never
  `text`) to the first post-switch user entry; `rows_for_entry` emits `RowKind::Handoff` under
  the bubble and moves the timestamp/copy strip onto it. `entry_fingerprint` hashes every
  part's id + byte_len, so the live append re-splices without a reopen. The header names the
  harness, not the model: the transcript has no model catalog. Since f1f86570 the packet is built in `setChatConfig` and lives on the divider entry
  (`write_system_note_with`); `harness_prompt` sends that text while the divider is the newest
  entry and only rebuilds (recording on the user entry) after a re-sent first turn. Known gap: a
  steer that lands while still tombstoned (sessions.rs steer path) wraps a packet but records none.
- Mark stack (2026-09-18, 9866e014, fast-forwarded into local main 2026-09-18, not pushed): `Chat.previous_harnesses` (row field
  `previousHarnesses`, lenient decode) is appended by `RegistryDoc::set_chat_config` when the
  harness changes; the Loro `WorkspaceDoc` only round-trips it (no live writer outside its
  tests). `pickers::chat_harness_marks` + `harness_mark_stack` draw history-then-current in the
  sidebar row and session tab. gpui layout trap: a negative `ml` on a flex child shrank the
  container to one mark and the rest spilled under the title; explicit width + absolute
  children is the pattern. Tab ghost, drag payload and split header still show one mark.
- One-line packet (a69defbe) + fold (2026-09-19, 239b2d70, on local main, not pushed): the
  packet renders as "N messages · X chars handed to Y as text · view" with the verbatim text
  in a popover. `rpc.rs` `unanswered_switch_note` sees a provider divider as the newest entry
  and the next switch `truncate_from`s it, folding label AND hint onto the harness the chat
  really left (`fold_switch_note`, parses the picker's "Provider changed from X to Y." text,
  only the UI writes notes); A→B→A writes no divider and the packet lands on the next user
  bubble. `RegistryDoc::set_chat_config_after_unsent_switch` skips the history append so the
  harness in between leaves no mark. Rows written before 239b2d70 keep their stale history
  (Dev 16 lab chat "hi" = [mock, codex]); prod engine had zero rows with history. Known gap: a
  same-harness "Model changed" note after the divider hides it from the fold.
- Flagged, not built: tag `Chat.harness_session_id` with its harness; enforce the lock engine-side
  for `RunRequest.harness` (any client can still dispatch on a foreign harness with the row's id).

**Why:** the session id carried no harness tag, so unlocking the picker alone would have sent a
Claude uuid into Codex's resume; the traps above each cost a read-through of sessions.rs to find.

**How to apply:** when touching resume, fork/rewind or the picker's harness rail, read
`switch_harness`, `harness_prompt` and `anchors` in `crates/engine/src/sessions.rs` first. See
[[zeron-fork-worktree-and-dev-bundle]] for the worktree/target-dir rule used to build it.
