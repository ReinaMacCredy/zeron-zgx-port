# Lane B report: item 4 (Tasks List/Kanban switch, task card motion)

Worktree `.maestro/worktree/lane-b`, branch `lane-b` off main 279cc5610. Dev 83 (mock, dead edge, port 49883, data in the worktree's `target/zgx-dev83`), seeded like the video: 7 open tasks, 2 done, Done collapsed.
Video frames (30 fps): `.maestro/topic/zgx-port/frames/lane-b/v1/`; strips of the bad frames `frames/lane-b/s_l2k_a.png`, `s_k2l_a.png`, `s_card.png`.
Proof shots: `.maestro/topic/zgx-port/shots/lane-b/`. Dev frames were taken at real speed: a script on the zgx inspect socket takes a `snapshot` of `#tasks-page` about every 22 ms and keeps each changed frame (zgx has no `track`/`clock`, and `screencapture` has no grant here).

## (b) Task card leaves a bar behind on close

- Video f0202-f0205 and f0237-f0240: the card drops to a ~34 pt rounded bar that fades for ~100 ms. Reproduced on Dev 83 (light, bar at 198-243 ms after the click).
- Cause: the card's content presence was keyed on `card.current`, which goes nil on close. That swapped the content out (90 ms exit, then an empty body) while the panel's own 220 ms exit (ease-in sharp, so still nearly opaque) was playing; the card shrank to its padding and border and faded as a bar.
- Fix (dc534ca24, `screens/tasks/card.luau`): the open card latches the last task id; its content, label and height keep that task while it leaves, as gpui's `Leaving` keeps the old content at full opacity. Open (300 ms, x 28 to 0, drawer) and close (220 ms, x to 20, ease-in sharp) are gpui's `PANEL_IN`/`PANEL_OUT` and were already right.
- Shots: `card-close-dark.png` (video above, Dev below), `card-close-light.png` (Dev before above, after below), `card-open-dark.png` (dark and light open).

## (a) List <-> Kanban: ghosts, doubled frames and judder

Causes (seen in the video and reproduced on Dev 83, `to-kanban-light.png` / `to-list-light.png` top rows):

1. Judder of the whole page: the shared content column's `max_w` flipped 640 <-> 1100 in the switch frame. The header had `layout = "position"`, which measures a node within its parent; the parent moved, not the header in it, so the header (title and the List/Kanban control) snapped ~230 pt in one frame both ways (video f0025->f0026, f0057->f0058).
2. Doubled layouts: the old view left through a presence `exit` (176 ms fade) while the new one mounted, so for ~180 ms both were on screen; and the leaving view is placed against its parent, which had just changed width, so it jumped sideways too (the list moves left at f0026; the board shifts right and overflows at f0058).
3. Doubled tasks: each task was also carried by a `layout_id` handoff (translate + scale from the old box), so the fading original and the flying copy showed together (f0028-f0029, f0059-f0061); the scale squashed text, and Kanban->List rows started from boxes measured in the shifted, re-laid board (tiny rows starting in the Needs you column, f0058-f0060).

Fix (`screens/tasks/init.luau`), a port of crates/ui `tasks.rs` `render_morph` / `tasks/morph.rs`:

- The header is its own centred column; its `max_w` eases 640 <-> 1100 with anime (320 ms, drawer), so the title and the control glide as gpui's lerped header ghost does. The body column switches width at once.
- The old view goes in the switch frame (no exit). The Segmented control calls `M.switch`, which first reads every visible row/card box (`ui.window_rect` via per-task refs), then shows one ghost per task in an overlay over the body, hides the real rows and cards (`tasks_morphing`), and switches the view. Once the new view is laid out (next frame) it reads the target boxes and each ghost moves from box to box (left/top/w/h, 320 ms drawer, 22 ms stagger) with the row look and the card look crossfading inside it (outgoing 176 ms ease-out, incoming after 96 ms), as gpui. Tasks only in one view fade in or out in place. Extras: the add row and Done toggle fade out (192 ms linear) to the board; the columns and heads fade out (320/256 ms drawer, 30 ms stagger) to the list; arriving columns rise 8 pt, heads drop 6 pt, the add row and Done toggle fade in after 128 ms, all as gpui. When the last ghost lands the overlay goes and the real views show, identical in place.
- Switching back mid-way starts every ghost, look and column from where it shows (its current box and opacity), so nothing pops (`switch-back-midway-light.png`: top row the first try, which popped; bottom row the fix). gpui restarts the looks there; this is smoother than gpui.
- Ghosts carry no ids, roles or handlers, so selectors never match twice.
- Reduced motion: no ghosts, no header ease (duration 0), the view switches in one frame (`reduced-motion-dark.png`), card snaps as before.
- Removed: `layout_id` handoff on rows/cards, `layout = "position"` on the header, the exit fade. `arrive` now animates the part's own element (`on_mount`) instead of wrapping it in a presence, so its opacity can be read back on a reversal.

Shots: `to-kanban-dark.png`, `to-list-dark.png` (video's bad frames above, Dev 83 after below), `to-kanban-light.png`, `to-list-light.png` (Dev before above, after below); every frame of the first ~330 ms at 600 px: `to-kanban-{dark,light}-frames.png`, `to-list-{dark,light}-frames.png`, and the before set `to-{kanban,list}-before-light-frames.png`; turn-back: `switch-back-midway-{light,dark}.png`. Raw frames (each changed frame, ms after the click in the name) under `shots/lane-b/frames/` (`base-*` before, `g-*`/`h2-*` final after, `v3-back` the popping first try, `d-reduced-*` reduced motion, `*card-close*`). The after rows show one copy of each task in every frame and a header that moves a little each frame.

Timing note: on the first switch after the Dev launched, the tasks started ~100 ms after the header (the first board build is slow in a debug build and the move waits for the board's cards to be laid out); later switches start together (`frames/h2-l2k`).

Differs from gpui: a click on a card during the ~0.5 s move lands nowhere (the real card is at opacity 0, which zgx does not hit-test); gpui's real card is clickable then.

## Checks

- `zgx test ui "Kanban"`: 3 passed (the reduced-motion test and the two new ones).
- New test `the List/Kanban switch, frame by frame...`: steps one frame at a time through both directions; on every frame a task's title shows at least once (no blank frame) and while the move plays the real row/card never shows beside its ghost (no doubled frame); then leaves the page mid-move and comes back, and the board's card takes a click (nothing left hidden). Falsified: keeping the real rows/cards at opacity 1 during the move fails it at line 569. It also caught a real blank frame (an attempt to start the move before the board's cards were laid out), fixed before the commit.
- New test `the List/Kanban switch shows each task once...` (`tests/tasks_page.test.luau`): 3 frames after each switch the old view's task is gone and the morph runs; after it the new view's task takes a click. Falsified: putting the old exit fade back fails it at line 536 (`expected true to be false`).
- `the board: four columns...` waited 30 frames after the switch and clicked a card that was still hidden mid-move; it now waits 60.
- `zgx test ui` filters on the final tree: `Kanban` 3/3, `card` 89/89, `board` 26/26, `Inbox` 3/3 (the inbox uses `AddRow`/`Check`), `task` 22/22, `Done` 2/2, `add row` 2/2; earlier `row` 253/253.
- `zgx lint ui`: 0 errors, 5 warnings (none in changed files).
- `zgx check` not run: luau-lsp is not installed here.
- No Rust or fork change; no zeron-v2 template file touched.

## Commits on `lane-b` (not merged, not pushed)

- dc534ca24 zgx: closing a task card fades it out whole; its content no longer empties to a bar while it leaves
- 90108eaa6 zgx: the Tasks List/Kanban switch moves each task once, as gpui's morph, with no doubled views and no jump
- d0a59c922 zgx: the move starts only once the new view's tasks are laid out (no blank frame); frame-by-frame test

Dev 83 quit after the proofs (zgx pid and its engine, by pid); its data stays in the worktree's `target/zgx-dev83` for the Lead's own look. The `app_inspect` snapshots I took through the tool wrote PNGs to `~/.zeron/run/shots/zgx-78743-*.png` (the tool's default path); the inspect descriptor `~/.zeron/run/ui-<pid>.json` is the launcher's, as in record-arrival.sh.
