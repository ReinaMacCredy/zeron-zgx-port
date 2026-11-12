# Lane A report (items 3, 5, 6, 11, 12)

Branch `lane-a`, worktree `.maestro/worktree/lane-a`, Dev 82 (port 49882, launcher in the lane's scratch `dev82.sh`).

## 12. Long context switch forgets its stop

- Cause: `ds/model_picker.luau` turned the switch on at the last long stop (Auto = 1M), on click and on Enter. Turning it off writes only `contextWindow = 200k`; `autoCompact` stays in the chat's options, so the pick was there to return to.
- gpui note: gpui does the same as zgx did (`pickers.rs` `toggle_context_window` -> `context_long_stops(..).len()`, its test at `pickers.rs:14648` ends `enter -> (None, None, 5)`). The fix follows Reina's ask, a deliberate divergence from gpui.
- Fix: on, the switch writes `chosen(autoCompact)` (the kept stop, Auto when none was picked).
- Commit: 1664a15d6.
- Check: `zgx test ui "the context card"` -> 2 passed (test extended: 600K picked, 200K, switch on -> autoCompact 600k, readout "compacts at ~567K").

## 11 + 13A. Cache time in the footer, one context chip

- Cause (11): the gpui stats chip (and its cache clock) was removed by DECISIONS 2026-11-08 / U27d; the cache time only lived in the ring's card. This reverses U27d-M5 ("footer has no stats chip") for the clock alone, as the coordinator asked, folded into 13A.
- Fix (13A, spec brief-13A-14A.md, mockup option A):
  - `ds/context_usage.luau` `M.Chip` (node id `composer-context`, children `composer-context-percent`, `composer-context-clock`): footer ring (16/6/1.8) + percent in `ink` + " · " + clock glyph + gpui `Cache::short` word ("4m", "41s", "cold"); 24 high, 6 side padding, 5 gap, `$radius.lg`, hover wash, card on hover/focus. Ring and percent only with a window; cache part only with a known TTL; chip hidden when neither.
  - `M.PlanChip` (id `composer-plan`, word `composer-plan-word`): agent mark + "5h 82%" in `usage_ink`, only when a window of the account in use is >= 0.8 (`PLAN_NEAR`). Opens the same card.
  - Card: `PlanPart` (id `composer-context-plan`, rows `composer-context-plan-<5h|Weekly|..>`): "<agent> <plan> · plan", one row per window "82% · resets 5:45 AM" (resets via ds/provider_card `when_words`, the app's clock/weekday words, not the mockup's "2h 10m") + 4 px meter.
  - `ds/session_stats.luau`: `cache_short`, `running_low`, `next_change` restored from 3ef8ebb73^, `use_word` (one `ui.after` per word change, no 1 s timer).
  - `ds/model_picker.luau`: `usage_ring` removed from the chip's trail (fast glyph stays); `Account.windows` added. `screens/chat/shared.luau` passes `windows`. `src/agents.rs` `device_accounts_value` adds each window's `resets` (epoch s).
  - `ds/composer.luau`: toolbar.end = model, PlanChip, Chip (all inside `right_w`, so the fold counts them). Old `ring()` kept only for the demo `context` prop.
  - Locale: `ds.session_stats.cold`, `ds.session_stats.cache`, `ds.composer.context.window_session|window_week|window_day|plan|plan_window` in locale_en.luau, en.json, zh-Hans.json.
- Commit: 06d285122.
- Checks: `zgx test ui` "composer place" 9/9, every model_accounts test (11, incl. new "the plan shows on the footer from 80% of a window, its card listing each"), "side chat's composer has the chat page's context ring", chat_working_row "context card" x2, "session stats" -> all ok. `cargo test --bin zeron-zgx a_device_lists_only_agents` ok (asserts `resets`), `cargo test --bin zeron-zgx i18n` 4 ok. `zgx lint ui` 0 errors. (`zgx check` not run: luau-lsp not installed.)
- Follow-up commit 37f26d54c: `cargo test --test hover_cards` failed at 06d285122 (`tooltip = M.Card {...}` reads as an unframed constructor to that check); the chip now builds the same card through a local `card()`. After: hover_cards 2/2, chat_paste 1/1, design_lint 2/2 (`cargo test --test hover_cards --test chat_paste --test design_lint`).
- Proof: `composer_place_fixture.luau` (new states `test_place_stats`, `test_place_windows`) in a fixture window, shots/lane-a/13a-footer-{calm,plan,ctx,cold}-{dark,light}.png (calm and plan with the card drawn in place).
- Differences from the mockup: card heading row says "Cache" (existing) not "Prompt cache"; resets as clock time/weekday (app convention); the fixture's Opus has no effort so "High" is absent in the shots.

## 6. Skill and command chip icons off centre

- Measured (device px, 2x): in the field the icon was centred exactly on the label's caps (wand 11-32, "S" 12-31, pill 6-37) and the lowercase sat 2 px lower (x-height centre 23.5 vs 21.5). In the sent bubble the icon sat 1 px above the caps (wand 12-34, "S" 14-34). Reina's 1x shots show the same: wand 14-25, "S" 15-24, lowercase 18-24; ⌘ 6-17, "f" 7-17. gpui also centres on the caps (`composer/chip.rs` `label_center_offset`), so this is not a port gap but how a mostly-lowercase label reads.
- Fix: the icon sits on the label's middle (between the caps' and the x-height's centre): `ds/references.luau` `M.lowered(name, size, dy)` draws the icon's SVG `dy` points lower in its box (viewBox shift); the field's chip uses dy 0.5, the bubble's (`ds/markdown.luau` `invocation_chip`) dy 1. No fork change needed. After: field wand 12-32, ⌘ 12-33; bubble wand 14-36, ⌘ 14-37 (x-height 19-34, caps 14-34).
- Commit: b074b3332.
- Checks: `zgx test ui` "chip" 46/46, "lists the agent's commands" 2, "lists the skills" 2, "a command picked lands" 1, "skill" 13: all pass. Layout tweak, so no new test.
- Proof: shots/lane-a/6-composer-chips-{before,after}-light.png, 6-bubble-chips-{before,after}-light.png, 6-composer-chips-after-dark.png, 6-bubble-chips-after-dark.png (Dev 82, Geist).

## 3. A long paste as gpui's pasted-text attachment

- Cause: see findings below: zgx made the file but tiled it above the draft; gpui puts an inline chip at the caret and sends its link.
- Fix:
  - `ds/references.luau`: kind `pasted` (shown as the first line's 20-grapheme preview between the chip's NBSP slots; link `[Pasted text N.txt](zeron-attachment:N)`; drawn with the composer chip wash and the .txt file icon; no recolouring of its words; decoded back from that link).
  - `screens/chat/shared.luau` `paste_text(text, of, insert)`: writes the file as before; the chip goes in at the caret (ds/composer passes `insert` = `replace_selection`); a write that fails, at once or later, leaves the words where the chip stands. The cargo item is `inline`, carries `shown`. `take()` drops an inline item whose link is gone from the words (gpui unstages it). `remove_cargo(_of)` takes the chip out of the words too (gpui `remove_attachment_chips`). `open_pasted` turns the chip back into its words in place.
  - `ds/composer.luau`: the strip and "has cargo" skip inline items.
  - Sent bubble: `ds/markdown.luau` draws a `zeron-attachment:N` link as a mention chip (file icon by its name); `ds/user_message.luau` drops the attachment that chip names from the strip and opens the pasted-text viewer on the chip.
- Threshold unchanged: 5,000 characters (gpui `PASTED_TEXT_MIN_CHARS`), zgx already matched.
- Commit: 16da2357a.
- Checks: `zgx test ui "paste"` 15/15 (new: "paste: the chip stands in the words at the caret, its first line, and goes as gpui's link with its file; deleted, the file stays"; "a pasted chip pressed..." adjusted: its at-caret branch now runs with the chip already gone from the draft), "kinds" 30, "mention" 19, "markdown" 7; lint 0 errors.
- Follow-up commit d00657504 (review): the chip goes in at its own composer's caret (side/split too, `insert` is that field's); `take()` re-links chips by their words when the `ds.references` map is gone (longest label first, `M.find_chip` keeps twins of one first line apart), and sends a paste whose file hasn't landed as its plain name (gpui `demote_unattached_mentions`); a write landing or failing after the draft moved on no longer touches the next draft. Test extended (map cleared, two pastes of one first line -> both links, both files). `zgx test ui "paste"` 15/15.
- Raw-link sites checked: `zeron-file:` is special-cased only in markdown (now also `zeron-attachment:`), transcript link making, the files workspace opener and file_links; user-row `copy` keeps raw links for every kind (unchanged).
- Dev 82 proof: shots/lane-a/3-draft-chip-light.png ("see [≡ # Spec: Uploader ser…] please", no tile), 3-sent-bubble-light.png (bubble shows the inline "Pasted text 1.txt" chip, no strip chip; upload `2a2d58f1-Pasted_text_1.txt` landed in the Dev's uploads).
- OPEN: on Dev 82, clicking the sent bubble's chip did not open the viewer (a debug probe in `user_message`'s `open` never fired, so the click doesn't reach that handler on a real row; the headless fixture path wasn't tested). Needs a look at how the transcript row's link click is routed.
- Not done: clicking the chip inside the field (gpui: "Click to show in text field") has no editor hook in zgx; the item's strip action covers it. Dev proof pending (Dev 82 is busy with item 5's agent).

## 14A. Collapse a long draft

- Fix (`ds/composer.luau`): `long` = opened and (wrapped words over 6 rows, or the strip's opened height over 1.5 rows of its tallest tile); `collapsed` state. Collapsed: the text box is 3 rows (`COLLAPSED_LINES`), the draft div fades its top by a row (`fade = { LINE, 0 }`, `overflow = "hidden"`), the head shows `mini_strip()` (id `composer-mini-strip`: 28 pt thumbnails, `$radius.lg`, then "+N" `composer-mini-more`, as many as fit). Toggle `composer-collapse` (24 high, quiet ink, hover wash, "Collapse"/"Expand", chevron turned up collapsed) at top 6 / right 8; with nothing over the words it takes a 24 pt row of its own (`toggle_room`). Toggling gives the keys back to the field so its caret rows (the end) stay in view. ⌘⇧↓ toggles (field's `on_key`). Opens again when the draft empties (a send), when `long` ends, and when `snap` moves (the composer shown for another chat). Heights go through the existing `eased` (220 ms out(3), at once with reduced motion; no separate 120 ms crossfade). Locale `ds.composer.collapse|expand|more`.
- A bug met on the way: an effect that read `collapsed:peek()` first never subscribed to its other inputs; it reads them first now.
- Commits: 8fc2a4b41; and 7f1c1e2a9 (13A follow-up: the "composer footer: everything else folded" test's narrow widths +50 pt for the chip's percent; it failed at 06d285122).
- Checks: new UI test "composer place: a long draft collapses to its last rows by its toggle or ⌘⇧↓, keeps taking words, and a send opens it again" (6 rows: no toggle; 12: toggle; collapsed box 66; 13 rows still 66; ⌘⇧↓ twice; emptied then long again: opened). `zgx test ui "composer"` 88/88 after the fold-test fix ("composer place" 10, "composer footer" 3). Lint 0 errors. Note: in the headless test the toggle's visible word lagged its label by many frames, so the test reads the accessible name; on the fixture window it changes at once.
- Follow-up commit 525d7d945 (review): collapsed box = min(natural, 3 rows), fade only when the words overflow it; the strip keeps 72 pt clear at its right while long (the mockup's `.atts` margin).
- Differences from the mockup: with nothing over the words the toggle takes its own 24 pt row (the mockup lets it overlap the first line); no separate 120 ms crossfade under reduced motion (the pill's measures jump, as everywhere in the composer).
- Proof: shots/lane-a/14a-{expanded,collapsed}-{dark,light}.png (fixture window, 12 rows). The attachments case (10 chips -> mini strip) still to shoot on Dev 82.

## 5. Caret and composer jump after coming back to a page

- Done by a sub-agent; full notes: lane-a-item5-notes.md. Cause: a remade composer's editor drew its caret and scroll from estimated (unshaped) wrapped-line heights, then shaped the visible lines; no later draw fixed it. Fix in the zgx fork (`crates/zgx/src/widgets.rs`, the draw re-places caret/scroll after shaping its band, max 4 passes): fork commit eac1fcf2a pushed to origin/zeron-fork (also carries lane-f's 734835b6f, 9542cc621), test `crates/zgx/tests/editor_wrapped_estimate.rs`. Lane rev bump bd4715b91.
- Checks: fork editor tests 184 pass; Dev 82 12/12 + 6/6 round trips good; `zgx test ui "composer"` 88/88 with the new CLI (scratchpad/zgx-cli-lane-a5/bin/zgx). Shots 5-{before,after}-{light,dark}.png, 5-after-newchat-light.png.
- After the bump, re-ran with the new CLI: paste 15, plan shows 1, account 20, context card 5+2, session stats 1, chip 47 (after fixing two restore tests, e3e13125a), skill 13, side chat 7, mention 19, kinds 30, markdown 7, attach 7, drop 11, draft 53, queue 26, send 32, sent 37: all pass.

## Left
- 3: sent-chip click on a real row (above). 14A: the 10-attachment mini-strip and chat-switch reset not shot on Dev. 13A: narrow-width shot not taken. 6: icons now sit 0.5-1 px below the pill's centre (Lead's call).
- Disk: ~13 GB in ~/.Trash/i5-scratch-target (sub-agent's instrumented build) until the Trash is emptied.
- Dev 82 and the fixture window are quit; the running app has the old code until rebuilt.

## Branch lane-a (on 279cc5610), commits
1664a15d6, 06d285122, b074b3332, 16da2357a, 7f1c1e2a9, 8fc2a4b41, d00657504, 525d7d945, 37f26d54c, bd4715b91, e3e13125a. Not merged, not pushed. 5 is with a sub-agent (notes: lane-a-item5-notes.md); reproduced on Dev 82 with the Back button: after coming back the per-line text nodes sit 22 pt high (scroll 22) while the box fits all 7 rows and the caret is at its unscrolled row; one ArrowRight redraw fixes it.

Findings so far:
- 3: zgx already turns a paste of 5,000+ characters into a file (src/pasted.rs `chat.paste_text`, screens/chat/shared.luau `paste_text`, since fe01e2b42), but as a cargo tile above the draft. gpui inserts an inline chip at the caret (`[Pasted text N.txt](zeron-attachment:N)`, shown as the first line's 20-grapheme preview), sends that link with the upload, and its sent bubble draws the link as a chip and drops the upload from the strip (transcript.rs:1783). SURFACE-CHECKLIST:1997 already lists "gpui draws an inline chip for a pasted text" as a difference. That is the gap to port.
- 5: frames (frames/lane-a/v2-composer.png) after the swipe back: the pill keeps its height, the text is one line higher (first line clipped), the caret stays on the row below the last line. Rights itself once the field is clicked.
- 6: the fork centres a chip's icon and fill on the row (zgx widgets.rs chip draw, `top = y + (r.height - icon.size)/2`); gpui moves the pill so it centres the label's caps (`crates/ui/src/composer/chip.rs` `label_center_offset`: baseline - cap_height/2 - row middle).
- 11: the stats chip was removed on purpose (DECISIONS 2026-11-08, U27d); the coordinator asked for the cache word beside the ring, then to fold it into 13A's chip.
