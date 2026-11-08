# U26 review (independent)

Scope: commit `02d6520` (`git diff 02d6520^ 02d6520`). I read it against:
- the brief, BRIEF-COMMON, CLOUD-RULES and the report;
- the mockup `mock/tasks-inbox.html`;
- gpui: `crates/ui/src/tasks.rs`, `tasks/card.rs`, `tasks/logic.rs`, `tasks/images.rs`, `inbox.rs`, `quick_capture.rs`, `shell/triage.rs`, `composer.rs` `task_matches` and `task_scope_token`;
- the engine and proto: `crates/engine/src/rpc.rs` `MutateParams`, `rpc/tasks.rs`, `crates/proto/src/entities.rs` `Task`, `TaskPatch`, `needs_you`, `task_status`, `today.rs`, `home.rs`.

What I ran:
- Six of the new Luau tests in the repo, each green.
- Probes on a copy of `apps/zgx/ui` in my scratchpad (`exp/ui`, with `zz_review_fixture.luau` and `tests/zz_review_exp.test.luau` added). No repo file was edited, and `git status` is clean.
- A Linux mock Dev (`/opt/engmini/launch.sh ZERON_ZGX_MOCK_TASKS=5`, its own data dir in my scratchpad), driven with `zgx inspect`, then quit. Linux under Xvfb, behaviour only.
- I rebuilt nothing and ran no host tests.

Findings by severity: 4 high, 6 medium, 11 low (21 in all).

## Must fix

1. **high**: a space or an arrow typed in any field on the Tasks page ticks or walks the list. Places: `apps/zgx/ui/screens/tasks/init.luau:281-309` (`M.keys`) and `:530-539` (the page's `on_key`), with `screens/tasks/card.luau:702-711`.
   - **What is wrong:**
     - The card, the add row and the assign field are all inside `#tasks-page`.
     - A key that a field does not take goes up to the page's `on_key`. That handler never checks `e.editing`, the field-has-focus flag that zgx's events.md says to check before taking a bare key.
     - The key comes in as `" "`, and `M.keys` takes it and returns `true`. zgx then drops the Text event (zgx-desktop `application.rs`: Text is dispatched only when the KeyDown was not prevented), so the space never appears.
     - `M.lit` is a line index, set by any row click, so a click on a row before typing is enough to trigger this.
   - **Repro:**
     - Probe `REVIEWEXP space in card title`: click `#task-row-t4`, focus the title, press Space. The result is `update:t4:completed=true`. A second Space gives `update:t5:completed=true`, because the index now points at the next row. The title stays without the space.
     - The add row behaves the same once a row has been clicked (`CALLS3`).
     - ArrowDown in the card's notes moves `tasks_lit` from 4 to 5 instead of the caret.
     - Live on the Linux Dev: I clicked "Race probe 7" and pressed Space twice in its title. "14 to do" became "12 to do", with "Race probe 7" and "Race probe 6" both done, and no space typed.
   - **Fix:**
     - In the page's `on_key`, return `false` when `e.editing` or when `card.current` is set, except for Escape.
     - Key `M.lit` by task id, not by line index.
     - Extend `keyboard all the way` to type `"a b"` into the add row and the card title after a row click.

2. **high**: ⌘↩ in any card starts the task of the last "New chat" hand-off that was mounted. Places: `apps/zgx/ui/screens/tasks/card.luau:251` (`M.start_now = start`) and `:706-708`.
   - **What is wrong:**
     - `M.start_now` is a module global. Each `NewChat(t)` overwrites it, and nothing clears it on cleanup.
     - The card calls it for ⌘↩ whatever card is open: a linked task, a done task, or the Thread hand-off.
     - This starts a real agent run, on the composer's default model, for a task nobody asked to start.
     - Also, the title's `on_key` (`:570-578`) takes any Enter, ⌘↩ included, and only moves focus to the notes. Since the card opens with focus in the title, Start's own shortcut does nothing there.
   - **Repro:**
     - Probe `REVIEWEXP stale start`: open t4's card, Escape, open t1's card (linked to b1), focus the notes, press ⌘↩ (`meta+Enter` in the harness). The result is `start:t4:opus`.
     - The same happens from the done task t9's card.
   - **Fix:**
     - Clear `M.start_now` in `NewChat`'s `on_cleanup`. Better, have the card's ⌘↩ call a start for `M.current:peek()` only while that task is open, unlinked and on the "new" hand-off.
     - In the title's `on_key`, leave Enter with `meta` or `cmd` to the card.

3. **high**: a list row's state word and column do not follow its thread. Places: `apps/zgx/ui/screens/tasks/init.luau:183-239`, `screens/tasks/card.luau:652-665` and `:424-462`, and `screens/inbox/init.luau:191-227`.
   - **What is wrong:**
     - `lines` depends only on `store.parts`. `Row` reads `store.state(t)` (sessions) once, while it is built.
     - When a linked chat goes from working to finished, asking or failed, nothing rebuilds the row. It keeps saying "Working".
     - The board is right, because its columns are `ui.computed` over `store.state`. The list and the board then disagree.
     - The same holds for the card's Linked block (its presence key is `linked:<chat>`, which has no status in it) and for the Inbox's "In {chat}" rows.
   - **Repro:** probe `REVIEWEXP row word follows the thread`: run the fixture's `finish` command (a1 becomes done). `#task-row-t2` still reads "Working" (`ROW_READY=false ROW_WORKING=true`), while the board has t2 under Needs you. Switching to Kanban and back fixes it (`ROW2_READY=true`).
   - **Fix:**
     - Put each task's state into the line, so `lines` reads `store.state` and a line changes when its thread does. Or use the three-parameter `row` (the row as a state) and draw the meta through functions.
     - Key the card's linked presence by status too.
     - Add a transition case to `each row says its one state`.

4. **high**: day boundaries are wrong outside UTC. Place: `apps/zgx/ui/screens/tasks/store.luau:227-244`.
   - **What is wrong:**
     - Luau's `os.time(table)` reads the table as UTC (`luau0-src loslib.cpp:197`: "we prefer UTC"). `os.date("*t")` gives local time.
     - `day_start` therefore returns 04:00 UTC of the local date, not 04:00 local.
     - `day_of` (UTC noon), read back by `os.date("*t")` (local), shifts the date east of UTC+12.
     - This feeds the Inbox's `GetTodayRuns` `since`, today's done tasks, `tomorrow()` and the due labels.
   - **Repro:** probe `REVIEWEXP day start` with `TZ` set, at `now = 1794200000`:
     - Asia/Ho_Chi_Minh: the day starts at 11:00 local.
     - America/Los_Angeles: it starts at 20:00 the evening before.
     - Pacific/Auckland: `tomorrow()` is two days ahead, and a task due Dec 3 reads "due Dec 4".
     - UTC is right, which is why the cloud tests pass.
   - **Fix:**
     - Do the day sums in local time without `os.time(table)`. For example: `local t = os.date("*t", now - 4*3600); start = (now - 4*3600) - (t.hour*3600 + t.min*60 + t.sec) + 4*3600`.
     - Keep `day_of` and its formatting in one frame. That is UTC on both sides: `os.date("!*t")` and `os.date("!%Y-%m-%d")`.
     - Add a test under a fixed `TZ`.

5. **medium**: Tab on the add row opens an empty card when the engine answers before its watch does. Places: `apps/zgx/ui/screens/tasks/init.luau:320-324`, and `screens/tasks/card.luau:482-486` with `:717-721`.
   - **What is wrong:**
     - `store.create`'s `done` fires on the `Mutate` reply, and `card.open(id, "notes")` runs then.
     - `Body(id)` finds no task yet and returns `ui.div {}`.
     - The presence is keyed by id alone, so the body is never built again when the task arrives.
     - The fixture publishes before it resolves, which hides this.
   - **Repro:** live on the Linux Dev, type "Race probe N" in `#tasks-add` and press Tab, nine times. In six tries of the second batch, five cards had only an empty `scroll` (2 tree lines): no title, no notes, no close button, and focus not in the notes. One had the full card.
   - **Fix:**
     - Key the body's presence on `id .. (store.find(id) and ":" or "?")`, or make the body watch `store.find(id)`.
     - Or insert the new task into the list before the call returns.
     - Make the fixture resolve before it publishes, so the test covers the real order.

6. **medium**: every refusal and failure is silent, and Start stays at "Starting…". Places: `apps/zgx/ui/screens/tasks/store.luau:72-86`, `card.luau:240-250` and `capture.luau:30-46`.
   - **What is wrong:**
     - `settle` writes `tasks_failed` and `tasks_absent`, and nothing reads either. The comment "said once" is false.
     - Every engine refusal goes nowhere. Examples: "Start the task on the device that owns its project", "This task already has a chat", "Assign the task to a thread on this device", "That thread no longer exists", and a template preview's refusal of the card's autosave.
     - `start`'s `done` resets `starting` only on success, so after one refusal the button stays disabled.
     - Quick capture clears its text and closes before the create settles, so a failed capture loses what was typed with no word. gpui toasts its errors.
   - **Repro:** probe `REVIEWEXP start refused`. The fixture's start rejects. The result is `#task-card-start button "Starting…" disabled` for good, with `tasks_failed` set and no text of the refusal anywhere in the tree.
   - **Fix:**
     - Toast `M.failed` (the engine's words; a preview's refusal already reads well).
     - Reset `starting` in an error path that `settle` passes on.
     - In capture, restore the text and reopen it when the create fails.

7. **medium**: a task linked to an archived chat or a side chat reads "Chat deleted" and drops to To do. Place: `apps/zgx/ui/screens/tasks/store.luau:160-170` (`chat_of`).
   - **What is wrong:**
     - `chat_of` looks only in `sessions.now.chats`. That list leaves out archived chats, nested side chats, orchestrators and supervisors (`src/sessions.rs` builds `chats` from rows that are not archived and not hidden).
     - gpui's `linked_chat` searches every chat (`mission.rs:166`), archived ones included (`tasks.rs:2565` checks `chat.archived`).
     - Archiving a chat after it finishes is everyday use. Its task then says the chat was deleted and moves out of Needs you.
   - **Repro:** probe `REVIEWEXP archived linked chat`: `sessions.archive("a1")`, after which `#task-row-t2` shows "Atlas · Chat deleted".
   - **Fix:** look in `now.archived` and `now.children` too, through one id→chat map (see 10). Then treat an archived chat as linked, with its word.

8. **medium**: a mission's state ignores its plan and steps. Place: `apps/zgx/ui/screens/tasks/store.luau:187-207`.
   - **What is wrong:**
     - The host shapes `plan` (`src/tasks.rs` `shaped`), and no script reads it.
     - Proto `needs_you` has a planning rule (`entities.rs`): orchestrated or `plan_pending`, linked, and no steps means not Needs you, so the task is Working. Steps working also mean Working.
     - zgx calls every idle-lead mission "Ready for you", in Needs you.
     - Reina's engine data is the one gpui writes, so her missions show in zgx's list and board with a state gpui never shows. The report's "one state per task, as proto task_status" does not hold for them, and the trim list does not name it.
   - **Fix:**
     - Apply the planning rule (`t.plan` and linked: Working, unless the thread asks or failed).
     - Either read `WatchTaskSteps` for `steps.contains(Working)`, or show a fixed "Mission" word and say so in the report's trims.

9. **medium**: the Inbox differs from gpui in ways the report does not declare. Place: `apps/zgx/ui/screens/inbox/init.luau:16-27` and `:69-71`.
   - **What is wrong:**
     - **History:** a run reads Failed only while the sidebar shows the chat as `failed`, which zgx shows only until the chat is seen (`src/sessions.rs` `status_from`: errored if unseen). Once Reina opens a failed chat, its run in Today turns to "Finished". gpui reads the session's `last_turn_outcome` (Errored), whether or not it was seen (`inbox.rs:424-433`).
     - **Banner count:** gpui counts the tray's needs that are not waits (`shell.rs:17376`, `triage.rs:47`): a question with its ask info is left out, and tasks that are Not sent or Ready to review are counted. zgx counts chats asking or failed. The checklist calls the row HAVE.
   - **Fix:**
     - Have the host give the last turn's outcome with each chat, or with `tasks.today`, and test for it.
     - For the banner, either count as gpui does, adding task Not sent and Review rows, or mark the row PARTIAL and list the difference under defaults.

10. **medium**: every sessions change works out every task's meta again, and the cost grows as tasks × chats. Places: `apps/zgx/ui/screens/tasks/init.luau:413-419` (`heights` calls `has_meta`, which builds all of `M.meta`), `:464-475` (each board column), and `store.luau:160-183` (`chat_of` and `project_name` are linear scans).
    - **What is wrong:**
      - `heights` reads sessions through `store.state` and `project_name`, so it runs again on every sessions publish. Each run builds nodes for every task.
      - Each of the four board columns walks all tasks through `store.state`.
      - Sessions publishes come often while agents work, and Reina names CPU as a complaint.
    - **Measured:** probe `REVIEWEXP measure`, Linux with Luau asserts on: one pass of `M.meta` over 1,000 tasks takes 16 ms with 405 chats, against 0.9 ms with the fixture's few chats. The board does about four such passes.
    - **Fix:**
      - A `ui.computed` id→chat and id→project map, read once per publish.
      - A `has_meta` that tests fields without building nodes.
      - Columns split in one pass.

## May fix

11. **low**: the card and the Tasks page take "today" as the work day. Places: `store.luau:227-230`, used by `card.luau:95-104` and `:625`, and by `due_label`.
    - **What is wrong:** gpui's Tasks page and card use the calendar date (`tasks.rs:359` and `card.rs:994`, `Local::now().date_naive()`). Only the Inbox uses `work_day`. Between 00:00 and 04:00, zgx's "Today" writes yesterday's date, and the same task reads differently in the two apps.
    - **Fix:** a calendar `today` for Tasks and the card, and `work_day` for the Inbox alone.

12. **low**: the old-host test does not test the guard. Place: `apps/zgx/ui/tasks_fixture.luau:147-154`, with `tests/tasks_page.test.luau:190-197`.
    - **What is wrong:**
      - The fixture replaces `store.host.*` with functions that return nil. It never goes through `call`'s `pcall(ui.call, …)`, so the test would pass with the `pcall` removed. I checked that `ui.call` raises synchronously, with "no host action named …" (zgx-script `calls.rs`), so the guard itself works.
      - The test asserts `tasks_absent`, a state nothing shows.
    - **Fix:** stub `ui.call` to raise for `tasks.*`, and assert something the user can see (see 6).

13. **low**: some tests would still pass with the feature broken.
    - **What is wrong:**
      - `each row says its one state` checks only a static seed (it misses 3).
      - The fixture's create publishes before it resolves (it misses 5).
      - `keyboard all the way` types into no field (it misses 1).
    - **Fix:** add those three cases.

14. **low**: Unassign also clears `sendError`. Place: `apps/zgx/src/tasks.rs:276`.
    - **What is wrong:** gpui's Unassign patches only `chat_id: Some(None)` (`card.rs:2425`).
    - **Fix:** either match gpui, or keep it and name it under defaults.

15. **low**: images over the cap are dropped without a word. Place: `card.luau:203-205`.
    - **What is wrong:** gpui toasts "A task or step holds up to 12 images." (`tasks/images.rs` `append`).
    - **Fix:** add the toast, in both locales.

16. **low**: rows with and without meta are spaced differently. Place: `init.luau:12` and `:416`.
    - **What is wrong:** `META_H` is 50, but a row with meta measures 46 (the probe tree shows `#task-row-t2 … 592x46`). Rows with meta get 6 pt under them and plain rows get 2 pt.
    - **Fix:** 46, or measure. Check it in a Mac shot (U26-M1).

17. **low**: the open Inbox redraws once a minute. Place: `inbox/init.luau:38-40` and `:272-279`.
    - **What is wrong:** `M.runs:set(v)` sets a new table every 60 s, so the history rebuilds even when nothing changed. The 10 s idle check cannot see it.
    - **Fix:** skip the set when the runs are equal.

18. **low**: three comments are false and one breaks the one-line rule.
    - **What is wrong:**
      - `src/tasks.rs:197` says "every fifth due yesterday", but `:209` seeds `2000-01-01`.
      - `store.luau:72` says failures are "said once" (see 6).
      - `tests/quick_capture.test.luau:27-28` is a two-line comment that names a unit id ("U26-M3").
      - `src/tasks.rs:1-24` is a 24-line module header.
    - **Fix:** correct the first two, and shorten the other two to one-line whys.

19. **low**: some SURFACE-CHECKLIST verdicts claim more than the code does.
    - **What is wrong:** these rows say HAVE:
      - "Title field", "Notes field … Shift+Enter newline" (see 1);
      - "Linked thread line … status word" (see 3 and 7);
      - "Tab saves and opens the card on notes" (see 5);
      - "Banner …" and "History tile … Failed" (see 9).
    - **Fix:** PARTIAL with the reason until each is fixed.

20. **low**: task titles show raw mention links. Places: `init.luau:20-24`, `card.luau:37-40` and `completions.luau:104-108`.
    - **What is wrong:** gpui runs task titles through `composer::plain_references` (`tasks.rs:1356`, `:2156`, `composer.rs:7147`). A title that holds `[x](zeron-task:…)` or a chat mention therefore shows the raw link in zgx's rows, card label and `@` menu. In the `@` link, its brackets are escaped once more.
    - **Fix:** strip references to their display words before showing them or linking them.

21. **low**: a click outside the page does not close the card. Place: `card.luau:678-686`.
    - **What is wrong:** the backdrop covers only `#tasks-page` (or `#inbox-root`). A click on the sidebar's empty area or on the title bar leaves the card open. The brief's habit is "Click outside closes the card".
    - **Fix:** also close on a press outside the card anywhere in the window, as the shell's other overlays do, or say why not in the report.

## Checked and fine

- **RPC use against proto:**
  - `createTask`, `updateTask` (`TaskPatch` with present-nullable `dueOn`, `spaceId`, `chatId` and `sendError`), `deleteTask`, `assignTask` (`send`) and `startTask` (`spaceId` only when given, otherwise the engine falls back to the task's) all match `MutateParams` (tag `op`, camelCase).
  - `WatchTasks`, `GetTodayRuns` (`sinceMs`, with `runs` and `waits` camelCase as the script reads them) and `ReadAttachmentChunk {path, offset}` match too.
- **Shapes:** deleted tasks are left out, and the times are ms. The top order key over open tasks is gpui's `top_order_key`.
- **Assign:** it opens nothing, and the route stays on Tasks.
- **Template preview:** the task writes are in `BLOCKED`. The reads (`tasks.today`, `tasks.image`) are not.
- **The 1,000-task list:** it is a real `ui.list` with `heights`. The falsification in the report holds.
- **The `task_link` rename:** the only reader is `mention_tokens.pick`. `Invocations.remember` reads `link`, which task rows lack, so task picks are not taken for file or command picks. No key collides (`task-<id>`).
- **Locales:** every `tasks.*` and `inbox.*` key is in zh-Hans, with the same placeholders. The keys built by interpolation (`tasks.month.m{n}`, `tasks.column.{col}`) exist in both.
- **Rules:**
  - No `crates/**` file changed.
  - `shell.rs`, `transcript.rs`, `composer.rs` and `pickers.rs` are not split.
  - `src/tasks.rs` is not rustfmt'd (it has long lines).
  - The v2 copies changed are `screens/shell/init.luau` and `page.luau`. The v2 composer uses the shared completions.
  - Mission Control and Supervisor rows carry the words the brief set, and every row in the region has a verdict (44 HAVE, 28 PARTIAL, 190 MISSING).

## Probe files (scratchpad, not in the repo)

- `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/exp/ui/tests/zz_review_exp.test.luau` (overwritten probe by probe)
- `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/exp/ui/zz_review_fixture.luau`
- Linux Dev data: `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/dev`
