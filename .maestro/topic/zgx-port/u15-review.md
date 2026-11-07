# U15 independent correctness review

Reviewer ran read-only on the uncommitted tree at HEAD 97f5474f5.

## 1. [high] Picking the branch already shown leaves `picked` set, and a later navigation or checkout moves a chat nobody asked to move
`apps/zgx/ui/screens/chat/session_place.luau:141` (verified by reading)

Evidence: The effect at lines 135-162 returns at line 141 when `name == b.live_branch()`, before the `picked:set(nil)` at line 145. `picked` is one `ui.state` and `refs` is another, so both are shared across chats. The effect reads `b.open()` and `b.live_branch()`, so it reruns when either changes. The rerun finds `name` in the stale `refs` list and calls `chat.set_work_tree { id = s.id, path = r.worktree }` at line 150 for whatever chat is open now. `ds/dropdown.luau` line 505 sets `value:set(v)` even for the current row, because `picked` starts nil.

Wrong result: Chat A is on `main`. Reina opens the branch chip and clicks `main`. She then opens chat B on `feat`, or the agent in A runs `git switch -c x`. The effect sees `main` != live branch and finds `main` with `current = true` in A's refs. It sends `setChatWorkTree` with path nil to the open chat, so B leaves its worktree for the main checkout. If the row named a worktree of A's project, B moves into that worktree. No click on B is involved. gpui moves a chat only on a pick.

## 2. [high] `/btw`, `/sidechat` and `/compact` match with no word boundary and ignore indentation, so ordinary prompts are swallowed
`apps/zgx/ui/screens/chat/composer.luau:743` (verified by reading)

Evidence: The patterns are `^%s*/btw%s*(.-)%s*$` and `^%s*/compact%s*(.-)%s*$` at lines 743 and 749. `%s*` allows zero spaces. gpui's `app_command_argument` (crates/proto/src/app_commands.rs:93) requires the rest to be empty or to start with whitespace, and it does not trim leading space. The composer comment in gpui says indentation marks literal Markdown. The grep of HEAD's composer shows this is new code.

Wrong result: A draft of `/compaction is broken, fix it` clears the draft and runs compaction with focus `ion is broken, fix it`. `/btwn` opens a side chat with the prompt `n`. An agent command such as `/compact-history` becomes a compaction. `    /compact` in a Markdown block also triggers it. In all of these cases nothing reaches the agent. In gpui all of them are sent as prompts.

## 3. [high] Sending while out of Cloud credits wipes the typed draft
`apps/zgx/ui/screens/chat/composer.luau:733` (verified by reading)

Evidence: `send` shows a toast and returns at lines 733-739 without taking the draft. `ds/composer.luau` `send` (lines 1278-1291) then runs `props.on_send(text, opts); value:set("")` unconditionally. `send_block` deliberately leaves the press live, per its comment in Props. gpui's `submit` calls `show_out_of_credits` and leaves the input untouched (crates/ui/src/composer.rs around line 10733).

Wrong result: On a Cloud chat with 0 credits, Reina types a paragraph and presses Enter. The toast shows and the paragraph is gone. Chips stay, but the text does not come back.

## 4. [high] A queued row's answer is applied to the chat shown now, not the chat it was queued in, leaving a permanent ghost row
`apps/zgx/ui/screens/chat/asks.luau:324` (verified by reading)

Evidence: `queue_added` and `queue_failed` (lines 324-346) use `b.id()`, which is `session_id:peek()` on the window composer. `composer.luau` lines 827-842 call them asynchronously, after attachments have uploaded. The overlay's add lives under the original session in `ui.shared("chat.queue.overlay")`. `queued.rows` keeps showing an unmatched add with `sending = true` until `answered` is set (queued.luau lines 164-169), and only `added` sets that.

Wrong result: In running chat A, send a message with a large image and switch to chat B before the upload finishes. There are three outcomes. On failure, `forget(B, row)` is a no-op, so A shows an inert `sending` row forever, with no way to remove it, plus the restored draft. On nil (the turn ended, so the message ran directly), the same ghost remains. On a string id with a steered row that is never listed, nothing ever matches, so the ghost also remains. It survives reloads because the state is shared. A correct answer on a queued row only clears through text matching.

## 5. [high] A file over 24 MiB attached to a chat on another device or Cloud sends a local path the host cannot read
`apps/zgx/ui/screens/chat/shared.luau:345` (verified by reading)

Evidence: `stage_files` marks an oversize file `linked = true, on_host = true` regardless of device. `chat.rs` line 1846 pushes an `on_host` path as is and skips `upload`, so the new `too_large_remote` outcome can never fire for it. gpui refuses at send (crates/ui/src/composer.rs lines 11125-11132, `linked_elsewhere_message`: 'is too large to send to another device').

Wrong result: Open a chat hosted on another device or Cloud, drop a 30 MB video, and send. The prompt is delivered with `/Users/reina/Movies/clip.mp4`, which does not exist on the host. The agent fails or invents an answer, and the composer shows no refusal. gpui keeps the draft and shows the failure.

## 6. [medium] Type to focus always targets the window's composer, even when focus is parked in a side chat
`apps/zgx/ui/screens/chat/typing.luau:17` (verified by reading)

Evidence: `take` focuses only `composer_surface.field`, which is set only by the composer with `toolbar_id`. gpui's `typing_target` (crates/ui/src/shell.rs lines 16770-16778) picks the side chat's composer when the right surface is a side chat and focus is in the right pane or the pane is taken over. The file header cites shell.rs as its source.

Wrong result: A side chat is active in the panel. Reina clicks its transcript and types `what about x`. The letters land in the main chat's draft instead of the side chat's. Pressing Enter sends a side question to the main agent.

## 7. [medium] A refused-attachment notice cannot be dismissed
`apps/zgx/ui/screens/chat/composer.luau:1358` (verified by reading)

Evidence: `notice` returns `{ text = refused, dismissable = true }` from `shared.refused` at lines 439-441. `on_dismiss_notice` only runs `own_notice:set(nil)` at lines 1358-1360. Clearing `refused` happens only in take, attach, paste and mention paths (shared.luau). The failure card's click and the X both call that same dismiss.

Wrong result: Drop a folder, or paste more than 24 MiB. The card reads 'x is not a file'. Clicking it or its dismiss button does nothing, and it stays until the next attach, send or chat switch. It returns with the draft after a switch, because `show` stores it.

## 8. [medium] A lane composer offers `/btw` and `/compact` but sends them to the agent as text
`apps/zgx/ui/screens/chat/lane_tab.luau:477` (verified by reading)

Evidence: `completions.mentions` now lists the host's plain rows (`plain` with no link, chat.invocations) in lanes. Lane `on_send` handles only `completions.command_of`, whose `ZeronCommands.CATALOG` holds neither `btw` nor `compact`. It then runs `Invocations.encode` and `store.send`. Only the window composer parses them (composer.luau lines 743-754). The same code is in `templates/zeron-v2/screens/chat/lane_tab.luau`.

Wrong result: In a side chat, type `/compact` from the menu and press Enter. The literal text `/compact` runs as a turn rather than a compaction. `/btw question` also goes to the agent as words. gpui's side chat uses the same composer and intercepts both before any turn.

## 9. [medium] Pressing Enter to save an edited queued row wipes the draft that was set aside (pre-existing, on this unit's path)
`apps/zgx/ui/ds/composer.luau:1290` (verified by reading)

Evidence: `composer.luau` `send` calls `end_edit("commit")` at lines 729-731, and that restores `e.aside` into `shared.text` at line 609. `ds/composer.luau` `send` then runs `value:set("")` straight after `on_send` returns, and `value` is `shared.text`. The Save button goes through `on_queue_save` and does not hit this. gpui's `commit_queue_edit` returns before any clearing.

Wrong result: With `half a thought` in the draft, press Edit on a queued row, change it and press Enter. The row saves and `half a thought` is gone.

## 10. [medium] A blocked new chat loses the draft and chips, despite the comment saying the draft stays (pre-existing)
`apps/zgx/ui/screens/chat/composer.luau:905` (verified by reading)

Evidence: `shared.take()` at line 763 clears text and cargo. Line 905 then does `if where.blocked:peek() then return end` with no `restore`. `ds/composer` also clears `value`. gpui's `send_blocked` guard runs before anything is taken.

Wrong result: A new chat in a project that no longer exists shows the warning line. Reina types a message, attaches two files and presses Enter. Text and chips vanish, and nothing is sent.

## 11. [medium] With 'No project' chosen on a new chat, `@` and `/` show the loading skeleton forever
`apps/zgx/ui/screens/chat/completions.luau:116` (verified by reading)

Evidence: `invocation_target` returns nil when `route.project` is nil, and `project_of("none")` gives nil. The `@` search effect returns at line 118 before searching, so `results` stays nil. `Invocations.key(agent, nil)` is nil, so `items` is nil and `lists` returns at line 57 without `/`. `loading()` in composer_mentions line 168 is then true for good. The `ui.loop` skeleton runs at 30 fps while the card is open. `command_of` sees no rows, so `/model` plus Enter is also not recognised.

Wrong result: On a new chat, pick Work in > No project and type `@` or `/`. Three pulsing skeleton rows never resolve and frames keep running until Esc. `/model` plus Enter starts a chat with the prompt `/model`.

## 12. [medium] Steer all treats a row that already left the queue as success and delivers its words twice
`apps/zgx/src/chat.rs:2449` (verified by reading)

Evidence: The loop acts only on `Err`. `row_call` returns `Ok(false)` when the row is no longer listed (line 2526), and the loop carries on, then steers `whole`, which holds that row's text. A failure on row `at > 0` also leaves the later rows queued alongside `whole`, as the code's comment accepts, and the UI unhides them.

Wrong result: Queue `a` and `b`, then press Steer all as the turn ends. The engine drains `a` as the next turn, `RemoveQueuedMessage(a)` reports removed false, and it is not listed. `whole` = `1. a\n\n2. b` is steered in, so the agent receives `a` twice. A transport error on row 2 leaves `b` in the queue and also inside `whole`, which is then delivered twice at turn end.

## 13. [medium] Steer all on a remote chat can report success when the whole message was never steered
`apps/zgx/src/chat.rs:2459` (unconfirmed)

Evidence: `.map(|_| ())` turns `Ok(false)` from `row_call` into success. The retry in `row_call` runs only if `whole` is already in this view's `open.queue`, which depends on the local queue watch having delivered before the host answers. `QueueMessage` here is not routed (engine: the row syncs), while `SteerQueuedMessageNow` is routed, so a host miss is the expected first answer. Whether the watch always beats that answer was not traced.

Wrong result: A chat on another device has two rows and Reina presses Steer all. The host misses the just-synced row while the local watch has not heard it either. No retry happens and no error shows. The transcript keeps a `sending` Pending, and `whole` waits in the queue until turn end, so nothing steered and it shows in both places.

## 14. [medium] A picked image's file name is replaced by `Image N.ext`, which the agent then receives
`apps/zgx/ui/screens/chat/shared.luau:353` (verified by reading)

Evidence: `stage_files` sets `name = Image {number}.{ext}`. `composer.luau` line 781 passes that as the attachment name, and `chat.rs` `upload(&path, &name, target)` uses it. It also feeds the sent chip. gpui's `stage_file` and `stage_file_verbatim` keep the file's name. Only `stage_clipboard_image` invents one, and 'Image N' is a mention label derived by index (crates/proto/src/attachment_mentions.rs:48), not the stored name.

Wrong result: Drop `checkout-error-safari.png`. The upload is stored as `...-Image 1.png` and the agent's prompt carries that path, so the name it could have read is lost. Two chats' `Image 1.png` also look identical in the transcript.

## 15. [medium] The side chat composer has no long-paste-to-chip, image paste or file attach
`apps/zgx/ui/screens/chat/lane_tab.luau:426` (verified by reading)

Evidence: The lane's `ds.Composer` passes no `on_paste_text`, `on_paste_image`, `on_files`, `on_attach` or `on_open_pasted`. In `ds/composer` `on_paste`, a text paste falls through to returning false. A focused split pane uses the window composer, so this bites side chats and unfocused pane paths. gpui's side chat is the full composer. The lack predates this diff, but the brief's habit is unconditional.

Wrong result: Paste 1 MB of log into a side chat. It goes into the field as text rather than a `Pasted text 1.txt` chip. Pasting a screenshot does nothing.

## 16. [medium] Type to focus fires for any non-editing focus, not only parked focus
`apps/zgx/ui/screens/chat/typing.luau:42` (unconfirmed)

Evidence: The guard is only `e.editing` and `e["repeat"]`. The shell's on_key comment says keys bubble there from whatever has focus. gpui's `typing_target` allows only parked handles, plain sidebar controls and the right pane, and it excludes an open rename or spaces menu. The old bare-`i` path took one letter; this takes every printable key and space. Whether popovers or modals stop the bubble was not traced, though `ds/dialog` says focus is trapped.

Wrong result: With focus on an open search-less menu (the access chip) or a focused tree row or list, pressing a letter nobody handles moves focus to the composer and types it there. The menu probably closes as a side effect.

## 17. [low] Resume sends a whitespace draft instead of the resume prompt
`apps/zgx/ui/screens/chat/composer.luau:794` (verified by reading)

Evidence: `resuming()` shows the play button when `has_text()` is false, which is true for a whitespace-only draft. `on_resume` calls `send(RESUME_PROMPT)`. `shared.take` then returns `typed = "  "`, and line 794 uses `if typed ~= "" then typed else text`. gpui's `send_prompt` sends the constant.

Wrong result: After Stop, a stray space is in the draft and the play button shows. Pressing it sends `  ` as a turn rather than `Resume without asking to continue.`

## 18. [low] Cmd+Enter on a just-queued row on a turn-boundary agent hides it from the queue while it waits
`apps/zgx/ui/screens/chat/asks.luau:228` (verified by reading)

Evidence: A `sending` row takes `then_send[item] = row; queued.hide(id, { item })`. On the answer, `send_row` takes the `next_turn` branch (lines 136-137) and calls only `queued.front`, so `gone[queued:n]` is never lifted. `prune` then moves it to `gone[real]` (queued.luau lines 341-344). The row's button is inert while sending, but `ds/composer` Cmd+Enter calls `on_queue_send(newest.id)` directly.

Wrong result: On an agent with `steers == false` during a run, send a message and press Cmd+Enter straight away, before the host answers. The row is in the engine's queue, first in line, but not listed, so it cannot be edited or removed until it runs. The window is the host's answer time, so it is short locally and longer remotely.

## 19. [low] A transient not-ready session wipes the queue overlay's hides and order
`apps/zgx/ui/screens/chat/asks.luau:100` (verified by reading)

Evidence: `open()` is nil unless `s.id == id and s.state == "ready"`, so `engine_queue` is `{}` during a chat switch or offline. `queued.prune(id, {})` then treats every id as unlisted and clears `gone`, `removing`, `keys`, `front` and `order` (queued.luau lines 319-374).

Wrong result: Press Send on a row (it is hidden), then the session blips offline or the chat is revisited before the host answers. The hidden row reappears on return as if nothing had happened, and its Send button can be pressed a second time. A pending reorder also snaps back.

## 20. [low] A failed send to an existing chat leaves both a Retry row and the restored draft
`apps/zgx/ui/screens/chat/composer.luau:848` (unconfirmed)

Evidence: The deliver failure path always runs `shared.restore(text_out, carried)`. `chat.rs` `mark_failed` keeps the prompt in the transcript as failed with Retry. I did not confirm whether gpui's failure also keeps a retryable row.

Wrong result: A send fails on a dropped engine connection. The transcript shows the prompt with Retry and the draft has the same words. Retrying and then sending the draft delivers it twice.

## 21. [low] The Resume button can flash after a normal send
`apps/zgx/src/chat.rs:4831` (unconfirmed)

Evidence: `stopped = !live && !sending && turn_stopped(last)`, and `turn_stopped` is true for `role == "user"`. Once the engine's entry lands and the pending is dropped, `sending` is false. If `chats.running` has not flipped yet, `stopped` is true and `resuming()` swaps Send for play. The ordering of those two updates was not traced.

Wrong result: On sending a prompt in an idle chat, the play button shows for a moment between the entry landing and the session row turning running. A press there sends a second, resume turn.

## 22. [low] The 50 ms side-chat focus delay can lose focus when the composer is rebuilt late
`apps/zgx/ui/screens/chat/lane_tab.luau:95` (unconfirmed)

Evidence: The effect waits 50 ms, clears `focus_wanted` and bumps this instance's `focus`, which is a `use_state(0)`. Its comment says activating the tab makes the composer again. If that takes longer than 50 ms (a slow frame, or the panel opening), the old instance consumes the request and the new one starts at 0 and finds nothing wanted. `focus_wanted` also stays set if no composer for that chat is ever made.

Wrong result: Under load, Cmd+; opens the side chat and the keys stay where they were, so the next typed letters go to the main composer through type to focus.

## 23. [low] The v2 template's queue differs from the default's
`apps/zgx/ui/templates/zeron-v2/screens/chat/composer.luau:1301` (verified by reading)

Evidence: v2 keeps `can_steer = running:get()` and has no `Asks.bind`, so it has no overlay, optimistic row, `on_queue_steer_all` or `on_dismiss_todos`. Dock's `action()` reads `steers() == true`, so it says Steer. Rust now picks `SteerQueuedMessageNow` for plain rows, and that defers on a turn-boundary agent. v2's `store.queue(...)` calls do attach handlers, so there is no unhandled rejection.

Wrong result: On v2 with a turn-boundary agent, a queued row says Steer where the default says Send next. A press looks like nothing happened, with no optimistic response. There is no Steer all and no way to dismiss todos. The same code also applies findings 2 and 3 to v2, since its `send` is otherwise a copy.

## 24. [low] Plan stays on in the request after switching to an agent with no plan mode
`apps/zgx/ui/screens/chat/composer.luau:896` (unconfirmed)

Evidence: `plan_on()` and the chip respect `available()`, but `plan` state is not cleared, and `req.plan = plan:peek()` still goes for a new chat. The session path's `FIELDS` includes plan too. How the engine treats it, and whether gpui's pickers clamp it, were not traced.

Wrong result: Turn Plan on with Claude, pick an agent with `supports_plan = false`, and send. The pill looks normal while the request carries `plan = true`.

## 25. [low] Stale `@` search rows bypass the filter and can be taken with Enter
`apps/zgx/ui/ds/mention_tokens.luau:142` (unconfirmed)

Evidence: `searched` rows always pass `M.filter`. `results` keeps the previous query's rows through the 80 ms debounce and the search round trip (completions.luau lines 128-150), longer on a remote chat. The first row stays lit.

Wrong result: Type `@foo`, then quickly `bar` and Enter. The row taken is the first match for `foo`, not `foobar`.

## 26. [low] A second use of an already-picked token opens no menu
`apps/zgx/ui/ds/composer_mentions.luau:180` (verified by reading)

Evidence: `taken[text]` is keyed by token text, and an entry stays while that text occurs anywhere in the draft. `is_open` returns false for it.

Wrong result: With `/review ` picked earlier in the draft, typing `/review` later in the same draft shows no menu and it stays as text. `@a.txt` behaves the same.

## Checked, no bug
- A queued row with files uses Send now (interrupt) and Steer all skips such rows: this matches gpui `QueuePrimaryAction::SendNow` (crates/ui/src/queue.rs:129), so the 'Steer never interrupts' rule holds for plain rows.
- Follow-up inversion: `(follow_up == steer) ~= inverted` matches `follow_up_steers`.
- Cmd+Enter on an empty composer activates the newest queued row and never turns into Stop, as in gpui. Enter on Stop or Resume mode does nothing.
- Real-window type to focus and Cmd+V: `key_input` dispatches KeyDown, then `clipboard_key` (which reads `focused_editor` after the focus move), then Text unless prevented. The Zeron menu bar source adds no Standard Paste item, so Cmd+V is not consumed first. This is by reading only.
- Esc order in the composer: dictation, mention list, question, `on_escape`, blur. Esc with an open menu closes the menu first.
- Old-host guards: `M.ask`, `pcall` on `chat.limit`, `chat.compact`, `chat.set_work_tree`, `chat.prediction_consume` and `steer_all`, `pcall(M.read)` in PastedText, and `el:caret_rect` under `pcall` all hold. `chat.send` returning Nil degrades to `forget`, and `can_steer` falls back when `steers` and `stopped` are both nil.
- `shared.take`/`restore` targets the right draft after a chat switch through the weak-key `taken` table. It merges chips by id and joins any text typed since.
- Paste boundaries: 4,999 versus 5,000 characters is decided by `utf8.len` when bytes are ambiguous, invalid UTF-8 falls back to bytes, and the label's head cut avoids splitting a character. The 24 MiB check runs before scanning. `zeron-attachment` links and a leading command keep the paste in the field.
- Each composer has its own `ui.use_state` and keyed `Completions` state. Split panes read drafts by chat id. A focused pane's menus are disabled through `mention_enabled`, so two menus do not open.
- Idle: the only repeating timers are `ui.every` for tasks while one runs, dictation, and `ui.loop` for the skeleton while its card shows. Ghost, prediction and prefetch timers are one-shot. Finding 11 is the one case where the skeleton does not end.
- `chat.queue` and `chat.steer_all` now go through `which`, so a lane's call reaches the lane's view. `queued.move` computes the engine index correctly with hidden and sending rows present.
- Limit reset time is in milliseconds, consistent with `until` in crates/proto/src/routing.rs.
- 100 new locale keys from the diff are all present in `en.json` and `zh-Hans.json`.
- The zgx pin diff (e82b7bcb to 50ef4515) is additive: driver `type_keys` and `press_taken`, `caret_rect`, and the inspect `type` and `press` branches. Normal app dispatch does not change.

## Limits
- Read-only: nothing was run, including the app, builds and tests. All timing claims are from reading.
- The Dev proofs for type to focus and Cmd+V in the checklist (rows at lines 2058-2059) ran through the driver strokes added in this same pin. They do not prove a real window. My check of that path is by reading, so one real press is worth doing.
- The v2 `.base.json` hashes were not recomputed against the current default files, so I cannot say the bless ran after the last edit.
- Upstream PR #1150 and the others were not read. Steer all has no gpui counterpart in `crates/`, so its behaviour was checked against the brief and the engine only.
- `ds/composer_cargo.luau`, `composer_dock.luau` (drag and tray layout) and `ds/pasted_text.luau` were read only in part. Layout, 'composer does not jump', colours and motion were not assessed.
- `ui.after` being cancelled on an effect rerun is taken from the code's own comments, not from the zgx source.
