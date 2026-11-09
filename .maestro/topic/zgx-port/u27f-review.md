# U27f review: transcript selection (glass pill, Mention, Add to chat, Ask in side chat)

Reviewer: independent correctness pass of commit `2dfe5e5` on `zgx-port-cloud-138`. I formed findings from the code and from probes before reading `u27f-report.md`. Probes ran in `git archive` copies of `2dfe5e5` and of its parent `2dfe5e5^` (as the "base"), in the scratchpad. I wrote scratch tests and, in the copies only, a fake-selection stub for `shell_fixture.luau`. The copies are deleted. No repo file was edited except this review. Mock only. No Dev launch, no commit, no push. Runner: `/opt/zgxcli/bin/zgx test ui`, with the seven `ZERON_*` variables unset.

Spec read: the brief, BRIEF-COMMON, CLOUD-RULES, DECISIONS 2026-11-08 "Transcript selection", `mock/selection-merge.html` (the three steps, both columns, and the script: Mention "chèn trích đoạn vào giữa chữ đang gõ, không có ghi chú, không có badge"), upstream's Action at `accccc852:apps/zgx/ui/ds/transcript.luau` (enter `opacity 0→1, y 4→0, 140 ms outQuad`, exit `opacity 0, 90 ms`, no keyboard handling at all), and its side chat test.

## Root cause behind findings 1 to 3

The pill now takes keyboard focus as it mounts (`ds/annotation_layer.luau:497-501`, `focusable = true`, `on_mount = el:focus()`). Before U27f, a press in the transcript left focus parked (nothing focused), so the window's type-to-focus (`screens/chat/typing.luau`) sent letters and Cmd+V to the composer. Probed: base after a selection has no focused node; `2dfe5e5` has `#annotation-pill focused`.

Whenever the pill goes while it or one of its words holds focus (Escape, a scroll, the 200 ms watch, a word clicked), zgx drops the focus to its fallback (`zgx/src/widgets.rs` "a removed focused node's focus falls to its ancestor", which then focuses that ancestor's first focusable descendant). Nothing in U27f puts focus back where typing should go.

## Findings

### 1. High: after the pill goes, the keys land on a composer button (the chat page) or in the other split pane

- Where: `apps/zgx/ui/ds/annotation_layer.luau:497-512` (focus on mount), with `:503-505` (Escape), `:179-184` (scroll), `:461-467` (watch). Nothing restores focus.
- Failure, chat page:
  1. Select text in a reply. The pill shows.
  2. Press Escape, or scroll the transcript. The pill goes.
  3. Focus is now on the composer's **"Side chat" tab button** (`#composer-side-chat`), not parked.
  4. The next letters are lost. The key comes up through `#shell-page`, whose `on_key` calls `typing.through_control()` (`screens/shell/page.luau:193-198`), so type-to-focus ignores it.
  5. **Space presses "Side chat"**, which toggles the side chat open.
- Failure, split (pane a1 focused, selection made in a1):
  1. Press Escape on the pill.
  2. Focus falls into pane a2's visible composer. Its `on_focus` (`page.luau:1361-1368`) calls `splits.focus("a2")`.
  3. **Escape switches the focused split pane to the other chat.** a1's draft is parked, and the window composer moves to a2.
- How verified (Luau probes):
  - chat_fixture: after Escape, and after a scroll dismissal, `#composer-side-chat button "Side chat" … focused` (base: nothing focused).
  - The fixture's side-tab `on_click` was instrumented in the copy: `app:key("Space")` after Escape printed "SIDE TAB CLICKED".
  - shell_fixture: with focus on `#composer-side-chat`, `app:key("x")` leaves focus there. With focus parked on a sidebar row, `x` moves it to the composer textbox. So letters typed after Escape or after a scroll do not reach the composer.
  - shell_fixture split `row(a1,a2)`: Escape on a1's pill leaves `chat.composer.here = a2`, a1's draft `hello world` parked, and the window composer at x=958 (pane a2). Base: `here = a1`, nothing moved.
- Suggested fix:
  - Do not focus the pill on mount. Handle Escape and Tab for the pill where the keys already go: an `on_key` on the transcript or overlay ancestor that checks `pending` and runs only while a pill shows, or the window's root key path.
  - If the pill must keep focus, then whenever it goes while it or a word holds focus, give the keys back explicitly. `notes.keys()` would do: the composer, as type to focus would. This must happen before `pending:set(nil)` in Escape, in scroll dismissal, in the watch and in each word.
  - Add a test: after Escape, or after a scroll dismissal, the composer textbox (not `#composer-side-chat`) is focused, or nothing is.

### 2. High: Mention in a split pane writes into the other chat's draft, ignores the caret, and loses the keys

- Where:
  - `apps/zgx/ui/screens/chat/lane_tab.luau:1467-1469`. The split pane's `mention` passes `fields[chat]`.
  - `lane_tab.luau:279`. `fields[chat]` is set by every `composer()`, including a split pane's own composer, which is **hidden while that pane is focused** (`lane_tab.luau:1636-1648`).
  - `screens/chat/shared.luau:476-519` `mention_in`.
  - The same code is at `templates/zeron-v2/screens/chat/lane_tab.luau:148, 1204-1206`.
- Failure (selection in the focused pane, the usual case):
  1. Split `row(a1,a2)`, a1 focused. Type "hello world" in the window composer.
  2. Select in a1's reply and press Mention.
  3. `mention_in("a1")` reads `here == a1` (so `mine`) and takes `at` from the **hidden** a1 composer.
  4. Its `field:peek()` (`shared.luau:480`) flushes the frame. The clicked word has been removed, and focus falls into pane a2. `splits.focus("a2")` then runs `shared.show("a2")` (`screens/chat/composer.luau:596`).
  5. `M.text:set(out)` writes **"hello world⏎⏎> Agent: This is a1⏎⏎" into chat a2's draft**.
  6. The `ui.after(0)` focus on a1's hidden field flips the panes back. The window composer still reads "hello world", and the quote sits in a2's draft.
- Failure (selection in the unfocused pane a2): the press focuses a2, and the line does land in a2's draft. But the after-frame focus targets a2's now hidden field. The keys end on `#composer-side-chat`, and the caret is the hidden field's, not the window composer's.
- How verified: Luau probe on `shell_fixture` (split `row(a1,a2)`, fake selection stubbed in the copy). Drafts printed: `DRAFT after a2 hello world⏎⏎> Agent: This is a1`, window composer unchanged. Instrumented trace: `SPLIT FOCUS a2 … page.luau:1367 on_focus ← shared.luau:480 mention_in ← lane_tab.luau:1468 ← annotation_layer.luau:304`, then `SPLIT FOCUS a1 ← shared.luau:515`.
- The report's Mac step U27f-M4 checks only the unfocused-pane case, which half works. It would not catch this.
- Suggested fix:
  - For a split pane (`split == true`), Mention should use the window composer: the default `Shared.notes` mention, which takes `composer_surface.field` while `here == chat`. A pane's hidden composer field should not be registered as the place to type.
  - Fix finding 1, so that no focus fallback can move the split mid-action.
  - Add a split test: Mention in the focused pane and in the unfocused one each lands at the window composer's caret in that pane's chat, the other chat's draft is untouched, and the focused pane stays as it was.

### 3. Medium: Space on a focused word does not press it; it goes to the composer

- Where: `apps/zgx/ui/ds/annotation_layer.luau:508`. The bar's `on_key` hands every single character **and `Space`** to `notes.keys()`, even when the key came from a focused word bubbling up.
- Failure:
  1. Tab to Mention and press Space.
  2. The composer takes focus instead. On the Mac, a space is typed there.
  3. The word is not pressed, and the pill stays. Enter works, so keyboard use is half there. The brief asks for the words to be reachable by Tab, which implies they can be pressed.
- How verified: Luau probe (chat_fixture). Tab focuses `#annotation-mention`. After `app:key("Space")` the textbox `"Message"` is focused, `#annotation-pill` is still shown, and the draft is unchanged.
- Suggested fix: rescue keys only when the bar itself is the target (not a word), or leave `Space` and `Enter` alone while a word holds focus.

### 4. Medium: Cmd+V with the pill showing pastes nowhere (paste at once)

- Where: `apps/zgx/ui/ds/annotation_layer.luau:508` (`not (e.cmd or e.ctrl or e.meta)` skips paste), together with `page.luau:193-198` (`through_control`).
- Failure: select a passage, Cmd+C, Cmd+V.
  - Before U27f, focus was parked, so `typing.key` (`screens/chat/typing.luau:54-57`) focused the composer and the paste followed it.
  - Now the pill holds focus. The pill does not rescue Cmd+V, `#shell-page` marks the key as "through a control", and `clipboard_key` finds no focused editor (zgx-desktop `application.rs:3242-3256`). The paste is dropped.
- How verified: by code reading of zgx `application.rs` (KeyDown, then `clipboard_key`, then Text) and of `typing.luau`. The Luau probe shows the pill still focused after `ctrl+v` and `cmd+v`. The harness cannot deliver a real paste, and base's paste route through `typing_takes` was not conclusive in the split fixture, so this goes on the Mac list.
- Suggested fix: as for finding 1 (no focus on mount). Failing that, rescue Cmd/Ctrl+V the way `typing.key` does.

### 5. Low: the restored upstream test cannot fail if the passage is lost on a failed send

- Where: `apps/zgx/ui/tests/side_chat_parity.test.luau:235-248` ("…and comes back with it if it doesn't go").
- Failure: the test checks only that the **line** `> the whole…` comes back. If `restore` dropped the `quotes` map, the next send would carry only the 72-character line, and the test would stay green. It is faithful to upstream's, which has the same gap.
- How verified:
  - Falsified in the copy: `screens/chat/shared.luau:263` `local all = {}` (restore drops the quotes). The test still passes.
  - A probe that resends after the failure: with the break the resend is `send:side-a:> the whole…`; unbroken it carries `> :` and then the whole passage. The code is right today; the test does not hold it.
- Suggested fix: after the failure, clear `send_fails`, send again, and expect the whole passage in the second `send:`.

### 6. Low: checklist overclaims, and U27e rows ride in U27f's commit

- `SURFACE-CHECKLIST.md:1518` "Keyboard: the pill holds the keys…" is marked `HAVE`. Findings 1, 3 and 4 say it should be `PARTIAL`.
- `:1520` "Side chats, splits and the right-pane Markdown" is rightly `PARTIAL`, but its evidence calls side chats and split panes "one path". That path is what breaks in finding 2.
- Commit `2dfe5e5`'s checklist hunk also changes U27e rows (`:2132` "Footer fold steps…", `:2188` "Chip: model name…", and `:2192` "Chip: suffix gives way…"). Their code (`ds/dropdown.luau`, `ds/model_picker.luau`, `ds/composer.luau`) is still uncommitted in the tree. The Lead should know that the commit claims evidence it does not carry.

### 7. Low (spec note, not verified in a test): the pill vanishes while a reply streams at the end

- Where: `apps/zgx/ui/ds/annotation_layer.luau:179-184`.
- Failure: any offset change of more than a point dismisses the pill. While the transcript follows a streaming reply at its end, the offset moves every frame, so a selection made in an earlier message loses its pill at once.
- This is upstream's own rule (`transcript.luau` at `accccc852`, the `offset` effect), so it is by spec. U22's pill followed its line, though, and Reina often selects while a turn runs. Worth a look on the Mac (add it to U27f-M2): it is a habit change the defaults list does not name. A fix, if wanted, is to dismiss only on a person's scroll (the transcript's wheel time), not on the follow.

### 8. Low (Mac): an input method's first key after the pill

- Where: the same focus move. A non-text node is focused, so zgx has the IME off. The first key reaches the composer through KeyDown and then Text (`application.rs:5059-5067`, `!self.ime_active`), not through the input method.
- Failure: with a Vietnamese (Telex) or Chinese input method, the first character typed while the pill shows probably goes in raw.
- How verified: code reading only. Add it to U27f-M3: type "dd" with Telex while the pill shows and expect "đ".

## Incidental (pre-existing, same at `2dfe5e5^`)

- In a split, Add to chat opens the comment input in the pane, but the keys stay in the window composer. Enter then goes to the composer (the draft changed to "⏎"), not to the comment. Probed in both base and `2dfe5e5`.
- In base, a pill set in chat s2 stayed over chat s1 after a switch (probed). U27f's scroll check happens to clear it when the two chats' offsets differ. Two chats at offset 0 would still carry it until the 200 ms watch runs.

## Checked and found true

- Three words in order, Mention, Add to chat, Ask in side chat, and no Attach. True on the pill, in the selection's context menu (`L.offers`), in a side chat and in the Markdown preview. The suite ran green (16/16 annotation tests in the copy).
- Place: 6 under the last line, right edge at the selection's end; else over the first line; else at the foot, with upstream's `floor` numbers (`foot() + 46 / + 8`). The code matches upstream's `place`.
- Motion: a 4-point rise and fade over 160 ms, a 90 ms fade-out where it stood (`standing()` keeps the last `at`), and no rise with motion reduced. True by code and test. As the report says, upstream's own code is 140 ms in; the brief says 160.
- Escape puts the pill away and keeps the selection. True, apart from where the keys go afterwards (finding 1).
- Mention on the chat page goes in at the caret, sent in full, with nothing staged and no badge. Mention in a side chat goes into its own draft. True. `Quote.insert`'s edge cases were read (caret at 0, at the end or in trailing space, which is `Quote.add`; next to `\n`; mid-word); no defect found.
- "The first character lands after the keys move" (left to the Mac in the report). True by zgx source for keys without an input method: `application.rs` sends `InputEvent::Text` after KeyDown, to the node focused then, and `element:focus()` is synchronous (`zgx-script/src/element.rs:1339`). Input methods: see finding 8.
- Add to chat and Ask in side chat are unchanged from U22 (`add()` and `side()` are untouched), so the delivery stays byte for byte through `notes.add` and the existing block test.
- The upstream side chat test is restored faithfully (`accccc852` lines 229-242; the states became `side_quote_in_draft`). It passes, with the gap in finding 5.
- The v2 `lane_tab.luau` undefined `split` is fixed: `local split = data.split == true` at `:1190`, and it is the only definition.
- No stale pill or focus theft on a remake: after `remake_session` with a selection kept, no pill came back and the composer kept the keys (probed).
- Not run by me: the Rust test `annotation_tests::a_selection_pill_put_away_runs_no_script`, and the full UI and host suites. Building into the shared `target/` while U27e's agent edits the tree was not worth the risk. Its logic (the watch lives only in `Pill`, and the scroll check reads the offset only while a pill shows) reads correctly.
