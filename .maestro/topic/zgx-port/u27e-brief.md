# Brief: U27e, model chip fits its text; boundary.luau:155 warning

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
Spec: `DECISIONS.md` "2026-11-08" after-merge item 5; mockup `mock/after-merge.html` section 5: today in a narrow composer (side chat, small window) the chip clips ("Mock 1 Mediu"). After: the chip fits its text ("Mock 1 · Medium"); when too narrow the **model name** shortens with an ellipsis ("Claude Son… · High") and the **effort always stays** whole.
Also: the layout warning `screens/shell/boundary.luau:155: switch · column: zero width (0 × 773) with a child` printed at launch (seen on this machine's Dev log: twice per launch). NOTES (U14) says it was not proven to be the Sidecar column's slot. Find which screen's switch it is, and fix the cause (give it a width, or don't build the child while it has none), so the line no longer prints. It is only a log line, nothing visible; make sure nothing visible changes.
Rows: the model chip rows under `### Composer surface and text` / `### Other pickers living in pickers.rs`; the U14 leftover in NOTES. Update verdict cells.

## Behavior to deliver

- The model chip in upstream's footer (`ui/ds/composer.luau`) sizes to its content; the footer's other parts (access chip, place line with device › project › branch) keep their rules; when the footer is short of room, the model name truncates first, the effort word never does, and the ring stays.
- Side chat composer, splits and narrow windows (at the composer's smallest width) all show the effort whole.
- The boundary warning is gone at launch and after opening and closing the panel, the Sidecar and a split (check the Dev log).

## Also in this unit (from `up138-settle-report.md`)

- Host red `split_tests::a_dragged_sidebar_edge_builds_no_list` (red alone: 119 script calls a frame with one chat, 257 with four, over the 3 x 45 budget). The settle delegate bisected it to upstream's footer fold in `ds/composer.luau` (about line 1480: the `measure` of `where_w / footer_w / right_w / model_w / access_w / pill_w` that fits the access, where and model chips) re-running each frame while a pane's width moves. Make the chip's fit cheap enough that the test passes as written (measure once per width change, not per frame, or fold by one computed), without changing the test's budget.
- Two habit gaps in upstream's mention popover (`ds/composer_mentions.luau`, settle report "Rulings to confirm" 2), habits BRIEF-COMMON requires in every unit: (a) a press outside the popover closes it (and still acts where it landed), as main did with an `on_blur` around the pill; (b) a row picked with the mouse leaves the keys in the draft (the caret where the pick put it). Prove each with a Luau test (`mentions.test.luau`).

## Keep

U18 picker opening from the chip; the chip's roll animation (`a model's name rolls into place`). No jump of the footer as the name changes.

## Owned scope

`ui/ds/composer.luau` (chip and footer fold only), `ui/ds/composer_mentions.luau` (the two habits), `screens/shell/boundary.luau` and the screen that owns the switch, fixtures, tests, v2 copies. Excluded: `crates/**`, `.maestro/bundle/**`.

## Proof

Luau test: at a narrow width the chip's effort text is whole and its name is truncated; at a wide width neither is. A test or a log check that the boundary warning is not printed (`zgx test ui` captures warnings; or the Dev's log). Falsify one. Mock Dev: launch, read the log for the warning; narrow the window. Shots to the Mac list (narrow and wide, both themes).

Report: `.maestro/topic/zgx-port/u27e-report.md`, `## Mac proof list` U27e-M1... Working tree only, nothing committed.
