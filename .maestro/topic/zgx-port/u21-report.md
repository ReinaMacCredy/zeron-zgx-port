# U21 report: 2g threads and sub-agents

Base: HEAD `2545a18` (U20 committed). Cloud, Linux, branch as checked out. Working tree only, nothing committed, no push, no zgx fork change, no `crates/**` change. Mock only: no real model ran, no Haiku or Luna.

## What changed, per feature

| Feature | What changed | Proven by | Layer |
|---|---|---|---|
| Spawn cards | `ds/transcript_threads.luau` `Spawn`: bordered card, 18 tile with the spawn's maker mark else the chat's (U17's `agent_brand_icon` rule), "Agent" + title, the tag (model the spawn named, labelled by its maker's catalog, else `subagent_type`: `src/chat.rs` `spawn_tag`), state in words (Running, Done, Failed, Stopped), spinner only while running, danger ink once failed, accent edge while its tab is open, open arrow | Luau `threads: spawn cards ...`, `threads: a spinner stands only beside what runs` (2, then 0 once settled), `threads: an open tab gives its card the open state`; Rust `rows_for_threads_across_chats_come_from_the_engine_s_parts` (tag) | Luau, Rust |
| Agent groups always open | `ds/activity.luau`: a group made only of spawns, delegates or threads is a column of cards, no header, no fold (gpui `tool_group_collapses` false). `src/chat.rs` genus: delegate_task joins the Agent genus, a bound create_thread is its own Thread genus | the threads tests read every card without opening anything; Rust test (group kinds) | Luau, Rust |
| Delegate chip | `Delegate`: harness name and mark, title as the child is listed now, `role · model` (the model as the catalog labels it, after review), route badge, state words as gpui's `delegate_state_text` ("Running", "Completed in 2m 3s", "Hit usage limit"), spinner while running, open arrow; opens the child in this chat's panel. Data: `src/chat.rs` tool kind `delegate` with `delegate = { ref, title }` (title from the doc's `title`, the only key the doc keeps, else `task`); `src/sessions.rs` child rows gain `delegated_end`, `route`, `delegated_by`, `created_by` | Luau `threads: a delegate says ...`; Rust `a_delegate_s_row_says_how_it_ran_and_whose_it_is` | Luau, Rust |
| Route badge | `RouteBadge`: "routed" (accent), "chosen by agent" (warning), "fell back (Claude quota, resets 4:00 PM)" (info tone, gpui's ansi cyan); role in its tooltip. `src/chat.rs` `route_value` (zeron_proto `route_short_reason`) | Rust (labels, unknown source reads as none), Luau | Rust, Luau |
| Native route row | `src/chat.rs` `native_route_block`: a tool with `delegateRoute` and no child is its own block; `Delegate { native }` on the chat's own agent ("Agent native"), badge, nothing to open (gpui's `render_native_route` opens nothing either) | Rust, Luau `threads: a native route ...` | Rust, Luau |
| Started thread | `Started`: chat glyph, "Started thread", title as listed now (else the call's), badge, "·", Open, hairline. Open opens the thread in this chat's panel | Luau `threads: Started thread ...` | Luau |
| Message to / Couldn't message | `src/chat.rs` `sent_blocks`: zeron_proto `outgoing_messages`, one block a recipient, out of the tool group; `Sent`: "Sending to" (dimmed 0.65) while it's on its way, "Message to" once sent, "Couldn't message" (danger ink) on failure; chat resolved as the MCP server does (`shared.resolve_chat`: id, unique id prefix, unique title); click opens it | Rust `a_message_on_its_way_is_dimmed_and_not_once_it_lands` (opacity 0.65 then 1), Rust row shapes, Luau `threads: a message to another chat reads its state in words` | Rust, Luau |
| Peer message, wake, auto-continue | `src/chat.rs` user rows carry `from_chat` (`fromChatId`), `wake` (`wake_task_ids`), `steps` (`step_handback_threads`), `clock`. `ds/transcript.luau` `voice_of`: from this chat itself, "Auto-continue" over the bubble; a delegated child's wake, `Wake` ("Delegated task “Review the diff” finished", Open subagent, hairline) in the bubble's place; any other thread, `From` (mark, title a way over to it, clock, hairline) over the words as prose, not a bubble | Rust `a_message_from_another_thread_says_whose_and_what_woke`, Luau `threads: a peer's message ...` | Rust, Luau |
| Message from | Already built (`sender_line`, earlier unit; checklist row was stale) | Luau tests/chat_sender | Luau |
| Limit card under a delegate or a started thread (after the group's cards, after review) | `src/chat.rs` `offered_limits` keeps other chats' limit rows with an offer from the same `WatchLimitResumes` frame, `limit_value` gains `chat`, `act_at`, `target` ("Codex · GPT-6.1 · High"), `to_mark`, `harness`; `chat.limit` takes `hold`. `LimitCard`: title, reset words, Switch to [mark] target (keeps transcript) and Wait for reset as radios, countdown "Switching in N s" with its bar and Cancel (hold), the act button (Switch now / Wait now); picking against the countdown's own choice holds it first, as gpui's | Luau `threads: the limit card offers ...` (countdown read against the wall clock, Cancel, Wait, act, card gone once resolved); Rust `a_delegate_s_limit_offer_is_published_with_its_countdown` | Luau, Rust |
| Limit notice in the chat's own composer | Already built (earlier unit) | Luau `a limit says who and when ...` | Luau |
| `@` threads | `screens/chat/completions.luau` `thread_items` (gpui `thread_matches`: this device, its project first, then the rest, never the open chat, at most 6, title or id prefix); `ds/composer_mentions.luau` thread rows under "THREADS", a "FILES" heading over the files when threads show; row: mark, title, status in words and hue (Working with spinner, Input, Failed, Done), project at the right; Enter or Tab takes it: its token goes (`consume`) and the chat lands as zgx's chat chip (`shared.mention_chat`), sent as Zeron's chat link | Luau tests/chat_thread_mentions (5) | Luau |
| Child tabs | `screens/chat/lanes.luau` `open_child` (at once if listed, else pending 10 s while the parent stays open), `open_agent_of` (by label), `open_thread` (a child in its parent's panel, else the chat), `child_row`, `is_open`; `screens/panel/init.luau` `open_ids` hook; `lane_tab.luau` owner line "Subagent of {parent} · Open parent" between a delegated child's transcript and its composer (after review), `TabIcon` by kind (agent's thread and subagent: the provider's mark; fork: git-branch; side chat: its icon) | Luau tests/lanes_children (6) | Luau |
| Sidecar Stop all | `screens/chat/roster.luau` `stoppable` (gpui `stoppable_runs`: roster agents that can stop, shells only where shells can be stopped, never another task kind), `Pills.stop_all`; the Sidecar's foot shows only while something can stop | Luau tests/sidecar_stop_all (3) | Luau |

Habits:
- Opening a child from a row leaves the chat where it was: it opens in this chat's panel, the route and the draft stay (Luau `threads: a child opened from a row leaves the chat where it was ...`). Another chat opened from a row, coming back finds the draft; the reading place on return is tests/transcript_places' (already proven), Back itself the shell's router (tests/swipe). On the chat fixture Back has no router, so the test steps the route to the chat as Back does.
- States in words: every state above has its own words (Luau tests read the labels).
- Idle: settled rows run no script (Rust `rows_at_rest_run_no_script_once_the_countdown_is_gone`: 0 script calls over 180 frames after `threads_settle`; the countdown does tick while it counts). Running agents tick U17's pill dots (about 170 calls in 3 s with two delegates running); that is the pill row, not these rows. Linux Dev (Xvfb, software rendering, not the Mac's number): 0 frames over 10 s idle on the chat that ran the thread script. Spinners exist only for running rows (count test).

Too many doors: a thread is mentioned by `@` (new) or by dropping a sidebar row (U15); both land as the same chip. Kept both, as gpui has both. Opening a child: the card, Started thread's Open, the wake's Open subagent, the Sidecar row, the roster row; all through `lanes.open`, one tab per child.

## Mock

The engine's mock can't make most of these rows here: `ZERON_MOCK_DELEGATE` calls the real `delegate_task` through `zeron mcp`, which `/opt/engmini` does not have; create_thread, routes, offers and wakes need the engine's thread tools. So the seed is a fixture: `ui/chat_fixture.luau` `threads_seed` (s1's children: a thread an agent started, a delegate on Codex running and fallen back from Claude's quota, one finished and routed, one on its limit with an offer counting down from 20 s, a side chat, a fork; its transcript: Started thread, three delegates, a running and a failed spawn, messages on their way, sent and failed, a native route, a peer's message, a wake, an auto-continue) with `threads_settle`, `thread_sent_lands`, `thread_limit_gone`, `threads_listed`, `mention_s2`; `ui/lanes_fixture.luau` `open_delegate`, `open_late`, `late_arrives`, `open_agent_label`, `open_fork`. Labels only (Codex, gpt-6.1), never a run.

Live on the Linux Dev with `ZERON_MOCK_SCRIPT=.maestro/topic/zgx-port/u21-wip/threads-script.json` (template `threads-script.tmpl.json`; mock chats only): the script's three `zeron.send_message` calls (sent, failed, held 6 s) showed as "Called 3 tools · 1 failed", not as Message to rows. Cause: `crates/doc/src/parts.rs` `sanitize_tool_call` drops an MCP call's input before it enters the doc and `zeron_badge` keeps nothing for `send_message` (only `delegate_task`'s `title`), so `outgoing_messages` sees no recipient. gpui reads the same doc, so at this tree gpui shows no Message to row from a live engine either. Not fixed (`crates/**` is out of scope); on the Mac list (U21-M9). A side chat opened from the composer: its tab, no owner line (layout shot `shots/u21-linux-side-chat.png`, layout only). A routed header typed into a chat by hand did not parse as a sender (the composer's text is not the engine's header; not pursued: the row is tests/chat_sender's).

## Falsifications

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| Pending dim | `then 0.65 else 1` made `then 1 else 1` | Rust: `on its way: dimmed (1)` | yes, test green |
| Self refusal in `@` | `c.id ~= scope.exclude` made `true` | Luau: 2 of 5 `@ threads` fail (`expected true to be false` at :22 and :80) | yes |
| Stop all's filter | task kind check made `true` | Luau: `expected "sh1,sh2,ag1,mon" to be "sh1,sh2"`, and `expected 1 to be 0` | yes |

## Tests against the Linux baseline

`/tmp/cloud/full.sh u21` after the last edit, nothing else running (Dev quit):
- UI: 1198 passed, 25 failed. New reds: none but 14 "script exceeded its time budget" flakes, each green when rerun alone by `compare.sh` (new_project 4, settings_archived 2, settings_agent_profiles 2, new_project_cloud, shell_in_place, settings_in_place, session_tabs, pane_floor, reduce_motion; none of them touch these files). 5 baseline reds passed this run (the `appearance_frame` flakes). The other 11 are the baseline's.
- Host `cargo test --no-fail-fast --tests`: 601 passed, 13 failed. One new red, expected: `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, naming exactly `screens/chat/lane_tab.luau` and `screens/panel/init.luau`, whose v2 copies were brought over; the Lead runs `ZERON_V2_BLESS=1`. The other 12 are the baseline's.
- New tests: Luau 24 (chat_threads 10, chat_thread_mentions 5, lanes_children 6, sidecar_stop_all 3), Rust 6 (`chat::tests` 3, `sessions::tests` 1, `thread_rows_tests` 2), all green.

Two earlier tests changed: tests/chat_actions `@ lists the session's files ...` and `an @ pick goes out as Zeron's file mention` typed `@chat`, which now also lists the chats titled "... chat" first under Threads (gpui's order: Threads above Files), so Enter took a thread. They type `@chat.` now, a one-line why beside each.

## Upstream PRs (cloud can't read them)

On the Mac list, U21-M8: #1171 and #1186.

## Defaults Reina should see at acceptance

1. A message on its way says "Sending to" (and is dimmed); gpui only dims "Message to". Spawn cards say Running, Done, Failed or Stopped beside the tag; gpui's say nothing (spinner, tint). Both for "state in words, not only colour".
2. `@` leaves the open chat out (gpui's exclude); dropping it still says "This is the open thread".
3. `@chat` lists matching threads first, so Enter takes a thread before a file whose name holds the same word (gpui's order).
4. A thread picked from `@` lands as zgx's chat chip (as a dropped row does), not as gpui's inline link text.
5. The route badge has a tooltip (its words and role), not gpui's popover (Ran as, Asked, Why, Routing and Usage links).
6. The limit card's countdown steps once a second (words and bar).
7. Cards have no fill at rest (gpui ink 3%), `$hover` under the pointer; tiles `$hover` (gpui ink 8%). To sample on the Mac.
8. The owner line stands between the transcript and the composer, as gpui's `render_side_chat` stacks it (corrected after review: it first stood under the composer).
9. `@` doesn't leave out "drafts": zgx lists no unsent chats.
10. `open_agent_of` (by label) exists with its 10 s wait but no zgx surface calls it: gpui's only door is the Cmd+I tray, MISSING in zgx.

## Rows left

- Route badge popover: PARTIAL (tooltip only).
- Thread mention chip with the thread's brand mark inside a sent bubble: unchanged PARTIAL; it is `ds/markdown.luau`, outside this unit's files.
- Open agent of a thread by label: PARTIAL, no door (tray MISSING).
- Visual rows (spawn card, delegate chip, limit card, child kind marks): PARTIAL (Mac proof U21-M1 to M4).
- Live Message to rows: blocked by the doc's sanitize (U21-M9), engine-side.
- Task rows in `@`: left, no Tasks in zgx (brief).
- U17 leftover #1171: the transcript block is the always-open card column gpui has at this tree; whether #1171's "block with stacked marks" differs is U21-M8. Stop all: done (above).
- `zeron-resumed-subagent-no-pill`: not touched (after U29, per brief).

## Mac proof list

- **U21-M1 spawn cards.** zgx Dev 64 with the chat fixture seed is not reachable on the Mac app; use a gpui Dev 72 and a zgx Dev 60 on the same mock with `ZERON_MOCK_SUBAGENT=1 ZERON_MOCK_DELAY_MS=400` (two spawns, one running then done). Shots `shots/u21-m1-spawn-{dark,light}-{gpui,zgx}.png` side by side; sample the card's edge, fill, tile and arrow tile at rest and under the pointer, the failed ink (run with `ZERON_MOCK_ERROR=1` if it fails a spawn, else the fixture on `zgx test ui` is the only failed one), the accent edge with its tab open; a narrow pane (panel at 360). Compare with gpui `ink(0.03)` fill, `hairline(0.07)` edge, tile `ink(0.08)`. Also the column's spacing (review 18): gpui rows are 38 high with the 30 card centred (4 above the first card, 4 below the last, 8 between); zgx has `pt = 2`, `gap = 8`. Measure the first card's top, the gaps and the last card's bottom to the next row on both and name the difference. Then the same group with a delegate on its limit: the limit card stands after all the group's cards on both.
- **U21-M2 delegate chip, route badge, native chip.** On a Mac with a mock delegate (`ZERON_MOCK_DELEGATE='[{"task":"Port the parser","harness":"mock","title":"Port the parser"}]'`, which needs the `zeron mcp` the Mac build has), gpui Dev 72 against zgx: harness mark, title, meta, state words, spinner, arrow; routed and fell-back badges' tones (gpui accent, warning, ansi cyan; zgx accent, warning, info). Both themes.
- **U21-M3 limit card.** `ZERON_MOCK_LIMIT_SECS=600` with `ZERON_MOCK_LIMIT_MATCH` on the delegate's task, so the child stops on a limit with an offer; compare the card's warning wash and edge, radios, the countdown bar's motion (zgx steps each second; gpui ticks its bar), Cancel and the act button. Frames during the countdown, and 0 once resolved.
- **U21-M4 child tab marks and owner line.** Open a delegated child, a fork and a side chat as tabs on both apps; the tab glyphs (agent's provider mark, git-branch, side chat). On the delegated child's tab, shot `shots/u21-m4-owner-{gpui,zgx}.png`: "Subagent of {parent} · Open parent" sits between the transcript and the composer on both (zgx: inside the docked composer's slot, above the box); scroll the transcript up and check the line stays readable over what runs behind it (zgx's dock floats over the transcript, gpui's does not), both themes. Then press Open parent with the parent open: on both it changes nothing (the parent is already the open chat); note any place where gpui's does more.
- **U21-M5 `@` threads.** Type `@` in a chat with three other chats, one working: real popup pixels via popcap (`ZGX_POPUP_WINDOWS` default), compare heading, mark, status badge hue, project column with gpui's. Keystroke feel of Arrow, Enter, Tab.
- **U21-M6 thread lines.** Started thread, Message to (if U21-M9 allows), From, wake, Auto-continue: side by side, both themes, hairline tone against gpui's `border.opacity(0.6)`.
- **U21-M7 idle and spinner frames.** `zeron app frames` over 10 s idle on a chat with settled spawns (must be 0), and during a running spawn (spinner only), baseline at `2545a18`.
- **U21-M8 upstream #1171 and #1186, to read.** Whether their transcript block (a reply's subagents as one block with stacked marks; a subagent child kind) and thread rows differ from the cards, delegate chip, Started thread and Message rows built here; whether either changes `sanitize_tool_call` for `send_message`.
- **U21-M9 live Message to.** On gpui Dev 72 with a mock script that calls `zeron.send_message` (`.maestro/topic/zgx-port/u21-wip/threads-script.tmpl.json`, `@PEER@` set to a chat's title): does gpui show "Message to" at all? At this tree the doc drops the call's input, so neither app can; if gpui does on the Mac, its engine differs.
- **U21-M10 live delegate round trip.** With U21-M2's mock delegate: the chip binds to the child, the wake row with Open subagent arrives in the owner, the child's tab shows "Subagent of" and Open parent goes back with the owner's place and draft kept (Back with the real router).

## Files touched

Host: `apps/zgx/src/chat.rs`, `apps/zgx/src/sessions.rs`, `apps/zgx/src/main.rs`, new `apps/zgx/src/thread_rows_tests.rs`.
UI: new `apps/zgx/ui/ds/transcript_threads.luau`; `ds/activity.luau`, `ds/transcript.luau`, `ds/composer_mentions.luau`, `ds/locale_en.luau` (regenerated), `locales/en.json`, `locales/zh-Hans.json` (spend reformat undone), `screens/chat/completions.luau`, `lane_tab.luau`, `lanes.luau`, `pills.luau`, `roster.luau`, `session.luau`, `shared.luau`, `store.luau`, `screens/panel/init.luau`, `screens/sidecar.luau` (Stop all only).
Fixtures and tests: `chat_fixture.luau`, `lanes_fixture.luau`, new `tests/chat_threads.test.luau`, `tests/chat_thread_mentions.test.luau`, `tests/lanes_children.test.luau`, `tests/sidecar_stop_all.test.luau`; `tests/chat_actions.test.luau` (two queries).
v2 copies changed (the Lead blesses): `ui/templates/zeron-v2/screens/chat/lane_tab.luau` (TabIcon, owner line, threads), `ui/templates/zeron-v2/screens/panel/init.luau` (open_ids, TabIcon).
Checklist: verdict cells of the rows worked on, and Daily use item 1.
Scratch: `.maestro/topic/zgx-port/u21-wip/` (mock script), `shots/u21-linux-side-chat.png`.

No new setting, so no settings table. Folders left: `/tmp/cloud/dev` (Dev data, quit), scratchpad `u21/` (backups, a UI copy used to bisect).

## Incidental findings, not fixed

- `crates/doc/src/parts.rs` `zeron_badge` keeps no key for `send_message`, so "Message to" can't appear from the doc (U21-M9).
- With two delegates running, U17's pill dots cost about 170 script calls in 3 s of frames (each dot's opacity a function). Not this unit's; worth a look with the pill row's cost.

## After review

Answers to `u21-review.md`, on top of HEAD `586e5b7`. Working tree only, nothing committed.

### Must fix

1. **Bound after build: fixed.** `ds/transcript_threads.luau` `Spawn` and `Delegate` are now a `ui.presence` keyed on what the card is built from, so the card is built again when the engine stamps its chat: for a spawn its `subagent.ref` and mark; for a delegate its ref, the child's harness, mark, icon and route. The state, title, meta, spinner and accent edge stay reactive inside. `Delegate` takes `ref` and `title` as functions (`ds/activity.luau` `card_of` reads them from the tool now). The limit card is no longer built inside the chip (see 5). Test: `threads: a spawn and delegates bound after their cards are built open, and the limited one gets its card`. It seeds the transcript with `t2`, `t4` and `t5` unbound in the same command, before any frame (`chat_fixture.luau` `threads_seed_unbound`), then runs `threads_bind`. Then it expects: "Codex Port the parser Running" as a button; "Claude Code Run the benchmarks Hit usage limit"; `#delegate-t4 >> .thread-open-arrow`; `#limit-card-dg-lim`; and Open subagent on the spawn opening its lane. Falsified: with both presence keys made constant, it fails at :166 (`expected false to be true`, the Codex chip). Restored, green.
2. **Catalog label: fixed.** `Threads.model_label(harness, model)` (`screens/chat/shared.luau` `threads_for`) reads `store.catalog`, which is reactive, so the label follows the catalog as it loads. The match is on the model's value and harness. A model missing from the catalog falls back to the id's last part, as before. The native route passes the chat's own harness with its model (`agent()` now returns `harness`). The unused `model_label` prop is gone. The fixture's seed adds Codex's `gpt-6.1` ("GPT-6.1") to the catalog. The test now expects "builder · GPT-6.1" and "reviewer · Opus". Falsified: with `model_label` returning nil, the delegate test fails at :33. Restored. Left: gpui's curated and remembered fallbacks (`model_display_label`) have no zgx counterpart, so a model missing from the catalog still reads as its id.
3. **Owner line placement: fixed.** `screens/chat/lane_tab.luau` `owners(chat, split)`: the line now goes inside the docked composer's slot, above the composer (`Dock.Dock { composer = ui.column { owners(...), composer(...) } }`). The dock's measured height includes the line, so the transcript's foot keeps clear of it. A scratch tree read on the lanes fixture puts `#delegate-owner-dg-1` at y 786-810 and the composer's textbox at 811 and below. The scratch test was deleted. Still hidden in splits (13, unchanged). The shot is on U21-M4, which now also checks how the line reads over a scrolled transcript: zgx's dock floats over the transcript, gpui's composer does not. Same change in the v2 copy.
4. **Accent edge and the panel: fixed.** `lanes_card.open_ids` (`screens/panel/init.luau` and its v2 copy) now reads `shell_view.files:get()`. `panel_open` is unchanged for its other callers. Test: `children: a spawn card's open edge follows its tab and the panel hiding`. It runs on the lanes fixture, through the real panel and `lanes.is_open`, with no stub. `show_cards` adds a group of spawn cards with `threads = Shared.threads_for(...)`. Steps: open the panel, 0 open edges; open the spawn's tab from its card, 1; `panel_hide`, 0; `panel_show`, 1. Falsified with `files:peek()`: it fails at :82, the first `to_be(1)`. The peeked closed panel short-circuits the read of the tabs, so the card never re-reads either. Restored.
5. **Limit card under a started thread: fixed, at the group's foot as gpui does.** `Threads.LimitCards` sits after a card group's `ui.each` in `ds/activity.luau`. It makes one `LimitCard` per delegate or thread ref that holds an offer now, keyed by ref and `act_at` as before. So a started thread gets its card, countdown and Cancel too. Test: `threads: a thread an agent started gets its limit card under its group` (`thread_started_limited`). Falsified: with the cards removed, it and the existing limit-card test fail (:103, :179). Restored. `rows_at_rest_run_no_script_once_the_countdown_is_gone` is still green, with 0 calls at rest.
6. **Open parent test: fixed.** The test moves the route to `chat-2` first (`route_away`) and checks that `#fixture-route` reads `chat-2` before the click. `#fixture-route` now reads `route.chat:get().session`, because `route.session` is nil for a chat that isn't listed. Falsified: with `on_click = function() end` in `owner_line`, it fails at :26 (`expected "chat-2" to be "chat-1"`). Restored, green. The review's note stands: from the parent's own panel, Open parent is a no-op, as gpui's `open_chat` is.

### May leave: taken

- 9. `shared.resolve_chat`: an ambiguous id prefix now names nothing (the server refuses it), and titles are compared trimmed, as `resolve_chat_key` does. Checked with a scratch fixture, since deleted: "abc" with two id matches gives nil; "zed" finds " Zed ".
- 10. `delegate_state` counts to now when a settled delegate has no `completedAt`, as `delegate_view` does: "Failed in 3m 2s" in the same scratch check; running stays "Running".
- 14. Comments: every comment U21 added is cut to a one-line why or removed. That covers `transcript_threads.luau` (the 27-line header is gone), `activity.luau`, `transcript.luau`, `composer_mentions.luau`, `completions.luau`, `lanes.luau`, `pills.luau`, `roster.luau`, `session.luau`, `shared.luau`, `store.luau`, `sidecar.luau`, `lane_tab.luau` (both copies), `src/chat.rs`, `src/sessions.rs`, `src/thread_rows_tests.rs` and the U21 test headers. The comment "A lane's composer's height as measured, by its slot." is back on `M.dock_height`. Comments U21 didn't add are untouched.
- 16. The unused `mut` warning is fixed (it was `mount`'s `TestApp`; the test that calls `opacity` keeps its `mut`). The unused fixture command `thread_child_arrives` is removed.
- 18. No code change; the card column's spacing is added to U21-M1, as the review asked.

### May leave: left, with the reviewer's reason

- 7. Scroll and Back habits: the reading place is still covered by tests/transcript_places, and Back by tests/swipe on the shell's router.
- 8. Stop all's Sidecar wiring is still untested. The filter's falsification stands.
- 11. The peer row still drops the sender line, attachments, badges and pending dim.
- 12. Small `@` row differences: no mark stack, no "~" for no project, no running ring, status read at build.
- 13. The owner line is hidden in splits (a choice; gpui has no splits).
- 15. The `.thread-card-open` and `.sent-pending` marker nodes stay.
- 17. Harness names are still a Luau table. The catalog's harness labels are not the chip's words (the fixture's catalog says "Claude" where the chip says "Claude Code"), so swapping them in blind would change copy.
- 19. The mock seed is still a fixture (U21-M2, M3, M10).

Noticed, not fixed: a `create_thread` is a generic tool until the engine binds it, when it becomes kind "thread". `Activity` decides between cards and tree once, from `tools:peek()` at build. So a group holding only an unbound `create_thread` stays a tree row after the bind, until the group is built again. Fixing it means making the cards/tree choice in `ds/activity.luau` reactive, which is outside these findings. The common cases, spawns and delegates, keep their kind across the bind and are fixed above.

### Tests after review

UI, run by name substring: `threads` 17/17; `children:` 7/7; `stop all` 3/3; `@ ` 8/8; `lanes` 8/8; `subagent` 14/14; `panel` 71/71; `a side chat's own model` 1/1. That last test went red once when `show_cards`'s hidden group stood in the fixture's root row, because the hidden slot took a gap there. Moving the group into the left column fixed it. Host: `thread_rows_tests` 2/2, `rows_for_threads_across…`, `a_message_from_another…` 2/2, `a_delegate_s…` 2/2.

Full suites: `/tmp/cloud/full.sh u21fix` after the last edit, nothing else running. UI: 1207 passed, 19 failed. The only new reds are 9 "script exceeded its time budget" flakes, each green when the script reruns it alone: app_rail; pane_floor 2; session_tabs 2; new_project 4. None touches these files. 6 baseline reds passed this run: the 5 `appearance_frame` flakes and one `chat_actions` roll. Host `cargo test --no-fail-fast --tests`: 601 passed, 13 failed. The one new red is the expected `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, naming `screens/chat/lane_tab.luau` and `screens/panel/init.luau`; the other 12 are the baseline's.

v2 copies changed (the Lead blesses): `ui/templates/zeron-v2/screens/chat/lane_tab.luau` (the owner line moved above the composer, comments) and `ui/templates/zeron-v2/screens/panel/init.luau` (`open_ids` reads the panel reactively). `.maestro/topic/zgx-port/MAC-PROOFS.md` still has U21-M1 and U21-M4 as they were; the report's list is the current one.
