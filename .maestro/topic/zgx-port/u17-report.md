# U17 report: 2c pills, tray, triage, and the agent fan

Base `207c34c1b`. Working tree only on `main`, nothing committed. No zgx fork commits, no rev change. No new settings, so no settings table. zgx on `Zeron Beta Dev 64`, gpui reference on isolated `Zeron Dev 72`, both on mock chats only. Devs 60, 61, 62, 63, 66, 69 were not driven; I read `zeron app errors` of 60, 61, 62, 69 after install.

## What changed, per feature

| Feature | What changed | Proven by | Layer |
|---|---|---|---|
| Pill row over the composer | `ds/composer.luau` `pill_row` out of flow (h 28, mb -28, y -34), `screens/chat/pills.luau` `M.Row`, `ds/pills.luau` | Luau `a pill coming or going moves neither`; `u17-fan-art-dark`, `u17-split-narrow-dark` | Luau test, running Dev |
| Agents pill | `M.Row`, `screens/chat/roster.luau` label and counts | Luau `one run names itself`; `u17-long-pill-dark`, `u17-fan-leave-frames` | Luau test, running Dev |
| Agent fan on pill, tab, sidebar row, Sidecar heading | `ds/agent_fan.luau`, `session_tabs.luau`, `ds/sidebar.luau` `fan_view`, `screens/shell/sidebar.luau`, `screens/sidecar.luau`, `src/sessions.rs` `fan` | `agent_fan.test.luau`, 2 Rust tests; `u17-cmp-fan-mock`, `u17-fan-noart-light` | Luau, Rust, running Dev |
| Roster and drill-in | `M.RosterBody`, `Detail`, `RosterFor`, `M.Fan` | Luau roster and Stop tests; `u17-cmp-roster-dark`, `u17-cmp-roster-art-light`, `u17-cmp-detail-dark`, `u17-roster-50-dark`, `u17-roster-100-dark` | Luau, running Dev |
| Waiting pill and card across chats | `screens/chat/waiting.luau`, `src/chat/pills.rs`, `chat.rs` `follow_asks` | 5 Rust tests, Luau waiting tests; pressed on Dev 64: `u17-cmp-waiting-dark`, `u17-waiting-plan-dark`, `u17-waiting-page2-dark` | Rust, Luau, running Dev |
| Shells pill, menu, log, Stop | `ShellsBody`, `ShellDetail`, `ShellStop`, `chat.shell_watch` | `chat_tasks.test.luau`; `ZERON_MOCK_BACKGROUND=1` on Dev 64: `u17-cmp-shells-dark`, `u17-shells-output-dark`, `u17-shell-detail-dark` | Luau, running Dev |
| Escape order | `store.escape` calls `dismiss_cards` first, `M.Row` `on_key` | Luau `Escape closes a card first`; pressed on Dev 64, `running` stayed true | Luau, running Dev |

Other files touched because a row needed them: `screens/chat/lanes.luau` (a lane's `subagents` shared, which the host already published), `screens/chat/store.luau`, `screens/chat/lane_tab.luau`, `screens/shell/sidebar.luau`, `locales/*`, `ds/locale_en.luau`, `chat_fixture.luau`, new `agent_fan_fixture.luau`, tests. v2 copies: `templates/zeron-v2/ds/sidebar.luau` (fan beside the pill) and `templates/zeron-v2/screens/chat/composer.luau` (pill row). `templates/zeron-v2/screens/chat/lane_tab.luau` stays apart on purpose: it is the side chat's composer only, v2 has one pane and passes no tasks there.

## New host surface and how an old host reads

Actions, each under `pcall` in `store.luau`: `chat.roster_watch`, `chat.shell_watch`, `chat.cancel_delegate`, `chat.waiting_answer`, `chat.waiting_back`. Shareds: `chat.waiting`, `chat.roster_usage`, `chat.shell_output`, default empty. On a host older than this: no Waiting pill, roster rows without tokens or nested spawns, shell rows without a latest line or log, Stop on a delegate row gives the "couldn't stop" toast. Spawn fields `call`, `reasoning`, `recent` and session field `turn_at` read as absent: an old host's spawns have no Stop. After install, `zeron app errors` on Devs 60, 61, 62, 69 shows no `chat.*` error. Dev 60 does show `no host action named sessions.warm` at `account/sessions.luau:198`; that is not mine (`git diff` of `account/` is empty) and is an older unit's action.

## The data question: does a chat not open have its children's providers

**Native spawns: no. Delegates and child threads: yes.**

The session row carries only `runningSubagents`, a count. `backgroundTasks` of kind agent has no model. A spawn's `modelId` lives in the parent's doc, and no doc is watched for a chat not open. Delegates and child threads are chat rows of their own with `config.harness`, `config.model`, `parentChatId` and status.

What is built: `src/sessions.rs` `fan_value` draws children by their own provider and the native count as the parent's provider, with no new watch. The selected chat overlays the true spawn data through `window_fan`. So a chat not open running Claude Code with a GPT-5.5 spawn shows the Claude tile until opened.

Host change to make it true, not built, name of the cost: one one-shot `WatchDocMessages openingTail` per chat with `running_subagents > 0` not open, again on each count change; at 14 such chats that is 14 tail reads per spawn wave. Or an engine `Session` field carrying each spawn's provider, which is `crates/**` and excluded here. I would take the engine field. Reina's call.

## Upstream PRs (read only)

`rg StopToolCall|WatchQuestions|AnswerQuestion` in `crates/rpc/src/lib.rs` and `crates/engine/src/rpc.rs`: empty.

| PR | What it is | Verdict | Why |
|---|---|---|---|
| #1171 subagents block | A reply's subagents as a block with stacked marks; a subagent child kind | Part | Only what pills need: spawn data shape, `call` on a subagent row. The transcript block is U21's. |
| #1182 background questions | Agents ask without stopping, line over the composer | Left | Engine half (`ask_question`, #1176) is absent here. Gpui's Waiting pill and card is the door locked for this unit. |
| #1160 selective stop | Stop a running tool or subagent alone | Left | Engine half (`StopToolCall`) is absent. Roster Stop uses what gpui uses: `StopBackgroundTask` for a Claude Code spawn, `TaskCancel` for a delegate. |
| #1185 empty Send stops background | With no turn and an empty draft, Send becomes Stop | Left | Gpui has no such door. Gpui's door is the Sidecar's Stop all (`summary.rs:921`, `stop_all_background`), which U16 ported for shells; gpui's also stops the agents a harness can stop, see Incidental findings. |

## Second doors

- The chat composer's Running tray is gone from the chat and split composers: gpui's shells pill replaces it. `ds/composer_dock.luau` tasks code stays because the gallery and `tests/running_tray.test.luau` use it. No screen passes it now, so it is a candidate for removal once Reina has seen the pill.
- Sidecar's rows and Stop all stay. Gpui has both the Sidecar and the roster, so this is gpui's own pair.
- Own chat's question stays in the composer's question mode; `waiting.visible(here)` hides the chat shown from its pill, as gpui.
- Spawn chips in the transcript stay; opening a run as a pane stays, reachable from the drill-in's Open in pane.

## Decisions for Reina's eye

1. Pill words are gpui's `N Working · ✓ N Done`, plus `· K Asking`. The mockup says `N agents · K asking`. "N agents" is the fan's a11y label. The brief says the count of agents is words on the pill and "the same pills" as gpui, and those differ. I kept gpui's.
2. Dot grid kept beside the fan on the pill. The mockup has none; gpui has it, and it is the only thing on the pill that says it is alive.
3. Locked "nothing running: no pill" overrides gpui's settled pill (`u17-g-leave-end-dark` shows gpui's `✓ 3 Completed` staying). Consequence: once all finish, the roster has no door from the composer. Finished runs stay reachable from the Sidecar's Previous agents.
4. Sidecar heading words are the mockup's short `3 running` when a fan shows; without one, U16's `3 agents running`. The long form truncated `Beside this thread`.
5. Roster's model tag shows the model's maker, as the fan rule. Gpui's shows the harness mark (`u17-cmp-roster-dark`: gpui puts the Claude star beside `gpt-5.5` on a mock chat). I kept the fan's rule so tile and row agree.

## Side by side, differences named

Shots, zgx left, gpui right: `u17-cmp-roster-dark`, `u17-cmp-roster-art-light`, `u17-cmp-detail-dark`, `u17-cmp-waiting-dark`, `u17-cmp-shells-dark`. Fan beside the mockup: `u17-cmp-fan-mock`.

Differences left, all named:

- Roster and card width follow the composer: 548 on zgx against 736 on gpui in the same 1512 window. The composer column is narrower on zgx. Not this unit.
- Thinking chip: gpui falls back to the picker's resolved level (`Medium`), zgx to the chat's reasoning, and a mock chat on zgx has none (`Choose…`), so no chip there. The doc sanitizer in `crates/doc` drops a spawn's own effort and `background.rs:337` sets `reasoning: None`, so neither app shows a spawn's own. On a chat with a level the chip shows: Rust `a_runs_nested_spawns_are_read_from_its_doc` for the shape, not seen on Dev.
- Drill-in feed: gpui's flat feed with the tool tree open; zgx's `T.Transcript` with a bubble and a closed fold. U21 owns transcript looks.
- Kid row state: zgx says `Asking` in the warning colour, gpui says `Working`. Brief asks that a row's state is never ambiguous, and the pill says one asks.
- Sidecar Live state rows say `• 7s` on zgx and `Working` on gpui, and `Input` against `Asking`. U16's, left alone.
- `Approve as Task` absent: no Tasks on zgx.
- Waiting card's question body: gpui's wizard has filled rows with the number chip at the right, a rule, a borderless field, Submit alone at the left. zgx's card reuses `ds/composer_ask.luau` `Question`, the same as zgx's own-chat question: number at the left, accent ring and no fill when chosen, a bordered field, Submit at the right (`u17-cmp-waiting-noart-light`). That file says "never a fill" on purpose and was landed before this unit, so I kept the two doors alike. Matching gpui is one change in that file and takes both doors with it. Reina's call.
- The card's tab order is newest first, as gpui's chat list.

Sampled, most common colour in a box, no art. zgx left, gpui right:

| Where | Dark | Light |
|---|---|---|
| Page | `#0e0e10` / `#0d0d0d` | `#fdfdfd` / `#ffffff` |
| Pill fill | `#0c0c0e` / `#0c0c0c` | `#fefefe` / `#ffffff` |
| Pill edge | `#39393b` / `#383838` | `#cfcfcf` / `#c7c7c7` |
| Roster panel | `#0c0c0c` / `#111111` | `#fefefe` / `#fbfbfb` |

Named: gpui's frosted panel takes up what is behind it, so its fill reads 5 steps lighter in dark and 3 darker in light; zgx's sits flat on the same token as the pill. Page differs by zgx's blue-black (U15's). Light pill edge is 8 steps lighter on zgx. I did not change these: they are within what the frost does, and a token change would reach past this unit. Pixels come from real popups (`u17-roster-noart-*-13670`, `u17-waiting-noart-*-13670`, popcap).

## Motion, against the locked numbers

Numbers are read off the code and checked in frames: `u17-fan-enter-frames`, `u17-fan-leave-frames`, `u17-fan-reduced-frames`. Node snapshots dedupe to about 60 fps at best.

| Locked | Built | Seen |
|---|---|---|
| Spacing 0, 14, 28 at 20, scaled | `M.WIDE`, `* k` | Tree: x 461, 475, 489 at size 20; widths in `u17-cmp-fan-mock` |
| Turns -3, 3, 7 | `M.WIDE[i].turn` | Frames |
| Enter 220 ms `outBack(1.6)`, scale .6 to 1 | `enter` | Frames, under the pill's own 150 ms rise |
| Exit 120 ms `inQuad` | `exit` | Leave strip: third tile fades and shrinks over 8 distinct frames, 1.02 to 1.17 s |
| Slide 150 ms `out(3)` | `SLIDE` | Pill width 207 to 193 from 6.03 to 6.13 s |
| Lone tile square | `#list > 1` | `u17-fan-art-dark` lone rows, test `a lone tile stands square` |
| Split panes keep `FAN` 0, 6, 10 | Not touched | `u17-split-three-dark` tab |
| Reduced motion a short fade | `motion.reduced_now`, `FADE` | `u17-fan-reduced-frames`: fades, tiles land |

## Performance

All on Dev 64 with about 1,100 sessions in the store, the mock pace `ZERON_MOCK_DELAY_MS=20`. Other agents ran on the machine; load is given.

**What ticks.** Dots: one 175 ms clock in `ds/pills.luau`, gpui's `FRAME` rate, only while a pill shows. A shells-only chat with its turn settled: 58 frames in 10 s, all with script, 2457 us script total, frame max 5425 us, load 14.4. That is the clock and nothing else. A roster or shells menu open adds one 1 s clock, gone 200 ms after it closes (`P.while_open`). Fan: no timer. `rg "ui.every" ds/agent_fan.luau` is empty.

**A defect this caught.** The clock first ran under every composer, pill or none. It drew no frame, so `frames` read 0 and the idle check passed. `a_dragged_sidebar_edge_builds_no_list` failed by one script call, base delta 135 against 136. Fixed, and `a_chat_at_rest_runs_no_script` now holds it: 1 call with the old file, 0 with the new, 0 at base.

**Idle, 10 s:**

| Case | Frames | With script | Script total us | Load |
|---|---|---|---|---|
| Settled chat, final | 0 | 0 | 0 | 15.3 |
| Running, no agents, base | 480 | 75 | 5684 | 11.1 |
| Running, no agents, final | 480 | 96 | 4607 | 13.6 |
| Running with pill and 3 agents | 480 | 121 | 93406, of which one call 76922 | 13.2 |
| Same, earlier run | 480 | not counted | 6532 | 11.4 |
| Roster open over it | 480 | 116 | 8540 | 17.5 |
| Shells only, turn settled | 58 | 58 | 2457 | 14.4 |

480 is the trace's limit for a running chat: the working row's spinner and the sidebar's, gpui's own, at base too. The 76 ms call came once in the run; base also shows one call of 60 ms near a start (`base-type-1`), so I read it as a first-use cost, not the pill. Unverified: I did not attribute it to a function.

**Watches and what closes them:**

| Watch | Count | Closes when |
|---|---|---|
| `chat.roster_watch`: `WatchDocMessages openingTail` per listed run | Only while a roster is open | Roster closed + 200 ms, or list shrinks. Test `only while open does it watch` |
| `chat.shell_watch`: `WatchBackgroundOutput` per listed shell | Only while a shells menu is open | Same, Luau `ui.on_cleanup` |
| `follow_asks` tail read of a chat that asks | One-shot, at most 10 tries 400 ms apart | Answered or read; `look_again` stops |
| Per chat in view | No new watch: `chat.lane.{slot}.subagents` was published already | With the lane |
| Sidebar | None. `fan` comes from the chat list already watched | Not applicable |

**Roster open and close, frame max and script:**

| Case | Frame max us | Script | Load |
|---|---|---|---|
| 50 running rows, 6 open and close | 53998 | 133906 us in all | 12.3 |
| 50 rows, scrolled 30 wheel steps | 13770 | 9334 us | 12.2 |
| 100 finished + 1 running, each open | 27359, 54447, 37816, 61895 | 71 to 93 ms over the open's frames, single-frame max 26685 us | 14.6-15.1 |
| Same, each close | 17115, 14075, 11470, 12970 | 2 to 14 ms | 14.6-15.1 |
| Same, open at rest 6 s | 12345 | 5740 us | 13.8 |

Opening at 100 is the heaviest number here: 62 ms at worst, about 4 frames, at load 15. I did not attribute it to a function. Rows are virtual through `ui.list`.

**Sidebar with fan rows, 1,135 sessions, base against final on the same store.** 60 wheel events of 400 pt, 30 down and 30 up, about 60 rows carrying a count (a stale `runningSubagents` on interrupted chats, so more fan rows than a person gets). Three runs each:

| | Script p50 us | Frame p50 us | Frame max us | Load |
|---|---|---|---|---|
| Base, built-in plugins beside it | 9323, 9605, 10773 | 16301, 17671, 18816 | 40948, 38542, 40067 | 14.9-19.7 |
| Final, built-in plugins beside it | 9296, 10062, 11294 | 16751, 18884, 20073 | 42412, 39639, 40467 | 23-30 |
| Base, no plugins | 1305, 1456, 1314 | 7474, 7434, 7111 | 14124, 14585, 13218 | 10.4-11 |
| Final, no plugins | 1732 | 8695 | 13688 | 17 |

So no regression I can tell from noise, at a higher load on final. Idle with those rows: no timer in any fan. The first reading was a false alarm of mine: base ran without `plugins-builtin` beside its copy and final with it, 1.3 ms against 10 ms. Same file set both ways it reads 10 against 10. See Incidental findings.

While measuring I also found every row built a `M.Fan` whether it had tiles or not, and every fan carried the roster's popover. Now a row builds a fan only with tiles (`ui.presence`), and only the open chat's fan carries the popover. The no-plugin final number above is before that change; the plugin final rows are after it.

**Keystroke**, final tree, 12 keys. Frame p50/p95/max us, script total:

| Chars | U16 final, load 9.5-10 | U16 run A, load 11.8-15 | U17 final, load 25.6-27.6 | U17 before the last two fixes, load 16.6-18 |
|---|---|---|---|---|
| 1 | 3638/5048/5048, 5058 | 2227/7385/7385, 2741 | 2544/5404/5404, 2883 | 4212/8508/9915, 9236 |
| 500 | 2654/5197/5197, 3047 | 3024/9681/10044, 3598 | 2620/5141/5141, 3181 | 2930/8285/8285, 4823 |
| 5000 | 5555/11607/11607, 6729 | 3265/7888/13022, 7318 | 4396/6947/6947, 7678 | 3981/9698/9698, 6329 |

In range of U16 at any load I saw. The one high figure, 9236 on 1 char, did not come back; the first key after opening a chat runs one-time work (base showed 950558 us once at load 18). `M.Row` does not read `chat.composer.text`: `rg "composer.text|store.draft" screens/chat/pills.luau screens/chat/roster.luau ds/pills.luau` is empty.

## Falsifications

Each broken on the scratch copy, seen failing, restored. Rust in place for one test run.

| Broken | Test that failed |
|---|---|
| Answer sent to another chat than the one that asked | `an answer goes to the chat that asked` |
| Stop sends the session's id, not the row's | `Stop on one row stops that row alone` |
| A delegate stopped as a spawn | same |
| `store.escape` skips the cards | `Escape closes a card first`, line 131 |
| Pill row in flow, sized by its pills | `a pill coming or going moves neither` |
| Roster's watch not let go after close | `only while open does it watch` |
| Asking not first in the tiles | `one tile per provider` |
| Nested spawns dropped | `a run's own spawns are nested` |
| Own chat asked about in its own pill | `the chat shown isn't asked about` |
| Finished child stays at work | `a child's kind and state follow` |
| Answered request listed as the next | Rust `an_answered_request_is_not_taken_for_the_next` |
| Dot clock always on | Rust `a_chat_at_rest_runs_no_script` (1 call, 0 after), also the drag test |

Two of my first breaks did not fail and taught something. Removing `dismiss_cards` alone passed because the popover's native Esc caught it with focus inside: I added the case where Escape reaches the store (focus moved by Cmd+L), and that fails. Removing only the row's `mb` passed because the row stays one height whether or not it holds a pill: the test checks moving, not that offset. A permanent 28 pt shift would need a pixel test, which the rules exclude.

## Proved by pressing, Dev 64

Row's fan on another chat selects it and opens nothing. Fan on the open chat opens the roster. Re-click and Esc close from pill, tab and row. Three chats answered from the card with the page unchanged: `chat.session.id` stayed, and journals say `You said: main, unit`, `Picked: Green`, `Plan: Yes`. Back returns a page with its pick. Digit picks, Enter submits. Esc defers and a reopened card keeps the pick. Open thread is the one route change. Open in pane opens the lane and leaves the page. Shell Stop: Stopping…, row gone, and a detail on that shell falls back to the list, as gpui. Narrow split pane: agents pill gives way, 106 wide beside Waiting, clear of the side chat's tab. Split tab shows pane tiles, no agents node.

Not pressed on Dev, Luau test only: per-row Stop and Stop all (a mock harness offers none, as gpui, and only Claude Code native spawns or delegates can), Secret note, nested rows, Fork and Side chat kind tags, side chat's own pill row beyond its first look.

## Tests

`zgx test ui` alone, real tree: 1122 passed, 2 failed. Failures are the known red list only: `a settings link (About's rows)`, `About says which Zeron this is`.

`cargo test --no-fail-fast --tests` from `apps/zgx`: bin 557 passed, 1 failed, 20 ignored, and the other targets as listed. Failures across targets are the known five exactly: `fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`. `no_debugging_left_in_ui` names 5 lines, each read at `HEAD` and none mine: `ds/composer.luau:433` (a local `warn()`, line 432 at base), `ds/transcript.luau:239` and `:242`, `screens/chat/init.luau:30`, `screens/shell/sidebar.luau:114`.

Those full runs came before one last comment-only edit (3 lines in `screens/shell/session_tabs.luau`, 1 in `chat_fixture.luau`); after it I ran `a tab's panes stack`, `Escape closes a card first`, `zeron_v2_is_in_step`, `a_chat_at_rest_runs_no_script`, both drag tests and `zgx lint ui`, all as before, and not the full suites again.

`ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last. `zgx lint ui`: 0 errors, 7 warnings, none in new files. `tools/i18n.py check`: 33 problems at base and final, none naming `ds.pills`.

New tests: `tests/chat_pills.test.luau` (13), `tests/agent_fan.test.luau` (6), `chat/pills.rs` (5), 2 in `sessions.rs`, `a_chat_at_rest_runs_no_script` in `src/split_tests.rs`. Each names a behaviour a plausible wrong build breaks; none pins pixels except the composer position above, which is the brief's own habit.

## What was not run

- A real harness. Everything is mock. So real Claude Code Stop per row, real subagent nesting, real tokens from a real doc, and real model names on tiles are not seen.
- The Sidecar's fan with four providers, or a chat whose fan overflows three: Luau `at most three show`, not Dev.
- Reduced motion on tab and sidebar fans. Seen on the pill.
- `side chat` pill row, beyond a split pane's: the `lane_tab` path is shared.

## Only Reina's hand can confirm

- Whether the fan's motion feels right at speed. Frames match the numbers; feel is not in them.
- Whether answering from the card "feels like staying": page id never moved, focus returns to the composer only after close. Old jump bug: not reproduced.
- Pill words, dot grid and the settled pill: decisions 1-3 above.
- Whether the card's question body should match gpui's filled rows.
- The last 28 pt of a transcript: the row floats (y -34, no room taken, as locked), so at a chat's end with a pill showing, the bottom of the last reply sits under the row. Gpui's row floats too. Whether the transcript's foot should keep constant room for it is a question for Reina's eye; not built.

## Assumptions not verified

- That the 76 ms script spike and the 1-char keystroke rise are one-time work. Not attributed.
- That a harness's Stop reaches only that subagent: engine behaviour, `StopBackgroundTask`, not exercised on a real harness.
- That `lastMessageAt` is the order gpui's `state.chats` keeps. Matched on one run, Plan, Other, Kid.

## Folders left behind

`target/zgx-dev64` (Dev 64 quit, store has about 1,135 sessions), `target/macos-dev72` (quit, art setting restored), scratch `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u17` (with `exp`, `exp.old*`, `base`, `tree`). The dcg guard blocks moving folders to Trash, so they stay. Shots: `.maestro/topic/zgx-port/shots/u17-*`. No zgx fork change.

## Incidental findings, not fixed

- Built-in plugins cost about 8 ms of script per scrolled frame in the sidebar: 1.3 ms without `plugins-builtin` beside the UI, 9-10 ms with, at base too. On every bundled build that is the sidebar's biggest cost. Worth a unit: they load a second instance of `ds/*` (`.live/ds/look.luau` and others appear as absolute-path modules in `state`).
- Sidecar's Stop all (U16) stops shells only. Gpui's `stop_all_background` stops shells and the agents that can stop. U16's row, left; the roster's Stop all matches gpui's (agents only). Checklist cell PARTIAL.
- `ds/composer_dock.luau` tasks tray has no screen caller now. Removal waits on Reina seeing the pill.
- Dev 60 reports `no host action named sessions.warm` at `account/sessions.luau:198`: an older unit's unguarded action on an older host.
- `zeron.composer.token.skill` unknown theme token warning, seen in a test's output, not from these files.
- Interrupted mock chats keep `runningSubagents` at 3 and show as `Done` with a count. With a fan that reads as agents still running on a chat that says Done. Engine data; gpui shows the same count. Real harnesses unverified.
- Base UI with a mock chat in zgx shows `Choose…` where gpui shows `Mock 1 Medium`: picker's resolved level, not this unit.

## After review

Findings in `u17-review.md`, read independently and not run by its author. Each was reproduced before its fix, or its reading checked against the source. `Red` below means the new test failed on a copy of the pre-fix UI (`/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u17/pre`), with only the fixture and tests new; log `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u17/fix/repro-pre.txt`.

### Real harness and real model turns

**None.** No turn on a real harness or a real model, started or caused by me in U17, on any chat. Tokens spent: 0.

- Dev 64's store, read live with the engine up: 1,219 chats including archived, every one `harness = "mock"`. A byte search of both Dev stores (`target/zgx-dev64`, `target/macos-dev72`) for a chat config naming `claude-code`, `codex`, `grok`, `cursor` or `opencode` finds none in the docs database; in Dev 72 it hits only `agent-accounts/*` and `harness-prefs.json`, which are login and preference records, not chats.
- Engine children while running: `caffeinate` only, no harness process. `home/.claude` has no `projects` folder, and `home/.claude/sessions` is empty.
- Engine logs show `Model discovery harness=Codex` and `ClaudeCode` at each engine start, `source="cache"`. That lists models. I saw no turn in those logs. I cannot prove from them that discovery never starts the CLI, and its folder `home/.claude/sessions` was touched at 13:47 today.
- No chat was running or queued on a real harness, so nothing needed interrupting.

**The `Later agent` row (gpt-5.5, X-High, tokens 135.5k) is seeded, not a real run.** All of it comes from the mock harness:
- `Later agent` and `modelId: gpt-5.5` are the `later one` turn of my scratch `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u17/mock.json`, a `toolCall` step.
- 135.5k is that script's `{ "type": "contextUsage", "tokens": 135500, "window": 200000 }` event.
- X-High is `reasoning: xhigh`, which I set with `setChatConfig` on that chat, whose harness stayed `mock`.

The `gpt-5.5`, `claude-opus-5-5` and `grok-4` labels on the fan rows are the same: `modelId` text in the mock script. `mk(..., model=...)` sets a label on a chat whose harness is `mock`.

### Findings

| # | Verdict | Fix | Measure |
|---|---|---|---|
| F1 | Fixed | `subagents_of` treats `answers = Nil` as no answer, `chat.rs` | Test `only_the_latest_prompt_s_spawns_are_recent`, through real `message()`: before, `old` true; after, false. Dev 64, one turn of three finished then a new one: `1 agent · Later agent · Working`, roster `1 of 1 working`, one doc watched, none after close |
| F2 | Fixed | `Pills.Row` filters as the Sidecar does. Stop gated on `session.shells_stoppable` (engine and device hold `background-tasks-v1`, gpui's `shells_stoppable`). The Sidecar's row Stop has the same gate: gpui's `summary.rs:884` does too | Red: `3 Running` for `2 Running`, Stop offered where it can't. Host test `a_shell_stops_only_where_engine_and_device_both_can`. Dev 64: `shells_stoppable` true, Stop shown |
| F3 | Fixed | `Detail` re-finds its run by id; state, Stop, tokens, elapsed follow; gone clears it | Red, then green: test `a drill-in follows its run` |
| F4 | Fixed | See below | Pressed on Dev 64, table below |
| F5 | Fixed | `wants` keeps each card's set in one window and sends the union. Host takes `{ session, task }` pairs. `pill-detail` has a holder | Red: `roster_watch:0` sent with the new card open. Dev 64: fan's roster then pill, docs `a1 a2 a3` before and 500 ms after |
| F6 | Fixed | Pills keep the `rpc` their own `on_connect` is given | Reproduced by putting the old read back and building: after `kill -9` of the engine, docs `[]`. Fixed: docs and tokens back, 135500 x 3. Both with the auto-close held off in a copy, since a killed mock turn closes the roster |
| F7 | Fixed | A fan's `open` closes on a chat move. Rows carry their chat, and `stop_run` and `open_row` use it, never `bind.id()` at click | Red: the roster came back with the chat. Dev 64: switch and back, no popup |
| F8 | Fixed | Each page keeps its own picks and words. `waiting_back` says `{ chosen, text }`, for a page answered in the thread | Red. Rust test `answering_goes_page_by_page_and_back_gives_what_the_page_held`. Same fix inline: `asks.luau` |
| F9 | Fixed | Nothing is cleared before the call; a failure pops only the page that failed. Inline too: it was silent (`quietly`) and lost the words | Red. Test `a failed answer keeps what was typed and says why`, which also sends twice. Rust `a_failed_send_keeps_the_pages_before...` |
| F10 | Half rejected | (a) **Rejected: gpui picks on a digit in this card too.** The review read `waiting.rs:497-525`, the Decision card. A question uses `render_ask_panel`, then `on_wizard_key` (`ask_pill.rs:445`, `composer.rs:12183-12192`): a bare digit picks while the field is empty, so `2 weeks` gives gpui option 2 and ` weeks` as well. Kept; only the modifier check was wrong, now none held. (b) Fixed: Enter is handled in the field alone | Pre, pick held, Tab to Back, Enter: `waiting_answer` sent. Final: `waiting_back`. A focused radio did not send even before. Also red: `ctrl+2` picked an option |
| F11 | Fixed | `publish_waiting` from the chat list. A removed chat's row goes. An archived chat stays in that list, so its row keeps its real title | Dev 64: title nil, then `Named 038` 800 ms after a rename. Rust `a_row_follows_the_chat_list` |
| F12 | Fixed | `fan_of` falls back to the row's tiles. `M.Fan` has no presence: one `AgentFan`, always a popover anchor | Dev 64: sidebar fan node `@61073` the same at 50 ms, 150 ms, 400 ms and 1.5 s after the click. Test `a fan stays through selecting its chat` |
| F13 | Fixed | The chat's brand mark goes in as `input.agent`, with `mark` added to the sidebar row; tile key is mark, else harness, as closed | Red: `agent` for `mock` |
| F14 | Fixed | One timer: `P.clock` returns `{ frame, now }` and passes down. Stops with its reason | Dev 64: shells detail open, 24 frames in 3.3 s, 1231 us script, against 32 frames and 1273 us closed: no added clock |
| F15 | Fixed | Rollback checks `w.request` | Rust test, second half |
| F16 | Fixed | One `Chats.pages` per chat; `Chats::answer` replaces both copies of the send. An inline answer marks the row answered | Dev 64: page 1 in the card, Open thread shows page 2; inline Enter, 0 rows at 250 ms. Rust test |
| F17 | Fixed | `Roster.lines` keeps a parent with its nested rows | Red |
| F18 | Fixed | `ds.pills.reasoning.*`, `ds.pills.untitled`, `ds.pills.why.*`, `ds.composer.secret_elsewhere` in both locales. The host's secret sentence is gone, so the card doesn't say it twice | Dev 64 in zh-Hans: `思考 超高`, `令牌`, `1 个中 1 个运行中`. Red for the untitled tab |
| F19 | Partly false, fixed anyway | The test now spans 200 frames, 3.33 s (a frame is 1/60 s, `testing.rs:447`) | The review said a 1 s clock usually lands outside. With a 1 s `ui.every` on the row, the **old** test also failed, `left: 1`: by phase, not by span. New test: `left: 4`, and no clock up to 3.3 s can hide |
| Old host | Fixed | `stop_run`, `M.answer` and Back toast when there's no promise | Red: test `a Stop that can't reach a host says so` |

### F4 pressed on Dev 64

| Press | Pre-fix | Final |
|---|---|---|
| Field focused, click pill, type `ab` | Field `""`, focus lost, popup holds it | Field `"ab"`, focused, roster still up |
| Esc, type | Field `""` | Field `"abcd"` |
| Esc, Enter | Roster reopens, Enter on the pill | Draft sends, roster stays shut |
| Waiting card, Esc, type | Field `""` | Field `"ef"` |
| Waiting card, Esc, Enter | Card reopens | Draft sends, card stays shut |

`type` is the app driver's "typed at the keyboard's focus". `key` carries no text: real text delivery after a forwarded key is not provable here, since CGEvent input does not reach Dev bundles.

**The roster and shells menu are no longer popovers.** A zgx popover holds a non-porous focus scope, so `el:focus()` on the composer is refused while it is open (`input.rs` 1974-1993). No option turns that off except `at_caret`. Luau could reach the behaviour, so per the landing order I did not touch the fork: both are in-window cards on `glass "surface"`, gpui's own `surface_bg`, closing on a press outside as gpui's `on_mouse_down_out`, through `press_outside` at the shell root, next to the sidebar's `peek_press_outside`. Shots `u17-ar-roster-dark`, `u17-ar-roster-light`, `u17-ar-detail-dark`, `u17-ar-shells-dark`.

The waiting card stays a popover: it takes the keyboard, as gpui's does, and gives it back on close unless a press outside took it (test `a press outside a card leaves the keyboard where the press put it`).

### Earlier claims corrected

- **"Old host: Stop on a delegate row gives the toast."** It was silent. Now true.
- **"Focus returns to the composer only after close."** Nothing did that. Now true, and the composer never loses it to the roster or shells menu.
- **"One 175 ms clock; a roster or shells menu adds one 1 s clock."** Each body had its own. Now one timer a row, and one for a fan's roster.
- **"Roster lists those at work, then Previous agents of this turn."** On the real host every spawn counted as recent. Now true.
- **"Watches close when the roster closes."** True for one card only. Now true across cards and reconnects.
- **"Back returns a page with its pick."** False for typed words. Now true.
- **"Gpui's shells pill replaces the Running tray."** The unfiltered list came across. Now shells alone.
- **Card placement in the first report:** "real popup" holds now for the waiting card and a fan's roster only.

### Performance after the fixes (Dev 64, mock)

Pre and final on one store, load 13 to 16. Pre ran last, so its store held 12 more running fan rows than final's: the sidebar row is a no-regression reading, not a gain.

| Case | Pre | Final |
|---|---|---|
| Sidebar, 60 wheel events, fan rows added, second pass, script | 130252 us, frame max 20307 us | 90783 us, frame max 13055 us |
| Typing with the roster open, 12 keys | Lost | Script 6948 us total, frame max 7528 us, call 1.8 ms p50 |
| 100 finished + 1 in the same turn, each open | 71 to 93 ms script, frame max 27-62 ms | 72 to 88 ms script, frame max 34-53 ms, load 9.9 |
| Same, at rest 6 s | 5740 us | 8026 us |

That heavy case is now only agents of the current turn: older ones no longer list or watch. It still opens 101 `WatchDocMessages`, as gpui would list them.

### For Reina's acceptance

1. **Digits in a question card, F10 (a).** Kept as gpui: a bare digit in an empty field picks an option, so an answer starting with a number loses its digit. The coordinator's line said Decision cards only; gpui's Ask panel does not do that. Your call if you want better than gpui here.
2. **A fan's roster stays a real popup,** since a sidebar or tab can't hold it in-window. A typed key closes it and the composer takes the keyboard. That one key is probably not typed; I could not prove either way.
3. **A native spawn naming its own model** still swaps its tile on selection: a closed chat says only a count, in its own provider. Three spawns on three models show one tile closed and three open. The node stays; the tiles are data arriving.
4. **The drill-in at the minimum window (560 high)** starts at y 17 in a test window. On a tall composer its head can run under the title strip. Esc still closes it.
5. **The roster and shells menu look:** in-window and in the pill's tone, no longer a popup window. Compare against gpui.

### Suites after the last edit

Full `zgx test ui` alone: 1138 passed, 2 failed, both on the known list (`a settings link (About's rows)`, `About says which Zeron this is`). `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`: passed. `cargo test --no-fail-fast --tests` from `apps/zgx`: bin 561 passed, 1 failed, 20 ignored; failures across targets are the known five exactly (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`). Run at load about 14 to 17. `zgx lint ui`: 0 errors, 7 warnings. `tools/i18n.py check`: 33 problems, as before, none naming the new keys.

### Files beyond the first report

Host: `apps/zgx/src/chat.rs`, `src/chat/pills.rs`, `src/sessions.rs`, `src/split_tests.rs`. UI also touched `screens/chat/asks.luau`, `screens/chat/typing.luau`, `screens/shell/init.luau`, `ds/composer_ask.luau`. The test fixture gained `test_usage`, `test_host_gone`, `test_answer_fails`, `test_fan` and a stub for `lanes.watch`.

### Not fixed, mention only

- The Sidecar's `stop_all` calls `all_tasks()`, unfiltered, so it stops non-shell tasks too. Gpui's `stop_all_background` takes stoppable agents and stoppable shells. U16's row; the earlier incidental note on it stands, and this gate is not on it.
- `hundred` still lists and watches 101 when all 100 finished in the current turn. Gpui lists them too.

### Folders left behind

Dev 64 and its engine are quit. `target/zgx-dev64` (786M, store about 1,250 mock chats), `target/macos-dev72`, and scratch under `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u17` (`pre`, `pretest`, `f6ui`, `exp`, `exp.old*`, `base`, `tree`, `fix`). The dcg guard blocks recursive deletes, so they stay for you to clear.
