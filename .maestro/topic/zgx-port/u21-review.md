# U21 review (threads and sub-agents)

Diff reviewed: `git diff 2545a18 1326f98`. Read against `crates/ui/src/transcript.rs`, `limit_card.rs`, `shell/children.rs`, `shell/side_chats.rs`, `composer/mentions.rs`, `composer/background.rs`, `zeron_proto` (`chat_mentions`, `agent_messages`, `transcript`).

Runs (Linux, clean env): Luau `threads:` 15/15, `@ threads` 5/5, `children:` 6/6, `stop all` 3/3, the two changed `chat_actions` tests green. Rust `thread_rows_tests`, `rows_for_threads_across…`, `a_message_from_another…`, `a_delegate_s…` 7/7 green.

Reproductions ran on a scratch copy of `apps/zgx/ui` (`/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/ui`, tests `tests/zz_u21_bind.test.luau` and `tests/zz_u21_review.test.luau`). No file in the repo was edited.

## Must fix

1. **High. A spawn or delegate bound after its card is built never becomes live.** `ds/transcript_threads.luau:270-286` (Spawn: `s0`, `mark`, `on_open` are read once, at build), `:400-435` and `:502` (Delegate: `c0`, `harness`, `mark`, `icon`, `route`, `open`, and the limit-card column are all chosen from `props.ref` at build), `ds/activity.luau:121-133` (`card_of` reads `t.delegate.ref` once). `ui.each` keys cards by tool id, so the node is reused when the tool changes.
   - Why it matters: the engine stamps `subagentRef` after the call has started. The host's own test says so (`src/chat.rs` test: "Unbound (the engine hasn't stamped its chat yet)"). On a live run the card is first built unbound and is never rebuilt.
   - Reproduce: in the scratch fixture, seed `t2` with no `delegate` field and `t5` with no `subagent`, then bind both (command `u21_bind`). The delegate still reads `"Agent Port the parser Unavailable"`: no Codex name, no state, no arrow, nothing to open, and no limit card. The spawn never gets `"Open subagent scan the repo"`. gpui re-renders from the current part (`is_spawn_link`, `delegate_view`), so in gpui both open once bound.
   - Fix: read `ref`, mark and route through `now()` in closures. Make `on_open` always present and look up the ref when clicked. Show the arrow with `ui.show(function() return ref() ~= nil end, …)`. Put the limit card under `ui.presence` keyed on the current ref. The simplest alternative is to key the `ui.each` by `t.id .. (ref or "")`. Add a Luau test that binds after build; the existing tests only seed bound tools.

2. **Medium. The delegate chip shows the raw model id where gpui shows the catalog label.** The `model_label` prop exists (`ds/transcript_threads.luau:382`, `:414`), but neither caller passes it (`ds/activity.luau:126`, `ds/transcript.luau:770`). So the meta falls back to `model_word`, the id's last path segment. gpui shows `role · model_display_label(harness, model)`, e.g. "builder · GPT-5.5" or "Sonnet 4.5". zgx shows "builder · gpt-5.5" or "claude-sonnet-4-5". The test pins the wrong form (`tests/chat_threads.test.luau:38`, "builder · gpt-6.1"). The native route has the same problem (`agent.model` raw).
   - Fix: have the host put a `model_label` on each child row (`src/sessions.rs`, via `chats.label_of(harness, model)`, as `limit_value` already does for `target`) and on the native agent. Make the test expect the label.

3. **Medium. "Subagent of {parent} · Open parent" is under the composer; gpui puts it above.** In gpui `render_side_chat` (`shell/side_chats.rs:565-567`), the owner line is added before `.child(composer)`, so it sits between the transcript and the composer. zgx appends it after the dock (`screens/chat/lane_tab.luau:1238-1247`), so it lands below the composer at the tab's foot. Item 8 of the report says "under its composer, as gpui's"; that is wrong.
   - Fix: place it above the floating dock, for example inside the dock layer just above `Dock.Dock`, with the transcript's bottom pad grown by its height. Add a Mac shot to U21-M4.

4. **Medium. The accent edge does not follow the panel closing or opening.** `lanes_card.open_ids` (`screens/panel/init.luau:625-636`) gates on `panel_open()`. That function reads `files:peek()` (`:264-267`), so cards never re-read the edge when the panel shows or hides.
   - Reproduce (by reading the code): open a child from its card, so the accent is on. Hide the panel: the card keeps its accent until some tab change writes `state.sessions`. gpui's `open_children` returns empty while the right pane is closed, and `sync_open_children` pushes the change.
   - The Luau test cannot catch this, because the fixture stubs `lanes.open_ids` with a fixed table (`chat_fixture.luau`, `threads_seed`).
   - Fix: read `files:get()` in `open_ids`, and only there, since `panel_open` is used elsewhere. Add one test through the real panel: open a tab, close the panel, expect `.thread-card-open` = 0.

5. **Medium. A thread an agent started gets no limit card.** gpui renders limit cards under a group for every `is_delegate_task() || is_thread_link(tool)` child (`transcript.rs:13179-13187`), after the group's chips. zgx only adds a limit card under `Delegate` (`ds/transcript_threads.luau:502-515`). `Started` (`:812`) never reads `threads.limit`, so a started thread that hits its limit has no card, no countdown and no Cancel in its parent.
   - Fix: give `Started` the same `ui.presence(limit…)` under the line. Better, move the cards to the group's foot as gpui does.

6. **Low (but a test that cannot fail). The "Open parent" assertion is already true before the click.** `tests/lanes_children.test.luau:24-26` clicks Open parent and expects `#fixture-route` to be `chat-1`. `lanes_fixture.luau:349` opens `chat-1` at start.
   - Falsified on the scratch copy: with `on_click = function() end` in `owner_line`, the test still passes.
   - Fix: move the route elsewhere first (for example `route.open_session("chat-2")` or a fixture command) and then expect `chat-1`. Note also that when the child sits in its own parent's panel, Open parent is a no-op (`route.open_session` returns early). That matches gpui's `open_chat` in the common case, but it means the button only does something from another chat's panel or a split.

## May leave

7. **Low. Two habits are not proven by a test.**
   - Scroll: `tests/chat_threads.test.luau:150-170` proves the draft survives opening a child and another chat, but not the reading place. Reading the transcript's offset before and after would prove it.
   - Back: not exercised. `go_s1` stands in for Back. A test on the shell fixture (as tests/swipe does) would prove Back returns.

8. **Low. Stop all's sidecar wiring is untested.** `tests/sidecar_stop_all.test.luau` only calls `Roster.stoppable`. Nothing checks:
   - the foot showing only while something can stop (`screens/sidecar.luau:773-776`);
   - that the `stop_all` action routes delegated runs through `cancel_delegate` and shells through `stop_task` (`screens/chat/pills.luau:241-252`).

   The filter falsification stands.

9. **Low. `resolve_chat` differs from `resolve_chat_key`.** In `screens/chat/shared.luau:938-953`, an ambiguous id prefix falls through to a title match, and titles are not trimmed. gpui returns none on an ambiguous prefix (the server refuses it) and trims titles. So zgx can name and open a chat for a message the server refused ("Couldn't message X" linking to some X).

10. **Low. "{State} in {time}" needs `completedAt`.** `delegate_state` (`ds/transcript_threads.luau:365`) adds the time only when there is a `completedAt` (`delegated_end`). gpui's `delegate_view` uses `completed_at.unwrap_or(now)`, so a failed or stopped delegate without `completedAt` reads "Failed in 3m 2s" on gpui and "Failed" on zgx.

11. **Low. The peer row drops parts gpui keeps.** The peer branch (`ds/transcript.luau:1787-1802`) drops the sender line, attachments, badges and the pending dim. gpui keeps all of them in a peer row (`transcript.rs:11239-11320`; only the bubble becomes prose).

12. **Low. The `@` thread row differs from gpui in small ways.**
    - It shows a single mark, not gpui's `harness_mark_stack`.
    - A chat without a project shows no project; gpui shows "~" (unknown space "?").
    - There is no running-subagent ring.
    - Status is read at row build, so a thread that finishes while the menu is open still says "Working" until the list changes (`ds/composer_mentions.luau:419-431`).

13. **Low. The owner line is hidden in splits.** `if split then return nil` (`screens/chat/lane_tab.luau:1240`) hides it when a delegated child stands in a split pane of the 6-pane tree. gpui has no splits, so this is a choice, but the report should say it.

14. **Low. Comment rules.**
    - About 200 added comment lines, many of them multi-line descriptions rather than a one-line why. Examples: the 27-line header of `ds/transcript_threads.luau:1-27`, `ds/activity.luau` prop docs, the `src/chat.rs` doc comments, and the `src/thread_rows_tests.rs` header.
    - The insertion of `owner_line` detached the existing comment "-- A lane's composer's height as measured, by its slot." (`screens/chat/lane_tab.luau:886`) from `M.dock_height`. That comment now heads `owner_line`'s comment. Move it back.

15. **Low. Test-only marker nodes ship in the production tree.** `.thread-card-open` (`ds/transcript_threads.luau:236-238`) and `.sent-pending` (`:894-896`) exist only for tests. A role or `checked`/`selected` attribute on the card would be readable without extra nodes.

16. **Low. Leftovers.**
    - New compiler warning: `unused mut` at `src/thread_rows_tests.rs:13`.
    - The fixture command `thread_child_arrives` (`chat_fixture.luau:887`) is unused.

17. **Low. Harness names are hard-coded in Luau.** `NAMES` (`ds/transcript_threads.luau:85`) duplicates the host's `harness_name`, and a new harness shows its raw id. Fix with the host's name on the child row (see 2).

18. **Low. Card spacing differs from gpui.** The card column uses `pt = 2`, `gap = 8`, with 30-high cards (`ds/activity.luau` all-cards branch). gpui uses 38-high rows with the 30 card centred, which gives 4 above the first card and 4 below the last. Visual only: add it to U21-M1 rather than fix it blind.

19. **Low. The mock seed was not extended.** Only the chat fixture carries the rows. The report gives the reason (the engine's mock has no thread tools here). Fine as a Mac-list item (U21-M2, M3, M10), but the brief's "extend the mock seed" stays unmet in the cloud.

Not a finding (checked): the `LimitCard` effect reruns on every session publish, but `ui.every` timers are owned by the effect run. A scratch test made 20 publishes during the countdown and the tick rate stayed at 1/s. Locales: all new keys are in en.json, zh-Hans.json and locale_en.luau, and the spend reformat was undone. No `crates/**` change. No rustfmt churn. The v2 copies of `lane_tab.luau` and `panel/init.luau` match the main change.
