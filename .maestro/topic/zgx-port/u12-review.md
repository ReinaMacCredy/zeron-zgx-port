# U12 review (independent, read only, nothing run)

Lead's note: findings come from reading code. Confirm on Dev where a state can be driven.

## High

1. `ds/sidebar.luau:4254`, `screens/shell/sidebar.luau:74`, `screens/shell/init.luau:206,305`. Archived shelf rows are in the keyboard order. Show Archived now defaults on, shelf unfolded. With 3 active and 2 archived: hints 1-3 only (`jumpable=false`, `ds/sidebar.luau:1211`), but Cmd+4 opens an archived chat, next from the last active lands on an archived row, previous from the first wraps to the last archived. gpui's `sidebar_visible_order` (`spaces.rs:6193`) has non-archived chats only.
2. `screens/shell/sidebar.luau:1784`. Frozen draft snapshot was never implemented. `draft_frozen` declared at 1768, only read at 1784 or set nil at 1798, 1807, no other writer of `shell_sidebar_draft_frozen`. Click a held draft's row: `route.new_chat()` goes home, `M.draft` returns nil, row and Drafts header vanish, list jumps, row never selected. gpui keeps it selected with a frozen prompt (`spaces.rs:6296-6298`). `d().open` at `ds/sidebar.luau:4639,4661` is dead. Checklist row 'frozen snapshot' says HAVE; wrong.

## Medium

3. `ds/sidebar.luau:5417,5470`. Organize By project, then Inbox, then Organize > By project: `toggle()` reads `organize:peek()` still `{"project"}`, flips it off, writes `organize={}`. User asked for By project and gets the flat list, persisted. gpui's Organization is one enum.
4. `screens/shell/sidebar.luau:1745`. Rename refused with 'Clear the project filter' on a visible row when a repository has two checkouts. `M.rename` compares `c.project ~= just`; list filter at 595 compares by group.
5. `screens/shell/sidebar.luau:1755`. `M.rename` can set a rename no row takes: (a) plugin status filter hides the row, (b) project+device with inner group folded or past Show N more (`ds/sidebar.luau:5009` opens only the first level). Then `session_renaming` stuck: hover cards stop (`ds/sidebar.luau:1174`), peek never closes (`peek_held`, 1867), row later mounts in edit mode. HEAD checked `table.find(M.order, id)` and fell back to the dialog.
6. `ds/sidebar.luau:5011`. Every rename opens the group's Show N more, including double-click on a visible row, and it stays open until quit. gpui opens only what hides the row.
7. `screens/shell/sidebar.luau:1571`, `ds/sidebar.luau:3903`, `account/sessions.luau:175`. Section Archive all bypasses `M.archive` and passes raw `sec_now().sessions`. Route stays on the chat just archived (regression from HEAD); gpui filters to `!chat.archived` (`sidebar_sections.rs:235-240`). False 'Could not archive N' toast possible, not traced.
8. `screens/shell/sidebar.luau:1614,1771`, `route.luau:384-385,590`. On Home with `route.chosen == nil` and the composer holding a project: project rows dim, loose rows stay bright, Draft row says '~ @ device'. nil means the composer picks. gpui dims by `state.no_project` (`spaces.rs:7362-7366`) and also dims group headers (`spaces.rs:7903`). A deleted chosen project also unhandled here (`route.luau:345` handles it).
9. `screens/shell/init.luau:216`. Next/previous keeps a stale order: `walking` needs only `stepped_to == here` and same count, holds forever. Order changes with same count, next goes to the old neighbour. New chat replacing an archived one at same count is skipped.
10. `screens/shell/sidebar.luau:1867`. Project filter dropdown does not hold the peek, if a portal panel is not inside `#shell-sidebar` for `on_hover`. gpui holds on `spaces_menu` (`sidebar_peek.rs:81-85`). Not settled; drive it.

## Low to medium

11. `screens/shell/sidebar.luau:1866`. Peek lacks gpui's keyboard-focus and pressed holds (`sidebar_peek.rs:129-139`); Escape does not move focus to the composer (`:262`). Checklist says keyboard focus held.
12. `screens/shell/sidebar.luau:1155`. `can_place` guards pin and drag only; Move to, New section, section create/edit/delete skip it, and gpui refuses with a notice (`sidebar_sections.rs:115`). Reverse: with 200 pins, reorder inside Pinned shows the cap toast (`ds/sidebar.luau:4928`).
13. `screens/shell/sidebar.luau:1805`, `chat/shared.luau:608-617`. Discard leaves quotes; `set_draft_of("", "cargo", {})` hits the `here == key` branch. Becomes reachable once 2 is fixed.
14. `screens/shell/sidebar.luau:471,540`, `lane_tab.luau:125`, `chat/shared.luau:620`. Typing in a split pane may rebuild `projects` per key with 1,000 sessions. Assumes no deep equality in `ui.computed`. Not measured.

## Low

15. `screens/shell/init.luau:727`. Hover card tile differs from the row: seed `p.id` vs `first.path`, no `mono`, `src`, `emoji` (`screens/shell/sidebar.luau:559`, `ds/sidebar.luau:1275-1289`); sibling checkout shows its own name.
16. `templates/zeron-v2/screens/shell/init.luau`. v2 keeps 'Reveal sidebar on hover' with no peek behind it: dead control.
17. `screens/shell/sidebar.luau:1781`. Draft row ignores the project filter; gpui hides it (`spaces.rs:6289-6292`).
18. `ds/sidebar.luau:1466`. A pinned or sectioned settled chat under Inbox offers Settle on hover; its menu says Unsettle.
19. `src/sessions.rs:1236`. An old errored row can mask a fresher row for one chat. Frequency not confirmed.
20. `ds/sidebar.luau:348`. `list_gap()` returns 1, so a theme's `zeron.list.gap` no longer applies.
21. `src/carried_settings.rs:44`. `spaceFilter` not carried; Reina's file has none today. An install with an existing `shell_sidebar_folded` file gets open Working and Settled shelves.

## Nothing found in

Carried settings key names; locale keys (70 of 70 in en and zh-Hans); single-corner `$radius.*`; Inbox shelf logic; Archive's working guard removal; worktree glyph rule; refused place changes revert with one toast; peek with Settings; peek with fit-hidden; peek toggle handoff and suppress-until-leave; seam handle during peek; seam double-click 256; row-local hover; timers and cleanups.

## Not reached

Nothing run or measured. Whether PeekEdge consumes presses (paints over the page's first 14 px and about 6 px of the open panel). Whether `peek_edge` or `peek_inside` go stale when PeekEdge hides under a still pointer. Whether `ui.modal` survives a hidden ancestor (section Dialog). Drag gap maths in Inbox mode and with the Drafts row. View submenu keyboard navigation. `tests/reload.rs`, `tests/sidebar_row_ink.rs`. v2 `ds/sidebar.luau` beyond two added lines. Visual parity.
