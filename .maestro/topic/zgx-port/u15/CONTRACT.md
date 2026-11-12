# U15 shared contract (host and Luau)

Read this with `.maestro/topic/zgx-port/BRIEF-COMMON.md` (rules for running things) and the gpui digests `u15/gpui-attachments.md`, `u15/gpui-controls.md`, `u15/gpui-menus-queue.md`. Upstream PR diffs (read only, on another base, hand-port): `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u15/pr1150.diff`, `pr1237.diff`.

Repo rules that bite: no comments except a one-line why; working tree only, no commit; do not rustfmt `apps/zgx`; every Luau save hot-reloads into Reina's running windows, so never leave a file broken: small changes through Edit, large rewrites written to the scratchpad then `mv`d into place. Strings: `ui/locales/en.json` and `zh-Hans.json` through `python3 apps/zgx/tools/i18n.py merge <fragment.json>` (it holds a lock; it reformats `"spend": { "title": ... }`: undo that side effect); `ds.*` keys regenerate `ui/ds/locale_en.luau`. Give zh-Hans real translations with `i18n.py apply`.

Running: the seven variables in BRIEF-COMMON unset. Luau tests with a name filter only: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli/bin/zgx test ui <filter>`, from `apps/zgx`. Do not launch or drive any Dev window: the lead drives Dev 64. A new host action must be called so an old host reads as absent, not as an error: `pcall` around `ui.call` (it raises `no host action named ...` synchronously) and fall back to today's behaviour. A session field an old host lacks is nil: treat nil as today's behaviour.

## Session value additions (`chat.session`, `session_value` in src/chat.rs)

| Field | Shape | Meaning |
|---|---|---|
| `steers` | bool or nil | `supportsSteering && steeringMode == step-boundary`. nil: agent not in the catalog yet (row reads "Waiting for provider capabilities") |
| `prediction` | string or nil | `WatchComposerPrediction` text |
| `limit` | `{ resets_at: number?, auto: bool, to_label: string?, to: bool, preselect: string? }` or nil | From `WatchLimitResumes`. `to_label`: offer target's model label else harness name |
| `stopped` | bool | gpui `resume_offer`: not running and last entry stopped (`turn_stopped`, crates/doc/src/schema.rs) |
| `work_tree` | `{ path, folder, branch: string?, state: "detached"/"fresh"/"ahead"/"merged", commits: number, dirty: number, removed: bool }` or nil | `chat.workTree`; `folder` last path part. Base branch is `branch` on the session |
| `compacting` | bool | gpui `chat_compacting`, only so `/compact` can refuse |
| `queue[i].cargo` | `attachments_value(paths)` | a row's files; absent when none |
| `queue[i].review` | true | `deliveryGate.kind == "reviewRequired"` |

Catalog harness entries (`catalog_of`) also get: `access_modes` (list of "supervised","edits","full"; empty means offered is only full; nil only when the descriptor lacks data), `supports_plan` (bool), `plan_asks` (claude-code or mock), `steers` (bool), `compaction_unsupported` (string reason or nil).

## Host actions

| Action | Args | Answer |
|---|---|---|
| `chat.send` (changed) | also `steer_now: bool`, sent as `steerNow` on `QueueMessage` | queued: the queued row's id; else nil. Rejects with `"too_large"`, `"unreadable"`, `"not_file"`, `"too_large_remote"` as well as today's words |
| `chat.queue` (changed) | op `"send"`: row with files `SendQueuedMessageNow`; else `SteerQueuedMessageNow` (gpui: both Steer and Send next, never an interrupt). Row shown in the transcript at once where it will run now. `row_call` retry from PR 1150. Promise rejects on refusal; `"gone"` when the host says the row had left | |
| `chat.steer_all` | `{ id, items, message_id }` | PR 1150 |
| `chat.paste_text` | `{ text, name }` | path of a file in the pasted folder (src/pasted.rs), written off thread |
| `chat.read_text` | `{ path, session? }` | `{ text, lines }`; local read, or `ReadAttachmentChunk` routed to the chat's host when the session is on another device; rejects past 32 MiB |
| `chat.stat_files` | `{ paths }` | list of `{ path, size, is_file, readable }` |
| `chat.limit` | `{ id, op: "switch"/"wait"/"cancel"/"arm" }` | `ResolveLimitOffer` (switch, wait) or `SetLimitResume` (arm: auto true, cancel: auto false), routed |
| `chat.compact` | `{ id, focus? }` | `CompactChat`, rejects with the reason text |
| `chat.set_work_tree` | `{ id, path? }` | `Mutate setChatWorkTree`, routed |
| `chat.refs` (changed) | | rows also carry `state`, `commits`, `dirty` |
| `chat.prediction_consume` | `{ id }` | drops it locally at once, as gpui's send |
| `chat.invocations` (changed) | | rows: `detail` is `invocation_detail` (`desc · <hint>`), order per `with_zeron_commands` (btw, compact, then built-ins) with `computer-use` filtered out (U25), each extra row flagged: `plain: true` (inserted as `/name`, no link), `terminal_only: true`, `blocked: "<reason>"`. Failing list named per PR 1237 (`failed = "commands"|"skills"`, English sentence kept as `warning` for old callers) |

`chat.interrupt` stays `{ kind = "interrupt" }` with no teardown (same as gpui, proves Stop keeps sub-agents).

A prompt equal to `RESUME_PROMPT` (crates/proto/src/agent.rs) shows as a line row `line = "resumed"`, `hint` the prompt.

## Who owns what (one writer per file; ask the lead for anything else)

- HOST: `apps/zgx/src/**`, Rust tests there.
- MENUS: `ui/ds/composer_mentions.luau`, `ui/ds/mention_tokens.luau`, `ui/screens/chat/invocations.luau`, `ui/screens/chat/zeron_commands.luau`, new `ui/screens/chat/completions.luau`.
- QUEUE: `ui/ds/composer_dock.luau`, new `ui/screens/chat/queued.luau`, `ui/screens/chat/asks.luau`, new tests.
- CARGO: `ui/ds/composer_cargo.luau`, new `ui/ds/pasted_text.luau`, `ui/screens/chat/shared.luau`, `ui/screens/chat/appshots.luau`.
- LEAD: `ui/ds/composer.luau`, `ui/screens/chat/composer.luau`, `ui/screens/chat/lane_tab.luau`, `ui/screens/chat/store.luau`, `ui/screens/shell/**`, `ui/chat_fixture.luau`, v2 copies, the checklist, the report.

A delegate that needs a line in a lead-owned file writes the exact change in its handback, does not edit it. Handback: under 40 lines, what changed, props or functions the lead must wire (names and signatures), tests run with results, what was left and why. Do not paste code the lead does not need.
