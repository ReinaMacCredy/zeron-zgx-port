# U24 report: 2j the rest of the transcript

Base: HEAD `939e4a4` (U23 committed). Cloud, Linux, branch as checked out. Working tree only, nothing committed, no push, no zgx fork change, no `crates/**` change. Mock only: no real model ran, no Haiku or Luna, no sign-in. The seven variables were unset for every test and launch.

The brief's sections were read MISSING and PARTIAL rows first, A before B. The checklist had gone stale: a good part of this region had been built before (4ebecbd, U20 to U23) and still read MISSING. Those rows were checked against the code, and their cells now say "(verified U24)" with the evidence. The region's count row was stale too (87/35/110/5 against an actual 115/41/76/5 at HEAD), so it was recounted.

## What was built, by section

### Markdown: file links that open the file at its line (A)

| Row | What changed | Proven by | Layer |
|---|---|---|---|
| Inline code naming a real file becomes a link | New `src/chat/code_links.rs`, gpui's `inline_code_links.rs` for the chat's own folder. It handles a code span naming a file there, with `:12`, `:12:5`, `#L12` or `#L12C5`. A folder span (`docs/`) becomes context for a later bare name. Two different files of one name show as many folders as tell them apart. Fences, indented code, a link's own code and URLs stay code. A span is rewritten as `[name](relative/path:12)`, so it rides the existing resolver and opener. It runs on settled replies only, of a chat on this device only (`build_context` sets the root; another device's files are never probed) | Rust `a_code_span_naming_a_file_in_the_folder_becomes_its_link` | Rust |
| Trailing file glyph | `ds/markdown` puts gpui's 12-point `arrow-up-right`, 4 in and faint, after every link the chat's panel opens (`file_link`, from screens/chat/session over `FileLinks.resolve`). A link outside the folder, a web link and a mention get none | Luau `kinds: a resolved file link has its trailing glyph…`: two glyphs, for parse.rs and main.rs, none for `/etc/hosts.conf` and the web link | Luau |
| Paragraph of one file link as a file row | `ds/markdown` `sole_file` (gpui's `sole_file_reference`) draws the 20-point well and the file's 14-point icon. A bare file name whose icon is not the generic one (`Cargo.toml`) gets the row too, inert. `version 1.2` stays words | Same test | Luau |
| Click opens at its line | Was there. The fixture's panel stub now records the line (`open_file:s2:src/parse.rs@12`) | Luau `kinds: a file link opens its file at its line…` | Luau |

### User message row (A)

- **Thread mention chip with its brand mark.** `ds/markdown` `mention_chip` takes the chat's agent mark. It comes from the transcript's `chat_of`, through `ds/mark`'s new `glyph`, a mono mark in the text's ink. A chat that isn't listed, or a registry agent, keeps the chat glyph. `ds/mark` now returns a callable table, so `Mark { … }` works as before. Inline span icons don't show in the test tree, so the mark goes to the Mac list (M9).
- **Sent pasted-text pill.** The sent row's chip already opened the viewer. U24 added a test for it.
- **A steer in a long chat.** Proven by the habit test below.

### Hover strip (habit: keyboard reachable)

Focus coming into a message (a link, a tool row, a card's button) shows its lane, as the pointer does. Its Copy is then the next Tab stop, so the strip is reachable without the pointer. This is `on_focus` on the message column. gpui has no keyboard way to the strip. `transcript_focus_scroll`'s walk now counts 27 stops, up from 25: two Copy stops, each clear of both bands.

### Tool rows by kind and their parts (A, B)

`src/chat.rs` `tool_row` now reads zeron_proto's `ToolCall` for:
- **MCP:** zeron's own tools take their action's label (`tools::action_label`, "zeron.device_screenshot"). Another server keeps its tool's name. The glyph is `widget`, and an unknown tool takes it too, as gpui's does. Live, though, the doc carries no input for these (see Live Dev), so the label shows only where a call's input reaches the app.
- **Wait for agents:** kind `wait`, "Waited for agents", the bot glyph.
- **Skill:** kind `skill`, "Used <name>". The name is in gpui's branch ink (#c4b4ff dark, #7f22fe light), and a click on it opens its SKILL.md.
- **Advisor:** "Advisor", the chat glyph.
- **Cloud setup:** "Cloud" with its name, and the cloud or git-branch glyph. A group of only setup steps reads zeron_proto's `tool_group_summary` ("Set up the Cloud machine").
- **Todo:** "N/M done" on the row.
- **Patch:** "Patched", with its file, or "workspace".

Tool row parts:
- **A file name opens the file without toggling the row.** A read's, write's, edit's or skill's row carries `path`, and a click on its name (`.tool-target`) opens it through the transcript's `open_link`. A row without a file still toggles from its words: only a name that opens takes the click.
- **Image previews in an opened row.** New `src/chat/tool_images.rs` is gpui's `image_paths`:
  - it takes the file a tool read or wrote, and image paths in its command, its input JSON and its output;
  - at most four;
  - no UNC or device path, no URL, no glob;
  - relative paths are joined to the chat's folder.

  `ds/activity` shows them under the opened row as reply pictures (ds/reply_picture: loading, unavailable, right-click menu), and they open together in the lightbox.

Proven by:
- Rust `tool_rows_by_kind_question_secret_and_claude_rows_carry_what_gpui_draws` and `a_tools_pictures_are_the_image_files_it_touched_at_most_four`.
- Luau `kinds: a tool row's file name opens the file without folding the row…`, `kinds: a tool row without a file still opens…` and `kinds: a tool row opened shows the pictures it touched…`.

### Error and question rows (A, B)

- **Question record.** The `input` line now carries `outcome` and `answers`, from zeron_proto `input_outcome`. New `ds/transcript_rows` `Question` is gpui's `input_chip`:
  - a 34-point row with a 20-point tile;
  - "Question" and `label → answer`, or "N questions" with a 22-point line each, indented 28;
  - a skipped answer is quiet;
  - while it waits, "Awaiting your answer…".
- **Error chip.** An `error` part is now a line `error` (`error_block`), drawn as gpui's chip: a danger-washed tile, "Error", and the message wrapped whole. An error that signing in fixes (zeron_proto `provider_problem`) reads "Signed out" or "Limit reached" and has Log in, which opens Settings > Providers.

### Secret card (B)

The `secret` line carries the request, reason, placeholder and status (zeron_proto `secret_status`; pending on a settled reply is Cancelled, as gpui's is). New `ds/transcript_rows` `Secret` is gpui's card:
- "Asking for a secret", then the card: label, reason, the masked field (ds/text_field `password`, with the question's placeholder), Save securely;
- the kept-out note, or the failure in its place, and Decline;
- settled, one row with the shield and how it went, "Secret saved" in success.

The new host action `chat.answer_secret` sends `AnswerSecret` with the secret, or with none to decline. `store.answer_secret` calls it. The composer's ask still declines too.

### Claude cards (A)

`system_row` hands the whole `CommandCard` (`card_value`) and the config summary's parts. New `ds/transcript_rows` `ClaudeCard`:
- **Only in the terminal:** the dashed "/status only runs in Claude Code's terminal." row (zeron_proto `terminal_only`).
- **Pending:** spinner, the command, "Running in Claude Code…", and the seconds, ticking once a second (`ui.every`, only while it shows). Past gpui's STALE_PENDING_MS (120 s), the card turns into "No answer came back from Claude Code."
- **/model:** "Model · Claude Code", the chosen model's pill, and a chip for each model, with the chat's live model lit (else the card's). A pick is `store.configure` model. Then the footnote.
- **Generic answer:** the command, "Claude Code · command output", Copy as Markdown (its check for 1.2 s), the text in mono with a 260 cap, and gpui's local footnote. An error is drawn in warning.

`ConfigSummary` is the settings glyph and the summary.

### Find in chat (habit: finds words in every new row kind)

`ds/transcript_rows` `texts` names each new row's words under a key: lines, questions (each answer line), the secret card (status, label, reason), errors, Claude Code's cards (command, output) and the config summary. `screens/chat/find` reads them as plain blocks, and the rows mark them where drawn (`Found`: the editor's match washes, the current one strong, revealed when current).

### Reading place (habit)

No code change was needed: zgx's measured list keeps the first visible row anchored. These are proven by new tests:
- the reply just above the view growing;
- a question just above the view being answered;
- a steer landing mid-turn in a long chat.

### Mock seed

`ui/chat_fixture.luau` adds:
- `kinds_turn`: one of every row kind U24 draws, in a chat whose folder is /work/atlas. That is a mention of a thread and of a file, a pasted-text chip, file links with lines, a sole file row and a bare file name, the tool kinds (with two pictures), two answered questions and a waiting one, a pending and a saved secret, a plain error and a signed-out one, and the cards: /cost generic, /doctor pending, /status terminal-only and /model, a config summary and a divider;
- `kinds_long`, `kinds_grow_above`, `kinds_answer_above` and `kinds_steer` for the habit tests.

The panel stub records the line opened, and `store.answer_secret` is stubbed.

The live Dev uses `/tmp/cloud/dev24/kinds.json`, a `ZERON_MOCK_SCRIPT` that has the mock harness write tool calls, the text, two questions, a secret and an error (see Live Dev).

## Tests and falsification

New Luau tests are in `ui/tests/transcript_kinds.test.luau`, 17 of them, prefixed `kinds:`. Updated: `transcript_lines` (the new question and secret rows' words) and `transcript_focus_scroll` (27 stops).

New Rust tests:
- in `chat::tests`, `tool_rows_by_kind_question_secret_and_claude_rows_carry_what_gpui_draws`;
- in `chat::code_links`, `a_code_span_naming_a_file_in_the_folder_becomes_its_link`;
- in `chat::tool_images`, `a_tools_pictures_are_the_image_files_it_touched_at_most_four`;
- new `src/transcript_kinds_tests.rs`, with `a_settled_transcript_of_every_row_kind_runs_no_script_at_rest`, `a_running_claude_command_ticks_once_a_second` and `a_2000_row_chat_opens_and_scrolls` (ignored: the measure).

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| **File link target** (the line) | session.luau `open_link` without `line = r.line` | `kinds: a file link opens…` :42, `open_file:s2:src/parse.rs` without `@12` | yes |
| **Scroll anchor**: a row above growing | transcript.luau row `on_resize` also moves `offset` by what the row grew (double compensation) | both `kinds: reading place…` tests, :172 `nil` and :182 `-5`, expected 123 | yes |
| Steer doesn't jump | a row's `on_resize` scrolling to the top as the last prompt lands | `kinds: a steer…` :199 | yes |
| Glyph only for files that open | `file_link` without `not r.outside` | `kinds: a resolved file link…` :53, 9 joiners, expected 6 | yes |
| Tool file name opens | its `on_click` removed | `kinds: a tool row's file name…` :74, no `open_file` | yes |
| A row without a file still toggles | `on_click` set on every name | `kinds: a tool row without a file…` :217 | yes |
| Tool pictures | `tool_pictures` not mounted | `kinds: a tool row opened…` :266 | yes |
| Question record | `question_value` returning nil | `kinds: a question…` :89 | yes |
| Secret save | the typed secret dropped | `kinds: a secret card…` :102, sent `declined` | yes |
| Copy as Markdown | copying the command | `kinds: Claude Code's cards…` :117, `/cost` | yes |
| Find over the new rows | find.luau skipping line blocks | `kinds: find in chat…` :124, "No results" | yes |
| Copy reachable by keys | `on_focus` doing nothing | `kinds: focus coming into a reply…` :241 (after the loop fix; :242 before) | yes |
| Idle 0 | a 500 ms `ui.every` in `Question` | Rust `a_settled_transcript…`: 18 calls, expected 0 | yes |

A first version of the reading-place test passed broken: the row it grew was far above the view, unmounted, so nothing could move. The test now grows the reply just above the first one shown (mounted by the overscan). With the broken compensation it fails; with `measured = false` it failed differently, the view no longer where the test expects.

## Performance: a 2,000-row chat, against HEAD

Rust `a_2000_row_chat_opens_and_scrolls` (ignored, run with `--ignored --nocapture`) does the following:
- it mounts the chat fixture at 960×800;
- it sets 1,000 turns as the host lays them out: each reply has a tool group of two, a paragraph with a file link, a list and a second paragraph, and every third reply also has an answered question and a saved secret;
- it measures the first frame and 30 frames;
- it scrolls 160 steps of 120 up and 80 down, one frame each, timing each frame and counting its script calls.

HEAD is the same binary with `ZERON_ZGX_TEST_UI` at `git archive HEAD apps/zgx/ui`, so the same seed is drawn by HEAD's UI. Five runs each, alternating. Linux, debug build, software layout and no renderer: the ratio means something, the milliseconds don't stand for the Mac's.

| | U24 (5 runs) | HEAD (5 runs) |
|---|---|---|
| open, first frame (ms) | 14.7, 16.3, 14.3, 15.7, 14.6 (median 14.7) | 18.7, 13.2, 15.0, 12.7, 12.9 (median 13.2) |
| open, 30 frames (ms) | median 16.2 | median 14.5 |
| script calls to open | 555 | 535 |
| scroll frame p50 (ms) | 1.56–1.68 | 1.51–1.71 |
| scroll frame p95 (ms) | 7.4–8.6 | 7.3–9.7 |
| scroll frame max (ms) | 11.2–15.5 | 11.3–17.6 |
| script calls per scroll frame, p50 / max | 52 / 344 | 52 / 337 |

The open is about 1.5 ms (about 10%) slower, and costs 20 more script calls. Both come from the question and secret cards' rows in view (a card is a few more nodes than a line). Scrolling is the same within noise. The live numbers (frames over a scroll, idle) are U24-M8.

## Suite comparison

`/tmp/cloud/full.sh u24` (`/tmp/cloud/u24-compare.txt`) was run with `CARGO_INCREMENTAL=0` after the last code change but one (see below), with no Dev running.

- **UI:** 1245 passed, 24 failed.
  - 12 new reds were "script exceeded its time budget", at `shell_fixture.luau` mount (new_project 4, new_project_cloud, pane_floor 3, panel_corner 2, panel_home 2, swipe). `compare.sh` reran each alone and all passed but one, "a path typed opens that folder", which hit its budget again in the rerun. It passed twice alone afterwards (501 and 541 ms). None of these tests touch U24's files.
  - 1 real new red, now fixed: `kinds: focus coming into a reply…`. The seed had grown an error with Log in after the secret card, so Tab from Decline reached Log in before Copy. The test now Tabs up to three times. All 17 `kinds:` tests then passed, and the test was falsified again (no `on_focus`: fails at :241).
  - 6 baseline reds passed this run (5 `appearance_frame`, 1 `chat_actions`), as in U23. The other reds are the baseline's.
- **Host** (`cargo test --no-fail-fast --tests`): 617 passed, 12 failed, the baseline's 12. No new reds, none fixed. That is 5 more passed than U23's 612: the new host tests.
- **After the full run:** only the focus test's loop changed, plus the checklist and this report. The `kinds:` tests, `Tab and ⇧Tab through a long chat…`, and the host `chat::`, `transcript_kinds` and `html_pages` tests (86 passed) were rerun after it.

The full run's `CARGO_INCREMENTAL=0` gave new hashes. It built a second set of integration-test binaries (about 3.2 GB) and brought the disk to 552 MB free. I deleted that set (the 22:35 to 22:36 files in `apps/zgx/target/debug/deps`); the disk is back to 3.4 GB. The 21:34 set is not mine and was left.

## Live Dev (Xvfb, software rendering)

A Linux Dev under Xvfb with software rendering ran the U24 host and UI against `/opt/engmini`'s engine, with `ZERON_MOCK_SCRIPT=/tmp/cloud/dev24/kinds.json` (kept as `.maestro/topic/zgx-port/u24-kinds.json`). The project was `demo`, holding `src/parse.rs`, `notes.md`, `Cargo.toml`, `shots/shell.png` and `skills/zgx-port/SKILL.md`, on a local checkout. This proves behaviour only. Looks, colours and timing are on the Mac list.

- **"kinds":**
  - The reply showed "Question · Awaiting your answer…" while the composer asked. Answered, the row read "2 questions", "Scope → Branch" and "Reviewer → Codex".
  - Settled, the code spans `src/parse.rs:3` and `notes.md` became links named "parse.rs" and "notes.md". `src/missing.rs` stayed code.
  - `[parse.rs](src/parse.rs:2)` was a file row, and `Cargo.toml` too.
  - A click on the inline "parse.rs" opened `parse.rs` in the panel's editor, focused.
  - The tool group read "Read 1 file · updated todos · called 3 tools", with rows "Read shell.png", "Used zeron.device", "Waited for agents", "Used zgx-port" and "Updated the plan 1/3 done".
  - The read row opened to its picture (`/tmp/cloud/dev24/dev/home/demo/shots/shell.png`, drawn 321×228).
  - A click on "zgx-port" opened `SKILL.md` in the panel.
- **Finding:** "Used zeron.device", not "zeron.device_screenshot". The engine's doc keeps no `input` for zeron's `device` and `set_thread` (crates/doc `parts.rs` `sanitize_tool_call`, `zeron_badge`), so the action label can't come from the doc, on either app. The row stays PARTIAL, with U24-M4 to check gpui.
- **"secret":** "Asking for a secret" and the card, Save securely disabled while empty. `tskey-test-123` then Enter: "Secret saved", and the turn went on ("Got it."). The engine wrote `data/secrets/<request>`, and the secret is in no journal or log (`grep -r` over the data and home folders finds only that file).
- **"fail":** "Signed out", the message, and Log in.
- **Idle:**
  - with the composer focused, 6 frames in 10 s, every 400 ms: its caret's blink, not U24's;
  - with nothing focused, 0 frames over 10 s.
- No script errors. `errors` lists only lints already there (appearance.luau, sidebar.luau, transcript_threads.luau's `$bg`).

## Rows left, with reasons

- **Chat title in the bar** (A, PARTIAL): the title is the page's; gpui's are session tabs, which is the frame-nav region's tab strip.
- **Upload progress on a sent attachment** (A, MISSING): "Uploading N%" comes from the composer's upload to another device. zgx's send hands paths to the engine and hears no per-attachment progress. That needs the composer and the host's send.
- **Attachment chip standing in for an upload** (A, MISSING): gpui's linked chips (`attachment_mentions` with `is_linked_ref`) come from the composer's "link instead of upload" attachments, which zgx's composer doesn't make.
- **Claude Code card actions** (A, PARTIAL): Retry, the notice's Open Status, Open permission mode, Open Docs and Open settings.json, the summary's Reopen, and /context's Manage tools. zgx doesn't run Claude Code commands as cards (Composer > Claude cards are MISSING), has no Claude Code settings panel, and has no Tools page. The cards show; those buttons don't.
- **/usage and /mcp cards** (B): drawn as the generic card, without their bars, server list or Manage in Settings.
- **Card chrome: fold and Raw**: only the cards that aren't built have them.
- **Log in signs in directly** (B): zgx's Log in opens Settings > Providers. gpui signs that chat's provider in from the chip.
- **Secret reason's links** (B): the reason is plain text. gpui makes its web addresses links.
- **Skill's SKILL.md outside the folder** (B): zgx's file view opens only the chat's folder. gpui opens a host file read-only. So a skill under `~/.claude` doesn't open on click. It's the same rule as file links outside the folder.
- **Computer cards** (B): consent, bring to foreground, the setup card, and the Show and Control denied actions. These are the native-hosts region's (computer control in zgx). Their notices show as quiet lines, now found by find.
- **Plan cards** (`-`, C), **Review** (B, the composer's review chip), **Sidechat of X** (B, a side chat's own transcript, U21's lanes), **Open handoff fields** (O), **Device rows** (D), **Task mention** (C), **badges for terminal and PR** (C), **Supervisor wake** (C): not cheap, left as they were.
- **File badge's icon well**, **trailing chevron on hover**, **disclosure chevron**, **shimmer**, **worked-for hairline**, **syntax colour in inline diffs**, **link hover card and truncation**, **web link menu's checkbox**, **Open with default app**: `-` rows, not taken.
- **Advisor rows expand**: zgx's opens to its input, gpui's doesn't.
- **MCP action label from the doc**: wired. The doc drops the input it needs (crates/doc `sanitize_tool_call` keeps no `action` for `device` or `set_thread`). Showing it would mean keeping `action` in `zeron_badge`, a crates change outside this unit. U24-M4.
- **A long collapse near the end** (UNSURE) and **the 10000 px image** (UNSURE): not taken.

## Incidental findings, not fixed

- The doc drops `device` and `set_thread` inputs, so neither app can name the action (above).
- A focused composer's caret blinks at about 2.5 frames a second on the Linux Dev. Idle frames are 0 only with nothing focused.
- The full suite with `CARGO_INCREMENTAL=0` builds a second set of integration-test binaries next to the incremental set (about 3.2 GB). `full.sh` should either set it always or never.

## Defaults Reina should see at acceptance

1. **Tab into a message shows its strip.** Focus coming into a message shows its time and Copy, as the pointer does, and Copy is the next Tab stop. gpui has no keyboard way to it. The walk through a long chat has two more stops.
2. **Inline code links only for files in the chat's own folder.** gpui also links an existing file elsewhere on the Mac, opened read-only. zgx's file view can't open those, so they stay code rather than dead links. They also appear only once the reply settles, where gpui links them while it streams.
3. **A tool's pictures are drawn as a reply's pictures**, sized by ds/reply_picture, not in gpui's 560×220 frame.
4. **Log in on a signed-out error opens Settings > Providers.**
5. **Tool row verbs stay zgx's past tense** ("Ran", "Read", "Patched", "Waited for agents", "Used <skill>"). gpui's chips say "Run", "Read", "Patch" and "Skill". The tree had these before U24. The glyph for MCP and unknown tools is now gpui's widget, where it was the terminal before.
6. **The pending Claude Code card ticks once a second** while it shows, as gpui's does. A settled transcript runs no script.
7. **The trailing glyph keeps its room with a word joiner**, so a selection copied across a file link carries an invisible U+2060 after it. gpui maps its slot back to nothing.

## Mac proof list

- **U24-M1 upstream #1157, to read on the Mac.** `gh pr view 1157 --repo zeronsh/zeron` (read only). The cloud can't reach it. Check whether it changes anything U24 ported:
  - file links (glyph, sole row, inline code links, line anchors);
  - tool rows by kind (labels, glyphs, action labels, skill open, image previews);
  - the question chip, the error chip or the secret card;
  - Claude Code's cards;
  - the transcript's scroll anchoring.

  For each change, say which zgx file follows it (ds/markdown, ds/activity, ds/transcript_rows, src/chat.rs, src/chat/code_links.rs, src/chat/tool_images.rs) or that it needs nothing.
- **U24-M2 every row kind side by side, both themes.**
  1. zgx Dev 60 (`zeron app launch --zgx --mock --n 60`) and gpui Dev 72 (`scripts/run-macos-dev.sh`), each with `ZERON_MOCK_SCRIPT=$PWD/.maestro/topic/zgx-port/u24-kinds.json` (a copy of `/tmp/cloud/dev24/kinds.json`, kept beside this report) in a mock chat whose folder holds `shots/shell.png`, `src/parse.rs`, `notes.md` and `skills/zgx-port/SKILL.md`.
  2. Send "kinds", answer the two questions, then send "secret" and "fail".
  3. Shot the reply, the questions, the secret card, the error and the tools opened: `shots/u24-m2-<kind>-{dark,light}-{gpui,zgx}.png`.
  4. Sample:
     - the question chip's fill and edge (gpui ink 0.045, hairline 0.08; zgx `$surface.raised`, `$border.subtle`);
     - the error tile's wash;
     - the secret card's fill;
     - the Save securely button (gpui accent_strong; zgx `$zeron.primary.bg`).

  Name each difference; U10's "milky" rule applies.
- **U24-M3 file links.** In the M2 reply:
  - the arrow after "parse.rs": 12 points, 4 in; sample its ink against gpui's `text_faint`;
  - the file row of `[parse.rs](src/parse.rs:2)`: a 20-point well, black 16% dark and white 16% light in gpui, `$hover` in zgx; sample it;
  - the `Cargo.toml` row;
  - the code spans: `src/parse.rs:3` and `notes.md` linked under their names, `src/missing.rs` code.

  Click each: Files opens at the line. ⌘-click each in both apps: a file link opens nothing, a web link opens the default browser (gpui's `LinkAction::External`, refused for files in shell.rs `activate_session_link`; zgx's host test `a_cmd_click_on_a_file_link…` proves it headless). Also a code span naming `Makefile` (no `.`) in the M2 folder: linked, its glyph, and Files opens it.
- **U24-M4 tool rows.**
  - Skill: sample the name (#c4b4ff dark, #7f22fe light) and click it, which opens SKILL.md (inside the folder).
  - The widget, bot and checklist glyphs beside gpui's.
  - "zeron.device_screenshot": does gpui show `zeron · device` on a real chat, as zgx does live, since the doc drops the input? If gpui names the action, find where it reads the input from.
  - A file name: the click opens the file, the row doesn't fold.
- **U24-M5 question, error and secret looks.** Shots as M2, plus "2 questions" with its two lines. At 700 wide and at 6 panes, the chips truncate their answers first.
- **U24-M6 secret round trip.** On zgx Dev 60 with the script's "secret" turn:
  1. type `tskey-test`, then Save securely;
  2. check the engine's private file is written (the mock agent's `cat` of it, or the engine log), and the row reads "Secret saved";
  3. send "secret" again and Decline: "Declined";
  4. stop the engine mid-ask: the card shows the failure in warning.
- **U24-M7 Claude Code cards.** Seed a chat with gpui's notes: gpui Dev 72 on a Claude Code chat, `/cost`, `/doctor`, `/status`, `/model`. This runs Claude Code's local commands, which spend no tokens, but it needs a Claude Code sign-in: Reina's call. Then open the same chat in zgx Dev 60 (the same engine) and compare. The pending card's seconds tick; Copy as Markdown, then paste; a /model pick changes the chip.
- **U24-M8 frames.** On zgx Dev 60, on the M2 chat once settled:
  - `zeron app frames` over 10 s idle (must be 0);
  - during the pending card (one a second);
  - during a scroll of a 2,000-row chat (make one with the script's default turn and `ZERON_MOCK_REPEAT`, or `zeron app` seeding). Record p50 and max frame time against HEAD's build on the same chat.
- **U24-M9 thread mark.** A prompt mentioning a Claude chat and a Codex chat (`@` threads): each chip shows its brand mark (Claude's coral, OpenAI's in the text's ink), the same as gpui. A chat that isn't listed: the chat glyph.
- **U24-M10 sent pasted text.** Paste 6,000 characters, then send. Compare the sent chip with gpui's 28-point pill, and press it: the viewer opens.
- **U24-M11 tool pictures.** Open the M2 read row: the picture shows; check the size against gpui's 560×220 frame. Click it: the lightbox with both. A missing path: "Image unavailable".
- **U24-M12 keyboard.** In a long mock chat of plain prompts and replies (the script's default turn with `ZERON_MOCK_REPEAT=20`), Shift+Tab from the composer, past its own buttons: the last reply's lane takes focus with the ring and its strip shows; Shift+Tab again, the prompt's; Tab: its Copy, Enter copies. Tab out to the composer: the strip goes unless the pointer is on it. Each message is now two stops (its lane, then Copy): judge whether that is too many doors in a long chat (gpui has none).
- **U24-M14 Cmd-C across a file link.** On zgx Dev 60, in the M2 reply, drag-select from "The parser" past "parse.rs", press Cmd-C and paste into TextEdit and a Terminal: no invisible character after `parse.rs` (`pbpaste | xxd | grep -c 'e2 81 a0'` gives 0). zgx at the pinned rev already drops U+2060 in `selected_text` and `selected_html` (`crates/zgx/src/selection.rs` :1527-1561, :2618, :2705, ReinaMacCredy/zgx `zeron-fork`); the host test proves it headless, this checks the Mac's own Copy path.
- **U24-M15 zgx core: a secure field's value in the inspect and accessibility trees.** A change to make on the zgx fork (`ReinaMacCredy/zgx`, `zeron-fork`), not made here: `crates/zgx-script/src/driver.rs` `tree_lines` prints a secure editor's value (`textbox "Secret" ="…"`) and its text child; mask both (dots, or no value), and give the accessibility value of a secure editor the same mask (`crates/zgx/src/` accessibility node building for editors). Then on the Mac: type `tskey-test` in the secret card, run `zeron app tree --target "Beta Dev 60"` and Accessibility Inspector on the field: neither shows `tskey-test`.
- **U24-M16 split pane rows.** zgx Dev 60, two chats side by side (split), the second the M2 mock chat: in the right pane, Save securely on the secret card sends (the turn goes on), Log in on the signed-out error opens Settings > Providers, a `/model` chip changes that chat's model, and `parse.rs` has its glyph and opens. Then the same in a side-chat lane.
- **U24-M13 reading place feel.** In a long mock chat, scroll up to the middle. Have the agent answer a question above the view (the script's ask) and an image load above (a slow `files.chat_image`). Nothing in view moves. Then steer mid-turn: no jump.

## Files touched

Host:
- `apps/zgx/src/chat.rs`:
  - `tool_row` kinds, `tool_file`, `todo_count`, `images`;
  - `group_summary`'s cloud case;
  - `line_block` question and secret;
  - `error_block`, `reply_words`;
  - `card_value` and the summary parts;
  - `answer_secret` and its action;
  - `build_context` sets the root;
  - a test.
- New: `apps/zgx/src/chat/code_links.rs`, `apps/zgx/src/chat/tool_images.rs`, `apps/zgx/src/transcript_kinds_tests.rs`.
- `apps/zgx/src/main.rs`: the test module.

UI:
- New: `ds/transcript_rows.luau`.
- `ds/transcript.luau`: the new rows, props `on_secret`, `on_claude_command`, `on_sign_in`, `current_model`, `on_model`, `file_link`, and the strip on focus.
- `ds/activity.luau`: kinds, glyphs, skill ink, the clickable name, pictures.
- `ds/markdown.luau`: `file_link`, the glyph, `sole_file`, the thread mark.
- `ds/mark.luau`: `glyph`, now a callable table.
- `ds/user_message.luau`: `chat_mark`.
- `screens/chat/find.luau`: the new rows' texts.
- `screens/chat/session.luau`: the props.
- `screens/chat/store.luau`: `answer_secret`.
- Locales: `locales/en.json` and `locales/zh-Hans.json` (32 new strings, 2 removed, `ds.transcript.secret_requested` and `awaiting_answer`, the `spend` reformat undone), and `ds/locale_en.luau`, regenerated.

Fixtures and tests:
- `ui/chat_fixture.luau`;
- new `ui/tests/transcript_kinds.test.luau`;
- `ui/tests/transcript_lines.test.luau`, `ui/tests/transcript_focus_scroll.test.luau`.

v2 copies changed: none. No file with a v2 copy was touched.

`.maestro`: this report, `u24-kinds.json` (the live script), and SURFACE-CHECKLIST (the Chat header and transcript region's rows listed above, the region's count row and the Total).

crates: none.

Folders left:
- `/tmp/cloud/dev24` (the script and the Dev's data);
- `/tmp/claude-0/…/scratchpad/u24` (HEAD's UI tree for the measure, backups used for falsification).

No incremental dir was created: every build ran with `CARGO_INCREMENTAL=0`. I deleted the test binaries I built: my `--bin` unit test binary and the full run's second set. So the next host test run links again. `target/debug/zeron-zgx` is the full run's build of this tree.

## After review

The review (`u24-review.md`, 30 findings) was answered on top of HEAD `01a8333`, working tree only. Mock only, the seven variables unset for every run, no zgx core change, no `crates/**` change, no rustfmt.

### Must fix

1. **Lanes and split panes.** New `screens/chat/row_props.luau` `RowProps.add(props, chat, session, peek)` gives a transcript the same five row props (`on_secret`, `on_sign_in`, `current_model`, `on_model`, and `file_link` where the transcript has `open_link`) for one chat. The chat page (session.luau), `lane_tab.luau` (every split pane, the 6-pane tree and every lane), its v2 copy and `pills.luau` (a run's log, on the run's doc) all build their props through it. The run's log has no file opener, so its links get no glyph, as before. Luau `kinds: a split's pane saves a secret, signs in, picks a model and opens links as the chat page does` (shell fixture, two panes). It checks the glyph in the right pane, Save securely sending `secret:a2:req-9:tskey-9`, a `/model` chip configuring `a2`, and Log in reaching Providers. **Falsified:** lane_tab's props passed through without RowProps, the test fails at :555 (no glyph, `0` joiners for 3). The shell fixture's store now stubs `answer_secret` and `configure` and notes them.
2. **Old host.** `Secret` calls `on_answer` under `pcall`. When the call raises, there is no `on_answer`, or anything but a promise comes back, the card stays, says "This version of Zeron can't save the secret here." (both locales), and Save securely and Decline stay enabled. `busy` is set only once a promise came back. Luau `kinds: on a host without the secret action…` (fixture `kinds_old_host` puts the real `ui.call` back). **Falsified:** the call made without `pcall` and `busy` set first, the test fails at :418 with "no host action named `chat.answer_secret`".
3. **and 4. One resolver for tool names and code-span links.**
   - A tool row's file is made a link target (`file://` for an absolute path, a `zeron-file:` mention for a relative one, in ds/transcript) and asked of the same `file_link`, so `FileLinks.resolve` decides it. The name takes the click and the pointer only when the file is in the chat's folder. Otherwise the click is the row's: it folds.
   - The host's `code_links` now writes every linked span as gpui does, an absolute `file://<root>/<path>[:line]`. The resolver takes that form for a name with no `.`, such as `Makefile` or `LICENSE`, and maps it back inside the root.
   - ds/markdown's sole-file row no longer refuses a `file:` target. It refuses only `zeron-` mentions, which also settles review 23.
   - Proof: Rust `a_code_span_naming_a_file…` now expects `file://` targets and `[Makefile](file://…/Makefile:3)`. Luau `kinds: a tool's file the panel can't open isn't a link…` covers `/etc/hosts.conf` and a skill under `~/.claude`: no `open_file`, and the row folds open. Luau `kinds: a file named with no `.` inside the folder is a link that opens; one outside isn't` covers `open_file:s2:Makefile@3`, the glyph's joiners, and LICENSE outside the folder opening nothing.
5. **Mono mark.** The two-value if-expression is gone. `ds/mark` gains `chip_icon(name, size, gap)`, which gives a one-ink mark `tint = "currentColor"`, and ds/markdown's thread chip uses it. Luau `kinds: a one-ink mark on a thread chip takes the text's ink…` covers openai and grok tinted, claude not, and none for a registry or missing mark. To let the test require it, ds/mark loads `registry_mark` as it draws one.
6. **Hover strip by keys on every message.** gpui has no keyboard way to the strip at all, so zgx's way is its own. Each settled message's lane (the 32-point strip row under it) is now a Tab stop: role group, "Message actions", the focus ring. Focus there shows the strip, and its Copy is the next stop. Plain prompts and replies have one too.
   - A lane still streaming is not a stop. The message column's `on_blur` clears the strip once focus has left, unless the pointer is over it (review 22).
   - Luau `kinds: Tab reaches every message's strip in a long chat of plain prompts and replies` (`kinds_long`). From the composer, ⇧Tab reaches the last reply's lane (one Copy shown), then the last prompt's. Tab moves to its Copy, and Enter copies "Prompt 40". Focus back in the composer, no strip shows.
   - **Falsified:** with `focusable = false` the test fails at :503. `Tab and ⇧Tab through a long chat` still counts 27 stops: the stops are different, the count is the same.
7. **U+2060.** No change was needed, and there is no core change to name. At the pinned rev (`50ef451`), zgx already drops U+2060 and U+FFFC from `selected_text` (which `read_selection` and the menu's Copy use), from `selected_html`, and from a row's copy: `crates/zgx/src/selection.rs` :1527-1561, :2618 and :2705. The reviewer's count of three joiners is in the node's own text (`app:text`), not in a selection. New Rust `a_selection_across_a_file_link_reads_and_copies_without_its_glyph_s_joiner` selects the kinds reply. `selected()` (annotations and Ask in side chat), `selected_text` and `selected_html` carry no U+2060 and read "The parser is parse.rs and the host main.rs". So no host strip was added: it would be dead code. The Mac's own Cmd-C and paste is U24-M14. The test comment about three joiners a glyph was right about the node's text and is reworded.
8. **Secret masking.**
   - TextField gains `reveal = false`, and the secret card uses it: no eye button, as gpui's `with_masked`. Luau `kinds: the secret field has no reveal…`.
   - apps/zgx carries the value in no label, id or text node of its own. The field is named "Secret", and the typed text lives only in the card's `value` state and the call.
   - The inspect tree's `="…"` value and its text child come from zgx core (`crates/zgx-script/src/driver.rs` `tree_lines`), and so does the accessibility value. Named as U24-M15, with the Mac check of `zeron app tree` and Accessibility Inspector. The secret card row says so.
9. **Missing reading-place tests.**
   - Luau `kinds: reading place holds while a picture above the view loads`. The fixture's `ReplyImages.read` holds `/work/atlas/late.png` until `kinds_image_lands`. It loads as `assets/pictures/wide.png`: 660×413 loading, then 660×132.
   - Luau `kinds: reading place holds while a tool group above the view opens and folds`, with six reads above the view, opened then folded.
   - The steer test now checks every frame that the reply's last line ("Going on with the tests") stands where "Here is a longer answer" stood (y 523), and at the end. New `kinds: a steer while reading further up moves nothing in view` checks that, scrolled up 600, the first reply in view keeps its y every frame.
   - **Falsified:** a row's `on_resize` also moving the offset by what it grew, as the first falsification did. All four reading-place tests fail (:171, :181, :244, :266). With the same done only for a row that shrank, only the picture test fails, at :252 after it lands (223 for 123).
10. **⌘-click.**
    - ds/markdown reads the click's keys, as zgx gives a span's `on_click`. ⌘ on a file link opens nothing, as gpui's `activate_session_link` refuses `LinkAction::External`. ⌘ on a web link goes to the default browser (`Links.outside`) instead of the app's opener. A chat mention opens either way.
    - The Luau driver clicks with no modifiers, so the proof is host Rust `a_cmd_click_on_a_file_link_opens_nothing_and_on_a_web_link_goes_to_the_browser`. It dispatches a pointer press with ⌘ (Ctrl on Linux, zgx's `primary_shortcut`): no `open_file`, `links_last` = `system:https://example.com/a.rs`, then a plain click opens `src/parse.rs@12`. **Falsified:** with the ⌘ check removed, it fails at :157.
11. **Find marks what it counts.**
    - `Rows.texts` gives what each card draws: the terminal notice's `/status`, a running card's command, the `/model` card's note, a stale card's stale words, and nothing for a `/context` card (drawn by ds/compaction_context, which marks no find).
    - The pending card's command, the notice and the model note are drawn through `found`, which takes a `lead` style and an unfound `tail` for the notice's paragraph. A text it marks carries the class `find-mark`, plus `find-current` on the current one.
    - Luau `kinds: find in chat finds words in every new row kind, and marks each where it's drawn` now covers ten queries, `/status` and the model note among them. Each gives "1 of 1", exactly one `.find-current`, and its text holds the query.
12. **Secret state.** An effect clears the typed secret once the card shows anything but pending. Busy, sent and failure are kept by request id in `ui.state("transcript_secrets")`: the status only, never the secret. Find reads a sent status too.
    - Luau `kinds: the secret field has no reveal, and a card settled elsewhere drops what was typed`: typed, timed out by the doc, then asked again, and the field is empty.
    - Luau `kinds: a sent secret stays sent as its row is made again`: the rows go and come back, and it still reads "Secret saved", with the doc still pending.
13. **No false "Secret saved".** A nil (or non-promise) answer is the "can't save" failure. Luau `kinds: a secret whose answer goes nowhere isn't said to be saved`: the card stays, says it, and the transcript's only "Secret saved" is the old one.

### May leave: taken

- **17, the host's file stats on chat open.** `code_links::opening` keeps a memo of each path looked at while a chat builds in slices. It is cleared when the build ends and whenever a publish runs outside one, so a reply settling later looks again. The 2,000-row host measure was not added.
- **18, reparsing tool calls.** `group_summary` deserializes the calls only when every call's JSON has `input.cloudSetup`. `tool_row` parses a call once, and only for a kind its JSON doesn't name (advisor, cloud, skill), through a `OnceCell`. `image_paths` is unchanged.
- **22, strip clearing on blur.** Done with 6.
- **23, `parse.rs:12` taken for a scheme.** Done with 4.
- **27, comments.** The fixture's and the test's multi-line comments naming U24 are now one line without the unit, and so is the focus walk's.
- **28, the two checklist verdicts.** Both rows' findings are fixed (4 and 6), so they stay HAVE, with the new evidence in their cells. The secret card and Save rows name the new tests and U24-M15.

### May leave: left, with the reviewer's reason

- 14 (the engine's own error text), 15 (symlinks: the file view refuses them, so it is a dead link and no leak), 16 (a span inside link text, and a list item indented 4), 19 (device glyph and separator), 21 (a tool name as a focus stop: gpui's badge isn't one either), 24 (`plain_file_reference_lines`), 25 (localized verbs, a separate unit), 29 (`/model` only when the composer is bound).
- 20, the skill ink: no theme token fits. The composer's lives only while it shows, and ds/composer_mentions and screens/sidecar hard-code the same pair.
- 26: `ds/mark.luau` and `ds/user_message.luau` are outside the owned list. This pass changed `ds/mark.luau` again (`chip_icon`, the lazy registry mark) and `ds/text_field.luau` (`reveal`), also outside it.
- 30: no change asked.

### Suite comparison after review

- `zgx test ui "kinds:"`: 30 passed (the 17 before review, 12 new, the steer and find tests strengthened). The host's related tests (`transcript_kinds`, `code_links`, `tool_images`, `chat::tests`, `chip_copy`, `html_pages`): 81 passed, 1 ignored (the measure).
- `/tmp/cloud/full.sh u24fix` (`/tmp/cloud/u24fix-compare.txt`), incremental build, no Dev running:
  - **UI:** 1271 passed, 10 failed. No new reds. The 6 fixed against the baseline are the same 6 as in U24's run (5 `appearance_frame`, 1 `chat_actions`).
  - **Host:** 618 passed, 13 failed. The one new red is `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, which names `screens/chat/lane_tab.luau`: the v2 copy was changed to match, and recording it is the Lead's `ZERON_V2_BLESS=1` run. The other 12 are the baseline's. 618 passed is one more than U24's 617: two new host tests, less the v2 test now red.
- An earlier full UI run of this pass, run while other tests ran beside it, had three more time-budget reds at `shell_fixture.luau` mount (`add_agent`, `settings_agent_profiles`, `panel_shell`). None was red in the full.sh run.
- The disk was at 2.2 GB free after the run. The incremental dir was deleted afterwards, as allowed. No `CARGO_INCREMENTAL=0` was used.

### Files touched in this pass

- Host: `apps/zgx/src/chat.rs` (the memo's start and end, lazy tool parsing), `apps/zgx/src/chat/code_links.rs` (`file://` targets, the memo, its test), `apps/zgx/src/transcript_kinds_tests.rs` (two tests and a unit-free message).
- UI:
  - `ds/transcript.luau`: the lane as a stop, blur, the tool file target;
  - `ds/transcript_rows.luau`: the secret's state, `found`'s lead and tail and its classes, `texts`;
  - `ds/activity.luau`: `file_opens`;
  - `ds/markdown.luau`: ⌘-click, `chip_icon`, the sole-file check;
  - `ds/mark.luau`;
  - `ds/text_field.luau`: `reveal`;
  - new `screens/chat/row_props.luau`, and `screens/chat/session.luau`, `screens/chat/lane_tab.luau`, `screens/chat/pills.luau`.
- Fixtures: `chat_fixture.luau` (the late picture read at its top, `kinds_image_above` and `kinds_image_lands`, `kinds_tools_above`, `kinds_outside`, `kinds_old_host`, `kinds_no_answer`, `kinds_secret_timed_out`, `kinds_rows_away` and `kinds_rows_back`), `shell_fixture.luau`.
- Tests: `tests/transcript_kinds.test.luau` (12 new tests and 2 strengthened), `tests/transcript_focus_scroll.test.luau` (its comment).
- Locales: `ds.transcript.message_actions` and `ds.transcript_rows.secret.unsupported` in both, `ds/locale_en.luau` regenerated, the `spend` reformat undone.
- `.maestro`: this section, the Mac list (U24-M3 and M12 rewritten; M14, M15 and M16 new), and SURFACE-CHECKLIST cells.
- **v2 copies changed:** `templates/zeron-v2/screens/chat/lane_tab.luau` (RowProps). The Lead runs `ZERON_V2_BLESS=1`.
