# U27a review: deck 1B (Queue and Plan only) beside the U17 pill row

Reviewed commit `e5f5b1c` against `2d2636d`, to `u27a-brief.md`, `BRIEF-COMMON.md`, `CLOUD-RULES.md`, `DECISIONS.md` (2026-11-08: the Deck versus U17 pill row item and the after-merge item) and `mock/after-merge.html` section 1. I formed the findings from the code first and read `u27a-report.md` only afterwards, to check its claims.

## How the findings were proven

Each probe was a scratch Luau test run against a clean export of `e5f5b1c`'s `apps/zgx/ui`, made with `git archive` into the scratchpad. That kept the probes away from the shared working tree, where another thread (the Review plugin) has uncommitted edits. All the scratch tests and the export are deleted. The runner was `/opt/zgxcli/bin/zgx test ui`, with the seven variables unset, in a Linux layout under the test harness. Coordinates below are in points from `app:tree` at 900 × 700 unless stated.

## Findings

### 1. Medium: the lifted pill row covers the transcript's Working row whenever something is queued

- **Where:** `apps/zgx/ui/ds/composer.luau:2680`. Also `apps/zgx/ui/screens/chat/dock.luau:45` (`room.foot`), which the lift does not reach.
- **Scenario:** a turn runs and a background shell runs, so the pill row holds "1 Running". The person queues a message.
  - The pill row rises by 36, from y -34 to y -70 above the composer.
  - The transcript's foot is still the composer's measured height less 32, so nothing in the transcript moves out of the way.
  - Result: the shells pill is drawn over the Working row ("Sketching…" / "Marinating…").
- **Numbers:**

  | State | Shells pill | Working row |
  |---|---|---|
  | Before queueing | x 126..253, y 577..605 | x 132..204, y 559..576 (clear) |
  | After queueing | x 126..253, y 541..569 | x 132..204, y 559..576 (overlap) |

  The folded deck pill sat at x 396..504, so on the row's old line it never touched the shells pill.
  - The report's own shot `shots/u27a-linux-folded.png` shows the same geometry: "Marinating… 10s" at y≈681, just above the deck pill. A raised row would sit on it.
  - Queueing during a turn is the main way the deck appears at all, and the Working row is where U27's tok/s will live.
- **Why it happens:** the lift is unconditional. The pill row is left-aligned and the deck pill is centred, so they collide only when the row's content reaches the middle. In the common case (one or two pills) the lift buys nothing and costs the Working row.
- **Verified:** scratch test (queue_one after task_running on `chat_fixture`); boxes printed above.
- **Fix:**
  - Lift only when the row's content would actually reach the deck pill. The row's content width is measurable with `on_resize`; the pill's left edge comes from `pill_w` and the composer width.
  - Whenever the row is lifted, add the lift to the transcript's foot. For example, publish the extra height beside `shared.dock_h`, and have `Dock.room` add it, so the Working row and the last line stay clear.
  - Extend `the composer holds still… the pill row stands clear above it` to also assert that the row stays clear of the Working row.

### 2. Medium: the folded deck pill covers the notice line, including the failed-send card the brief keeps

- **Where:**
  - `apps/zgx/ui/ds/composer.luau:2806`: the folded pill is absolute at `top = -(PILL_H + PILL_GAP)` of `body`.
  - `apps/zgx/ui/ds/composer.luau:2817`: the notice line sits in flow directly above `body`.
- **Scenario:** a queued message's Steer fails, and the deck is folded (the default, or folded after the failure). The notice shows "Couldn't send that message: …".
  - The failure card spans x 124..784, y 555..605, and its message text is at y 592..608.
  - The deck pill, at x 396..504, y 575..605, is drawn on top of that text.
  - The same happens with the offline status line: text at x 136..518, y 591..608, under the pill at x 396..504.
  - The two pills belong to the same event: the failed row keeps its place in the queue, so the deck pill is up exactly while the failure card shows.
- **Why this is new:** before U27a the deck was off, and the trays sat behind the pill inside the layout, so nothing floated over the notice. In upstream's deck the notice was the deck's first alert. 1B keeps our notice line and the floating pill, and nothing reconciles them.
- **Older overlap (not new):** the U17 pill row at -34 already overlaps the notice card's lower part (the row at y 577..605 against the card at 555..605). The lift moves it to 541..569, still over the card. Worth a line to Reina, but not this unit's regression.
- **Verified:** two scratch tests, both on `chat_fixture`:
  - queue_one, open Queue, steer_fails, Steer, fold
  - queue_one, then connection_offline
- **Fix:** place the folded pill (and the pill row) above everything the outer column stacks over `body`:
  - the notice line
  - the compaction chip and resume card

  To do that, anchor them to the outer column's top, or add the measured height of those lines to their `top` / `y`. A test should assert that the pill box and the notice text box do not intersect.

### 3. Medium: in a side chat, "Jump to latest" and the folded deck pill sit on exactly the same spot

- **Where:**
  - `apps/zgx/ui/screens/chat/lane_tab.luau:1129` (the composer call) and its transcript at `:1436`.
  - The same two places in `apps/zgx/ui/templates/zeron-v2/screens/chat/lane_tab.luau`: `:952` and `:1166`.
- **What is missing:** the chat page pairs the two pills. `screens/chat/composer.luau:1099` passes `aside` and `on_pill_width`, and `session.luau:293` passes `beside` and `on_jump_width`. The lane composer and the lane transcript pass none of these.
- **Scenario:** a side chat runs with one queued message, and the reader scrolls up.
  - Jump to latest: x 835..984, y 774..804.
  - Deck pill: x 856..964, y 774..804.
  - The deck pill hides the middle of the Jump pill and takes its clicks there.
- **Why this is new:** before U27a the lane composer had no floating pill (the deck was off), so this did not arise.
- **Verified:** scratch test on `lanes_fixture`. I added a scratch-only fixture command that put 60 messages in tab1's view, then: open the side chat, side_running, side_queue_one, scroll the side chat's `#transcript` up by 900.
  - The chat page with the same steps pairs correctly: Jump at x 327..457, deck pill at x 465..573.
- **Fix:** give each lane its own pair of widths, the way `shared.jump_width` and `shared.pill_width` work for the page (for example `ui.state` keyed by slot). Wire `aside` / `on_pill_width` on the lane composer and `beside` / `on_jump_width` on the lane transcript, in both copies of `lane_tab`.

### 4. Low: in a narrow chat page, the folded deck pill overlaps the side-chat tab

- **Where:**
  - `apps/zgx/ui/ds/composer.luau:2806`: the pill is centred with no regard for the side tab.
  - `apps/zgx/ui/ds/composer.luau:2614`: the side tab, at `pr = 16`.
- **Scenario:** a 520-wide window, a running chat, a queue and a plan, so the pill reads "≡ 1 queued · Plan 0/2".
  - Pill: x 164..356, y 575..605.
  - Side chat tab: x 333..472, y 587..629.
  - Overlap: 23 × 18 pt, with the pill drawn on top of the tab.
  - At 600 wide they are clear (pill ending at 396, tab starting at 413). When "Scroll to end" also shows and pushes the pill right by half its width plus 4, the overlap comes back at wider sizes.
- **Note:** the pill row already keeps `pr = 112` clear of this tab, but the deck pill does not. Upstream hid the side tab while its deck was on, so it never met this case.
- **Verified:** scratch test at widths 900, 700, 600 and 520.
- **Fix:** while the side tab shows, centre the pill in the width that is left of the tab (or clamp its right edge to the tab's left edge less a gap), as the pair logic already does for `aside`.

### 5. Low: one moved plan test cannot fail on the thing it states

- **Where:** `apps/zgx/ui/tests/chat_tasks.test.luau:95`, in `a plan waits folded in the deck's pill, its count there, and opens to its steps`: `expect(app:has('~"Step 2"')).to_be(true)`.
- **Why it cannot fail:** with only a plan present, the deck's body for the Plan tab is built while folded, just hidden, and `app:has` matches hidden nodes. A scratch test on `queue_fixture` with the plan folded printed `has Step 2: true` and `has Fold Plan: false`.
  - The line before it (`role:tab "Fold Plan"`) does prove the open, so the test as a whole still means something.
  - The "opens to its steps" half proves nothing by itself.
- **Not affected:** the similar `~"Step 4"` check in `composer_deck_1b` is sound. `ui.switch` builds lazily, and a scratch test showed `Step 4` absent until Plan is chosen.
- **Not affected either:** the "Open Queue" clicks added to the moved queue tests are real proofs. `app:click` refuses a hidden target ("doesn't show… open what holds it first").
- **Fix:** assert visibility, for example `expect(app:tree('~"Step 2"')).never.to_contain("hidden")`, or click something in the step.

### 6. Low: Edit is invisible at rest but still focusable and clickable

- **Where:** `apps/zgx/ui/ds/composer_dock.luau:687-703`. Edit's wrapper is at opacity 0 unless the row is hovered.
- **Scenario:** with the keyboard, Tab moves into a queue row. The focus lands on an invisible Edit button: its focus ring is inside the opacity-0 row. Clicking the empty space before Steer also edits the row.
  - Upstream's deck row had the same hover-only Edit, so this is inherited, not invented.
  - It is now the only Edit in the app, so the habit "actions show on hover" holds for the pointer and fails for the keys.
- **Smaller points in the same file:**
  - The comment at `:603` ("Remove and Edit stand there at all times…") and the module header ("at its end Remove, Edit and one primary action") no longer describe the row.
  - `quiet_when` (0.72) now governs Remove only.
- **Verified:** by reading `side()` and the row's `on_hover`. No test covers keyboard focus here.
- **Fix:** show Edit while the row or any of its buttons has focus, as well as on hover. Also correct the two comments.

## Checked and found sound

- **Gate:** running tasks and subagents never reach the deck. Neither composer, nor either v2 copy, passes `tasks`, and `ds/composer` does not forward them. I re-ran the report's falsification 1 in the clean copy:
  - I added `tasks` back in `ds/composer`'s `deck.parts` call and in `screens/chat/composer`.
  - `its tabs are Queue and Plan alone…` failed at :65, with "Open Queue 2" and "Open Plan" as separate buttons.
  - I restored both files and it passed.
- **Pill row lift test:** falsification 2 reproduced. With the `y` left at -34, the test fails at :151, and it passes again once restored.
- **An old persisted tab:** a `chat_tray` of "tasks" or "alerts" from an earlier build does not crash. The deck's "one gone while open" effect closes it, because `has()` falls back to `props.tasks ~= nil`, which is false.
- **Queue rows:** the deck's rows are `composer_dock.queue_row`. All of these are kept, by construction:
  - headless rows, Steer all with its skip of rows with files (`M.steerable`), and its need for two or more rows
  - pictures with `queue_pictures`
  - locked, review, saving and removing rows
  - the ⌘↵ hint
  - reorder with drag and with `item_label`
- **Props:** the composer passes the deck the same queue props the old trays got, including `on_queue_steer_all`, `composer_empty` and `pictures`.
- **Idle frames:** nothing ticks at rest. The only `ui.every` in the deck is inside the running tabs, which are not built in the app. The `ui.after` calls end, and the pill row's `y` and the pill's `x` are a tween or spring of constants once settled. This was read, not measured: I did not run a Dev, because another thread is active in the tree.
- **Other parts that read correctly:**
  - The settle-once plan fold matches the old tray's (`todo_panel.rs` `observe`).
  - Locale keys are present in en, zh-Hans and `locale_en.luau`, with no duplicate JSON keys.
  - v2 copies: `screens/chat/composer.luau` and `lane_tab.luau` got the same gate change. No v2 copy exists of `ds/composer*`.

## Report claims checked

| Claim | Result |
|---|---|
| Full `zgx test ui` has only the 9 baseline reds | **True.** My full run: 1418 passed, 9 failed, the 9 exactly `cloud/base-ui.reds`. This run was in the shared tree, with the other thread's Review-plugin edits present. |
| Falsifications 1 (the gate) and 2 (the pill row lift) | **True.** Re-run as described above. |
| `chat_queue` (27 tests) runs unchanged, on the deck | **True.** The file is untouched, it has 27 tests, and `queue_fixture.luau` mounts `composer_deck.Dock`. |
| There is no Retry button on a queued row, in the old trays or in upstream's deck; the row's Steer is the retry | **True.** |
| Upstream's deck refolded a settled plan on every change | **True.** Base `composer_deck.luau:1379`. |
| `lanes_in_place.test.luau` has no queue test | **True.** |
| `lanes.tasks` and `lanes.open_task` are now unused | **True.** Only the gallery's `composer_data` has its own `M.tasks`. |
| `composer_deck_1b` has 7 tests, all passing | **True.** |
| Notice as an alert removed; the notice line stands | **True.** That line is also where finding 2 collides. |

Not checked by me:
- the Rust `a_reload_moves_nothing` fix (no host build here, while another thread edits `apps/zgx/src`)
- the Linux Dev idle-frame numbers
- falsifications 3 and 4

## Housekeeping

- My one in-repo scratch test (`apps/zgx/ui/tests/zz_review_scratch.test.luau`) was deleted within this session. All other probes ran in the scratchpad export, which is deleted too.
- No repo file other than this review was written.
- `git status` shows another thread's uncommitted edits, which I did not touch:
  - modified: `src/chat.rs`, `src/chat/review.rs`, `ui/chat_fixture.luau`, `ui/ds/transcript.luau`, the two locale files, `ui/screens/chat/review.luau`, `row_props.luau` and `title_bar.luau`
  - new: `ui/review_plugin_fixture.luau`, `ui/tests/review_plugin.test.luau` and `plugins-builtin/review/`
