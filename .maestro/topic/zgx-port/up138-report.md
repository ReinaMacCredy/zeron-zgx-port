# up138 report: upstream v0.2.138 merged; their composer, project picker and update stack taken

Branch `up138` in worktree `.maestro/worktree/up138`. The merge commit is `225207d78` (parents: main `5d6c083fa`, upstream `accccc852`). Nothing was merged into main and nothing was pushed in this repo. No Dev was launched: Reina's scope change (2026-11-08) moved the full suites and the Dev 64 shots to the cloud session. The commit message says so.

The lane reports hold the per-hunk detail. This report covers what was decided, what was proven, and what is left.
- `up138-crates-report.md`: root workspace, crates, iOS, Android
- `up138-zgxrs-report.md`: `apps/zgx/src`, the zgx Cargo files
- `up138-ui-report.md`: zgx UI outside the composer, the update stack
- `up138-lanes-report.md`: side chat composer, the v2 composer
- `up138-notes.md`: working notes and the Lead's rulings

## zgx fork

- Upstream moved zgx to `zeronsh/zgx ce91055f`. Our `zeron-fork` took it as a merge, not a rebase: BRIEF-COMMON says never move the branch base, while the older memory note says rebase.
- The merge was clean: `0f65313a3ba935aba1ae249a54316ccbde3196e4`. The library tests (`cargo test -p zgx`, 7 env vars unset) passed in every suite, about 1,400 tests.
- I pushed it to `ReinaMacCredy/zgx zeron-fork` as a fast-forward, the authorized push.
- `apps/zgx/Cargo.toml` and `Cargo.lock` now pin it. `~/Code/zgx` is fast-forwarded to it.
- The zgx CLI in the scratchpad was rebuilt at that rev.
- Left behind: the fork worktree `~/Code/zgx/.maestro/worktree/up138` (branch `up138-merge`, already pushed).

## Composer: what was kept, what was dropped

Reina chose option A: upstream's composer box and footer exactly as upstream has them. That means the pill with + on the left and mic and Send on the right, the access chip whose panel ends with Plan mode's switch, the where chip (device › project › branch) with its Work in panel, branch search and the ASCII empty state, and the model chip with the context ring and upstream's card (percent, bar, numbers).

`ds/composer.luau` is upstream's file with the "kept" rows below added back. `ds/composer_mentions.luau` and `screens/chat/completions.luau` are upstream's.

| Our behaviour | Verdict |
|---|---|
| U18 model picker and effort slider (Reina locked) | **Kept**, on their model chip. Its keys go back to the draft when it closes. It keeps committed/take/looking/retry/close and the context tokens. |
| Predictions (ghost at the caret, Tab takes it, the whole prediction as placeholder) | **Kept** (upstream lacks it; wired to Settings > Predictions). The pill no longer opens out for a long prediction over an empty draft: the placeholder truncates. |
| Usage limit card over the draft (Switch model, Wait for reset) | **Kept** (upstream lacks it; wired to limit auto-resume). |
| Pasted text chip opens its viewer, words put back at the caret | **Kept**. |
| ⌘↩ inverts the follow-up setting while running (send_with = enter) | **Kept**. |
| `composer_surface` hook (type to focus, frame) | **Kept**, needed by the type-to-focus habit. |
| `.composer-footer-status` slot (the GitHub plugin's PR badge) | **Kept** as an empty slot. It shows only when a plugin places something. |
| Notice line above the composer (failure card, spinner, action) | **Kept** while the deck is off. Upstream shows notices as the deck's first alert. |
| Side chat tab on the composer's top edge | **Kept**: it sits outside the box, like the pill row. Reina may drop it. |
| Caption under the trays (agent can't be steered) | **Kept** with our trays. |
| Compaction chip and resume offer above the composer | **Kept**. |
| Queue and todo trays behind the pill (headless queue rows, Steer all, row pictures) | **Kept**: `ds/composer_dock.luau` is ours again, used while the deck is off. |
| Plan chip beside +, Start plan morph, Shift+Tab flip, plan glow on the pill | **Dropped**: theirs covers it through the access panel's Plan switch. |
| Access offered per agent, the "only full access" note, plan availability and plan-asks words | **Dropped**: theirs lacks it. Their panel always offers all three modes and Plan. |
| Resume button for a stopped turn | **Dropped**: theirs lacks it. |
| Send dimmed with its reason (out of credits) | **Dropped**: theirs lacks it. |
| Session stats chip (cost, tokens, cache TTL) | **Dropped**: theirs lacks it. `ds/session_stats.luau` and the host's `chat.stats` stay. |
| Footer terminal toggle | **Dropped**: theirs lacks it. The panel's own toggle and `cmd` shortcut stay. |
| Profile chip half on the model chip (profile picker card) | **Dropped**: theirs lacks it. The profiles binding and `req.profile` on send stay. Reds: below. |
| Compaction in the ring (dot, Compact context in its card) | **Dropped**: theirs covers the ring. |
| Our session branch popover (worktrees, ahead/merged) and project chip | **Dropped**: theirs covers it (place line, Work in, branch search). |
| Our mention menus (full width above the pill, debounced search, prefetch, failure words, tasks and threads in `@`) and our `completions.luau` | **Dropped**: theirs covers `@`, `/` and `$`. **Theirs lacks threads and tasks in `@`.** Reds: below. |
| Review chip and its findings over the pill (U25) | **Removed** (Lead, option A). See below. |

### Review chip
- Removed: `review` and `review_findings` props, their caller in `screens/chat/composer.luau`, and `tests/review_chip.test.luau` (4 tests, all about the chip).
- Kept for the plugin: `screens/chat/review.luau` (its `Chip`/`Findings` components, `M.open`, the stage-findings path), `src/chat/review.rs` and its host actions, the engine side, and the review stub in `chat_fixture.luau`.

## Pill row versus deck (1B: the pill row stays)

- Upstream's deck is merged as `ds/composer_deck.luau`, and its `M.on` state (`composer_deck`) is false.
- While it is off, the composer shows the U17 pill row, the waiting card, our trays and our notice line. It ignores `alerts`, `aside`, `on_pill_width` and `on_open_task`.
- Callers pass `tasks = if Deck.on:peek() then <with subagents> else asks.tasks`.
- `running_tray_fixture.luau` drives the deck module directly, so `composer_deck.test` and `running_tray.test` keep testing it.

What the deck does that the pill row does not:
- alert tabs, with counts that roll
- one header with tabs for Queue, Running, Subagents and Plan
- a folded pill that moves aside for "Scroll to end"
- subagent rows that open the subagent in the panel, with done rows folded behind "N finished"

## Project picker

| Item | Now |
|---|---|
| `screens/shell/add_project.luau` | Upstream's New project palette. Our U13 centred card is gone. |
| `screens/chat/session_place.luau` | Deleted. An existing chat's place is upstream's `branch_fixed`. |
| `apps/zgx/tests/project_drop.rs` (U13 Finder drop) | Deleted. |
| `tests/new_project*.test.luau`, `tests/composer_place.test.luau`, `composer_place_fixture.luau` | Upstream's. The fixture keeps our popup tint token (U15b). |
| Locales | U13's 51 `shell.add_project.*` keys and the 17 `chat.composer.footer.*` keys of session_place are pruned. |

What each caller opens now:
- New chat composer, and a side chat's "New project": `add.open()`
- ⌘⇧N in the shell and its v2 copy: `add.open()`, or closes the palette if it is open (as upstream)
- ⌘K's New project page: `add.page()`
- Sidebar "New project": `add.open()`
- Home's empty state: `add.open()`

All of these open upstream's palette. `src/projects.rs`'s U13 host additions (mkdir, git init, hidden folders) stay unused.

## Update stack

- Upstream's `screens/shell/updates.luau` is mounted in our top bar's actions row (A2 chrome unchanged), right before the panel toggle.
- It reads `ui.shared("updates")` (`src/updates.rs`) and `about`.
- Check for Updates… keeps our gpui-style prompt (Lead ruling). `src/shortcut_tests.rs` now expects that prompt, with the page left where it was.
- Overlaps, all kept working:
  - Settings > Providers' per-agent Update button
  - the "Agent updates" notification setting
  - `screens/engine/update.luau`
- Detail is in `up138-ui-report.md`.

## Fixes after the lane reports (mine)

- `lanes.take_keys` was defined twice: our function hook and upstream's state. Ours is now `typing_takes` (`lanes.luau`, `typing.luau`, `panel/init.luau` and its v2 copy).
  - Proof: `zgx test ui "side chat"` went from every side chat composer crashing at lane_tab:765 (lanes report) to 62 passed, 4 failed.
- `context_usage.Card` was missing: upstream's `Card` (HoverCard frame, percent, bar) is added back beside our `Body`, and `tests/hover_cards.rs` lists it as framed (as upstream).
  - Proof: `composer place` went from 9 mount failures to 9/9 passing, and `cargo test --test hover_cards` passes 2/2.
- `on_send` returning `false` keeps the draft again, as our callers need for blocked project, files too large and the lane_tab early returns. Proven by reading the code only: no test covers it.
- Unused `Appshots`/`Carried` requires were removed from the composer and its v2 copy.

## Test cleanup (Lead rulings)

- `tests/sidebar_activity.test.luau` deleted: Activity is off and offered nowhere.
- Deck clicks adapted to our trays, where queue rows are always open:
  - `side_chat_queue.test.luau` (4)
  - `chat_actions.test.luau` (1)
  - `queue_attachments.test.luau` (2: the failed steer now reads our words, "Couldn't send that message", and the row stays)
  - `lanes_in_place.test.luau` "a message that didn't go" (it waits for the notice line)
- `chat_tasks.test.luau`: upstream's "subagents run in the Running tray" deleted. That is deck-only, and the deck will carry only Queue and Plan (1B). Our pill row's agents are covered by `chat_pills.test.luau`.
- `solid_text.test.luau` (2): our Appearance has a Glass select, not a "Frosted glass" switch, so the tests set `surface` to opaque or frosted. Both pass.
- Locales: 85 dead keys pruned from both locales.
  - Of the 25 the UI lane restored, the 17 still unreferenced are pruned. The other 8 are referenced again by upstream's Work in, add_project and deck, so they stay.
  - Plus the U13 and session_place keys above.
  - `ds/locale_en.luau` regenerated. The `"spend"` reformat was undone.

## Tests run (targeted only; mock only, 7 ZERON_* vars unset)

| Check | Result |
|---|---|
| `zgx test ui "side chat"` | 62 passed, 4 failed |
| `zgx test ui "lane"` | 15 passed, 1 failed |
| `zgx test ui "composer"` | 72 passed, 1 failed |
| `zgx test ui "typ"` | 38 passed, 4 failed |
| `zgx test ui "queue"` | 23 passed, 0 failed |
| `zgx test ui "composer place"` | 9 passed, 0 failed |
| `zgx test ui "muted text"` | 2 passed, 0 failed |
| `cargo test --test hover_cards` | 2 passed |
| `cargo test --bin zeron-zgx -- check_for_updates_and_settings shortcut_tests::command_w focus_tests::escape` | 5 passed |
| Lanes' own (root build, `zeron-ui --lib` 2799/0, crate suites, `zeron-zgx` sessions/chat units) | see their reports |

Reds seen in passing. None was compared against main; main's full-suite baseline is 1396 passed / 4 failed (UI lane run).

- **Dropped by option A** (a test of a dropped piece; Reina decides):
  - `lanes_in_place` "a side chat's profile chip changes that chat"
  - `profiles.test` "applying a profile … Profiles tab" and "the edit page saves …" (`#picker-model-profile`)
  - `mentions.test` "a burst of typing searches once…" and "an empty `@` says so…" (our mentions, `#field`)
  - `chat_thread_mentions` "@ threads: searched as typed" (threads in `@`: upstream's completions lack them)
- **Upstream's composer against our tests:**
  - `lanes_in_place` "a new side chat's footer is the chat page's" line 308 (`by > ay`: our test expects the place chip under the pill; upstream's footer is one row)
  - `side_chat_parity` "⌘/ in a side chat opens its own model picker" (expects upstream's picker's Search box; ours opens our U18 picker)
- **Dropped upstream path:** `side_chat_parity` "a passage mentioned in a side chat's draft" (`chat_lane_quotes_*`: upstream's quote-into-draft, kept as our annotations)
- **Panel tab mark:** `lanes_in_place` "a lane's tab wears the Working dot" (side chat dot: `panel/init.luau` shows upstream's `Lanes.state` mark)
- **Crates (crates report):** `zeron-client refresh_is_single_flight_and_reported` (flaky), 3 `zeron-engine` tests under load, `agent_context_budget` (stale numbers). Not yet checked on main `5d6c083fa`.

## Not run

- Full `zgx test ui` and full `cargo test --no-fail-fast --tests` in `apps/zgx`.
- `ZERON_V2_BLESS=1 … zeron_v2_is_in_step`: not blessed. `templates/zeron-v2/.base.json` is upstream's, so the v2 step test will be red until it is blessed.
- Dev 64: no shots of the composer, footer crumbs, Work in menu, update stack or either theme, and no frames numbers.
- iOS and Android builds (crates report: `zeron_core.swift` regenerated, not built).

## Left for the cloud session

1. Full zgx UI and Rust suites. Compare against main's 1396/4 and settle the reds above: delete or adapt the option-A ones per Reina, and fix the panel tab dot and the `by > ay` footer test.
2. Bless v2 last.
3. Dev 64 proofs: composer and footer crumbs, Work in menu, the update button, a side chat open, the Organize Inbox sidebar, the Inbox page, both themes, 10 s idle frames.
4. Check the crates reds on main `5d6c083fa`.
5. Reina's decisions from the kept/dropped list, and the side chat tab.
6. Folders to remove when convenient:
   - `~/Code/zgx/.maestro/worktree/up138`
   - scratchpad `up138/`, `up138ui/`, `ui3/`, `lanes/`, `up138-crates/`
   - this worktree after the merge to main
