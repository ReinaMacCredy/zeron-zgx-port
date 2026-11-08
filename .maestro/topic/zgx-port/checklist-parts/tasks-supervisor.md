## Tasks, Task Center, Supervisor, Inbox, Quick capture

zgx data path today: no host call reaches tasks or the Supervisor. `apps/zgx/src` calls `Mutate` only for chat, space and config ops (`src/chat.rs:1387`, `src/projects.rs:88`), and watches `WatchSessions` and `WatchChats` (`src/chat.rs:434`, `:462`), never `WatchTasks`, `WatchTaskSteps` or `WatchSupervisor`. Existing RPC for this region (`crates/rpc/src/lib.rs`): `WatchTasks` :285, `WatchTaskSteps` :286, `Mutate` :290, `EnsureSupervisor` :95, `WatchSupervisor` :96, `GetSupervisorSettings` :97, `SetSupervisorSettings` :98, `RequestSupervisorCheck` :101, `GetTodayRuns` :465, `GetSessionStats` :191. Mutate ops the gpui UI sends: createTask, updateTask, deleteTask, startTask, startTasks, assignTask, addTasksToThread, approvePlan, takeBackPlanApproval, editTaskPlan, updateTaskStep, retryTaskStep, setMissionSupervised, setTreeWatched, setWatchEverything, resolveSupervisorItems, resumeSupervisorStep. The plugin permission table (`apps/zgx/docs/plugins.md:41-57`) has no task or Supervisor read, so `plugin?` is not offered below. Landing cells name the RPC.

### Tasks page: frame, header, filters

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Tasks route and history entry | crates/ui/src/shell.rs:4277 | MISSING | apps/zgx/ui/screens/shell/route.luau:55 `ROUTES` has home, session, settings, plugin only. Searched "NavEntry", "TasksPage", "WatchTasks": none | core? (WatchTasks, WatchTaskSteps) | C |
| Page title "Tasks" | crates/ui/src/tasks.rs:920 | MISSING | Searched "TasksPage", "tasks-page", "Nothing to do": none | core? | C |
| Subtitle "N to do" or "Nothing to do" | crates/ui/src/tasks.rs:897 | MISSING | Searched "Nothing to do": none | core? | C |
| List or Kanban switch in the title bar | crates/ui/src/shell/task_actions.rs:1400 | MISSING | Searched "Kanban", "kanban", "tasks-view", "tasks_view": none | core? | C |
| List to Kanban morph (FLIP, column rise, header fade) | crates/ui/src/tasks/morph.rs:10 | MISSING | Searched "column_rise", "Kanban": none. The only `morph` is ds/lightbox.luau, a picture opening | core? | C |
| Filter chips All, Plans, Trees with counts | crates/ui/src/tasks.rs:1938 | MISSING | Searched "tasks-filter", "Plans", "Trees": no task filter | core? | C |
| Filter empty line "Nothing matches this filter." | crates/ui/src/tasks.rs:2127 | MISSING | Searched "Nothing matches this filter": none | core? | C |
| Escape ladder (drag, picker, menu, card, picks) | crates/ui/src/tasks.rs:3045 | MISSING | No Tasks page to hold it; searched "cancel_drag", "clear_picks": none | core? | C |

### Tasks page: list rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Row checkbox "Mark as done" or "Mark as not done" | crates/ui/src/tasks.rs:956 | MISSING | Searched "Mark as done", "Mark as not done": none | core? (Mutate updateTask) | C |
| Checkbox as plan progress ring | crates/ui/src/tasks.rs:934 | MISSING | Searched "task-ring", "PlanProgress": none | core? (WatchTaskSteps) | C |
| Done title struck through | crates/ui/src/tasks.rs:1192 | MISSING | No task rows; searched "task-row": none | core? | C |
| "New" tag on a captured task | crates/ui/src/tasks.rs:2683 | MISSING | Searched "quick_captured", "is_new": none | core? | C |
| Row meta: project name | crates/ui/src/tasks.rs:1054 | MISSING | No task rows; searched "task-row": none | core? | C |
| Row meta: due label (due today, tomorrow, yesterday, date) | crates/ui/src/tasks/logic.rs:88 | MISSING | Searched "due today", "due tomorrow", "due_on": none | core? | C |
| Overdue due label in red | crates/ui/src/tasks.rs:1063 | MISSING | Searched "overdue", "Overdue": none | core? | C |
| Row meta: Plan kind badge | crates/ui/src/tasks/tree.rs:533 | MISSING | Searched "kind_badge", "kind-badge": none | core? | C |
| Row meta: agent brand marks, up to 3 | crates/ui/src/tasks.rs:985 | MISSING | No task rows; searched "task-row", "plan_led_by": none | core? | C |
| NeedsYou labels on a plan row (Not sent, Lead asks you, Lead stopped on an error, Step N asks you, Step N failed, Plan ready, Ready to review) | crates/proto/src/entities.rs:1205 via crates/ui/src/tasks.rs:1038 | MISSING | Searched "Lead asks you", "asks you", "Ready to review", "NeedsYou": none. ui/ds/locale_en.luau:36 `ds.status.plan` says Plan ready as a session status, not a task reason | core? (WatchTasks, WatchSupervisor) | C |
| Plan label Planning | crates/proto/src/mission.rs:71 via crates/ui/src/tasks.rs:1038 | MISSING | Searched "PlanPhase", "plan_pending": none | core? | C |
| "N/M steps" | crates/ui/src/tasks.rs:1045 | MISSING | Searched "/{total} steps", "plan_progress": none | core? | C |
| "N running" and "N need you" step counts | crates/ui/src/tasks.rs:1010 | MISSING | Searched "need you", "step_counts": none | core? | C |
| Linked thread line: brand, title, status word (Working, Asked you a question, Failed, Ready for you) | crates/ui/src/tasks.rs:1074 | MISSING | Searched "Asked you a question", "Ready for you", "linked_label": none | core? | C |
| "Not sent" on a row | crates/ui/src/tasks.rs:1028 | MISSING | Searched "Not sent", "send_error": none | core? | C |
| "Chat deleted" on a row | crates/ui/src/tasks.rs:1111 | MISSING | Searched "Chat deleted": none | core? | C |
| "Blocked by" (open) or "Depends on" (all done), each dep title, done deps ticked and struck | crates/ui/src/tasks.rs:1119 | MISSING | Searched "Blocked by", "Depends on", "depends_on", "dependsOn", "blocked_by": none | core? (WatchTasks) | C |
| Row image thumbnails | crates/ui/src/tasks.rs:1678 | MISSING | Searched "task-thumb", "ROW_THUMB": none | core? | C |
| Click a row: card if unlinked, Task Center if linked | crates/ui/src/tasks.rs:425 | MISSING | Searched "OpenCenter", "task_center": none | core? | C |
| Row hover gutter: Select check | crates/ui/src/tasks.rs:1361 | MISSING | Searched "task-pick", "toggle_pick": none | core? | C |
| Cmd-click picks, Shift-click picks a range | crates/ui/src/tasks.rs:790 | MISSING | Searched "pick_range", "task-pick": none | core? | C |
| Row hover gutter: grip "Drag to reorder" | crates/ui/src/tasks.rs:1394 | MISSING | Searched "Drag to reorder", "task-grip": none | core? | C |
| Drag reorder with order keys | crates/ui/src/tasks.rs:576 and crates/ui/src/tasks/logic.rs:8 | MISSING | Searched "reorder_keys", "order_key", "ListDrag": none | core? (Mutate updateTask) | C |
| Lifted row shadow and sibling shift animation | crates/ui/src/tasks/drag.rs:183 | MISSING | Searched "ListDrag", "LiftedRowGhost": none | core? | C |
| Multi-drag count badge | crates/ui/src/tasks.rs:1312 | MISSING | Searched "task-drag-count": none | core? | C |
| Drag edge autoscroll | crates/ui/src/tasks/drag.rs:170 | MISSING | Searched "edge_speed": none | core? | C |
| Escape cancels a drag | crates/ui/src/tasks.rs:590 | MISSING | Searched "cancel_drag": none | core? | C |
| Row right-click menu: Edit | crates/ui/src/tasks.rs:490 | MISSING | Searched "task-row-menu": none | core? | C |

### Tasks page: selection bar and gather

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Floating selection bar, rise animation, "N selected" | crates/ui/src/tasks.rs:1432 | MISSING | Searched "tasks-selection-bar": none. (Hits for the word selected are editor_menu and themes.) | core? | C |
| "Start in one thread" | crates/ui/src/tasks.rs:1497 | MISSING | Searched "Start in one thread", "startTasks": none | core? (Mutate startTasks) | C |
| "Add to thread…" | crates/ui/src/tasks.rs:1504 | MISSING | Searched "Add to thread", "addTasksToThread": none | core? (Mutate addTasksToThread) | C |
| "Clear" picks | crates/ui/src/tasks.rs:1513 | MISSING | Searched "tasks-gather-clear": none | core? | C |
| Thread picker popover: heading, brand, title, status word | crates/ui/src/tasks.rs:1556 | MISSING | Searched "tasks-thread-picker": none | core? | C |
| Thread picker empty "No threads on this device yet" | crates/ui/src/tasks.rs:1644 | MISSING | Searched "No threads on this device yet": none | core? | C |
| Thread picker footnote "A running thread gets them when its turn ends" | crates/ui/src/tasks.rs:1657 | MISSING | Searched "A running thread gets them": none | core? | C |

### Tasks page: add row

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Add row, dashed circle, placeholder "Add a task, or press Tab to add notes and start it" | crates/ui/src/tasks.rs:1762 | MISSING | Searched "Add a task", "createTask": none | core? (Mutate createTask) | C |
| Enter saves, title clipped to the max chars | crates/ui/src/tasks/logic.rs:57 | MISSING | Searched "quick_add_title", "TASK_TITLE_MAX": none | core? | C |
| Tab saves and opens the card on notes | crates/ui/src/tasks.rs:1783 | MISSING | No add row; searched "CardFocus": none | core? | C |
| Esc clears the add row | crates/ui/src/tasks.rs:1791 | MISSING | No add row; searched "tasks-add-row": none | core? | C |
| @ $ / menus on the add row (TaskCompletions) | crates/ui/src/tasks.rs:1809 | MISSING | Not on any task input. Reusable: apps/zgx/ui/ds/composer_mentions.luau:17 `mentions.use`, wired only in screens/chat/composer.luau:35 | core? | C |
| Add image button with tooltip | crates/ui/src/tasks.rs:1816 | MISSING | Searched "tasks-add-image": none | core? | C |
| Drop image files on the add row, accent border | crates/ui/src/tasks.rs:1777 | MISSING | Drop zone exists for chat only (ui/screens/chat/home.luau:45); no task row | core? | C |
| Paste images into the add row | crates/ui/src/tasks.rs:271 | MISSING | Searched "tasks-add": none | core? | C |
| Add tray: thumbs with hover remove | crates/ui/src/tasks.rs:1703 | MISSING | Searched "tasks-add-tray": none | core? | C |
| Error toasts: not an image, Couldn't add, Engine not connected | crates/ui/src/tasks/images.rs:42 | MISSING | Searched "is not an image", "Couldn't add": none | core? | C |

### Tasks page: Trees rows and Done group

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Tree row: status glyph, Tree kind badge, title, agents line, warning tint on asks | crates/ui/src/tasks.rs:1867 | MISSING | apps/zgx/ui/screens/shell/split.luau:284 `tree_index` is split panes, not this. Searched "task-tree-row", "agents_line", "IndexRow": none | core? (WatchChats, WatchSessions; zeron_doc::tree has the rollup) | C |
| Tree rows: running plus done today | crates/ui/src/tasks/index.rs:8 | MISSING | Searched "done_today": none. `tree_index` is split panes (split.luau:284) | core? | C |
| Done toggle, chevron, count | crates/ui/src/tasks.rs:1839 | MISSING | Searched "tasks-done-toggle": none | core? | C |
| Done group rows | crates/ui/src/tasks.rs:1986 | MISSING | Searched "done_group": none | core? | C |
| Status glyph set: spinner, entering motion | crates/ui/src/tasks/tree.rs:568 | MISSING | Searched "tree_glyph": none. zgx has generic ds spinners, not this glyph set | core? | C |

### Tasks page: board (Kanban)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Four columns To do, Working, Needs you, Done | crates/ui/src/tasks.rs:2322 | MISSING | Searched "Kanban", "column_title", "To do", "tasks-column": none | core? | C |
| Column head: tone dot, title, count | crates/ui/src/tasks.rs:2298 | MISSING | Searched "column_head": none | core? | C |
| Board card: title clamped to 3 lines, "New" tag, thumbs | crates/ui/src/tasks.rs:2187 | MISSING | Searched "task-kanban": none | core? | C |
| Board card: step bar by step status | crates/ui/src/tasks.rs:2273 | MISSING | Searched "task-step-bar": none | core? | C |
| Board card footer: brand, project or "No project", live elapsed | crates/ui/src/tasks.rs:2209 | MISSING | Searched "task-elapsed": none. "No project" in zgx is the chat composer's project choice (ui/ds/composer.luau), not a task | core? | C |
| Board card footer on a plan: marks, N/M, running, need you | crates/ui/src/tasks.rs:2193 | MISSING | Searched "task-kanban": none | core? | C |
| Drag card to a column, only To do and Done accept, drop tint, ghost | crates/ui/src/tasks.rs:2402 | MISSING | Searched "drop_completes", "TaskDragGhost": none | core? (Mutate updateTask) | C |
| Board card right-click Edit | crates/ui/src/tasks.rs:2178 | MISSING | Searched "task-row-menu": none | core? | C |

### Task card (slide-in)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card panel slide, frost backdrop, click out | crates/ui/src/tasks/card.rs:224 | MISSING | Searched "TaskCard", "task-card": none | core? | C |
| Close button | crates/ui/src/tasks/card.rs:2210 | MISSING | Searched "task-card-close": none | core? | C |
| More options menu: Mark as done or not done, Delete | crates/ui/src/tasks/card.rs:2112 | MISSING | Searched "task-card-menu", "Delete task", "deleteTask": none | core? (Mutate deleteTask) | C |
| Title field "Task title" | crates/ui/src/tasks/card.rs:313 | MISSING | Searched "Task title": none | core? (Mutate updateTask) | C |
| Notes field "Add a note", Shift+Enter newline | crates/ui/src/tasks/card.rs:321 | MISSING | Searched "Add a note", "task-card-notes": none | core? | C |
| @ $ / menus on title and notes | crates/ui/src/tasks/card.rs:2199 | MISSING | Not on task fields; ds/composer_mentions is chat composer only | core? | C |
| Autosave with debounce, save-failure toast and restore | crates/ui/src/tasks/card.rs:549 | MISSING | Searched "save_failed", "SAVE_DEBOUNCE": none | core? | C |
| Due select: No date, Today, Tomorrow | crates/ui/src/tasks/card.rs:1152 | MISSING | Searched "No date", "task-card-due": none. ds/select.luau could draw it | core? | C |
| Project select with "No project" | crates/ui/src/tasks/card.rs:1217 | MISSING | Searched "task-card-project": none. "No project" in zgx is the chat composer's project choice, not a task | core? | C |
| Add image chip | crates/ui/src/tasks/card.rs:1246 | MISSING | Searched "task-card": none | core? | C |
| Image strip with hover remove, "＋ Add image" tile | crates/ui/src/tasks/images.rs:326 | MISSING | Searched "Add image": none in task sense | core? | C |
| Thumb missing: gallery glyph, tooltip "could not be loaded" | crates/ui/src/tasks/images.rs:285 | MISSING | Searched "could not be loaded": none | core? | C |
| Image gallery lightbox with prev and next | crates/ui/src/tasks/images.rs:398 | MISSING | No task caller. Reusable: apps/zgx/ui/ds/lightbox.luau (chat pictures) | core? | C |
| "Hand it to" block with New chat or Thread switch | crates/ui/src/tasks/card.rs:1438 | MISSING | Searched "Hand it to", "task-card-hand-off": none | core? | C |
| Agent and model pick on the card | crates/ui/src/tasks/card.rs:1411 | MISSING | Searched "new_for_tasks": none. Chat composer's picker exists (model-picker region), not on a task | core? | C |
| "Run in" select, "{space} on {device}" options | crates/ui/src/tasks/card.rs:1265 | MISSING | Searched "Run in", "task-card-run-in": none | core? | C |
| "Folder…" button, "Run here" prompt | crates/ui/src/tasks/card.rs:1359 | MISSING | Searched "Run here", "task-card-folder": none | core? | C |
| "Runs on {device}" hint | crates/ui/src/tasks/card.rs:1463 | MISSING | Searched "Runs on": none | core? | C |
| Start button, "Starting…", ⌘↩ hint and shortcut | crates/ui/src/tasks/card.rs:1473 | MISSING | Searched "task-card-start", "startTask": none | core? (Mutate startTask) | C |
| Plan first switch and hint | crates/ui/src/tasks/card.rs:1687 | MISSING | Searched "Plan first", "plan_first": none | core? | C |
| Step agents: Lead picks or Same as lead | crates/ui/src/tasks/card.rs:1745 | MISSING | Searched "Lead picks", "Same as lead": none | core? | C |
| Plan mode: plan.md or Steps only | crates/ui/src/tasks/card.rs:1766 | MISSING | Searched "Steps only": none. `plan.md` hits are plugin test fixtures (src/plugins/tokens.rs:147) | core? | C |
| Review switch "Let me review the plan before it runs" or "Show me the plan before it runs" | crates/ui/src/tasks/card.rs:1779 | MISSING | Searched "Let me review the plan", "Show me the plan": none | core? | C |
| Plan, Reads, Steps field labels | crates/ui/src/tasks/card.rs:1838 | MISSING | Searched "task-card-plan-options": none | core? | C |
| Reads: chips, backspace removes, remove button | crates/ui/src/tasks/card.rs:1852 | MISSING | Searched "task-card-reads", "context chats": none | core? (Mutate updateTask) | C |
| Reads chip tooltip by state (Still working, Waiting on you, Its last turn failed, Context only) | crates/ui/src/tasks/card.rs:2532 | MISSING | Searched "Context only.", "Still working.": none | core? | C |
| Reads hint "Enter adds the first match. Pick up to 5." and "No chat matches" | crates/ui/src/tasks/card.rs:1916 | MISSING | Searched "Pick up to 5", "No chat matches": none | core? | C |
| Reads warning: tools leave out read_thread | crates/ui/src/tasks/card.rs:1979 | MISSING | Searched "read_thread": none | core? | C |
| Reads hint "Optional. The lead reads them before it plans." | crates/ui/src/tasks/card.rs:1990 | MISSING | Searched "The lead reads them": none | core? | C |
| Assign with @: field, matches popover, "Enter picks the first match" | crates/ui/src/tasks/card.rs:1526 | MISSING | Searched "task-card-assign", "Enter picks the first match": none | core? (Mutate assignTask) | C |
| Assigned chip with Clear | crates/ui/src/tasks/card.rs:1576 | MISSING | Searched "task-card-assign-picked": none | core? | C |
| "Send task" button and help line | crates/ui/src/tasks/card.rs:1670 | MISSING | Searched "Send task": none | core? (Mutate assignTask) | C |
| "Link only" | crates/ui/src/tasks/card.rs:1653 | MISSING | Searched "Link only": none | core? | C |
| Linked block: brand, title, status, elapsed | crates/ui/src/tasks/card.rs:2345 | MISSING | Searched "task-card-elapsed": none | core? | C |
| Warning "Not sent: {error}" with Retry | crates/ui/src/tasks/card.rs:2394 | MISSING | Searched "Not sent:", "task-card-retry-send": none | core? (Mutate assignTask) | C |
| "Unassign" and "Open thread" | crates/ui/src/tasks/card.rs:2416 | MISSING | Searched "Unassign", "task-card-unassign": none | core? | C |
| Done card: "Open chat", "Mark as not done" | crates/ui/src/tasks/card.rs:2459 | MISSING | Searched "task-card-reopen": none | core? | C |

### Task Center: page, header, views

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Task Center route, deep link by task id | crates/ui/src/shell/task_actions.rs:778 | MISSING | route.luau:55 has no such route. Searched "TaskCenter", "task_center", "task-center": none | core? (WatchTasks, WatchTaskSteps) | C |
| Slide between Tasks or Inbox and the center | crates/ui/src/shell/task_actions.rs:949 | MISSING | Searched "render_task_slide", "TaskSlide": none | core? | C |
| Slide between center and a chat | crates/ui/src/shell/task_actions.rs:876 | MISSING | Searched "task_chat_slide": none | core? | C |
| "Task page" tab button on member chats | crates/ui/src/shell/tabs.rs:2201 | MISSING | Searched "Task page", "Open in Tasks": none | core? | C |
| Add plan on the chat menu, with blocker reasons | crates/ui/src/shell.rs:16898 and crates/ui/src/tasks.rs:2563 | MISSING | Searched "Add plan", "chat-menu-plan", "cannot become a Task": none | core? (Mutate createTask, updateTask) | C |
| Failure notices: Answer failed, Could not leave plan mode | crates/ui/src/shell/task_actions.rs:264 | MISSING | Searched "Could not leave plan mode": none | core? | C |
| Doc pane (plan.md beside the center, its composer) | crates/ui/src/shell/task_actions.rs:1105 | MISSING | Searched "open_doc_pane": none | core? | C |
| "← Tasks" back crumb | crates/ui/src/tasks/center.rs:1449 | MISSING | Searched "Back to Tasks": none | core? | C |
| Gone state "This tree is gone." with "Back to Tasks" | crates/ui/src/tasks/center.rs:1421 | MISSING | Searched "This tree is gone": none | core? | C |
| Kind badge morph Tree to Plan | crates/ui/src/tasks/center.rs:527 | MISSING | Searched "kind_badge": none | core? | C |
| Mission header: title, status | crates/ui/src/tasks/center/spine.rs:1646 | MISSING | Searched "task-center-header", "task-center-status": none | core? | C |
| Header status "Needs you · plan review, N threads, N questions" | crates/ui/src/tasks/center/spine.rs:1720 | MISSING | Searched "plan review", "Needs you": none | core? (WatchSessions) | C |
| Header action Approve and run | crates/ui/src/tasks/center/spine.rs:1773 | MISSING | Searched "Approve and run", "approvePlan": none | core? (Mutate approvePlan) | C |
| Header action Answer | crates/ui/src/tasks/center/spine.rs:1790 | MISSING | Searched "task-center-pop-answer": none; zgx asks live only in chat (ui/screens/chat/asks.luau) | core? | C |
| Header action "Retry {step}" | crates/ui/src/tasks/center/spine.rs:1809 | MISSING | Searched "retryTaskStep": none | core? (Mutate retryTaskStep) | C |
| Header action Add plan | crates/ui/src/tasks/center/spine.rs:1847 | MISSING | Searched "Add plan": none | core? | C |
| Header Reopen or Mark as done | crates/ui/src/tasks/center/spine.rs:1857 | MISSING | Searched "task-center-toggle-done": none | core? | C |
| Header More menu | crates/ui/src/tasks/center/spine.rs:1881 | MISSING | Searched "task-center-more": none | core? | C |
| Header sub line: Lead, started or finished, took | crates/ui/src/tasks/center/spine.rs:1913 | MISSING | Searched "task-center-header": none | core? | C |
| Header step segments, tooltip per step, N/M, N working | crates/ui/src/tasks/center/spine.rs:1984 | MISSING | Searched "task-center-segment": none | core? | C |
| Segment popover: Open thread, Approve and run, Answer, Skip, Retry | crates/ui/src/tasks/center/spine.rs:2143 | MISSING | Searched "task-center-pop": none | core? (Mutate updateTaskStep, retryTaskStep) | C |
| Send error strip "Not sent to the lead" with Dismiss | crates/ui/src/tasks/center.rs:1488 | MISSING | Searched "Not sent to the lead": none | core? | C |
| Reads row on the page | crates/ui/src/tasks/center.rs:1515 | MISSING | Searched "task-context": none | core? | C |
| Spine, Outline, Timeline switch in the title bar | crates/ui/src/shell/task_actions.rs:1383 | MISSING | Searched "tree-view", "TREE_VIEWS", "Spine", "Timeline": none | core? | C |
| View morph between the three | crates/ui/src/tasks/center/view_morph.rs:79 | MISSING | Searched "morph_body": none | core? | C |

### Task Center: spine

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Lead card: role, agent or "Not started", "The lead is planning" | crates/ui/src/tasks/center/spine.rs:539 | MISSING | Searched "The lead is planning": none | core? | C |
| Plan ready line "the lead waits for you" with Approve and run | crates/ui/src/tasks/center/spine.rs:611 | MISSING | Searched "the lead waits for you": none | core? (Mutate approvePlan) | C |
| Held approval "Plan approved · can take back", Take back | crates/ui/src/tasks/center/spine.rs:649 | MISSING | Searched "Take back", "takeBackPlanApproval": none | core? (Mutate takeBackPlanApproval) | C |
| Overview section, Edit, empty "The lead has not written the overview yet." | crates/ui/src/tasks/center/spine.rs:692 | MISSING | Searched "written the overview": none | core? | C |
| Fold or show the steps, "Show N steps" | crates/ui/src/tasks/center/spine.rs:501 | MISSING | Searched "Fold the steps": none | core? | C |
| Spine links and dots, status color | crates/ui/src/tasks/tree.rs:408 | MISSING | Searched "task-center-plan": none | core? | C |
| Step card: "Step N", title, agent or "Not started" | crates/ui/src/tasks/center/spine.rs:872 | MISSING | Searched "plan_led_by", "render_spine_step": none | core? | C |
| Step status words Done, Skipped, Waiting on lead, Planned, Working, Failed, Needs you, Stopped, Interrupted | crates/doc/src/tree.rs:34 | MISSING | Searched "Waiting on lead": none. Derived in zeron_proto step_status | core? | C |
| Step note "This step is waiting for you." or stopped-before-finished note | crates/ui/src/tasks/center/spine.rs:1086 | MISSING | Searched "This step is waiting": none | core? | C |
| Step actions Answer, Retry, Skip, Reopen, Restore | crates/ui/src/tasks/center/spine.rs:1101 | MISSING | Searched "retryTaskStep", "updateTaskStep": none | core? (Mutate updateTaskStep) | C |
| Spec toggle "Spec" or "Add spec", empty "No spec yet." | crates/ui/src/tasks/center/spine.rs:1215 | MISSING | Searched "No spec yet", "Add spec": none | core? | C |
| Spec actions Edit, Add image, Remove, Open thread | crates/ui/src/tasks/center/spine.rs:1348 | MISSING | Searched "render_spine_step": none | core? | C |
| Step tag pills Edited, New, Removed, New order | crates/ui/src/tasks/center.rs:1601 | MISSING | Searched "New order": none | core? | C |
| Drag a planned step to reorder, ghost | crates/ui/src/tasks/center.rs:1194 | MISSING | Searched "StepDrag", "StepDragGhost": none | core? | C |
| Step context menu: Open lead thread, Show or Fold steps, Reopen or Skip, Edit spec, Open thread, Add image, Move up, Move down, Remove | crates/ui/src/tasks/center.rs:2099 | MISSING | Searched "Open lead thread", "Edit spec", "Move up": none | core? | C |
| Add step ghost "Add a step" | crates/ui/src/tasks/center/spine.rs:1524 | MISSING | Searched "Add a step": none | core? | C |
| Spec editor: "Step title", body hints, images, Ctrl+↵ save, Esc cancel, Cancel, Save | crates/ui/src/tasks/center.rs:1638 | MISSING | Searched "Step title", "Ctrl+↵ save": none | core? | C |
| Warning "This step's thread has started, so new images will not reach it." | crates/ui/src/tasks/center.rs:1707 | MISSING | Searched "new images will not reach it": none | core? | C |
| Edit bar Undo, Send to lead | crates/ui/src/tasks/center.rs:1848 | MISSING | Searched "Send to lead", "editTaskPlan": none | core? (Mutate editTaskPlan) | C |
| Live drawer: thread transcript and composer, slide in | crates/ui/src/tasks/center/spine.rs:2881 | MISSING | Searched "task-center-drawer": none. zgx chat view could be hosted; nothing does | core? | C |
| Live header: Lead or step, Open thread, "has not started · messages go to the lead" | crates/ui/src/tasks/center.rs:1909 | MISSING | Searched "messages go to the lead": none | core? | C |
| Drawer empty "The lead has not started yet." | crates/ui/src/tasks/center.rs:2029 | MISSING | Searched "has not started yet": none | core? | C |
| Marker "Outside the plan" | crates/ui/src/tasks/center/spine.rs:2977 | MISSING | Searched "Outside the plan": none | core? | C |
| Inset agents under a step, "Started N" | crates/ui/src/tasks/center/spine.rs:2992 | MISSING | Searched "task-center-inset": none | core? | C |
| Agent card: Agent or Sub-agent, Open | crates/ui/src/tasks/center/spine.rs:3119 | MISSING | Searched "render_agent_card": none | core? | C |
| Tree lead card: Lead, "No plan", Add plan, hint "A plan turns this tree into a Task in place." | crates/ui/src/tasks/center/spine.rs:3258 | MISSING | Searched "No plan", "A plan turns this tree": none | core? | C |

### Task Center: outline, timeline, watch sheet

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Outline column head "Tree", "Click a row to see it here" | crates/ui/src/tasks/center/outline.rs:403 | MISSING | Searched "Click a row to see it here": none | core? | C |
| Outline row: role Lead, Step N, Agent, Sub-agent, word, tooltip | crates/ui/src/tasks/center/outline.rs:19 | MISSING | Searched "task-center-outline": none. Outline hit is annotate_script.luau:192, CSS outlines | core? | C |
| Tree page header: status pill, "Needs you · {title}", Add plan, Reopen or Mark as done, More | crates/ui/src/tasks/center/outline.rs:127 | MISSING | Searched "render_tree_header": none | core? | C |
| Tree page sub line: Lead, No plan | crates/ui/src/tasks/center/outline.rs:225 | MISSING | Searched "No plan": none | core? | C |
| Detail pane: "Started by", SPEC box | crates/ui/src/tasks/center/outline.rs:462 | MISSING | Searched "Started by": none | core? | C |
| Detail pane Open thread, Open, empty lines (sub-agent, not started, Loading the thread) | crates/ui/src/tasks/center/outline.rs:575 | MISSING | Searched "Loading the thread", "A sub-agent of its thread": none | core? | C |
| Split layout and tree page | crates/ui/src/tasks/center/outline.rs:680 | MISSING | Searched "render_split": none | core? | C |
| Timeline bars by thread, ticks, "now" line | crates/ui/src/tasks/center/timeline.rs:219 | MISSING | Searched "task-center-timeline", "tick_seconds": none | core? | C |
| Timeline legend: Working, Needs you, Done, Planned, dotted line | crates/ui/src/tasks/center/timeline.rs:153 | MISSING | Searched "Dotted line: who started whom": none | core? | C |
| Timeline wait segment tooltip "Waiting on an answer since", "Waited" | crates/ui/src/tasks/center/timeline.rs:535 | MISSING | Searched "Waiting on an answer": none | core? | C |
| Watch button, Watched or Watch, eye glyph | crates/ui/src/tasks/center/watch_sheet.rs:88 | MISSING | Searched "task-center-watch", "setTreeWatched": none. (Watched in zgx is git service and lane_tab.) | core? (Mutate setTreeWatched) | C |
| Watch sheet "on {device}, not watched" | crates/ui/src/tasks/center/watch_sheet.rs:116 | MISSING | Searched "task-center-watch-elsewhere": none | core? | C |
| Watch sheet: Watching, Last, Next lines and description | crates/ui/src/tasks/center/watch_sheet.rs:188 | MISSING | Searched "on the next ask, failure or finish": none | core? (WatchSupervisor) | C |
| Sheet actions Open Supervisor, Stop watching, Cancel, Start watching, "Watch everything is on" | crates/ui/src/tasks/center/watch_sheet.rs:317 | MISSING | Searched "Start watching", "Stop watching", "Watch everything": none | core? | C |
| Sheet Authority: Decide for me, Change a task's goal or spend | crates/ui/src/tasks/center/watch_sheet.rs:391 | MISSING | Searched "Decide for me": none | core? (GetSupervisorSettings, SetSupervisorSettings) | C |

### Mission strip, tasks strip, strip_tree, thread_tree

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Mission strip above the composer: arc, title, reveal | crates/ui/src/shell/mission_strip.rs:17 | MISSING | Searched "mission-strip": none. `Mission` is macOS only (src/main.rs:6); `mission_` only matches permission_ | template?/core? (WatchTasks) | C |
| Strip role chip (Lead, Step N) | crates/ui/src/shell/mission_strip.rs:124 | MISSING | Searched "mission-strip-role": none | core? | C |
| "Task page" open button | crates/ui/src/shell/mission_strip.rs:63 | MISSING | Searched "Task page": none | core? | C |
| Fold or show the steps of the tree | crates/ui/src/shell/mission_strip.rs:93 | MISSING | Searched "Fold the steps": none | core? | C |
| Gathered head "N tasks in this thread", "N of M done", fold, progress bar | crates/ui/src/shell/mission_strip.rs:188 | MISSING | Searched "tasks in this thread": none. ds/composer_dock.luau:65 `tasks` tray is background shells, not this | core? | C |
| Gathered task row: tick, title opens card, "Mark done" on hover | crates/ui/src/shell/mission_strip.rs:350 | MISSING | Searched "Mark done", "tasks-strip": none | core? (Mutate updateTask) | C |
| Tree rows under the strip: lead head, label rows, status, title, brand | crates/ui/src/tasks/strip_tree.rs:426 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:45 `chat_lanes_enabled` false: a flat side-chat and sub-agent card, off by flag; no tree, no steps | core? | C |
| Tree fold "+N", "Show N under", "Fold" | crates/ui/src/tasks/strip_tree.rs:625 | MISSING | Searched "strip-tree-fold": none | core? | C |
| Tree row click opens the thread or sub-agent | crates/ui/src/shell/mission_strip.rs:504 | PARTIAL | ui/screens/chat/lanes.luau `lanes.open` opens a sub-agent tab from a spawn chip; nothing opens from a tree | core? | C |
| Tree row menu: Open thread, Brief | crates/ui/src/tasks/strip_tree.rs:354 | MISSING | Searched "strip-tree-menu": none | core? | C |
| Link lines, dots, spinner, shimmer label, live tick | crates/ui/src/tasks/tree.rs:408 and :602 | MISSING | Searched "shimmer_text", "strip-tree": none. Thread-tree data adapter crates/ui/src/tasks/thread_tree.rs (no surface of its own) | core? | C |

### Supervisor page: head and state

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Supervisor route, entry from tray, watch sheet, palette | crates/ui/src/shell/supervisor_actions.rs:30 | MISSING | Searched "WatchSupervisor", "EnsureSupervisor", "supervisor-page": none. Lowercase `supervisor` is engine connection (src/engine/mod.rs:68) | core? (WatchSupervisor) | C |
| Title "Supervisor" | crates/ui/src/supervisor.rs:2836 | MISSING | Searched "supervisor-page": none | core? | C |
| "Full authority" chip with tooltip | crates/ui/src/supervisor.rs:2853 | MISSING | Searched "Full authority": none | core? (GetSupervisorSettings) | C |
| Gear "Authority and wake log", tooltip, menu | crates/ui/src/supervisor.rs:2772 | MISSING | Searched "Authority and wake log": none | core? | C |
| Status dot by state | crates/ui/src/supervisor.rs:2356 | MISSING | Searched "supervisor-status", "supervisor-state": none | core? | C |
| State Watching with Last and Next parts | crates/ui/src/supervisor.rs:2474 | MISSING | Searched "supervisor-state": none. `Last` and `Next` are generic words, no Supervisor use | core? (WatchSupervisor) | C |
| State Working with Woke parts, "Lead check" | crates/ui/src/supervisor.rs:2492 | MISSING | Searched "Lead check": none | core? | C |
| State Stopped "by you", Held line, "Nothing held yet." | crates/ui/src/supervisor.rs:2506 | MISSING | Searched "Nothing held yet": none | core? | C |
| State Off lines ("No Supervisor thread. Tasks and trees run unwatched.", waiting, starting) | crates/ui/src/supervisor.rs:2517 | MISSING | Searched "run unwatched": none | core? | C |
| State Couldn't start, Couldn't run | crates/ui/src/supervisor.rs:2529 | MISSING | Searched "the Supervisor": none in a Supervisor sense | core? | C |
| Actions Open the conversation, Resume or Resuming…, Start the Supervisor, Try again | crates/ui/src/supervisor.rs:2672 | MISSING | Searched "Start the Supervisor", "Open the conversation": none | core? (EnsureSupervisor) | C |
| EnsureSupervisor on page open, failure when no agents | crates/ui/src/supervisor.rs:1773 | MISSING | Searched "EnsureSupervisor": none | core? (EnsureSupervisor) | C |
| Model choice for start: headless Pickers::new_for_tasks, no picker drawn on the page; the visible picker is the conversation composer's | crates/ui/src/supervisor.rs:1021 | MISSING | Searched "new_for_tasks", "EnsureSupervisor": none. Chat composer's picker exists but no Supervisor chat | core? (EnsureSupervisor) | C |
| Check on open (RequestSupervisorCheck) | crates/ui/src/supervisor.rs:1125 | MISSING | Searched "RequestSupervisorCheck": none | core? (RequestSupervisorCheck) | C |
| Authority panel rows: Message a Lead or Peer, Re-brief, Pause a step, Start a new plan, Decide for me, Change goal or spend | crates/ui/src/supervisor.rs:2963 | MISSING | Searched "Re-brief", "Message a Lead", "Start a new plan": none | core? (SetSupervisorSettings) | C |
| "Watch everything" switch | crates/ui/src/supervisor.rs:3027 | MISSING | Searched "Watch everything", "setWatchEverything": none | core? (Mutate setWatchEverything) | C |
| "Check in on its own" Off, 30 min, 60 min | crates/ui/src/supervisor.rs:3058 | MISSING | Searched "Check in on its own": none | core? (SetSupervisorSettings) | C |
| Authority read error and Loading | crates/ui/src/supervisor.rs:2947 | MISSING | Searched "Could not read the Supervisor": none | core? | C |
| Wake log "Wake log · N" rows, Dropped, No events, empty line | crates/ui/src/supervisor.rs:3809 | MISSING | Searched "Wake log", "No events", "No wakes yet": none | core? (WatchSupervisor) | C |
| Mission chips with live tree and Done lines ("Done · N of M") | crates/ui/src/supervisor.rs:3089 | MISSING | Searched "supervisor-chip": none | core? | C |
| Watch toggle for a tree | crates/ui/src/supervisor.rs:878 | MISSING | Searched "setTreeWatched": none | core? (Mutate setTreeWatched) | C |

### Supervisor page: feed

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Filter chips All, Needs you, Questions, Interventions, Resources with counts | crates/ui/src/supervisor/inbox.rs:194 and crates/ui/src/supervisor/feed.rs:36 | MISSING | Searched "Interventions", "supervisor-chips": none | core? | C |
| Groups: per task, "Supervisor and shared", folded | crates/ui/src/supervisor/inbox.rs:421 | MISSING | Searched "Supervisor and shared": none | core? | C |
| Row: unread dot, time, hover tools "Reply (Discuss)", "Open thread" | crates/ui/src/supervisor/inbox.rs:755 | MISSING | Searched "Reply (Discuss)": none | core? | C |
| Needs item: "Raised by Lead" or "Raised by Supervisor", option segments | crates/ui/src/supervisor/inbox.rs:46 and :665 | MISSING | Searched "Raised by": none | core? (Mutate resolveSupervisorItems) | C |
| Input row: Question N, Approval, "Typed answer", "Reply in conversation" | crates/ui/src/supervisor/inbox.rs:866 | MISSING | Searched "Reply in conversation", "Typed answer": none. zgx asks are chat-only (screens/chat/asks.luau) | core? | C |
| Answer hold: "Sending to X", "Sent to X", Undo | crates/ui/src/supervisor/inbox.rs:1039 | MISSING | Searched "Sending to": none | core? | C |
| Send failure "Could not send:" | crates/ui/src/supervisor/inbox.rs:1035 | MISSING | Searched "Could not send": none in this sense | core? | C |
| Sheet footer: "Send N to X", "Reply with a note" | crates/ui/src/supervisor/inbox.rs:1130 | MISSING | Searched "Reply with a note": none | core? | C |
| Discuss: quote "Needs you: …", "Options:", "Open decisions on" into the conversation composer | crates/ui/src/shell/supervisor_actions.rs:147 and crates/ui/src/supervisor/inbox.rs:54 | MISSING | Searched "Open decisions on": none | core? | C |
| Question row: states Open, Settled, Dropped | crates/ui/src/supervisor/inbox.rs:1304 and crates/ui/src/supervisor.rs:371 | MISSING | Searched "the step's turn ended unanswered": none. Settled in zgx is a chat turn word (src/chat.rs), not a question state | core? | C |
| Intervention row: kinds Message, Answer, Re-brief, Start a plan, Pause a step, Resume a step, Decision, Approve a plan, Change the goal | crates/ui/src/supervisor/inbox.rs:1363 and crates/ui/src/supervisor.rs:310 | MISSING | Searched "Pause a step", "Resume a step": none | core? | C |
| Effect chips Sent, Lead ran a turn, Plan edited, Step paused, Resource freed, "No effect yet" | crates/ui/src/supervisor.rs:332 | MISSING | Searched "Lead ran a turn", "Resource freed": none | core? | C |
| Correction failure "Could not send the correction" | crates/ui/src/supervisor/inbox.rs:1427 | MISSING | Searched "the correction": none | core? | C |
| Resume the paused step, failure line | crates/ui/src/supervisor/inbox.rs:1480 | MISSING | Searched "resumeSupervisorStep": none | core? (Mutate resumeSupervisorStep) | C |
| Approval line: "Approved by the Supervisor", Take back, failure | crates/ui/src/supervisor/inbox.rs:1525 and crates/ui/src/supervisor.rs:132 | MISSING | Searched "Approved by the Supervisor": none | core? (Mutate takeBackPlanApproval) | C |
| Resource row: Free, Held, Checking…, Clear, Contended, Not verified, "Verified by", "No longer shared" | crates/ui/src/supervisor/inbox.rs:1584 and crates/ui/src/supervisor.rs:642 | MISSING | Searched "Contended", "Declared by both": none | core? | C |
| Answered row "→ choice", Answered, Closed | crates/ui/src/supervisor/inbox.rs:1673 | MISSING | Searched "render_answered": none | core? | C |
| "Earlier · N" fold | crates/ui/src/supervisor/inbox.rs:1721 | MISSING | Searched "Earlier ·": none | core? | C |
| Calm state "Nothing needs you" and its lines | crates/ui/src/supervisor/inbox.rs:1878 and crates/ui/src/supervisor.rs:3758 | MISSING | Searched "Nothing needs you", "Nothing watched is running": none | core? | C |
| Toast or banner "Supervisor needs you", by recency | crates/ui/src/shell/supervisor_actions.rs:177 | MISSING | Searched "Supervisor needs you": none. zgx banners are the engine's (src/settings.rs:253) | core? (WatchSupervisor) | C |

### Supervisor page: conversation and brief

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Bottom toggle "Conversation", last-message preview | crates/ui/src/supervisor.rs:3303 | MISSING | Searched "supervisor-conversation": none | core? | C |
| Conversation pane, close, status, composer placeholder "Talk to the Supervisor about architecture and direction…" | crates/ui/src/supervisor.rs:3212 | MISSING | Searched "Talk to the Supervisor": none. zgx chat view could host a Supervisor chat; no route to one | core? | C |
| Brief drawer: "Brief · {step} · {who}", "Brief · Lead", close, "This task is gone." | crates/ui/src/supervisor.rs:3382 | MISSING | Searched "supervisor-brief": none | core? | C |
| Brief blocks TASK, SPEC (Overview, Step notes), MESSAGES IT GOT, Not started | crates/ui/src/supervisor.rs:3532 | MISSING | Searched "MESSAGES IT GOT": none | core? | C |

### Inbox page

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Inbox route | crates/ui/src/shell.rs:8822 | MISSING | route.luau:55 has no inbox. `Inbox` hits are struct names (src/engine/rpc.rs:57, src/plugins/mod.rs:177); lowercase is an svg (ui/ds/icon_svgs.luau:98), a doc example (ui/ds/empty_state.luau:7) and a local (plugins-builtin/git/zeron.luau:1049) | core? | C |
| Title "Inbox", History line with tray combo | crates/ui/src/inbox.rs:898 | MISSING | Searched "Live items wait", "inbox-greeting": none | core? | C |
| Banner "N things need you right now." | crates/ui/src/inbox.rs:348 | MISSING | Searched "things need you", "thing needs you": none | core? | C |
| "Open tray" button with kbd hint | crates/ui/src/inbox.rs:396 | MISSING | Searched "Open tray": none | core? | C |
| History tile "Today", rows Failed, Finished, Stopped, You answered | crates/ui/src/inbox.rs:404 | MISSING | Searched "You answered", "GetTodayRuns", "TodayRuns": none | core? (GetTodayRuns) | C |
| History empty and loading lines | crates/ui/src/inbox.rs:512 | MISSING | Searched "Nothing finished or answered yet today": none | core? | C |
| "Today's tasks" tile with count | crates/ui/src/inbox.rs:692 | MISSING | Searched "Today’s tasks": none | core? (WatchTasks) | C |
| Task row: check, title, meta In {chat}, Overdue, Today | crates/ui/src/inbox.rs:546 | MISSING | Searched "inbox-task": none | core? (Mutate updateTask) | C |
| Row click opens the task card overlay | crates/ui/src/inbox.rs:158 | MISSING | Searched "inbox-task": none | core? | C |
| Add row "Add a task for today, or press Tab to hand it to an agent", @ $ / menus | crates/ui/src/inbox.rs:650 | MISSING | Searched "Add a task for today", "inbox-add-task": none | core? (Mutate createTask) | C |
| "All tasks" link | crates/ui/src/inbox.rs:684 | MISSING | Searched "All tasks": none | core? | C |
| "Your day so far" tile | crates/ui/src/inbox.rs:730 | MISSING | Searched "Your day so far": none | core? (GetTodayRuns) | C |
| Day digest: prompts, ", now" | crates/ui/src/inbox.rs:773 | MISSING | Searched "inbox-digest": none | core? | C |
| Day empty and load-failure lines | crates/ui/src/inbox.rs:737 | MISSING | Searched "Nothing ran yet today": none | core? | C |
| Esc closes the card | crates/ui/src/inbox.rs:981 | MISSING | No page; searched "inbox-root": none | core? | C |
| Mark all read (button "Mark read" in the tray card; page has none) | crates/ui/src/shell/triage.rs:1717 | PARTIAL | apps/zgx/src/sessions.rs:261 `sessions.seen` and src/chat.rs:1013 `markChatSeen` mark one chat; no mark-all, searched "mark_all", "Mark all read": none | core? (Mutate markChatSeen) | C |

### Rail entries

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rail Inbox button | crates/ui/src/app_rail.rs:48 | MISSING | ui/screens/shell/view.luau:30 `M.rail = false`, and that rail is the sidebar's flyouts, no Inbox. Searched "rail-inbox": none | template?/core? | C |
| Rail Tasks button | crates/ui/src/app_rail.rs:56 | MISSING | Searched "open-tasks": none | template?/core? | C |
| Rail unread badge: only Tasks has one, count of unseen captures; Inbox has none (`item == RailItem::Tasks`) | crates/ui/src/shell.rs:16039 | MISSING | Searched "quick_capture_unseen": none | core? | C |
| Rail quick capture button, tooltip "Quick capture to Tasks" | crates/ui/src/shell/quick_capture.rs:331 | MISSING | Searched "Quick capture to Tasks": none | core? | C |
| Rail capture popover: "New idea…  Enter to save", "To do · {project}", Esc, @ $ / menus | crates/ui/src/shell/quick_capture.rs:468 | MISSING | Searched "New idea", "rail-quick-capture": none | core? (Mutate createTask) | C |

### Quick capture

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Global double Option, works from any app, rebindable | crates/ui/src/lib.rs:663 and crates/ui/src/appshots/macos.rs:405 | MISSING | Searched "quick_capture", "chord", "Chord", "double_tap", "flagsChanged": none. Only hotkey host is Appshots RegisterEventHotKey, src/appshots/macos.rs:255 | engine? | C |
| Conflict with Appshot chord | crates/ui/src/appshots/shortcut.rs:192 | MISSING | Searched "chords_conflict": none | engine? | C |
| Native macOS panel: no focus steal, stays on deactivate, rounded, resizes to content | crates/ui/src/quick_capture/macos.rs:45 | MISSING | Searched "NSPanel", "setHidesOnDeactivate", "nonactivating": none | engine? | C |
| Panel on the active display, focus back to the prior app | crates/ui/src/quick_capture/macos.rs:9 | MISSING | Searched "frontmost_pid": none. src/settings.rs:361 `active_displays` is a display list for settings, no panel | engine? | C |
| Input "Jot down an idea…" | crates/ui/src/quick_capture.rs:34 | MISSING | Searched "Jot down": none | core? | C |
| @ $ / menus in a floating menu window | crates/ui/src/quick_capture.rs:441 | MISSING | ds/composer_mentions.luau reusable, but not in a separate panel window | engine?/core? | C |
| # project picker in the text | crates/ui/src/quick_capture.rs:105 | MISSING | Searched "hash_query", "project_matches": none | core? | C |
| Project chip and menu | crates/ui/src/quick_capture.rs:702 and :811 | MISSING | Searched "ProjectMenu", "Project: ": none in this sense | core? | C |
| Today chip (due today) | crates/ui/src/quick_capture.rs:727 | MISSING | Searched "Due today": none | core? | C |
| Attach: chip, paste, pick | crates/ui/src/quick_capture.rs:298 and :737 | MISSING | Searched "paste with ⌘V": none | core? | C |
| Title versus notes split on save | crates/ui/src/quick_capture.rs:75 | MISSING | Searched "split_capture": none | core? (Mutate createTask) | C |
| @ task mention becomes a dependency | crates/ui/src/quick_capture.rs:116 | MISSING | Searched "mentioned_dependencies": none | core? | C |
| Hints ⏎ save, ⌘⏎ save and open, ⇧⏎ notes, Esc | crates/ui/src/quick_capture.rs:757 | MISSING | Searched "save and open": none | core? | C |
| Toast "Added to To do: {title}", Undo, Open | crates/ui/src/quick_capture.rs:923 | MISSING | Searched "Added to To do": none. ds/toast.luau could draw it | core? (Mutate deleteTask) | C |
| Toast in its own native window over other apps | crates/ui/src/quick_capture.rs:976 and crates/ui/src/shell/quick_capture.rs:182 | MISSING | Searched "ToastPanel", "toast_window": none | engine? | C |
| Captured store: "New" until Tasks opens, unseen count | crates/ui/src/quick_capture.rs:49 | MISSING | Searched "unseen_count", "quick_captured": none | core? | C |

### Coverage notes

- No user-visible surface of their own, listed in a row's gpui cell only as data: `crates/ui/src/tasks/thread_tree.rs` (TreeSource adapter), `crates/ui/src/tasks/index.rs` (tree index adapter), `crates/ui/src/tasks/logic.rs` (order keys, due labels, title clip), `crates/ui/src/supervisor/feed.rs` (feed kinds and filter logic), `crates/ui/src/tasks/morph.rs` and `crates/ui/src/tasks/center/view_morph.rs` (motion only).
- All verdicts come from reading gpui and from labels and identifiers searched in `apps/zgx/ui/screens`, `ui/ds`, `ui/account`, `src`, `plugins-builtin`; nothing was run. Generic words (Done, Open, Edit, Retry, Last, Next, Working, Clear) hit unrelated zgx code, so rows use the longer label or the debug id.
- The earlier inventory rows in this region (`zgx-inventory.md:184`, `:185`, `:187`, `:211`, `:212`) map to Quick capture, Blocked by, Tasks and Task Center, Supervisor, Inbox here, and their "no" verdict still holds. `:213` (rail) maps to Rail entries here and frame-nav. `:199` (delegate_task) is in settings and composer regions.
- "Inbox" in the brief covers three different gpui things: the page (`inbox.rs`), the Supervisor's feed (`supervisor/inbox.rs`, the code module is called inbox but the page is the Supervisor's), and the sidebar organization (see below). The Inbox page has no filter and no Mark all read in gpui: `render` at `crates/ui/src/inbox.rs:876` shows no chips, and Mark read is in the tray. The only filter chips are on the feed and the Tasks page, so there is no Inbox filter row to port.
- Could not settle without running: exact Kanban drag tint and timeline tick spacing are read from code only; verdicts do not depend on it.
- Other regions: `crates/ui/src/supervisor/rail.rs:124` Supervisor's roster rail, "Watching N trees", "Open in Tasks" (frame-nav). `crates/ui/src/shell/triage.rs:70` tray NeedsYou labels and `:1717` Mark read (composer-pills). `crates/ui/src/shell/sidebar_sections.rs:1105` sidebar Inbox organization and Settle menu, and `crates/ui/src/shell.rs:4385` `inbox:working`, `inbox:settled` (sidebar). `crates/ui/src/shell/command_palette.rs:277` "Open inbox", "Open Supervisor", "Tasks" (palette-chrome). `crates/ui/src/composer/task_completions.rs` the @ $ / engine for task inputs (composer-pills). `crates/ui/src/settings/shortcuts.rs:2083` Quick capture binding row, `crates/ui/src/settings/mission_delegation.rs` (settings). `crates/ui/src/shell/summary.rs:900` sidecar mission block (right-side). `crates/ui/src/transcript.rs` task mention marks and plan-card blocker via `crate::tasks::mention_mark`, `chat_plan_blocker` (transcript). `crates/ui/src/shell/intros.rs` Mission Control intro cards using `zeron_proto::mission::INTRO_PAGES` (newchat-pages). `crates/ui/src/lib.rs:448` opening the Supervisor from a notification (native-hosts).
