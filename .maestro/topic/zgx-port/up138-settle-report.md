# up138 settle report: the merge's test reds

Branch `zgx-port-cloud-138`, base HEAD `5e362b5` (Reina's main `5d6c083fa` plus the upstream v0.2.138 merge `225207d`). Linux cloud, mock only. Nothing was committed or pushed. The working tree holds every change. No Dev was launched, and no real model ran.

## Result

| Suite | s0 (Lead, before) | Now | Reds left |
|---|---|---|---|
| `zgx test ui` (full) | 1368 passed / 99 failed | **1411 passed / 9 failed** | Only the 9 Linux baseline reds of `cloud/base-ui.reds`. `compare.sh` reports no new UI reds |
| `cargo test --bin zeron-zgx` | 625 / 8 (bin part of s0) | **625 passed / 8 failed** | 6 baseline (`editor_menu…first_time`, `editor_scroll…sideways_swipe`, `fit_tests…one_way`, `menu_bar…first_keeps_it`, `shortcut_tests…rebound…`, `shortcut_tests…any_focus`), plus `zeron_v2_is_in_step_with_the_default` (the Lead blesses), plus `split_tests::a_dragged_sidebar_edge_builds_no_list` (**left for U27e**, see Host reds) |
| `cargo test --test pointer_cursor` | red | 2 passed | none |
| `cargo test --test archived_list` | red | 2 passed | none |

About `compare.sh` on the host side: its "Host fixed" list shows the `--tests`-only baseline names (`no_debugging_left_in_src` and others). They are listed only because this run was `--bin` only, as the brief asked. They were not fixed. The two host test files with new reds were run by name. Logs:
- `/tmp/claude-0/-home-user-zeron-zgx-port/52b2bb43-ee85-52bc-95e5-a4970009aa49/scratchpad/s2-ui.log` (final UI run)
- `/tmp/claude-0/-home-user-zeron-zgx-port/52b2bb43-ee85-52bc-95e5-a4970009aa49/scratchpad/s1-host.log` (bin run)

The bin run came before the hover card's last change to 1 × 1. That change touches only Luau, and only `pointer_cursor`, `shell_tests::` and the UI suite cover it. All three were rerun after it.

## How each red was settled

Every one of the 90 new UI reds and the 3 host reds got a verdict. The groups are below. The per-test table comes after them.

- **Fixture contract (upstream's completions).** `completions_fixture.luau` now wires `Completions.bind { key, text, agent, target, files, in_chat, run }` and `Mentions.use { sources = c.lists, enabled, empty, on_choose }`, with `ui.popover(m.popover(pill))` as `ds/composer.luau` does. The upstream file is unchanged on this point. The 17 tests that crashed at `completions.luau:75` now run against upstream's popover. Each one then got its own verdict. A closed popover keeps its rows in the tree, marked `hidden`, so the adapted tests check that the popover shows (a `shown` helper in `mentions.test.luau` and `chat_invocations.test.luau`).
- **Upstream's tests on our fixtures.** `chat_where.test.luau` and `chat_where_cloud.test.luau` had kept our old helpers, which drive our place chips. They are now upstream's files byte for byte, and they pass: 16/16 on upstream's Work in panel. The chat_actions footer test is upstream's version.
- **Tree budget.** The merged shell has more nodes, so a whole-window `tree()` stops before the Settings page's rows. That made two reds: `private_text` in the UI suite and `archived_list` on the host. Both now read the page's own tree (`#settings-page`).

## Real regressions fixed (smallest change)

1. **A mention menu never reopened where the last one was** (`ds/composer_mentions.luau`, upstream's file). The dismissal was keyed only by the token's position. So after a picked or Escaped token at the start of a draft, the next draft's `/` at the start stayed closed, even after a send. I reproduced this in the real chat composer (chat_fixture): pick `/review`, send, type `/rev`, and no menu opens. This breaks upstream's own header ("Escape puts the popover away until the token is typed at again"). The fix: a dismissal holds only while the draft is unchanged, and any edit clears it. Caret moves still keep it shut, and a picked token stays quiet. +13/−3 lines.
2. **A new chat with no project: `/` and `@` loaded forever** (`screens/chat/completions.luau`, upstream's file). With nowhere to ask (`invocation_key()` nil) the `/` list stayed nil, a skeleton with no Zeron commands, so `/model` could not be reached. `@` with no `files()` target never got a list. Now `/` lists Zeron's own commands, and `@` gets an empty list ("No files available").
3. **The Tasks card's "assign to a thread" crashed** (`screens/tasks/card.luau:324`, a call to the nil `completions.thread_items`). Upstream's completions has no thread matcher. The card's only caller now has its own local `thread_matches`: main's logic, six at most, this project's first. The unused `completions` require is gone.
4. **The side chat's tab lost gpui's Working dot** (`screens/panel/init.luau`, named by the merge Lead). The merge skipped the badge dot whenever `Lanes.state` existed. The `or stated` exclusion is removed. Upstream's end-of-tab state mark stays, so a working side chat now shows both marks (Mac list M138-S2). The v2 copy never had the exclusion.
5. **A Running tray behind the pill repeated the U17 pill row** (`screens/chat/composer.luau`, `screens/chat/lane_tab.luau`). The merge passed `asks.tasks` to the composer while the deck is off, so our `composer_dock` drew a Running tray (Helper, npm test, each with Stop) under the pill row's Agents and Shells. Main never passed tasks there. Now tasks go to the composer only with `Deck.on` (1B: the pill row carries running work). This fixed both chat_pills reds.
6. **New project said "Something went wrong" for a missing folder** (`screens/shell/add_project.luau`, upstream's file). A host refusal reaches a script as userdata with `message` and `__tostring` (zgx `zgx-script/src/errors.rs:116,123`). Upstream's `says()` read only strings and tables. It now falls back to `tostring(err)`, as the rest of the app does. "No folder at /gone" shows again.
7. **The session hover card's layer stood the window's size in front of the resize edges** (`screens/shell/init.luau`, host red `every_resize_edge_shows_its_cursor_alone_and_in_a_split`).
   - Cause: upstream wrapped the card in a box `root.width × root.height`. In a split, after a drag from a sidebar row, that box took the sidebar edge's column-resize cursor away. This is the bug the test's header says was fixed once. A probe test, deleted after, found nodes @146/@567/@569 under `#shell`'s hover-card anchor in front of the edge.
   - Fix: the wrapper is now `w = 1, h = 1, overflow = "visible"`, and the card stays absolute from the same origin.
   - Why 1 and not 0: a first try with `w = 0, h = 0` broke upstream's `session_card_place` "the card leaving stays where it was as the next comes". zgx's presence drops a leaving entry with zero layout bounds at once, without its exit (`zgx-script/src/lower.rs` presence, "Laid out, so shown"). The full UI run caught it, and the 1-point wrapper keeps both: `session_card_place` passes, `pointer_cursor` 2/2, `shell_tests::` 15/15, `zgx test ui "card"` 81/0.
   - **The same change is in the v2 copy** `templates/zeron-v2/screens/shell/init.luau`. Its visual check is on the Mac list (M138-S1).

## Host reds

| Test | File | Verdict | Why | What changed |
|---|---|---|---|---|
| `plugins::official::tests::zeron_v2_is_in_step_with_the_default` | src/plugins/official.rs | Left for the Lead | The Lead blesses v2 last | nothing. The v2 files changed are listed below |
| `a_reload_puts_the_page_back_with_the_same_rows_in_the_same_places` | tests/archived_list.rs | Adapted | Red alone too (not a load flake): `rows: []`. The merged shell's whole-window tree stops at its budget before the Archived rows | `rows()` reads `#settings-page`'s own tree (`zgx_script::driver::tree_lines` on that node). 2/2 pass |
| `every_resize_edge_shows_its_cursor_alone_and_in_a_split` | tests/pointer_cursor.rs | Fixed | Red alone too: the hover card's window-size wrapper (regression 7) | `screens/shell/init.luau` and its v2 copy. 2/2 pass |
| `split_tests::a_dragged_sidebar_edge_builds_no_list` | src/split_tests.rs | **Left: U27e** | Red alone too, the same numbers as s0 (119 calls a frame with one chat, 257 with four: 138 > 3 × 45). That is about one script call per pane over budget. Bisect, one hook at a time, with Luau read live: removing any one of the footer's `measure(where_w / footer_w / right_w / model_w / access_w / pill_w)` brings it under budget. Removing `line_w`, `trailing_seen`, composer_cargo's width or the split pane's pill row does not. The extra call is upstream's footer fold computed (`ds/composer.luau` ~1480, which fits the access, where and model chips) re-running each frame as a pane's width moves. That is the model chip's fit, which the brief keeps for U27e ("model chip fits its text") | nothing. The bisect edits were restored |

## UI reds: the table (90)

Verdicts: **Del** = deleted (dropped under option A), **Adapt** = changed to drive what stands now, **Fix** = real regression fixed, **Left** = see the note.

| Test | File | Verdict | Why | What changed |
|---|---|---|---|---|
| a chat's footer says where it works and opens its own branch list, not the new chat's picker | chat_actions | Adapt | Its own branch list was our session branch popover (dropped). An existing chat's place being fixed is kept | Now upstream's test "a chat's footer shows its own branch, fixed, not the new chat's picker" |
| compaction: a copy compacting in the background shows its clock in the footer, then why it waits | chat_compaction | Del | `Compaction.CopyChip` sat in our old footer. Option A takes upstream's footer exactly, with only the status slot kept. See Rulings 4 | test removed |
| compaction: the ring's card: the plan's section and dot, why Compact context can't, the idle line | chat_compaction | Del | "Compaction in the ring (dot, Compact context in its card)" is dropped | test removed |
| a draft whose last word is a trigger nothing matches still sends on Enter | chat_invocations | Adapt | Upstream's test. Our kept `ds/mention_tokens.luau` opens nothing for a `$` that is a variable (mentions.test "a `$` that is money, a variable or a path opens nothing"), so `echo $HOME` shows no list. It still sends | expects no popover for `$HOME` only |
| a second use of a picked token opens its menu; the picked one stays quiet | chat_invocations | Adapt (fixture) | Passed once the fixture was fixed | none in the test |
| the catalog: Zeron's own rows stay after the agent's | chat_invocations | Adapt (fixture) | Passed once the fixture was fixed | none |
| the catalog: rows flagged plain go in as words, blocked ones won't go, terminal ones are tagged | chat_invocations | Adapt | Plain rows still go in as words (kept, `invocations.luau` is ours). Blocked rows and the Terminal tag were our menu's row states, which upstream's popover lacks | renamed "the catalog: rows flagged plain go in as words". It types afresh (`retype`), because upstream's popover follows the caret the field reports and `fill` moves no caret |
| the catalog: rows wait behind a skeleton only with none to show, and an empty list says so by mode | chat_invocations | Adapt | Rows read before showing while the list is read again is upstream's own promise, and the empty words are upstream's. `#mention-skeleton`/`#mention-empty`/`#mention-failed` and "for this project" were ours | renamed "the catalog: rows read before show while it's read again, and an empty list says so by mode" |
| the catalog: a list that failed says so over what came, by the list's kind | chat_invocations | Del | Failure words in the menu are part of our dropped mention menus | test removed |
| the catalog: why neither list came is said in gpui's words | chat_invocations | Del | The same (failure words) | test removed |
| the catalog: warm prefetch reads once 400 ms after the identity changes, not with a token open | chat_invocations | Del | Prefetch is part of our dropped mention menus. Upstream reads as a `/` opens | test removed |
| a device that can't stop a shell offers no Stop, and still lists it | chat_pills | Fix | Regression 5: the dock's Running tray carried Stop buttons | composer `tasks` only with the deck on |
| the shells pill is shells alone, as the Sidecar's list, and an agent is no shell | chat_pills | Fix | The same (`Stop Helper` came from the Running tray, not the pill) | the same |
| @ tasks: a title holding a mention lists and links by its words alone | chat_task_mentions | Del | Tasks in `@` are dropped (Rulings 1) | file deleted (4 tests, all red) |
| @ tasks: a title's brackets are escaped in its link | chat_task_mentions | Del | the same | the same |
| @ tasks: open tasks listed under Tasks, done ones left out with no query | chat_task_mentions | Del | the same | the same |
| @task scope: only tasks, past the space, done ones too, and Enter puts the task's link in the draft | chat_task_mentions | Del | the same | the same |
| @ threads: Enter takes the lit thread: its token goes, its chip comes, and it's sent as the chat link | chat_thread_mentions | Del | Threads in `@` are dropped (Rulings 1) | removed |
| @ threads: Tab takes it too, and the arrows reach the files below | chat_thread_mentions | Del | the same | removed |
| @ threads: listed under Threads, the open chat and another device's left out | chat_thread_mentions | Del | the same | removed |
| @ threads: searched as typed, by title or the start of its id | chat_thread_mentions | Del | the same | removed. The file's one green test, "the open chat can't be mentioned, dropped or typed", lost its now vacuous `@sho` half and is renamed "@ threads: the open chat can't be dropped into its own draft" (the sidebar drop, kept) |
| threads: a spawn and delegates bound after their cards are built open, and the limited one gets its card | chat_threads | Adapt (fixture) | Upstream's `chat_fixture` block replaced `lanes.open_subagent` for every test with a note, so a spawn card's open never reached `lanes.opener` | the stub notes and then calls through |
| threads: spawn cards say their tag and state, and open their subagent | chat_threads | Adapt (fixture) | the same | the same |
| a device out of reach shows why, and can't be picked | chat_where | Adapt | The file kept our helpers (our place chips) over upstream's tests | file is upstream's |
| a folder with no git runs in place, though a worktree was picked | chat_where | Adapt | the same | the same |
| a local checkout of a ref with its own worktree runs there | chat_where | Adapt | the same | the same |
| a send in a new worktree goes off the chosen ref | chat_where | Adapt | the same | the same |
| a send on another device's project goes to that project there | chat_where | Adapt | the same | the same |
| a worktree picked waits out a folder with no git for the next repository | chat_where | Adapt | the same | the same |
| another device brings its projects and their branches | chat_where | Adapt | the same | the same |
| no project: made on the device chosen, no ref | chat_where | Adapt | the same | the same |
| picking a device leaves the panel open, on to its project | chat_where | Adapt | the same | the same |
| Cloud is offered for a project it can open, and only while it's on | chat_where_cloud | Adapt | the same | file is upstream's |
| Cloud turned off while picked falls back to the project's device | chat_where_cloud | Adapt | the same | the same |
| a send on Cloud makes the chat there and runs it in its machine's checkout | chat_where_cloud | Adapt | the same | the same |
| on Cloud, the branches are GitHub's and there's no checkout to choose | chat_where_cloud | Adapt | the same | the same |
| footer: no chip and no pull request's place on a project with no git, the ring and terminal kept | chat_working_row | Adapt | The stats chip and terminal toggle are dropped. The `.composer-footer-status` slot (kept) still goes on a project with no git | renamed "footer: no pull request's place on a project with no git", status slot assertions only |
| footer: the chip after the branch, the terminal toggle at the end | chat_working_row | Del | Session stats chip and footer terminal toggle are dropped | test removed |
| Resume sends its words over a stray space in the draft | composer_habits | Del | Resume button is dropped | test removed |
| Shift+Tab in the draft flips plan, not the window's focus | composer_habits | Del | Plan chip and Shift+Tab flip are dropped | test removed |
| a branch with no worktree says so under its list, which stays open, and moves nothing | composer_habits | Del | Our session branch popover is dropped | test removed |
| a pick is the only thing that moves a chat, and the row it's on already moves nothing | composer_habits | Del | the same | test removed |
| a short draft folds back to one line where the chips' words have folded | composer_habits | Adapt | Folding back to one line is kept. "Opened out with nothing written when too narrow" was our pill with its chips inside, and upstream's chips sit in the footer | renamed "a short draft folds back to one line", the narrow part removed |
| a stopped turn offers Resume with an empty draft, and it sends the words Zeron's does | composer_habits | Del | Resume is dropped | test removed. Also removed, though green (vacuous now): "words typed over a stopped turn take Resume's place" |
| with no project chosen / and @ resolve and /model takes no turn | composer_habits | Fix | Regression 2 | `completions.luau`. The test types instead of `set_state` (caret), and checks upstream's "No files available" in place of our `.mention-skeleton` class |
| a notice that moves on stays one row of the alerts | composer_in_place | Adapt | Upstream's test of the deck's alert. With the deck off, our notice line is kept | drives our notice line: the same text node across updates, Retry and Dismiss, gone with it |
| a lane's tab wears the Working dot on its badge while it runs, and loses it when done | lanes_in_place | Fix | Regression 4 | `screens/panel/init.luau` |
| a new side chat's footer is the chat page's: access, where it works, the model, all as its parent | lanes_in_place | Adapt | Line 308 `by > ay` expected our place chip under the pill. Upstream's footer is one row | asserts access < where < model on one row, under the draft |
| a side chat's profile chip changes that chat, not the page's | lanes_in_place | Del | Profile chip is dropped | test removed |
| the mention menu sits over the pill, as wide, and never reaches down over the draft | mentions | Del | Our full-width menu over the pill is dropped. Upstream's opens at the caret, 320 wide | removed |
| the mention menu: Escape holds while the caret moves in the token, an edit opens it again | mentions | Fix | Regression 1: an edit reopens it | `ds/composer_mentions.luau`. Test on upstream's popover |
| the mention menu: `@` pins staged attachments first, and one picked lands as words | mentions | Del | Attachments in `@` were our menus'. Upstream's completions has no `attachments` | removed |
| the mention menu: `@` searches for the token the caret is in, not the draft's end | mentions | Del | Upstream's completions searches the draft's end (`mentions.token(text, #text)`). Ours is dropped | removed |
| the mention menu: a burst of typing searches once, and a first search shows the skeleton alone | mentions | Adapt | Upstream also debounces (one 120 ms timer per run). `#mention-skeleton` was ours | renamed "a burst of typing searches once" |
| the mention menu: a heading goes over its row, uppercase and spaced | mentions | Del | Per-row headings served threads and tasks in `@` (dropped) | removed |
| the mention menu: a large catalog builds only the rows in view, and the keys reach the rest | mentions | Del | Our virtualised list is dropped. Upstream's builds every row (Rulings 3) | removed |
| the mention menu: a press outside closes it and still acts, a press on the draft closes it | mentions | Del | Upstream's popover is `at_caret`, so zgx passes presses through and closes it "only as the app says". Our outside-press close is dropped with our menus. A habit gap (Rulings 2) | removed |
| the mention menu: a row pressed is picked and the keys stay in the draft | mentions | Adapt | Picking by a press is kept. "The keys stay in the draft" is not: upstream's row is a button that takes focus (Rulings 2) | renamed "a row pressed is picked and closes it", keys part removed, "caret back in what was picked stays quiet" kept |
| the mention menu: a search that fails says why, retrying once when offline | mentions | Del | Failure words are dropped | removed |
| the mention menu: a selection closes it with no memory | mentions | Del | Upstream's token reads the caret's focus only | removed |
| the mention menu: an empty `@` says so by what was typed | mentions | Adapt | Upstream's words ("No matching files"; ours added "threads or tasks") | words changed |
| a path that isn't there says so | new_project | Fix | Regression 6 | `add_project.luau` |
| the project filter's New project opens it | new_project | Adapt | Two "New project" buttons: the filter's and our sidebar header's | clicks `#sidebar-project-filter >> role:button "New project"` |
| a pane's access mode folds to its glyph on one line, as gpui's under its pill's width | pane_floor | Del | Our in-pill access chip's fold. Upstream's footer chip keeps its words (option A: upstream's footer as upstream has it) | removed |
| Settings' switch hides every address in the app at once | private_text | Adapt | Tree budget: the Members rows fell past the whole-window tree's cut ("… 90 more") | reads `#settings-page`'s tree |
| (17 tests) Enter in the name saves…; Escape steps out of the edit page…; Save current as profile…; Tab walks the edit page's fields…; Up, Down and Enter walk the card…; a new chat takes a profile's picks…; a profiled chat's chip is two…; another agent's profile on a chat with history…; applying a profile on a chat with none: the full picker's Profiles tab…; instructions alone drift…; on a chat with no model…; profiles that don't list say why…; search narrows by name and notes…; the drift dot shows…; the edit page offers Full access alone…; the edit page saves what's typed…; the profile half wears the mark… | profiles | Del | The profile chip half and its profiles card are dropped. The Profiles tab only opens that card (Rulings 5). Settings → Agent profiles stays with its own tests | `tests/profiles.test.luau` deleted (all 17 of its tests were red) |
| a letter with a control of the page focused stays with that control | shell_keyboard | Adapt | It used `#composer-plan` (dropped) as the page control | uses the footer's Access chip |
| a chip's × takes it off | side_chat_attach | Adapt | Upstream's test hovered a `role:button` chip. Our kept `ds/composer_cargo` chip is a tile, with × on hover | hovers `.side-chat-tab >> "notes.txt"` |
| a passage mentioned in a side chat's draft goes in full, and comes back with it if it doesn't go | side_chat_parity | Del (for U27f) | Upstream's quote-into-draft (`chat_lane_quotes_*`) was not taken at the merge. U27f brings Mention back and its brief lists this behaviour | removed. U27f can restore it from `git show accccc852:apps/zgx/ui/tests/side_chat_parity.test.luau` |
| a tab made again after its edit was let go puts its own draft back | side_chat_parity | Adapt | "Open Queued" is the deck's. Our tray's queue rows are always open | the click removed |
| ⌘/ in a side chat opens its own model picker | side_chat_parity | Adapt | Ours opens the U18 picker (kept), not upstream's Search box | checks `#model-picker-title` and that `#model-picker-panel` shows |
| ⌘F and ⌘/ leave a panel without the keyboard to the chat page | side_chat_parity | Adapt (fixture) | Ours gives an opened side chat the keys (main's `PanelState.want_keys`, gpui's `focus_pending`). The test then needs the keys away from the panel, and the fixture's root had no `on_focus` as the shell's has | `lanes_fixture.luau`: root `on_focus = Panel.focus_moved` and an `#outside-panel` button. The test checks that the side chat holds the keys, then clicks outside |
| every folded section's count ends on the same line | sidebar_in_place | Adapt | Upstream's test of upstream's sidebar's Projects section. Our sidebar (kept) has projects as rows, with no Projects section | checks Pinned and Later only, names matched on their buttons |
| assigning to a thread links it, sends only when asked, and opens nothing | tasks_page | Fix | Regression 3 | `screens/tasks/card.luau` |

No red got the Linux-only verdict. Each of the 90 was explained by the merge. The 9 baseline reds of `cloud/base-ui.reds` were left alone.

## Rulings to confirm

1. **Threads and tasks in `@`: dropped.** I took the up138 report's reading ("Theirs lacks threads and tasks in `@`", the `chat_thread_mentions` row under dropped). The code would allow it as a later row. `screens/chat/completions.luau` `lists` (the computed at line ~37) is the one place where `given["@"]` could take extra items, for example from a `b.extra` hook beside the file results. That much is cheap. But upstream's popover (`ds/composer_mentions.luau` `row`, `popover`) draws one heading per trigger, and only file or command rows. Threads (mark, status badge) and tasks (column glyph) need row kinds and per-kind headings there. Contained, but not cheap. Not built.
2. **Two habit gaps in upstream's mention popover.** These are not fixed, because the menus are upstream's under option A:
   - (a) A press outside does not close it. zgx `at_caret` popovers pass presses through and close "only as the app says" (`zgx/src/compose.rs` `View::at_caret` doc). Upstream's `composer_mentions` never says so on an outside press. BRIEF-COMMON lists "Click outside closes" as a habit. Main did it with an `on_blur` around the pill (main's `composer_mentions.luau` ~830).
   - (b) A row picked with the mouse takes the keys off the draft. Its `ui.button` row takes focus, and arrows no longer reach the field.

   Either is a small later row in `ds/composer_mentions.luau`.
3. **Upstream's popover builds every row.** A 1200-command catalog builds 1200+ option rows; our dropped list built only those in view. A CPU concern for large skill catalogs. Later row if Reina wants it.
4. **`Compaction.CopyChip` (background compaction's clock) has no place now.** It was in our old footer, it is in neither the Kept nor the Dropped rows, and `ds/compaction.luau:1085` still has it. I deleted its test as dropped with our footer. Restoring it is about 6 lines (next to `Compaction.Chip` above the composer, or in the kept footer status slot). That is Reina's call.
5. **`#model-tab-profiles` is the dropped profile card, not the kept picker.** The brief's Kept row says "with its full picker's Profiles tab". But the tab only opens the profiles card "in the picker's place" (`ds/model_picker.luau:658-664`, `on_profiles`). The card is the dropped "profile chip half (profile picker card)", and the lanes report's `profiles` row says the `profiles` and `open_profiles` props are gone. With no `on_profiles` passed (`ds/composer.luau` has none), the tab is not drawn. Bringing the tab back means bringing back the card (main's `ds/composer.luau` 1576-1730, `ds.ProfilePicker`). So the composer currently has no way to apply a profile. Settings → Agent profiles and `req.profile` remain.
6. **The side chat tab shows two marks while it works.** It now shows the badge's Working dot (gpui) and upstream's end-of-tab state mark (`SessionRow.state`, which `side_chat_parity` "a side chat's tab says what it's at" tests). I kept both rather than change upstream's tests. Mac proof M138-S2 decides.
7. **The deck-off composer gets no running tasks** (regression 5). If U27a turns the deck on, `Deck.on:peek()` passes them as before.
8. **Two tests renamed or trimmed beyond the red list:** "words typed over a stopped turn take Resume's place" (green but vacuous, Resume dropped) was removed. "@ threads: the open chat can't be mentioned, dropped or typed" was trimmed and renamed.

## Falsifications (break, see it fail, restore)

| What was broken | Check | Seen | Restored |
|---|---|---|---|
| Adapted: `lane_tab.M.open_model` returns true without bumping its picker | `zgx test ui "in a side chat opens its own model picker"` | FAIL at `side_chat_parity.test.luau:198` | 1 passed |
| Fixed: the mention dismissal effect back to position-only (upstream's) | `zgx test ui "the mention menu"` | 2 FAIL ("an edit opens it again" :165, "a new draft's token where the last one's was opens it" :194) | 5 passed |
| Fixed: the badge dot skipped for side chats again | `zgx test ui "Working dot"` | FAIL at `lanes_in_place.test.luau:454` | 1 passed |
| Fixed: `completions.luau` back to `if b.agent() == nil` | `zgx test ui "with no project chosen"` | FAIL at `composer_habits.test.luau:122` | passed |
| Fixed: the hover card wrapper at the window's size (the merge's state) | `cargo test --test pointer_cursor` | FAIL "in a split: the sidebar's edge, y 120" (the pre-fix run) | 2 passed |
| Fixed, other side: the wrapper at 0 × 0 | `zgx test ui "the card leaving stays"` | FAIL `session_card_place.test.luau:31` "expected 59 to be 309" | 1 passed at 1 × 1 |

## Files touched

UI code (real regressions):
- `apps/zgx/ui/ds/composer_mentions.luau`
- `apps/zgx/ui/screens/chat/completions.luau`
- `apps/zgx/ui/screens/chat/composer.luau`
- `apps/zgx/ui/screens/chat/lane_tab.luau`
- `apps/zgx/ui/screens/panel/init.luau`
- `apps/zgx/ui/screens/shell/add_project.luau`
- `apps/zgx/ui/screens/shell/init.luau`
- `apps/zgx/ui/screens/tasks/card.luau`

v2 copies changed (for the Lead's `ZERON_V2_BLESS=1`):
- `apps/zgx/ui/templates/zeron-v2/screens/chat/composer.luau` (tasks with the deck on only)
- `apps/zgx/ui/templates/zeron-v2/screens/chat/lane_tab.luau` (the same, plus the `Deck` require)
- `apps/zgx/ui/templates/zeron-v2/screens/shell/init.luau` (hover card wrapper of no size)
- `templates/zeron-v2/screens/panel/init.luau` needed nothing (it never had the exclusion).

Fixtures:
- `apps/zgx/ui/completions_fixture.luau` (upstream's contract)
- `apps/zgx/ui/chat_fixture.luau` (`open_subagent` stub calls through)
- `apps/zgx/ui/lanes_fixture.luau` (root `on_focus`, `#outside-panel`)

Tests:
- adapted: `chat_actions`, `chat_compaction` (2 removed), `chat_invocations`, `chat_thread_mentions`, `chat_where` and `chat_where_cloud` (now upstream's), `chat_working_row`, `composer_habits`, `composer_in_place`, `lanes_in_place`, `mentions`, `new_project`, `pane_floor`, `private_text`, `shell_keyboard`, `side_chat_attach`, `side_chat_parity`, `sidebar_in_place`
- deleted: `chat_task_mentions.test.luau`, `profiles.test.luau`
- host: `apps/zgx/tests/archived_list.rs`

Nothing was touched in `crates/**`, `.maestro/bundle/**`, `templates/zeron-v2/.base.json`, `ds/composer_deck.luau`, the Review plugin, tok/s, the model chip width or `boundary.luau`. No `apps/zgx/src` file changed, so the host was not rebuilt for code. Scratch probes (`tests/zz_probe.rs`, `ui/tests/zz_scratch.test.luau`) were deleted.

## Not run, assumptions

- The full `cargo test --no-fail-fast --tests` was not rerun here (slow on 4 cores; the Lead's run). Run here: the bin suite, plus `--test pointer_cursor` and `--test archived_list`.
- Regression 6 relies on zgx's error userdata (`errors.rs`) reaching `add_project`'s `says()`. The fixture's `failure()` mimics it. Not proven on a live host here.
- The hover card's look while one card leaves and the next enters, now in wrappers of no size, is proven only by the host tests (card shows, beside the row, text right of the row). Its motion is on the Mac list.

## Mac proof list

- **M138-S1**: the session hover card after regression 7.
  - Steps: Dev N, the many-sessions mock seed. Rest the pointer on a sidebar row until the card shows, then move straight to the next row.
  - Check: the old card fades where it stood, and the new one stands beside its own row, not offset.
  - Then: split two chats (drag a row to the page's right edge). Hover the sidebar's edge at its top, middle and bottom: the column-resize cursor each time.
  - Save: `shots/up138s-hover-card.png`.
- **M138-S2**: a working side chat's tab.
  - Steps: Dev N, a mock chat with a side chat whose turn runs (`mock` "long" script). Look at the panel tab.
  - Check: the 7-point Working dot on the badge's corner, plus upstream's state mark at the tab's end. Reina decides whether both stay.
  - Save: `shots/up138s-lane-tab.png`. Sample the dot against `$zeron.status.working`.
- **M138-S3**: the mention popover habits in Rulings 2.
  - Steps: in a mock chat, type `/re`, then click the transcript. The popover stays open: today's behaviour, a habit gap. Then type `/re`, click `/review` with the mouse, press ←: the caret should move in the draft (today it does not).
  - Record: both, for Reina's ruling.
