# U25 report: Phase 3 tools

Base: HEAD `d04d57e` (U24 committed). Cloud, Linux, branch as checked out. I committed nothing and pushed nothing. A "zgx: work in progress (U25, cloud)" commit, `1e86586`, appeared at 00:48, mid-run, and took the tree as it stood then. It wasn't mine, presumably the Lead's checkpoint. Since then the only change is `ui/tests/chat_parity.test.luau`, which is in the working tree. No zgx fork change. No `crates/**` file changed. Mock only: no real model ran, no sign-in, no real screen driven, no network. The seven variables were unset for every test and run. No rustfmt of `apps/zgx`. `CARGO_INCREMENTAL=0` was never set.

The parts were worked in the brief's order, A rows before B:
1. right panel
2. files
3. terminal
4. review
5. browser
6. project actions
7. computer use, then the UI driver and settings

The first four have code and tests. Browser and project actions were read and left with reasons. Computer use was not started; a plan is on the Mac list (U25-M7).

## What was built, by part

### 1. Right panel

| Row / habit | What changed | Proven by | Layer |
|---|---|---|---|
| Running dot on a working child tab (A) | `screens/panel/init.luau` adds gpui's 7-point Working dot at the tab tile's corner (-1, -1), in `$zeron.status.working`. It shows on a side chat or subagent tab while `lane_tab.luau` `M.running` says so: a side chat whose child row is `working`, or a subagent whose spawn chip is `running`. The tab keeps its mark, as gpui's does | Luau `a lane's tab wears the Working dot on its badge while it runs, and loses it when done`. Rust `panel_rest_tests::a_lanes_tab_at_rest_with_its_working_dot_runs_no_script` | Luau, Rust |
| Child tab kind badge (A) | No change. Checked: every zgx tab icon already stands on the 20-point neutral tile, and a child's agent mark is `ds.AgentMark` in its brand ink. Differences from gpui: gpui washes only child tabs (0.08, mark 12); zgx's mark is 14 and every kind gets the tile. PARTIAL, U25-M2 | Read | - |
| Sidechat context line (B) | `lane_tab.luau` `context_of` adds gpui's `sidechat_context_line` words above a side chat's transcript: "Sidechat of {title} · source transcript copied as reference-only context", in both locales. A fork, an agent's thread and a split's pane get none | Luau `a side chat's tab names the chat it reads from above its transcript; a fork's doesn't` | Luau |
| Chat background under a chat pane (A, UNSURE) | Not settled. zgx draws a session's artwork as the card's picture in window coordinates (`frame.luau` `card_picture`). Whether it runs on under the panel is a shot: U25-M3 | - | - |
| Habit: the panel opens and closes without moving the transcript | No change was needed; the test is new. A 40-turn chat of long, wrapping replies is scrolled up. The panel eases open, then shut: after each, the reply in view stands at the same y | Luau `the panel opening and closing leaves the transcript where it was read: the line in view stays put` | Luau |
| Habit: tabs keep their state over a reload | Already proven by `tabs keep what they show across switches, sessions and a reload` and `a reload keeps the panel exactly as it was`. Falsified here (below) | Luau | Luau |

### 2. Files

| Row / habit | Result |
|---|---|
| Open at a line from a link (U24's) | Proven by `a file opened at a line shows with the caret on it…`. Falsified. |
| Search | Proven by `the filter finds files in folders not read yet`. Falsified. |
| Add to chat | Proven by `a row's menu adds the file, or each of the selection, to the chat`. Falsified. |
| Explorer footer: Subagents, Chats, running first, Completed/Failed, empty states, Show N more by 10 (A) | Left. zgx keeps the session's lanes on the panel home, as the sidebar's groups: its fold, its pager (5 first, then the whole list), the "+" and the S/K choices. gpui puts them in a footer under the file tree. A second list under the tree would be a second door to the same lanes, so the panel home is kept. The empty-state pills would be second doors to New side chat and Fork, which are already the home's own rows. |
| Double click on a side chat row: inline rename (A) | Tried and reverted. A click on a home row opens its tab, and the tab takes the home's place, so the double click has no row left to land on (the test's double click reached nothing). Rename stays in the row's menu (the sidebar's). |

### 3. Terminal

| Row / habit | What changed | Proven by | Layer |
|---|---|---|---|
| Typing goes to the terminal while it has focus | Already there (`a terminal opened or turned to takes the keyboard…`). Falsified here | Luau | Luau |
| Esc and ⌘ keys as gpui | New test. Escape reaches the terminal's program, and the keyboard stays in the terminal (gpui `route_key` sends 0x1b). ⌘ keys go to the app: ⌘K isn't typed, and ⌘W closes the tab. The stub mirrors zgx-terminal's contract (`view.rs` `key`: copy/paste chords, then encoded keys; ⌘ chords left to the app), read at the pinned rev | Luau `Escape in a terminal goes to its program and the keyboard stays there; ⌘ keys go to the app, ⌘W closing its tab` | Luau |
| A terminal's process survives switching chats | New test. Opened in chat-1, then chat-2 shown, then chat-1 again: the same engine terminal, never closed, ended or started again | Luau `a terminal's program goes on while another chat is shown…` | Luau |
| Selection auto staged as a composer quote (A) | See below | Luau `what's selected in a terminal rides the chat's next message as its own quote…`. Rust `annotation_tests::a_prompt_carries_its_annotations_as_zeron_writes_them`, extended with a terminal quote: byte-for-byte zeron_proto `with_quotes` | Luau, Rust |
| Idle at rest with a terminal and a file open | New test (below) | Rust `panel_rest_tests::the_panel_at_rest_with_a_terminal_and_a_file_open_runs_no_script` | Rust |

How the selection quote works:
- `screens/panel/terminal.luau` watches `term.selection`.
- `screens/chat/shared.luau` `set_terminal_quote` (gpui's) keeps one `terminal-selection` quote on the shown chat's composer. A new selection replaces it, and a cleared one removes it.
- `ds/quote.luau` `with_quotes` sends it under zeron_proto's `TERMINAL_HEADER`, after the plain selections.
- `outgoing.luau` carries the `terminal` flag.

PARTIAL: zgx core at the pinned rev exposes no selection to Luau. The change to make on the zgx fork is to add a tracked `selection` field to `crates/zgx-script/src/term.rs`, set from `crates/zgx-terminal/src/view.rs` as a drag selection ends or clears (gpui stages it on mouse-up). Until then the effect reads nil and stages nothing.

About the rest test: the panel and lanes fixtures settle their stand-in host on a 16 ms clock of their own (`ui/files_stub.luau` `ui.every(16)`), 187 calls in 180 frames, as at HEAD. So the test compares against that clock: with the terminal, the file and the dot, nothing runs past it.

### 4. Review

New host module `src/chat/review.rs` keeps a zeron_proto `ChatReview` per chat. It is gpui's own state model, so labels, tips, states and outcomes come from the same code.

Host actions:
- `review.watch`: adopts a running reviewer and loads the scope's counts (`GetCheckoutDiff`, with `ListBranches` for Branch).
- `review.scope`
- `review.start`: `StartReview`, then `apply_start`.
- `review.dismiss`
- `review.fix`: `take_fixable`, then `HandReviewFindings`. It hands the comments back to be staged.

When a run finishes:
- The chats watch calls `review::chats_changed`, which syncs the child's delegation.
- When `finished`, it reads `TaskStatus` once: `read_task_view`, then `apply_read`.
- Each chat's state is published to `review.chats`.
- `review.start` and `review.fix` are blocked in template previews (`plugins/preview.rs` BLOCKED).

UI: `screens/chat/review.luau`.
- **Chip**, beside the paperclip (`ds/composer.luau` `review` prop): Review +N −M, Reviewing (inert), N findings, No issues, Review again, Couldn't read findings, Review failed.
- **Menu**, on its caret or a secondary click: the scopes with counts, and "Review uncommitted" (proto `start_label`).
- **Findings card**, over the composer (`review_findings` prop): severity, title, place, body, state ("Fixed · abcdef1", "Open"…), reason, the outcome counts, Dismiss per finding, and Fix N remaining. Fix stages the comments on the composer, as a diff's comments are.

Proof:
- Rust `chat::review::tests::a_finished_review_reads_as_its_findings_each_with_how_it_was_settled`. It follows a run from start through Reviewing to a parsed findings block, with a delegation outcome: Bug "off by one" reads "Fixed · abcdef1", Nit reads "Open", the label is "1 finding", the action opens, and Fix reads "Fix 1 remaining".
- Luau `tests/review_chip.test.luau`, 4 tests, with the host stood in for by the fixture (`Review.host`):
  - the chip asks the host about its chat and shows nothing until the host says;
  - Review +12 −3 starts a review, and Reviewing is inert;
  - the scope pick and Review now go to the host;
  - the findings card's rows, Dismiss, and Fix staging `src/render.rs:42`.

Not run live: a real `StartReview` against the engine (see Not run).

### 5. Browser (left)

- **html_preview host (A).** gpui's `crates/ui/src/browser/preview_host.rs` is a windowless WKWebView (objc2), so it can't move to a crate. zgx needs a core change and a host watch. Plan U25-M6.
- **Inline browser rows (A).** They stay U23's (Mac proof U23-M1, M7).
- **Agent browser tool host and its rows (B).** These are native control over WKWebView (`automation.rs`, `control_host.rs`), registered as the computer host is. Left with computer use (U25-M6, M7).
- **Browser annotate rows.** The macOS overlay rows are Usage C. They were tagged left, not taken.

### 6. Project actions

Every A and B row was already HAVE. The two MISSING rows (live `WatchProjectActions`, the worktree setup action) are Usage `-`, not taken.

### 7. Computer use, UI driver, settings (left)

Computer use was not started; it comes last in the brief's order. Its gpui-free core looks movable and is planned in U25-M7: about 6,000 lines, with no `gpui` import, using libc only for `kill`, `getuid`, `O_NOFOLLOW` and `mkfifo`. Its rows (transcript cards, native hosts, Settings > Computer use) are tagged left with that plan.

UI driver rows are Usage O, not taken. Settings > Code review was not built: the chip runs the engine's default reviewer (`effective_reviewer`, else Auto).

## Tests and falsification

New and changed tests:
- **Luau `lanes_in_place`** (2 new): the dot, and the context line.
- **Luau `panel_shell`** (1 new): the transcript holding still.
- **Luau `panel_in_place`** (3 new): Esc and ⌘, the process surviving a chat switch, the terminal quote.
- **Luau `review_chip`** (new file, 4 tests).
- **Rust `panel_rest_tests`** (new file, 2 tests).
- **Rust `chat::review::tests`** (1 new).
- **Rust `annotation_tests`** (1 extended).

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| **Terminal focus rule** | terminal.luau's focuser not calling `term:focus()` | `a terminal opened or turned to takes the keyboard` :590; `Escape in a terminal…` :625 | yes |
| **Panel reload memory** | Panel, as it is made again, moving the session's active tab to its last | `tabs keep what they show across switches, sessions and a reload` :136 (and `a reload keeps the panel exactly as it was` :191) | yes |
| Transcript holds as the panel opens | ds/transcript `on_resize`'s reading-place settle switched off | `the panel opening and closing leaves the transcript…` :233, 449 for 353 | yes |
| Working dot | a subagent always running | `a lane's tab wears the Working dot…` :464 | yes |
| Context line | forks not left out | `a side chat's tab names the chat…` :477 | yes |
| ⌘W closes the terminal's tab | the panel's ⌘W branch off | `Escape in a terminal…` :638 | yes |
| Terminal survives a chat switch | the terminal view's cleanup ending its session | `a terminal's program goes on…` :300, `end:tab1` | yes |
| Open at a line | panel `open_file` ignoring `at` | `a file opened at a line…` :722 | yes |
| Add to chat | files' `on_add_to_chat` nil | `a row's menu adds the file…` :380 | yes |
| Search | the files search resource returning nothing | `the filter finds files…` :314 | yes |
| Review starts | the chip's `start` branch off | `the review button runs a review…` :31 | yes |
| Finding outcome shown | every state drawn "Open" | `done, the chip opens the findings…` :71 | yes |
| Idle at rest | a 100 ms `ui.every` in `M.running` | Rust `a_lanes_tab_at_rest…`: 217 for 187 | yes |

The Esc half of the Esc/⌘ test is held by zgx-terminal (core). The panel's own Escape rule runs only for what nothing took, and it bubbles, so no Luau change can preempt the terminal. That half was not falsified apart from the stub.

## Suite comparison

`/tmp/cloud/full.sh u25` (`/tmp/cloud/u25-compare.txt`) ran after the last code change but one, with no Dev running, on an incremental build.

- **UI:** 1273 passed, 18 failed.
  - **2 real new reds, now fixed:** `chat_parity` "the composer sits as far from the foot…" and "a sent prompt glides to the same place…". The side chat's new context line (gpui's, in flow above its transcript) takes 32 points, so its transcript's top inset read 70 for the page's 38. The test now takes that room out (`context_h`: the line plus its 8-point inset each side) where it asks about the top. "The last row's room above the composer", in a full transcript, is unchanged and still compared as it was. Both, and "Jump to latest floats…", pass alone after the change.
  - **6 new reds were "script exceeded its time budget"** at a fixture's mount (`session_tabs` 3, `pane_floor` 2, `plugin_settings` 1). `compare.sh` reran each alone and all passed.
  - **6 baseline reds passed this run** (5 `appearance_frame`, 1 `chat_actions`), as in U23 and U24.
  - The other reds are the baseline's.
- **Host** (`cargo test --no-fail-fast --tests`): 621 passed, 13 failed.
  - The one new red is `plugins::official::tests::zeron_v2_is_in_step_with_the_default`: the three v2 copies changed with their main files, and recording that is the Lead's `ZERON_V2_BLESS=1` (U25-M1).
  - The other 12 are the baseline's.
  - 621 passed is 3 more than U24's 618: the 3 new host tests. `annotation_tests` was extended, not added.
- **After the full run:** only `tests/chat_parity.test.luau` and `review.luau`'s header comment changed. Rerun after that:
  - the three parity tests;
  - the 4 `review_chip` tests, the 3 lanes tests and the 4 panel tests;
  - the host tests: `panel_rest`, `chat::review`, `annotation_tests` and `plugins::preview`, 16 passed.

Disk: the incremental build of the test binary added 1.6 GB under `apps/zgx/target/debug/incremental`, deleted after the last build, as allowed. 3.9 GB is free.

## crates files changed and Rust tests run on them

None. No crate was made: computer use, the one native host the brief would move, was not started (U25-M7). `cargo check -p zeron-ui` is not owed for U25.

## Rows left, with reasons

- **Right panel**:
  - Pane holding a chat paints the chat background (A, UNSURE): a shot, U25-M3.
  - Changes head review chip (B): the chip is the composer's, one door.
- **Files**: the explorer footer rows (A, six): the panel home is the one door (above). Double click rename (A): tried, no row to land on.
- **Terminal**:
  - Selection quote (A): PARTIAL, needs zgx core `term.selection`.
  - Drawer, footer button, scrollbar, copy flash, predicted echo, contrast, agent terminal and the rest: Usage C, not taken.
- **Review**:
  - Commit scope and its filter: not built.
  - Reviewer list, model and thinking: the engine's default runs.
  - Stop on hover: not built.
  - Settings > Code review: not built.
  - The live engine run: Mac, U25-M5.
- **Browser**:
  - html_preview (A): core plus host plan, U25-M6.
  - Agent browser host (B, seven rows): native, U25-M6 and M7.
  - Annotate macOS tools (C): not taken.
- **Computer use**: every row in the transcript cards, Native hosts and Settings sections. Not started; plan U25-M7.
- **UI driver**: Usage O, not taken.

## Defaults Reina should see at acceptance

1. **The lanes stay on the panel home**, not in a footer under the file tree. They are paged as the sidebar's groups (5, then all), not gpui's 10 a page. There are no empty-state pills; New side chat and Fork are the home's own rows.
2. **Every panel tab's icon has the 20-point tile**, not only a child's, and a child's mark is 14 (gpui 12).
3. **The review chip's findings open as a card over the composer**, not inline in Changes. Fix stages the findings as composer comments. With nothing reviewable (no counts yet), the chip doesn't show.
4. **The review chip runs the engine's default reviewer**: there is no reviewer, model or thinking pick in the menu yet.
5. **A terminal selection becomes the chat's quote at once** (gpui's rule), once zgx core reports it. Clearing the selection removes the quote.
6. **Double click on a side chat row in the home does nothing**; Rename is in its menu.

## Mac proof list

- **U25-M1 v2 bless.** `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` after reading the three v2 diffs. They are below; each copy got the same change as its main file.
- **U25-M2 tab dot and badge.**
  1. zgx Dev 60 (`zeron app launch --zgx --mock --n 60`) and gpui Dev 72, each with a mock chat that has a running subagent and a working side chat (the mock script's spawn).
  2. Open both lanes as panel tabs. Shot the strip in both themes: `shots/u25-m2-tabs-{dark,light}-{gpui,zgx}.png`.
  3. Sample the dot (gpui #2b7fff) and the tile's wash (gpui `wash(0.08)` on child tabs only).
  4. Check the mark size, 12 against 14, and say whether zgx's tile on every tab reads right.
  5. Let the subagent finish: the dot goes.
- **U25-M3 chat background under a side chat.** Set a picture as the chat background (Appearance). Open a side chat tab in the panel, then shot the window: does the artwork run on under the side chat as gpui's `right_chat_layer` does? Compare with gpui Dev 72 at 1400×900 and at 1100×800.
- **U25-M4 panel motion and terminal feel.**
  - In a long mock chat scrolled to the middle, open and close the panel (⌘E). The line read stays put through the tween; record `zeron app frames` during it.
  - Open a terminal tab: type at once, no click. Run `vim`, then Esc: vim leaves insert mode and the terminal keeps the keyboard. ⌘K and ⌘J go to the app.
  - Switch to another chat and back: the shell's history is there.
  - Idle `zeron app frames` over 10 s with the panel open, a terminal idle and a file open: must be 0, or the caret's blink only (compare with HEAD's build).
- **U25-M5 review, live, mock only.**
  1. Set the Code review default reviewer to the mock harness (`harness-prefs.json` `review`), so nothing real runs. Do not use Auto, which picks Claude Code or Codex.
  2. Use zgx Dev 60 on a mock chat whose project is a git repository with uncommitted changes.
  3. Expect: the chip "Review +N −M"; a click gives Reviewing; the pill shows the reviewer.
  4. Have the mock reviewer end with a ```` ```zeron-review ```` block of two findings (a `ZERON_MOCK_SCRIPT` turn).
  5. Expect: the chip "2 findings"; a click opens the card, with Bug and Nit, Open, the places.
  6. Fix 2 remaining: two comment chips on the composer. Send: the agent's `resolve_findings` marks one Fixed with a commit and one Skipped with a note, and the card says so.
  7. Dismiss one: it goes.
  8. Scope menu: Latest turn's counts, and the pick follows.
  9. Shot the chip and the card beside gpui's, sample the Bug and Risk inks (Risk "muted red, never yellow", Reina's pick), and compare the card's fill with gpui's card A.
- **U25-M6 html_preview and the agent browser, plan.**
  - On the zgx fork (`ReinaMacCredy/zgx`, `zeron-fork`): a windowless `ui.webview` that loads HTML at a width and gives back a PNG, the content height and the console (`crates/zgx-desktop`, WKWebView on macOS, WebKitGTK on Linux).
  - Then in zgx: `src/previews.rs` (or a new `src/html_preview.rs`) watches `WatchHtmlPreviewHost`. It answers each request with `RespondHtmlPreview`, after gpui's `preview_host.rs` (`CONSOLE_SCRIPT`, `MEASURE_SCRIPT`, `MAX_CAPTURE_HEIGHT`, `MAX_PNG_WIDTH` 1600, the `preview.zeron.invalid` origin).
  - The agent browser host (`browser/automation.rs`, `control_host.rs`, `control_admission.rs`) rides the computer host's registration (M7), with the panel's browser tabs as its targets.
- **U25-M7 computer use, the move plan.** Move these files from `crates/ui` into a new `crates/computer-host` (a root workspace member, a path dependency of apps/zgx under `cfg(target_os = "macos")`):
  - `crates/ui/src/computer/host.rs` and `host/{client,process,seams,support,tests}.rs`;
  - `runtime_ownership.rs`, `desktop_lifecycle.rs`, `cursor_preference.rs`;
  - `browser/control_admission.rs`.

  Fix the paths: `crate::computer::runtime_ownership` becomes `crate::runtime_ownership`, and `crate::browser::control_admission` becomes `crate::control_admission`. The dependencies are `async-trait`, `futures`, `serde_json`, `tokio`, `libc`, `zeron-proto` and `zeron-rpc`. Test with `cargo test -p zeron-computer-host` on Linux (`host/tests.rs` spawns stand-in drivers).

  Then, in this order:
  1. In `crates/ui/src/computer.rs`, replace the `host`, `runtime_ownership`, `desktop_lifecycle` and `cursor_preference` modules with `pub use zeron_computer_host::…`. Make `pub` what `native/*.rs`, `registration.rs` and `lib.rs:236` (`sweep_orphaned_cua_drivers`) use. Run `cargo check -p zeron-ui` on the Mac.
  2. Split the gpui-free half of `registration.rs` (`run_host_registration`, `serve`) into the crate.
  3. In zgx: install and register the desktop host on macOS (`DesktopHost` without `gpui::Global`), then the consent and foreground cards in ds/transcript_rows from zeron_proto `computer::presentation`, then Settings > Computer use.
- **U25-M8 upstream PRs.** None was named in the brief.

## Not run

- **Live Dev under Xvfb: not run.** The four parts' behaviour is proven in Luau and Rust; with the disk at 2.4 GB after the full run, and the review needing a mock-only reviewer config, the live checks went to the Mac list (U25-M4, M5). No Dev was launched, so none is left running.
- **A real `StartReview`:** the engine resolves a reviewer from the offered harnesses, which could be a real one, so it is M5 with a mock reviewer only.
- **Shots and colours:** all on the Mac list.

## Files touched

Host:
- `apps/zgx/src/chat.rs`: `mod review`, its install, `review::chats_changed()` in the chats watch.
- New `apps/zgx/src/chat/review.rs`: actions, state, a test.
- `apps/zgx/src/plugins/preview.rs`: `review.start`, `review.fix` blocked in previews.
- New `apps/zgx/src/panel_rest_tests.rs`.
- `apps/zgx/src/main.rs`: the test module.
- `apps/zgx/src/annotation_tests.rs`: the terminal quote.

UI:
- `ui/screens/panel/init.luau`: the dot.
- `ui/screens/chat/lane_tab.luau`: `M.running`, `context_of`, the context line.
- `ui/screens/panel/terminal.luau`: the selection watch.
- `ui/screens/chat/shared.luau`: `set_terminal_quote`.
- `ui/screens/chat/outgoing.luau`: the `terminal` flag.
- `ui/ds/quote.luau`: `TERMINAL_HEADER`.
- New `ui/screens/chat/review.luau`.
- `ui/ds/composer.luau`: the `review` and `review_findings` props.
- `ui/screens/chat/composer.luau`: the chip and the card.
- Locales: `ui/locales/en.json` and `zh-Hans.json`. Five strings, `chat.lane_tab.sidechat_of` and `chat.review.{scope,menu,dismiss,findings}`. `tools/i18n.py merge` was run and its `spend` reformat undone; `ds/locale_en.luau` is unchanged (no `ds.*` key).

Fixtures and tests:
- `ui/chat_fixture.luau`: `Review.host`, `review_{idle,busy,done}`, `stage_terminal`.
- `ui/panel_fixture.luau`: `term.selection`.
- New `ui/tests/review_chip.test.luau`.
- `ui/tests/lanes_in_place.test.luau`, `ui/tests/panel_in_place.test.luau`, `ui/tests/panel_shell.test.luau`, `ui/tests/chat_parity.test.luau` (`context_h`).

**v2 copies changed:**
- `ui/templates/zeron-v2/screens/panel/init.luau`: the dot.
- `ui/templates/zeron-v2/screens/chat/lane_tab.luau`: `M.running` and the context line (`data.split` there, as that copy has no `split` local).
- `ui/templates/zeron-v2/screens/chat/composer.luau`: the review chip and card.

The Lead blesses.

`.maestro`:
- this report;
- SURFACE-CHECKLIST: the rows above and the U25 tags on rows left, plus the top table (Transcript, Composer, Right side, Total).

crates: none.

Folders left:
- `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/head`: HEAD's UI tree, used to compare the rest counts.
- `/tmp/claude-0/*.bak`: falsification backups.
