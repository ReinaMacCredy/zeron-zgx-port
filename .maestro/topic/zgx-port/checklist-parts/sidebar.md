## Sidebar

### Sidebar header row

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Search row (opens Cmd+K) | crates/ui/src/shell/spaces.rs:5793 | HAVE | apps/zgx/ui/ds/sidebar.luau:2023 `locale.s("ds.sidebar.search")`, on_click to `view.palette:set(true)` (screens/shell/sidebar.luau:1292); also wears a cmd+k hint | - | A |
| Search label names the filtered project ("Search {project}") | crates/ui/src/shell/spaces.rs:5797 | MISSING | ds/sidebar.luau:2023-2030 is a fixed word; searched `Search` plus project name in ds/sidebar and screens/shell/sidebar | template? | A |
| Filter button in the header, accent tint when filtered, tooltip "Filter by project" or "Filter: X" | crates/ui/src/shell/spaces.rs:5833 | PARTIAL | screens/shell/sidebar.luau:508 `ds.Dropdown` is a full-width row in the notice slot, off by default (line 70 `project_filter`, false; gpui true at settings.rs:2048); no icon button, no tint | template? | A |
| New project button (folder plus, tooltip New project) | crates/ui/src/shell/spaces.rs:5870 | PARTIAL | No button: `rg add_project` empty in ds/sidebar.luau. Reachable by cmd+shift+n (screens/shell/keys.luau:34), Cmd+K, filter dropdown footer | plugin? / template? | A |
| View options trigger "..." with tooltip "Sidebar view options", in the titlebar over the sidebar | crates/ui/src/shell/spaces.rs:5898, crates/ui/src/shell.rs:11767 | HAVE | ds/sidebar.luau:4436 `icon = "more-horizontal"` with `ds.sidebar.view.options` tooltip; sits in the sidebar head rather than the titlebar; menu opens beside the sidebar (4445) | - | A |

### Project filter dropdown

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Search field "Search projects..." | crates/ui/src/shell/spaces.rs:5043 | HAVE | screens/shell/sidebar.luau:511 `locale.s("shell.sidebar.project_filter.search")` passed as Dropdown `search` | - | A |
| "All projects" row | crates/ui/src/shell/spaces.rs:6016 | HAVE | screens/shell/sidebar.luau:528 `{ value = ALL, label = ...all_projects }`; choosing clears `shared.project` (497) | - | A |
| Project rows with artwork, selected plate, narrowing the list | crates/ui/src/shell/spaces.rs:6094 | HAVE | screens/shell/sidebar.luau:531 `label = p.name, hue = l.hue, src = l.src, emoji = l.emoji`; list narrowed at 443 `just and c.project ~= just` | - | A |
| One row per repository across devices (project_key fold) | crates/ui/src/shell/spaces.rs:4988, 3032 | MISSING | sidebar.luau:529 lists every `now.projects` row; `rg project_key, repositoryId, representative` empty in src/sessions.rs, account/sessions.luau, shell/sidebar.luau | core? | A |
| Offline glyph (wifi-off) on a project with no reachable device | crates/ui/src/shell/spaces.rs:6116 | MISSING | ds/dropdown.luau:27-30 Item has a warning field, but sidebar.luau:531 never passes it; searched `offline`, `wifi` in shell/sidebar.luau | template? | A |
| Right-click a filter row: Rename... and Remove... | crates/ui/src/shell/spaces.rs:6105, 12045, 12062 | PARTIAL | Not on the dropdown rows (`context_menu` empty in ds/dropdown.luau); same actions on a group header's right click (shell/sidebar.luau:1117) | template? | A |
| Pinned "New project" footer row | crates/ui/src/shell/spaces.rs:6159 | HAVE | screens/shell/sidebar.luau:515 `actions = { { label = ...new_project, icon = "plus" } }` opening add_project | - | A |
| Keyboard nav in the filter (arrows, Enter) | crates/ui/src/shell/spaces.rs:5094 | HAVE | ds/dropdown.luau:854 `e.key == "ArrowDown"`, 857 ArrowUp | - | A |
| Hiding the filter clears it | crates/ui/src/shell/spaces.rs:5227 | HAVE | screens/shell/sidebar.luau:378 `not project_filter and shared.project ~= nil` then `shared.project:set(nil)` | - | A |
| A new project takes over an active filter | crates/ui/src/shell/spaces.rs:4140 | MISSING | add_project.luau never writes `shell_sidebar_project` (read whole file) | template? | A |

### View options menu

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Menu structure: Organize, Sort, Show as hover submenus, current value on the row | crates/ui/src/shell/spaces.rs:5451 | PARTIAL | ds/sidebar.luau:4626, 4655, 4667 one flat menu with `Menu.Group` headings; no nested submenu, no value text; arrow-key nav of 5306 not compared | template? | A |
| Organize: By device, By project, None | crates/ui/src/shell/spaces.rs:5390 | HAVE | ds/sidebar.luau:4407 by_project rows plus None at 4643; zgx is a superset (both levels stack into a tree, handles reorder) | - | A |
| Organize: Inbox | crates/ui/src/shell/spaces.rs:5393, 2728 | MISSING | `\binbox\b` in ui/ds and ui/screens hits only icon names and plugin SDK; no Inbox organize in SHOW or ORGANIZE at ds/sidebar.luau:4407 | core? | C |
| Sort: Last updated, Created | crates/ui/src/shell/spaces.rs:5394, proto sidebar_view.rs:38 | HAVE | ds/sidebar.luau:4655 `sort:set(o.value)`, states updated or created (shell/sidebar.luau:59) | - | A |
| Sort: Active first toggle | crates/ui/src/shell/spaces.rs:5201, proto sidebar_view.rs:49 | MISSING | `active_first`, `activeFirst` empty as a setting; ds/sidebar.luau:1711 is a comment about group recency | template? | A |
| Show: Branch | crates/ui/src/shell/spaces.rs:5397, 6964 | HAVE | ds/sidebar.luau:1199 `details.branch:get()`; persisted shell/sidebar.luau:62 | - | A |
| Show: Pull request | crates/ui/src/shell/spaces.rs:5398, 5207 | PARTIAL | Row exists, but `details.pr` only gates ds/sidebar.luau:1343 `s.pr`, which shell/sidebar.luau:452 never sets; the plugin's badge (plugins-builtin/github/init.luau:33) ignores the toggle | template? | C |
| Show: Harness | crates/ui/src/shell/spaces.rs:5399 | HAVE | ds/sidebar.luau:1332 `leads = details.harness:get()` | - | A |
| Show: Project icon | crates/ui/src/shell/spaces.rs:5400 | HAVE | ds/sidebar.luau:1283 `ui.show(details.project_icon, ...)` | - | A |
| Show: Location | crates/ui/src/shell/spaces.rs:5401 | HAVE | ds/sidebar.luau:4420 `key = "location"`; session_row.luau:462 `detail(..., location, ...)` | - | A |
| Show: Project filter | crates/ui/src/shell/spaces.rs:5402 | HAVE | ds/sidebar.luau:4426 `key = "project_filter"`; default off vs gpui on | - | A |
| Show: Working (Inbox shelf, dimmed outside Inbox) | crates/ui/src/shell/spaces.rs:5403, 2719 | MISSING | No `working` key in SHOW (ds/sidebar.luau:4416-4432); depends on Inbox | core? | C |
| Show: Archived | crates/ui/src/shell/spaces.rs:5404, 5220 | HAVE | ds/sidebar.luau:4429 `key = "archived"`; default off (shell/sidebar.luau:68) vs gpui on (settings.rs:2049) | - | A |
| Compact switch | crates/ui/src/shell/spaces.rs:5667 | HAVE | ds/sidebar.luau:4691 `Switch { value = compact }`; default true (shell/sidebar.luau:50) vs gpui false (settings.rs:2043) | - | A |
| Create Section | crates/ui/src/shell/spaces.rs:5713 | HAVE | ds/sidebar.luau:4697 `menu_item("plus", ...create_section)` then `new_section()`; see sections for what differs | - | A |

### Grouping and ordering

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Pinned disclosure with count and chevron, a drop target | crates/ui/src/shell/spaces.rs:7955 | HAVE | ds/sidebar.luau:2599 `drop_row(zoned({ f }, for_drag), "pinned", "ds.sidebar.drop_to_pin")`; places from engine shell/sidebar.luau:160 | - | A |
| Disclosure header look: muted label, always-on count, animated chevron | crates/ui/src/shell/spaces.rs:3054, 4032 | PARTIAL | ds/session_row.luau:577 "no caret; folded, how many it holds"; count only when folded, no chevron anywhere | template? | A |
| Disclosure open and close height motion | crates/ui/src/shell/spaces.rs:3980, 3998 | HAVE | ds/session_row.luau:1001 `M.FOLD = { open = 260, close = 240 }`; list folds at ds/sidebar.luau:2197 | - | A |
| Sessions disclosure in the one-list mode | crates/ui/src/shell/spaces.rs:8030 | HAVE | ds/sidebar.luau:1886 `key == "all"` returns `ds.sidebar.sessions` | - | A |
| Project groups, header wears the project icon, rows omit it | crates/ui/src/shell/spaces.rs:7404, 7784 | HAVE | ds/sidebar.luau:1277 tile only `not groups_by(by, "project")`; header tile session_row.luau:619 `M.tile`; zgx adds a pressing-state badge when folded | - | A |
| Chats group for project-less sessions, promoted to the top | crates/ui/src/shell/spaces.rs:3040, 7221 | PARTIAL | shell/sidebar.luau:428 `loose` named `shell.sidebar.chats`, appended last (467), then recency order; never promoted | template? | A |
| Device groups, this device first | crates/ui/src/shell/spaces.rs:7216 | HAVE | ds/sidebar.luau:155 `here` "first among the devices"; by_recency keeps given order at 1712 | - | A |
| Group `+` on hover, "New chat in project" tooltip | crates/ui/src/shell/spaces.rs:7818 | HAVE | ds/sidebar.luau:1896 `new_corner` key `ds.sidebar.new_chat_in` | - | A |
| No-project group `+` "New chat on {device}" | crates/ui/src/shell/spaces.rs:7799, 7822 | UNSURE | ds/sidebar.luau:1898 uses `new_chat_in_on` only when `g.device`; whether the loose group gets it needs a Dev run hovering the Chats header | template? | A |
| Rows dimmed (0.45) on a New chat tab: project rows when no project is chosen, project-less rows otherwise | crates/ui/src/shell/spaces.rs:2786, 7366, 7609 | MISSING | `dimmed`, `dim` empty in ds/sidebar.luau and shell/sidebar.luau | template? | A |
| Group order by recency, sort inside groups | crates/ui/src/shell/spaces.rs:2798, 7197 | HAVE | ds/sidebar.luau:1711 `by_recency` (newest session first, updated or made) | - | A |
| Keyboard order equals drawn order | crates/ui/src/shell/spaces.rs:6193 | HAVE | shell/sidebar.luau:867 `M.order`, written by ds/sidebar.luau:206 "the sessions its list shows, in its order" | - | A |
| Inbox shelf with Mark chats read on hover | crates/ui/src/shell/spaces.rs:2589, 7860 | MISSING | `\binbox\b`, `mark_all`, `markAllChats` empty for the sidebar; only `markChatSeen` per chat at src/sessions.rs:263 | core? | C |
| Working shelf, the quick-collapse "Working (N)" line, ordered by started_at | crates/ui/src/shell/spaces.rs:2590, 2628 | MISSING | No shelf; `rg settle` hits in ds/sidebar.luau are animation words | core? | C |
| Settled shelf: slim rows, 10 then pages, Show N more | crates/ui/src/shell/spaces.rs:2591, 7713, 14346 | MISSING | Same search; `inbox_rank` has no zgx counterpart | core? | C |
| Inbox order (returns first, re-anchored on unsettle) | crates/ui/src/shell/spaces.rs:2605, 6596 | MISSING | Searched `unsettled`, `settle` in src/sessions.rs and account/sessions.luau: empty | core? | C |
| Step threads nested under a lead with chevron | crates/ui/src/shell.rs:13948, crates/ui/src/shell/spaces.rs:2836, 6803 | MISSING | `task_steps`, `taskSteps`, `step_thread` empty in ui/screens, ui/ds, src/sessions.rs | core? | C |
| Folded lead rollup "3 · 1 asking" with a dot | crates/ui/src/shell.rs:165, crates/ui/src/shell/spaces.rs:2908 | MISSING | Same search | core? | C |
| "N more steps" row opening the task center | crates/ui/src/shell/spaces.rs:6890 | MISSING | Same search | core? | C |
| Mission mark on a lead row: ring plus "Task · step 2 of 5" | crates/ui/src/shell/spaces.rs:2964, crates/ui/src/shell.rs:14470 | MISSING | `mission` hits only the word "permission" in zgx (rg -i), none on rows | core? | C |
| Click a mission lead opens the task center, not the chat | crates/ui/src/shell.rs:14999 | MISSING | ds/sidebar.luau:1373 on_click only `selected:set(s.id)` | core? | C |
| Split pair rows adjoined on one card | crates/ui/src/shell/spaces.rs:7225, 7648 | PARTIAL | ds/sidebar.luau:63 `in_split`, both selected at 1370; rows stay where they are, no shared card | template? | C |
| Thread links by creator: child hidden when its opener is listed | crates/ui/src/state.rs:1230, 3778 | PARTIAL | src/sessions.rs:823 `with_parents` maps createdByChatId, delegatedByChatId, sidechatSourceChatId to parentChatId; :473 hides any such row even when the parent is not listed, so an orphan disappears; forkedFrom not read | core? | A |
| Row line "by {creator}" (compact) or corner-arrow creator line (card) | crates/ui/src/shell.rs:13886, 14605 | MISSING | `created_by`, `opened_by` hit only src/sessions.rs; screens/shell/sidebar.luau:452 row has no such field | core? | A |
| Archived shelf: disclosure, 10 then 25 more, Unarchive under the pointer | crates/ui/src/shell/spaces.rs:8131, 8263 | HAVE | ds/sidebar.luau:2068 `SHELF_FIRST, SHELF_MORE = 10, 25`, 2804 shelf, 1354 unarchive | - | A |

### Custom sections

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Section header with count, "..." on hover | crates/ui/src/shell/sidebar_sections.rs:302, 330 | HAVE | ds/sidebar.luau:3110 `icon = "more-horizontal"`, `ds.sidebar.section_options` | - | A |
| Menu: Edit section (dialog: title, "Group sessions however you like", field, Save) | crates/ui/src/shell/sidebar_sections.rs:811, 846, 889 | PARTIAL | ds/sidebar.luau:3130 `ds.sidebar.rename` renames inline at 3194; no dialog, no helper line | template? | A |
| Menu: Archive all, with a toast on partial failure | crates/ui/src/shell/sidebar_sections.rs:227, 262 | PARTIAL | ds/sidebar.luau:3135 `archive_all` loops `on_archive`; no failure toast (fire and forget) | template? | A |
| Menu: Delete | crates/ui/src/shell/sidebar_sections.rs:220 | HAVE | ds/sidebar.luau:3143 `sections_edit` removes it | - | A |
| Menu keyboard nav (arrows, Enter, Escape) | crates/ui/src/shell/sidebar_sections.rs:785 | UNSURE | ds/sidebar.luau:3129 uses `Menu.Group` in a popover; key handling lives in ds/menu.luau, settle by a Dev keyboard pass | template? | A |
| New section dialog (Create section, 120 char limit, disabled when empty) | crates/ui/src/shell/sidebar_sections.rs:162, 846 | PARTIAL | ds/sidebar.luau:4106 `new_section` adds "New section" and renames inline; name capped at 120 (ds/sidebar.luau:3100 `string.sub(v, 1, 120)`) | template? | A |
| Empty section "Drop sessions here" | crates/ui/src/shell/sidebar_sections.rs:391 | HAVE | ds/sidebar.luau:2619 `drop_row(..., "ds.sidebar.drop_sessions")` | - | A |
| Reorder sections by dragging the header (lifted frosted card, siblings glide, home on outside release) | crates/ui/src/shell/sidebar_sections.rs:469, 722 | HAVE | ds/sidebar.luau:3179 on_drag, 2963 `section_drop` | - | A |
| Sections sync through the engine (Local stays on device) | crates/ui/src/shell/sidebar_sections.rs:36, 72 | HAVE | shell/sidebar.luau:194 `sessions.place(mine)`, folds 218 `sessions.collapse`; local-scope split not compared | - | A |
| Sections keep placed order | crates/ui/src/shell/spaces.rs:7207 | HAVE | ds/sidebar.luau:130 "Pinned and sections keep the order they were put in" | - | A |

### Drafts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Drafts disclosure under Pinned with count | crates/ui/src/shell/spaces.rs:6281, 6338 | MISSING | `draft` in ds/sidebar.luau is only the rename field's state (1212); shell/page.luau hits are the composer's | core? | A |
| Draft row: amber pen, target line, prompt line, amber wash | crates/ui/src/shell/spaces.rs:6382, 6467 | MISSING | Same search | core? | A |
| Discard X on hover | crates/ui/src/shell/spaces.rs:6402 | MISSING | Same search | core? | A |
| Click opens the draft, frozen snapshot while open | crates/ui/src/shell/spaces.rs:6298, 6447 | MISSING | Same search | core? | A |

### Session row content (regular card)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card layout: project line, title line, meta line (78 px), two lines inside a project group | crates/ui/src/shell.rs:14523, 14592, 14687 | PARTIAL | ds/session_row.luau:61 `M.SLOT, M.TALL = 30, 46`; title line then one detail line, project goes in the detail line, no third line | template? | A |
| Title, faded where cut | crates/ui/src/shell.rs:14158 | HAVE | ds/sidebar.luau:1273 `label(function() return cur().title end, strong, nil)`; `FadeText` session_row.luau:102 | - | A |
| Title bright and medium for Done or Asking until opened, idle recedes, working dims to 0.7 | crates/ui/src/shell.rs:14116, 14513, 14704 | PARTIAL | ds/sidebar.luau:1201 `strong` is `active(s) or selected`, session_row.luau:107 weight and colour; no 0.7 working dim | template? | A |
| Project tile beside the label | crates/ui/src/shell.rs:14533 | HAVE | ds/sidebar.luau:1283 `Tile { label = p.name, hue = hue, src = src, emoji = emoji, size = 16 }`, beside the title rather than a label line | - | A |
| Project name in the row | crates/ui/src/shell.rs:14536 | HAVE | ds/session_row.luau:452 `M.where(project, device, by)`, omitted when grouped by it | - | A |
| Status word plus icon in the corner (Working, Asking, Failed, Done) | crates/ui/src/shell.rs:190, 14427 | PARTIAL | ds/session_row.luau:172 `M.state` is the glyph alone in its hue, the word only a tooltip; ds/status.luau:30 kinds | template? | A |
| Asking count "Asking 1/2", Plan ready | crates/ui/docs/sessions-sidebar.md:10, crates/ui/src/shell.rs:14104 | PARTIAL | shell/sidebar.luau:304 `ASKED` gives approval or input glyph; no count word, `plan` kind exists in ds/status.luau:16 but src/sessions.rs:958 never yields it | template? | A |
| Elapsed timer beside Working | crates/ui/src/shell.rs:14443 | MISSING | `elapsed`, `startedAt` hit ds/status, composer_dock, working, not rows; no started field in src/sessions.rs row | core? | A |
| Background work label "2 subagents · 1 shell" and ring mark | crates/ui/src/shell.rs:14079, 14656 | MISSING | `backgroundTasks`, `ring_label` empty outside src/chat.rs; src/sessions.rs row does not carry it | core? | A |
| Send-truth states: Queued amber, Failed on undelivered, Expired side chat | crates/ui/src/shell.rs:14084-14101, 13222 | MISSING | `undelivered`, `queued` only in src/chat.rs; `status` at src/sessions.rs:947 knows working, input, failed, done | core? | A |
| Triage word on the row (needs-you reason) | crates/ui/src/shell/triage.rs:188, crates/ui/src/shell.rs:14111 | MISSING | `triage`, `needs_you`, `needsYou` empty in ui/ screens, ds, account | core? | C |
| Time ago at rest | crates/ui/src/shell.rs:14452 | HAVE | ds/session_row.luau:197 `M.standing`, 188 `M.when` | - | A |
| Harness mark stack (every harness the chat ran on) | crates/ui/src/shell.rs:14680 | PARTIAL | ds/session_row.luau:125 `M.mark` draws one (`cur().agent`), current harness only | core? | A |
| Computer use presence glyph replaces the harness mark | crates/ui/src/shell.rs:14549, 14677 | MISSING | `presence_glyph`, `chat_glyph`, `computer_presence` empty in zgx scope | engine? | B |
| Unsent text: amber pen and amber row wash | crates/ui/src/shell.rs:14131, 14144, 14507 | MISSING | Nothing per row: `unsent` hits are ui/screens/chat lanes and composer; shell/sidebar.luau:452 has no draft field | core? | A |
| Split side glyph (pane with filled half) | crates/ui/src/shell.rs:14493, 13552 | MISSING | ds/sidebar.luau:1370 only marks selected; searched `side` glyph in ds/sidebar | template? | C |
| Secondary wash on the other split member or folded lead | crates/ui/src/shell.rs:14132, 14142 | PARTIAL | ds/sidebar.luau:1371 `in_split` shows full selected, no softer wash; folded-lead half does not apply | template? | C |
| Branch name with branch glyph | crates/ui/src/shell.rs:14576 | HAVE | ds/session_row.luau:491 `Icon { name = "git-branch", size = 11 }`, ds/sidebar.luau:1196 second line | - | A |
| Worktree icon before the branch | crates/ui/src/shell.rs:14550 | MISSING | `work_tree` hits ds/composer, chat/where, not rows; src/sessions.rs row carries none | core? | A |
| Diff counts +N -N on the meta line | crates/ui/src/shell.rs:14556 | MISSING | `additions` only in github plugin and src/chat.rs; no row field | core? | A |
| Work tree badge: ahead, arrow plus commits, tooltip "N commits not in {base}" | crates/ui/src/work_tree_badge.rs:9, 49 | MISSING | `rg -i workTree` (and work_tree) no hit in ds/sidebar, ds/session_row, src/sessions.rs, shell/sidebar | core? | A |
| Work tree badge: merged check, tooltip "In {base}" | crates/ui/src/work_tree_badge.rs:15, 54 | MISSING | Same search | core? | A |
| Work tree badge: dirty dot, tooltip "In {base}, N uncommitted files" | crates/ui/src/work_tree_badge.rs:11, 84 | MISSING | Same search | core? | A |
| PR badge on the row, click opens it | crates/ui/src/shell.rs:14630 | HAVE | Plugin: plugins-builtin/github/init.luau:33 `at = ".session-title"`, watches via `gh`; opens a `github-pr` panel tab, not the PR page | - | C |
| Subagent count on the row | crates/ui/src/shell.rs:14659, 13282 | HAVE | ds/session_row.luau:316 `M.subagents`, ds/sidebar.luau:1344, data shell/sidebar.luau:463; running-dot pill in both densities (gpui regular uses a bot glyph) | - | A |
| Remote session glyph (monitor, or cloud in compact) | crates/ui/src/shell.rs:14670, 13175 | PARTIAL | Device name in the detail line, session_row.luau:452; no glyph on the row (ds/session_card.luau:92 has one in the card) | template? | A |
| Selected row: white card with shadow in light | crates/ui/src/shell.rs:14138, 14385 | UNSURE | ds/session_row.luau:727 `Surface { depth = "flat", selected }`; settle by a light-mode Dev screenshot | template? | A |
| Row hover wash fades over 150 ms | crates/ui/src/shell.rs:13585 | UNSURE | ds/surface.luau owns it; settle by Dev capture of a hover | template? | A |

### Session row content (compact)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| One-line row, 29 px | crates/ui/src/shell.rs:2314, 13609 | HAVE | ds/session_row.luau:61 `M.SLOT = 30`, `M.line` at 80 | - | A |
| Status glyph leads the row, time trails | crates/ui/src/shell.rs:13292, 13801 | PARTIAL | ds/session_row.luau:239 `M.Corner` holds state or time in one corner slot; harness mark leads | template? | A |
| Fixed trailing slot swaps time, archive, jump legend | crates/ui/src/shell.rs:13765 | HAVE | ds/session_row.luau:245 overlay shares one box wide as the wider | - | A |
| PR badge and work tree badge before the slot | crates/ui/src/shell.rs:13782 | PARTIAL | PR via plugin `.session-title` only; no work tree badge | core? | A |
| Project filter or folder name hidden under show_label off | crates/ui/src/shell.rs:13660 | HAVE | ds/session_row.luau:462 `detail(..., location, ...)`, ds/sidebar.luau:1192 second line off when compact | - | A |

### Hover actions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Archive on hover with shortcut tooltip | crates/ui/src/shell.rs:14216 | HAVE | ds/sidebar.luau:1359 `corner("ds.sidebar.archive", "archive-minimalistic", ...)` | - | A |
| Unarchive on hover (archived shelf) | crates/ui/src/shell.rs:14220 | HAVE | ds/sidebar.luau:1354 `corner("ds.sidebar.unarchive", "inbox", ...)` | - | A |
| Pin or Unpin on hover, "Pin chat" tooltip | crates/ui/src/shell.rs:14245 | MISSING | `corner(` in ds/sidebar.luau has only archive, unarchive, new_chat; pin via menu or cmd+shift+p | template? | A |
| Settle or Un-settle on hover | crates/ui/src/shell.rs:14268, 14308 | MISSING | `setChatSettled`, `settle` empty as a chat action | core? | C |
| Lead chevron shows on hover or when folded | crates/ui/src/shell.rs:13983 | MISSING | Depends on step threads, same search | core? | C |
| Archive pill follows a still pointer down the list | crates/ui/src/shell/spaces.rs:2222, crates/ui/src/shell.rs:14230 | UNSURE | ds/sidebar.luau:1161 per-row hovered; settle by archiving under a still pointer in Dev | template? | A |

### Hover card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card beside the row, frosted, no press | crates/ui/src/shell.rs:14726, 14892 | HAVE | screens/shell/init.luau:561 `ds.SessionCard`, ds/session_card.luau:59 `Glass.Panel` menu kind | - | A |
| Timing: opens after 150 ms, instant within 400 ms of the last close | crates/ui/src/shell.rs:14906 | PARTIAL | ds/sidebar.luau:1095 `DWELL, WARM = 550, 400`; warm matches, dwell is 550 ms | template? | A |
| Title line | crates/ui/src/shell.rs:14864 | HAVE | ds/session_card.luau:67 `read(props.title)`, up to three lines vs gpui truncated one | - | A |
| Project line with its icon | crates/ui/src/shell.rs:14795 | PARTIAL | ds/session_card.luau:96 `line("folder", ...)`, generic folder, not the project's tile | template? | A |
| Device line | crates/ui/src/shell.rs:14798 | HAVE | ds/session_card.luau:91 laptop or remote-server glyph plus name | - | A |
| Branch line | crates/ui/src/shell.rs:14805 | HAVE | ds/session_card.luau:101 `line("git-branch", ...)` | - | A |
| Harness and model line "Claude · Opus" | crates/ui/src/shell.rs:14812 | MISSING | ds/session_card.luau Props has no model; searched `model` there | core? | A |
| "Opened by {parent}" line | crates/ui/src/shell.rs:14820 | MISSING | Same file, no such prop | core? | A |
| "N subagents running" line | crates/ui/src/shell.rs:14827 | MISSING | Same file; data exists on the row (shell/sidebar.luau:463) | template? | A |
| "Error occurred" line | crates/ui/src/shell.rs:14838 | MISSING | Same file; status `failed` exists | template? | A |
| PR footer "#N title" | crates/ui/src/shell.rs:14872 | HAVE | Plugin: plugins-builtin/github/init.luau:67 `at = ".session-card-end"`, `CardRow(pr)` | - | C |
| Time ago line (zgx only) | - | HAVE | ds/session_card.luau:81; no gpui counterpart in the card | - | - |

### Right-click session menu, item by item

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rename | crates/ui/src/shell.rs:16864 | HAVE | shell/sidebar.luau:1038 `common.rename` to `M.rename(id)` | - | A |
| Add plan (when allowed) | crates/ui/src/shell.rs:16879 | MISSING | shell/sidebar.luau:1036 entries have none; `mission`, plan task search empty | core? | C |
| Pin or Unpin | crates/ui/src/shell.rs:16906 | HAVE | shell/sidebar.luau:1047 pin or unpin with `cmd+shift+p`; left out for a side chat as gpui does (1044) | - | A |
| Settle or Unsettle (Inbox) | crates/ui/src/shell.rs:16925 | MISSING | Not in entries; no `setChatSettled` call | core? | C |
| Expand or Collapse step threads | crates/ui/src/shell.rs:16949 | MISSING | Not in entries; step threads absent | core? | C |
| Archive | crates/ui/src/shell.rs:16913 | HAVE | shell/sidebar.luau:1063; zgx disables it while working (1065), gpui does not | - | A |
| Copy submenu, opens on hover | crates/ui/src/shell.rs:8328 | HAVE | shell/sidebar.luau:1057 `submenu = copies` | - | A |
| Copy: Path | crates/ui/src/shell.rs:8456 | HAVE | shell/sidebar.luau:991; disabled with a reason when no cwd, gpui hides it | - | A |
| Copy: Zeron conversation link, toast | crates/ui/src/shell.rs:8461, 8505 | HAVE | shell/sidebar.luau:1000 `sessions.link(id)`, `copy` toast at 938, failure toast 1006 | - | A |
| Copy: harness conversation link (Codex) | crates/ui/src/shell.rs:8466, links.rs:49 | HAVE | shell/sidebar.luau:1010 `c.harness == "codex"`, `codex://threads/` | - | A |
| Copy: Harness session ID | crates/ui/src/shell.rs:8473 | HAVE | shell/sidebar.luau:1021 | - | A |
| Delete... with "Delete session?" dialog | crates/ui/src/shell.rs:16982, 17083 | HAVE | shell/sidebar.luau:1071, dialog 1206 `delete_title` | - | A |
| Delete copy for a Cloud chat ("and its Cloud machine") | crates/ui/src/shell.rs:17072 | MISSING | shell/sidebar.luau:1204 one message `will_delete`; searched `Cloud machine` | template? | A |
| Move to > sections, New section (zgx only) | - | HAVE | shell/sidebar.luau:1059; gpui moves by drag only | - | - |

### Rename inline

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Double-click a row edits the title in place | crates/ui/src/shell.rs:14997, 13726 | HAVE | ds/sidebar.luau:1310 `e.clicks == 2`, field 1225, Enter keeps, Esc cancels, blur keeps (1240-1251) | - | A |
| Rename reveals what hides the row (opens disclosure, section, pages Archived, opens the sidebar) | crates/ui/src/shell/spaces.rs:6697 | PARTIAL | shell/sidebar.luau:1347 in the row when in `M.order`, else a dialog at 1240; nothing is opened | template? | A |
| "Clear the project filter to rename this session" notice | crates/ui/src/shell/spaces.rs:6717, 6756 | PARTIAL | Dialog fallback handles it silently; no notice | template? | A |

### Drag and drop

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Drag a row to Pinned, to a section, or back to its group; pins reorder | crates/ui/src/shell/spaces.rs:4237, 4573 | HAVE | ds/sidebar.luau:1427 on_drag `start_drag`, 2963 `section_drop`, shell/sidebar.luau:779 `put` | - | A |
| Gap preview, neighbours slide, source slot collapses | crates/ui/src/shell/spaces.rs:4178, 7292 | HAVE | ds/sidebar.luau:268 `DRAG_SLIDE` 150 ms, 2341 slides | - | A |
| Lifted row rides the pointer, returns home on cancel | crates/ui/src/shell/spaces.rs:4408, 4468 | HAVE | ds/sidebar.luau:1438 `drag_preview` glass card, 2546 slides from where it was let go | - | A |
| Edge autoscroll while dragging (48 px band, 12 per 16 ms) | crates/ui/src/shell.rs:2329, crates/ui/src/shell/spaces.rs:4875 | HAVE | ds/sidebar.luau:4710 `SCROLL_BAND, SCROLL_MAX = 48, 12` | - | A |
| Drop on the page: split or chat mention | crates/ui/src/shell/split.rs:824, crates/ui/src/shell/chat_dropzone.rs:32 | HAVE | shell/split.luau:457 `payload.session`, chat/shared.luau:415 | - | A |
| "Drop here to unpin" when no regular rows remain | crates/ui/src/shell.rs:15571 | MISSING | en.json has `drop_to_pin` and `drop_sessions` only (ui/locales/en.json:460, 461) | template? | A |
| Empty space and Archived refuse a drop | crates/ui/src/shell.rs:15643 | HAVE | ds/sidebar.luau:1429 shelved `return nil`; zones by `drop_row` | - | A |

### Keyboard and jump hints

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Cmd held shows Cmd+N on the first nine rows | crates/ui/src/shell/spaces.rs:7370, 7476, crates/ui/src/shell.rs:14175 | HAVE | shell/sidebar.luau:896 `M.jump_hints`, ds/session_row.luau:268 `ui.shortcut_text(...)` | - | A |
| Cmd+1 to 9 open a row, Ctrl+Tab cycles | crates/ui/src/shell/spaces.rs:6193 | HAVE | screens/shell/keys.luau:54 `shell.session_{i}`, 49 next_session | - | A |
| Archive and Pin shortcuts | crates/ui/src/shell.rs:14223 | HAVE | screens/shell/keys.luau:35 cmd+shift+a, 36 cmd+shift+p | - | A |
| New chat and New project shortcuts | crates/ui/src/shell/spaces.rs:5870 | HAVE | screens/shell/keys.luau:33, 34 | - | A |

### Collapsed sidebar, hover peek, resize

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Toggle collapse, width eases | crates/ui/src/shell.rs:12146, 5324 | HAVE | ds/sidebar.luau:1 header "it slides away whole", title_bar.luau:169 `fit.toggle_sidebar`, keys.luau:38 cmd+b | - | A |
| Collapsed floating rail with flyouts (zgx only design) | - | PARTIAL | screens/shell/view.luau:30 `M.rail = false`, code at init.luau:491; flag off | core? | - |
| Hover peek: pointer at the left edge floats the whole sidebar over the page | crates/ui/src/shell/sidebar_peek.rs:276 | MISSING | `peek_`, `hover_peek`, `sidebar_hover` empty; collapsed zgx hides fully | core? | A |
| Peek motion: 120 ms open delay, 300 ms close delay, 120 ms slide, reverses from the painted position | crates/ui/src/shell/sidebar_peek.rs:6, 200 | MISSING | Same search | core? | A |
| Peek surface: frosted menu glass, inset 8, no shadow on glass | crates/ui/src/shell/sidebar_peek.rs:289 | MISSING | Same search | core? | A |
| Peek held by open menu, inline rename, keyboard focus, drag; closed by modals | crates/ui/src/shell/sidebar_peek.rs:95, 119 | MISSING | Same search | core? | A |
| Escape dismisses peek, no reopen until the pointer leaves the edge | crates/ui/src/shell/sidebar_peek.rs:244 | MISSING | Same search | core? | A |
| Toggle while peeking pins it in place, no reflow | crates/ui/src/shell/sidebar_peek.rs:235 | MISSING | Same search | core? | A |
| Toggle tooltip names peek state | crates/ui/src/shell.rs:21131, 21155 | MISSING | title_bar.luau:169 has no peek; same search | template? | A |
| Edge resize 242 to 400 | crates/ui/src/shell.rs:8018 | HAVE | ds/sidebar.luau:244 `MIN_W, MAX_W = 242, 400`, 4888 edge handle | - | A |
| Double-click the edge resets width | crates/ui/src/shell.rs:17355, 20896 | MISSING | ds/sidebar.luau:4888-4912 reads no click count | template? | A |
| Bounce nudge at the min and max | crates/ui/src/shell.rs:2437 | MISSING | Searched `nudge`, `bounce`, `resize_drag` in ds/sidebar.luau; `math.clamp` only, in the 4888-4912 handler | template? | A |
| Hairline highlight on the seam under the pointer | crates/ui/src/shell.rs:17289 | HAVE | ds/sidebar.luau:4875 `edge_over:get() or dragging:get()` to `$border.strong` | - | A |

### List behaviour, notices, empty and loading

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Resort glide when order changes, new rows fade in | crates/ui/src/shell.rs:15292, 15459 | HAVE | ds/sidebar.luau:3348 "moves glides from where it stood", 3396 rows arriving | - | A |
| Only rows near the viewport are built | crates/ui/src/shell/spaces.rs:6998, 7513 | HAVE | ds/sidebar.luau:4023 `return ui.list {`, heights at 3327 | - | A |
| Edge fades on the scroll list | crates/ui/src/shell.rs:15604 | HAVE | ds/sidebar.luau:649 `edge_fades` | - | A |
| Overscroll bounce on the list | crates/ui/src/shell.rs:15612 | UNSURE | ds/sidebar.luau:1523 sets `overscroll = "contain"` on a flyout only; settle by a Dev scroll past the end | template? | A |
| Connection pill | crates/ui/src/shell.rs:15188 | HAVE | screens/shell/sidebar.luau:622 `connection_line` offline, reconnecting, unsaved | - | A |
| Empty list "No sessions yet" | crates/ui/src/shell.rs:15591 | HAVE | ds/sidebar.luau:4781 `locale.t("ds.sidebar.empty")` (locale_en.luau:381) | - | A |
| Loading: no skeleton, the empty line until chats arrive | crates/ui/src/shell.rs:15585 | HAVE | ds/sidebar.luau:4778 same test on counts, no `state` check; neither has a loading row | - | A |
| Pin write notices: "Engine not connected. Sidebar was not changed." and "Waiting for the engine..." | crates/ui/src/shell/sidebar_pins.rs:81, 88 | MISSING | account/sessions.luau:175 `ui.invoke("sessions.places", places)` no reply; `rg "syncing, not connected"` no sidebar key | core? | A |
| "Couldn't save sidebar changes" and "Couldn't confirm sidebar changes" | crates/ui/src/shell/sidebar_pins.rs:187, 217 | MISSING | Same; shell/sidebar.luau:169 waits `ANSWER_MS` then takes the engine's silently | core? | A |
| Sidebar still syncing refusal, pin cap of 200 | crates/ui/src/shell/sidebar_sections.rs:115, crates/ui/src/shell/spaces.rs:982, 1062 | MISSING | `up to 200`, `still syncing` empty in ui/locales/en.json | core? | A |
| Workspace search warmed on focusing a chat (no UI, felt on first @ or file search) | crates/ui/src/shell/search_warm.rs:28 | MISSING | `WarmWorkspace`, `search_warm` empty in apps/zgx; src/projects.rs:14 warms Home only | core? | - |
| Thread search scoring: words, title, project, branch, device, PR, archived half | crates/ui/src/shell/thread_search.rs:32 | PARTIAL | ds/command_palette.luau:398-404 project 40, branch 30, device 20 same weights; no pull request field; archived at 812 | core? | A |

### Project icon

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Repository artwork from known paths, 30 s deadline | crates/ui/src/shell/project_icon.rs:6, 142 | HAVE | screens/shell/project_look.luau:5 "as the shipping app finds it", `look.artwork`, account/projects.luau:68 | - | A |
| Monogram on a hashed palette tone | crates/ui/src/shell/project_icon.rs:60, 71 | HAVE | project_look.luau:36 `M.hue(id)`, ds/tile; different palette, zgx 12 hues vs 8 | - | A |
| Monogram brightens on row hover and selection | crates/ui/src/shell/project_icon.rs:102, 108 | MISSING | Searched `group_hover`, hover state in ds/tile.luau: none passed from the row | template? | A |
| Tooltip on the row's icon: project, then device | crates/ui/src/shell/project_icon.rs:218, 269 | MISSING | `rg tooltip` empty in ds/tile.luau; ds/sidebar.luau:1283 passes none | template? | A |

### Project actions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rename project dialog | crates/ui/src/shell/spaces.rs:11969, 12086 | HAVE | shell/sidebar.luau:1124 `edit_project`, editor project_editor.luau:319 name; on group header, zgx superset | - | A |
| Remove project? dialog naming session count and device | crates/ui/src/shell/spaces.rs:12136, 12144 | HAVE | shell/sidebar.luau:1132, 1171 `remove_title`, 1160 `removing` with n and device; new chat when showing it (1184) | - | A |

### New project picker

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Palette-glass dialog at Cmd+Shift+N, hint on the header | crates/ui/src/shell/spaces.rs:10596, 11857 | HAVE | screens/shell/add_project.luau:914 `CommandPalette { open = M.shown }`, init.luau:267 | - | A |
| Also a page of Cmd+K, Back returns | crates/ui/src/shell/spaces.rs:11482 | HAVE | add_project.luau:45 `M.hosted`, 905 `M.page` | - | A |
| Open motion, fade and rise; close motion | crates/ui/src/shell/spaces.rs:10608 | PARTIAL | ds/command_palette.luau:3 "opening with a short scale and fade"; gpui uses DIALOG_IN and MENU_OUT through palette_overlay with blur riding `shown` | template? | A |
| Devices step, Search devices... | crates/ui/src/shell/spaces.rs:8313 | HAVE | add_project.luau:851 `devices()`, 897 search_devices; laptop or remote glyph, offline hint | - | A |
| A single device skips straight to Home | crates/ui/src/shell/spaces.rs:8368 | MISSING | add_project.luau:891 root is always devices | template? | A |
| Locations step: Home and drives | crates/ui/src/shell/spaces.rs:8667 | HAVE | add_project.luau:677 `locations_page`, 709 `projects.drives` | - | A |
| Folders step: listing, descend | crates/ui/src/shell/spaces.rs:9033, 9022 | HAVE | add_project.luau:369 `folder_page`, 432 dirs each a page | - | A |
| "This folder" row with path | crates/ui/src/shell/spaces.rs:10919 | HAVE | add_project.luau:410 `add-here`, `hint = at` | - | A |
| "Added" tag on a folder that is already a project | crates/ui/src/shell/spaces.rs:3618 | MISSING | `added` hits only comments in add_project.luau; existing project just opens (96) | template? | A |
| Hover row buttons: New folder inside | crates/ui/src/shell/spaces.rs:3693 | MISSING | add_project.luau:442 row has `alt` only; see New folder | core? | A |
| Hover row buttons: Pin or Unpin a folder | crates/ui/src/shell/spaces.rs:3712, 9542 | MISSING | Searched `pin` in add_project.luau; `project_folder_pins` absent | template? | A |
| Hover row buttons: Add, Open | crates/ui/src/shell/spaces.rs:3735, 3767 | PARTIAL | add_project.luau:442 `alt` Add project at cmd+enter, `verb` Open; no per-row buttons | template? | A |
| Pinned rail beside the browser | crates/ui/src/shell/spaces.rs:10370 | MISSING | No rail; `recent` at add_project.luau:887 is the palette's used-items list, a different thing | template? | A |
| Recent rail, parent folders of this device's projects | crates/ui/src/shell/spaces.rs:9568, 10385 | MISSING | Same | template? | A |
| Locations rail, current one selected, tooltip path | crates/ui/src/shell/spaces.rs:10400 | MISSING | Locations is a page (677), not a rail | template? | A |
| 720 px two-pane card on the Folders step | crates/ui/src/shell/spaces.rs:11828, 11839 | MISSING | ds/command_palette.luau one column | template? | A |
| New folder button with shortcut, inline row like a rename | crates/ui/src/shell/spaces.rs:9360, 10428, 11545 | MISSING | `create_folder`, `CreateFolder`, `mkdir`, `git_init` empty in account/projects.luau and src/*.rs | core? | A |
| New folder row animates in and out, error fades under it | crates/ui/src/shell/spaces.rs:10552, 10585 | MISSING | Same | core? | A |
| git init toggle in the new folder row | crates/ui/src/shell/spaces.rs:10438, 10453 | MISSING | Same; methods::CREATE_FOLDER takes `gitInit` | core? | A |
| Query offers "Create folder X in Y" | crates/ui/src/shell/spaces.rs:11009 | MISSING | add_project.luau:457 empty state only | core? | A |
| "Update Zeron on this device to create folders" for older hosts | crates/ui/src/shell/spaces.rs:9485 | MISSING | Same | core? | A |
| Show hidden folders toggle, Cmd+Shift+. | crates/ui/src/shell/spaces.rs:9521, 11519 | MISSING | add_project.luau:427 `string.sub(e.name, 1, 1) ~= "."` drops them unconditionally | template? | A |
| Drop a folder from Finder: overlay "Drop to add project" | crates/ui/src/shell/spaces.rs:10268, 11890, 11934 | MISSING | `on_drop`, `ExternalPaths`, `dropped` empty in add_project.luau and ds/command_palette.luau; ds/drop_overlay.luau not used here | core? | A |
| Search folders finds matches anywhere under Home, "In Home" | crates/ui/src/shell/spaces.rs:8406, 3553 | HAVE | add_project.luau:520 `in_home`, 545 section, retry 500 to 2000 at 152 | - | A |
| Index status "Indexing..." or "Searching..." | crates/ui/src/shell/spaces.rs:10702 | MISSING | add_project.luau:563 retries silently on `found.indexing`, nothing shown | template? | A |
| Home index warmed on entry, released on close | crates/ui/src/shell/spaces.rs:8450 | HAVE | add_project.luau:154 `warm`, 165 `release_home` | - | A |
| From GitHub results to clone here | crates/ui/src/shell/spaces.rs:10909 | HAVE | add_project.luau:595 `from_github`, 610 section | - | A |
| Paste a git URL: "Clone owner/repo here" | crates/ui/src/shell/spaces.rs:3495, 3794 | HAVE | add_project.luau:122 `git_url`, 661 `clone_here` | - | A |
| Clone progress on the button "Cloning X..." | crates/ui/src/shell/spaces.rs:11658 | PARTIAL | add_project.luau:583 toast `cloning`; palette not held open | template? | A |
| Cloud repositories step, Private and On device tags | crates/ui/src/shell/spaces.rs:8649, 10861, 10870 | HAVE | add_project.luau:740 `cloud_page`, 819, 822 | - | A |
| Cloud empty: "No repositories found" and hint | crates/ui/src/shell/spaces.rs:11103 | HAVE | add_project.luau:746, connect at 765 | - | A |
| Crumb trail: New project > device > location > folders | crates/ui/src/shell/spaces.rs:11152 | PARTIAL | ds/command_palette.luau:7 page chips in the field, Backspace goes back; no clickable trail | template? | A |
| Deep paths fold into a "..." menu | crates/ui/src/shell/spaces.rs:3850, 10224 | MISSING | No trail to fold | template? | A |
| Back button and left and right arrow keys | crates/ui/src/shell/spaces.rs:11569, 10092 | PARTIAL | ds/command_palette.luau:19 Tab opens, Backspace back; arrow-left and right not bound for pages | template? | A |
| Edit path (Cmd+L), pen button, click the empty trail | crates/ui/src/shell/spaces.rs:9635, 11456, 11599 | PARTIAL | add_project.luau:460 `page.path`, ds/command_palette.luau:21 cmd+l types it in the one field; no separate field, no pen button | template? | A |
| Tab completion with ghost text | crates/ui/src/shell/spaces.rs:9790, 9894 | PARTIAL | add_project.luau:499 `page.complete`, ds/command_palette.luau:1389; ghost text not shown (`ghost` at 602 is a row kind) | template? | A |
| Typing `name/` or a path ending in a separator descends | crates/ui/src/shell/spaces.rs:8925 | HAVE | add_project.luau:471 `page.typed`, 338 `jump` | - | A |
| Typed path that fails: red border and reason under the field | crates/ui/src/shell/spaces.rs:11369, 11865 | PARTIAL | add_project.luau:453 `page.empty` says it, 318 toast; words kept (63-73) | template? | A |
| Error friendly words: no folder, not a folder, no access | crates/ui/src/shell/spaces.rs:3291 | HAVE | add_project.luau:63 `says` | - | A |
| Retry button on a load error | crates/ui/src/shell/spaces.rs:11091 | MISSING | add_project.luau:453 empty title and hint only | template? | A |
| Empty states: No devices, locations, folders, matches | crates/ui/src/shell/spaces.rs:11101-11132 | HAVE | add_project.luau:457, 683, 899 | - | A |
| Loading words "Loading locations..." | crates/ui/src/shell/spaces.rs:11144 | HAVE | add_project.luau:374, 682, 745 | - | A |
| Footer key hints per step | crates/ui/src/shell/spaces.rs:11690 | PARTIAL | ds/command_palette.luau `verb` and alt labels on the footer; no New folder or Edit path hints | template? | A |
| Footer buttons: Cancel, primary with Cmd+Enter ("Add X", "Open X", "Create X") | crates/ui/src/shell/spaces.rs:11657, 11779 | PARTIAL | `verb` per row (add_project.luau:416, 437), no footer button pair | template? | A |
| Adding a known folder just opens it | crates/ui/src/shell/spaces.rs:9177 | HAVE | add_project.luau:96 loop to `route.new_chat(p.id)` | - | A |
| Optimistic row, rollback on failure, inline error | crates/ui/src/shell/spaces.rs:9215, 9246 | PARTIAL | add_project.luau:103 no optimistic row, 108 failure toast, `arriving` waits for the engine | template? | A |
| Return to composer: new chat in the project with the caret in the composer | crates/ui/src/shell/spaces.rs:4134, 4137 | UNSURE | add_project.luau:86 `route.new_chat(id)` lands it; route.luau has no `focus`, chat/composer.luau:1084 `focus = shared.focus` not traced; settle by adding a project in Dev and typing | template? | A |

### Message badges and route badge (assigned files, not sidebar surfaces)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Message pill for structured context: comments | crates/ui/src/badges.rs:37, crates/ui/src/transcript.rs:1775 | PARTIAL | src/chat.rs:150 `split_comments`, carried as attachments to ds/user_message.luau:215; zgx draws its own shape | core? | A |
| Message pill: quoted selection, terminal | crates/ui/src/badges.rs:22 | PARTIAL | src/chat.rs:151 `split_quotes` for quotes; no terminal split among the three at src/chat.rs:150-152 | core? | A |
| Message pill: pull request | crates/ui/src/badges.rs:20 | MISSING | src/chat.rs:150-152 parts comments, quotes, annotations only | core? | C |
| Pill hover card, one row per item (location, tag L or R, body) | crates/ui/src/badges.rs:73 | UNSURE | ds/user_message.luau not read to the detail; transcript region should settle it | core? | A |
| Route badge "routed", "chosen by agent", "fell back (reason)" on a child | crates/ui/src/route_badge.rs:81, 122 | MISSING | `route_badge`, `routeBadge`, `ChildRoute`, `fell back` empty in zgx scope | core? | A |
| Route popover: Role, Runs on, Scope, Route was, Quota, Ran as, Rule, reset note | crates/ui/src/route_badge.rs:259 | MISSING | Same search | core? | A |
| Route popover links: Open Routing, Usage | crates/ui/src/route_badge.rs:354 | MISSING | Same search | core? | A |

### Coverage notes

- Assigned files, all placed: badges.rs and route_badge.rs in the last table; project_icon.rs, search_warm.rs, sidebar_peek.rs, sidebar_pins.rs, sidebar_sections.rs, spaces.rs, thread_search.rs, work_tree_badge.rs in rows above. Test modules inside them have no surface.
- Prompt versus code: gpui has no New chat row in the sidebar (header is Search, Filter, New project); zgx has one at ds/sidebar.luau:2009 with a cmd+n hint, zgx only. gpui's New chat lives in the rail (region frame-nav).
- Prompt versus code: gpui has no drag of projects. `rg on_drag` finds rows and custom section headers only. zgx has none either; its drag handles at ds/sidebar.luau:4557 reorder the Organize levels, zgx only.
- Prompt versus code: gpui has no project icon editor. `setSpaceIcon`, `emoji`, `set_project_icon` empty in spaces.rs, shell.rs, project_icon.rs. screens/shell/project_editor.luau (name, Default, Emoji, Image, crop, hue) is zgx only, as is project_look.luau's picture and emoji branch.
- Prompt versus code: the route badge is not a sidebar item. Callers are crates/ui/src/transcript.rs:4892, 12839, 12878 and crates/ui/src/plan_estimate.rs:242. Same for message badges: crates/ui/src/transcript.rs:11285, crates/ui/src/composer.rs:8994, crates/ui/src/composer/staged_comments.rs:15, crates/ui/src/quotes.rs:20.
- Prompt reading: "the quick-collapse line" is taken as the Inbox and Working disclosure line from w238 (`InboxShelf::group`, spaces.rs:2587). No code uses that phrase; `rg quick.?collapse` empty.
- Other zgx-only sidebar items, no gpui counterpart: per-group "Show N more" (ds/sidebar.luau:271 `GROUP_FIRST = 5`), `keep_active` Show option, `empty_projects` fold (ds/sidebar.luau:3622), plugin status filter notice (shell/sidebar.luau:542), plugin pages under Search (ds/sidebar.luau:2031), Star on GitHub banner (shell/sidebar.luau:690), group tile badge for the most pressing state (session_row.luau:619).
- Stale inventory corrected: inventory line 387 says side chats leak as top-level rows. `with_parents` at src/sessions.rs:823, called at :298 and src/chat.rs:464, now maps the fork's fields to `parentChatId`, so they are hidden. Remaining gap is in the Thread links row.
- Inventory map: line 77 and 78 to Grouping, Custom sections, Drag and drop, compact; 80 to Project filter; 81 to Right-click menu; 212 to Inbox rows; 215 to Thread links rows; 260 to Pinned and sections; 261 to Hover peek; 29 to New project picker; 30 to Project actions and the coverage note on the editor.
- Could not fully check: nothing was run, by the brief. UNSURE rows name the Dev run that would settle each. Local-scope section storage (sidebar_sections.rs:37) versus zgx's engine-only path was not traced through src/sessions.rs. Landing for step threads assumes tasks RPC is reachable through a new host call.
- Other regions: Terminal section in the sidebar list crates/ui/src/shell/terminal_tabs.rs:441 (frame-nav). What's New card at the sidebar foot crates/ui/src/shell/whats_new.rs:509 (newchat-pages). Account identity crates/ui/src/shell.rs:3295 and rail buttons crates/ui/src/app_rail.rs (frame-nav). Tab close rows in the same chat menu crates/ui/src/shell.rs:17006 (frame-nav). Settings switch for peek crates/ui/src/settings/appearance.rs:4700 (settings). Palette copy of a session row crates/ui/src/shell.rs:13134 (palette-chrome). Project actions crates/ui/src/project_actions.rs (right-side). PR badge model crates/ui/src/change_requests.rs (pr-git). Unsettled `settle_after_days` has no Settings UI (memory, not re-verified).
