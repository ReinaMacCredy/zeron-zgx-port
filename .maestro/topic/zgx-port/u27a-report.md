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
