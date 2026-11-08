# U26 report: Phase 4 Inbox and trimmed Tasks

Base: HEAD `ac8f8cd` (U25 committed). Cloud, Linux, branch as checked out. I committed nothing and pushed nothing. No zgx fork change. No `crates/**` file changed. Mock only: no real model ran, no sign-in, no network. The seven variables were unset for every test and launch. No rustfmt of `apps/zgx`. `CARGO_INCREMENTAL=0` was never set.

All four steps of the brief are done:
1. mockup
2. Tasks page with host actions
3. Inbox page
4. quick capture, then `@` task rows and the `task ` scope

## What was built

### 1. Mockup

`.maestro/topic/zgx-port/mock/tasks-inbox.html` is a self-contained clickable page.
- **Themes and controls.** Dark and Light, plus a Tasks or Inbox switch.
- **Window.** A window with the rail (New chat, Inbox, Tasks with its badge, Settings) and a sidebar showing Inbox rows.
- **Tasks page.** List or Kanban, the add row, rows whose states come from gpui's words, and the Done group.
- **Task card.** Hand it to: New chat or Thread.
- **Inbox page.** Banner, Today, Today's tasks.
- **Quick capture.** ⌘⌥N, with the "Added to To do" toast and Undo.

Its foot lists what it trims and why. The build follows it.

### 2. Tasks page, trimmed

| Part | What changed | Proven by | Layer |
|---|---|---|---|
| Host over the engine's task RPCs | New `src/tasks.rs`. It watches `WatchTasks` into `tasks.list` (`{ state, tasks }`, deleted ones left out, times as ms through `zeron_proto::Task`). Actions: `tasks.create`, which gets a top order key with `pin_order_key_between`, as gpui's quick add. `tasks.update` (gpui's `TaskPatch`; `""` clears due or project). `tasks.delete`. `tasks.assign` (`assignTask`, `send` only when asked; `""` unlinks). `tasks.start` (`startTask` on the new chat composer's picks through `chat::draft_config`, refused with no agent). `tasks.today` (`GetTodayRuns`). `tasks.image` (`ReadAttachmentChunk` here, new `files::attachment_here`). `tasks.upload_image` (`chat::upload`, now `pub(crate)`). The writes are blocked during a template preview (`plugins/preview.rs`). Mock seed: `ZERON_ZGX_MOCK=1` plus `ZERON_ZGX_MOCK_TASKS=<n>` seeds n tasks into an engine that has none. | Rust `tasks::tests` (4): shape and deleted left out, the patch deserialises as `zeron_proto::TaskPatch`, new key above every open task, seed in list order with some done | Rust |
| Store | `screens/tasks/store.luau`. Each action sits under `pcall`, so an old host reads as no tasks (`absent`). `state()` gives one state per task, as proto `task_status` and `needs_you` (Done, Not sent, the thread's state, Chat deleted, To do), and the words come from zeron_doc `linked_label`. It also holds the due label (logic.rs words, zh-Hans too), `today_tasks`, the captured store and images. | Luau below | Luau |
| Route and rail | Tasks and Inbox are built-in pages on the plugin-page route (`/plugin/zeron/tasks`, `/plugin/zeron/inbox`), so history, relaunch place and "no chat under it" come for free. One-line needs: `screens/shell/page.luau` `plugin_page` sends plugin `zeron` to `@app/screens/<page>`. `screens/shell/rail.luau` `page_entry` adds Inbox and Tasks (with its badge) after New chat. | Luau `the rail opens Tasks`, `the rail opens Inbox` | Luau |
| Page | `screens/tasks/init.luau` has:<ul><li>title "Tasks" with "N to do" or "Nothing to do"</li><li>the List/Kanban segmented in the page header</li><li>the add row: Enter saves at the top, Tab saves and opens the card on its notes, Escape clears</li><li>rows: ring check, title struck once done, "New", meta (project, due with overdue in red, thread title and its word, Not sent, Chat deleted, Blocked by or Depends on), thumbs up to 3 with the lightbox</li><li>the Done group</li><li>keyboard: ↑ ↓ walk the rows, Enter opens the card, Space ticks, Escape closes the card</li></ul> | Luau `tasks_page.test.luau` (11 tests) | Luau |
| Virtualised list | `ui.list` with known heights (44, or 50 with meta). It builds only the rows in view. | Luau `a thousand tasks`: at most 39 rows ever built, the last reachable. Linux Dev with 1,000 seeded: 15 rows built. | Luau, Dev |
| Board | Four columns (To do, Working, Needs you, Done). Each has a tone dot, title and count, and is its own measured `ui.list`. Each task lands in the column its state says. A card shows the title in up to 3 lines, New, thumbs, and the project or "No project" with the thread's word. | Luau `the board: four columns` | Luau |
| Task card | `screens/tasks/card.luau` slides in at the right (200 ms in, 140 ms out) on popup glass. A press outside or Escape closes it.<ul><li>More options: Mark as done or not done, Delete.</li><li>Title and notes save 500 ms after the last key and flush on close.</li><li>Due (No date, Today, Tomorrow) and Project selects.</li><li>Image strip with hover remove and the ＋ Add image tile (file picker, upload, at most 12).</li><li>Hand it to: New chat (the composer's model; Start or ⌘↩) or Thread (an `@` field matching threads, Enter picks the first, Clear, Send task, Link only).</li><li>Linked: thread title and word, Not sent with Retry, Open thread, Unassign.</li><li>Done: Open chat, Mark as not done.</li></ul> | Luau: `a click outside closes the card`, `the card saves its title a pause after typing … deletes from its menu`, `assigning to a thread links it, sends only when asked, and opens nothing` (the route stays on Tasks) | Luau |

### 3. Inbox page

`screens/inbox/init.luau` shows:
- **Title and line.** "Inbox", and gpui's history line. Its tray half becomes "Live items wait in the sidebar's Inbox."
- **Banner.** "N things need you right now." counts the chats the sidebar's Organize Inbox marks (status asking or failed), newest first. Its Open button opens the first of them. zgx has no ⌘I tray, so this stands in for "Open tray".
- **Today.** Built from `GetTodayRuns` since the work day began (4 am): a chat's last run is Failed when that chat failed, otherwise Finished; then Stopped, and You answered (ended waits), newest first. It refreshes every 60 s, as gpui's does.
- **Today's tasks.** Open tasks handed to a live chat or due by today, then those done today. The meta reads In {chat}, Overdue or Today. A row opens the same card, and Escape closes it.
- **Add row.** It makes a task due today.
- **All tasks.** Leads to Tasks.

Proven by Luau `inbox_page.test.luau` (4 tests).

### 4. Quick capture, `@` tasks, `task ` scope

- **Quick capture** (`screens/tasks/capture.luau`, mounted once in `screens/shell/init.luau`):
  - **Command.** `shell.quick_capture`, ⌘⌥N by default, reserved, listed in Settings → Shortcuts and the File menu (`keys.luau`, one line).
  - **No rail button.** A rail `+`, as gpui's, was built and then taken out. It pushed `tests/archived_list.rs` `a_rows_wash_runs_edge_to_edge_in_its_card` red: that test reads the whole window's tree, which stops at 200 lines, and six rail lines more left fewer than four archived rows inside it. With the `+` out the test is green. It is one door fewer, and it is on the acceptance list.
  - **Window.** A `ui.modal` 640 wide, one textarea "Jot down an idea…". Hints: ⏎ save, ⇧⏎ notes, esc close, "To do · No project".
  - **Keys.** Enter saves. The first line becomes the title and the rest the notes. Escape or a press outside closes it, and focus goes back where it was.
  - **Toast.** "Added to To do: {title}" with Undo, which deletes the task.
  - **New and the badge.** A capture shows "New" on Tasks, and the rail badge counts it, until Tasks has shown it. "New" goes once Tasks is left.
  - Proven by Luau `quick_capture.test.luau` (5 tests).
- **`@` task rows** (`screens/chat/completions.luau` `task_items`, gpui's `task_matches`):
  - Open tasks, this project's first: 5 with no query, 8 with one. With a query, done ones follow.
  - Each row has a glyph by state, the title, and the column word with the project or "No project".
  - They sit under "Tasks", after Threads and before Files (`ds/composer_mentions.luau`).
  - A pick puts gpui's `[title](zeron-task:<id>)` link in the draft, escaping brackets (`ds/mention_tokens.luau` `pick`).
- **`task ` scope** (`ds/mention_tokens.luau`): `@task …` is one token that runs past spaces to the caret, as gpui's `task_scope_token`. It lists tasks only, done ones included.
- Proven by Luau `chat_task_mentions.test.luau` (3 tests), and the 5 `@ threads` tests stay green.

## Tests and falsification

New tests:
- Luau: `tasks_page.test.luau` 11, `inbox_page.test.luau` 4, `quick_capture.test.luau` 5, `chat_task_mentions.test.luau` 3. All green alone.
- Rust: `tasks::tests` 4, green (`cargo test --bin zeron-zgx -- tasks::tests`).
- Fixture: `ui/tasks_fixture.luau`, which is `shell_fixture` plus a stub host that changes `tasks.list` and records `tasks_calls`. It has 10 seeded tasks across the columns, one with two repository pictures, one blocked, two done, and also offers `fixture.tasks_many` (1,000) and `fixture.tasks_old_host`.

Falsified, each restored and green again:
- **Quick capture's save.** The `store.create` call in `capture.save` was skipped. `its command opens it; Enter saves to To do and it closes` failed with `expected "" to contain "create:Call the bank"`.
- **List virtualisation.** `ui.list` became a `ui.scroll` + `ui.each` of every row. `a thousand tasks: only the rows in view are built` failed at the `most < 40` check.
- **One state per task.** The `send_error` check in `store.state` was dropped. `each row says its one state` failed: t8 read "Ready for you" beside its own Not sent.
- **`task ` scope.** The scope's token was turned off. `@task scope: only tasks …` failed.

The first full run found two reds of mine. Task rows carried a `link` field, and file and command rows already had one, so the pick took their links: `an @ pick goes out as Zeron's file mention` and `a command picked lands as its token …` failed. The field is now `task_link`, and both are green again.

Under Xvfb, `/opt/engmini/launch.sh ZERON_ZGX_MOCK_TASKS=1000` gave these readings. They are Linux with software rendering, so behaviour only:
- 857 to do, which is 1,000 less the 143 seeded done.
- 15 rows built.
- Idle over 10 s: 0 frames on the Tasks list, 0 on the board, 0 on the Inbox.
- Shots, for layout only: `shots/u26-linux-tasks-card.png`, `shots/u26-linux-board.png`, `shots/u26-linux-inbox.png`.
- The Dev showed a `due Jan 1, 2,000` year. ICU grouped the year as a number, and that is now fixed by passing it as text.
- A row laid out as a column (`ui.div`) was found and fixed (`ui.row`).

Not provable on Linux: the ⌘⌥N key itself. In these tests no shortcut reaches a command on Linux, not even ⌘, at mount; this is the baseline's `shortcut_tests` reds. So the tests open quick capture through its command, which the key runs, and the key goes on the Mac list (U26-M3).

## Suite comparison

I ran `/tmp/cloud/full.sh u26b` on the final tree, from `apps/zgx`, with the seven variables unset. The output, as `cloud/compare.sh` prints it against the Linux baseline:

```
UI: 1317 passed, 12 failed
UI new reds:
  flake (time budget, passed alone): Expand as the rail's still fading lands on Fold (ui/tests/sidecar.test.luau)
  flake (time budget, passed alone): the last tab closed with the panel set to close with it leaves the keyboard in the composer (ui/tests/panel_shell.test.luau)
UI fixed:
  A chat shows the art only with Chat background on, by its placement (ui/tests/appearance_frame.test.luau)
  Advanced look: shut at first, and a search landing past it opens it (ui/tests/appearance_frame.test.luau)
  Appearance: Chat background's tuning shows with it on, its preview among it (ui/tests/appearance_frame.test.luau)
  Appearance: the frame's rows come and go as Zeron's (ui/tests/appearance_frame.test.luau)
  The art's hero is the window's 72%, 760 at most, from the window's top; a plugin's stays in its place (ui/tests/appearance_frame.test.luau)
  a model's name rolls into place: the chip eases once, and nothing moves as the roll lets go (ui/tests/chat_actions.test.luau)
Host: 629 passed 13 failed
Host new reds:
  RED: plugins::official::tests::zeron_v2_is_in_step_with_the_default
Host fixed:
```

**UI.** No new red. Two reds failed on "script exceeded its time budget" while mounting under the suite's load, and each passed when run alone. The six "fixed" are the baseline's Linux flakes passing this time.

**Host.** One new red, `zeron_v2_is_in_step_with_the_default`. It is expected, because two v2 copies changed (below), and the Lead blesses it with `ZERON_V2_BLESS=1`. The other 12 reds are the baseline's.

**First run.** An earlier full run (`u26`) had five host reds of mine. Each was fixed, and its tests then passed alone:
- `i18n_tests::every_key_the_scripts_name_is_in_every_locale`: keys built by `..`. They are now tables of whole keys.
- `i18n_tests::translations_name_the_arguments_english_does`: zh-Hans used `{n}` for the month. It now uses `{month}`.
- `every_node_tooltip_is_a_hover_card`: a thumb's tooltip was built inline with `ui.show`. It is now a local function.
- `a_rows_wash_runs_edge_to_edge_in_its_card`: the rail `+`, above.
- The v2 red, which stays for the Lead.

That run also had the two UI picks red, above. Its other new UI reds were time-budget flakes that passed alone.

## Rows left, with reasons

All 262 rows of `## Tasks, Task Center, Supervisor, Inbox, Quick capture` have a verdict cell now: HAVE 44, PARTIAL 28, MISSING 190, against 0, 3, 259 before. The summary table and Total are updated, and Composer moves by the two `@` rows.
- **Mission Control** (Task Center page, header, views, spine, outline, timeline, watch sheet, the mission strip, tasks strip, strip_tree and thread_tree): "not ported, SPEC (Mission Control); U26 mockup trims it". U12's sidebar rows (step threads, folded lead rollup, N more steps, mission mark, click a mission lead, Add plan, triage word) say "not ported, SPEC (Mission Control); U26 confirms".
- **Supervisor** (head and state, feed, conversation and brief): "Supervisor waits for Reina's word (U26 default)".
- **Trimmed in the U26 mockup** (each cell says why):
  - filter chips, the morph, plan rings, badges and steps, Trees rows
  - drag reorder, multi-pick and the gather bar
  - board drag
  - `@ $ /` menus in task inputs
  - images on the add row (they go on the card)
  - Plan first, Reads, Step agents, Run in and Folder…
  - "Your day so far"
  - the quick capture project, due, attach and `@` dependency
- **Rail quick capture button and its popover**: MISSING, left out (above).
- **Native**, left MISSING: the global double Option, its native panel, its toast window, and the Appshot chord conflict. They need a native macOS host; zgx has the in-window ⌘⌥N.
- **PARTIAL by difference.** Each of these differs from gpui:
  - the view switch sits in the page header, not the title bar
  - a row always opens the card
  - the add row is dotted, not dashed
  - the board footer has no brand or live elapsed
  - the card shows the composer's model, not a picker
  - the linked block has no brand or elapsed
  - the Inbox line and Open replace the tray
  - the capture hints have no ⌘⏎, and its toast has Undo but no Open
  - the `task ` scope has no "Tasks only" line
  - Mark all read is unchanged
- **PARTIAL for looks only** (Mac ids): page title, struck title, overdue red, thumbs and images, column heads, board cards, card motion and glass, Start.

zgx core: nothing needed.

## Defaults Reina should see at acceptance

- **Supervisor:** not ported in U26, rows say "Supervisor waits for Reina's word (U26 default)". Ask Reina.
- **Mockup trims**, as listed in the mockup's foot and above: no Task Center or plans (Mission Control), no drag, multi-pick or gather, no Trees, no filter chips, no `@ $ /` in task inputs, no "Your day so far", images on the card only. A linked row opens the card, not a Task Center.
- **Where the pages live:**
  - Tasks and Inbox are rail entries after New chat, in gpui's order.
  - Quick capture has no rail `+`; it is opened by ⌘⌥N and from the File menu. Bringing the `+` back also needs `tests/archived_list.rs` to read a targeted tree.
  - They live on the plugin-page route as plugin `zeron` (`/plugin/zeron/tasks`), so no new route kind.
  - The List/Kanban switch is in the page header.
- **Quick capture:**
  - ⌘⌥N inside the window, rebindable, reserved, in place of gpui's global double Option.
  - A modal with a dim backdrop in place of gpui's native panel.
  - Captures go to To do · No project.
  - The toast has Undo only.
- **Inbox:**
  - Its banner counts chats asking or failed, the sidebar Inbox's own marks, and Open goes to the newest; there is no tray.
  - The greeting's second sentence names the sidebar's Inbox.
- **Task card:**
  - Start uses the new chat composer's last model (`chat_new_defaults`) and the task's project, on this device.
  - Assigning never opens the thread.
- **Keyboard:** ↑ ↓ Enter Space on the list is the port's own (gpui's list is mouse-first).
- **`@` tasks:** they sit between Threads and Files.

## Mac proof list

- **U26-M1 mockup beside the build, both themes.**
  1. Open `.maestro/topic/zgx-port/mock/tasks-inbox.html` in a browser at 1440×900, Dark, then Light.
  2. Seed zgx Dev 60: `ZERON_ZGX_MOCK=1 ZERON_ZGX_MOCK_TASKS=40 target/debug/zeron app launch --zgx --mock --n 60`.
  3. Shoot Tasks (List), Tasks (Kanban), a task's card, the Inbox and quick capture (⌘⌥N) in both themes: `shots/u26-m1-{tasks,board,card,inbox,capture}-{dark,light}-{mock,zgx}.png`.
  4. Name every difference in layout and words.
- **U26-M2 side by side with gpui `Zeron Dev 72`, Tasks and Inbox.**
  1. Seed gpui Dev 72 with the same tasks: mock harness only, created through the gpui add row, no Start.
  2. Shoot both apps at 1400×900 and 1100×800, in both themes.
  3. Sample these colours in both apps:
     - the row hover wash, and a row's selected wash (gpui `wash(0.08)`)
     - the check ring (`text_faint`) and its done fill (accent)
     - the overdue red
     - the New tag
     - the column dots (To do, Working, Needs you, Done)
     - the board card fill and edge
     - the card's glass (gpui frost 24 radius)
     - the Inbox tile fill (gpui `TILE_RADIUS` 16) and the banner's Open fill (accent 12 %)
  4. Name each difference and fix ours where the cause is ours.
- **U26-M3 quick capture's key from anywhere.**
  1. On Dev 60, type in a chat's composer, then press ⌘⌥N. The capture should open with the keys in it.
  2. Type a line and press Enter. The capture closes, the toast says "Added to To do: …", and the composer has the keys again with its draft intact.
  3. Repeat with Escape: nothing is saved and the keys go back.
  4. Check whether ⌘⌥N clashes with anything on macOS (it types "˜" with Option alone).
  5. Time a keystroke to the open card.
- **U26-M4 frames.** On Dev 60:
  1. `zeron app frames` over 10 s idle on Tasks, the board and the Inbox. Each must be 0.
  2. With 1,000 tasks (`ZERON_ZGX_MOCK_TASKS=1000`, fresh data dir), frames and p50/max frame time while scrolling the list to the end and back.
  3. Compare with gpui Dev 72's Tasks at 1,000.
- **U26-M5 card motion and feel.** Open and close the card by click, Escape and a press outside, 10 times. Compare its slide (200 ms in from 28 pt, 140 ms out) and glass with gpui's (`PANEL_SHIFT_IN` 28, out 20). Judge by hand whether the backdrop press feels right.
- **U26-M6 images on a task.**
  1. On Dev 60, open a task's card, press ＋ Add image and pick two PNGs and a JPG. They upload and their thumbs show on the card, the row and the board card.
  2. The lightbox opens from each thumb, with ← → between them.
  3. Remove one with ×.
  4. A picture that fails to load shows the gallery glyph and "This image could not be loaded".
  5. Picking a non-picture shows nothing in the filter. A failed upload toasts "Couldn't add …".
- **U26-M7 Start and assign on a live mock engine.**
  1. On Dev 60, which has the mock harness and no real model, create a task and press Start (⌘↩).
  2. A new mock chat starts with the task, the row reads Working and then Ready for you, and nothing opens.
  3. On another task, choose Thread, `@` a mock chat, and press Send task. The chat gets the task and the window stays on Tasks.
  4. Link only links without sending. Unassign unlinks.
  5. Read the chat's harness before Start: `mock` only.
- **U26-M8 `@` task rows.**
  1. In a chat's composer type `@`, `@ren`, and `@task ren`.
  2. Shoot the Tasks heading, the row glyphs, and the column word with the project.
  3. Pick a task. Shoot how `[title](zeron-task:<id>)` reads in the draft against gpui's title chip; zgx draws no inline chip.
  4. Send it to a mock chat, and check that the agent sees the link.
- **U26-M9 v2 bless.** Run `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` after reading the two v2 diffs below.

## Not run

- No real engine and no real model.
- Start and Send task, against a live engine: tests stub them, and the Dev run did not press them (U26-M7).
- Image upload end to end (U26-M6).
- The ⌘⌥N key (U26-M3).
- gpui reference shots (no macOS).
- The full `ZERON_V2_BLESS` run, which is the Lead's.
- Upstream PRs: none named by the brief.

Incidental, not fixed:
- The Dev's lint banner names U25's `review.luau` tokens `$zeron.status.success` and `$zeron.status.danger`, plus `transcript_threads.luau` `$bg`, `appearance.luau` and `sidebar.luau`. All are older than U26.

## Files touched

New:
- `apps/zgx/src/tasks.rs`
- `apps/zgx/ui/screens/tasks/store.luau`
- `apps/zgx/ui/screens/tasks/init.luau`
- `apps/zgx/ui/screens/tasks/card.luau`
- `apps/zgx/ui/screens/tasks/capture.luau`
- `apps/zgx/ui/screens/inbox/init.luau`
- `apps/zgx/ui/tasks_fixture.luau`
- the four test files: `apps/zgx/ui/tests/tasks_page.test.luau`, `inbox_page.test.luau`, `quick_capture.test.luau`, `chat_task_mentions.test.luau`
- `.maestro/topic/zgx-port/mock/tasks-inbox.html`
- this report
- shots: `.maestro/topic/zgx-port/shots/u26-linux-{tasks-card,board,inbox}.png`

Changed:
- `apps/zgx/src/main.rs`: install.
- `apps/zgx/src/chat.rs`: `upload` is now `pub(crate)`.
- `apps/zgx/src/files.rs`: `attachment_here`.
- `apps/zgx/src/plugins/preview.rs`: the task writes are blocked in a preview.
- `apps/zgx/ui/screens/shell/page.luau`, `rail.luau`, `init.luau`, `keys.luau`: one-line needs each, as above.
- `apps/zgx/ui/screens/chat/completions.luau`
- `apps/zgx/ui/ds/composer_mentions.luau`
- `apps/zgx/ui/ds/mention_tokens.luau`
- `apps/zgx/ui/ds/locale_en.luau`: `tools/i18n.py merge`, `ds.composer_mentions.tasks`.
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json`: `tasks.*`, `inbox.*`, the boundary names, `shell.keys.title.shell_quick_capture`. The `spend` reformat was undone.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`

## v2 copies changed

Yes, two:
- `ui/templates/zeron-v2/screens/shell/init.luau`: the quick capture command and overlay, as the main file.
- `ui/templates/zeron-v2/screens/shell/page.luau`: plugin `zeron` pages, as the main file.

v2's own rail has no change, because v2 keeps no copy of `rail.luau`. Lead blesses (U26-M9 on the Mac if not here).

## Folders left

- `/tmp/cloud/dev`, the Linux Dev's data dir with 1,000 seeded mock tasks.
- `apps/zgx/target/debug/incremental` was deleted at the end.
