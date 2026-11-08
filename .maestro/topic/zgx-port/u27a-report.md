# U27a report: deck 1B (Queue and Plan only) beside the U17 pill row

Branch `zgx-port-cloud-138`, base HEAD at start (working tree was clean). Linux cloud, mock only, no sign-in, no network; the seven variables unset for every test and launch. Nothing committed or pushed. No `crates/**`, no `apps/zgx/src`, no `.maestro/bundle/**`, no zgx core change; no rustfmt of `apps/zgx`. The Review plugin, tok/s and the model chip were not touched.

## What was built

| Feature | What changed | Proven by | Layer |
|---|---|---|---|
| Deck on, Queue and Plan only | `ds/composer_deck.luau`: the `M.on` flag is gone. `ds/composer.luau` builds the deck from `queue` and `todos` alone. It never passes `tasks` or `alerts`, so Running, Subagents, Processes and alert tabs are never built, counted or shown. With no queued message and no plan, the deck's top is not laid out and its pill is absent, so the composer is as before. The old tray path (`dock.Dock` behind the pill) is removed from the composer. | Luau `composer_deck_1b`: `with no queue and no plan nothing of the deck stands; one queued message brings its line` | Luau |
| The running-tasks gate | Both composers (`screens/chat/composer.luau`, `screens/chat/lane_tab.luau`, and their v2 copies) no longer pass `tasks`, `on_open_task` or `on_stop_task`. The `Deck` require and the `tasks` computed (lanes' subagents plus processes) are removed. `ds/composer` ignores `tasks` and `alerts` in any case. The gallery still passes them, so its Running, Subagents and Alerts states now show nothing (see Rows left). | `its tabs are Queue and Plan alone; agents and shells stay on the pill row`, plus `chat_pills.test` green | Luau |
| Folded line, as drawn | When every tab present reads as words, the folded pill becomes one line: the list glyph, "2 queued", "·", "Plan 3/5". It has no chevron, and a tap on either part opens that tab. With upstream's tabs (gallery, running fixture) it keeps upstream's look. | Same tests; Linux Dev shot `shots/u27a-linux-folded.png` | Luau, Dev |
| Open: two tabs | The tabs are "Queue N" and "Plan k/n" (new keys `ds.composer_dock.queue`, `plan`, `plan_count`, `n_queued` in en and zh-Hans). The Queue tab comes first, then the chevron. Steer all sits in the Queue tab's header end, and Dismiss todo list in the Plan tab's. | `its tabs are…` (`#chat-composer >> role:tab` count is 2); shot `u27a-linux-open.png` | Luau, Dev |
| The queue's one home | The deck's Queue and Plan bodies are our `ds/composer_dock` rows, now exported as `dock.queue_list` and `dock.plan`. Upstream's own `queue_row`, `thumbs`, `todo_row`, `fold_row` and `step_ring` in the deck are deleted. The tray views (`dock.Dock`) no longer show in the app. The module stays for the gallery and for these exported builders. | All `chat_queue` tests now run on the deck (`queue_fixture.luau` mounts `composer_deck.Dock`) | Luau |
| Row look, as drawn | Rows read: grip, "1." (new number column), text, thumbnails, then Edit (under the pointer, as upstream's deck), the primary action, and ✕ Remove. Remove sits at .72 at rest, as gpui does, and its glyph is now `close`. | Tests by label; shot `u27a-linux-open.png` | Luau, Dev |
| Plan folds once as it settles | Upstream's deck folded the plan on every change while all steps were done and the turn was idle, so a finished plan could not be opened by hand. It now folds once, on the change into settled (todo_panel.rs `observe`, as our tray did). Nothing opens itself (1B: the plan waits in the pill). | `chat_tasks`: `a plan tidies itself on settling, once…` | Luau |
| Pill row stays, stacked above | `pill_row`, `side_tab`, `caption_line` and the notice line now stand whether or not the deck is there (upstream dropped them with its deck). While the deck's folded pill shows, the pill row rises by the pill's height and gap (36), easing over 180 ms, so the two stack as in the mockup. This reads the deck's own state (`deck.parts`' third return), not a measured width. The side chat tab keeps gpui's 16 inset; the per-tray step went with the trays. | `the composer holds still as the deck comes, opens and folds; the pill row stands clear above it`; Rust `chat::tests::a_reload_moves_nothing` (see Incident) | Luau, Rust |
| Composer does not jump | The folded pill is absolute, out of the layout. The open deck is the frame's own top, so it grows upward and the input's top holds still. | Same test: the input's y is checked every frame through appear, open and fold (within 1 pt) | Luau |
| Notice line | Kept as it is. Upstream shows notices as the deck's first alert, but alerts stay off in 1B. The code that made the notice an alert is removed from `ds/composer`. | `composer_in_place` notice tests green | Luau |
| Side chats and splits | `lane_tab` uses the same `ds.Composer`, so it gets the same deck. Split panes keep their `on_queue_edit = nil` rule. | `side_chat_queue` (6) and `side_chat_parity` on the deck | Luau |

### What our queue rows did that the deck's rows lacked, and where each went

The deck now uses our row code itself, so each behaviour below is carried by construction. Each test below now drives the deck.

| Behaviour (ours) | Upstream deck row | Now | Test on the deck |
|---|---|---|---|
| Headless rows: "See the attached image(s)." or "file(s)." | Blank text | Carried | `chat_queue` `a row of files alone says what it carries` |
| Steer all (#1150), skipping rows with files | None | Queue tab header end | `chat_queue` Steer all ×4; `composer_deck_1b` `Steer all, ✕, Edit and Steer…` |
| Row pictures: Lightbox thumbnails, pictures from another device (`queue_pictures`), "+N" with names | Plain thumbnails, no lightbox, no remote resolve | Carried | `chat_queue` `thumbnails…`, `a picture sent while a turn runs…` |
| Failed send: the row comes back, and the notice line says "Couldn't send that message: …" | None | Carried. There is no Retry button on a queued row, in ours or gpui's: the row's own Steer is the retry. | `chat_queue` `a steer refused…`; `queue_attachments` `…doesn't go when steered…`; `composer_deck_1b` `a queued message that fails keeps its row, and its Steer tries again` (two sends) |
| A row edited elsewhere (`locked`): its words, action off, grip faint | Its words, dimmed, every action off | Ours (Edit and Remove stay, as gpui) | `composer_deck_1b` `a row held on another device…` (new) |
| Caption "This agent can't be steered mid-turn…" | Dropped with the deck | Kept with the deck on | `composer_deck_1b` `with the deck there, the caption still…` (new, falsified) |
| Review, Saving…, Removing…, Sends after compaction, "Send now" disabled while capabilities are unknown, ⌘↵ hint on the newest row, rows kept across the engine's copy (`key`) | None | Carried | `chat_queue` (27 tests, all on the deck) |
| Edit, Save to queue and Cancel in the composer, files as chips | Edit only | Carried | `chat_actions` (2), `queue_attachments` (4), `side_chat_queue` (3), `side_chat_parity` |

`lanes_in_place.test.luau` has no queue test (its tests are the pill row's agents), so nothing moved from it.

## Tests and falsification

New: `ui/tests/composer_deck_1b.test.luau` (7 tests, on `chat_fixture`).

Moved to the deck's controls (the Queue tab is opened from its pill first, each marked "(The deck's Queue, opened from its folded pill.)"):
- `chat_actions` 2
- `chat_queue_composer` 1
- `queue_attachments` 5
- `side_chat_queue` 4
- `side_chat_parity` 1

`chat_queue` (27) runs unchanged on the deck, through `queue_fixture.luau`. That fixture keeps the Queue tab open while it has rows, as a person who opened it would.

`chat_tasks` plan tests:
- **Deleted:** `a plan with work left opens; a finished one stays compact`. It tested the tray opening itself, which 1B does not do (the reason is in the file).
- **Replaced by:** `a plan waits folded in the deck's pill, its count there, and opens to its steps`.
- **Moved to the deck:** the other three (settle once, dismiss, long-plan folds).

`composer_deck.test` `the chevrons`: "Open Todo" now reads "Open Plan".

Falsified (break, see it fail, restore, see it pass):
1. **The gate.** `tasks` passed to the deck again, in `ds/composer` and in the chat composer.
   - `its tabs are Queue and Plan alone…` fails: the pill shows "Open Running", and the 1B line falls back to upstream's look.
   - `chat_pills` `the shells pill is shells alone…` and `a device that can't stop a shell offers no Stop…` fail. That is the settle's regression 5.
2. **The pill row lift.** Its `y` left at -34: `the composer holds still… the pill row stands clear above it` fails at :151.
3. **Settle once.** The plan refolds on every change while settled, as upstream's did: `a plan tidies itself on settling, once…` fails at :108.
4. **The caption.** Hidden while the deck stands: `with the deck there, the caption still says…` fails at :185.

## Suite comparison

| Suite | Result | Against the Linux baseline |
|---|---|---|
| Full `zgx test ui` (before the last two tests were added) | 1416 passed, 9 failed | The 9 reds are exactly `cloud/base-ui.reds`; `compare.sh`: no new UI reds |
| The two tests added last | Run by name, both pass | Not part of the full run |
| `cargo test --bin zeron-zgx` | 625 passed, 8 failed | Same as the settle's result |

The 8 host reds:
- the 6 baseline: `editor_scroll…`, `editor_menu…`, `fit_tests…one_way`, `menu_bar…first_keeps_it`, and the two `shortcut_tests`
- `plugins::official::tests::zeron_v2_is_in_step_with_the_default` (the Lead blesses)
- `split_tests::a_dragged_sidebar_edge_builds_no_list` (left for U27e by the settle)

`compare.sh` lists `--tests`-only baseline names as "fixed" only because this run was `--bin`. The full `cargo test --no-fail-fast --tests` was not run; it is left to the Lead.

Logs are in `/tmp/claude-0/-home-user-zeron-zgx-port/52b2bb43-ee85-52bc-95e5-a4970009aa49/scratchpad/`: `a3-ui.log` and `a3-host.log`.

### Incident (found and fixed)

The first host run had a new red: `chat::tests::a_reload_moves_nothing`, in its "queue tray" scene. On a reload the pill row started at -34 and eased up, because the lift waited on the pill's measured width (`on_pill_width`), which is nil on the first frame. The lift now reads the deck's state (`any() and not is_open()`), which is the same on a reload's first frame. After the fix:
- the test passes alone
- the full bin run shows no new reds
- the Luau hold-still test still passes

## Running mock Dev (Linux, Xvfb, software rendering)

The engine ran with `ZERON_MOCK_TODO=1 ZERON_MOCK_DELAY_MS=700`: a paced copy of `launch.sh` in the scratchpad, run dir `/tmp/cloud/u27a`.

1. "hello mock" was sent. During the turn, "Then update the changelog" and "Run the tests again" were sent; both queued.
2. Folded: the pill read "≡ 2 queued · Plan 2/8". The pill row sat clear above it (`#composer-pills` at y 655 to 683, the deck pill at 689).
3. Opened: tabs "Queue 2" and "Plan 2/8", Steer all, and each row with Steer and ✕.
4. Steer on row 1: the row left, and the turn kept running (Stop and Working stayed). Steer did not interrupt.
5. When the turn ended, "Run the tests again" went out as the next turn. At rest, the pill read "Plan 8/8".

Idle frames, Linux numbers only:
- 10 s with the deck folded (the plan): `nothing ran`, 0 frames
- 10 s with the Plan tab open and at rest: `nothing ran`, 0 frames
- The fold, by comparison, drew frames while it played

Shots, for layout only:
- `shots/u27a-linux-folded.png`
- `shots/u27a-linux-open.png`
- `shots/u27a-linux-plan-open-idle.png`

The Dev was quit with `quit.sh`. The mock could not seed subagents or a background shell in the same chat, so the pill row and the deck pill together are proven by the Luau test, and the look goes to the Mac list (M3).

## Rows left, with reasons

- **The deck folds by default.** gpui's queue rows always stand under the pill, and gpui's plan opens itself. Reina's 1B mockup draws both folded into one line, so I followed it. The checklist marks Queue tray and Expand and collapse as PARTIAL (Mac proof).
- **Edit shows only under the pointer.** That is upstream's deck, and the mockup draws only "Steer ✕". gpui shows Edit at .72. If Reina wants gpui's, it is one opacity in `composer_dock.luau`'s `side()`.
- **The gallery.** `demos/composer.luau` still passes `tasks` and `alerts`. Its Running, Subagents and Alerts states show no deck now. `ds/composer`'s Props keep those fields with a one-line why. The deck module keeps upstream's running and alert tabs for merges and for its own tests (`composer_deck.test`, `running_tray.test`, on `running_tray_fixture.luau`). They pass, but nothing in the app builds them. Delete them if 1B is final and merges stop needing them.
- **Unused upstream helpers.** `screens/chat/lanes.luau` `M.tasks` and `M.open_task` are no longer called. They are not my file, so I left them.
- **Checklist counts table.** The region counts at the top of `SURFACE-CHECKLIST.md` were not recounted. Two Composer rows went from HAVE to PARTIAL.
- **Keyboard reorder (Alt+↑/↓).** It is the same `ui.each` `reorder`, but no test presses the keys.

## Mac proof list

- **U27a-M1: folded line, both themes, beside gpui.**
  - zgx: Dev 60 (`zeron app launch --zgx --mock --n 60`), with its engine started with `ZERON_MOCK_TODO=1 ZERON_MOCK_DELAY_MS=700`. In a mock chat, send "hello mock", then queue "Then update the changelog" and "Run the tests again" during the turn. Shoot the composer, `shots/u27a-folded-{dark,light}.png`.
  - gpui: Zeron Dev 72 with two queued messages and the todo panel; gpui has no deck. Save `shots/u27a-gpui-queue-{dark,light}.png`.
  - Sample the deck pill's glass against the Scroll to end pill's (they should match: both use `glass.style(…, "menu")`), and the text ink of "2 queued" against the tertiary "·".
- **U27a-M2: open Queue and Plan tabs against gpui's rows and todo panel.**
  - Dev 60, same chat. Open Queue, then Plan. Save `shots/u27a-open-queue-{dark,light}.png` and `u27a-open-plan-{dark,light}.png`.
  - Compare against gpui's queue rows (queue.rs: 32 rows, 12.5 text, 72-wide primary action) and todo panel. Sample the row hover fill and the tab thumb (`$zeron.composer.deck.thumb`).
  - Hover a row: Edit appears. ✕ is at .72 at rest.
  - Name the differences: the "1." number column, Edit under the pointer only, ✕ glyph in place of the trash.
- **U27a-M3: pill row and deck pill stacked.**
  - Dev 60, a chat with a running background shell and subagents (a mock seed with `ZERON_MOCK_BACKGROUND`, or the U17 recipe) plus two queued messages, at 1200 × 900 and at 760 × 900. Save `shots/u27a-stack-{wide,narrow}-dark.png`.
  - Check: no overlap; the Agents tiles, ? Waiting and Shells are unchanged; the Waiting card opens above the raised row.
  - Feel: the row's 36 pt rise eases (180 ms) as the first message queues and as the deck opens or folds; the composer's input does not move.
- **U27a-M4: frames.** Dev 60, deck folded at rest, then the Plan tab open at rest, after the turn ends. `zeron app frames --target "Beta Dev 60"` over 10 s must read 0 each time. Also record the frames during an open or fold. Baseline is the previous commit (no deck: 0 idle). Linux read 0 and 0.
- **U27a-M5: side chat and split.** Dev 60, open a side chat (⌘;) and a split, and queue two messages in each while it works. Check:
  - the folded line fits a narrow composer
  - open rows go to glyph actions (`narrow`)
  - Steer from the side chat's deck
  - Save `shots/u27a-side-{dark,light}.png`.
- **U27a-M6: Steer and ⌘↵ feel.** Dev 60, during a mock turn with two queued messages: Steer row 2 (the turn keeps running), then ⌘↵ with an empty draft (the newest row steers). Steer all with two plain rows and one with a file: the file row stays.
- **U27a-M7: upstream PR #1150 (Steer all), to read on the Mac.** `gh pr view 1150 --repo zeronsh/zeron`. Check whether upstream's Steer all also skips rows with files and needs two or more rows, as ours does (`dock.queue_list` `can_steer_all`), and whether it sits in the header or over the rows.

## Files touched

- `apps/zgx/ui/ds/composer_deck.luau`: flag removed; Queue and Plan bodies from the dock; the 1B folded line; tab titles; settle-once; third return from `parts`; upstream row builders deleted
- `apps/zgx/ui/ds/composer_dock.luau`: `key_held`, `plan` and `queue_list` exported from `Dock`; the row's number column, Edit under the pointer, ✕ after the primary action
- `apps/zgx/ui/ds/composer.luau`: deck with queue and plan only; tray path and notice-as-alert removed; pill row, side tab, caption and notice kept; pill row lift
- `apps/zgx/ui/screens/chat/composer.luau`, `apps/zgx/ui/screens/chat/lane_tab.luau`: running tasks no longer given to the composer
- `apps/zgx/ui/locales/en.json`, `apps/zgx/ui/locales/zh-Hans.json`, `apps/zgx/ui/ds/locale_en.luau`: 4 keys, added by hand in `tools/i18n.py merge`'s shape; no `spend` reformat
- `apps/zgx/ui/queue_fixture.luau`: mounts the deck
- Tests:
  - `apps/zgx/ui/tests/composer_deck_1b.test.luau` (new)
  - `apps/zgx/ui/tests/chat_actions.test.luau`
  - `apps/zgx/ui/tests/chat_queue_composer.test.luau`
  - `apps/zgx/ui/tests/chat_tasks.test.luau`
  - `apps/zgx/ui/tests/composer_deck.test.luau`
  - `apps/zgx/ui/tests/queue_attachments.test.luau`
  - `apps/zgx/ui/tests/side_chat_parity.test.luau`
  - `apps/zgx/ui/tests/side_chat_queue.test.luau`
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`: verdict and evidence cells in Pill row above the composer, Queue and steer rows, Todo panel (the deck changed it too) and Notices above the composer
- Shots: `.maestro/topic/zgx-port/shots/u27a-linux-{folded,open,plan-open-idle}.png`

## v2 copies changed

- `apps/zgx/ui/templates/zeron-v2/screens/chat/composer.luau`
- `apps/zgx/ui/templates/zeron-v2/screens/chat/lane_tab.luau`

Both get the same gate change. The Lead runs `ZERON_V2_BLESS=1`; `zeron_v2_is_in_step_with_the_default` is red until then.

## Left behind

- Run dir `/tmp/cloud/u27a` (Dev quit)
- Scratch logs and the paced launch script in the scratchpad named above
- No folders in the repo

## After review

Fixes for `u27a-review.md`, in the working tree (nothing committed). Each fix has a Luau test that I falsified: break the fix, see the test fail, restore, see it pass. Another thread (U27b, the Review plugin) had uncommitted edits in the tree throughout. I did not touch its files: `src/chat.rs`, `src/chat/review.rs`, `chat_fixture.luau`, `ds/transcript.luau`, the locales, `review.luau`, `row_props.luau`, `title_bar.luau`, `plugins-builtin/review/`. `SURFACE-CHECKLIST.md` also showed edits that are not mine, so I left its cells alone. The rows below need no verdict change beyond what the report already says.

### 1. Medium: the lifted pill row covered the Working row

- **What changed:**
  - **The lift is now conditional.** The pill row rises over the folded deck pill only when its pills would meet that pill. In `ds/composer.luau`, `lift` compares how far the pills reach with the pill's left edge plus the 8 pt pair gap.
    - The reach comes from `pills_reach`.
    - The pill's left edge comes from a new fourth return of `deck.parts`, taken at rest: the centring, the aside for Scroll to end, and the side tab's clamp from finding 4.
  - **Where the reach comes from.** `screens/chat/pills.luau` now holds its pills in an inner row as wide as they stand. That row reports its width through a new optional `on_extent`. The cards stay absolute against the outer row, which is `relative`, so their widths, the document order and the Tab order are unchanged.
    - pills.luau was not on my list of files. This is the smallest change that let the composer know the pills' width.
  - **The transcript keeps the room.** `ds.Composer` reports the lift through a new `on_lift`. `screens/chat/dock.luau` gets `Dock.lift(key)` and an optional second argument on `Dock.room(height, lift)`, and adds the lift to the transcript's `foot`.
    - Without that argument, `Dock.room` reads the chat page's lift, so `session.luau` needed no edit.
    - The chat page composer writes `Dock.lift("page")`, and each lane writes its own slot.
    - A focused split pane reads the page's lift, as it already reads the page's `dock_h`.
  - **Reload stays still.** The reach (`chat_pills_reach`, and per lane slot) and the deck pill's width (`kept("deck_pill_w")`) are kept states. A reload therefore decides the lift from its first frame, and `a_reload_moves_nothing` still passes.
- **Tests** (`composer_deck_1b`):
  - New: `the pill row rises over the deck's pill only where its pills would meet it, and the conversation keeps clear of it`.
    - At 900 wide with only Shells running, queueing leaves the row and the Working row exactly where they were.
    - At 600 wide with Agents and Shells running, the row rises clear above the deck pill, and the Working row ends above the row.
  - Changed: `the composer holds still… the pill row stands clear of it`. It now checks that the Shells pill and the deck pill don't intersect, where it used to check "row above pill".
- **Falsified:**
  - Lift made unconditional again: fails at :216 (row at 541, expected 577).
  - `Dock.room` without the lift: fails at :238 (the Working row under the row).

### 2. Medium: the folded deck pill covered the notice line and the failed-send card

- **What changed:** in `ds/composer.luau`, the pill row and the folded deck pill moved out of `body` into the composer's outer column, which is now `relative`.
  - The pill row is that column's first child and takes no room.
  - The folded pill is absolute at `-(PILL_H + PILL_GAP)` from the column's top.
  - Both now stand above everything the column stacks over the pill: the notice line, the compaction chip and the resume card. They keep the disabled dimming, through a shared `dimmed()`.
  - This also clears the older overlap the review noted (the U17 row over the notice card's lower part).
- **Test:** `the folded pill and the pill row stand over the notice line, never on it` (new, `composer_deck_1b`). It covers the offline line, and a failed Steer with the deck folded ("Couldn't send that message").
- **Falsified:**
  - Folded pill back in `body`: fails at :251.
  - Pill row back in `body`: fails at :252.

### 3. Medium: in a side chat, Jump to latest and the deck pill sat on the same spot

- **What changed:** in `screens/chat/lane_tab.luau` and its v2 copy, a new `pair(slot)` keeps each lane's own Jump width, deck pill width and pills reach, as `ui.state` keyed by slot.
  - The lane composer now passes `aside`, `on_pill_width`, `pills_reach` and `on_lift`.
  - The lane transcript now passes `beside` and `on_jump_width`.
  - `lanes_fixture.luau` gets a `side_long` command: 60 messages in tab1's view.
- **Test:** `scrolled up with a message queued, a side chat's Jump to latest and its deck's pill stand side by side` (new, `side_chat_queue`). In the run, Jump sits at x 777..926 and the pill at 934..1042.
- **Falsified:** without the lane's `aside` and `beside`, it fails at :180.
- **Not done:** a focused split pane pairs its transcript's Jump with the lane's own unseen composer, which has the same chat and queue, not with the window composer that stands over it. That is one more case to look at on the Mac (M10).

### 4. Low: in a narrow page, the folded pill overlapped the side chat tab

- **What changed:** in `ds/composer_deck.luau`, the deck takes two new props, `width` and `clear_right`, and keeps its pill width in `pill_w`.
  - While the side tab shows, the folded pill stops 8 pt short of it. `clear_right` is the tab's measured width plus its 16 inset and 8, measured with `on_resize` on the tab button.
  - When stopping short takes room from the Scroll to end pairing, the deck reports itself wider by twice what it gave up, so "Jump to latest" moves left by as much and the two still clear each other.
- **Test:** `beside the side chat's tab the folded pill stops short of it, and Scroll to end still clears it` (new, `composer_deck_1b`). It runs at 520 and 700 wide, with and without Jump.
- **Falsified:**
  - No `clear_right`: fails at :281 (pill on the tab).
  - Pill width reported without the compensation: fails at :287 (pill on Jump).

### 5. Low: a moved plan test could not fail on its claim

- **What changed:** `chat_tasks` `a plan waits folded in the deck's pill…` now asserts that "Step 2" is hidden while folded and not hidden once opened. It used to check `has('~"Step 2"')`.
- **Falsified:** with the visibility check placed before the open, the old `has` still passes at :95 and the new check fails at :96, with "Step 2" … hidden.

### 6. Low: Edit was invisible at rest but still focusable; stale comments

- **What changed:** I took gpui's way. Edit now stands at rest at .72, with Remove, and at 1 under the pointer: the wrapper's opacity is `quiet_when`, where it used to be 0 or 1. The reasons:
  - gpui is the app Reina uses daily, and its queue row keeps Edit visible.
  - A control that is visible is never focused unseen, and Edit stays reachable by keyboard. The other option, hover-only out of the Tab order, would have left the keyboard no way to Edit a row.
  - `quiet_when` governs both again, so the comment at `:604` ("Remove and Edit stand there at all times…") is true again.
  - Reina's mockup draws only "Steer ✕", so the look goes to the Mac list (M11).
- **Comment fixed:** the module header now reads "Edit, one primary action and Remove".
- **Test:** `a row's Edit stands at rest, faint as Remove (gpui's .72), not only under the pointer` (new, `composer_deck_1b`).
- **Falsified:** before the change, it failed at :196 (Edit "hidden" at rest).
- **Out of date in the report above:** the "Edit shows only under the pointer" item under Rows left, and the hover step in M2. The deck no longer differs from gpui there.

### Suite results

- **Touched tests, run by name:** every test in `composer_deck_1b` (11), `chat_tasks`, `side_chat_queue` and `chat_pills` passes.
- **Full `zgx test ui`:** 1428 passed, 9 failed. `compare.sh` finds no new UI reds; the 9 are exactly `cloud/base-ui.reds`. This run was in the shared tree, with U27b's edits present.
- **`cargo test --bin zeron-zgx`:** 627 passed, 8 failed. These are the same 8 as before review:
  - the 6 baseline reds
  - `zeron_v2_is_in_step_with_the_default`, until the Lead blesses
  - `split_tests::a_dragged_sidebar_edge_builds_no_list`, left for U27e
- `a_reload_moves_nothing` passes. `compare.sh` lists `--tests`-only baseline names as "fixed" only because this run was `--bin`.
- **Logs:** `/tmp/claude-0/-home-user-zeron-zgx-port/52b2bb43-ee85-52bc-95e5-a4970009aa49/scratchpad/u27a2/ui.log` and `/tmp/claude-0/-home-user-zeron-zgx-port/52b2bb43-ee85-52bc-95e5-a4970009aa49/scratchpad/u27a2/host.log`.

### Files changed after review

- `ui/ds/composer.luau`
- `ui/ds/composer_deck.luau`
- `ui/ds/composer_dock.luau`
- `ui/screens/chat/dock.luau`
- `ui/screens/chat/composer.luau`
- `ui/screens/chat/lane_tab.luau`
- `ui/screens/chat/pills.luau`: `on_extent` only
- `ui/lanes_fixture.luau`: `side_long`
- Tests:
  - `ui/tests/composer_deck_1b.test.luau`
  - `ui/tests/chat_tasks.test.luau`
  - `ui/tests/side_chat_queue.test.luau`

v2 copies changed:
- `ui/templates/zeron-v2/screens/chat/composer.luau`: pills reach and lift
- `ui/templates/zeron-v2/screens/chat/lane_tab.luau`: the lane pair, reach, lift and room

The Lead runs `ZERON_V2_BLESS=1`.

### Mac proof additions

- **U27a-M8: the pill row rises only where it must, and the conversation makes room.**
  - Dev 60, a mock chat with a background shell and subagents running, then one message queued. Do it at 1200 × 900 and at 760 × 900.
  - At 1200, the row stays on its line and the Working row doesn't move. At 760, the row eases up 36 pt and the conversation's end and Working row step up with it.
  - Judge the step against the row's 180 ms ease: name it if it reads as a jump.
  - Save `shots/u27a-lift-{wide,narrow}-dark.png`.
- **U27a-M9: notice line under the deck pill.**
  - Dev 60, a chat with one queued message, the deck folded. Stop the mock engine to get the offline line.
  - Then restart and make a Steer fail (mock `send_fails` recipe, or cut the engine mid-Steer) to get the failure card.
  - The deck pill and the pill row stand above the line and the card, never on them.
  - Save `shots/u27a-notice-{dark,light}.png`.
- **U27a-M10: side chat and split pairing.**
  - Dev 60, a side chat (⌘;) with a long conversation and one queued message, scrolled up. Jump to latest and the deck pill sit side by side, centred as a pair, as on the chat page.
  - Repeat in a focused split pane, where the window composer stands over the pane's own. Check the pair there too: that pairing is not covered by a test.
  - Save `shots/u27a-lane-pair-dark.png`.
- **U27a-M11: Edit at rest and the side tab clamp.**
  - Dev 60, a window 520 wide with a queued message and a plan, the side chat tab showing. The folded pill ends at least 8 pt left of the tab, and still does with Jump to latest up.
  - Open Queue with the pointer off the rows. Sample Edit's and Remove's ink against gpui's queue row (Zeron Dev 72) at rest: both should be at .72.
  - Tab into a row: the focus ring lands on a visible Edit.
  - Save `shots/u27a-edit-rest-{dark,light}.png`.
