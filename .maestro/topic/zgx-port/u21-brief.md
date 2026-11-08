# Brief: U21, 2g threads and sub-agents

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U20 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`: `## Chat header and transcript` > `### Sub-agent, delegate and thread rows`, the "Message from/to", "by {creator}" and thread rows of `### User message row (RowKind::User)`; `## Working row, pills, composer, footer` > `### At menu` (thread rows; task rows stay left: no Tasks in zgx), `### Side chats and child threads`; and the "Threads across chats" item 1 of `## Daily use: what zgx lacks`. Also U17's leftovers named in NOTES: the #1171 part, and the Sidecar's Stop all (it calls unfiltered `all_tasks()` with no capability gate; gpui takes stoppable agents and shells: settle it here). Update the verdict cells of the rows you work on.

## Behavior to deliver

Reina runs threads across chats every day: an agent starts a thread, messages another chat, delegates to another harness, and Reina mentions a thread by typing `@`. On zgx, as on gpui:
- `@` lists threads (harness mark, title, status badge, project, "Threads" heading), searchable as typed, taken with arrows and Enter or Tab; the open thread is refused as today.
- The transcript shows "Started thread" with title, Open and hairline; "Message to [logo] Chat", dim while pending, or "Couldn't message"; "Message from"; the delegate chip (harness mark, title, role and model, state and elapsed, spinner, open arrow); the route badge; the native route row with Open subagent; the limit card under a delegate (Switch to X or Wait, countdown, Cancel) and the limit notice in a chat's own composer.
- Spawn cards: bordered, brand or model tile (U17's `agent_brand_icon` rule), the model or agent-type tag, running spinner, failed tint, accent border while its tab is open, the open arrow; agent spawn groups always open.
- Child threads: "Subagent of parent" with Open parent, opening a child by kind with the 10 s pending while it arrives, kind marks with brand, opening the agent of a thread by label.

Reference: `crates/ui/src/transcript.rs` (the lines in the rows), `crates/ui/src/composer/mentions.rs`, `crates/ui/src/limit_card.rs`, `crates/ui/src/composer/limit_notice.rs`, `crates/ui/src/shell/side_chats.rs`, `crates/ui/src/shell/children.rs`. Memory notes in `.maestro/topic/zgx-port/memory/`: `zeron-thread-mention`, `zeron-list-threads-links`, `zeron-delegate-task`, `zeron-create-thread-profile`, `zeron-child-input-wake`, `zeron-session-status-and-subagent-sinks`, `zeron-subagent-brand-icons`, `zeron-sidecar-agent-model`, `zeron-thread-tools-lab-and-sweep-gotchas`, `zeron-resumed-subagent-no-pill` (do not fix it here: it waits for after U29 on the Mac).

Upstream #1171 and #1186 are named by SPEC; the cloud cannot read them: put them on the Mac list with what to check (whether their transcript block and thread rows differ from what you built).

Habits, each proven by a Luau test where one can prove it:
- Opening a thread or child from a row leaves the current chat where it was (scroll and draft), and Back returns.
- A row's state is never ambiguous: pending, sent, failed, running, done each read differently in words, not only colour.
- Idle 0 frames with settled rows; a running spinner ticks only while running.

## Mock

Extend the mock seed so it has: a thread started by an agent, a message sent and one failed, a message received, a delegate on another harness (label data only, never a real run) running and finished, a route badge, a limit hit with a countdown, a child of each kind. Send only on `mock` chats.

## Keep

U15 to U20 as landed, U17's pills and roster. zgx's strengths: the 6-pane tree (a thread opens in the pane the click came from), Find in chat, private text, plugins, themes, zh-Hans. Too many doors: where zgx has a second way, say which you kept.

## Owned scope

`apps/zgx/ui/ds/activity.luau`, `ds/transcript*.luau`, `ds/composer_mentions.luau`, `screens/chat/**`, `screens/sidecar.luau` for Stop all only, `screens/panel/**` for child tabs, `apps/zgx/src/chat.rs` and other `apps/zgx/src/*` when Luau cannot reach data, v2 copies, fixtures, tests, locales. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau` (the sidebar's "by {creator}" is already HAVE from U12).

## Proof

Luau tests for `@` threads, each row kind and its states, Open parent and child pending, the limit card's choices and countdown, Stop all's filter; Rust tests for host changes (row shapes from engine entries). Falsify the pending dim, the self refusal, Stop all's filter. Visual parts (cards, tiles, borders, tints, both themes, narrow pane, side by side with gpui `Zeron Dev 72`) go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u21-report.md`. Working tree only, nothing committed.
