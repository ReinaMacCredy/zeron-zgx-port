# U22 report: 2h text and browser element annotations

Base: HEAD `137746c` (U21 committed). Cloud, Linux, branch as checked out. Working tree only, nothing committed, no push, no zgx fork change, no `crates/**` change. Mock only: no real model ran, no Haiku or Luna, no sign-in.

## What changed, row by row in summary

| Area | What changed | Proven by | Layer |
|---|---|---|---|
| Annotation layer | New `ds/annotation_layer.luau`, Zeron's `AnnotationLayer` (crates/ui/src/annotations.rs) for any scrolled text. A selection let go offers the pill over its first line: "Add to chat", a 1 px divider, then "Ask in side chat". It is centred on that line, sits under it when there is no room above, and is kept inside the view. It follows its text as the view scrolls: it is placed again a frame after each scroll, so it trails a scroll by one frame. Add to chat stages the annotation and opens the comment input in the pill's place (296 wide, 45 high, its field focused). Enter or the check button commits the comment trimmed and gives the keys to the composer. Shift+Enter makes a new line. A click outside commits without moving the keys. Escape removes a new annotation; on an edit it keeps the comment and pins its tip. The pill and the input stand over the whole view. Each badge stands in its message's row, so it scrolls with the row and goes when the row isn't laid out | Luau tests/chat_annotations (13), Rust annotation_tests (2); a real drag on the Linux Dev | Luau, Rust, Dev |
| Badge and tip | Badge: 30 points, round except a 4-point tail, white edge, accent fill, semibold number. It stands 28.5 over the first annotated line, at the column's right edge. Badges on the same line step 32 left. The number counts only the chat's annotations, in order, and closes up after a removal. Hovering a badge shows its comment as a tip (280 wide past 36 characters); an annotation with no comment has no tip. A pinned tip goes on the next press in the transcript | Luau (positions to within a point, numbering with a plain selection staged first, a removal, a reload, a chat switch, step 32, tip shown and not) | Luau |
| Wash | `ds/markdown.luau` `wash` prop. While an input is open, its text is washed in its own message's paragraphs, as gpui's code does (not the doc's "stays highlighted"). Only the blocks showing it are built again (the find's presence keys carry the wash), so no height changes and nothing moves | Linux Dev layout shot `shots/u22-linux-input.png` (washed spans visible); the colour is for the Mac (U22-M3) | Dev (layout only) |
| Staging | `screens/chat/shared.luau`: `add_annotation`, `set_comment_of`, `annotations_of`, `notes(key, source, { side, focus })` and `editing`. Staged text is cargo kind `"quote"`: its words, its comment (`""` for a new annotation, nil for a plain selection), its file and its anchor. So it moves with the draft between chats, goes on send and comes back from `restore`. Ask in side chat (`lanes.ask_side`) opens the newest live side chat of the chat (else a new one) with the text staged as an annotation without an anchor. It gets no pencil and no badge, as in gpui | Luau (switch away and back keeps a half-written comment; send clears; Ask in side chat stages on the side chat's draft, not this one) | Luau |
| Composer chip and card | `ds/composer_cargo.luau` `quotes_chip`: one chip for all annotations ("N annotations", 130×32, chat-round-line) and one for plain selections ("N selections"). The chip's × takes all of them and shows under the pointer. Its card (385 wide, scrolls past 420) is an interactive hover card the pointer can move into. Each row shows "N." with "Selected text:" or "Selected text from <path>:", the quote, then "User comment:" and the comment. The pencil shows only when there is an anchor, and the trash removes one | Luau (card read, pencil, trash, ×) | Luau |
| Delivery | `ds/quote.luau` `with_quotes` writes zeron_proto quotes.rs's bytes: the words, the element tokens, then the "Annotations (numbered; …)" block (`N. Selected text[ from path]:`, `> quote`, `User comment:` + `> comment` or `User comment: (none)`), then "Selected text from this conversation (quoted):", then review comments. With no words, it starts "Refer to the selected text below." | Rust `a_prompt_carries_its_annotations_as_zeron_writes_them`: what the fixture's send hands the engine equals `zeron_proto::quotes::with_quotes` byte for byte (two annotations, one with a path and none, one with a two-line comment, plus a plain selection). Luau checks the send in four tests | Rust, Luau |
| Sent message | `src/chat.rs` `quote_badges` runs zeron_proto's own `extract_selection_badge` and `extract_annotation_badge` on each user row (pending and the engine's). `ds/user_message.luau` `badge` draws gpui's 24-point "N annotations" or "N selections" pill over the bubble, with its card (`HoverCard.Card`). An older zgx "Selected from this conversation:" block still reads as its chips | Rust `zerons_annotation_and_selection_blocks_show_as_its_badges`; Luau (the bubble wears "1 annotation" and "1 selection", the block's text is gone from the bubble) | Rust, Luau |
| Markdown preview | `ds/file_viewer.luau` (`annotate` prop) uses the same layer on the rendered Markdown: one holder, the text column inside its 24-point pads. `screens/files/init.luau` stages on the files' chat (`w.target.chat`) with the path relative to the project, and its Ask in side chat goes to `lanes.ask_side`. A pencil on a file annotation that no preview shows opens the file in the panel (`session.luau`), and the preview takes the edit | Luau tests/files_annotations (pill, comment, staged on chat-1 with `docs/guide.md`, badge on its line) | Luau |
| Side chat transcripts | `screens/chat/lane_tab.luau` and its v2 copy now pass `annotate`: the same layer on the side chat's transcript, staging on its own chat's draft, with its composer taking the keys | wired, untested on the lane fixture (U22-M7) | — |
| Older quote flow | Mention and Attach are gone. The pill and the selection's menu (Look Up, Copy, Select All, then Add to chat and Ask in side chat) offer gpui's two. This is one door, answering the "too many doors" complaint. Attach is now an annotation with no comment, sent with `(none)`. Speaker and time are not sent, because Zeron's block has no place for them. Dead code went with them (`who`, `Quote.same`, `shared.mention`, `attach_quote`, the old bar) and so did 9 strings | the two tests in tests/chat_actions were replaced by tests/chat_annotations | Luau |

Habits:
- **The comment reaches the agent.** The send boundary: the Rust test compares the text the engine is handed with `zeron_proto::quotes::with_quotes`. In Luau, four tests read `send:s2:…`. The host reads the block back with zeron_proto's own extractors.
- **The badge is on the right span and number after a reload.** `remake_session` (a reload), and then a switch to s1 and back to s2. Both badges keep their numbers and stay 28.5 over their lines, to within a point. After the first is removed from its card, the other reads 1 on its own line.
- **Typing never leaks, and Escape goes first.** Text typed in the comment never reaches the composer, whose textbox stays "". Escape closes the input and removes the new annotation. Nothing else happens: there is no `stop:` call and the composer is unchanged.
- **Idle is 0.** The Rust `annotations_at_rest_run_no_script` makes 0 script calls over 180 frames with a badge and the composer chip at rest. On the Linux Dev (Xvfb, software rendering, not the Mac's number), with a badge present and no field focused, there were 0 frames over 10 s. With the composer focused there were 15 frames, about 800 ms apart: the composer's own caret, not this unit.
- **Private text** (zgx's `ds/private_text`, emails blurred while the screen may be seen) is unchanged. Hidden, its stand-in can't be selected (its own rule), so it can't be annotated. Shown or off, it is plain text and annotates like any other. Private text appears in account rows, not in transcripts or files, so no annotation surface meets it today.

Live (Linux Dev, Xvfb, mock engine): a real drag over a reply's first line went through the host's `read_selection`, at 186×24 at 332,199. It gave the pill at 326,161, centred and 8 over the line, 198 wide. Add to chat put the input above the line, focused. Enter gave badge 1 at 924,171, the line's top less 28.5, at the column's right. The send showed "N annotations" on the bubble. One bug was found live and fixed: the textarea kept zgx's default 156 height, so the input took 176 points and always went under the line. It now sizes to its text (20 to 120). Layout-only shots: `shots/u22-linux-pill.png`, `u22-linux-input.png`, `u22-linux-card.png`. In the card shot the hover card doesn't show, because the inspect hover isn't a real pointer.

## Tests and falsification

New Luau tests: tests/chat_annotations (13), tests/files_annotations (1). New Rust tests: `annotation_tests` (2) and `chat::tests::zerons_annotation_and_selection_blocks_show_as_its_badges` (1). All are green.

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| Delivery (the quote) | `Quote.quoted` writes lines without `> ` | Luau `the pill's Add to chat…` at :93 (the send's text); Rust `a_prompt_carries…` (not Zeron's bytes) | yes, both green |
| Badge numbering | a note's number from its cargo position | Luau `badges number…` at :156. Before that, the test passed broken: with only annotations in the cargo, position equals count. It now stages a plain selection first | yes |
| Escape | Escape left to go on (`return false`) | Luau `typing… Escape…` at :114 (the input still open) | yes |
| Idle | a 100 ms `ui.every` in the badges' holder | Rust `annotations_at_rest_run_no_script`: 60 calls, not 0 | yes |
| Host read-back | the annotation extractor skipped | Rust `zerons_annotation_and_selection_blocks…` | yes |
| Preview's file | `notes.add` without its source | Luau `preview annotations…` at :39 (the input never stands: the note isn't the preview's) | yes |

## Suite comparison

See "Suite comparison (final run)" at the end: no new reds but time-budget flakes (each green alone), and the expected v2 red naming `screens/chat/lane_tab.luau`. An earlier full Luau run had 1224 passed and 10 failed, all baseline reds.

## Rows left, with reasons

- **Pill look, input fade, edit card look, badge look, wash colour, chip and card look, sent badge's card:** PARTIAL until the Mac proofs U22-M1 to M5.
- **Wash:** it marks each quoted line where it first shows in the message's paragraphs, not the selected range. Code blocks are not washed. A span's wash covers its whole line height, where gpui's covers 17 of 23 points. The colour is the accent at 0.5 dark and 0.28 light, without gpui's deep-accent clamp (l ≤ 0.56, s ≤ 0.55): zgx tokens have no lightness clamp.
- **Anchor:** the anchor is the message row and the first line's place in it, captured from the host's selection rects. A rewrap scales that place by the row's height. It is not a text range: zgx gives scripts no range geometry. A host action over `Ui::find_rect` (zgx find.rs, public) given a node and range could give one; that would be a zgx fork question for which node to name.
- **Pinned tip:** a press lets it go but a key doesn't. A focused field takes keys before any transcript handler, and zgx has no window key hook for scripts.
- **Mic in the input:** MISSING (Usage D); zgx's comment input has no dictation.
- **Editing a file's annotation from the chip** (opening the file, scrolling to the line): wired, untested (U22-M6).
- **Quoting in a side chat pane:** wired, untested on the lane fixture (U22-M7).
- **Discarding a draft:** clears its annotations and anchors, but a deleted chat's kept draft still lingers until restart (unchanged from before).
- **Terminal selection as a quote:** MISSING; zgx has no terminal selection source (right side).
- **Browser, macOS tools and macOS delivery (24 rows):** left to U25, each row says so.
- **Browser, active tooltip:** zgx's ToggleButton takes a fixed tooltip, so it can't switch to "Stop annotating" while on. I tried a function, which zgx refuses, and reverted.
- **Browser, chip inline at the caret and sent pick inline in the bubble:** core (zgx's draft and bubble text have no inline chips).
- **Browser, per-pick note:** still has no caller, and gpui's path has none either.

## Defaults Reina should see at acceptance

1. **One door.** The selection's pill and menu offer Add to chat and Ask in side chat. zgx's Mention (a `> who: excerpt` line in the draft) and Attach are gone.
2. **Gpui's prompt format.** The prompt carries Zeron's block. zgx's own "who said it and when" (`- GPT-5.5, Sep 8, 1:43 PM: …`) is no longer sent, so the agent doesn't learn the speaker or time. In return, a chat reads the same in gpui and zgx.
3. **No duplicate collapse.** Annotating the same passage twice makes two annotations, as in gpui. zgx's Attach used to collapse them.
4. **Pill above the line.** The pill stands over the first selected line, centred on it (gpui). zgx's old bar stood under the last line.
5. **Wash only while editing.** The annotated text is washed only while its input is open (gpui's code, not its doc).
6. **Pinned tip.** A pinned tip goes on a press but not on a key (see Rows left).
7. **Click outside.** A click outside the input keeps the comment, as in gpui, and the keys stay where the click put them.
8. **Badge colour.** The badge is the theme's accent, not gpui's clamped deep accent. For a light accent preset this may need a darker badge (U22-M3).
9. **Side chat seeds.** Ask in side chat stages on the side chat's draft as an annotation, with no badge and no pencil.

## Mac proof list

- **U22-M1 pill.** zgx Dev 60 (mock, `zeron app launch --zgx --mock --n 60`) beside gpui Dev 72 (`scripts/run-macos-dev.sh`) on a mock chat with a reply ("hello mock"). Drag over the reply's second line on both. Shots `shots/u22-m1-pill-{dark,light}-{gpui,zgx}.png`. Sample the pill fill against gpui's `flatten(ink(0.08), bg)`, the border, the divider and a segment under the pointer. Measure: 30 high, radius 14, 8 over the line, centred on it. Then select the first line right under the view's top: the pill stands 8 under the line on both. Then drag at a narrow pane (window 700 wide): the pill stays 8 inside the view. Scroll with the pill up and check it rides its line. zgx trails by one frame; note whether that shows.
- **U22-M2 comment input.** Same Devs. Add to chat: the input fades in over 125 ms (record frames with `zeron app frames` during it). Shot the input: 296 by 45, radius 22.5, check button 27, placeholder "Add an optional comment...". Type a three-line comment: it grows to 3 lines. The edit card (chip card → pencil): radius 17, trash, Cancel bordered, Save solid. Keystroke feel of Enter, Shift+Enter and Escape.
- **U22-M3 badge, tip, wash.** Annotate two spans on one line and one on another. Shots of the badges: 30, tail bottom-left, white edge, number. Sample the badge fill against gpui's deep accent, in both themes and on a light-accent preset (Settings → Appearance), where gpui clamps lightness to 0.56. Hover a badge with a 50-character comment: the tip is 280 wide and 11.5 over the badge. While an input is open, sample the wash on the text against gpui's (accent at 0.5 dark, 0.28 light, 17 of a 23 line) and name the difference (zgx washes the whole line height).
- **U22-M4 composer chip and card.** Two annotations, one with a comment. Shot the chip (130×32, radius 12, border) and its card (385 wide), both themes. Move the pointer from the chip into the card and back: the card stays (zgx interactive hover card; gpui keeps it while crossing). Real popup pixels via popcap.
- **U22-M5 sent badge.** Send with two annotations and the words "Look". The bubble wears "2 annotations" (24 high, radius 8, ink 6%). Hover it: the card rows show "1. Selected text", the quote and "User comment: …". Compare with gpui's badge card (320 wide, rows with a 2-point bar). Then open the same chat in gpui Dev 72 (one engine): the zgx-sent message shows gpui's badge, not raw text, and a gpui-sent annotation shows zgx's badge.
- **U22-M6 Markdown preview.** Open a `.md` file in the right pane (Files tab, rendered). Select a paragraph, Add to chat, comment. The badge sits at the text column's right inside its 24-point pads. Close the file, then use the composer card's pencil: the file opens again, scrolled to the line, with the edit card open. Compare with gpui (`files/markdown_preview.rs`). Ask in side chat from the preview opens a side chat seeded with the text.
- **U22-M7 side chat.** Open a side chat (Ctrl+;) with a reply. Select in its transcript: the pill shows. Add to chat stages on the side chat's own composer, which takes the keys after Enter. Then Ask in side chat from inside the side chat: it goes to the parent's newest side chat, as gpui resolves the parent.
- **U22-M8 idle frames.** With badges present: `zeron app frames` over 10 s idle with nothing focused (must be 0), then during the pill's appearance and the input's fade. Baseline at `137746c`.

## Files touched

Host: `apps/zgx/src/chat.rs` (`quote_badges`, carried badges, a test), `apps/zgx/src/main.rs` (registers `annotation_tests`), new `apps/zgx/src/annotation_tests.rs`.

UI:
- New `apps/zgx/ui/ds/annotation_layer.luau`.
- `ds/transcript.luau`: layer, badges in rows, wash; the old bar, `who` and its constants removed.
- `ds/markdown.luau` (`wash`), `ds/user_message.luau` (badges), `ds/composer_cargo.luau` (quotes chip and card), `ds/quote.luau` (Zeron's `with_quotes`), `ds/file_viewer.luau` (`annotate`).
- `screens/chat/shared.luau`, `screens/chat/outgoing.luau`, `screens/chat/session.luau`, `screens/chat/lanes.luau`, `screens/chat/lane_tab.luau`, `screens/files/init.luau`.
- `locales/en.json` and `locales/zh-Hans.json`: 22 new strings and 9 dead ones removed (the `spend` reformat undone). `ds/locale_en.luau` was regenerated.

Fixtures and tests: `chat_fixture.luau` (`fake_selection`, `stage_selection`, `annotations_seed`; `attach_passage` removed), `files_fixture.luau` (`fake_selection`), new `tests/chat_annotations.test.luau` and `tests/files_annotations.test.luau`, `tests/chat_actions.test.luau` (two Attach tests replaced by a pointer).

v2 copies changed (the Lead blesses): `ui/templates/zeron-v2/screens/chat/lane_tab.luau` (the same `annotate` change). The v2 copy's `Tab` reads an undefined `split`; the copy's version leaves it out.

Checklist: verdict cells of the whole Annotations section, its region counts and the Total row, Daily use item 4, the What's New line, and a coverage note.

Shots (layout only): `.maestro/topic/zgx-port/shots/u22-linux-{pill,input,card}.png`.

No new setting. Folders left: `/tmp/cloud/dev22` (Dev data, quit), and scratchpad backups.

## Incidental findings, not fixed

- On a Dev, a mock reply's selection that ends mid-word washes the cut word's inline-code span in two pieces ("Lor" and "oText"). This is the wash marking by bytes inside a code span; the selection's own words are right.
- zgx's ToggleButton refuses a function tooltip, so any toggle with on and off words needs a change there.
- `zgx test ui` can't see a tooltip without real time passing. The tests wait 200 ms after a hover.

## Suite comparison (final run)

`/tmp/cloud/full.sh u22` (`/tmp/cloud/u22-compare.txt`), run after the last edit with nothing else running:

- **UI:** 1214 passed, 23 failed. There are no new reds apart from 11 "script exceeded its time budget" flakes, each green when `compare.sh` reruns it alone: add_agent, settings_in_place 2, shell_relaunch 3, shell_in_place 2, app_rail, waiting_toasts and sidebar_shelves. None of them touches these files. 4 baseline reds passed this run (the `appearance_frame` flakes); the other reds are the baseline's.
- **Host** (`cargo test --no-fail-fast --tests`): 604 passed, 13 failed. The one new red is the expected `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, which names exactly `screens/chat/lane_tab.luau`; its v2 copy was brought over and the Lead runs `ZERON_V2_BLESS=1`. The other 12 are the baseline's.
