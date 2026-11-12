# U27e report: the model chip fits its text, the boundary.luau:155 warning

Branch `zgx-port-cloud-138`, base HEAD `3ef8ebb`. Linux cloud, mock only. Nothing committed or pushed. No real model ran: the Dev ran only the mock harness, and the only chat sent was a mock chat. Another agent (U27f) was working in the same tree. I did not touch their files (the list is under Files touched).

## Result

| Item | Verdict | Layer |
|---|---|---|
| Model chip fits its text; short of room the name shortens with "…", the effort is always whole, the ring stays | done | Luau tests (3, falsified twice), Linux Dev layout shot, Mac list M1 to M3 |
| Root cause of the side chat's "Mock 1 Mediu" clip: the footer fold froze when the place chip was squeezed to 0 | fixed | Luau test (falsified against upstream's fold), Linux Dev |
| Host red `split_tests::a_dragged_sidebar_edge_builds_no_list` | green, budget unchanged: 119 / 244 script calls a frame (was 119 / 265; budget 170 and +135) | Rust test |
| `boundary.luau:155: switch · column: zero width (0 × 773)` | gone at launch, after the panel opens and shuts, with the Sidecar, a side chat, and a split | Rust test (falsified), Linux Dev log, Mac list M4 |
| Mention popover (a): a press outside closes it and still acts where it landed | done | Luau test (falsified), Linux Dev |
| Mention popover (b): a row picked with the pointer leaves the keys in the draft, caret where the pick put it | done | Luau test (falsified), Linux Dev |

## 1. The model chip (ds/composer.luau fold, ds/model_picker.luau, ds/dropdown.luau)

**What was wrong.** Two separate things caused the clip in the mockup ("Mock 1 Mediu"):

1. **A frozen fold.** Upstream's fold computed returned "not laid out yet" whenever the place chip's measured width was 0 (`(props.branch and w <= 0)`). A composer that is narrowed at once can squeeze that chip to 0. This happens when a side chat opens in a small window, when a split appears, or when the panel opens beside a chat. The access chip on its own is then wider than the room left, so the place chip collapses to 0. After that the fold never moves again, and every chip stays clipped where it stood. I reproduced it in the lanes fixture: at a 900 window the side chat's composer was 215 wide, and the access chip was cut to 86 of its 122. The Dev's log at base also printed `ds/composer.luau:2510: row: zero width (0 × 24)` for that place-chip row.
2. **Upstream's order puts the effort first.** Step 1 dropped the effort, and the detail shrank first (`shrink = 1000`, as gpui's `flex_shrink(1000.0)`). The decision reverses this: DECISIONS 2026-11-08 after-merge item 5, mockup §5.

**What changed.**
- The footer folds in these steps, each the fullest that fits:
  - 0: all of it.
  - 1: the model's name shortened to 72 pt.
  - 2: "Plan" goes.
  - 3: the access mode becomes its icon.
  - 4: where it works becomes its glyph.
  - 5: the name shrinks to its least, 32 pt.

  These are upstream's steps, with "model without its effort" replaced by "name shortened" and "model's icon alone" replaced by "name to its least". The effort, the Fast bolt and the usage ring never go. The access chip and the place line keep their own rules (Plan, then the name, then the icon; the branch, then the project).
- `ds/model_picker.luau` has `NAME_AT = { [0] = 160, [1] = 72, [2] = 32 }`. It no longer passes `fold` to Dropdown, so the detail is never hidden, and the bolt and ring no longer hide at fold 2.
- `ds/dropdown.luau` has a new prop, `name_max`. When it is given, the chip's name is a `RollText` with `truncate` inside a row capped at that width, so it ends in "…" (gpui's `truncate()`, and "Claude Son… · High" in the mockup). The detail then has `shrink = 0`. Without the prop, Dropdown behaves exactly as before (the access chip still fades). The roll is kept: at rest RollText is a plain `ui.text`, which now ellipsises, and the roll test passes.
- The fold no longer treats a squeezed place chip as "not laid out". The place chip's width is no longer measured at all. Folded, it is its glyph plus the chip's sides (`PLACE_GLYPH + 2 × space.tight`), so it is never read off a squeezed box.
- **No separator dot.** The mockup's "Mock 1 · Medium" separator dot is not drawn. The effort is gpui's muted second tone after a gap, as before. I read the "·" as the mockup's notation for the second tone. See Assumptions.

**Proof (Luau, `composer_place.test.luau`).** The fixture now has a long-named model with an effort (`test_place_model = "sonnet"`, "Claude Sonnet 4.5", High). It is added beside "Opus 5.5", so the other place tests' widths are unchanged.
- `composer footer: short of room the model's name shortens first, its effort stays whole` replaces upstream's "the effort goes first…". It narrows from 640 to 180 in 4 pt steps:
  - "High" keeps its exact width at every step.
  - The name shortens at a wider width than the one where the access mode folds.
  - Wide again, the name is whole again.
- `composer footer: everything else folded, the model keeps its name's start, its effort and the ring` replaces upstream's "the model's name goes only after everything else has folded":
  - At 260 the access and place chips are folded, the name is shortened (between 32 and its whole width), and the effort is whole.
  - At 180 the name is at its least but still there, the effort is whole, and the ring shows.
  - Back at 800, all of it shows.
- `composer footer: narrowed at once past the place chip, it still folds` jumps from 800 to 200 and expects the access and place chips folded and the effort whole.

**Falsified.**
- Upstream's fold restored: the narrowed-at-once test failed (`expected "Full access" to be ""`), and so did the 260 step of the second test.
- `fold = props.fold` passed back to Dropdown, so the effort folds away again: all three failed (`expected 0 to be 29`).
- `NAME_AT` set to 160 at every step, so the name never shortens: the first two failed.

Each change was restored after its run.

**Kept.**
- U18's picker opens from the chip: `zgx test ui "model"` gives 36 passed.
- The roll animation still passes: chat_actions `a model's name rolls into place: the chip eases once, and nothing moves as the roll lets go`.
- The footer does not jump. The chip's width still eases through RollText, and a model pick clears and remeasures the chip's per-fold widths, as upstream's did.

**Linux Dev** (Xvfb, layout only):
- Wide (1240): the chat composer reads "Mock 1 Medium". The side chat reads "Full access · vm › project › main · Mock 1 Medium".
- At zoom 150% (logical 827), the chat composer is 193 wide. The access and place chips are glyphs, and the chip reads "Moc… Medium": the name is cut to 32 and the effort is whole.
- Shots (layout only, software rendering): `shots/u27e-linux-wide.png`, `shots/u27e-linux-narrow150.png`.

## 2. The drag test's script budget (`split_tests::a_dragged_sidebar_edge_builds_no_list`)

The test was red alone: 119 script calls a frame with one chat and 265 with four, against a budget of 170 and +3 × 45. The bisection pointed to upstream's fold computed, which re-ran as each pane's width moved.

**What changed.** These are all in `ds/composer.luau`. The test is unchanged.
- The fold is no longer a computed. A plain function, `refold`, does the work. It runs:
  - from the pill's own `on_resize`, which already ran each frame (the footer and the pill both span the composer: 660 and 660 in chat_fixture);
  - from one effect on the chips' own measures and the model or effort said. These do not move while an edge is dragged.

  The footer's `on_resize` and the place chip's `on_resize` are gone. A drag now costs no script for the fold unless a step actually changes.
- When a step changes, only the readers of what changed wake: `access_fold`, `where_folded` and `model_folded` are separate states. Before, every chip's fold readers woke on any step.
- `in_view` (the mentions) and the deck's `narrow` now read two booleans that the pill's measure sets (`pill_shown`, `pill_narrow`). Before, they re-ran at every pixel of a drag. Strictly this is pill code next to the fold, not the fold itself. I took it because removing only the fold left the test at exactly the budget (254 with four), with no margin.

**Numbers** (`--nocapture`, with a print added to the test, then removed):

| Change | One chat | Four chats |
|---|---|---|
| Base | 119 | 265 |
| `refold` | 119 | 256 |
| Per-chip fold states | 119 | 254 |
| Pill booleans | 119 | **244** (125 over one chat, ≤ 135) |

`cargo test --bin zeron-zgx -- split_tests::`: 26 passed, 0 failed, 4 ignored.

## 3. The boundary.luau:155 warning (screens/shell/page.luau)

**Which switch it was.** It is the closed right panel, not the Sidecar's slot. I proved this with a host probe that walked `zgx::inspect::layout_warnings` up the scene:
- The warned node sits under `#shell-files`, which is `w = open_w`, which is 0 when shut.
- In between is the panel's inner column, `w = inner_w`, also 0 when shut.
- The switch is `boundary.screen("…panel", "@app/screens/panel")`. Its box had no width and held the panel.

The warning shows at launch, with a chat open, and after the panel is shut. It does not show while the panel is open. `#sidecar-slot` never warned.

**Fix.** While the panel shows none of itself (its width at or under half a point), the panel's inner column, the one holding the switch, is `hidden`. It is out of the layout, with its content kept and not rebuilt, rather than laid out in a box of no width. `#shell-files` itself stays in the layout at its true place and width, so the page beside it is laid out exactly as before. `seen_step` (0, 1, 2) replaces the computed under `panel_seen`, so a glide frame still runs one binding, as before.

Nothing visible changes. At or under half a point the panel already showed nothing: `#shell-files` is `opacity 0` below 2 pt, clips to its width, and its gap is 0.

My first try hid `#shell-files` itself. That made `split_tests::a_side_giving_way_steps_nothing` red, because a hidden box reports a stale x (307 to 1004 in one frame). Moving `hidden` one level in made it green.

**Proof.**
- Rust `split_tests::the_shell_lays_out_no_screen_in_a_column_of_no_width` checks that no layout warning falls inside `#shell-files` or `#sidecar-slot` at launch, with a chat, with its panel open, with its panel shut, and in a split.
- Falsified: without `hidden` it fails at "launch", "a chat", "its panel shut" and "a split", each with `column: zero width (0 × 813) with a child`.

**Linux Dev log** (`/tmp/cloud/u27e/app.log`).
- Base: HEAD's UI copied to the scratchpad and launched the same way. It printed:
  - `screens/shell/boundary.luau:155: switch · column: zero width (0 × 773)` at launch.
  - After a mock chat and four panel toggles, `page.luau:964: column #shell-files: zero width (0.1 × 773)`, from a glide's last frame. This is probably the brief's "twice per launch".
- Mine, with the final change, launched again: neither line appeared at launch or after:
  - a mock chat;
  - four panel toggles;
  - folding and unfolding the Sidecar;
  - opening a side chat;
  - zoom 150% and 200%.

  `grep -c boundary.luau` gives 0.

**Still printed, pre-existing, not this warning.** `page.luau:971: column #shell-files: content overflows its clip horizontally (469 in 118.6)` appears mid-glide, because the content keeps its resting width as the edge reveals it. Base printed the same line too (`469 in 0`).

## 4. Mention popover habits (ds/composer_mentions.luau)

The mention module returns two new handlers, `m.on_blur` and `m.on_press`, beside `on_caret`. The composer's draft gets them, and so does `completions_fixture.luau`.
- **(a) A press outside the popover closes it.** zgx's at-caret popover lets presses through, so the press still acts where it lands. It shows as the draft losing focus, and that dismisses the popover as Escape does: it stays away until an edit. A press on the draft itself dismisses it too, as main's did.
- **(b) A row picked with the pointer leaves the keys in the draft.** A press inside the popover (`on_press` on `#mention-panel`) is not a dismissal. The draft gets the focus back on the next tick, with `scroll = false`, and the caret stays where the pick put it. This is main's `pressed_in_card`, ported.

I first gated (a) on `ui.window.active`. Under Xvfb with no window manager that is always false, and zgx does not blur an element when its window deactivates (`selection.rs` `set_window_active` only recolours selections), so the gate was dropped.

**Proof** (`mentions.test.luau`):
- `the mention menu: a press outside closes it and still acts, a press on the draft closes it`: `#other` is pressed, the menu is gone, and the call is noted. Back in the draft it stays shut until an edit. A press on the draft shuts it again.
- `the mention menu: a row pressed leaves the keys in the draft, the caret where the pick put it`:
  - the text is "/review ";
  - the field is focused;
  - the selection is 8, and 6 after two ArrowLefts.

**Falsified.**
- Without the two handlers on the field, the first test fails: `:192 expected true to be false`.
- Without the refocus, the second test fails: the field is no longer focused.

Each change was restored. `zgx test ui "mention"` gives 18 passed.

**Linux Dev, the real composer.** I typed `@REA`, pressed the README.md row, and the draft stayed focused. I typed `@READ` and pressed "Ran 2 commands" in the transcript: the popover window went (`popups: []`) and the row collapsed.

## Tests

- **Full `zgx test ui`: 1436 passed, 9 failed.** The 9 are exactly `cloud/base-ui.reds`. `compare.sh` reports no new UI reds and none fixed. U27f's tests, which were in progress in the same tree, were green in this run. An earlier filtered run had shown `side_chat_parity` "typed with a side chat's pill showing…" red once; it passed alone, and it is U27f's area.
- **`cargo test --no-fail-fast --tests`: 675 passed, 14 failed.**
  - Fixed: `split_tests::a_dragged_sidebar_edge_builds_no_list`.
  - New, expected: `plugins::official::tests::zeron_v2_is_in_step_with_the_default`. The v2 `page.luau` changed and the Lead blesses it.
  - New, mine: `split_tests::a_side_giving_way_steps_nothing`. It was caused by my first placement of `hidden` and fixed by the move described in §3. After the fix: `split_tests::` gives 27 passed and 0 failed, including the new test; `shell_tests::` 15/15; `panel` 21/21; `focus_tests::` 6/6; `hit_` 4/4; `fit_tests::` 7/8, where the red is the baseline `a_window_resize_moves_everything_one_way`.
  - The rest are all baseline.
- **UI after the final page change:** `zgx test ui` "panel" 80/80, "pane" 104/104, "shell" 14/14, "side" 161/161, "composer footer" 3/3, "mention" 18/18. The full UI run came before both the move and a small refactor (`fold` state to a plain local, same behaviour), so these filtered reruns cover both. The full host suite was not rerun after the move; the five affected host groups were.
- **Idle.** `zgx inspect frames` over 10 s idle on my Dev gave 0 frames, twice: after the panel toggles, and after the mention checks. These are Linux numbers under Xvfb.

## Mac proof list

Run each on an isolated Dev bundle (`zeron app launch --zgx --mock --n 60`, or the Dev in BRIEF-COMMON), mock chats only, both themes unless stated. Save each shot under `.maestro/topic/zgx-port/shots/u27e-M<n>-<theme>.png`.

- **U27e-M1, the chip wide and narrow.**
  1. Make a new mock chat.
  2. Pick a long-named model with an effort if the catalog has one (else Mock 1 · Medium).
  3. With the window at about 1400, shoot the composer footer.
  4. Narrow the window step by step until the access chip is an icon, then to the composer's least (a 288 split pane, or the side chat at its least).
  5. Shoot at each step.

  Expect:
  - wide: the chip fits its text, with no clip and no fade;
  - narrowing: the name ends in "…" before "Full access" folds;
  - every width: the effort (for example "Medium") whole, and the ring at its right.

  Sample the effort's ink against the name's: the effort is a step quieter, `$text.tertiary`.
- **U27e-M2, the side chat and a split.**
  1. Open a side chat from a mock chat with the window at about 1000.
  2. Open a split of two mock chats.
  3. Shoot each composer footer.

  Expect "Mock 1 Medium" whole where it fits, never "Mock 1 Mediu", and the access chip folded to its icon rather than clipped. Repeat with the panel opened beside the chat, which narrows the composer at once.
- **U27e-M3, the roll and the footer.** Pick another model from the chip's panel. Watch the name roll, and record frames during the roll with `zeron app frames --since`. Expect the chip to ease once, nothing in the footer to jump, and the frames to stop when the roll ends, back to 0 idle over 10 s. Compare the frame count with the base commit on the same steps.
- **U27e-M4, the log.**
  1. Launch the Dev.
  2. Read its launch log for `boundary.luau:155` and for `page.luau` `#shell-files … zero width`.
  3. Then press ⌘R (Panel) four times, fold and unfold the Sidecar, open a side chat, and open a split.
  4. Read the log again.

  Expect neither line; at the base commit, both are present. Look at the panel's close and open closely: nothing should step at their ends.
- **U27e-M5, mention habits, by hand.**
  1. In a mock chat type `@` and click a file row. Expect the keys to stay in the draft: ← moves the caret.
  2. Type `/` and click a sidebar row or a transcript button. Expect the menu to close, and the click to act.

  Both themes are not needed.

## Rows

- `SURFACE-CHECKLIST.md`, Model picker > Trigger chip:
  - "Chip: model name, rolling as it changes": stays HAVE, its cell updated (now an ellipsis).
  - "Chip: suffix gives way first under row pressure": PARTIAL becomes **PARTIAL (Mac proof U27e-M1, U27e-M2)**. It is reversed by decision and proven by the Luau tests. Only the looks are left.
- Composer > Footer, "Footer fold steps as width shrinks": stays HAVE, U27e note added.
- These three row edits were made in the working tree. The Lead's U27f WIP commit `2dfe5e5` (23:30) took the whole checklist file, so they are already in that commit, not in my working tree.
- The brief's row names: the section headers it names (Composer surface and text, Other pickers) hold no model chip row. The chip rows are under Model picker > Trigger chip, and the fold row is under Composer > Footer.
- The U14 leftover is in `.maestro/bundle/zgx-port/NOTES.md:108`, and the bundle is excluded from my edits. **For the Lead:** that sentence (`boundary.luau:155` zero width twice per launch, not proven to be the column's slot) can now read: fixed in U27e. It was the shut right panel's switch (`page.luau` `#shell-files`), not the Sidecar's slot. The second line was the panel's glide tail (`#shell-files` 0.1 wide).

## Files touched

- `apps/zgx/ui/ds/composer.luau`: fold, pill measure, the field's two mention handlers.
- `apps/zgx/ui/ds/dropdown.luau`: `name_max`.
- `apps/zgx/ui/ds/model_picker.luau`: `NAME_AT`, no fold to Dropdown, bolt and ring stay.
- `apps/zgx/ui/ds/composer_mentions.luau`
- `apps/zgx/ui/screens/shell/page.luau`: `seen_step`, the panel's inner column hidden.
- `apps/zgx/ui/templates/zeron-v2/screens/shell/page.luau`: the same `hidden`, as `shut` (v2 has no `panel_seen`).
- `apps/zgx/ui/composer_place_fixture.luau`: the "sonnet" model.
- `apps/zgx/ui/completions_fixture.luau`: the two handlers.
- `apps/zgx/ui/tests/composer_place.test.luau`: two of upstream's tests replaced by decision, one added.
- `apps/zgx/ui/tests/mentions.test.luau`: two tests added.
- `apps/zgx/src/split_tests.rs`: one test added.
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`: three rows.
- `.maestro/topic/zgx-port/shots/u27e-linux-{wide,narrow150}.png`

The U27f agent's files are not touched (`ds/transcript.luau`, `ds/annotation_layer.luau`, `lane_tab.luau`, `screens/chat/composer.luau`, the locales). `boundary.luau` itself needed no change: the cause was the screen that owns the switch. No strings were added.

**v2:** `templates/zeron-v2/screens/shell/page.luau` changed. The Lead runs `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`.

## Assumptions, left, incidental

- **The "·" in "Mock 1 · Medium".** I read it as the mockup's notation for the muted second tone, so no dot is drawn: gpui has none, and the chip had none. If Reina wants a dot, it is one `ui.text` before the detail in `ds/dropdown.luau`, gated on `name_max`.
- **The order of the folds.** The name shortens first, before "Plan" goes, as the mockup draws it: "Full access" whole beside "Claude Son…". The shortened name keeps 72 pt, which in gpui's 12 pt medium is about "Claude Sonn…". At the last step the name keeps 32 pt, so a short name like "Mock 1" is cut there too ("Moc…"). Both numbers are a guess for the Mac shots to confirm (M1).
- **Not chased: transient warnings.** During zoom changes on the Linux Dev, the chat page passed through 0 width while the fit policy moved columns, and many transient zero-width warnings printed from the transcript, markdown, the composer and the sidebar. None are from boundary.luau, and none are steady.
- **Not chased: two sidebar warnings.** The host probe also shows two other warnings with a chat open: a 0 × 14 sidebar row column and a 0 × 0 column. They are elsewhere in the shell.
- **Not chased: an existing checklist row.** The row "Chip: Fast bolt" says MISSING, but `ds/model_picker.luau` already draws `#model-picker-chip-fast`. That row is not mine; it needs a fresh look.
- **Dev runs.** The base Dev (`/tmp/cloud/u27e-base`, HEAD's UI copied to the scratchpad) and my Dev (`/tmp/cloud/u27e`) were both quit. `/tmp/cloud/u27e*` are left behind as run dirs.
