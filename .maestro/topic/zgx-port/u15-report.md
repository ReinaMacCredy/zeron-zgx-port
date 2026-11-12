# U15 report: 2a composer and controls

Base: HEAD 97f5474f5. Working tree only, nothing committed in this repo. Driven on `Zeron Beta Dev 64`, gpui reference isolated `Zeron Dev 72`, both mock config only. No real harness run, no quota spent. Shots are `.maestro/topic/zgx-port/shots/u15-*`; `u15-g-*` is gpui, `u15-pair-*` is side by side with zgx on the left.

## Status

Every in-scope row of `SURFACE-CHECKLIST.md` under "Working row, pills, composer, footer" has a result: 105 verdict cells rewritten for U15, the rest of those sections kept their earlier verdict and evidence. Over the ten sections: 133 HAVE, 14 PARTIAL, 16 MISSING (each with its reason or the unit that takes it).

Tests and suites: see "Suites" at the end.

## Habits, pressed on Dev

| Habit | What was pressed | Result | Layer |
|---|---|---|---|
| Type to focus from anywhere parked | Focus on a tab, typed "hello" with no target | Landed in the draft; also a new chat: "hi" | Dev, driver `type` as a keyboard (fork e60e0355) |
| Cmd+V from parked focus pastes at once | Parked, `cmd+v` | "pasted words" in the draft (clipboard saved and restored around every paste proof) | Dev, driver paste stroke (fork 50ef4515) |
| Composer does not jump | Read `#composer-toolbar` and the field through a notice, turn start, draft 1 to 30 lines, menu open | Toolbar 319,911 660x24 fixed every time; a notice and a long draft grow the top only; a menu changes nothing in the composer | Dev |
| Steer does not interrupt | Queued row, Steer pressed during a run | Stop button stays, run alive (`u15-steered-dark`). Host test `a_queued_row_is_steered_unless_it_carries_files`. Base called `SendQueuedMessageNow`, which interrupts: that was wrong | Dev, Rust |
| Stop does not kill sub-agents | Same RPC as gpui: `QueueCommand {kind:"interrupt"}`, no teardown | Mock has `stops_turn_in_place` false, so on mock Stop terminates either way. Not provable on mock: Read level plus same RPC. Stated in "Not run" | Read |
| Long paste becomes an attachment | 4,999 characters, then 5,000 | 4,999 stays in the draft, 5,000 is a chip (`u15-paste-chip-dark`) | Dev |
| Images and files survive being queued | Paste, then Enter during a run | Row "with a file" with thumbnail, Send now pressed: bubble "Pasted text 1" + "with a file"; click opens the viewer "Pasted text 1 · 1 line" (`u15-pasted-viewer-dark`) | Dev |
| Click outside closes every menu | `/` open, clicked away | Closed | Dev, test |
| Esc closes the menu before anything else | `/` open, Esc | Menu hidden, "/" kept, field still focused; second Esc blurs. Queue edit and stop in between: tests | Dev, Luau |
| A menu never covers what is typed | Long draft, `/` | Panel full pill width above the pill, bottom above the field; base opened at the caret and could cover lines | Dev |
| `/` built-ins, `$` skills, `@` mentions | Each opened | `u15-pair-slash-dark`, `-at-`, `-dollar-`, light slash; rows from the real host | Dev |

## What changed, by feature

Each row names the proof layer. "Dev" pressed on Dev 64. "Luau" is a test in `zgx test ui`. "Rust" is a host test. Mutations: 14 on my own Luau tests caught, 1 no match (`$S/u15/mut-out.txt`, see Falsifications).

### Composer surface and text

| Feature | Proof | Layer |
|---|---|---|
| Placeholder "Do anything…", "What's on your mind?" with no project, plan words with a 220 ms cross-fade | `u15-empty-dark`, `u15-newchat-dark`, `u15-plan-on-empty-dark` | Dev |
| Fenced code highlighted with its grammar in the draft | `ds/markdown_edit.luau`; test "a fence's lines"; `u15-pair-fence-dark`. PARTIAL: no mono face in the editor (fork polish) | Luau, Dev |
| Grow, cap, scroll | Long draft in a 200% zoom: field 341x240 (`u15-zoom200-draft`) | Dev |
| Panel handoff fade | MISSING: an opacity effect ran before layout and never fired, so I removed it; zgx moves 336 to 174 at once | Dev |

### Attachments and paste

New `ds/pasted_text.luau` and `ds/composer_cargo.luau` rework (delegate CARGO, 22 mutations caught). Chip in the strip, viewer dialog, name "Pasted text N", refused over 24 MiB in one line.

### Predictions

Real engine path against a local fake endpoint (`$S/u15/fakepred.py`, stopped at the end, settings restored to disabled): placeholder on an empty draft, ghost at 434,868 95x22, Tab gives "Run the tests next.", "fix" shows no ghost and Tab leaves it. Dev.

### Menus

`ds/composer_mentions.luau`, `screens/chat/completions.luau` (delegate MENUS, 33 mutations, 32 caught; survivor `d.text==text` kept for parity with gpui). Panel full pill width above the pill, grows up, `/` 319,427 660x318, `$` 49 high, `@` 78. Refs capped at 300 with "Showing N of M". Pairs named above. In a composite shot the menus look see-through because the popup snapshot loses the backdrop blur: read the window, not the composite.

### Controls

| Feature | Proof | Layer |
|---|---|---|
| Plan chip beside +, Start plan morph 280 ms | Pressed: `#composer-plan` checked, `#composer-start-plan` "Start plan" 863,863 104x28 (`u15-plan-on-dark`) | Dev |
| Shift+Tab flips plan | test | Luau |
| Access chip, Full access in warning ink with the triangle | `u15-access-open-dark`, popup 300x254 | Dev |
| Session footer: Worktree, branch, ahead, merged, removed | By a session value: "3 commits not in feat/sidecar-proof", "In feat/sidecar-proof, 2 uncommitted files" read on hover (`u15-wt-ahead-dark`, `u15-wt-merged-dark`, `u15-limit-waiting-dark` for removed) | Dev |
| Session branch popover | Pressed: search, Branches, "main checkout" tag, popup 320x129 (`u15-branch-open-dark`) | Dev |
| Side chat tab on the top edge | `#composer-side-chat` 114x42 at 980,830 takes no layout room | Dev |
| Side chat chord `cmd+;` | Pressed: opens with the keys in its field, second press closes the panel, as gpui's `open_sidechat`. Test "New side chat opens at once", falsified by dropping `focus`: 1 failed | Dev, Luau |
| Follow-up behavior setting | Pressed in Settings > General: Steer written to `settings_follow_up`, restored to queue (`u15-settings-followup-steer-dark`) | Dev |
| Send, Queue, Stop | Stop pending 3-6 s on mock. Test "Stop interrupts" | Dev, Luau |

### Queue and steer rows

`ds/composer_dock.luau`, `screens/chat/queued.luau` (delegate QUEUE, 19/19 mutations caught). Optimistic rows, row with files keeps Send now, Steer all skips rows with files, Save to queue and Cancel while editing, "Editing on {device}" lock. 14 long rows on a narrow split pane: tray caps, scrolls, words fade (`u15-many-long-dark`).

### Todo panel

`u15-pair-todo-dark`, `-light`: 3/8 and 8/8 All done with dismiss.

### Notices

Failure card `u15-notice-error-dark`, `u15-notice-warning-dark`, click clears. Limit box by a session value: "Mock usage limit reached." "Resets at", Switch model, Wait for reset (`u15-limit-worktree-dark`), "Waiting for the Mock reset" + Cancel (`u15-limit-waiting-dark`). Measured here and fixed: buttons sat short of the right edge at 13 px; now 12.5 px, 26 high, ending at 963 of 970 as gpui's pr 6. Resume line after stop: test and Dev.

## Side by side and colours

Both themes with art: `u15-pair-empty-*`, `slash-*`, `queued-*`, `paste-*`, `todo-*`. Without art, both apps relaunched for it: `u15-pair-noart-empty-*`, `noart-slash-*`, `noart-queued-*`.

Sampled, no art:

| Where | zgx dark | gpui dark | zgx light | gpui light |
|---|---|---|---|---|
| Page | #0e0e10 | #0d0d0d | #fdfdfd | #ffffff |
| Pill | #0d0d0f | #0c0c0c | #fbfcfc to #fefefe | #fefefe |
| Footer row | #0e0e10 | #0d0d0d | #fdfdfd | #ffffff |
| Queue and todo tray | #0c0c0e | #0c0c0c | #fefefe | #fefefe |

The zgx dark values carry a slight blue, about 1 to 3 levels, from the base theme tokens, not this unit. The tray was a real difference, found by this sampling: #101012 and #f5f6f8 on the menus' glass. gpui uses the pill's own input tone (`queue.rs:292`, `input_glass_bg`), so `zeron.composer.tray` now takes `{zeron.composer.tint}` and `{zeron.composer.solid}`.

Window sizes: 1512x949, 200% zoom (`u15-zoom200-*`), `u15-size-1100*`, `u15-size-760*`, narrow split pane 478 wide and 165 field (`u15-sidechat-open-dark`, `u15-many-long-dark`): access chip folds to its glyph, labels fade.

## Performance

1,000 seeded sessions, 12 keystrokes each. Base with a target, tree with no target (a keyboard): base's old driver had no other path.

| Draft | Base frame p50 / p95 / max us | Base script total us | Tree frame p50 / p95 / max us | Tree script total us |
|---|---|---|---|---|
| 1 | 3528 / 6991 / 6991 | 3228 | 3743 / 14410 / 14410 | 6083 |
| 500 | 3894 / 9339 / 10349 | 4546 | 4151 / 8945 / 12895 | 6365 |
| 5,000 | 3955 / 9694 / 11397 | 8798 | 2930 / 8283 / 10899 | 9112 |

Script total is up about 2-3 ms on short drafts: the menu's trigger read, the `@` and `/` token pass and the send morph's readers. One outlier frame at 14.4 ms on draft 1, still under a 60 Hz frame.

| Other | Number |
|---|---|
| 1 MB paste | Now a chip: 67 frames, p50 / p95 / max 4696 / 12392 / 16309 us. Base has no comparable number: its driver had no paste path |
| 1 MB set directly in the field, each keystroke | 388 / 610 / 610 ms base, 410 / 500 / 500 ms tree. Still slow if the words reach the field; paste no longer takes that path |
| Open `/`, mock catalog | 20 frames, max 28.5 ms, script 17.8 ms |
| 1,200 rows set live | 8 options built, arrive 3.1 ms, ArrowDown 2.9 ms, filter 5.3 ms, reopen max 8.5 ms |
| Open `$` / `@` | max 19.8 ms / 5.8 ms |
| Idle 10 s parked | Draft 0 frames, prediction 0, queued row 0. Caret focused: 20 per 10 s, on base too |

Base open numbers are not comparable: base's `key` sent no text, so the menus never opened in that run.

## Upstream PRs (read only, nothing goes upstream)

| PR | Overlap | Result |
|---|---|---|
| #1150 queue actions | Send rule, Steer all, row popover | Taken mostly: send rule corrected, Steer all with no interrupt. Row popover left: one door per action in the row already |
| #1237 failing words | Part | Failed names in the list words taken. Keys for the picker left to U18 |
| #1250 subagents in tray | None here | Left, U17 |
| #1185 stop tasks | Read as reference | Stop tasks left |
| #1191 composer clicks opening images | gpui bug in `crates/ui/src/composer.rs` only | Read. zgx's pill takes its own press through the field overlay; not reproduced by reading, not pressed. No change |
| #1100, #1094 question panel | gpui's | Left, U23 |
| #780 stale branch labels | 0 zgx files | Left: zgx asks per turn |
| #1223 dictation | | Left, Voice last |
| #1225 Windows | | Left |
| #1182 question mode | | Left, U23 |
| #1164 plan usage in model chip | | Left, U18 |

## Decisions for Reina's acceptance

Doors:
1. Plan: chip beside + is the one door; the access panel's plan row is gone. Reason: gpui has the chip, two doors for one switch was the complaint.
2. Access and model chips stay in the footer as zgx lays them; gpui has them inside the pill on one line. U18 could revisit.
3. Attach button stays zgx's `+`; gpui shows a paperclip. Same act, opens the picker directly. I kept the mark because it is zgx's existing look; one word and it changes.
4. Follow-up behavior lives in Settings > General; gpui's is on the Shortcuts page.

Differences kept:
5. Composer width 660 against gpui's 737.
6. Steer all taken from #1150 although gpui has none; it skips rows with files.
7. Queue tray keeps its "Queued N" header and one-open accordion; gpui has plain rows stacked under the pills.
8. Remove on a queued row dims where gpui's hides.
9. Panel home letters work only while the panel home shows, so bare `i` now types i.
10. Esc still blurs at the end of its order; gpui parks elsewhere.
11. Pasted chip sits in the strip so the pill opens; gpui keeps an inline chip on one line. Queued rows show a thumbnail where gpui shows the inline chip.
12. No inline chip painting and no mention path tooltip: both need fork work (editor span radius, inline slot, hit test). Listed as optional polish, not done.
13. Fence grammar without a mono font in the draft: needs a font family per span in the fork editor.
14. "No worktree for name" is said in the notice line, gpui under a hairline in the popover.
15. `/computer-use` U25; `/diff` left, zgx has no changes tab; tasks rows in `@` left, no Tasks on zgx; dictation left, Voice last; the limit words have no {window}: the host has no usage window here.
16. Model chip reads "Choose…" for a chat whose model is null where gpui shows the default. Arose from my RPC runs with no model. For U18.
17. Trays and the side chat tab now wear the pill's tone instead of the menus' glass, as gpui. It reaches every tray in `ds/composer_dock.luau` and the v2 tokens.

## New host actions and non-owned files

New host actions, each called behind a guard so an old host reads as absent: `chat.steer_all`, `chat.limit`, `chat.compact`, `chat.set_work_tree`, `chat.prediction_consume`, `chat.read_text`, `chat.stat_files`, `chat.paste_text`. Changed: `chat.send` (`steer_now`, row id, rejects), `chat.queue` send rule, `chat.refs`, `chat.invocations`. In the plugin preview blocked list: `chat.steer_all`, `chat.limit`, `chat.compact`, `chat.set_work_tree`. Session gained `steers, prediction, limit, stopped, work_tree, compacting`, `queue[i].cargo/review`; catalog gained `access_modes, supports_plan, plan_asks, steers, compaction_unsupported`. Old-host check is by reading the guards (`M.ask`, `pcall(ui.call, ...)`), not run on Dev 60/61 (Reina's).

Files outside the owned list, each for a row:

- `screens/shell/init.luau`: the typing hook replaces the bare `i`; `require("@ds/pasted_text").Host()` in the overlays.
- `screens/shell/keys.luau`: one list line, `chat.side_chat`.
- `screens/panel/init.luau`: `lanes_card.side_tab_open`, `lanes_card.hide_side`.
- `screens/chat/lanes.luau`, `screens/chat/lane_tab.luau`, `screens/chat/shared.luau`, `screens/chat/asks.luau`: side chat focus, expired line, asks wiring.
- `screens/settings/prefs.luau`, `screens/settings/general.luau`: the setting.
- `ds/dropdown.luau`, `ds/markdown_edit.luau`, `ds/mention_tokens.luau`, `ds/tokens.luau`, `ds/user_message.luau`, `ds/transcript.luau`.
- `src/chat.rs`, `src/completion.rs`, `src/pasted.rs`, `src/plugins/preview.rs`.
- Existing host tests: `src/palette_focus_tests.rs` (`is_open` reads the whole tree), `src/picture_aspect_tests.rs` (target renamed), `tests/chat_paste.rs` (counts "Remove Image" chips).
- v2 copies: `screens/chat/composer.luau`, `screens/chat/lane_tab.luau`, `screens/panel/init.luau`, `screens/shell/init.luau`, `ds/tokens.luau`. v2 has no Asks and no splits, so its queue stays direct with a quiet `:after` and no optimistic rows.

Settings:

| gpui key | zgx store key |
|---|---|
| `followUpBehavior` | `settings_follow_up` |

## zgx fork

Branch `zeron-fork`, pushed to origin only, pin `50ef4515` in `apps/zgx/Cargo.toml` and `Cargo.lock`:

- `e60e0355`: `type` with no target is a keyboard at the focus. Test `type_without_a_target_is_a_keyboard_at_the_focus`.
- `50ef4515`: the paste stroke reaches the focused editor. Test `the_paste_stroke_reaches_the_focused_editor`.

Optional fork polish, not done: editor span radius and inline slot for chips, font family per span for fences, hit test for a mention tooltip.

## Falsifications

- `$S/u15/mut-out.txt`: 14 caught, 1 NOMATCH ("typing takes in routes off", wrong anchor text, not re-run).
- Delegates: MENUS 32 of 33 caught, CARGO 22 caught, QUEUE 19 of 19, HOST 13 caught.
- Side chat focus: removing `focus = focus` from the lane's composer fails "New side chat opens at once" (63 passed, 1 failed).
- A claim corrected by the falsifying press: chord left the keys in the main field, "z" typed went to the main draft; gpui sets `focus_pending`. First two fixes failed because activating the tab remakes the composer; request now consumed 50 ms after, by the composer left standing.
- Claims corrected by measuring: limit buttons short of the edge; tab text cut at y -16; `max_w="45%"` tab overflowing.
- The first full host run found five failures beyond the known red list; base 97f5474f5 passes the three I could run in a base worktree, so all were this unit's:
  - `every_node_tooltip_is_a_hover_card`: two raw `ui.text` tooltips in `ds/composer.luau`, which also drew unframed. Real defect, now `Tooltip {}`.
  - `palette_focus_tests` two cases: `is_open` read `app.tree()`, which stops at 200 nodes; a chat's larger composer pushed the palette past it. The palette stayed open (a scratch Luau test pressed the case). The helper now reads the whole tree, as `split_tests::full_tree`.
  - `a_cropped_picture_keeps_its_own_shape_in_every_small_frame`: the appshot chip's name is now gpui's "Preview Appshot from Safari". Test target updated.
  - `a_pasted_picture_is_carried_as_an_image`: a pasted picture is now named "Image 1.png". Test now counts "Remove Image" chips.

## Incidents

1. Hot reload broke Reina's windows for about 10 minutes. My first move of `ds/composer.luau` live carried a function tooltip, a function id and a `ui.each` over a non-state. Restored from HEAD, and from then on WIP went through a scratch copy tested first (`$S/u15/check.sh`), then temp file + mv.
2. gpui `type` with newlines sent extra messages to a mock chat on Dev 72. Mock only, no quota. Redone through the clipboard.
3. A script of mine ran `cat > /dev/null` and hung a background task; stopped. A stray `rm -f /dev/null` ran in two commands, with no effect. I also staged `ds/composer.luau` once through `/tmp/x` rather than the scratchpad, and removed that file after.

## Not run

- Stop keeping sub-agents on a real harness: mock terminates (`stops_turn_in_place` false). Read and same RPC only.
- Real harness rows: steering on a harness that steers mid-turn, compaction on one that compacts, `/compact`'s RPC.
- `chat.limit` and `chat.set_work_tree` RPCs against a real offer: compile and mock-host level; the look by a session value.
- Cloud credits refusal and its toast action on Dev: test only.
- Cmd+C in the pasted viewer.
- Dev 60/61 with an old host: guards read, not run.
- The perf table was measured before the last small edits (side chat focus, chord toggle, tray tokens, tooltips); only idle frames were re-measured after them.
- gpui's limit box: mock cannot raise one; compared by reading `limit_notice.rs`, `limit_card.rs`.
- Base keystroke with no target and base 1 MB paste: base's driver had neither.

## Rows left

MISSING or PARTIAL with reason in the checklist. Takers: Profile chip U19; compaction chip and resume card U20; thread rows in `@` U21; Computer effort tip, `/computer-use`, Terminal dock reserve U25; tasks rows in `@`, `task ` scope, no Tasks on zgx; dictation, Voice last; panel handoff fade, tried; fork polish rows; "Sends after compaction" row and removal failures PARTIAL as worded there.

## Residual risks

- Side chat focus is timing-based: the request is consumed 50 ms after opening by whichever composer stands then, because activating the tab remakes the composer (0 ms and a consume at effect time both failed). If a remount takes longer under load, an instance about to be torn down could take the request and the keys stay where they were. Pressed on Dev and tested on headless frames only.
- The tray token reaches every tray and the side chat tab; with art it is thinner than it was. Sampled without art, looked at with art only on a chat with no tray rows after the change.

## Assumptions

- Reina wants the `+` and the footer chips kept until U18 looks at them (Decisions 2, 3).
- The side chat lane's expired line and focus match gpui's intent though gpui's expiry shows in a different column.

## Incidental findings (not fixed)

- `ds/sidebar.luau` time budget: `ordered` at :2295 and :2677 trips "script exceeded its time budget" with 1,000 seeded chats, on reload and once under load average 21. Excluded file.
- `layout: screens/shell/boundary.luau:155: switch · column: zero width (0 × 902) with a child`: logged on Dev. Not checked at base and not chased, so whether this unit adds to it is unknown.
- `chat.queue_edit`, `queue_finish`, `chat.retry` use the main view, so they fail for lane chats.
- `ui/demos/files_snapshot.luau` embeds a copy of `completion.rs`; `i18n.py check` reports its keys as missing (33 problems, same source).
- Terminal-only rows sort before Zeron's.
- Side chat lane has no attachments, so a long paste there stays text.

## Folders left

Dev 72's `data/ui-settings.json` was rewritten with art off for the no-art shots; restored from `$S/u15/ui-settings-72-keep.json`. `~/Code/zgx` shows an untracked `.maestro/`: a `maestro.db` store dated 2026-11-06 18:55, made by a maestro hook while a session worked there, likely mine during the fork commits. Not committed, left in place.

`target/zgx-dev64`, `target/macos-dev72`, session scratch `$S/u15`, `.maestro/topic/zgx-port/shots/u15-*`. Dev 64 and Dev 72 quit at the end. dcg blocks moving folders to Trash, so these are for Reina or a later cleanup.

## Suites

- `zgx test ui`, alone, on the final tree: 1072 passed, 2 failed. Both known red: `a settings link (About's rows)`, `About says which Zeron this is`.
- `zgx lint ui`: 0 errors, 7 warnings, none in files of this unit.
- `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`: passed, v2 blessed last.
- `cargo test --no-fail-fast --tests` from `apps/zgx`: bin 538 passed, 1 failed, 20 ignored; failures across targets are exactly the known five: `fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`.
- Host filter on the new paths earlier: `chat::tests completion::tests pasted::tests plugins::preview` 66 passed. 8 new Rust tests.
- Base worktree `.maestro/worktree/u15-base` at 97f5474f5 for the three tests in question: 6 passed. Removed after.
- `tools/i18n.py check`: 120 new English keys, each with a zh-Hans value that differs from English. Its 33 problems come from `ui/demos/files_snapshot.luau`. The `"spend"` reformat is not in the diff.
- Idle on the final tree, chat with a draft, parked, 10 s: 0 frames. Earlier: prediction 0, queued row 0.

## After review

Review: `u15-review.md`, 26 findings. All 26 fixed; none rejected outright. 16's stated scenario was half wrong by measure (below). Every change after the coordinator's message was proven on a scratch copy of `ui/` first (`$S/u15/check.sh`, `fullscratch.sh`), then moved in leaf modules first, each file by temp and `mv`. Host changes need a build, so they cannot reach a running window.

| # | Result | What changed | Measure | Layer |
|---|---|---|---|---|
| 1 | Fixed | `session_place` no longer reacts to a state: `Dropdown.on_choose` calls `on_pick` once, and the lit row is one composer's own `use_state`, set as the menu opens. Nothing shared carries a pick | Test "a pick is the only thing": current row, then branch change and navigation: no `move:`; another row: `move:s2:`. Mutation (guard off): caught | Luau |
| 2 | Fixed | New `screens/chat/app_commands.luau`, gpui's `app_command_argument`: rest empty or starting with whitespace, no leading indentation | Test: `/compaction is broken`, `    /compact`, `/btwn` all reach `send:s2:`. Mutation: caught | Luau |
| 3, 9, 10 | Fixed | `on_send` returns `false` when the field is to stay; `ds.Composer` clears only otherwise. Blocked new chat is refused before `take` | Tests "out of Cloud credits", "Enter saving a queued row", "a new chat with nowhere to start". Mutations of each: caught. Dev: blocked keeps "a new chat words" and its chip (`u15-blocked-dark`) | Luau, Dev |
| 4, 18, 19 | Fixed | `queue_add` returns a ticket holding the chat; failure, nil and an unlisted id all end the row in that chat. A row only moved up has its hide lifted. `prune` runs only on a session with this id and a `queue` | Tests "an answer belongs", "only moves up", "not ready". Mutations of each: caught | Luau |
| 5 | Fixed | Before `take`: a `linked` chip going to another device or Cloud is refused with gpui's words, new key `chat.composer.linked_elsewhere` (en, zh-Hans) | Test: `clip.mp4 is too large to send to another device`, draft and chip kept. Dev, `here` set to a fake device so the chat reads as elsewhere: same words, `with a big file` and its chip kept (`u15-linked-dark`). A first press faking the session's `device` showed nothing: the host republished the session before Enter | Luau, Dev |
| 6, 16 | Fixed | See measure below. `lanes.take_keys` picks the side chat when the panel holds the keyboard or is expanded; a key that came up through the page or panel (`Typing.through_control`, cleared next tick in case something on the way up takes the key) stays with its control | Dev below. Test "a letter with a control of the page focused". Mutation: caught | Dev, Luau |
| 7 | Fixed | `on_dismiss_notice` clears `refused` too; lane likewise | Test "a refusal goes by a click". Dev: click on `dir is not a file.` cleared it. X shares that handler | Luau, Dev |
| 8, 15 | Fixed | `shared.cargo_props(key)`, `shared.take(key)`, keyed `attach_files`, `paste_text`, `open_pasted`, `Outgoing.parts`, `AppCommands`, `lanes.open_side`. The side chat's draft now lives with the chat's, as a split pane's does | Dev, side chat focused: long paste chip, image chip "Image 2.png" at 1197,636, Enter: bubble with "Pasted text 1" and the picture (`u15-side-chips-dark`, `u15-side-sent-dark`). `/compact` and `/btw` act there; `/btw` makes a chat whose parent is the side chat (test `create:side-a:`) | Dev, Luau |
| 11 | Fixed | No target: `@`, `$` give empty lists, `/` Zeron's own | Test, mutation caught. Dev, No project: `@` popover 49 high, no skeleton, 6 frames in 3 s (caret only, was a 30 fps loop by reading), `/mo` lists `/model` (`u15-noproj-at-dark`). `/model` plus Enter was pressed in the test only, which shows no send and no error, not the picker opening | Luau, Dev |
| 12 | Fixed | Rows come off first, and only rows that came off go into the whole. A row that left is dropped. Error partway: what came off is queued as one row, the rest stay, failure surfaced. `QueueMessage` failing after that: the transcript's row goes failed with Retry and holds the words | Dev: `alpha` removed by RPC as Steer all was pressed: the queue holds one row `beta row`, its echo aliased to it in the transcript, no `alpha` in either (`u15-steer-all-after-dark`). Test `whole_of` | Dev, Rust |
| 13 | Fixed, traced by reading | See below | Not run on a remote | Read |
| 14 | Fixed | Picked files keep their names; only a `clipboard` file is "Image N.ext" | Tests updated with the rule; mutation caught | Luau |
| 17 | Fixed | `send(RESUME_PROMPT, { resume = true })`: the prompt wins over a stray space | Test | Luau |
| 20 | Fixed | See below | Dev: a chip with a missing path: draft and chip back, notice "Your message didn't send", no bubble and no Retry (`u15-send-failed-dark`) | Dev |
| 21 | Fixed | See below | Test `resume_waits_for_the_turn`; Dev polling, three sends: `stopped` never true | Rust, Dev |
| 22 | Fixed | The 50 ms delay is gone. The panel's own `state.want_keys` and `focuser` (the terminal's mechanism) now take `side_chat`; the lane's focuser focuses, or waits on `field:get()` until the field mounts | Dev: five close/open cycles of `cmd+;`, focus in the side field each time, load average 13 to 18. Test "New side chat opens" | Dev, Luau |
| 23 | Fixed | See v2 rows below | Bless, overlay runs below | Luau |
| 24 | Fixed | gpui clamps (`effective_plan`). Host removes `plan` from the config on a harness whose descriptor says no plan, new chat and existing alike | Compile and reading. Mock offers plan, so no press | Read |
| 25 | Fixed | Search rows carry their query; while the token has moved on, Enter and Tab take nothing and are consumed | Dev positive press only, `@sczz` stayed. A test needs a text stroke that the Luau test API lacks. A mouse press on a visible row still takes it | Dev |
| 26 | Fixed | `taken` counts uses; the token at the caret opens when it is past those counted | Test, mutation caught | Luau |

**16, measured before fixing:** Open menus were never affected: Access listbox and the branch search keep their keys and stay open with a letter pressed, so the review's "the menu probably closes" is false. Controls were affected: with Tab on `#composer-plan`, `x` moved focus and landed in the draft. Parked, a session tab and a sidebar row do take it, as gpui's `typing_target` allows. After the fix: Tab stop on a control: draft empty, focus stays. Parked and session tab: letter lands. One difference: the panel box itself focused by ⌃Tab counts as a control here, where gpui parks there.

**6, measured after:** Chord: focus 1227,868 in the side field, `side words` landed there. Focus nowhere with the panel holding the keyboard: `first words` landed in the side field at 1197,800. Main transcript pressed, then `m`: lands in the main field.

**13, traced:** `QueueMessage` is not routed (the row syncs); `SteerQueuedMessageNow` is. `row_call` returned `Ok(false)` as soon as the host missed and the local watch had not listed the row, and that became success. A local watch normally beats a network round trip, but nothing guaranteed it. Now a row queued a moment ago is asked again whether or not it is listed (`just_queued`), six times over about 6 s. Still listed after that: `Err("failed")`, surfaced. Not listed after that: it ran as the next turn, which is delivery, so success.

**20, gpui read:** `composer.rs:11900`: red banner, echo removed, prompt back in the draft, files back in the stash. So on an existing chat `chat.send` with `restores` drops the pending row when it rejects, and the draft is the one door. Rows failed later by the delivery timer keep Retry, as no draft came back for those. New chat differs, for Reina below.

**21, traced:** `stopped` read `turn_stopped(last)`, true for a user entry. The pending row drops when the entry lands, and `running` follows from a separate watch, so the window exists by reading. gpui has the same shape. Measured on mock it did not show (three sends, running flips first at 0.18 to 0.2 s). Closed anyway: `awaiting_turn` holds Resume back from a successful send until the turn is seen or 10 s pass, with a republish then.

**v2 (23), row by row.** Shared modules carry 1, 4, 6, 7, 11, 14, 16, 18, 19, 25, 26 and the host carries 12, 13, 20, 21, 24.

| Finding | v2 |
|---|---|
| 2, 3, 5, 9, 10, 17 | Same `send` block as the default's; none of the old patterns remain in v2 |
| Queue, 23's own | v2's window composer now binds `Asks` instead of its own copy of questions, queue, todos. So: Steer or Send next by capability, overlay, Steer all, todo dismiss. This removes v2's own copy of them |
| 8, 15, 22 | `templates/zeron-v2/screens/chat/lane_tab.luau` takes the same `on_send`, `cargo_props`, focuser |
| Not applied | Split pane paths: v2 has no splits |

v2 overlay runs (`$S/u14/v2overlay.py`): `word` 42 passed, 1 failed (`sidebar_shelves` draft test, not this unit); `queue` 12 passed; `side`, `keeps`: failures listed are the tests of split, tabs and sidecar that v2 does not have. None of the composer and side chat tests named here fail on v2.

**Found while pressing, and fixed:** `/btw words` from the window made a chat with no parent: `open_side` now records it. From a side chat it opened on a panel nobody sees: it now takes `shown_in`.

**For Reina's acceptance, new:**
1. Refused `/compact` and `/btw` (no chat, turn running) still clear their words, as gpui's does (`composer.rs:10978`).
2. New chat whose first send fails: zgx stays on the page with a Retry row; gpui deletes the minted chat and goes back to a restored draft. One door either way; not ported.
3. Steer all takes rows off before queuing the whole. If the engine goes away in that gap, the words are on a failed transcript row with Retry rather than in the queue.
4. Resume can take up to 10 s to show after a send whose turn never starts.
5. Enter during a pending `@` search is consumed. gpui has no such state, as its list replaces at once.
6. Panel box focused by ⌃Tab: letters do not go to the side chat.

**Files added or touched beyond the earlier list:** new `screens/chat/app_commands.luau`, `screens/chat/outgoing.luau`; `screens/shell/page.luau` and its v2 copy (one `pane.on_key`), `screens/panel/state.luau`, `screens/chat/store.luau` (`set_work_tree`, so a fixture can see it). Tests extended: `composer_habits`, `chat_queue`, `chat_queue_composer`, `chat_actions`, `chat_drop`, `chat_invocations`, `lanes_in_place`, `shell_keyboard`.

**Keystroke table on the final tree** (1,000 seeded sessions, load average 33 at the start from other work on this machine, base and earlier tree as above, measured after the last edit):

| Draft | Frame p50 / p95 / max us | Script total us |
|---|---|---|
| 1 | 2881 / 5989 / 6182 | 4581 |
| 500 | 4212 / 8188 / 15125 | 6783 |
| 5,000 | 4165 / 10964 / 13643 | 12575 |

Script total on 5,000 is 9112 on the earlier tree and 8798 on base, so about 3.5 ms over 12 keystrokes, read under that load. Worst frame 15.1 ms, under a 60 Hz frame. 1 MB in the field per keystroke stays about 300 ms p50, frame only reachable by setting it directly; paste takes the chip path. Idle 10 s parked with a draft: 0 frames.

**Not run after review:** a real remote chat for 13; a harness without plan for 24; X on the refused card by press (click on the card pressed, both call the same handler); image paste into a side chat on another device; fix 25's falsification, which would have needed a live mutation on a tree Reina's windows load.

**Incident, install order:** my install order was leaf first, which is right for added symbols and wrong for a removed one. `screens/chat/lanes.luau`, which deletes `M.focus_wanted`, moved in about ten files before `screens/chat/lane_tab.luau`, whose live copy still read `lanes.focus_wanted:get()` in an effect. A window with a side chat tab mounted that reloaded inside that gap would hit a nil index. The gap is a shell loop of `cp` and `mv` (not measured, tens of milliseconds by estimate). Dev 64 logged none, but its panel was closed, and Reina's windows are unknown. Reading `screens/panel/init.luau`: `Lanes` is loaded under `pcall`, which covers a load failure only, so an effect's runtime error there would not be contained by it; it would be logged and the next reload, tens of milliseconds later, would make the tab again. When a symbol is removed, callers must move first.

**Scratch-first, one exception to name:** the last full scratch run covers everything through the `through_control` change; the two final moved files were proven there (1087 passed, 2 failed). The earlier batches `a14` to `a19` moved in after filtered scratch runs, not a full one, and the full run that covered them came after they were in the tree. It passed with known red only.

**Incident:** moving the first batch in, Dev 64 with 1,000 seeded chats logged one `script exceeded its time budget` from `boundary.load` during the reload of that batch, under load average 18. It cleared on its own and the app kept running. I did not look at Reina's windows, and whether they logged it too is not known. Later sidebar budget errors at `screens/shell/sidebar.luau:273` on Dev 64 are the seed: incidental, same as before.

**Suites on the final tree:**
- `zgx test ui`, alone: 1087 passed, 2 failed, both known red (`a settings link (About's rows)`, `About says which Zeron this is`).
- `zgx lint ui`: 0 errors, 7 warnings, none in this unit's files. `"spend"` reformat not in the diff; 121 new English keys, each with a zh-Hans value that differs.
- `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`: passed, run after the last edit to `ui/`, so `.base.json` is current.
- `cargo test --no-fail-fast --tests` from `apps/zgx`, seven variables unset: bin 540 passed, 1 failed, 20 ignored; failures across targets are exactly the known five (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`).
- Mutations after review (`$S/u15/mut2.py`, `mut3.py`, `mut4.py`): 13 applied, 13 caught, two of them only after their tests were made real (`nowhere`, `project`). Not mutated: 5, 7, 12, 13, 17, 20, 21, 22, 24, 25 (test or Dev press only).
- Dev 64 and Dev 72 quit. Same folders left as above, plus `$S/u15/applied-review` and `$S/u15/v2tree`.
