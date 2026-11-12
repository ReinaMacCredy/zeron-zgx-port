# U27b review: Review as a built-in plugin (commit 64c1d02)

Independent correctness review of `git diff 64c1d02^ 64c1d02`, read against `u27b-brief.md`, `BRIEF-COMMON.md`, `CLOUD-RULES.md`, DECISIONS "2026-11-08", `mock/after-merge.html` section 2 and the two memory notes. I formed the findings from the code first and read `u27b-report.md` only afterwards, to check its claims.

**How it was verified:**
- Code read: host `src/chat/review.rs` and the `chat.rs` hooks; Luau `screens/chat/review.luau`, `title_bar.luau`, `ds/transcript.luau`, `row_props.luau`; proto `crates/proto/src/review.rs`; engine `rpc.rs start_review` and `registry.rs offered`; gpui `composer/review_chip.rs`.
- Luau: the commit's Review tests (`zgx test ui "Review"`), run in a `git archive 64c1d02` copy in the scratchpad: 10 passed, 0 failed.
- A proto probe: a scratch crate depending on `crates/proto`, built with `CARGO_TARGET_DIR=/opt/engmini/target CARGO_INCREMENTAL=0 -j2`.
- I did not rebuild the zgx host: 12 GB free, and a second host build was out of reach.

Scratch copies were deleted. No repo file was edited except this one. Mock only, no Dev launched.

## Findings

### 1. HIGH: a mock chat's Review can start a real reviewer, and no code prevents it
**Where:** `apps/zgx/src/chat/review.rs:210-242` (`start`, `start_choice`), with the engine's `rpc.rs start_review` (`p.reviewer.unwrap_or(settings.reviewer)`, then `resolve_reviewer`) and `registry.rs:1219 offered`.

**Failure scenario:**
1. A Mac mock Dev (`zeron app launch --zgx --mock`, so `ZERON_HARNESS=mock` and `ZERON_ZGX_MOCK=1`) has its own fresh data dir, so Settings → Code review is at its default, Auto.
2. Reina's Claude Code is installed and enabled, so `offered()` returns [Claude Code, Codex, Mock].
3. In a mock chat with an uncommitted change, Reina presses the header's Review.
4. The host sends `reviewer: None`. The engine takes Settings' Auto, and `other_family(Some(Mock), offered)` picks Claude Code.
5. A real Claude Code reviewer runs on Reina's quota.

The unit's own report saw this on the cloud engine ("Auto would pick it for a mock chat's reviewer"). Its only guard is a manual step: "First set Settings → Code review to Mock" in U27b-M1 step 1. U27b-M2, M5 and M6 say "Same Dev", so they depend on that step not being skipped.

The brief also names a "`ZERON_ZGX_MOCK=1` review stub in `src/chat/review.rs`". There is none: `ZERON_ZGX_MOCK` is read there only to list the mock agent in Settings' picker (`reviewer_options`).

**To be fair:** this risk predates U27b. U25 sent `Some(Auto)` explicitly, which always resolved to a real agent. U27b's `start_choice` change at least lets Settings → Mock be honoured.

**How verified:** code path read end to end (zgx host → engine RPC → `resolve_reviewer` → `other_family` → `offered`). It agrees with the report's own cloud observation.

**Suggested fix:** in `start`, when the chat has no pick of its own and either `ZERON_ZGX_MOCK=1` or the owner chat's harness is `Mock`, send `Some(ReviewerChoice::Harness { harness: Mock, .. })`. Add a Rust test that `start_choice` (given the owner's harness, or the flag) gives Mock for a mock chat. Better still, the engine would resolve Auto to Mock for a mock owner (`crates/engine`, outside this unit's scope: name it and leave a row). Until one of these lands, put "set Code review to Mock" at the top of every U27b Mac step, not only M1.

### 2. MEDIUM: pressing Review again removes the old block at once, not when the new run ends
**Where:** `review.rs:213-216` (`r.begin(...)` swaps in a new `Starting` run, and the old one is kept only as `previous` for a failed start); `review.rs:341-342` (`block_of` gives no block while the run is Starting, Running or Reading); `publish` (`:324-337`) then republishes the transcript without the row.

**Failure scenario:**
1. A review landed: 3 findings, F1 Fixed, F2 Open with Fix.
2. Reina presses Review again (the button stays pressable after findings land).
3. The block disappears from the transcript at the press, along with its outcomes and Fix buttons.
4. For a real reviewer that is minutes. The rows above and below close up, so the transcript moves.
5. The old block comes back only if StartReview fails and `apply_start` restores `previous`. Even then, only when the old run had findings (`begin` keeps `previous` only for `Done` with findings).

**Report claims this contradicts:**
- "A new run replaces the old block when it ends."
- Defaults item 2: "Its block replaces the old one when it ends."

**How verified:**
- Code read.
- The commit's own assertion `block_of(...)` is none for a Starting run (`review.rs` test "starting: no block yet").
- Proto probe: after `begin`, the run is `Starting` and `previous` is held aside only as the failed-start fallback.

**Suggested fix:** keep showing the last finished run's block while a new run is busy. One way: keep the last finished `ReviewRun` beside `r.run`, used by `block_of` and `state_of`'s `findings` and `block` until the new run finishes. Otherwise, correct the report and the "Defaults Reina should see" list so Reina accepts the behaviour that really ships.

### 3. MEDIUM: after a turn, open findings can turn into "Open" with no Fix and no word why
**Where:**
- `review.rs:365-382` (`sessions_changed`, new: reloads the stats on each turn start and end);
- proto `ChatReview::apply_stats` → `refresh`, which marks a finding `Outdated` when its line is gone from the new diff;
- `ReviewRun::fixable`, which excludes `Outdated`;
- `review.rs:439-443` (`state_of` publishes `outcome = "open"`, `fixable = false`, and nothing about placement);
- `review.luau:178-183, 197-199, 268-290` (no Fix; the words read "Open").

**Failure scenario:**
1. A review lands with F2 Open and fixable.
2. The agent's next turn commits its work (or rewrites those lines). The turn ends.
3. `sessions_changed` reloads the uncommitted diff, which is now empty, and `refresh` marks F2 `Outdated`.
4. F2's Fix button and "Fix all open" vanish. The row still reads "Open", with nothing saying it is outdated.
5. gpui says "outdated" in the finding's meta, and its chip reads "Review again" with "Some findings are outdated".

Before U27b the stats were reloaded only on a chat switch, so this was rare. The new turn refresh makes it routine.

**How verified:** proto probe, with the same calls the host makes:
- after the read: `fixable=1 state=Open placement=Fresh`;
- after `apply_stats(Uncommitted, Ok(empty diff))`: `fixable=0 state=Open placement=Outdated look=Some(Again(0, 0))`.

**Suggested fix:** publish `outdated` per finding (`f.placement == Placement::Outdated`) and the run's `outdated()` count. In the block, show "Outdated" (or "Open · outdated") in the outcome slot and the count in the head, as gpui's meta and the `Again` tip do. Add both locales. Extend the `a_finished_review_reads…` Rust test with an `apply_stats` that empties the diff.

### 4. LOW: tests that cannot fail for the behaviour they name
- **The "nothing to review hides the button" rule has no failing test on the host side.**
  - The only Rust assertion on `reviewable` is `== true` for a Done run (`review.rs:559`).
  - The Luau test 1 hides the button through the fixture's `reviewable = false` (`chat_fixture.luau` `review_state("none")`), not through the host's rule.
  - So mutating `review.rs:463` to `let reviewable = true;` leaves every test green (by reading; not run, because of the host build).
  - Fix: in the existing Rust test, assert `reviewable == false` for a `ChatReview` with `scope` set and stats `Ok((0, 0))` (Look::Empty), and `true` while busy.
- **Luau test 2's placement check is decided by the fixture.** The check is "Under the reply it was asked after" (`review_plugin.test.luau:83-86`). The `review_lands` fixture command appends the row to the end of `TRANSCRIPTS.s2` itself (`chat_fixture.luau:1753`), so the assertion tests the fixture, not `review::place`. Placement is really covered by the Rust `place_at` test, so this only overstates the Luau test.
- **Luau test 5's "reload keeps the block" remounts the session against the same fixture `TRANSCRIPTS` and shared state** (`:126`). The host path that has to survive a reload (re-insertion in `publish_messages`, `PLACED`) is never exercised there. Name it as a Luau-side remount check in the report.

### 5. LOW: no host-side guard against a second start
**Where:** `review.rs:210-217`. `start` never checks `r.run.busy()`; the only guard is Luau's `disabled = busy` / `not busy()` (`review.luau:151, 160-165`).

**Failure scenario:**
1. `ui.call` of an async action is spawned onto the window's tasks and polled later (zgx-script `settle_failing` → `timers.spawn`).
2. So two presses handled in the same event batch both reach `start` before the first publish marks the run busy.
3. Each call runs `begin` and StartReview, and two reviewer children are started.
4. On a real agent, that is two runs. `adopt` later follows the newer one; the other runs to the end unseen.

The Luau test's "takes no second press" passes because the fixture stub sets busy synchronously.

**How verified:** code read only, not reproduced.

**Suggested fix:** in `start`, return early (`Ok(Value::Nil)`) when `with(&chat, |r| r.run.as_ref().is_some_and(|run| run.busy()))`, before `begin`.

### 6. LOW: after an app restart, only the header's chat gets its block back
**Where:** `review.watch` is called only from `Review.Button`'s effect (`review.luau:80-86`), and the button reviews `route.session` alone (`title_bar.luau:81-97`).

**Failure scenario:**
1. After a restart, a chat in another pane of a split, or any chat not yet focused in the header, is never watched.
2. `REVIEWS` has no entry for it, so `chats_changed` never adopts its reviewer child, and `place` adds no row.
3. Its findings block is missing until that chat is focused. The plugin-off case is the report's own Defaults item 5.

**A related race, inherited from U25:**
- If `watch` runs before the first `WatchChats` list arrives, `chats_now()` is empty.
- `r.scope.get_or_insert(default_for(false))` then fixes the scope at Uncommitted, even for a worktree chat (which should get Branch).
- `load_stats` returns early, and the button stays hidden until the next turn moves.
- Not reproduced.

**How verified:** code read.

**Suggested fix:**
- Watch from the transcript's review path as well: call `review.watch` from `Block`'s mount, or have the host adopt reviewer children for every chat a View opens (`publish_messages` already knows `open.id`).
- Seed the scope only once the owner chat is known.

### 7. LOW: the head can read "N findings · Auto"
**Where:** `review.rs:215` records `run.choice = r.effective_reviewer(None)`, which is `Auto` whenever the chat has no pick (always, now that the chip is gone). `reviewer_name` (`:384-394`) falls back to that choice's label when the reviewer child or its `config` is not found.

**Failure scenario:** the reviewer child chat is not in the list (deleted or archived) or has no config, and the head says "· Auto" instead of who reviewed.

**How verified:** code read.

**Suggested fix:** fall back to nothing, or to the engine's resolved reviewer if StartReview returns it.

### 8. LOW: the first turn change after `watch` can be missed
**Where:** `review.rs:373-377`. `TURNS` is not seeded in `watch`, so the first sessions event for a chat only records its turn and loads nothing.

**Failure scenario:** a chat is opened mid-turn, and the next sessions event is that turn ending. The counts are not reloaded, so the button can stay hidden or out of date until the following turn.

**How likely:** sessions events come for any change in any chat, so `TURNS` is usually seeded before the turn ends.

**How verified:** code read, not reproduced.

**Suggested fix:** seed `TURNS` for the chat in `watch`.

### Checked and found sound
- **The block's chat:** `place` uses `open.id` per View, so a row never lands in another chat's transcript.
- **No duplicates:** the list is rebuilt on each `publish_messages`, which is the only writer of `self.messages`.
- **No publish loop:** `PLACED` republishes only when the row's id or time changes, and `publish_messages` does not call back into review.
- **No RefCell re-entrancy:** `REVIEWS` borrows are released before `publish_messages` runs.
- **No load on session events:** `sessions_changed` is cheap per event and loads stats only on a turn's status or start change, for shown chats only.
- **Time units agree:** the block's time and the rows' `created`/`started` are all seconds.
- **Fix and Fix all open stage only open, unhanded, current findings:** proto `take_fixable`, and a second Fix of the same finding stages nothing.
- **Plugin off:** the button, the Fix buttons and Fix all open go, and the block stays readable.
- **Old host or nil state:** no crash found.
  - An older host publishes no `reviewable`, so there is no button.
  - Calls are `pcall`ed.
  - The `head_words`, `outcome_words` and `findings` reads are nil-safe.
- **Locale keys:** every `chat.review.*` key used exists in both locales. The removed `dismiss` and `findings` keys have no users left.
- **v2:** v2 uses the shared `title_bar`, and its `lane_tab` uses `row_props`, so no v2 copy needed a change.

## Report claims checked

**True:**
- The host used to send `Auto` explicitly, and the engine's `p.reviewer.unwrap_or(settings.reviewer)` then ignored Settings. `start_choice` now matches gpui's `start_review`, which passes `review.reviewer.clone()`.
- User rows carry `created` in seconds.
- The block row appears once the run ends and is republished only when it moves (`PLACED`).
- No new host action, so no old-host guard is owed. An older host never shows the button.
- The counts refresh is limited to chats open in a View.
- `M.on()` is true unless the engine lists `review` as `off`.
- Fix stages on that chat's composer (`attach_comment { session = chat }`).
- Fix all open goes through `take_fixable` (open, not handed, not outdated), then `HandReviewFindings`.
- `row_props` gives `review_block` to the chat page, the lanes (v2's too) and the pills log.
- The outcome sources table: Fixed, Skipped and No change from `Delegation.findingOutcomes` via `sync_child`; Agent on it from handed plus owner working; Open and fixable from proto.
- Restart rebuilds the block from the engine (`adopt` → `TaskStatus` → `apply_read`), for the chat the header watches.
- The no-composer-chip and one-door claims: the scope menu is on the same button's secondary click.
- The Luau Review tests pass: 10 of 10 matching "Review" in a clean archive of the commit.

**False:**
- "A new run replaces the old block when it ends", and Defaults item 2: see finding 2.

**Partly true:**
- "A press does nothing (it's guarded as well)": the guard is in Luau only; see finding 5.
- "Restart: the block is rebuilt": only for the watched (header) chat; see finding 6.
- The test list's "Fix all open stages the open ones only" and "reload keeps the block": the Luau checks rest on the fixture; see finding 4.

**Not re-run:**
- The Rust `chat::review` tests and the full suites (host build not repeated here).
- The Linux Dev steps.
