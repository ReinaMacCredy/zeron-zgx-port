# U27f report: transcript selection, upstream's glass pill with Mention, Add to chat, Ask in side chat

Base: HEAD `3ef8ebb` on `zgx-port-cloud-138`. Cloud, Linux. Working tree only: nothing committed, nothing pushed, no zgx fork change, no `crates/**` or `.maestro/bundle/**` change. Mock only: no real model ran. The one Dev was a mock chat ("Mock 1") on its own engine (RUN_DIR `/tmp/cloud/u27f`, port 27904). It was quit at the end.

Spec: DECISIONS 2026-11-08 "Transcript selection" and `mock/selection-merge.html`, read in full: its three steps, both columns, and the script with its "Thêm Mention của họ" word list. The mockup's Mention note says "insert the excerpt into the middle of what is being typed, no note, no badge".

Concurrency: the U27e agent edited `ds/composer.luau`, `ds/dropdown.luau`, `ds/model_picker.luau`, `composer_place_fixture.luau`, `tests/composer_place.test.luau` and `src/split_tests.rs`, and added `tests/zz_u27e_probe*.test.luau` during this unit. I touched none of those files. `ds/composer.luau` was not needed: the chat page's caret is reached through `ds/composer_surface`'s `field`, which the composer already exports.

## What changed, by feature

| Feature | What changed | Proven by | Layer |
|---|---|---|---|
| The pill | `ds/annotation_layer.luau` `Pill` is now upstream zgx's selection Action, as `ds/transcript.luau` had it at `accccc852`. It has the menu glass (`glass.style(bar, "menu")`), a round shape, a hair inset and a 1 border (`control.contain`), and is 32 high. Each word is a 26-high pill (`$font.size.sm`, medium, `$hover` under the pointer), with no dividers. The words are exactly **Mention, Add to chat, Ask in side chat**, in that order. Attach is gone. Each new selection gets its own pill (the presence is keyed by selection): the old one fades where it stood while the new one comes in. The selection's context menu offers the same three after Look Up, Copy and Select All. | Luau `chat_annotations` "the pill's three words stand under the selection's end…" (order, no Attach, 32 high). Linux Dev drag over a mock reply: `#annotation-pill` with `Mention`, `Add to chat`, `Ask in side chat`. | Luau, Dev |
| Place | `place_of` follows upstream's `place`. The pill stands 6 under the selection's last line, its right edge where the selection ends. If there is no room below, it stands over the first line, starting with it. Failing both, it sits at the view's foot. In the transcript, the foot clears the composer and, while it shows, Jump to latest (`floor`: `foot() + 46` or `+ 8`, upstream's numbers). It is kept 8 inside the view. It is placed once, when the press lets go. | Luau (y = end + 6, right edge = selection's end). Dev: a selection ending at 602,223 gave the pill at 333,229, 269 wide (right edge 602). | Luau, Dev |
| Motion | The pill fades in with a 4-point rise over 160 ms (`outQuad`) and fades out in 90 ms where it stood (upstream's exit). With motion reduced it fades in with no rise. The setting is read as each pill comes (`still` on the pending selection, two presences), so a change applies at the next selection. A scroll of more than a point puts the pill away, as upstream's does, and leaves the selection. | Luau "the pill rises a little into place…": the first frame is 1 to 4 lower than at rest; with motion reduced it is at rest from the first frame. Luau "a scroll takes the pill away, fading where it stood, and leaves the selection". Dev: a scroll on `#transcript` put it away. | Luau, Dev |
| Keyboard | The pill takes the keys as it mounts. It shows no ring, because zgx's `focus` is focus-visible. Tab walks Mention, Add to chat and Ask in side chat, and their ring is `control.ring`. Enter takes the word that has focus. Escape puts the pill away and keeps the selection. A typed letter goes on to the composer through the notes' new `keys` (type to focus): on the chat page through the root's own typing, and in a side chat through its `focus`, because the panel marks its keys as "through a control". | Luau "the pill holds the keys: Tab walks its words, Escape puts it away and keeps the selection", side_chat_parity "typed with a side chat's pill showing, its composer takes the keys; Escape puts the pill away". Dev: Escape removed the pill and the host's `selection` was unchanged. | Luau, Dev |
| Mention | This is upstream's quote-into-draft, brought back on our drafts. It writes the line `> who: excerpt` (`Quote.line`, 72-character excerpt) into the draft **at the caret**, on a line of its own (`Quote.insert`). When the caret is at the draft's end, the result is upstream's `Quote.add` exactly. The whole passage is kept by its line in the draft's `quotes`. `Shared.take` expands the line to `> who:` and the passage (upstream's `Quote.expand`), and `restore` brings the line and the passage back after a failed send. The keys return to the field, with the caret just after the line. Nothing is staged, there is no badge, and the selection is cleared. `who` is upstream's: "You", the reply's model, "A and B", or "N messages" (5 strings restored in both locales). On the chat page the caret is `composer_surface.field`'s, used only while that composer shows the chat. A side chat or split pane uses its own field (`fields[chat]` in `lane_tab.luau`) and puts the line into its own draft. The right-pane Markdown preview puts it into the files' chat, under the file's path. | Luau "Mention puts the passage in the draft at the caret, sent in full; nothing staged, no badge": the caret is moved 4 left, the line lands before "why?", the send carries the whole 130-character passage, and no Annotations block is sent. side_chat_parity "…Mention goes into its own draft, not the chat page's". files_annotations (`> docs/guide.md: Write it`). Dev: draft `Look:⏎⏎> Mock 1: Every turn flows through the same path⏎⏎why?`, composer focused, sent bubble showing the quote block. In the side chat: `Ask:⏎⏎> Mock 1: …⏎⏎what?`, with the chat page's draft still "". | Luau, Dev |
| Add to chat, Ask in side chat | No change from U22: the comment input over the first line, Enter giving the badge and the composer's "1 annotation" chip, and the "Annotations (numbered…)" block byte for byte. Only how you reach them changed. | Luau `chat_annotations` (the 14 U22 behaviours still green). side_chat_parity "a side chat's Add to chat gives its line a badge and its own composer the chip" (the side chat's send carries the block). Rust `a_prompt_carries_its_annotations_as_zeron_writes_them` is still green. Dev: Add to chat, then "why this order?" and Enter, gave `#annotation-badge-1` and "1 annotation". Ask in side chat opened "New side chat" with "1 annotation" on its composer. | Luau, Rust, Dev |
| Upstream's side chat test | Restored from `git show accccc852:…/side_chat_parity.test.luau`: "a passage mentioned in a side chat's draft goes in full, and comes back with it if it doesn't go". It is adapted to our draft: upstream's `chat_lane_draft_*` and `chat_lane_quotes_*` states became the chat's own draft (`lanes_fixture` command `side_quote_in_draft`, which sets its text and `quotes`). The line, the passage, the failing send and the expectations are upstream's. | Luau side_chat_parity, green. | Luau |
| Idle | The pill's 200 ms watch lives only in the pill. The scroll check reads the offset only while a pill shows. Once the pill has gone, with or without the selection, nothing runs. | New Rust `annotation_tests::a_selection_pill_put_away_runs_no_script`: a selection, its pill, then Escape gives 0 script calls over 180 frames. Dev (Xvfb, software rendering, not the Mac's numbers): 0 frames over 10 s with the pill shown, 0 over 10 s after Escape with the selection kept, and 0 over 10 s at rest with a badge. | Rust, Dev |
| v2 | `templates/zeron-v2/screens/chat/lane_tab.luau` has the same `fields[chat]` and `mention`. It also fixes the undefined `split` (NOTES U22): `local split = data.split == true` is now defined in `Tab`, so the v2 split's `on_jump` and `annotate`'s focus read it as main does. | Run through v2 only by the Lead's `zeron_v2_is_in_step` bless | — |

## Falsifications (break, see it fail, restore)

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| Mention at the caret | `mention_in` ignores the caret (`at = nil`) | Luau "Mention puts the passage…" at :302 (the line was put at the end) | green |
| A scroll puts the pill away | the scroll effect turned off | Luau "a scroll takes the pill away…" at :278 (the pill still there) | green |
| Escape | the pill's `on_key` never takes Escape | Luau "the pill holds the keys…" at :332 | green |
| Three words, in order | Add to chat moved before Mention | Luau "the pill's three words…" at :84 and side_chat_parity at :270 | green |
| A side chat's Mention goes into its own draft | `mention_in("chat-1", …)` | side_chat_parity "…Mention goes into its own draft" at :273 | green |
| The passage goes in full (restored upstream test) | `Shared.take` without `Quote.expand` | side_chat_parity "a passage mentioned in a side chat's draft…" at :245 (sent `> the whole…`) | green |
| Reduced motion: no rise | the reduced enter given the rise | Luau "the pill rises a little…" at :301 (176, expected 172) | green |
| Idle once the pill has gone | a watch left running after the pill went | Rust `a_selection_pill_put_away_runs_no_script`: 15 calls, not 0 | green |

## Test results

Run on the final tree, with the U27e agent's edits in the same tree, compared by `/tmp/cloud/compare.sh` against `cloud/base-{ui,host}.reds`:

- **UI** (`zgx test ui`, full, `/tmp/cloud/u27f-ui.log`): 1436 passed, 9 failed. **No new red.** The 9 are the baseline's Linux-only reds: two Appshots tests, the editor menu, the settings link, the plugin page under Plugins, About, the Settings tab list, the Appshot hotkey on Shortcuts, and "a letter or Cmd+V goes to the composer". There were no time-budget reds. The annotation tests (16) and side chat tests (71) were rerun alone after the last edit: green.
- **Host**: I ran only the bin tests (`cargo test --no-fail-fast --bin zeron-zgx`, `/tmp/cloud/u27f-host.log`): 638 passed, 8 failed, 21 ignored. I did not run the 15 integration binaries; the Lead's full `--tests` run covers them. That is why compare.sh lists 7 base reds as "fixed": they live in binaries this run left out. Two reds are new against the base list, and neither is from this unit:
  - `plugins::official::tests::zeron_v2_is_in_step_with_the_default`. Expected: it names `screens/chat/lane_tab.luau` (mine, v2 copy brought over) and `screens/shell/page.luau` (the U27e agent's edit). The Lead blesses with `ZERON_V2_BLESS=1`.
  - `split_tests::a_side_giving_way_steps_nothing` ("the panel's left stepped from 307 to 1003.96"). It is red with all nine of my UI files put back to HEAD, so it is not mine. It follows the U27e agent's uncommitted `screens/shell/page.luau` and `src/split_tests.rs` edits.
- The new Rust test `annotation_tests::a_selection_pill_put_away_runs_no_script` and the three older annotation host tests are green.

## Defaults Reina should see at acceptance

1. **The pill stands under the selection's end** (upstream), not over its first line centred on it (gpui, and U22's default 4). It goes over the first line only when there is no room below.
2. **A scroll puts the pill away**, and it fades where it stood. It no longer follows its line.
3. **Mention's line names who said it.** The agent receives `> Opus:` (the reply's model, "You", "A and B" or "N messages") and then the passage. U22 had dropped the speaker for annotations, and annotations still carry none: Zeron's block has no place for it.
4. **Mention goes in at the caret** (the brief and the mockup). Upstream appended at the draft's end. The two are the same when the caret is at the end. A composer never focused may have its caret at 0, in which case the line goes at the top.
5. **The pill takes the keys when it shows**, so that Tab and Escape reach it. Typing still goes to the composer. Escape pressed in the composer is the composer's own (it may stop a turn under the setting), not the pill's.
6. **The fade-in is 160 ms** (the brief and the mockup). Upstream's code is 140 ms. The 90 ms fade-out is upstream's.
7. **The selection's context menu offers the same three words** (Look Up, Copy, Select All, then Mention, Add to chat, Ask in side chat).
8. **Each new selection gets its own pill**: the old one fades in place while the new one rises.
9. The three-word pill is about 270 to 315 points wide. In a narrow side chat it is held 8 inside the view, so its right edge may not meet the selection's end.

## Rows left, with reasons

- **Pill look** (glass, blur, colour, legibility over text in both themes and with transparency off): PARTIAL until Mac proof U27f-M1.
- **Motion feel**: PARTIAL until U27f-M2. The numbers are tested; the feel is not.
- **Split panes**: wired through the same `lane_tab.luau` path as side chats, but not tested on a split fixture (U27f-M4). The checklist row "Side chats, splits and the right-pane Markdown get the same pill" stays PARTIAL for this.
- **Typed text after the keys move**: the Luau runner sends a key without its text event. The tests prove only that the composer takes the keys. Whether the first character lands is U27f-M3.
- No upstream PR was named, so there is nothing to read on the Mac.

## Mac proof list

- **U27f-M1 pill look.** zgx Dev 60 (`zeron app launch --zgx --mock --n 60`), a mock chat with a reply ("hello mock"). Drag over the reply's first line from mid-word to near its end. Shots `shots/u27f-m1-pill-{dark,light}.png`. The pill should be 32 high, 6 under the selection's last line, its right edge at the selection's end, with words of 26 and a hair inset. Sample its fill and edge beside Jump to latest, which uses the same menu glass, and over busy text in both themes. Then turn Settings > Appearance transparency off: the pill turns solid. Name any part that is hard to read ("no hard-to-read transparency"). Then select at the bottom line above the composer: the pill moves over the first line. Then select in a narrow side chat (panel 360 wide): the pill stays 8 inside.
- **U27f-M2 motion.** Same Dev. Run `zeron app frames` during a selection: the pill fades in and rises 4 over 160 ms. Scroll while it shows: it fades out in 90 ms where it stood, with no jump. Select again without clicking elsewhere: the old pill fades as the new one rises. Turn on Settings > Reduce motion: the pill fades with no rise. Record the frame counts beside the Linux numbers (12 for drag plus fade-in, 7 for fade-out). Report the feel to Reina against the mockup `mock/selection-merge.html`.
- **U27f-M3 keys.** After a mouse drag, the pill shows no focus ring. Tab rings Mention, then Add to chat, then Ask in side chat. Enter on Add to chat opens the comment input, focused. Escape puts the pill away and leaves the selection highlighted. Type "a" with the pill showing: "a" lands in the composer, both on the chat page and in a side chat (Ctrl+;), with no character lost.
- **U27f-M4 splits and preview.** Open a split (the tree split) with two chats. Select in the pane that does not have focus and press Mention: the line goes into that pane's chat's draft, its composer takes the keys, and the other chat's draft is untouched. Then press Add to chat there: the badge and chip go on that chat. Open a `.md` in the right pane (Files, rendered), select and press Mention: `> docs/<file>.md: …` lands in the chat's draft.
- **U27f-M5 Mention end to end.** Type "Look at this: why?", click before "why?", select a long reply paragraph and press Mention. The line lands between, with the caret after it. Send on the mock chat. The bubble shows the quote block in full, and the engine's prompt (Dev engine log) has `> Mock 1:` and then the whole passage. Open the same chat in gpui Dev 72: the zgx message reads as a plain `>` quote.
- **U27f-M6 idle.** `zeron app frames` over 10 s idle with a badge and nothing focused, over 10 s with the pill shown, and over 10 s after Escape with the selection kept. All must be 0. Baseline at `3ef8ebb`.

## Files touched

UI:
- `ds/annotation_layer.luau`: the pill, its place, motion, keys, Mention, scroll dismissal, and `Notes.mention`/`keys`.
- `ds/transcript.luau`: `who` (upstream's), `floor`, header.
- `ds/quote.luau`: `insert`.
- `screens/chat/shared.luau`: `mention_in`, and `notes`' default `mention` and `keys`.
- `screens/chat/lane_tab.luau`: `fields[chat]`, `mention`, `keys_here`.
- `locales/en.json`, `locales/zh-Hans.json`: `ds.annotation.mention` and `ds.transcript.{you,agent,several_messages,two_names,n_messages}`, with upstream's zh-Hans wording. The `spend` reformat was undone. `ds/locale_en.luau` was regenerated.

Fixtures and tests:
- `lanes_fixture.luau`: `fake_selection` and `side_quote_in_draft`.
- `tests/chat_annotations.test.luau`: 3 rewritten (placement, scroll, input under the line) and 3 new (Mention, keys, rise).
- `tests/side_chat_parity.test.luau`: 1 restored and 3 new.
- `tests/files_annotations.test.luau`: extended with the three words and Mention.

Host: `src/annotation_tests.rs`, one new test.

v2 copies changed (the Lead blesses): `ui/templates/zeron-v2/screens/chat/lane_tab.luau`.

Checklist: in `### Text annotations: selection and pill`, rows rewritten for upstream's place, scroll, look, keys and motion, and 4 rows added (Mention, Keyboard, Motion, Side chats/splits/preview). In `### Text annotations: comment input`, the "Input opens above…" evidence. Region counts: Annotations 93/23/20/0/136, Total 1025/598/1436/58/3117. The composer chip and delivery rows are unchanged; they are re-proved by the suites above.

Shots (layout only, Xvfb): `.maestro/topic/zgx-port/shots/u27f-linux-pill.png`, `u27f-linux-badge.png`, `u27f-linux-side.png`, `u27f-linux-side-mention.png`, `u27f-linux-scrolled.png`.

No new setting. Folders left: `/tmp/cloud/u27f` (the Dev's data, quit) and scratchpad backups.

## Incidental findings, not fixed

- `ds/annotation_layer.luau` `L.Here`'s `h = 0` holder logs a zgx layout warning, "each · column: zero height with a child", on every row with a badge. This dates from U22 and is unchanged here.
- In a narrow transcript (a side chat open beside it), U22's badge, 28.5 over the line at the column's right edge, sits over the words of the line above (`u27f-linux-side.png`: over "marks it"). This is gpui's placement as U22 ported it. Judge it on the Mac with U22-M3.
- `NOTES.md` "U22 (cloud) defaults" still says "the pill stands over the first line". The bundle is outside this unit's scope; the Lead should update it.

## After review

Fixes for `u27f-review.md`. Base: HEAD `a29252c`, working tree only, nothing committed, mock only, no Dev launched (see "Not run"). Each fix has a Luau test that fails on `a29252c` and passes now. Each was also falsified on the fixed tree (break it, see it fail, restore). The "before" runs used a copy of `a29252c`'s `apps/zgx/ui` with the new tests and fixtures in the scratchpad.

### The approach for findings 1, 3 and 4: the pill takes no keys

The review offered two fixes: don't focus the pill on mount, or keep the focus and hand the keys back each time the pill goes. I took the first. The press that makes a selection leaves the keys parked. If the pill never takes them, every key path stays exactly as it was before U27f: type to focus, Cmd+V, the input method's first key (finding 8), and a split's focus. Each of those then works with no code of its own. The second fix would need four separate hand-backs (Escape, a scroll, the watch, each word). It would still leave Cmd+V and the IME on a non-text node.

- **Escape and Tab with the keys parked.** Nothing is focused, so these keys reach only the window's root. `ds/annotation_layer.luau` `M.key` handles them for the layer whose pill shows (the one settled last). The root calls it first, through `screens/chat/typing.luau` `pill_key`, from `screens/shell/init.luau`'s `on_key`, before the chat's Escape (stop the turn). It does nothing when a key comes through a control (`through_control`), while an editor holds the keys, or while a word holds them. So Escape in the composer is still the composer's own.
  - Escape puts the pill away and keeps the selection.
  - Tab focuses Mention, and Shift+Tab focuses Ask in side chat. Tab then goes on from word to word, as zgx's Tab does.
- **A word holding the keys** (reached by Tab, or pressed with the pointer). Before the pill goes, `away()` blurs it, in every case: Escape, a scroll, the 200 ms watch, a word's action, and `L.clear`. The keys go back to parked instead of falling to zgx's removed-focus fallback (the composer's Side chat tab, or another split pane's composer, which then took the split's focus). The bar's `on_key` now sees only keys that come from a word:
  - Escape puts the pill away.
  - A letter, or Cmd/Ctrl+V, goes on to the composer (`notes.keys`, type to focus).
  - Space and Enter are left to press the word.

### Per finding

| # | What changed | Test (fails on `a29252c`, passes now) | Falsified |
|---|---|---|---|
| 1 High | As above: the pill and its words take no keys on mount (`focusable`/`on_mount` focus removed). `M.key` at the root handles Escape and Tab. `away()` blurs before every put-away. | chat_annotations "the pill leaves the keys where they were: Tab walks its words, Space presses one, Escape or a scroll puts it away and parks them" (on `a29252c`: `:357`, pill focused). shell_keyboard "with a selection's pill shown or put away, a letter or a paste still goes to the composer, and Space presses a word": on the real shell, after Escape the next letter focuses the composer (on `a29252c`: `:202`). split_jump "a selection's pill in a split's pane never moves the split: Escape or a word leaves the focused pane as it was": `here` stays a1 and the window composer keeps "hello world" (on `a29252c`: `:106`). side_chat_parity "typed with a side chat's pill showing, its composer takes the keys; Escape puts the pill away and leaves them parked" (on `a29252c`: `:286`). | Focus on mount put back: all four fail (`:357`, `:286`, `:202`, `:106`). `away()` without the blur: chat_annotations `:369` (`#composer-side-chat … focused`), shell_keyboard `:222` (the same), split_jump `:119` (`here` became a2). `M.key` cut from the root: chat_annotations `:376`, side_chat_parity `:294`, split_jump `:109` (the pill stays after Escape). |
| 2 High | `screens/chat/lane_tab.luau`: a split pane's Mention is now `Shared.notes`' default, the window composer's caret while `here` is that chat, as on the chat page. A split pane's own composer (hidden while focused) is no longer registered in `fields`. With finding 1 fixed, no removed-focus fallback can move the split mid-action. The v2 copy has the same Mention change. The v2 `composer()` has no `split` argument, so its `fields` stay as they were and are no longer read for a split. | split_jump "Mention in a split's pane writes into that pane's chat at the window composer's caret; the other chat's draft is untouched". The caret is set before "world". Mention in the focused pane a1 gives `hello⏎⏎> Agent: This is a1⏎⏎world` in the window composer, with `here` still a1 and a2's draft clean. Then a selection in a2 (the press focuses a2), and Mention lands in a2, while a1's kept draft is unchanged. On `a29252c`: `:141`, the window composer was still "hello world". | Split Mention through the pane's own field, and that field registered again: `:141`. |
| 3 Medium | zgx names Space `" "` in a key event (`zgx-script` `lower.rs` `key_name`), so the bar's rescue (`utf8.len(e.key) == 1`) took it as a letter. Its check for `"Space"` never matched. A letter is now one character that is not `" "`, with no Cmd, Ctrl or Meta. | chat_annotations (same test): Shift+Tab to Mention, then Space, and the line is in the draft. shell_keyboard (same test): Tab to Mention, then Space, gives the draft `> Agent: This is a1⏎⏎`, with no side chat opened. | Space treated as a letter again: chat_annotations `:388`, shell_keyboard `:235`. |
| 4 Medium | With the keys parked, Cmd+V reaches the root's `typing.key` as before U27f. From a word, the bar sends Cmd/Ctrl+V to `notes.keys`, which focuses the composer, and the window's paste then follows. | shell_keyboard (same test): Tab to Mention, then Ctrl+V, and the composer textbox is focused. The parked case is the root's own route. On Linux the harness's Ctrl+V sets both `cmd` and `ctrl`, which `typing.key` declines (the baseline red "a letter or Cmd+V goes to the composer"). So a real paste with the keys parked goes to the Mac (U27f-M7). | Covered by the "focus on mount" break above (the word path); the root path is unchanged code. |
| 5 Low | side_chat_parity "a passage mentioned in a side chat's draft…" now clears the failure and sends again. It expects the whole passage in both `send:` calls. | That test. | `restore`'s `quotes_with` starting from `{}` (`shared.luau:263`, the review's break): `:254`, expected 1 to be 2. |
| 6 Low | `SURFACE-CHECKLIST.md`. "Keyboard" is rewritten for the new behaviour and is now `PARTIAL (Mac proof U27f-M3, U27f-M8)`: a real paste with the keys parked and an input method's first key cannot be proven here. "Side chats, splits and the right-pane Markdown" is now `HAVE`: split panes are tested, and the evidence no longer calls side chats and splits "one path". "Mention" evidence gains the split case and the resend. Region counts are unchanged (one HAVE→PARTIAL, one PARTIAL→HAVE: Annotations 93/23/20/0/136). For the Lead: the U27e rows that rode in `2dfe5e5`'s checklist hunk now have their code in `a29252c`. I left them as they are. | — | — |
| 7 Low | Not fixed: on the Mac list (U27f-M9). A scroll dismissing the pill is upstream's rule, which the brief asks for. The fix the review offers (dismiss only on a person's scroll) needs a signal the transcript lacks. Its wheel time (`wheeled_at`) misses keyboard and scrollbar scrolls. A pill that stays through the follow would also have to ride the offset, or it would stand away from its text. That is a default for Reina to choose, not a bug. | — | — |
| 8 Low | On the Mac list (U27f-M8). Since the pill no longer takes the keys, the first key with a pill showing takes the same path as type to focus with no pill (KeyDown at the root focuses the composer, then Text), so the pill adds no IME difference of its own. Whether type to focus loses an input method's first key is the same before and after U27f. | — | — |
| Incidental (pre-existing at `2dfe5e5^`) | In a split, Add to chat: the press focused the word, and the word's removal let focus fall into the other pane's composer, so the keys left the comment input. `away()`'s blur fixes it. | split_jump "Add to chat in a split's pane gives the comment the keys: Enter takes the comment, not the window's composer": the comment is focused, a typed key stays in it, Enter gives a1 its badge, and the window composer still reads "hello" (on `a29252c`: `:164`, the comment not focused). | `away()` without the blur: `:164`. |

The review's other incidental finding (a pill from s2 standing over s1 after a switch until the watch runs) is not addressed: it was not asked, and it is unchanged.

Default 5 in "Defaults Reina should see" changes. It now reads: **the pill takes no keys**. Typing, a paste and a split's focus go on as with no pill. Tab with the keys parked reaches its words, and Escape puts it away. Escape pressed in the composer is still the composer's own.

### Fixtures

- `chat_fixture.luau` and `lanes_fixture.luau`: the root gets the shell root's `on_key`: `typing.pill_key` in both, and type to focus (`typing.key`) in `lanes_fixture`. The side chat tests (70) are green with it.
- `shell_fixture.luau`: the `fake_selection` stand-in (the review stubbed it in its copy). It falls back to the real `read` and `clear` while unset, so no other shell test changes.

### Test results

Touched tests, run by name and all green:
- "annotations" (16)
- "side chat" (70)
- "Jump to latest" (4)
- "split's pane" (5)
- "with a selection's pill shown" (1)
- "a passage mentioned" (1)

Full runs, compared by `/tmp/cloud/compare.sh` against `cloud/base-{ui,host}.reds`:

- **UI on the shared tree** (`zgx test ui`, `/tmp/cloud/u27f2-ui.log`): 1436 passed, 13 failed. There are 4 reds beyond the baseline's 9, all in the peer thread's half-edited area, in files this pass never touched:
  - `review_plugin` (2)
  - `plugins_devices` "this computer's actions name no device…"
  - `plugins_in_place` "with none installed, a search…"
- **UI on a clean copy** (`a29252c`'s `apps/zgx/ui` plus exactly this pass's files, in the scratchpad, `/tmp/cloud/u27f2-ui-clean.log`): 1440 passed, 9 failed. **No new red.** The 9 are the baseline's Linux-only reds, including shell_keyboard "a letter or Cmd+V goes to the composer" (Linux `cmd` and `ctrl` both set).
- **Host** (`cargo test --no-fail-fast --tests`, `/tmp/cloud/u27f2-host.log`; built with the peer's `src/chat.rs` and `src/settings.rs` edits in the tree): 677 passed, 13 failed, 21 ignored.
  - New: only `plugins::official::tests::zeron_v2_is_in_step_with_the_default`. This is expected, and the Lead blesses it.
  - Fixed against the base: `split_tests::a_dragged_sidebar_edge_builds_no_list`.
  - The four `annotation_tests` are green, including `a_selection_pill_put_away_runs_no_script`. Its Escape now reaches the pill through `chat_fixture`'s root.

### v2 files changed (the Lead blesses)

- `ui/templates/zeron-v2/screens/chat/lane_tab.luau`: a split pane's Mention uses the default.
- `ui/templates/zeron-v2/screens/shell/init.luau`: the root's `on_key` calls `typing.pill_key` first.

`zeron_v2_is_in_step` stays red until the bless.

### Files touched after review

- `ds/annotation_layer.luau`
- `screens/chat/typing.luau`
- `screens/shell/init.luau`
- `screens/chat/lane_tab.luau`
- the two v2 copies above
- `chat_fixture.luau`, `lanes_fixture.luau`, `shell_fixture.luau`
- `tests/chat_annotations.test.luau`, `tests/side_chat_parity.test.luau`, `tests/shell_keyboard.test.luau`, `tests/split_jump.test.luau`
- `SURFACE-CHECKLIST.md` (3 rows)

No host (`src/`) change. No string or locale change.

### Not run

No Dev launch. A peer thread started editing the tree during this pass (review/plugins and settings files: `screens/chat/review.luau`, `screens/plugins/*`, `src/chat.rs`, `src/settings.rs` and others; none of mine). A Dev built from that half-edited host would prove nothing about this unit. The keys are proven in Luau on the real shell (`shell_fixture`). The typed character itself landing is U27f-M7.

### Mac proof additions

- **U27f-M7 keys after the pill.** zgx Dev 60, a mock chat with a reply.
  1. Chat page. Select in the reply, press Escape, then type "abc" at once: "abc" lands in the composer with no character lost. Do the same after a scroll dismissal, and after Tab to Mention then Escape.
  2. Copy a passage (Cmd+C), select again, and press Cmd+V with the pill showing: it pastes into the composer at once. Do it again after Escape.
  3. Tab to Add to chat and press Space: the comment input opens, and no space is typed in the composer.
  4. Side chat (Ctrl+;): the same three steps; the letters land in the side chat's composer.
  5. Split (two mock chats, a1 focused): select in a1 and press Escape; the focused pane stays a1. Tab to Mention, then Escape: still a1. Then press Add to chat in a1, type "why" and press Enter: the comment gets it, and a1's line gets badge 1.
- **U27f-M8 input method's first key.** Same Dev, Vietnamese Telex.
  1. Select in a reply and, with the pill showing, type "dd": the composer shows "đ".
  2. Repeat after Escape.
  3. Compare with no selection at all (base type to focus). Any difference between the three is the pill's. If all three lose it, that is type to focus's and pre-existing.
- **U27f-M9 a streaming reply.** In a mock chat whose reply streams for a few seconds (the mock harness's long reply), select in an earlier message while the transcript follows the end. The pill goes at once: upstream's "a scroll takes it away", because the follow moves the offset. Show Reina and ask whether to keep this rule or change it to "only a person's scroll", with the pill riding the follow (the review's low 7). Record the choice in DECISIONS.
- **U27f-M10 split Mention.** Split with two mock chats.
  1. Type "hello world" in a1 and click before "world". Select in a1's reply and press Mention: the line lands at the caret in a1's draft, the window composer keeps a1, and a2's draft is untouched.
  2. Select in a2 and press Mention: a2 becomes focused, and the line lands in a2's draft, in the window composer.
  3. Switch back to a1: a1's draft is as left.
