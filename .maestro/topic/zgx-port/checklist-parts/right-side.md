## Sidecar, right panel, files, terminal, browser, project actions

### Sidecar (live state column beside the transcript)

Searches behind every MISSING here: `sidecar`, `Sidecar`, `Live state`, `sidecar_collapsed` in `apps/zgx/ui/screens`, `ui/ds`, `src`, `plugins-builtin`: only hits are `src/tool_details.rs` and `ds/tool_detail.luau`, where "sidecar" means a tool output blob. The closest thing is the panel home page, which only shows inside the right panel while no tab is in front; PARTIAL below means that.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Fixed 260 column beside the transcript | crates/ui/src/shell/summary.rs:13 | MISSING | Empty search as above. apps/zgx/ui/screens/panel/home.luau:1203 `max_w = 380` is a page in the panel, not a column | template? | C |
| Hidden on split, and with no chat selected | crates/ui/src/shell/summary.rs:261 | MISSING | No column to hide | template? | C |
| Auto rail when column <= 640 or right pane open | crates/ui/src/shell/summary.rs:264 | MISSING | No column. `SIDECAR_AUTO_COLLAPSE_WIDTH` has no counterpart in screens/shell/fit.luau | template? | C |
| Panel to rail flip: width tween, cross fade, slide, reduced motion | crates/ui/src/shell/summary.rs:946 | MISSING | No column | template? | C |
| Header "Live state" | crates/ui/src/shell/summary.rs:1045 | MISSING | Empty search on `Live state` | template? | C |
| Fold chevrons button "Fold the Sidecar", persisted collapse | crates/ui/src/shell/summary.rs:1011 | MISSING | Empty search on `sidecar_collapsed` | template? | C |
| Rail mode 40 wide | crates/ui/src/shell/summary.rs:14 | MISSING | Empty search. ds/rail.luau is a scrollbar | template? | C |
| Rail expand button "Expand the Sidecar" (also closes right pane) | crates/ui/src/shell/summary.rs:1394 | MISSING | Empty search | template? | C |
| Rail section buttons: Workspace, Beside, Actions, tooltip with section label | crates/ui/src/shell/summary.rs:1415 | MISSING | Empty search | template? | C |
| Rail running badge on Beside | crates/ui/src/shell/summary.rs:1421 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:73 `function M.badge()` counts subagents and working side chats for a title bar button; off behind `chat_lanes_enabled` | template? | C |
| Rail section popover: 262 wide frosted card, fade and slide, click out closes | crates/ui/src/shell/summary.rs:1464 | MISSING | Empty search | template? | C |
| Section heading plus "N agents running" count | crates/ui/src/shell/summary.rs:1095 | MISSING | home.luau:715 `PanelHome.Heading` has plain titles; no running count text anywhere on the page | template? | C |
| Row tooltip after 500 ms: hint, or "label: value" | crates/ui/src/shell/summary.rs:170 | PARTIAL | home.luau:271 tooltip on the project row and home.luau:980 `port_tip` on ports only; other rows have none | template? | C |
| Workspace: machine row | crates/ui/src/shell/summary.rs:627 | PARTIAL | home.luau:218 `id = "panel-home-device"` with an away icon zgx adds; panel home only | template? | C |
| Workspace: path row, tilde form, full path hint, "No workspace" | crates/ui/src/shell/summary.rs:634 | PARTIAL | home.luau:246 shows project name with path in tooltip; no cwd or live worktree path, `panel.home.no_project` instead | core? | C |
| Workspace: branch row in branch ink, "No branch" | crates/ui/src/shell/summary.rs:638 | PARTIAL | home.luau:282 `id = "panel-home-branch"`; hidden when empty, no branch ink; ignores chat.live_work_tree | core? | C |
| Workspace: commit row "sha, N ahead of base, up to date" | crates/ui/src/shell/summary.rs:648 | PARTIAL | plugins-builtin/git/init.luau:101 `at = "slot:zeron.panel.branch"` gives +N -M from a plugin; no sha, no ahead or behind line. Ahead and behind exist only in plugins-builtin/git/history.luau:1253 | plugin? | C |
| Workspace: Computer row with app name and tone dot | crates/ui/src/shell/summary.rs:666 | MISSING | `computer_`, `ComputerAction`, `Computer use`: no UI hit in screens or ds | engine? | B |
| Computer preview thumbnail under the row, click pops out | crates/ui/src/shell/summary.rs:1125 | MISSING | `thumbnail` plus `computer`: no hit in screens | engine? | B |
| Computer row click cycle: toggle thumbnail, hide or reopen card, close float | crates/ui/src/shell/summary.rs:383 | MISSING | As above | engine? | B |
| Workspace: simulator or device rows (Apple or Android glyph, You or Agent) | crates/ui/src/shell/summary.rs:688 | MISSING | `HubDevice`, `device_hub`, `simulator`: empty. home.luau:219 device row is a machine, not a simulator | engine? | D |
| Beside: running sub-agent rows, status dot and live elapsed (1s, 2m, 3h, 4d) | crates/ui/src/shell/summary.rs:750 | PARTIAL | home.luau:1059 `part("panel-home-subagents"` lists them through session_row with status and spawn time; panel home only, sorted as sessions, not split by running | template? | A |
| Beside: spawn model chip tooltip "title, Agent, model" | crates/ui/src/shell/summary.rs:773 | MISSING | home.luau:881 subs carry `agent` only. `a.model` and `model` not in lanes.luau `subagents_of` (lanes.luau:94 ref, title, status, at) | core? | A |
| Beside: agent brand icon by model maker then harness, with tint | crates/ui/src/shell/summary.rs:782 | PARTIAL | home.luau:885 `agent = a.agent or harness` gives the harness mark only; no model maker mark | core? | A |
| Beside: accent "Open" value when its tab is open | crates/ui/src/shell/summary.rs:752 | MISSING | ds/panel_home.luau:246 maps status and time only; `tab_open`, `is_open` no hit | template? | A |
| Beside: "Previous agents (N)" fold with hairline, "N failed" and chevron | crates/ui/src/shell/summary.rs:802 | MISSING | home.luau:1059 one flat list. ds/session_lanes.luau:8 has "{n} finished" fold but only behind `chat_lanes_enabled` | template? | A |
| Beside: child threads (opened from or delegated by) with kind and status or "Xm ago", "Expired" | crates/ui/src/shell/summary.rs:813 | PARTIAL | home.luau:1050 `part("panel-home-side"` side chats via sessions.children, panel home only; no Expired value and no kind label in a hint. Whether delegated children are included: not settled by reading sessions.children | core? | A |
| Beside: "N more" and "Show fewer" past 8 | crates/ui/src/shell/summary.rs:867 | PARTIAL | apps/zgx/ui/ds/panel_home.luau:51 `M.LANE_FIRST = 5` with Show N more and Show less, wired at home.luau:929-930; panel home only, cap 5 not 8 | template? | A |
| Beside: running shell rows with command, elapsed and hover Stop | crates/ui/src/shell/summary.rs:887 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:722 Stop on a task row in the composer dock, not beside the thread | template? | A |
| Beside: "Task: title" row with "step N of M", opens mission | crates/ui/src/shell/summary.rs:906 | MISSING | `mission_thread`, `step .* of`: empty in screens; Mission hits are macOS | engine? | C |
| Beside: "Stop all" foot row | crates/ui/src/shell/summary.rs:923 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:83 `on_stop_all` in the dock header, not in the panel home | template? | A |
| Beside: "Nothing beside this thread" empty line | crates/ui/src/shell/summary.rs:930 | MISSING | home.luau:15 "A part with nothing in it isn't shown" | template? | C |
| Actions section in the column and rail popover (rows themselves: see Project Actions) | crates/ui/src/shell/summary.rs:461 | PARTIAL | home.luau:712 `id = "panel-home-actions"`; panel home only, no rail popover | template? | C |
| Actions section: run status tint Running, Done, Failed from terminal exit | crates/ui/src/shell/summary.rs:503 | MISSING | home.luau:453 `action_row` has icon, name, gear only; no exit state read | core? | C |
| Status and value tints: Text, Tone, Dot, Open value kinds | crates/ui/src/shell/summary.rs:1535 | PARTIAL | ds/panel_home.luau:246 status glyph via ds/status; no Tone or Open kinds, not used on action rows | template? | C |
| Label and heading ink (labels primary, headings muted) | crates/ui/src/shell/summary.rs:187 | PARTIAL | home.luau:482 action rows use `$text.primary`; only in panel home | template? | C |
| Terminal dock under the sidecar | crates/ui/src/shell/summary.rs:991 | MISSING | ui/screens/panel/terminal.luau is a tab only; `dock` in panel and shell: no terminal hit | template? | C |
| Session lanes details card with title bar button | crates/ui/src/shell/summary.rs:699 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:45 `M.enabled = ui.state("chat_lanes_enabled", false)`; drawn by ds/session_lanes.luau, shown nowhere while the flag is off (title_bar.luau:80) | template? | C |

### Right panel (surface host)

zgx's terminal and side chats live here as tabs. Tab groups, the `+` button and the panel home page are zgx-only (see Coverage notes).

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Pane tool tabs always in the strip: Changes, Files, Browser | crates/ui/src/shell.rs:18713 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:1116 `id = "panel-open-browser"` lists kinds on the home page with keys; nothing fixed in the strip. Changes only from plugins-builtin/git/init.luau:31 `zeron.tab(Repo.KINDS.changes` | template? | - |
| Pane tool: Device | crates/ui/src/shell/pane_tools.rs:17 | MISSING | `HubDevice`, `device_hub`, `simulator`: empty in screens, ds, src | engine? | D |
| Opening the pane lands on the last or default tool | crates/ui/src/shell/pane_tools.rs:140 | MISSING | apps/zgx/ui/screens/panel/init.luau:4 "Opening it shows its empty page". `last_pane`, `default_tool`: empty | template? | - |
| Changes tool head: Uncommitted and History segments | crates/ui/src/shell/pane_tools.rs:207 | PARTIAL | plugins-builtin/git/init.luau:34 History is a second tab from the Git plugin, no segmented switch | plugin? | C |
| Changes tool head: Review chip and findings list | crates/ui/src/shell/pane_tools.rs:226 | MISSING | `render_review_chip`, `review_changes`, `findings`: empty in screens and plugins-builtin | core? | B |
| Tab chip with icon, title, active look | crates/ui/src/shell.rs:18950 | HAVE | apps/zgx/ui/screens/panel/init.luau:846 `role = "tab"`, make_icon at init.luau:752; confirmed for all tab kinds | - | - |
| Child tab kind badge: 20 square wash behind the mark, with brand tint | crates/ui/src/shell.rs:19062 | MISSING | init.luau:766 `Icon { name = Lanes.icon(tab)` plain 14 icon; no wash badge and no tint | template? | A |
| Running dot on a working child tab | crates/ui/src/shell.rs:19083 | MISSING | make_icon at init.luau:752 has no status; `running` no hit on the chip | template? | A |
| Mini spinner replacing the icon while a browser tab loads or a subagent streams | crates/ui/src/shell.rs:19104 | MISSING | init.luau:758 favicon or globe only; the loading indicator is in the address bar (browser.luau:956) | template? | - |
| Favicon on a browser tab | crates/ui/src/shell.rs:18901 | HAVE | init.luau:758 `return if Browser then Browser.icon(tab) or ""` then `ui.image`; browser.luau:221 supplies it | - | - |
| File icon by file name on a file tab | crates/ui/src/shell.rs:19114 | HAVE | init.luau:780 `FileIcon { name = name, size = 14 }` from Files.tab_file | - | - |
| Unsaved dot that swaps for close on hover | crates/ui/src/shell.rs:19172 | HAVE | init.luau:983 `return dirty() and not hovered:get()` | - | - |
| Close button with "Close tab" tooltip | crates/ui/src/shell.rs:19158 | HAVE | init.luau:27 "at its end a dot ... and x under the pointer"; close(id) at init.luau:697 | - | - |
| Middle click closes | crates/ui/src/shell.rs:19019 | HAVE | init.luau:880 `if e.button == "middle" then` | - | - |
| Tab menu: Close tab, Close other tabs, Close tabs to the left, to the right | crates/ui/src/shell.rs:17007 | HAVE | init.luau:808 to init.luau:822 `panel.tab.close`, `close_others`, `close_left`, `close_right` | - | - |
| Tab menu extras for a side chat (the chat row menu) | crates/ui/src/shell.rs:18996 | HAVE | init.luau:579 `M.tab_menu` uses `sidebar.session_menu(tab.chat)` | - | A |
| Drag reorder with ghost and 150 ms slide of neighbours | crates/ui/src/shell.rs:19025 | HAVE | init.luau:887 `on_drag`, init.luau:893 `drag_preview`, init.luau:926 `on_drag_over` | - | - |
| Tooltip with detail path or kind on a tab | crates/ui/src/shell.rs:18966 | MISSING | apps/zgx/ui/screens/panel/init.luau:970 the only chip tooltip is on the close button (`panel.tab.close_tooltip`) | template? | - |
| Slim tabs when out of room | crates/ui/src/shell.rs:2457 | PARTIAL | init.luau:1150 `fade_overflow = true`: strip scrolls with faded edges instead of narrowing tabs | template? | - |
| Overflow button "more tabs" with a menu of hidden tabs | crates/ui/src/shell.rs:19277 | PARTIAL | init.luau:1150 scroll takes the job; no menu of hidden tabs. `right_more`, `more tabs`: empty | template? | - |
| Double click a device tab to rename it | crates/ui/src/shell.rs:18991 | MISSING | No device tabs in state.luau:21 `export type Kind` | engine? | D |
| Takeover expand and collapse of the panel | crates/ui/src/shell.rs:19355 | HAVE | init.luau:1187 `id = "panel-expand"` calling `shell_view.toggle_expanded()` | - | - |
| Panel width tween on open, close and takeover | crates/ui/src/shell/panel_layout.rs:10 | HAVE | apps/zgx/ui/screens/shell/page.luau:137 `motion.tween(gap_to, motion.sidebar)` and the width path at page.luau:183 `local base`; easing parity not run | - | - |
| Resize seam between chat and panel | crates/ui/src/shell.rs:21102 | HAVE | page.luau:1068 `cursor = "col_resize"`, page.luau:1069 `shell.page.resize_files` | - | - |
| Double click seam resets widths | crates/ui/src/shell/panel_layout.rs:412 | MISSING | `double`, `clicks`, `click_count` in screens/shell/page.luau: only page.luau:589, the title bar strip | template? | - |
| Edge bounce when the seam hits its limit | crates/ui/src/shell.rs:11317 | MISSING | `bounce` in screens/shell: empty | template? | - |
| Responsive fit: oldest open column hides first, hidden not closed | crates/ui/src/shell/panel_layout.rs:60 | HAVE | apps/zgx/ui/screens/shell/fit.luau:1 cites `horizontal_panel_fit`; fit.toggle_panel in the same file | - | - |
| Tabs and active tab kept per chat | crates/ui/src/shell.rs:18780 | HAVE | apps/zgx/ui/screens/panel/state.luau:126 `function M.of(key: string?): Session`, keyed `chat:<id>` in panel/init.luau | - | - |
| Closing the last tab closes the pane | crates/ui/src/shell/files_panel.rs:441 | PARTIAL | init.luau:684 `close_panel_with_last_tab:peek() == true`: Settings General pref, off by default, so the pane stays on its home page | template? | - |
| Right pane on the New chat canvas, riding through the send | crates/ui/src/shell/files_panel.rs:498 | MISSING | apps/zgx/ui/screens/shell/view.luau:10 "A new chat shows" none | core? | - |
| Keys: Cmd E files, Cmd J terminal, Cmd R pane, Cmd W closes tab | crates/ui/src/shell.rs:596 | HAVE | apps/zgx/ui/screens/shell/keys.luau:39 `shell.toggle_files`, keys.luau:40, keys.luau:41; init.luau:376 `close_focused_tab` | - | - |
| Subagent tab: read only transcript, own jump pill | crates/ui/src/shell.rs:18503 | HAVE | apps/zgx/ui/screens/chat/lane_tab.luau:703 `if tab.kind == "subagent" then` branch, lane_tab.luau:657 `foot = if tab.kind == "subagent" then nil` | - | A |
| Sidechat tab: context line, transcript, own composer | crates/ui/src/shell.rs:18540 | PARTIAL | lane_tab.luau:6 transcript and own composer; no context line: `context_line`, `from_` empty in lane_tab.luau | core? | B |
| Pane holding a chat paints the chat background layer | crates/ui/src/shell.rs:18559 | UNSURE | Not found in lane_tab.luau by `wallpaper` or `background`; settle with a screenshot of a side chat tab over a wallpaper | template? | A |
| Fade through when navigation changes the conversation column frame | crates/ui/src/composer_dock/panel_handoff.rs:14 | MISSING | `route_motion`, `fade_through`, `handoff` in screens/shell: empty; `src/route_motion_tests.rs` is tests only | template? | - |

### Files pane

gpui: an Explorer tool plus one tab per file. zgx: one tab holding its tree beside its file (ds/files_pane.luau). Noted once here.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Virtualized tree with 27 row, chevron, file icon, name | crates/ui/src/files/tree.rs:250 | HAVE | apps/zgx/ui/ds/file_tree.luau:1062 `local view = math.max(600, (list_view.height or 0)) + 2 * ROW`; file_tree.luau:95 `local ROW = 26`, wired through ds/files_pane.luau | - | - |
| Indent guides | crates/ui/src/files/tree.rs:26 | HAVE | file_tree.luau:1911 `local function guides(id: number)` | - | - |
| Ignored entries dimmed | crates/ui/src/files/tree.rs:342 | HAVE | file_tree.luau:2257 `opacity = if n.ignored then 0.5 else 1` | - | - |
| Git status tint on names, ancestors included | crates/ui/src/files/git_status.rs:42 | HAVE | file_tree.luau:127 `local LETTER` plus name ink; folder dot; applied by screens/files/workspace.luau:623 `M.apply_git`. zgx adds the letter | - | - |
| "Git status unavailable" and "or incomplete" notice under the header | crates/ui/src/files/git_status.rs:148 | MISSING | `unavailable`, `incomplete`, `git_unavail` in screens/files and src/files.rs: empty | core? | - |
| Status rows inside a folder: Loading, Empty folder | crates/ui/src/files/tree.rs:433 | PARTIAL | file_tree.luau:645 `loading = true` and ds.file_tree.empty at file_tree.luau:2901 for the whole tree; "Empty folder" row inside a folder not found | template? | - |
| Folder load error row with Retry | crates/ui/src/files/tree.rs:444 | PARTIAL | screens/files/init.luau:552 whole pane failure with try again; a per folder retry row not found (workspace.luau keeps problem notices) | template? | - |
| "Load more" row for paged folders | crates/ui/src/files/tree.rs:493 | HAVE | src/files.rs:692 `nextCursor` followed automatically, up to MAX_PAGES (src/files.rs:96); no row needed by design | - | - |
| Tree scrollbar rail | crates/ui/src/files/tree.rs:105 | HAVE | file_tree.luau:58 `local Rail = require("@self/rail")` | - | - |
| Keyboard: arrows, left and right fold, Enter or Space open | crates/ui/src/files/tree.rs:537 | HAVE | file_tree.luau:1830 `elseif k == "ArrowUp" then`, file_tree.luau:1862 `elseif k == "ArrowLeft" and n then` | - | - |
| Multi select with Cmd and Shift click | crates/ui/src/files/tree.rs:363 | HAVE | file_tree.luau:1245 `local function select_range(to: number)`, file_tree.luau:1261 `local function toggle_selected(id: number)` | - | - |
| Search field in the header | crates/ui/src/files/mod.rs:641 | HAVE | file_tree.luau:2792 `locale.t("ds.file_tree.filter")` | - | - |
| Search results: flat fuzzy list | crates/ui/src/files/search.rs:548 | PARTIAL | file_tree.luau:21 filter keeps matches in the tree with folders around them, matched letters marked; api.search at screens/files/api.luau:114 finds unread folders; no flat list | template? | - |
| Search states: Searching, No files found, "Showing the first 200 matches" | crates/ui/src/files/search.rs:555 | PARTIAL | file_tree.luau:2899 `ds.file_tree.no_match` with clear filter at file_tree.luau:2912; no Searching line or cap line | template? | - |
| Escape clears search and returns focus to the tree | crates/ui/src/files/mod.rs:1291 | HAVE | file_tree.luau:23 lists Esc; file_tree.luau:2849 clear filter | - | - |
| Eye toggle: "Show all files (even hidden)" | crates/ui/src/files/mod.rs:1326 | HAVE | file_tree.luau:2872 `tool("ds.file_tree.show_ignored_files"` | - | - |
| Projectless root label "Files in cwd, device" | crates/ui/src/files/mod.rs:428 | MISSING | `projectless`, `files_in`: empty in screens/files | template? | - |
| Watch banner "File updates interrupted, retrying" with "Refresh now" | crates/ui/src/files/mod.rs:546 | MISSING | `interrupted`, `refresh_now`, `watch_lost` in screens/files and src/files.rs: empty; workspace.luau:1027 watches silently | core? | - |
| Watch keeps tree and open file current on disk changes | crates/ui/src/files/watch.rs:42 | HAVE | workspace.luau:1027 `function M.watch` through screens/files/api.luau:140 to `files.watch` | - | - |
| Cloud chat asleep card: "Cloud agent is asleep", "Wake up", waking spinner | crates/ui/src/shell/files_panel.rs:282 | MISSING | init.luau:552 `files.unreachable.title` with try again; `asleep`, `Wake`: empty in screens/files and panel | core? | - |
| Context menu: Add to chat | crates/ui/src/files/context_menu.rs:211 | HAVE | file_tree.luau:1682 `ds.file_tree.add_to_chat`, wired at apps/zgx/ui/screens/files/init.luau:368 `on_add_to_chat` | - | - |
| Context menu: Copy path or Copy paths | crates/ui/src/files/context_menu.rs:213 | HAVE | file_tree.luau:1687 copy_path and copy_paths; adds relative at file_tree.luau:1695 | - | - |
| Context menu: Rename | crates/ui/src/files/context_menu.rs:216 | HAVE | file_tree.luau:1712 `ds.file_tree.rename` with F2 | - | - |
| Context menu: Delete or Delete N items | crates/ui/src/files/context_menu.rs:202 | HAVE | file_tree.luau:1730 trash or delete with count | - | - |
| Menu keys: arrows skip disabled, Enter, Escape | crates/ui/src/files/context_menu.rs:101 | HAVE | ds/context_menu used by file_tree.luau:3053; file_tree.luau:28 "A secondary click, the Menu key or shift F10" | - | - |
| Inline rename with validation "Enter a single file name" | crates/ui/src/files/rename.rs:173 | HAVE | file_tree.luau:513 `name_needed`, file_tree.luau:515 `name_slash`, file_tree.luau:2107 `rename_named` | - | - |
| Delete dialog "Delete permanently?" with folder and buffer wording | crates/ui/src/files/rename.rs:348 | HAVE | file_tree.luau:1736 confirm_trash and confirm_delete; screens/files/init.luau:18 "Deleting's question" | - | - |
| Drag rows to a folder, multi selection, autoscroll, spring open | crates/ui/src/files/drag.rs:201 | HAVE | file_tree.luau:2346 `on_drag`, file_tree.luau:2403 `on_drop`, file_tree.luau:2412 `on_drag_spring` | - | - |
| Drop row "Move to workspace root" | crates/ui/src/files/drag.rs:111 | PARTIAL | file_tree.luau:2709 dropping past the rows moves to the top; no labelled target | template? | - |
| Drag a path out to the composer as a chip, with ghost | crates/ui/src/files/mod.rs:189 | HAVE | file_tree.luau:2352 `paths = paths_of(ids)`, apps/zgx/ui/screens/chat/shared.luau:377 `workspace_paths` | - | A |
| Mutation errors with batch counts "Moved 2 of 5" | crates/ui/src/shell/file_mutations.rs:196 | PARTIAL | workspace.luau:1073 `not_moved`, workspace.luau:1155 `not_deleted` per path; no N of M summary | template? | - |
| Editor header breadcrumb with hover path | crates/ui/src/files/preview.rs:2321 | HAVE | apps/zgx/ui/ds/file_viewer.luau:7 header; file_viewer.luau:878 `show_in_tree` per folder | - | - |
| Header: Save button when dirty | crates/ui/src/files/preview.rs:2496 | HAVE | file_viewer.luau:1437 `locale.t("common.save")` | - | - |
| Header: Reveal file in tree | crates/ui/src/files/preview.rs:2519 | HAVE | file_viewer.luau:878 `ds.file_viewer.show_in_tree`; file_viewer.luau:16 Reveal | - | - |
| Header: Open in default editor | crates/ui/src/files/preview.rs:2531 | HAVE | file_viewer.luau:1658 `open_in_editor`, wired init.luau:529 `on_open_editor` | - | - |
| Header: word wrap toggle | crates/ui/src/files/preview.rs:2544 | HAVE | file_viewer.luau:1286 `ds.file_viewer.wrap_lines`; Settings Files word wrap via screens/settings/prefs.luau | - | - |
| Header: Markdown preview or source | crates/ui/src/files/preview.rs:2440 | HAVE | file_viewer.luau:1228 `ds.file_viewer.preview` and `source` segmented | - | - |
| Badges and notices: Save failed, Save conflict, Deleted on disk, Changed on disk | crates/ui/src/files/preview.rs:2354 | HAVE | file_viewer.luau:1493 `deleted_on_disk`, file_viewer.luau:1530 `changed_on_disk`, workspace.luau:873 `not_saved` | - | - |
| Reload dialog: Keep Editing, Reload from Disk, Cancel, Discard and Reload | crates/ui/src/files/preview.rs:2255 | HAVE | file_viewer.luau:1534 `keep_mine`, file_viewer.luau:1541 `common.reload` banner | - | - |
| Close with unsaved: Retry, Keep Open, Discard Changes | crates/ui/src/files/preview.rs:2186 | HAVE | apps/zgx/ui/screens/panel/init.luau:708 `why = "unsaved"` dialog before closing | - | - |
| Autosave | crates/ui/src/files/preview.rs:1496 | HAVE | screens/files/init.luau:392 `prefs.autosave:get()` into file_viewer.luau:1154 | - | - |
| Code editor: edit, undo, syntax colour, font size | crates/ui/src/files/editor.rs:105 | HAVE | apps/zgx/ui/ds/code_editor.luau wired by file_viewer.luau:1567; zgx adds find, go to line, folds | - | - |
| Editor context menu: Cut, Copy, Paste, Select All | crates/ui/src/files/mod.rs:828 | HAVE | apps/zgx/ui/ds/editor_menu.luau:10 `EditorMenu.on(props, { takes_paste`; host at apps/zgx/src/editor_menu.rs | - | - |
| Read only reasons: binary, encoding, symlink, permission, too large, mixed line endings, outside folder | crates/ui/src/files/preview.rs:3393 | PARTIAL | file_viewer.luau:1627 binary, file_viewer.luau:1651 large, workspace.luau:886 generic `read_only`; no reason specific wording for symlink, permission, line endings, outside folder | template? | - |
| "Large file preview is truncated and read-only" | crates/ui/src/files/preview.rs:2862 | HAVE | workspace.luau:745 `f.readonly == "tooLarge" or f.truncated`, file_viewer.luau:1654 large body | - | - |
| Line link from chat opens and centres the line | crates/ui/src/files/preview.rs:577 | HAVE | apps/zgx/ui/screens/panel/init.luau:474 `Files.show_line(shown, path, at)` | - | A |
| Markdown preview: blocks, links, code copy | crates/ui/src/files/markdown_preview.rs:1071 | HAVE | file_viewer.luau:1716 `Markdown {`, apps/zgx/ui/ds/markdown.luau:596 `copy_code` | - | - |
| Markdown preview: task checkbox toggle writes the file | crates/ui/src/files/markdown_preview.rs:1139 | HAVE | markdown.luau:76 `task`, file_viewer.luau:1730 "A task's box" | - | - |
| Markdown preview: math | crates/ui/src/files/markdown_preview.rs:1136 | HAVE | markdown.luau:45 `local Math = require("@self/math")` | - | - |
| Markdown preview: mermaid diagrams with "Rendering diagram" | crates/ui/src/files/markdown_preview.rs:1182 | MISSING | `mermaid` in screens, ds, src: only the comment at markdown.luau:864 ("renderer of its own: .md-code.lang-mermaid") | core? | - |
| Markdown preview: workspace images, "Loading image", limit message | crates/ui/src/files/markdown_preview.rs:1237 | HAVE | file_viewer.luau:1720 `image =` via workspace.luau:570 `M.picture`; the limit message not found, not ported wording | - | - |
| Image preview with loading, removed and timeout errors | crates/ui/src/files/image_preview.rs:173 | HAVE | file_viewer.luau:330 `image_view`, zoom at file_viewer.luau:369, api.luau:126 `files.image` | - | - |
| Review comment adder on a line | crates/ui/src/comment_ui.rs:18 | HAVE | screens/files/init.luau:467 `on_add_block`, code_editor.luau:28 "A block stands between two lines" | - | - |
| Comment card: Edit, Remove, hover reveal | crates/ui/src/comment_ui.rs:50 | HAVE | screens/files/init.luau:462 `comments.remove(b.key)`, screens/files/comments.luau:64 `function M.edit` | - | - |
| Comment draft: Cancel, Comment or Save | crates/ui/src/comment_ui.rs:384 | HAVE | screens/files/init.luau:424 `files.comment.placeholder`, init.luau:425 `files.comment.submit` | - | - |
| Comments follow edits (live anchor) | crates/ui/src/files/preview.rs:846 | HAVE | screens/files/init.luau:483 `comments.move(key, line)` through `on_block_moved` | - | - |
| Comments staged on the composer | crates/ui/src/comments.rs:1 | HAVE | screens/files/comments.luau:42 `attach_comment`, chip kind comment | - | - |
| Comments on a Markdown preview paragraph | crates/ui/src/files/preview.rs:1087 | MISSING | file_viewer.luau:1567 `blocks` go to CodeEditor only; Markdown at file_viewer.luau:1716 gets none | core? | - |
| Show or hide a comment marker in the gutter | crates/ui/src/files/preview.rs:2911 | MISSING | `hide_block`, `block_open`, `toggle_block`, `fold_block` in ds/code_editor.luau and screens/files/init.luau: empty | template? | - |
| Explorer footer: Subagents section with status glyph, title, time, 29 rows | crates/ui/src/files/sections.rs:870 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:1059 on the panel home, not under the tree | template? | A |
| Explorer footer: running first, "Finished" fold split into Completed and Failed | crates/ui/src/files/subagents.rs:27 | MISSING | home.luau:1059 flat list; ds/session_lanes.luau:8 `{n} finished` only behind `chat_lanes_enabled` | template? | A |
| Explorer footer: Chats section with "+" New side chat and Fork in its header | crates/ui/src/files/sections.rs:588 | PARTIAL | home.luau:1128 `panel-open-side-chat`, home.luau:1131 `panel-open-fork` with keys S and K; home.luau:1050 list. Not in a header | template? | A |
| Empty states: "Subagents will appear here", "Side chats will appear here" with pills | crates/ui/src/files/sections.rs:808 | MISSING | home.luau:15 "A part with nothing in it isn't shown" | template? | A |
| "Show N more" paged by 10 | crates/ui/src/files/sections.rs:1175 | PARTIAL | ds/panel_home.luau:51 `LANE_FIRST = 5` | template? | A |
| Double click a side chat row: inline rename | crates/ui/src/files/sections.rs:451 | PARTIAL | home.luau:897 `side_menu` gives the sidebar's Rename by menu; double click not found | template? | A |

### Terminal

gpui's terminal is a bottom drawer under the conversation (and under the sidecar). zgx's is a tab in the right panel, drawn by `ui.terminal` from the zgx dependency (apps/zgx/Cargo.toml:41 feature `terminal`; dependency source crates/zgx-terminal/src/view.rs at rev 99a50ad). Rows below do not repeat that.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Bottom drawer in the main column, per chat | crates/ui/src/shell.rs:18215 | MISSING | apps/zgx/ui/screens/panel/terminal.luau:1 "A terminal tab"; no drawer in screens/chat or screens/shell | template? | C |
| Sidecar column stops above the drawer | crates/ui/src/terminal/dock.rs:15 | MISSING | No drawer, no sidecar | template? | C |
| Composer, terminal and transcript share one same-frame height budget | crates/ui/src/terminal/dock.rs:15 | MISSING | No drawer; `reserved_height`, `above_terminal`: empty | template? | C |
| Drawer drag handle, 160 to 55 percent clamp, persisted height | crates/ui/src/shell.rs:18267 | MISSING | `terminal_height`, `terminal-resize`: empty | template? | C |
| Drawer 200 ms open and close tween, Cmd J | crates/ui/src/shell.rs:7951 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:41 `shell.toggle_terminal` toggles the panel tab; no drawer motion | template? | C |
| Footer "Terminal" button with kbd hint, accent while open | crates/ui/src/pickers.rs:128 | MISSING | `terminal` in screens/chat/composer.luau, screens/chat/dock.luau: empty | template? | C |
| Tab bar: tabs with OSC title, "Terminal N" fallback | crates/ui/src/terminal/panel.rs:584 | HAVE | apps/zgx/ui/screens/panel/terminal.luau:34 `function M.title(tab)`; state.luau:29 "for its title (Terminal 2)" | - | C |
| Close tab with "Close terminal" tooltip | crates/ui/src/terminal/panel.rs:2215 | HAVE | apps/zgx/ui/screens/panel/init.luau:970 panel close button; terminal.luau:59 `M.close` ends it | - | C |
| Closing a busy terminal asks first | crates/ui/src/terminal/panel.rs:2034 | HAVE | init.luau:712 `Terminal.closing(tab, function(busy` through terminal_api.luau:27 `terminal.status`. gpui's close has no question; zgx adds it | - | C |
| Middle click closes, drag reorder with ghost | crates/ui/src/terminal/panel.rs:2249 | HAVE | init.luau:880 and init.luau:887, the panel's own tabs | - | C |
| "New terminal" button | crates/ui/src/terminal/panel.rs:2324 | PARTIAL | home.luau:1122 `panel-open-terminal` key T after "+" at init.luau:1071; no one click button | template? | C |
| "Hide terminal" chevron | crates/ui/src/terminal/panel.rs:2352 | PARTIAL | Panel collapse by keys.luau:41 only; no chevron on the tab | template? | C |
| Selection: word and line by click count, drag, autoscroll | crates/ui/src/terminal/panel.rs:1567 | HAVE | dependency zgx-terminal/src/view.rs:943 `2 => SelectionType::Semantic`; wired through terminal_api.luau:49 `ui.terminal` | - | C |
| Cmd C copies selection, Cmd V pastes | crates/ui/src/terminal/panel.rs:1870 | HAVE | zgx-terminal/src/view.rs:760 `fn copy`, view.rs:770 `fn paste_clipboard` | - | C |
| Copy flash on the selection | crates/ui/src/terminal/view.rs:573 | MISSING | `flash` in zgx-terminal/src/view.rs: empty | engine? | C |
| Scrollbar rail with drag | crates/ui/src/terminal/panel.rs:2013 | MISSING | `scrollbar`, `scroll_bar`, `rail` in dependency crates/zgx-terminal/src: empty | engine? | C |
| Mouse reports for programs that ask, Shift still selects | crates/ui/src/terminal/panel.rs:1767 | HAVE | dependency zgx-terminal/src/view.rs:900 `let reported = mode.intersects(TermMode::MOUSE_MODE) && !modifiers.shift` | - | C |
| Predicted local echo on slow links | crates/ui/src/terminal/panel.rs:1261 | MISSING | `predict` in zgx-terminal/src/view.rs: empty; src/terminal.rs bridge only passes bytes | engine? | C |
| Low contrast program colours lifted | crates/ui/src/terminal/view.rs:460 | MISSING | `contrast` in dependency crates/zgx-terminal/src: empty | engine? | C |
| "[process exited N]" trailer | crates/ui/src/terminal/panel.rs:202 | MISSING | `process exited` in crates/zgx-terminal/src and apps/zgx/src/terminal.rs: empty; view.rs:406 only emits `TerminalEvent::Exited`, src/terminal.rs:67 reads a status flag | core? | C |
| Stream reconnect with backoff | crates/ui/src/terminal/panel.rs:88 | PARTIAL | src/terminal.rs:486 bridge attaches; apps/zgx/src/terminal.rs header says the session survives reloads; backoff not seen in what was read | core? | C |
| Failed tab message | crates/ui/src/terminal/panel.rs:708 | HAVE | terminal.luau:177 `ds.EmptyState` with `panel.terminal.failed`, offline and update wording | - | C |
| Agent opened terminal attaches as "Agent terminal" tab and opens the drawer | crates/ui/src/shell/actions_ui.rs:60 | MISSING | `WatchAgentTerminals`, `agent_terminal` in apps/zgx/src, ui/screens, ui/ds: empty | core? | C |
| Selection shared with the agent (`SetTerminalSelection`) | crates/ui/src/terminal/panel.rs:1686 | MISSING | `SetTerminalSelection`, `ListTerminals` in the same scope: empty | core? | C |
| Selection auto staged as a composer quote | crates/ui/src/state.rs:1522 | MISSING | `terminal_quote`: empty; ds/quote.luau has no terminal kind in screens/chat | core? | A |
| Titlebar New tab menu: New terminal, Claude Code CLI, Codex CLI (`term:` tabs) | crates/ui/src/shell/terminal_tabs.rs:41 | MISSING | init.luau:1071 "+" goes to the home page; `term:`, `New Claude Code CLI`: empty. frame-nav region owns the file | engine? | C |
| Sidebar "Terminals" section with rows and close | crates/ui/src/shell/terminal_tabs.rs:457 | MISSING | `Terminals` in screens/shell/sidebar.luau: empty. frame-nav owns the file | template? | C |
| Full page terminal column and "Terminal background" setting | crates/ui/src/shell/terminal_tabs.rs:574 | MISSING | `terminal_background`, `Terminal background`: empty in screens/settings; appearance.luau:353 is the font line | template? | C |
| Theme owns terminal background, foreground, selection and ANSI | crates/ui/src/terminal/view.rs:60 | PARTIAL | apps/zgx/ui/ds/palettes.luau:8 "zgx's terminal paints a fixed palette"; palettes.luau:59 `ansi` feeds other tokens only | engine? | C |

### Browser

Address suggestions, history, per site zoom, find in page, inspector, downloads and Settings Browser are zgx-only: gpui's `crates/ui/src/browser` and `shell.rs` have no such surface (`suggest`, `zoom`, `find`, `inspector` empty there). Listed in Coverage notes, no rows. Annotate rows excluded per the brief.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Back, Forward with disabled state | crates/ui/src/browser/view.rs:573 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1005 `common.back`, browser.luau:1017 `panel.browser.forward` | - | - |
| Reload | crates/ui/src/browser/view.rs:595 | HAVE | browser.luau:1038 `common.reload`; browser.luau:1030 Stop is zgx's addition | - | - |
| Address field, "Website or localhost:3000" placeholder | crates/ui/src/browser/mod.rs:259 | HAVE | browser.luau:897 `panel.browser.address`, browser.luau:900 placeholder | - | - |
| Go to address button | crates/ui/src/browser/view.rs:638 | MISSING | Enter only; `panel.browser.go`, `go_to`: empty in browser.luau | template? | - |
| Open in default browser button | crates/ui/src/browser/view.rs:660 | PARTIAL | browser.luau:834 in the more menu, not in the bar | template? | - |
| Address validation wording | crates/ui/src/browser/model.rs:93 | HAVE | browser_api.luau:72 `M.normalize`, the header cites `normalize_address` | - | - |
| Local file address says "Open them from Files" | crates/ui/src/browser/model.rs:69 | HAVE | browser_api.luau:38 `LOCAL_FILE`; browser.luau:1595 `panel.browser.file_title` | - | - |
| Enter submits, Escape restores the address | crates/ui/src/browser/view.rs:113 | HAVE | browser_suggest.luau:559 `if open and k == "Enter" then`, browser_suggest.luau:566 `if open and k == "Escape" then` | - | - |
| Keys: Cmd L, Cmd T, Cmd W, Cmd shift R | crates/ui/src/browser/mod.rs:62 | HAVE | browser.luau:154 commands, browser.luau:157 `panel.new_browser_tab`, browser.luau:178 `panel.reload_page` | - | - |
| Keys: Cmd [ and Cmd ] | crates/ui/src/browser/mod.rs:39 | PARTIAL | browser.luau:113 "the router's here; back and forward are the bar's and WebKit's swipe" | core? | - |
| Mouse side buttons inert over the page | crates/ui/src/browser/view.rs:910 | UNSURE | Not visible in browser.luau; settle by pressing them over a page in a Beta | core? | - |
| Start page previews list: "Running on your device", service row, Open | crates/ui/src/browser/view.rs:132 | PARTIAL | browser.luau:1506 start page says ports are the panel home's (home.luau:1013 `panel-home-ports`); suggestions also list them | template? | - |
| Start page: "Looking for dev servers", "Start a dev server" hints | crates/ui/src/browser/view.rs:257 | MISSING | browser.luau:1510 `panel.browser.start.browse_title` only | template? | - |
| "Or enter a website address" | crates/ui/src/browser/view.rs:286 | MISSING | Not needed by zgx's start page, no equivalent | template? | - |
| Dev server open through the preview proxy | crates/ui/src/browser/mod.rs:188 | HAVE | apps/zgx/src/previews.rs:6 "its proxy gives each a `*.localhost` address", previews.luau:1 | - | - |
| Empty states: "Couldn't load this page" with Retry page or Enter an address | crates/ui/src/browser/view.rs:319 | HAVE | browser.luau:1614 `panel.browser.failed_title` and offline, browser.luau:1621 `common.retry` | - | - |
| "Starting browser", "Opened in your browser" | crates/ui/src/browser/view.rs:321 | MISSING | No such states; `ui.web` page is immediate | template? | - |
| "Preview your work" empty page | crates/ui/src/browser/view.rs:325 | PARTIAL | browser.luau:1510 own wording | template? | - |
| Persistence notice for an unsupported profile store | crates/ui/src/browser/view.rs:915 | MISSING | `persistence` in browser.luau: empty | core? | - |
| "Localhost opens on this device" remote notice | crates/ui/src/browser/view.rs:920 | MISSING | `localhost`, `loopback`, `remote` in browser.luau: empty | template? | - |
| "Opens in your default browser" footer on platforms without embedded pages | crates/ui/src/browser/view.rs:924 | UNSURE | zgx-desktop has `webview2` and `webkitgtk` features, so the case may not exist; settle by building on each platform | template? | - |
| Profiles: website data per workspace scope, user, organization | crates/ui/src/browser/profile.rs:12 | HAVE | apps/zgx/ui/screens/panel/browser_data.luau:49 `function M.profile()`, browser_data.luau:57 `local user = account.user`, used at browser.luau:380 `profile = profile`; per account, no workspace scope split | - | - |
| New window requests open as a tab | crates/ui/src/browser/mod.rs:912 | HAVE | browser.luau:1553 `on_new_window` | - | - |
| Page loading and title drive the tab | crates/ui/src/browser/mod.rs:337 | HAVE | browser.luau:262 `M.title`, init.luau:758 | - | - |
| Linux pages (GTK helper and WPE) | crates/ui/src/browser/linux/mod.rs:1 | UNSURE | apps/zgx/Cargo.toml:36 `webkitgtk` is a build feature; screen code is shared. Settle by running on Linux | engine? | - |
| Windows pages (WebView2) | crates/ui/src/browser/windows_webview.rs:1 | UNSURE | zgx-desktop Cargo.toml `webview2` feature, apps/zgx/Cargo.toml:41 does not list it. Settle by building on Windows | engine? | - |
| Agent browser tool host: list, open, state, navigate, click, type, scroll, screenshot | crates/ui/src/browser/automation.rs:22 | MISSING | `browser_control`, `ComputerHost`, `automation`, `WATCH_COMPUTER_HOST`: empty in apps/zgx/src and screens | engine? | B |
| Agent evaluate and diagnostics, gated by Developer access | crates/ui/src/browser/diagnostics.js:1 | MISSING | As above. Toggle lives in crates/ui/src/settings/computer.rs:1223, settings region | engine? | B |
| Agent created tab in the thread's panel, tab ownership errors | crates/ui/src/shell/browser_control.rs:146 | MISSING | As above | engine? | B |
| Pause when desktop is locked, stop or release per thread | crates/ui/src/browser/control_admission.rs:23 | MISSING | As above | engine? | B |
| "Resume agent" button after you take over | crates/ui/src/browser/view.rs:734 | MISSING | `Resume agent`, `resume_control`: empty in browser.luau | engine? | B |
| Escape take over while an agent drives | crates/ui/src/browser/control_host.rs:19 | MISSING | `EscapeKillSwitch` counterpart: empty | engine? | B |
| Permission UI for the agent browser | crates/ui/src/browser/control_host.rs:18 | MISSING | No prompt found; gpui's own is the computer approval flow, native-hosts region | engine? | B |
| html_preview host: windowless page to PNG, height and console for the agent | crates/ui/src/browser/preview_host.rs:1 | MISSING | `HtmlPreview`, `WatchHtml`, `html_preview`: empty in apps/zgx/src and screens | engine? | A |
| Inline browser: live html_render card in the transcript | crates/ui/src/browser/inline.rs:1 | MISSING | `html_render`, `inline` page in ds/transcript.luau, screens/chat: empty; transcript region shares it | engine? | A |
| Inline card: armed input, snapshot under chrome, links leave for the browser, crash and unreachable signals | crates/ui/src/browser/inline.rs:40 | MISSING | As above | engine? | A |

### Project Actions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Action list per project, cached on switch | crates/ui/src/project_actions.rs:96 | HAVE | apps/zgx/ui/screens/panel/home.luau:313 `actions`, home.luau:88 `panel_home_actions`, through home_api.luau:31 to apps/zgx/src/session_home.rs | - | - |
| Live update when zeron.json or the tool changes actions | crates/ui/src/shell/actions_ui.rs:155 | MISSING | home.luau:349 "Loaded once for a project"; `WatchProjectActions` empty in apps/zgx/src | core? | - |
| Loading, unavailable with Retry | crates/ui/src/project_actions.rs:201 | HAVE | home.luau:716 `actions_loading`, home.luau:733 `panel-home-actions-retry` | - | - |
| Hidden on an engine without the call | crates/ui/src/project_actions.rs:262 | HAVE | home.luau:710 `s.state == "unsupported"`, from home_api.luau:14 refusing as `unsupported` | - | - |
| Run: one click runs in a terminal tab of its own | crates/ui/src/shell/actions_ui.rs:467 | HAVE | home.luau:435 `props.open_action`, terminal.luau:115 `home_api.run_action`; a panel tab, not the drawer | - | - |
| Run status: Running, Done, Failed | crates/ui/src/shell/summary.rs:503 | MISSING | home.luau:453 no status; see Sidecar | core? | - |
| Setup action label suffix | crates/ui/src/project_actions.rs:225 | HAVE | home.luau:511 `panel.home.setup_suffix` | - | - |
| Action icon set: Play, Test, Lint, Configure, Build, Debug | crates/ui/src/project_actions.rs:245 | HAVE | home.luau:90 `ACTION_ICONS` | - | - |
| Hover gear "Edit action" | crates/ui/src/shell/summary.rs:527 | HAVE | home.luau:520 `panel-home-edit-action` | - | - |
| Import row from zeron.json | crates/ui/src/shell/summary.rs:534 | HAVE | home.luau:545 `import_row` with `panel.home.import` badge | - | - |
| Project file issue line | crates/ui/src/shell/summary.rs:546 | HAVE | home.luau:761 `s.snapshot.issue` | - | - |
| Add action | crates/ui/src/shell/summary.rs:555 | HAVE | home.luau:767 `panel-home-add-action` | - | - |
| Editor dialog: Edit or Add title, Name, Command, Icon | crates/ui/src/shell/actions_ui.rs:628 | HAVE | home.luau:649 `ds.Dialog`, home.luau:662 name, home.luau:663 command, home.luau:668 icons | - | - |
| Editor: "Run automatically on worktree creation" | crates/ui/src/shell/actions_ui.rs:724 | HAVE | home.luau:670 `ds.Checkbox { value = setup` | - | - |
| Editor validation: name required, 80 chars, command required, 16384 bytes | crates/ui/src/shell/actions_ui.rs:270 | HAVE | home.luau:389 to home.luau:397 | - | - |
| Delete with confirm "Delete action?" | crates/ui/src/shell/actions_ui.rs:588 | HAVE | home.luau:698 `confirm_delete`, home_api.luau:41 `delete_action` | - | - |
| Saving state | crates/ui/src/shell/actions_ui.rs:769 | HAVE | home.luau:657 `panel.home.editor.saving` | - | - |
| Worktree setup action attaches a terminal, error toasts | crates/ui/src/shell/actions_ui.rs:20 | MISSING | `WorktreeSetup`, `Setup action` in src and screens: empty | core? | - |

### Coverage notes

- Files without a visible surface of their own: crates/ui/src/files/test_support.rs (tests); crates/ui/src/files/markdown_media.rs (collects image and diagram sources for the preview rows); crates/ui/src/terminal/mod.rs (module list); crates/ui/src/files/client.rs (RPC, its errors surface in the tree and read rows); crates/ui/src/files/document.rs (buffer model); crates/ui/src/files/editor_adapter.rs (editor to highlight bridge); crates/ui/src/files/model.rs (tree state); crates/ui/src/files/mutations.rs (mutation plumbing, its error surfaces in the batch row); crates/ui/src/browser/macos.rs (WKWebView host behind every browser row); crates/ui/src/browser/automation.js (page side of the agent tool row); crates/ui/src/browser/linux/helper.c, linux/wpe.c, linux/wpe.rs (the Linux row).
- Assigned files with rows above: comment_ui.rs, comments.rs, project_actions.rs, shell/actions_ui.rs, shell/browser_control.rs, shell/file_mutations.rs, shell/files_panel.rs, shell/pane_tools.rs, shell/summary.rs, terminal/dock.rs, terminal/panel.rs, terminal/view.rs, every browser file listed, and the files module.
- zgx-only, no gpui counterpart, so no rows: new file and new folder (gpui: `new file`, `CreateWorkspace` empty in crates/ui/src/files and shell/file_mutations.rs), terminal Cmd click on OSC 8 links (gpui: `hyperlink`, `OSC 8` empty in crates/ui/src/terminal and crates/term/src; zgx dependency zgx-terminal/src/view.rs:1000 `fn open_link`), a busy terminal close question (kept as a row because closing itself is shared), address suggestions (browser_suggest.luau), browsing history and Settings History (browser_data.luau, screens/settings/browser_history.luau), per site zoom (browser.luau:811), find in page (browser.luau:1386, find_script.luau), Web Inspector (browser.luau:842), downloads (browser.luau:1222; gpui blocks them at browser/macos.rs:507), panel tab groups (panel/init.luau:65), panel home with one letter keys (home.luau:1116), ports list (home.luau:1013), file tree sticky folders and new file (file_tree.luau:2587, file_tree.luau:1671).
- Flags: `chat_lanes_enabled` false (apps/zgx/ui/screens/chat/lanes.luau:45) gates the lanes card, its title bar button and `ds/session_lanes.luau`. `view.rail` in apps/zgx/ui/screens/shell/init.luau:491 is the frame-nav region's.
- Not run: everything here is from reading. UNSURE rows name what would settle them. zgx's terminal was checked in crates/zgx-terminal/src of the dependency checkout at rev 99a50ad. Whether zgx's terminal actually draws with Ghostty on macOS was not settled: apps/zgx/Cargo.toml:41 does not list the `ghostty` feature, and the inventory says it does; if Ghostty draws there, the terminal rows answered from zgx-terminal would need re-checking against it.
- Inventory coverage: line 59 comments maps to Files comment rows. Lines 63-73 map to Right panel, Project Actions, Files, Terminal, Browser, the ports note, and the lanes card row. Line 186 maps to Inline browser and html_preview rows. Line 188 maps to the Sidecar table. Line 268 maps to Right pane on New chat. Line 270-276 map to Terminal, Browser, Agent browser, Files and Project Actions rows. Inventory line 69's zoom, find, inspector verdict is confirmed but those are zgx-only.
- Belongs to other regions, seen in passing:
  - frame-nav: crates/ui/src/shell/terminal_tabs.rs (rows here are cross references), crates/ui/src/shell/panel_layout.rs (rows here for panel behaviour), inset_shell panel fill at crates/ui/src/shell.rs:18606.
  - transcript: crates/ui/src/shell/handoff.rs (thread handoff button at crates/ui/src/shell/handoff.rs:57, not panel related); html_render card chrome.
  - composer-pills: crates/ui/src/composer_dock/panel_handoff.rs (row here); crates/ui/src/todo_panel.rs is a composer surface, not a sidecar section (`todo` empty in summary.rs).
  - palette-chrome: recent files at crates/ui/src/shell/files_panel.rs:10; content search jump in crates/ui/src/files/preview.rs:4034.
  - pr-git: Changes tool body and diff comments use comment_ui.rs from crates/ui/src/changes.
  - settings: crates/ui/src/settings/files.rs, Browser developer access at crates/ui/src/settings/computer.rs:1223, Terminal background search row at crates/ui/src/shell.rs:1568.
  - annotations: browser annotate toolbar button at crates/ui/src/browser/view.rs:679 and crates/ui/src/browser/annotate.
  - native-hosts: computer preview store used by the Sidecar Computer rows.
