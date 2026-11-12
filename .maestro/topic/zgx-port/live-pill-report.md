# Live pill (option B), zgx native: report

Worktree `.maestro/worktree/live-pill`, branch `live-pill` off `main` 52d87896d. Not merged (the Lead merges).

## Data: where each row comes from

- Asking / Plan ready: zgx already publishes every chat's pending ask_user and plan approval as `chat.waiting` (src/chat/pills.rs `waiting_value`), answered through `chat.waiting_answer` (screens/chat/waiting.luau `M.answer`): the same `respondInput` gpui's waiting card sends. A chat in `input` with no `chat.waiting` row (an ask not read yet, a computer consent) is an Asking row with Open only.
- Failed / Done / Working: `sessions.now.chats[].status` ("working", "waiting", "input", "failed", "done") from the engine's session rows (gpui's `ChatIndicator`), plus `started`, `model`, `running_subagents`, `working_side_chats`, `tasks.shells`, `preview`. "Waiting" (background work that will wake it) counts as working, as gpui's `outlives_turn` does.
- Retry: gpui's Resume sends `RESUME_PROMPT` ("Resume without asking to continue.", composer.rs `resume`); gpui's triage tray itself has only Open. zgx sends it through `chat.send` and marks the failure seen once the send is taken (a refused send keeps the row and toasts).
- Done since you left: the engine's `Completed` indicator (proto `indicator_from`): the chat's last message is newer than its `lastSeenAt` and the turn was not interrupted. Any look at the thread, Seen all, or Dismiss ends it. Observed: "Fix flaky test" left Done at 15:13:22.016Z, the same instant as "Finish soon", the moment of my Seen all click; a quick turn ("Fix the flaky e2e", c-flaky3) had `lastSeenAt` 7.7 s after its last message, set by something in zgx I did not trace (the pill calls `seen` only on Dismiss, a taken Retry and Seen all, none clicked then).
- Dismiss / Seen all: `sessions.seen(id)`, the engine's seen marks.
- Usage line: rail.luau's live accounts (`agents.on_device`), exported as `rail.live_accounts` / `rail.most_used`.
- Current tool line and a failed run's error: no session field carries them (gpui's tray shows project + background ring instead). Ported from the doc watch the roster already runs: src/chat/pills.rs now also publishes `doing` (the newest assistant entry's last tool, as the transcript's row words it: "Ran cargo test") and `error` (its last error part) per watched doc in `chat.roster_usage`. The tray asks for the docs of working and failed threads only while it is open, through the same `wants` union the roster uses (moved from screens/chat/pills.luau into its owner, screens/chat/store.luau, as `store.want_docs` / `store.want_shells`, so the two never clobber each other's set).
- Left out on purpose: gpui's `Decision` rows (Supervisor, out of the port) and `Task` rows (Not sent / Ready to review; zgx's Inbox lists them, and Tasks is being trimmed). Say if Task rows should join Needs you.

## What changed (commits on `live-pill`)

1. `f9b2cf6ae` ds lift: `ds/mark_stack.luau` holds the Updates button's stack (20 tiles, step 15, crescent cut 2.5, mark 11 nudged 2) and its 28-high shell (radius lg, `$hover`, open `$zeron.selected.flat.bg`); Updates wears it, ids kept (`updates-button`, `updates-mark-N`).
2. `59bee6aa5` session tabs (its own commit, so the Lead can drop or reconcile it against chrome-parity): see "Found on the way".
3. `3856422f7` the pill:
   - `screens/shell/live_pill.luau` (new): pill, tray, ⌘I command, finish moment.
   - `screens/shell/title_bar.luau`: one `ui.show(live_pill.shown, live_pill.Button {})` line before Updates' (and its require).
   - `screens/shell/keys.luau`: `shell.toggle_tray` ⌘I ("Needs you and running", gpui's `ToggleTray` `mod-i`), `elsewhere`.
   - `screens/shell/rail.luau`: two exports. `screens/chat/store.luau` / `pills.luau`: the `wants` move.
   - `screens/chat/store.luau`: `model_label(harness, model)`, the catalog lookup chat/shared.luau and sidecar.luau each had a copy of (both now call it); a working row names its model by it, falling back to the id (the mock Dev's chats carry bare ids such as `claude-opus-4-5`, which the mock catalog doesn't list).
   - `src/chat/pills.rs`: `doing` / `error`, Rust test `a_doc_says_the_tool_it_is_on_and_why_it_stopped`.
   - Locales `shell.live.*` and the key's title in `en` and `zh-Hans` (the i18n tool's `spend` reformat undone).
   - Tests: `ui/tests/live_pill.test.luau` + `ui/live_pill_fixture.luau` (4 tests), `ui/tests/panel_corner.test.luau` (gap measured to the bar's first control).
   - `ds/mark_stack.luau`: comments trimmed, the marks' black ink as `ui.raw` (the design lint flags it now it lives in ds).
4. `4b83c9ed8` the doc watch words the current tool only when the last tool part changes, not on every streamed frame (`cargo test --bin zeron-zgx -- pills::tests` 9 passed). The Dev ran the build before this commit; the published words are the same.
5. `88e55bdb9` host tests with the pill in the shell fixture: `ui/shell_fixture.luau`, `src/popups_tests.rs`, `src/shell_tests.rs`, `src/window_buttons_tests.rs` (see "Found on the way").

`git diff main...live-pill` is what the branch changes; a plain `git diff main` also shows main's own later commits (`shell_in_place.test.luau`, `solid_text.test.luau` and others), which are not this branch's.

## Proof

Dev 71: `zeron-zgx` debug built in the worktree, `ZERON_ZGX_UI` = the worktree's ui (hot reload), engine `ZERON_HARNESS=mock` + `ZERON_MOCK_SCRIPT=.maestro/topic/zgx-port/live-pill/mock-script.json` (checked with `ps -E`), dead edge `127.0.0.1:9`, root `target/zgx-dev71` in the worktree, port 49871. Never signed in, no onboarding shown. Chats seeded with `rpc_probe` (`Mutate createChat` with `harness: mock` and a model label that picks the mark, `QueueCommand run`); every chat is mock. Shots in `.maestro/topic/zgx-port/shots/live-pill/zgx/` (`*-window.png` the window, `*-pill.png` the bar's right end at 2x, `*-tray.png` the tray's own popup window via popcap).

| What | Result | Shots |
| --- | --- | --- |
| Every state at once: asking, plan ready, failed (with the run's error), working with a child agent ("1 agent"), working, done | pill: 3 marks (needs first), count chip, working ring; tray groups Needs you / Working / Done since you left | `light-20-full-pill-pill`, `light-21-full-tray-tray`, `dark-20-full-pill-pill`, `dark-21-full-tray-tray`; mockup `../../live-pill-native/{light,dark}/01-pill-*.png` |
| Finish moment ("Finish soon", 25 s mock run, not the viewed chat) | its mark comes to the front (OpenAI over the mock glyph), glyph a green check, back to the ring after 3 s | `dark-07-pill-before-finish`, `dark-08-pill-finish-working`, `dark-09-finish-moment`, `dark-09b-finish-moment`, `dark-10-after-finish` (`-pill.png`) |
| Answer in place | light: "Docs for the new API" 3.1 → the doc holds `answers [{q1, ["3.1"]}]` and the mock's "You chose: 3.1"; dark: "Docs for the SDK" 3.0 → "You chose: 3.0". Row moves to Working | `light-03…06`, `dark-03…06` |
| Approve a plan | "Migrate DB schema" → `answers [{q, ["Yes"]}]`, mock "Approved, starting." | `dark-11`, `dark-12` |
| Retry a failed run | "Nightly import" → the doc gets "Resume without asking to continue." once and the mock's "Resuming the import."; opened afterwards (⌘K), its transcript reads "Importing.", one "Resumed" hint row, "Resuming the import.", no sending or failed row; the chat open at the time (c-db2) kept its own transcript | `dark-12` (the window shot of the retried thread, `dark-14`, is stale: the display had slept, see below) |
| Dismiss, Seen all | the row leaves; Seen all clears Done and hides itself | (driver checks) |
| Row click | opens that thread, closes the tray; the thread then reads "· viewing" | `dark-13-viewing` |
| Esc | with an answer expanded: collapses it, tray stays; again: closes | (driver checks) |
| ⌘I | opens from the window; closes from inside the tray once the tray holds the keys (the popup is its own window, so the panel's `on_key` handles it, not the menu command) | (driver checks) |
| Lead's finding: expanded row's pills collided with the row's edge | fixed: an answerable row and its options are one block (`#live-item-<id>`), one `$hover` wash and radius over both, held while expanded with the pointer away, pills at 52 from the block's edge (row inset 12 + tile 28 + gap 12), 2 above, 10 below, no negative margin; the block's height eases (`layout = "height"`, 180 ms), the pills fade in | hovered `dark-02-ask-hover-tray`; expanded `{light,dark}-03-expanded-tray`; pointer away `{light,dark}-04-expanded-pointer-away-tray`; collapsing `{light,dark}-05-answer-collapsing-tray`; after `{light,dark}-06-answered-tray` |
| Updates unchanged by the lift | the Updates region differs from main's updates.luau (hot-swapped on the same Dev) only in the 22 px where the live pill's ring turns | `updates-before-lift-dark.png`, `updates-after-lift-dark.png` |

Idle cost (`zeron app mark` + `frames since`, 10 s each):

| State | Frames | Script runs | Runs in live_pill / mark_stack |
| --- | --- | --- | --- |
| needs only (nothing working), tray closed | 0 | 0 | 0 |
| needs only, tray open | 0 | 0 | 0 |
| one working thread, tray closed | 242 | 21 (sidebar's elapsed labels) | 0 |
| one working thread, tray open | 480 | 21 | 0 |

With work running, frames are paint-only rings ("no writes → 0 runs"); none of the script runs came from live_pill or mark_stack. Open vs closed with work running: 480 vs 242 frames; I did not isolate where the extra frames come from (likely the tray row's ring, `status.Spinner`, but not measured with it removed), and no baseline at the previous commit was taken: the Mac's display slept before I got to it and every later `frames` read 0. The elapsed tick is one text binding per working row: the node keeps its id (`@3711` read "26s", "27s", "28s"), the list is not rebuilt each second.

## Checks

- Rust: `cargo test --bin zeron-zgx -- pills::tests` 9 passed (the new one included).
- Luau: the 4 live-pill tests pass; falsified (answer values dropped → "answers in place" fails; finish detection off → "a thread that finishes" fails), restored.
- `zgx lint ui`: 10 warnings before, 10 after, none in files touched.
- Full `zgx test ui` at `4b83c9ed8`: 1546 passed, 0 failed (main 1542 + the 4 new). The run before the session_tabs and panel_corner fixes: 1539 passed, 3 failed (those three).
- Host `cargo test --no-fail-fast --tests` at `4b83c9ed8`: the other targets red only where expected (`full_screen_titlebar` the controls-slide test, `leftovers` `no_debugging_left_in_src` / `no_debugging_left_in_ui`, `reload`). `--bin zeron-zgx`: 755 passed, 5 failed: the known `fit_tests::a_window_resize_moves_everything_one_way` plus four the pill caused (`hit_sweep_tests::every_control_takes_the_pointer_where_it_is_drawn`, `popups_tests::a_modal_opening_closes_the_popups_and_draws_over_them`, `shell_tests::the_title_bar_moves_the_window_across_its_width`, `window_buttons_tests::beside_windows_caption_buttons_zerons_controls_start_at_the_left_on_their_line`). Proven to be the pill's: with its title-bar line removed, the popups test passed.
- At `88e55bdb9`: `--bin zeron-zgx` 759 passed, 1 failed (only `fit_tests::a_window_resize_moves_everything_one_way`), no runtime errors in the log. `zgx test ui` 1546 passed, 0 failed. `zgx lint ui` 0 errors, 10 warnings, none in touched files. Falsified the new popups `showing`: with `#palette-search` at opacity 0 the test fails at "the palette opened"; restored, it passes. The integration targets that mount `shell_fixture.luau` (`archived_list`, `full_screen_titlebar`, `pointer_cursor`, `sidebar_row_ink`) were rerun at `88e55bdb9`: 6 passed, 1 failed (the known `the_controls_slide_to_the_lights_place_in_full_screen_and_back`), no runtime errors. The remaining targets (`leftovers`, `reload` and the rest) were not rerun: they don't mount the fixture, and the commit changes only the fixture and three bin test files.

## Differences from the mockup (option B)

1. Count chip and ask tone: `$zeron.status.connecting` (palette blue.600 light, blue.400 dark). Light has no `$info` of its own (it resolves to the accent, which would make ask and working one colour). Sampled chip: dark (116,172,254) vs mockup (95,164,248); light (51,117,212) vs (37,99,234). Working tone `$accent` (#7a55c4 / #9277b0), the mockup's own values.
2. The pill's glyph is zgx's working ring (`status.StatusIcon working`, the one Updates wears, in `$zeron.status.working` = secondary text), not the mockup's arc; a row's ring is `status.Spinner` in `$accent`.
3. Marks: each provider once (gpui's `pill_marks`); the mockup draws one per thread. Same picture when the threads' providers differ.
4. Tool line words: the transcript's past tense ("Ran cargo test", "Read invoice.rs"); the mockup says it in the present ("Chạy cargo test"). zgx has no present-tense wording to reuse.
5. Done time: `locale.ago` ("just now", "2 minutes ago"), not "2m 01s ago".
6. Footer: provider usage shows only for providers with a live account; the mock Dev is never signed in, so only "Background shells 0" shows. Not proven with real usage.
7. Head always says "N working · M need you", zeros included, as the mockup's text does.
8. Retry wears the secondary wash (as the mockup's Thử lại), Open/View/Dismiss are quiet words, Answer/Approve solid.
9. Asking rows whose question can't be answered from a pill (multi-select, free text only, secret, several pages left aside: a page at a time works) get Open only.
10. The tray lines up with the pill's end (popover `align = "end"`), the mockup's stands a little further right.
11. Lead's finding above (expanded row as one block): new, the mockup changed the same way.
12. Status dot ring on the tile uses `$zeron.popup.solid`; on a see-through popup it shows as a solid ring.
13. Model on a working row: the catalog's name ("Opus 4.5") where the catalog lists the model; the mock Dev's shots show bare ids (`claude-opus-4-5`, `gpt-5.5`) because the mock catalog doesn't list those labels. The mockup shows short names ("opus").
14. Hover on a plain row (failed, plan, working, done) washes the row; an answerable ask row's wash covers the row and its options together (item 11).

## Found on the way

- `session_tabs.luau` (chrome-parity's file; one line changed at 914 plus a why line, away from its hunks at 921+): the tab showing was scrolled into view before the tabs were laid out that wide; the scroll clamped the offset back to 0 and nothing ran the effect again. It showed in `session_tabs.test.luau` "the panel opening keeps the tab showing" as soon as the pill took room in the bar (any title bar control appearing would do the same). The effect now clamps the offset to the laid-out width too and follows `content.width`, so it goes on as the tabs widen and never waits on a width that doesn't come. Falsified: without it, that test fails (the run before the fix: 1539 passed, 3 failed: this and the two panel_corner tests).
- Host tests that mount `ui/shell_fixture.luau` (the fixture's chats include working and waiting ones, so the pill shows there):
  - The fixture stubs every function in the chat store to a no-op. `want_docs` / `want_shells` moved into the store, so they returned nil and the tray's effect (and pills.luau's) called nil: `live_pill.luau:617: attempt to call a nil value`, 15 times across the suite. The fixture now leaves those two live; they only gather, and the host calls they end in (`roster_watch`, `shell_watch`) stay stubbed.
  - `shell_tests::the_title_bar_moves_the_window_across_its_width` and `window_buttons_tests::beside_windows_caption_buttons_zerons_controls_start_at_the_left_on_their_line` list the bar's controls a press may land on; the pill is one now (`#live-pill` added to `BAR` and to the caption-line boxes).
  - `popups_tests::a_modal_opening_closes_the_popups_and_draws_over_them` failed "the palette opened" though the palette was open: its `showing` read `app.tree()`, whose text stops at 200 lines ("… 91 more"), and the pill's nodes pushed `#palette-search` past it (found with a scratch Luau probe: with the pill the line is cut, without it the line reads `focused`). `showing` now asks the node through `zgx_script::driver::shows`, the same check the tree's "hidden" mark uses, with no budget. The old helper also passed "the branch list closed" vacuously once the list's line fell past the budget.
- `panel_corner.test.luau` measured Expand's gap to the Panel toggle; Expand stands off the bar's first control (page.luau offsets it by the actions' width), which is the pill when it shows. The test now measures to the bar's first control.
- Driver: after the tray opens from a pill click, `zeron app key cmd+i` lands in the main window, where the open popover keeps the menu command from running; it closes only once the tray holds the keys (a click in it). A real keypress was not tried (CGEvent input does not reach Dev bundles).
- popcap stopped finding the Dev's windows late in the run ("no windows for pid") and `frames` read 0 with rings turning: the display had slept. The light hover-only shot could not be retaken (the stale one was deleted); hover is shown in dark (`dark-02-ask-hover-tray`) and in light after an answer (`light-05/06`, the pointer resting on the next row).

## Left behind

- Dev 71 quit by pid (app 2850 killed, its engine exited with it); its folder `.maestro/worktree/live-pill/target/zgx-dev71` stays (data, home, engine copy).
- Scratch scripts: scratchpad `lp/` (`dev71.sh`, `rpc.sh`, `seed.sh`, `shot.sh`, `frames.sh`, `za.sh`). Mock script kept at `.maestro/topic/zgx-port/live-pill/mock-script.json`.
- `~/.zeron`: the first Dev 71 run wrote `~/.zeron/run/ui-2850.json`. My launch script caused it, not the app; see "Round 2", item 3.
- Disk: free space fell to 9.64 GiB during the host-test fixes while other worktrees built (my cargo had been stopped by a watchdog at 9.79); I built nothing more until it came back (22 GiB).
- `.maestro/worktree/live-pill/apps/zgx/target` (34G by `du`, mostly APFS clones; gitignored) is mine: the first Dev 71 binary was built there, without `CARGO_TARGET_DIR`. Round 2's Dev binary and all test builds use the worktree root's `target/`. It goes with the worktree.
- Idle budget: see "Round 2", item 2.
- v2 templates: none of the files touched has a copy under `apps/zgx/ui/templates/zeron-v2/`.

## Round 2 (the Lead's follow-ups)

1. **main merged** (`909250c63`, chrome-parity's option A strip and 33f3c7baf). One conflict, in `src/window_buttons_tests.rs`: kept chrome-parity's `PAST_NEW_TAB = 22` (its 10 before the first tab) and my `LIVE` box among the caption-line controls. `session_tabs.luau` merged clean. My clamp line (59bee6aa5) is still needed on chrome-parity's strip: with it replaced by main's line, `session_tabs.test.luau` "the panel opening keeps the tab showing in view as the strip narrows" fails (`expected false to be true`, line 42); restored, it passes. Kept.
2. **Tray open ≈ 2x frames.** Cause: the working row's `status.Spinner`. Every working ring in zgx is ds/status.luau `ring`, an anime loop on a shader, 30 fps for a 3.9 s run then a 0.9 s rest, about 24 frames a second, paint-only. The pill's own ring is one; the tray is a popup window of its own, so a ring in a tray row turns that window over at its own 24 fps as well. Round 1's numbers match: 242 frames in 10 s closed (the pill's ring alone), 480 open (two rings), every frame "no writes → 0 runs". The row's ring is now the still `status-working` glyph in the accent; the row's elapsed text ticks once a second from the tray's `ui.every(1000)`, and the pill's ring still turns.
   Proof on Dev 71 (tray open, one working thread plus others, 10 s each, alternating the row's glyph by hot reload, only runs where the frames waited on the display, i.e. the window was on screen): still glyph 259 and 259 frames, old spinner 480 and 480; script runs 10 in every run (the 1 s tick), none from live_pill or mark_stack. 259 is the pill's own ring (round 1: 242 closed) plus the ticks. A clean closed run on screen could not be taken in round 2: with the tray closed the Dev window read as hidden (10 frames, no display waits) on every try, as Reina's screen changed under it. Frame counts: scratchpad `lp/frames-r2d-*.txt`.
3. **`~/.zeron/run/ui-<pid>.json`**: not an app fault; my launch script asked for it. `apps/zgx/src/app_api.rs:46-47` (`write`) puts the UI-driver descriptor in `run_dir()` (`crates/proto/src/ui_driver.rs:115`, `$HOME/.zeron/run`, so the Dev's own HOME, `target/zgx-dev71/home/.zeron/run`) and also in `ZERON_ZGX_SHELL_RUN_DIR` when that smoke switch is set (`src/dev.rs:31-32`: "as a Dev's `HOME` isn't the shell's"). My `dev71.sh` set it to `~/.zeron/run` so the shell's `zeron app` would find the Dev. No code change. Round 2's launch drops the switch and runs `zeron app` with `HOME` set to the Dev's home, which finds it there: checked, `ui-64092.json` only under `target/zgx-dev71/home/.zeron/run`, nothing new in `~/.zeron/run`. For the next Dev brief: leave `ZERON_ZGX_SHELL_RUN_DIR` unset and point the driver's `HOME` at the Dev's.
4. **Row lines end in "…"**: the row's line (the question, the plan line, the error, the tool line) is `ui.text { truncate = true }` instead of `ds.FadeText`. Names stay on FadeText (the Lead's ask named the lines). Note: `ds/fade_text.luau`'s header calls a fade "the design system's one way to truncate ... never cut to '…'", while `truncate = true` is used 114 times across screens and ds; this follows the Lead's ask. Tree check on Dev 71: the failed row's "Usage limit reached for this account" sits at 170 wide beside Dismiss/Retry, the working rows' at 223-235.

Round 2 commits: `909250c63` (merge of main), `a877499c7` (still glyph on working tray rows), `e881fea48` (row lines end in "…").

Round 2 checks (on the working tree that became `e881fea48`, merge included):
- `zgx test ui`: 1546 passed, 0 failed. I hot-swapped `live_pill.luau` during that run for the frame proof, so the live-pill tests were rerun on the committed file afterwards: "the tray" 7 passed, "pill" 40 passed.
- `zgx lint ui`: 0 errors, 5 warnings (main's 33f3c7baf took 5 away), none in files I touched.
- Host `--bin zeron-zgx`: 758 passed, 2 failed: the known `fit_tests::a_window_resize_moves_everything_one_way`, and `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, which is main's: "The default's [\"ds/tokens.luau\"] changed since Zeron v2 was last brought in step with it". `ds/tokens.luau` was last changed by main's 33f3c7baf; the branch's `tokens.luau`, `templates/zeron-v2/` and `src/plugins` equal main's (`git diff main HEAD` on them is empty). It needs that change brought to v2 or blessed (`ZERON_V2_BLESS=1`); I left it for its owner.
- Integration targets on the shell fixture (`archived_list`, `full_screen_titlebar`, `pointer_cursor`, `sidebar_row_ink`): 6 passed, 1 failed (the known controls-slide test).
- Disk stayed above 18 GiB; `scripts/gc-target.sh` before each build.

Round 2 shots, on the merged UI (Dev 71 relaunched from the worktree's `target/debug/zeron-zgx`, mock engine, own HOME, never signed in, quit by pid: app 64092, then its engine 64235, which ignored SIGTERM for 25 s and was killed):
- Pill on chrome-parity's strip: `light-32-merged-pill-pill.png`, `dark-32-merged-pill-pill.png` (with `-window.png`).
- Tray, every state but Done, with the ellipses: `light-30-merged-tray-tray.png`, `dark-30-merged-tray-tray.png`.
- Answer expanded as one block: `light-31-merged-expanded-tray.png`, `dark-31-merged-expanded-tray.png`.
- Not re-shot: the Done row and the finish moment ("Finish soon" ended while I was measuring and its row was not up when shooting), and an answer landing (round 1's `*-03..06` stand; nothing on that path changed).

New differences from the mockup:
15. Working tray rows show the still `status-working` glyph (a dashed ring) in the accent, not a turning spinner: a turning one costs the tray's window ~24 frames a second.
16. Row lines end in "…" (the Lead's ask); the mockup fades. Names still fade.
