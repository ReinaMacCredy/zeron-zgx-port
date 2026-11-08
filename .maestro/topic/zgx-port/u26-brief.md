# Brief: U26, Phase 4 Inbox and trimmed Tasks

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U25 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, `## Tasks, Task Center, Supervisor, Inbox, Quick capture` (262 rows, almost all MISSING), plus U12's leftovers in NOTES: "Step threads and Mission Control rows (U26)", and U15's left `@` task rows and `task ` scope in `### At menu`. Update the verdict cells of every row in that region: built, or left with the reason (trimmed, Mission Control, Supervisor).

## Decisions in force, and the defaults you build to

- SPEC: "Mockup first, Reina approves. Mission Control not ported; Supervisor asks her." Reina accepts once at the end (NOTES), so: build the mockup first as a clickable page, `.maestro/topic/zgx-port/mock/tasks-inbox.html` (self-contained HTML in the style of `mock/agent-fan.html` and `mock/html-pick.html`, both themes, real words from gpui, a trimmed Tasks page, the Inbox page, a task card, quick capture), then build exactly what the mockup shows. The NOTES acceptance list already says "Tasks mockup (Phase 4) built as a clickable page beside the build". Write in the report which gpui parts the mockup trims and why, so Reina can overrule at acceptance.
- Mission Control is not ported (SPEC anti-goal): its rows stay MISSING with "not ported, SPEC".
- Supervisor: Reina has not been asked. Lead's default: not ported in this unit; its rows stay MISSING with "Supervisor waits for Reina's word (U26 default)". Add it to the acceptance list in your report.
- "Trimmed Tasks": a person who uses gpui's Tasks daily keeps the list, add row, task card, status columns or board as one view switch, assign to a thread or agent, images on tasks, done group; Task Center's spine, outline, timeline and watch sheet, and the mission and tasks strips are trimmed unless the mockup needs one. Say what you trimmed.
- The sidebar's Organize Inbox exists (U12, Reina's real setting): the Inbox page must agree with it.

Reference: `crates/ui/src/tasks*`, `crates/ui/src/task_center*`, `crates/ui/src/inbox*`, `crates/ui/src/quick_capture*` (find by the rows' gpui column), engine RPCs for tasks (`crates/proto`, `crates/engine/src/*task*`). Memory notes in `.maestro/topic/zgx-port/memory/`: `zeron-task-center`, `zeron-task-unify`, `zeron-task-assign`, `zeron-task-images`, `zeron-sidebar-inbox-design`, `zeron-needs-you-reasons`, `zeron-delegate-task`, `zeron-chat-work-toggle` (no Chat/Work toggle in this port).

Habits, each proven by a Luau test where one can prove it:
- Quick capture from anywhere with its shortcut, Enter saves, Esc closes, focus returns.
- A task's state is never ambiguous; assigning a task to a thread opens nothing unasked.
- Keyboard all the way on the list; click outside closes the card.
- Idle 0 frames on the pages at rest; the list at 1,000 tasks builds only visible rows.

## Mock

Seed tasks and inbox items in the mock (engine mock store or fixtures): several columns, assigned and not, with images (generated), done ones, 1,000 for the list test.

## Keep

U9 rail, U12 sidebar, U15 to U25 as landed. zgx's strengths: plugins, templates, themes, zh-Hans, the 6-pane tree. No Chat/Work toggle, no Mission Control, no Supervisor (above).

## Owned scope

New `apps/zgx/ui/screens/tasks/**`, `screens/inbox/**`, `ds/*` for these, the rail entry in `screens/shell/**` (a one-line need each, name them), `screens/chat/composer*.luau` and `ds/composer_mentions.luau` for `@` task rows, `apps/zgx/src/*` for host actions (guard each for an old host), v2 copies, fixtures, tests, locales, `mock/tasks-inbox.html`. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau` beyond a one-line need you name.

## Proof

Luau tests per habit and per page part; Rust tests for host actions. Falsify quick capture's save and the list virtualisation. Visual parts (mockup beside the build in both themes, side by side with gpui `Zeron Dev 72` Tasks and Inbox) go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u26-report.md`. Working tree only, nothing committed.
