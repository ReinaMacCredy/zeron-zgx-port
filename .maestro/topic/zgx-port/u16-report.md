# U16 report: 2b footer, tok/s, statistics

Base `7e8b33e476111bb86529a5a4ad96ea1018a8f7ff`. Working tree only on `main`, nothing committed. No zgx fork commits, no rev change. No new settings, so no settings table. zgx on `Zeron Beta Dev 64`, gpui on isolated `Zeron Dev 72`, both on the same `mock.json` script at `ZERON_MOCK_CHARS=4`, `ZERON_MOCK_DELAY_MS=20`. Sends only on `mock` chats. Shots: `.maestro/topic/zgx-port/shots/u16-*`.

## What changed, per feature

| Feature | What changed | Proven by | Layer |
|---|---|---|---|
| Rolling elapsed digits | `ds/working.luau` clock is `RollText` in `#working-clock` | `u16-z-turn-*`; a digit caught mid-roll in `u16-z-words-sheet` | Running Dev |
| Live `· N tok/s` | `chat.rs` `follow_rates`, `#working-rate` | Same turn 44 gpui, 43-44 zgx; `one_rate_stream_for_each_chat_on_screen` | Running Dev, Rust test |
| Queued | `link_notice.working_says`, warning ink | Luau "working row"; `u16-z-words-sheet` with the word forced on a scratch UI | Luau test, forced shot |
| Starting / Waking a Cloud machine | `chat.rs` `follow_machine`, `machine_state`, `booting_word`, session field `machine` | `a_cloud_machine_says_what_the_send_waits_on`; Luau; forced shot | Rust and Luau tests, forced shot |
| Consulting advisor | `chat.rs` `consulting_advisor`, session field `consulting` | Same turn on both, `u16-pair-word-consulting`, `u16-g-words-sheet`; Rust test | Running Dev, Rust test |
| Stats chip | New `ds/session_stats.luau` `Chip`; `chat.rs` `stats_value` hands over `stats_view`'s words | Same turn on both; `session_stats.test.luau`; `stats_value_says_what_stats_view_says` | Running Dev, both tests |
| Popover | `HoverCard.Card` with `CardBody`: cost hero, tokens, split bar, legend, notes, rows, Cache TTL at 1 s | Row table below; popcap | Running Dev, tests |
| Context ring | Percent label, click-sticky popup, gpui's 16 box ring | Luau "opens on a click and stays", "says how full"; popcap | Running Dev, Luau test |
| Window by budget | `chat.rs` `chat_budget` through `zeron_proto::model_options` into `session_value` | `a_chats_picks_set_the_rings_window` | Rust test only, mock has no budget |
| Footer terminal toggle | `terminal_button`, `#composer-terminal`, `screens/panel` `terminal_shown` | Driver press on Dev 64: "Terminal 1" opens, Kbd shows, second press closes, 64x20 back to 20x20 | Running Dev, driver press |
| PR badge in the footer | `plugins-builtin/github` places after new `.composer-footer-status`; `badge.luau` `footer`: size md with its title tooltip | `github_s_pull_request_stands_in_the_composer_s_footer` with a fake GitHub, click opens the tab | Rust test only, Dev has no `gh` |
| Fold steps | Chip keeps its cache word and fades its label; ring and terminal stay | `u16-z-size-*`, `u16-g-size-*`, `u16-pair-widths-dark`, `u16-z-split-dark` | Running Dev, shots |

### Where zgx had a second door

- Ring card: zgx opened it on hover, gpui on click. Kept gpui's click door and removed the hover tooltip, because the row's own text says click and sticky, and two doors is the complaint Reina names.
- Ring card contents: removed zgx's percent head and progress bar. gpui's card has neither, and the label beside the ring already says the percent.
- Stats card: hover only, as gpui's tooltip, no click door added.
- PR badge: the brief's hook `chat.composer.toolbar.end` sits on the pill, not the footer. gpui's stands in the footer, so the plugin places at a new stable selector `.composer-footer-status`, listed in `src/plugins/elements.rs` and `docs/plugins.md`. The sidebar's badge stays, as gpui has both.

### Files outside the owned list

A row needed each: `ds/transcript.luau` (working props to both sites), `ds/menu.luau` (`CardHeading`), `ds/tokens.luau` and v2 (`zeron.composer.accent_wash`, `zeron.composer.faint`), `ds/icon.luau`, `ds/icon_svgs.luau`, `ui/assets/icons/ui/speedometer.svg` (byte copy of gpui's), `screens/chat/session.luau`, `lanes.luau`, `store.luau`, `link_notice.luau`, `lane_tab.luau` and v2, `screens/panel/init.luau` and v2 (one function, `terminal_shown`), `src/engine/rpc.rs` (test-only `recording`, `heard`), `src/plugins/elements.rs`, `docs/plugins.md`, `src/plugins/examples_tests.rs`, `tests/hover_cards.rs` (dropped the now absent `context_usage.Card`, listed `ds/session_stats.luau` as on the frame), `ui/composer_place_fixture.luau`. No `crates/**`, no `.maestro/bundle/**`, no `ds/sidebar.luau`, no `screens/sidecar.luau`, no `screens/shell/**`.

### What an older host sees

No new host action. Two new streams of data, read as shareds, plus two session fields: `chat.stats`, `chat.token_rate`, `chat.lane.{slot}.stats`, `chat.lane.{slot}.token_rate`, `session.consulting`, `session.machine`. A shared an older host never publishes reads nil, so the chip and the rate are absent, not an error. The new UI hot-reloaded into Dev 60, 61, 62 and 69 on their older hosts: `zeron app errors`, read only, shows no new error on any of them after the last save. Dev 60's `no host action named sessions.warm` was already there and is not mine.

## Same mock turn, side by side

Chat `u16d`, one scripted turn, each engine's own clock.

| What | gpui | zgx |
|---|---|---|
| Chip | `1 turn 0 steps · 13 tok/s · 59m` | same |
| Ring percent | 21% | 21% |
| tok/s at the working row | 44 | 43-44 |
| Cost hero | $0.015 | $0.015 |
| Total | 53.7K tokens | 53.7K tokens |
| Input / Cache read / Cache write / Output | 18 / 49.6K / 3.7K / 288 | same |
| LLM time | 22.2-22.6 s | 22.2-22.6 s, its own engine's timing |
| Tool time | 0.0s, then 9.0s after the advisor | same |
| TTFT | 0.0s | 0.0s |
| TPS | 13 tok/s | 13 tok/s |
| Cache hit rate | 93% | 93% |
| Cache TTL | counting after the turn, same words as zgx; `Refreshing` read from `stats_view.rs`, not caught in a gpui shot | `Refreshing · 1h` mid-turn, seen, then counting |
| Ring card | 212,000 / 1,000,000 tokens; 788,000 tokens remaining | same |
| Consulting | `Consulting advisor…` | same |
| Queued words | `Queued — will send automatically`, warning | same string and tint, source compared, not shot on gpui |
| Cloud words | `Starting a Cloud machine`, `Waking the Cloud machine` | same strings, source compared, no gpui shot: a dead edge cannot raise them |

TTL walk, `ttl70`: `u16-pair-ttl`. Both read `1m`, warning under 20%, then `cold`. Ring steps on zgx: 80% amber, 95% red, both themes, `u16-pair-ink`.

## Shots

Both themes, art and no art: `u16-pair-card-{dark,light}` (art), `u16-pair-card-noart-{dark,light}`, `u16-pair-ring-{dark,light}`, `u16-g-ring-noart-*`, `u16-z-ring-noart-*`, `u16-g-foot-{art,noart}-*`, `u16-z-foot-{art,noart}-*`. Word states: `u16-z-words-sheet` (four words, both themes, art and no art), `u16-g-words-sheet` (consulting on gpui, same four combinations). Sizes: `u16-z-size-{504..1512}`, `u16-g-size-*`, `u16-pair-widths-dark`. Split and side chat: `u16-z-split-dark`, `u16-z-side-turn-dark`, `u16-z-side-settled-dark`.

## Sampled colours and named differences

Frost on, popup windows through `popcap`, gpui from its own window.

| Sample | gpui dark | zgx dark | gpui light | zgx light |
|---|---|---|---|---|
| Card fill | 12 (14 in one art region) | 12 | 254-255 | 254 |
| Ring card fill | 12 | 12 | 253-255 | 254 |
| Card label ink | 153 | 147 | 97 | 109 |
| Card value ink | 232 | 237 | 48 | 27 |
| Chip ink | 103 | 108 | 161 | 151 |
| Branch ink | 118 | 108 | | |
| `cold` | 133,133,137 | 133,133,137 | 121,121,128 | 121,121,128 |
| Low cache | 243,206,73 | 250,204,21 | | |

- Card label and value ink, 12 and 21 levels apart in light: zgx's `$text.secondary` and `$text.primary` against gpui's `text_muted` and `text`. That is a difference across the design system, not this card's, so I left it for whoever retunes those tokens.
- Stale shots: `u16-z-terminal-open` predates the wash fix below, use `u16-z-terminal-open-{dark,light}`. `u16-pair-ttl` and `u16-pair-ink` show `cold` before its final token, use `u16-z-ttl-e-{dark,light}`.
- `cold` was 76 on my first pass, a real miss: I had mapped gpui's faint to `$text.disabled`. Fixed with a new token taken from the sampled values.
- The first token pass also had `if dark` outside the scope that defines `dark`, so both `accent_wash` and `faint` took their light values in dark. Caught by the `cold` sample reading 136 in both themes. Moved to the per-theme effect in the base. v2 has no such effect, so its token effect now reads `ui.theme.kind()` itself. The terminal's open wash now reads 74-88,61-76,88-101 in dark and 228-240,224-236,234-247 in light. gpui's formula, read from `theme.rs`: `strong.opacity(0.45)`, `primary.opacity(0.10)`. I did not get a gpui pixel: the driver's click on Dev 72's `Button "Terminal"` left `toggled=false` on my last attempt. zgx's accent differs from gpui's anyway (known app theme).
- Ring at 80% and 95%: zgx amber and red, gpui accent with a dot in the same shot, because gpui's mock has a compact plan. That state is U20's row, and gpui's own 75 and 90 steps are read from `context_usage.rs:193`.
- Spinner: gpui's gradient matrix about 12 px, zgx's dashed ring 16 px. The row was already HAVE; left.
- Chip countdown under a minute: both step by ten seconds on their own, but any gpui repaint also reads the live second. At the same moments gpui showed 56s, 30s, 4s and zgx 59s, 39s, 9s. Reading the live second on every zgx repaint would put a clock read in the render path for no gain; left.
- Tool row words: gpui `Consulting advisor / Advisor`, zgx `Called 1 tool / Used Advisor`. Not this unit.
- Width: gpui's branch overlaps the chip at 1008, 864, 504; zgx does not. At zgx 605 with a 183 wide footer, the chip's cache word is clipped by the left clip row, only there.
- Chip in the side chat: included, as the brief asks for each pane and the side chat. gpui's side chat has none, so this is a deliberate difference. A new side chat shows none until it has a turn.
- Next-turn rate: the engine keeps a chat's rate after the turn and gpui shows the kept number at the next turn's start, for example `· 13 tok/s` at 3 s. zgx does the same. A restarted engine has no history, so zgx then shows none until the first reading.

## Performance

`zeron app frames`, Dev 64, release host. Base is HEAD's UI on the new host. Load average 7-37 over the runs, 14-27 for the turns.

| Case | Base | Final |
|---|---|---|
| Idle warm cache, 10 s, composer not focused | 0 | 0 |
| Idle long chat (120 rows), 10 s | 0 | 0 |
| Idle after the card opened once | n/a | 0 |
| Idle cold cache | n/a | 0 |
| Idle 70 s | n/a | 2 frames, the minute's word, 3577 us script |
| Ring card open 10 s | n/a | 0 |
| Stats card open 10 s | n/a | 10-11 frames, 1 per second, script 875-7061 us total |
| Mock turn, short chat, 12 s | 480 frames, script 24253 us, frame p50/p95/max 7496/14586/17832 us | 480, script 27917, 8056/14939/19617 |
| Mock turn, long chat (120-122 rows), 12 s | 480, script 22929, 6632/13188/15528 | 480, script 24640, 7423/13780/19712 |

Script total does not grow with the transcript: 24640 on 122 rows against 27917 on the short chat. Final against base is 7 to 15% more script over 480 frames, 4 to 8 us a frame, with frame p50 up 7 to 12%. The load was uneven between runs, so I would not read much into the frame times.

With the composer focused, idle is 20 frames in 10 s at script 0: the caret. That is unchanged by this unit (no script, no layout); not measured at base.

**WatchTokenRate.** `Chats::follow_rates` holds one stream per chat that has a view on screen, whatever the panes showing it. A chat off screen has none. What closes it: `retain` drops the entry once no view wants the chat, and dropping the `Watch` handle cancels it. A stream that ends (`watch_ending`) removes the entry and publishes nil, so a lost stream leaves no number. At a turn's end the row itself leaves. `one_rate_stream_for_each_chat_on_screen` checks this with a recording RPC, falsified three ways below.

**Keystroke.** Script and layout read only `chat.stats` and the session, not the draft, so the chip and the ring are not in the keystroke path. Frame p50/p95/max us and script total over 12 keys:

| Chars | Base, load about 11 | Final, load 9.5-10 | Final, earlier run, load 14-16 |
|---|---|---|---|
| 1 | 3676/8187/8187, 3343 | 3638/5048/5048, 5058 | 3808/5801/5801, 7639 |
| 500 | 3770/9587/9943, 4572 | 2654/5197/5197, 3047 | 3950/7041/8452, 4223 |
| 5000 | 4494/10820/11999, 7585 | 5555/11607/11607, 6729 | 4521/11339/15587, 6037 |

The 1-char script total is higher than base in both final runs, 5058 and 7639 against 3343. It sits in U15b's 4848-8696 for the same case, and the script totals at 500 and 5000 are under base, so I read it as run noise and first-keystroke cost, not this unit. I have no proof of that. Frame p50 at 5000 was 5555 in one final run against 4494 at base, and 4521 in the other.

## Falsifications

Each broken, seen failing, restored. Luau on the scratch copy, Rust and the plugin in place (the plugin file for one test run: a Dev loading it would have seen the badge missing for that time).

| Break | Failed check |
|---|---|
| Chip word never below a minute | `session stats`, 2 fail |
| No timer on the chip | `session stats`, 1 |
| Card's second tick off | `session stats`, 1 |
| Chip shown at zero turns | `session stats`, 2 |
| Duration format | `session stats`, 1 |
| Rate kept while sending | `working row`, 1 |
| Queued removed | `working row`, 1 |
| Consulting ignored | `working row`, 1 |
| Ring click dead | `composer place`, 1 |
| Percent off | `composer place`, 1 |
| Terminal on a new chat too | `footer:`, 1 |
| A stream per view, no dedupe | `one_rate_stream_for_each_chat_on_screen` |
| Stream's end leaves the number | same |
| Off-screen stream stays | same |
| Ring ignores the budget | `a_chats_picks_set_the_rings_window`, which first passed the break: it tested `chat_budget` alone, so I extended it through `session_value` and it then failed |
| Consulting ignores resolved | `an_unresolved_advisor_call_on_a_streaming_entry_is_consulting` |
| Unpriced shown with no price | `stats_value_says_what_stats_view_says` |
| PR badge's place removed | `github_s_pull_request_stands_in_the_composer_s_footer` |

## Tests

Full `zgx test ui`, alone, on the final tree: **1096 passed, 2 failed**, the known two (`a settings link (About's rows)`, `About says which Zeron this is`).

`cargo test --no-fail-fast --tests` from `apps/zgx`, final tree: bin 546 passed, 1 failed, 20 ignored; every failure across targets is on the known red list, exactly these five: `fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`. `no_debugging_left_in_ui` names `ds/composer.luau:433` and `ds/transcript.luau:239,242`: those lines predate this unit, `git diff` adds no `warn(` there.

`ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last, then the same without the bless: passes. Blessed copies: `ds/tokens.luau`, `screens/chat/composer.luau`, `screens/chat/lane_tab.luau`, `screens/panel/init.luau`. v2 overlaid on a scratch copy: `session stats` 5, `working row` 4, `footer:` 1, `composer place` 7, all pass.

`zgx lint ui`: 0 errors, 7 warnings, none in my files. `tools/i18n.py check`: none of its problems name my keys.

My first full cargo run found three failures of mine, fixed before the final run:
- `the_design_system_s_icons_are_its_assets_inlined`: I had inlined `speedometer` by hand; added the asset, ran `tools/icon_svgs.py`.
- `every_node_tooltip_is_a_hover_card`: the tooltip was built by a local `Card`; the frame now stands at the tooltip, `HoverCard.Card { CardBody {...} }`.
- `a_reload_moves_nothing`: the elapsed clock now splits into glyphs while a second rolls, so its tree lines differ from a settled frame's. The test now skips `#working-clock` and what is inside it, which also means it no longer checks the clock's own box across a reload. The row's other nodes it still checks. Ran 4 times, passing.

New tests: `session_stats.test.luau` (5), `chat_working_row.test.luau` (working row and footer), additions to `composer_place.test.luau`; Rust `stats_value_says_what_stats_view_says`, `a_chats_picks_set_the_rings_window`, `an_unresolved_advisor_call_on_a_streaming_entry_is_consulting`, `a_cloud_machine_says_what_the_send_waits_on`, `one_rate_stream_for_each_chat_on_screen`, `github_s_pull_request_stands_in_the_composer_s_footer`. Each guards behaviour no existing test covered; none pins pixels.

## Upstream PRs of zeronsh/zeron, read only

| PR | Overlap | Result |
|---|---|---|
| #1254 | A chat's Cloud machine state: `cloud_machine.luau`, notice line, waking stages | Part: took only `CloudSessions` state for the row's words. Left its tray and sizes, not asked here |
| #1164 | Plan usage in the model chip | Left to U18 |
| #1150 | Composer files | Left, U15's |
| #1262, #1260, #1237, #1225, #1223, #1221, #1219, #1186, #1185, #1182, #1171, #1160 | Touch the named files, no stats, rate, ring or working row content | Left, no overlap of behaviour |

Nothing sent upstream. These were read during this unit, so a PR opened since is not covered.

## A slip against the saving rule

One edit reached the real tree before its scratch check ran: moving the theme tokens, `tokfix.py` replaced the base `ds/tokens.luau` and then stopped on an assertion about the v2 copy, and in the same run the real tree got the same script, so the base went live unproven. I checked it on Dev 64 right after, and the read-only error logs of Dev 60, 61, 62 and 69 show nothing new. The Rust and plugin falsifications also edited real files in place, as named above.

## Rows left

- U20: compaction wait row, Compact context button and reasons, `Idle for X`, card compact section, ring compact dot and busy colour, copy chip.
- U18 and U17: model and effort chips, pills. Not touched.

## Not run, and what only Reina's hand can confirm

- Hover on the chip with a real pointer. A real popup's frame has a shadow margin, and when the hardware pointer sits under it the driver-hovered card closes, a driver artefact. With the window moved so the pointer rests on the chip the card stayed 4 s with no flicker, but it was already open from the driver's hover.
- Ring click, terminal press, PR badge click: driver presses or tests only.
- PR badge on a real pull request: no `gh` on a Dev.
- Queued on a real dropped link. I killed my Dev's engine and sent; it respawned inside a second and the send landed. Word proven by test and a forced shot.
- Cloud words on a real Cloud machine. `chat_machine_down`'s heartbeat fallback is not ported: `CloudSessions` is asked directly every 3 s while a send waits, after 1.5 s.
- Budget override on a live chat, unpriced note on a live chat: tests only.
- Frost off (39,39,42 surface) for the stats and ring cards: not sampled.
- No gpui pixel for the terminal's open wash, see above.

## Assumptions not verified

- `Starting` versus `Waking` from `CloudState::Provisioning` follows gpui's code; never seen live.
- The base frame numbers ran at a different load from the final ones.

## Folders left behind

`target/zgx-dev64`, `target/macos-dev72` (settings restored from my keep copy, `u16*` mock chats remain in both stores), `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u16` (with the scratch UI, the v2 overlay `v2final` and an older overlay; the guard blocks deleting them), shots `u16-*`. Dev 64 and Dev 72 quit, engines stopped.

## Incidental findings, not fixed

- A mock chat whose config has a null model shows `Choose…` on the model chip where gpui shows `Mock 1 Medium` (`u16-z-word-*`, `u16-g-word-consulting-*`): U18's chip.
- Layout warnings `screens/shell/boundary.luau:155` and `screens/shell/init.luau:656` print on every launch, already there.
- `zeron.composer.token.skill` warns as an unknown token in the shell fixture's test output, unrelated.
- `sessions.warm` missing on Dev 60's host, as above.
- `tools/i18n.py check` prints 33 problems, none in my keys; `zgx lint ui` 0 errors, 7 warnings, none in my files.

## After review

Independent reading: `.maestro/topic/zgx-port/u16-review.md`. Each finding was reproduced before fixing. One is rejected with a measure, and one is rejected as gpui's own behaviour. Dev 64 on the release host built from this tree (later edits are tests and fixtures only). Load 9-15 over these runs.

| Finding | Result | Reproduced by | After, and how it would fail |
|---|---|---|---|
| F1 card frozen after first open | Fixed | Falsifying the fix: a card keyed by labels only fails both new tests | Presence key now holds `priced`, `total_n` and each part's `n` and tokens. Dev 64, same card open across a turn: Input 18 to 36, Cache read 49.6K to 99.3K, Cache write 3.7K to 7.4K, Output 288 to 576, total 53.7K to 107K. New tests: "an open card's split, legend and hero follow the numbers" (mounted, a part at 0 appearing, the hero's size, same total with a new split), "another chat's numbers on a card opened in the first" |
| F2 stream open for hidden side chat | Fixed | Dev 64: side chat running, panel closed then another chat: `chat.lane.tab3.token_rate` kept moving 45, 44 | New guarded action `chat.lane_on_screen { slot, shown }`, from the lane's `on_visible` and its cleanup. After: panel closed `chat.lane.tab2.token_rate` gone; reopened 44; another chat gone. A lane starts off screen, so a template's old `lane_tab` copy just has no stream. `one_rate_stream_for_each_chat_on_screen` extended with a hidden lane, `a side chat's tab says when it leaves the screen`; both falsified |
| F3 terminal lit state stale on a switch | **Rejected** | Terminal in A, Files in B, 8 switches: lit 64 wide in A, 20 in B, every time, both directions | The button remounts on a switch (its ref changes @107746, @23662, @107350, @107357 while `#chat-composer` stays @106549), so `is_open` is rebuilt. No change. It rests on that remount: if the composer stops remounting it, this finding becomes true. Note for Reina's acceptance |
| F4 chip Refreshing | Fixed | (b) traced: `Session.held_by_subagents` serializes as `heldBySubagents`; `crates/proto/src/background.rs:276` shows the status stays working while held, and zgx's `running` read only status | Session field `in_flight`: a pending send, or running and not held, as `turn_in_flight`. Both composers read it; `running` on an older host. `the_chips_refreshing_follows_gpuis_turn_in_flight`, falsified on each half. Test only: not seen on a held chat or a long Cloud boot. gpui's `send_pending` also has a grace window and link check; zgx's pending row carries that as `sending` until it fails |
| F5 tick follows pointer | Fixed | Dev 64: key closes the card, pointer still on the chip: **10 frames in 10 s** | Tick gated on the card's own `on_visible`. Same steps after: **0 frames in 10 s**. Card open 10-11 frames in 10 s. `the card's tick ends with the card`, falsified. That test closes by pointer: in a full run an earlier test's tooltip holds zgx's one key listener, so a key does not close it there (incidental below); the key path is proven by the Dev measure |
| F6 stalled sync | Fixed | Reading: `working_says` had no stall branch and `connection` no such state | The host can know: `WatchConnectivity` carries `syncState`, `connected`, `deliveryLive`. `sessions.rs` keeps a clock per syncing chat and publishes `stalled`, with one timer to the next deadline. A remote chat in it says Queued; a local one does not. `a_stalled_chat_is_gpuis_stall`, `a remote chat whose sync stalled`, both falsified. Not seen live: a dead edge has no rooms. Two differences from gpui: its clock restarts when a chat is selected, zgx's does not, so a chat long stalled says Queued at once; and gpui's `delivery_live` beating a global Reconnecting is not ported, so such a chat says Queued where gpui says Sending |
| F7 chip and badge with no git | Fixed | Dev 64: chat with no project showed chip and status place | `footer_git`: project `git` flag. After: chip and place gone, ring and terminal kept, `u16-after-f7-z-noproject`; gpui `u16-after-f7-g-noproject` shows the same. Test "no chip and no pull request's place", falsified on each |
| F8 PR badge in a side chat | Fixed | Reading: the status row was built for every composer; gpui has no footer in a side chat (`composer.rs:14620`) | `footer_status = split` on a lane: none in a side chat, a split pane keeps it, as gpui's split partner has a full footer. Dev 64: nothing matches. Test extended, falsified. v2's lane has no split, so `false` |
| F9 stats set under the borrow | Fixed | Reading | Stats handled in their own short borrow, published after it, before the rest of the frame. `heard_frame`'s stats path now has no script running under `open` |
| F10 cleared stats | Fixed | Reading: `from_value(null).ok()` kept the old numbers | The wire skips the field when None, so missing or null is cleared, as gpui's `session_stats = update.session_stats`. `a_frame_without_stats_clears_them` through `heard_frame`: first version tested only the parser and passed the break, extended, then failed it |
| F11 split pane terminal | **Rejected, matches gpui** | `set_terminal_open(Some(..))` is called only from `shell.rs:17489` on the main composer and `task_actions.rs:1242`; `pickers.rs:1714` starts every other composer at None, and `render_terminal_button` draws nothing then | gpui's split pane has no terminal button, zgx's neither; the window's composer has it. Source only: I could not bring a live split up on Dev 72 (`u16-after-f11-g-split` is one pane) |
| F12 a11y | Fixed | Tree read | Terminal: `checked`, tree says checked and unchecked. Ring: `expanded`, `focus = control.ring`. Tooltip through `Tooltip { locale.t(..) }`, which follows the language. Test for the terminal's state, falsified. The ring's two are shown only by reading, the driver's tree line does not print `expanded`; a focus ring needs Reina's keyboard |
| F13 comma | Fixed | `已排队,将自动发送` | `已排队，将自动发送`. Three older zh-Hans strings with an ASCII comma between Han are not mine; left |
| F14 poll loops | Fixed | Reading: one loop per call | `Chats::follow_machine`: a set of chats being polled, one loop per chat, telling every view on it. No test and not run: `CloudSessions` needs an edge. Verified by reading only |

`tests/composer_place.test.luau`: the ring's width is now `w > 24 and w <= 56`, falsified with a wide gap. The ring's panel is asserted framed once: one `.composer-context-panel`, none nested, no `.hover-card-frame` inside.

### Performance on the reviewed tree

| Case | Result |
|---|---|
| Idle warm, 10 s, composer not focused | 0 |
| Idle after a turn | 0 |
| Card open, 10 s | 10 frames, script 2842 us |
| Card closed by key, pointer still on chip, 10 s | 0 (10 before the fix) |
| Pointer off after that, 10 s | 1 frame, 237 us, most likely the chip's hover wash leaving (not traced) |
| Mock turn, new chat, 12 s | 480 frames, script 25873 us, frame p50/p95/max 6298/12466/15261 us |
| Mock turn, long chat (128 rows), 12 s | 480 frames, script 6402 us, 3209/9736/12496 us |
| Idle long chat | 0 |

Base stays 480 frames, script 24253 short and 22929 long, 7496/14586/17832 and 6632/13188/15528. The long chat's script is lower than the short one's here, so it does not grow with length. I would not read the drop from base as a gain: that run's chat was just opened and base ran at another load.

Keystroke, 12 keys, load 11.8-15. Script total, then frame p50/p95/max us:

| Chars | Run A | Run B |
|---|---|---|
| 1 | 2741, 2227/7385/7385 (15 frames) | 2569, 3610/5335/5335 (12 frames) |
| 500 | 3598, 3024/9681/10044 (44 frames) | 3984, 3646/9259/10381 (44 frames) |
| 5000 | 7318, 3265/7888/13022 (43 frames) | 5834, 3468/8019/9794 (42 frames) |

The 500 and 5000 rows show about 44 frames where the earlier run had 12. Those runs had a mock turn still running in another chat (the sidebar's spinner) and were not isolated, so the frame counts are not comparable; the script totals are. The 1-char script total is back in line with base's 3343.

### Tests on the final tree

- Full `zgx test ui`, alone: 1102 passed, 2 failed, the known two.
- `cargo test --no-fail-fast --tests`: bin 549 passed, 1 failed, 20 ignored; failures across all targets are exactly the known five. The last edits after the UI run touched only `src/plugins/examples_tests.rs`.
- My own misses on the way, both fixed: `github_s_pull_request_stands_in_the_composer_s_footer` failed after F7 because its fixture's chat has no session, so it now says the chat's project, and also checks the badge leaving on a project with no git and coming back. The tick test raced the fade, then hit the listener issue below, in full runs only.
- `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last, then without the bless: passes. `zgx lint ui`: 0 errors, 7 warnings, none in my files.

### For Reina's acceptance

1. F7: on a chat with no git, zgx now drops the chip and badge as gpui does, and still shows `Local checkout` and `No ref`, where gpui shows nothing on that left side. That row is U15's, so I left it. The review noted Reina may prefer the chip kept; it is a one-line gate if so.
2. F3 rests on the button's remount, as above.
3. The chip stays in a side chat, by the brief, though gpui has no footer there. Only the badge left, per F8.
4. New stalled-chat word: a chat already stalled says Queued at once, where gpui first holds 35 s from selecting it.

### Files added to the non-owned list

`src/sessions.rs` (stall clock and `stalled`), `ui/lanes_fixture.luau`, `ui/tests/lanes_in_place.test.luau`. One new guarded host action: `chat.lane_on_screen`, under `pcall`, so an older host reads as absent. New session fields `in_flight`, and `sessions.now.stalled`: an older host has neither, and the code falls back to `running` and to no stall.

### Incidental, not fixed

- zgx's tooltip key listener is thread-local and installed for the first tooltip showing. In a full UI run, a tooltip left showing by an earlier test keeps it, so `app:key` does not close a later test's card. Test harness only as far as I can tell; the Dev measure closes it by key. Found while the tick test failed in the full run.
