# Brief: U14, Phase 1 Sidecar and split recheck

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, section `### Sidecar (live state column beside the transcript)`, and any row elsewhere that points to it. Update the verdict cells of the rows you work on. Refer to Reina by name or as they/them.

## Behavior to deliver

### Sidecar

A person who keeps gpui's Live state column open all day finds the same column on zgx. `crates/ui/src/shell/summary.rs` is the reference for numbers, order, motion and tints; memory notes `zeron-astra-sidecar`, `zeron-sidecar-colors`, `zeron-sidecar-agent-model`, `zeron-working-now-tree`, `zeron-sidecar-terminal-dock` in `/Users/reinamaccredy/.claude/projects/-Users-reinamaccredy-Code-zeron-fork/memory/` explain why it looks as it does.

- The fixed 260 column beside the transcript, hidden on split and with no chat selected; auto rail at column <= 640 or with the right pane open; the panel to rail flip with its width tween, cross fade, slide and reduced motion.
- Header "Live state", fold chevrons with persisted collapse, rail mode 40 wide with expand, section buttons, running badge, and the rail section popover (262 wide, fade and slide, click outside closes).
- Workspace, Beside and Actions sections with every row of the checklist that lands on data zgx has: machine, tilde path, branch ink, commit row, sub-agent rows with live elapsed, model chip tooltip, brand icon, accent Open value, Previous agents fold, child threads, N more and Show fewer, shell rows with hover Stop, Stop all, the empty line, action run status tints, section counts, row tooltips after 500 ms.
- Rows that need something another unit builds (Computer rows U25, device rows U28, Task row U26, terminal dock U25 if it needs that unit's dock) are left with the reason and the unit named, not silently dropped. Effort is no reason to leave a row.

zgx's panel home page and lanes already hold much of this data (`screens/panel/home.luau`, `ds/panel_home.luau`, `screens/chat/lanes.luau`). Reuse their data and components instead of a second copy. Too many doors is a complaint of Reina's: say how the Sidecar and panel home relate after this, and which door opens which. Decide with gpui as the reference; record what you decided for Reina's acceptance.

### Split recheck

Compare zgx's split panes with gpui's, keeping zgx's 6-pane tree. Fix what is ours, from `shell-chrome-report.md`:
- Only the leftmost pane draws art.
- The right pane's horizontal step at the hero's foot.
- A split tab's tiles overlap its title by about 2 pt.
- Near-black rail beside art, in a split with the sidebar hidden (Reina complained of this look; DECISIONS "Decided while building").
- A white strip over paler 245 panes, in a split without art in light.

### Carried over

- Apply `.maestro/topic/zgx-port/u11/dep-panel-focus.patch` if it still fits; read `u11-report.md` for why it exists.
- Change counts +N -N on the panel toggle: `u11-report.md` DEPENDENCY_REQUEST 3 (`apps/zgx/plugins-builtin/git`, `#titlebar-actions`, `branch_totals`, session from `ui.shared("zeron.page_session")`).
- Reina's look arrives by carrying settings: in `apps/zgx/src/carried_settings.rs`, carry the sidebar and frame keys of `~/.zeron/ui-settings.json` that the port has added since U12 and any new Sidecar setting (`sidecar_collapsed`), in the same form as what is there. You may read that file. Add them to the report's settings table.

## Keep

Panel tabs, tab groups, the `+` button, panel home if it stays, the 6-pane tree, Find in chat, plugin slots (`slot:zeron.panel.branch`), zh-Hans. Idle stays 0 frames: live elapsed ticks only while something is running and the Sidecar shows it.

## Performance

Toggle and flip measured with `zeron app frames`, base at HEAD. A chat with many sub-agents does not make the column redo its whole tree per tick. Sampled at 1,000 sessions, the column's script cost per frame while streaming, against base.

## Upstream PRs to read first, read only

Look for open PRs touching `screens/panel/`, `split`, or a sidecar. Name overlaps in the report.

## Owned scope

`apps/zgx/ui/screens/panel/**`, a new sidecar file under `screens/`, `ds/panel_home.luau`, `screens/chat/lanes.luau`, `apps/zgx/plugins-builtin/git`, `apps/zgx/src/carried_settings.rs`, `ui/shell_fixture.luau`, tests, locales, and for split rows `screens/shell/{art,page,frame,rail,folder_tab,session_tabs,split}.luau` plus their v2 copies. A host action in `apps/zgx/src` if Luau cannot reach data; a zgx fork change if needed, per BRIEF-COMMON. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`, `ds/command_palette.luau`, `screens/shell/add_project.luau`.

Mock seeds stay mock-only: a real harness run spends Reina's quota and is an incident.

## Proof

Base is HEAD at start. Your Dev is n 62 (`zeron app launch --zgx --mock --n 62`, label `"Zeron Beta Dev 62"`), gpui reference isolated `Zeron Dev 72`. Dev 60 and Dev 61 are Reina's windows: never drive them, and each of your saves hot-reloads into them.

The SPEC's check: Sidecar sections match gpui shots. Shots side by side, both themes, with art and without, Inset on and off, Frame Off, Dark and Glass where the column's tone depends on it: column, rail, popover, running sub-agents, previous agents, empty, split 2 and 3. Sample colours and name the differences; 8 levels read as milky to Reina. Several window sizes through zoom. Look at the column with long names, many rows and nothing in it. A green suite has hidden defects on every earlier unit: walk it on Dev, press each thing.

Falsify the behaviours that could regress: break it, see the check fail, restore.
Tests: full `zgx test ui` alone (never beside cargo or a build), then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies.

Report: `.maestro/topic/zgx-port/u14-report.md`, shots `.maestro/topic/zgx-port/shots/u14-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind.
