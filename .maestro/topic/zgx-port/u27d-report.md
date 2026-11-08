# U27d report: tok/s on the Working row and in the context ring's card; stats chip removed

Branch `zgx-port-cloud-138`, working tree only, nothing committed or pushed. Cloud machine (Linux, Xvfb, software rendering): every number below from the running Dev is Linux, not the Mac's. Spec: DECISIONS 2026-11-08 (tok/s A + B, the chip folded into the ring's card), after-merge item 4, mock/after-merge.html section 4.

U27b ran in the same tree throughout. I stayed out of its files; the shared ones I touched are listed with my lines under "Files touched".

## What gpui does (read from crates/ui and the engine)

- The live rate is the engine's: `crates/engine/src/token_rate.rs` (oh-my-pi port: decayed sums with half-lives 5 s, 20 s and 80 s; nothing shown until 200 tokens and 4 s of streaming; characters / 4, corrected by billed `Usage`). `sessions.rs meter_tokens` publishes at most every 500 ms and only when the rounded integer changes (`send_if_modified`). `WatchTokenRate {chatId}` streams `{rate}`. gpui's working row (transcript.rs:10942) shows `· {rate} tok/s` when the rate is `Some`, never while sending and never in a subagent doc. gpui shows no output tokens on the row: "· N tokens" is new from the mockup.
- gpui's stats chip (session_stats.rs) and its card were session totals. The approved mockup moves "last turn tok/s, output tokens, cache left" into the context ring's card.

## A. Working row: "Working 12s · 46 tok/s · 613 tokens"

What changed:
- The rate is unchanged: the same engine stream, gate, 500 ms cadence and rounding as gpui (chat.rs `follow_rates`, ds/working.luau `#working-rate`).
- New `· N tokens` after it (`#working-tokens`, `ds.working.tokens`). Source: host chat.rs `turn_tokens` counts the running turn's text and reasoning since the prompt, a token per four characters (`zeron_proto::transcript::estimated_tokens`), which is how the engine's meter counts before a bill corrects it. It is published as `format_tokens` text ("613", "1.2K") to `chat.turn_tokens` and `chat.lane.{slot}.turn_tokens` (`publish_turn_tokens`, on every frame that changes words or rows, and on open). The Shared only changes when that text changes.
- Repaints: ds/working.luau reads the tokens with `peek` inside a function that reads the clock's state. So the tokens are sampled on the row's existing one-second tick and add no frame of their own. The rate keeps its own cadence (at most 2 a second, from the engine). When the turn ends the row unmounts with its `ui.every`, so no timer is left.
- Subagent docs: the tokens show on a live subagent lane that streams; gpui shows no rate there and we show none either. That difference is minor and is named here.

Proof:
- Rust `a_running_turns_output_is_its_words_since_the_prompt`: earlier turns, the prompt, a settled segment's reasoning and the streaming reply's text (multi-byte characters counted as characters) give 1,101. Nothing comes back with no streaming entry or no words.
- Luau `working row: the turn's output so far beside the rate, on the clock's tick, gone once it settles` (chat_fixture `rate_41`, `tokens_1_1k`, `turn_settles`). The row reads `· 1.1K tokens` beside `· 41 tok/s`, and the tokens, rate and clock all go when the turn settles.
- Linux mock Dev (`/tmp/cloud/u27d`, port 27902; `ZERON_MOCK_USAGE=1 ZERON_MOCK_CHARS=4 ZERON_MOCK_DELAY_MS=20`, a 3,576-character `ZERON_MOCK_REPLY`):
  - Readings at 1.5 s steps: 54, 98, 193 tokens, then the rate appears at about 5 s (the gate) and reads 46 tok/s, steady through the turn (241, 331 … 799 tokens). On a second turn it read 22 tok/s at 5 s because the meter's history had decayed between turns, which is engine behaviour.
  - Frames during the stream: 480 in 15 s (60 fps from the transcript's streaming paint, which has nothing to do with the row). Grouping the row's bindings frame by frame, every `#working-tokens` repaint fell on a frame where the clock (working.luau:120) also repainted: 7 of 7. The rate's binding ran 6 times in about 12 s.
  - Idle after the turn: 0 frames in 10 s, measured twice. Shot (layout only): `shots/u27d-working-row-linux.png`.

## B. The ring's card: Last turn, Output, Cache

What changed:
- Host: `chat.stats` now carries only what the screens read: `turns`, `cache_ttl`, `cache_touched` and `last = { tps, output }`. The cost, split and timing fields went with the chip (tokens, not dollars). The last turn is the stats that turn added. `turn_base` keeps the stats from before the latest turn began, by chat in `Chats.turn_bases`, so splits and side chats share it and a chat opened again keeps it. It is set when a frame shows `turns` going up by one, or for a chat's first turn (its whole stats). It is kept while that turn is still the latest, and dropped for two turns at once or for stats that start over. `last_turn` is the output and usage-LLM-time difference, and its tok/s is proto `SessionStats::tokens_per_second`, the formula gpui's card used. If the harness billed no output, there is no `last`.
- ds/context_usage.luau `Card` takes `stats` and `working`. Its `TurnPart` sits under the numbers, below an edge-to-edge rule: `Last turn  52 tok/s`, `Output  1.2K tokens`, `Cache  3:12 left` (`Refreshing` while a turn runs, `Expired` once cold; `session_stats.clock` / `cache_countdown`). It shows only once a turn has ended (or a cache is known). The cache ticks once a second only while the card is visible (`on_visible`) and a cache is known, and stops when the card hides.
- ds/composer.luau: a `stats` prop handed to `ring`, so the card gets `stats` and `running`. screens/chat/composer.luau passes `store.stats`, and lane_tab.luau passes the lane view's `stats` (side chats and split panes). The v2 copies changed the same way.

Proof:
- Rust `the_last_turn_is_what_its_turn_added_to_the_stats`: 1,200 output in 23 s gives "52" tok/s and "1.2K". It also covers: no base on a chat opened mid-history, the base kept across later segments and a reopen, dropped for two turns at once or for reset stats, a first turn from zero, no `last` when nothing was billed, and no tps with no LLM time.
- Rust `a_frame_without_stats_clears_them`, extended: through `heard_frame`, turn 2 already there when the chat opened gives no last turn; turn 3 seen ending gives `last.output = "1.2K"`.
- Luau `context card: the last turn's rate, output and the cache's time left, once a turn has ended`: no part before, then 52 tok/s, 1.2K tokens and `m:ss left`, and no `#session-stats` or "tok/s ·" chip anywhere.
- Luau `context card: the cache counts down once a second while the card shows, and stops with it`.
- Luau `a side chat's composer has the chat page's context ring…`, extended: the side chat's own card reads 48 tok/s and 900 tokens, with no cache row.
- Linux Dev after the turns: `chat.stats = {"cache_ttl":3600,"last":{"output":"288","tps":"13"},"turns":1}` then `turns 2`. Mock gives no context window on a normal run, so for the ring I set `context_tokens/window` on `chat.session` by inspect. The card then read `84,000 / 200,000 tokens`, `Last turn 13 tok/s`, `Output 288 tokens`, `Cache 59:04 left`.
  - Frames: 5 in 5 s with the card open (one a second), 0 in 10 s after it closed.
  - Shot: `shots/u27d-context-card-linux.png`.
  - Why the card says 13 tok/s after a live 46: the mock bills a fixed 288 output tokens a turn (`ZERON_MOCK_USAGE`), not the roughly 894 it streamed. The billed figure over the turn's LLM time is what gpui's TPS formula gives.

## The stats chip

- It had already left the footer with the v0.2.138 composer merge (225207d dropped `SessionStats.Chip` from the composer). It stood nowhere else: no side chat, split or v2 copy mounted it.
- ds/session_stats.luau stays, because ds/compaction.luau `CardPart` uses `cache_of` and `cache_long` and the new card uses `cache_of`. I trimmed it to the cache helpers plus `clock` and `cache_countdown`, and deleted `Chip`, its card, the cost section, legend, `chip_label`, `cache_short`, `running_low` and `next_change`.
- ui/session_stats_fixture.luau and tests/session_stats.test.luau shrank to one test of the remaining words, the stats_view.rs values plus the countdown's. The six chip and card tests were deleted with the chip.
- The locales lost the chip's 25 `ds.session_stats.*` keys; `refreshing`, `left` and `expired` stay. They gained `ds.working.tokens` and `ds.composer.context.{last_turn, tok_s, output, output_tokens, cache, cache_left, cache_refreshing, cache_expired}` in en and zh-Hans. `tools/i18n.py merge` regenerated ui/ds/locale_en.luau; I undid its `spend` reformat in both JSONs.

## Falsifications (break, see it fail, restore)

1. The composer hands the card no stats: `context card: the last turn's…` fails (`nothing matches #composer-context-turn-rate`). Restored.
2. The card's tick is no longer gated on the card showing: `context card: the cache counts down…` fails (`expected "3:09 left" to be "3:11 left"`). Restored.
3. Working row tokens not read on the clock's tick: `working row: the turn's output so far…` fails (line 114). Restored.
4. Host `turn_base` misses a turn starting (`turns + 1` treated as unchanged): `the_last_turn_is_what_its_turn_added_to_the_stats` and `a_frame_without_stats_clears_them` both fail (`left: None, right: Some("1.2K")`). Restored.

## Test results against the Linux baseline (cloud/base-{ui,host}.reds, /tmp/cloud/compare.sh)

- UI: 1426 passed, 9 failed. No new reds; the 9 are the baseline's. Log /tmp/cloud/u27d-ui.log.
- Host (`cargo test --no-fail-fast --tests`, 2.5 min): 673 passed, 14 failed. The one new red is `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, which names `screens/chat/composer.luau` and `screens/chat/lane_tab.luau`. That is expected: I brought both changes over to the v2 copies, and the bless is the Lead's. Every other red is in the baseline. Log /tmp/cloud/u27d-host.log.

## Rows (SURFACE-CHECKLIST.md)

- Working row > `Live · N tok/s on the row`: HAVE, with U27d evidence added.
- New row `Live · N tokens …`: PARTIAL (Mac proof U27d-M1).
- Working trailer > `Live tok/s beside the timer`: HAVE, with a note added.
- Footer, 19 stats chip and popover rows: set to MISSING with "dropped by decision, not a gap", saying where their numbers went (tok/s, cache and output into the card).
- `Footer fold steps`: HAVE, with a note that there is no chip any more.
- New Footer row `Card Last turn part …`: PARTIAL (Mac proof U27d-M2).
- The brief's `### Context row` holds the model picker's context options, which this unit did not touch; no change there.
- The region totals at the top of the checklist and the "Daily use" item 9 (it still says tok/s is MISSING) are summaries I did not recount; they are for the Lead.

## Mac proof list

U27d-M1, the Working row's look and frames:
- Setup: `zeron app launch --zgx --mock --n 60` with `ZERON_MOCK_USAGE=1 ZERON_MOCK_CHARS=4 ZERON_MOCK_DELAY_MS=20 ZERON_MOCK_REPLY=<about 3,500 characters>` in the engine's environment, on a mock chat.
- Shot the row 6 s into the turn: `shots/u27d-M1-working-row-dark.png` and `-light.png`.
- Expect `Working… 6s · 4x tok/s · 2xx tokens`: tokens and rate in the clock's tertiary ink and size, one gap between them. Sample their ink against the clock's (should match).
- Same turn on gpui Dev 72: compare the rate's position and ink (gpui has no tokens).
- `zeron app frames` during the turn, with and without the tokens: comment out `tokens =` in screens/chat/session.luau `working` to get the without case. Expect the same count within noise.

U27d-M2, the ring's card:
- The mock gives a window only under the compact knob. First run one turn with `ZERON_MOCK_COMPACT=claude` (ring 212K / 1M, persisted in the doc). Relaunch the engine without it, with the M1 knobs, and send one paced turn.
- Hover the ring. Shot `shots/u27d-M2-card-dark.png` and `-light.png` (popcap for the real popup's pixels).
- Expect, under a rule: `Last turn 13 tok/s`, `Output 288 tokens`, `Cache 59:xx left`. Labels tertiary, values primary, rows 22 high.
- Compare the card's fill and edge with upstream's card in gpui (its frame is unchanged, only the part is new).
- Frames: 10 s open (expect about 10), 10 s after it closes (expect 0).
- While a turn runs, the Cache row reads `Refreshing`.

U27d-M3: 10 s idle after a turn ends, 0 frames (Linux read 0 twice).

U27d-M4: the same in a side chat and a split pane. The working row's tokens and the pane's own card (Last turn from that chat) appear; the main chat's card is unaffected.

U27d-M5: the footer has no stats chip at widths 605, 760, 900 and 1100, in a split, and nothing clips in its place.

U27d-M6, mockup copy:
- Reina's mockup writes "1.1k"; the house formatter (`format_tokens`, as gpui's card used) writes "1.1K". I kept "K".
- The mockup's label "Lượt vừa xong" is "Last turn" in en and "上一轮" in zh-Hans.
- Confirm both.

## Not run, assumptions, leftovers

- The full host suite ran once (above). I did not bless v2 (this is the one host red): `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` is the Lead's. v2 files changed: `ui/templates/zeron-v2/screens/chat/composer.luau` (the `stats` prop) and `ui/templates/zeron-v2/screens/chat/lane_tab.luau` (`stats` and the working row's `tokens`).
- A chat opened with turns behind it shows no Last turn until the next turn ends in this run, unless it has only one turn. The cumulative `sessionStats` cannot tell the last turn apart, and per-turn stats would need an engine change (`crates/**` excluded). Its Cache row still shows once a cache is known.
- Mid-turn stats writes (a compaction or steer inside a turn) fold into the turn they belong to. A turn whose first segment ends mid-turn shows its partial numbers until it ends.
- The mock ring needed `chat.session` set by inspect on Linux. M2 has the real path.
- Incidental, not fixed: ds/compaction.luau `CardPart` (U20's compaction rows in the ring's card) is defined but mounted nowhere since the v0.2.138 composer merge; its checklist rows still say HAVE. That belongs to the merge and U20, not this unit.
- No zgx fork change, no new setting, no folders left behind. The Dev at /tmp/cloud/u27d was quit (run dir and logs kept).

## Files touched

- Host:
  - `apps/zgx/src/chat.rs`: `Chats.turn_bases`, `View.turn_tokens`, `Open.stats_seen`, the stats lines in `heard_frame`, `publish_stats`, `publish_turn_tokens` and its calls, `stats_value`, `turn_base`, `last_turn` and `turn_tokens`. In tests: the two View constructors and the replaced stats test.
  - `apps/zgx/src/chat_pending_tests.rs`: the `turn_tokens` field.
- Luau, mine: `ui/ds/working.luau`, `ui/ds/context_usage.luau`, `ui/ds/session_stats.luau`, `ui/ds/composer.luau` (the `stats` prop, `ring`'s signature, the card call), `ui/screens/chat/{store,lanes,session,composer,lane_tab}.luau`, the two v2 copies above, `ui/session_stats_fixture.luau`, `ui/lanes_fixture.luau` (one line), and the tests `chat_working_row`, `session_stats` and `lanes_in_place` (one test extended).
- Shared with U27b, my lines only:
  - `ui/ds/transcript.luau`: two `tokens = …` lines beside `rate =` in the two `Working {}` calls.
  - `ui/chat_fixture.luau`: commands `tokens_1_1k`, `tokens_gone`, `turn_settles`, `context_84k`, `stats_none_ended`, `stats_turn_ended`, after the `rate_41` loop.
  - `ui/locales/{en,zh-Hans}.json` and the generated `ui/ds/locale_en.luau`: the keys above.
- Checklist: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, the rows above.
- Shots (Linux, layout only): `.maestro/topic/zgx-port/shots/u27d-working-row-linux.png`, `u27d-context-card-linux.png`.
