## Command palette, shortcuts, menus, dialogs, toasts, popovers, links

### Command palette: card, motion, input

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Palette opens and closes on Cmd+K (second press dismisses) | crates/ui/src/shell/command_palette.rs:506 | HAVE | apps/zgx/ui/screens/shell/init.luau:128 `view.palette:set(not view.palette:peek())`; ds/command_palette.luau `cmd and (k == "k"` closes from inside | - | - |
| Frosted glass card, 560 wide, over a dim scrim | crates/ui/src/shell/command_palette.rs:1655 | HAVE | apps/zgx/ui/ds/command_palette.luau:2077 `backdrop_blur = function()` on `material.frosted`, in `ui.modal` at :2106 | - | A |
| Fade and 2px rise on open (DIALOG_IN) | crates/ui/src/shell/command_palette.rs:1733 | HAVE | apps/zgx/ui/ds/command_palette.luau:2087 `opacity = { 0, 1 }, scale = { 0.97, 1 }, duration = OPEN.duration`; a 180 ms scale plus fade, not a 2px rise, same job | - | - |
| Sink out on close: fade with blur riding down, card occluded while leaving (MENU_OUT) | crates/ui/src/shell/command_palette.rs:585 | MISSING | ds/command_palette.luau has only an `on_mount` animation, and passes `open = props.open` straight to `ui.modal` (:2107); ds/dialog.luau does its own `shown` phase for this and the palette has none. Searched `exit`, `leaving`, `closing` | template? | - |
| Card top fixed as results change, only foot moves; same line as New project palette | crates/ui/src/shell/command_palette.rs:1719 | HAVE | apps/zgx/ui/ds/command_palette.luau:2110 `placement = { x = "center", y = "start"`, list height tweened `motion.tween(ui.computed(list_h), GROW)` | - | - |
| Search field with magnifier and placeholder "Search threads, commands and files…" | crates/ui/src/shell/command_palette.rs:513 | HAVE | apps/zgx/ui/screens/shell/palette.luau:515 `locale.s("shell.palette.search")`, ds/command_palette.luau search row | - | - |
| Cmd+K key cap at the end of the search field | crates/ui/src/shell/command_palette.rs:1554 | MISSING | rg `cmd+k` in ds/command_palette.luau: no Kbd; the only cmd+k cap is the sidebar's (ds/sidebar.luau:2028) | template? | - |
| Footer legend: arrows Navigate, return Open, Esc Close | crates/ui/src/shell/command_palette.rs:1559 | HAVE | apps/zgx/ui/ds/command_palette.luau:2051 `Kbd { keys = "enter" }`, :2060 up and down, :2063 esc; verb follows the row | - | - |
| Pointer motion moves the highlight, scrolling under a resting pointer does not | crates/ui/src/shell/command_palette.rs:997 | HAVE | apps/zgx/ui/ds/command_palette.luau:1860 comment and handler "Motion alone moves the highlight" | - | - |
| Up and down wrap; first row returns to top with header visible | crates/ui/src/shell/command_palette.rs:1007 | HAVE | apps/zgx/ui/ds/command_palette.luau:1369 `k == "ArrowUp"` then `move(-1)`, "round the ends" in header comment | - | - |
| Enter activates once while held | crates/ui/src/shell/command_palette.rs:180 | HAVE | apps/zgx/ui/ds/command_palette.luau:1385 `if not e["repeat"] then activate(hi:peek(), cmd)` | - | - |
| Escape closes the palette at once and restores previous focus | crates/ui/src/shell/command_palette.rs:566 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1428 Escape clears the query first, then steps back, then closes (modal restores focus). Two presses with text typed, where gpui takes one | template? | - |
| Click outside dismisses | crates/ui/src/shell/command_palette.rs:1548 | HAVE | apps/zgx/ui/ds/command_palette.luau:2106 `ui.modal` closes on backdrop (`dismiss_on_backdrop` default, zgx-script node.rs) | - | - |
| Results max height from viewport, edge fades only where rows hide | crates/ui/src/shell/command_palette.rs:1629 | HAVE | apps/zgx/ui/ds/command_palette.luau:1922 `fade = function()` "Each edge fades only where there is more to scroll that way" | - | - |
| Search term highlight in rows | crates/ui/src/shell/command_palette.rs:1597 | HAVE | apps/zgx/ui/ds/command_palette.luau:706 `hits_of` letters matched, marked per header comment | - | - |
| Row drag: lift a thread row out of the palette (palette hides under the drag) | crates/ui/src/shell/command_palette.rs:597 | MISSING | rg `drag` in ds/command_palette.luau and screens/shell/palette.luau: empty | core? | A |
| Row drop onto a composer as @thread mention, into a split or side chat; accepted drop closes palette | crates/ui/src/shell/command_palette.rs:606 | MISSING | same search; zgx accepts session drops from the sidebar only (screens/chat/shared.luau:350 chip) | core? | A |
| Unaccepted drop returns the palette with focus; Escape cancels the drag | crates/ui/src/shell/command_palette.rs:616 | MISSING | same search empty | core? | A |

### Command palette: tabs and scopes

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Tab chip: All | crates/ui/src/shell/command_palette.rs:198 | HAVE | apps/zgx/ui/ds/command_palette.luau:209 `{ id = "all", label = "ds.command_palette.scope.all" }`, with a count gpui lacks | - | - |
| Tab chip: Threads | crates/ui/src/shell/command_palette.rs:199 | HAVE | apps/zgx/ui/ds/command_palette.luau:210 `{ id = "sessions"`, called Sessions | - | A |
| Tab chip: Commands | crates/ui/src/shell/command_palette.rs:200 | HAVE | apps/zgx/ui/ds/command_palette.luau:211 `{ id = "commands"` | - | - |
| Tab chip: Files | crates/ui/src/shell/command_palette.rs:201 | HAVE | apps/zgx/ui/ds/command_palette.luau:212 `{ id = "files"`, used while root has `search`, palette.luau:513 `search = search_files` | - | - |
| Tab and Shift+Tab step tabs, wrapping | crates/ui/src/shell/command_palette.rs:1524 | HAVE | apps/zgx/ui/ds/command_palette.luau:1402 `set_scope(if e.shift then -1 else 1)` | - | - |
| Cmd+1 to Cmd+4 select tab, outranking session jumps | crates/ui/src/shell.rs:694 | PARTIAL | ds/command_palette.luau:1438 handles `cmd and (k == "1"`, but from source it is unreachable: :2124 "a menu's key comes before the field's", `shell.session_1` to 4 own the keys, palette sets no `capture_keys` (only ds/shortcut_recorder.luau:157), zgx-desktop application.rs:6449 `menu_action` has no modal check. Cmd+1 likely jumps sessions. Not run | core? | - |
| Key cap on each tab (Cmd+1 etc.) | crates/ui/src/shell/command_palette.rs:1496 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1566 `tooltip = ui.shortcut_text(`; a tooltip, not a cap on the chip. Shows row count and a Tab legend instead | template? | - |

### Command palette: sections and states

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Section header Recent Files (empty query, opened first then changed) | crates/ui/src/shell/command_palette.rs:810 | HAVE | apps/zgx/ui/screens/shell/palette.luau:302 `shell.palette.recent_files`, :314 opened_files then the search's answer to nothing | - | - |
| Section header Quick Actions | crates/ui/src/shell/command_palette.rs:247 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:382 `shell.palette.actions`; same job, also splits into App, Go to, Settings, Templates, Themes | template? | - |
| Section header Recent Threads (latest active, focused one aside) | crates/ui/src/shell/command_palette.rs:936 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:904 `section("Recent", 0)` from `shell_palette_recent` (what was used in the palette) plus Pinned, not chats by last activity | template? | A |
| Section header Threads with match ranking | crates/ui/src/shell/command_palette.rs:954 | HAVE | apps/zgx/ui/screens/shell/palette.luau:56 `shell.palette.sessions`, fuzzy ranking in ds/command_palette.luau header comment | - | A |
| Section headers Files and In Files | crates/ui/src/shell/command_palette.rs:251 | HAVE | apps/zgx/ui/screens/shell/palette.luau:302 and :345 `shell.palette.in_files` | - | - |
| "Searching…" or "Indexing…" status beside a section title | crates/ui/src/shell/command_palette.rs:97 | PARTIAL | ds/command_palette.luau:1522 `loading:get() or searching:get()` swaps the magnifier for a spinner; no words and nothing per section. palette.luau:358 retries while indexing | template? | - |
| Search failure text: "The session's device runs an older zeron", "device is unreachable", "Search failed" | crates/ui/src/shell/command_palette.rs:159 | MISSING | ds/command_palette.luau:757 the fail branch only `searching:set(false)`; palette.luau:325 forwards err, :363 `function() end`. rg `unreachable`, `older` in both: empty | template? | - |
| Empty: "Looking for recent files…" | crates/ui/src/shell/command_palette.rs:1463 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1105 region shows skeleton rows while loading, without these words | template? | - |
| Empty: "No recent files" with hint | crates/ui/src/shell/command_palette.rs:1465 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1943 `nothing_in_scope` plus "elsewhere" count; generic, not this message | template? | - |
| Empty: "No results" with "Try a command, chat title, project, or device." | crates/ui/src/shell/command_palette.rs:1468 | HAVE | apps/zgx/ui/ds/command_palette.luau:1953 `ds.command_palette.empty.no_matches` with `nothing_matches`, q named | - | - |
| Min two characters before workspace search; content search waits 80 ms; retries while indexing | crates/ui/src/shell/command_palette.rs:24 | HAVE | apps/zgx/ui/ds/command_palette.luau:734 `#wanted < SEARCH_MIN`, :742 `SEARCH_WAIT`; palette.luau:335 `waits = { 500, 1000, 2000 }` | - | - |

### Command palette: every action and result kind

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Command: New chat, with shortcut cap | crates/ui/src/shell/command_palette.rs:273 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:384 `shortcut = "cmd+n"`, :387 `route.new_chat()`; row works, but the cap is a literal and stays wrong after a rebind, gpui's follows the keymap (:1115). Same for New project and Archive caps | template? | A |
| Command: New terminal | crates/ui/src/shell/terminal_tabs.rs:43 | MISSING | rg `terminal` in screens/shell/palette.luau: empty; Cmd+J exists but no row | template? | C |
| Command: New Claude Code CLI | crates/ui/src/shell/terminal_tabs.rs:44 | MISSING | same search; no CLI launch row | core? | C |
| Command: New Codex CLI | crates/ui/src/shell/terminal_tabs.rs:45 | MISSING | same search | core? | C |
| Command: New project, with shortcut cap | crates/ui/src/shell/command_palette.rs:275 | HAVE | apps/zgx/ui/screens/shell/palette.luau:396 `shortcut = "cmd+shift+n"`, opens add_project page | - | - |
| Command: Open settings, with Cmd+, cap | crates/ui/src/shell/command_palette.rs:276 | HAVE | apps/zgx/ui/screens/shell/palette.luau:482 `shortcut = if id == "general" then "cmd+,"`, plus one row per settings page | - | - |
| Command: Open inbox | crates/ui/src/shell/command_palette.rs:277 | MISSING | rg `inbox` in screens/shell/palette.luau: empty; no Inbox route in zgx | core? | C |
| Command: Open Supervisor | crates/ui/src/shell/command_palette.rs:278 | MISSING | rg `supervisor` in screens/shell/palette.luau: empty | engine? | C |
| Command: Open usage | crates/ui/src/shell/command_palette.rs:279 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:471 lists every `settings.pages` entry, so Settings Usage shows as a settings row, not this command | template? | B |
| Command: Tasks | crates/ui/src/shell/command_palette.rs:280 | MISSING | rg `task` in screens/shell/palette.luau: empty | core? | C |
| Command: Archive thread, only when a focused unarchived chat exists, shortcut cap | crates/ui/src/shell/command_palette.rs:281 | HAVE | apps/zgx/ui/screens/shell/palette.luau:424 `shell.palette.archive_session`, shown for open session not working | - | A |
| Command rows' brand and tool icons | crates/ui/src/shell/command_palette.rs:285 | HAVE | apps/zgx/ui/screens/shell/palette.luau:383 `icon = "pen-new-square"` and each row's icon | - | - |
| Result: thread row with title, time ago, project at device | crates/ui/src/shell/command_palette.rs:1298 | HAVE | apps/zgx/ui/screens/shell/palette.luau:57 `session = { status = c.status, time = c.updated, agent = c.agent, project`, device :66 | - | A |
| Result: thread row branch (setting-gated) | crates/ui/src/shell/command_palette.rs:1316 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:65 `branch = c.branch`; always shown, ignores any show-branch preference gpui honors | template? | A |
| Result: thread row pull request badge | crates/ui/src/shell/command_palette.rs:1324 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:67 and :639 draws `pr:` but palette.luau `session_items` never sets it | core? | C |
| Result: thread row harness marks and live status | crates/ui/src/shell/command_palette.rs:1329 | HAVE | apps/zgx/ui/screens/shell/palette.luau:58 `status`, :60 `agent` | - | A |
| Search finds archived threads, marked | crates/ui/src/shell/command_palette.rs:958 | HAVE | apps/zgx/ui/screens/shell/palette.luau:87 `for _, c in now.archived`, `archived = archived`; adds Unarchive on Cmd+Enter | - | A |
| Search finds child threads (no sidebar row) | crates/ui/src/shell/command_palette.rs:959 | MISSING | palette.luau walks `now.chats` and `now.archived`; src/sessions.rs:421 keeps children in a separate `children` map, not read here | template? | A |
| Search matches project, branch, device | crates/ui/src/shell/command_palette.rs:974 | HAVE | ds/command_palette.luau header "title over project, branch, device" | - | A |
| Search matches PR number, title and refs | crates/ui/src/shell/command_palette.rs:965 | MISSING | session_items passes no PR data; rg `pr` in palette.luau: empty | core? | C |
| Result: file row with file-type icon, name, parent folder | crates/ui/src/shell/command_palette.rs:1202 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:304 `icon = "document"`, :305 hint folder; one generic icon, no per-type icon | template? | - |
| Result: folder row reveals in files tree | crates/ui/src/shell/command_palette.rs:1097 | MISSING | apps/zgx/ui/screens/shell/palette.luau:319 "(Files: a folder isn't something it opens.)" filters dirs out | template? | - |
| Result: content line, path:line plus mono preview with match ranges | crates/ui/src/shell/command_palette.rs:1247 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:344 label is the trimmed line, :348 hint `base_name:line`; not mono, ranges not drawn from the engine's | template? | - |
| Content row opens file at line and column | crates/ui/src/shell/command_palette.rs:1076 | HAVE | apps/zgx/ui/screens/shell/palette.luau:352 `open_at(path, { line = line, column = column })`, via src/files.rs:911 SearchWorkspaceContent | - | - |
| Result: Import action row, with "Import" trailing word | crates/ui/src/shell/command_palette.rs:311 | MISSING | rg `import`, `project_action`, `action` in screens/shell/palette.luau: only `Actions` section title | core? | - |
| Result: "Add action… · project" row | crates/ui/src/shell/command_palette.rs:315 | MISSING | same search; the editor exists at screens/panel/home.luau:649 but no palette row | template? | - |
| Result: Playbook row, Triage row with debug icon | crates/ui/src/shell/command_palette.rs:318 | MISSING | rg -i `playbook` across ui/screens, src, plugins-builtin: empty | engine? | - |

### Keyboard shortcuts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Cmd+D Hold to dictate | crates/ui/src/settings.rs:2277 | MISSING | apps/zgx/ui/ds/composer.luau:226 has `on_dictate`; rg `dictat` in ui/screens/chat/composer.luau: empty, and no key in screens/shell/keys.luau | engine? | D |
| Capture Appshot: both Command keys chord (default on Mac) | crates/ui/src/settings.rs:2280 | PARTIAL | apps/zgx/ui/screens/chat/appshots.luau:31 `ui.persist("appshots_shortcut", "ctrl+alt+space")`; global hotkey exists, chord default differs | core? | A |
| Quick Capture global key | crates/ui/src/settings.rs:2324 | MISSING | rg -i `quick.?capture` in apps/zgx/ui and src: empty | engine? | C |
| Cmd+U Random wallpaper | crates/ui/src/settings.rs:2278 | MISSING | apps/zgx/ui/screens/shell/init.luau:24 header comment says "⌘U a wallpaper at random", but no `runs` entry, not in keys.luau; rg -i `random.*wallpaper`, `cmd+u` in ui and src: empty. Earlier inventory's line 154 is that stale comment | template? | A |
| Cmd+S Save file (shell level, rebindable) | crates/ui/src/shell.rs:20258 | PARTIAL | apps/zgx/ui/ds/code_editor.luau:2458 `e.cmd and k == "s"`; only while the editor has the keys, not in keys.luau so not rebindable | template? | - |
| Cmd+Shift+R Reload browser page | crates/ui/src/browser/mod.rs:67 | HAVE | apps/zgx/ui/screens/panel/browser.luau:178 `panel.reload_page`, screens/shell/keys.luau:48 | - | C |
| Cmd+B Toggle left sidebar | crates/ui/src/settings.rs:2284 | HAVE | apps/zgx/ui/screens/shell/init.luau:134 `fit.toggle_sidebar()`, keys.luau:38 | - | A |
| Cmd+R Toggle right sidebar | crates/ui/src/settings.rs:2285 | HAVE | apps/zgx/ui/screens/shell/init.luau:137 `fit.toggle_panel()`, keys.luau:39 | - | C |
| Cmd+E Toggle files panel | crates/ui/src/settings.rs:2286 | HAVE | apps/zgx/ui/screens/shell/init.luau:227 `panel_call("toggle_files")`, panel/init.luau:325 | - | C |
| Cmd+J Toggle terminal | crates/ui/src/terminal/panel.rs:66 | HAVE | apps/zgx/ui/screens/shell/init.luau:228 `panel_call("toggle_terminal")`, panel/init.luau:329 | - | C |
| Cmd+N New session | crates/ui/src/settings.rs:2288 | HAVE | apps/zgx/ui/screens/shell/init.luau:125 `route.new_chat()`, keys.luau:33 | - | A |
| Cmd+Shift+N New project (toggles the palette) | crates/ui/src/shell.rs:20467 | HAVE | apps/zgx/ui/screens/shell/init.luau:267 `add.shown:set(false)` or `add.open()`, not on settings | - | - |
| Cmd+/ Open model picker | crates/ui/src/shell.rs:20447 | HAVE | apps/zgx/ui/screens/shell/init.luau:231 `chat.open_model_picker`, screens/chat/init.luau:55 | - | A |
| Cmd+; Side chat | crates/ui/src/shell.rs:20453 | MISSING | rg `cmd+;`, `btw` in ui/screens and src: empty; side chat opens only from panel Home key S (screens/panel/home.luau:1128) | core? | B |
| Cmd+I Needs you and running tray | crates/ui/src/shell.rs:20444 | MISSING | rg `cmd+i"`, `tray`, `triage` in ui/screens/shell: empty (`cmd+shift+i` is Annotate) | core? | A |
| Ctrl+Tab and Ctrl+Shift+Tab: session step, or right pane tab when pane has focus | crates/ui/src/shell/tabs.rs:721 | HAVE | apps/zgx/ui/screens/shell/init.luau:170 `panel.step_tab` first, then sidebar order, :182 and :185 | - | A |
| Ctrl+Tab held: MRU switcher overlay with thumbnail cards, release commits, Esc cancels | crates/ui/src/shell/switcher.rs:244 | MISSING | rg -i `switcher` in ui/screens and ui/ds: empty; zgx step (init.luau:167) jumps at once in sidebar order | core? | - |
| Cmd+Shift+A Archive session | crates/ui/src/shell.rs:20416 | HAVE | apps/zgx/ui/screens/shell/init.luau:239 `sidebar.archive(id)`, keys.luau:35 | - | A |
| Cmd+1 to Cmd+9 Jump to session 1 to 9 | crates/ui/src/shell.rs:20427 | HAVE | apps/zgx/ui/screens/shell/init.luau:257 `sidebar.order:peek()[i]`, src/shortcut_tests.rs:281 | - | A |
| Cmd held shows jump numbers on sidebar rows | crates/ui/src/shell.rs:20438 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:896 `M.jump_hints`, :891 `key_pressed` | - | A |
| Open model menu takes Cmd+digit as model slot | crates/ui/src/shell.rs:20427 | MISSING | rg `cmd`, `meta` in ds/model_picker.luau: no digit handling; and the session jump menu item takes the key first | core? | A |
| Cmd+K Command palette | crates/ui/src/shell.rs:637 | HAVE | apps/zgx/ui/screens/shell/keys.luau:58 `shell.palette`, init.luau:128 | - | - |
| Cmd+, Settings (fixed key, toggles) | crates/ui/src/app_menus.rs:149 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:59, init.luau:131 `route.settings()`; opens only, a second press does not leave, Esc does (init.luau:625) | template? | - |
| Cmd+Q Quit | crates/ui/src/app_menus.rs:155 | HAVE | zgx-desktop app_menu.rs:834 `PredefinedMenuItem::quit(None)`, at pinned rev 99a50ad; unsaved gate is a separate row below | - | - |
| Cmd+H Hide | crates/ui/src/app_menus.rs:156 | HAVE | zgx-desktop app_menu.rs:830 `PredefinedMenuItem::hide(None)` | - | - |
| Alt+Cmd+H Hide others | crates/ui/src/app_menus.rs:157 | HAVE | zgx-desktop app_menu.rs:831 `hide_others(None)` | - | - |
| Cmd+M Minimize | crates/ui/src/app_menus.rs:158 | HAVE | zgx-desktop app_menu.rs:879 `PredefinedMenuItem::minimize(None)` | - | - |
| Cmd+W cascade: right pane surface, then focused tab, then window with unsaved gate | crates/ui/src/app_menus.rs:111 | PARTIAL | apps/zgx/ui/screens/shell/init.luau:150 `panel.close_focused_tab`, then split pane, then `ui.invoke("close")`; panel asks at panel/init.luau:2138. No session tab rung: split pane stands in, title bar tabs are the frame-nav region's | core? | A |
| Reasoning step down and up: Cmd+-, Cmd+=, Cmd++ (modifier setting) | crates/ui/src/shell.rs:654 | MISSING | rg -i `step_reasoning`, `reasoning.*(step or shortcut)`, `effort.*(step or next)` in ui: empty. zgx binds Cmd+= and Cmd+- to zoom (screens/panel/browser.luau:211) | core? | A |
| Browser context: Cmd+L focus address | crates/ui/src/browser/mod.rs:62 | HAVE | apps/zgx/ui/screens/panel/browser.luau:163 `panel.focus_address`, keys.luau:47 | - | C |
| Browser context: Cmd+T new tab | crates/ui/src/browser/mod.rs:63 | HAVE | apps/zgx/ui/screens/panel/browser.luau:157 `panel.new_browser_tab`, keys.luau:46 | - | C |
| Browser context: Cmd+W close tab | crates/ui/src/browser/mod.rs:64 | HAVE | apps/zgx/ui/screens/shell/init.luau:152 `panel.close_focused_tab` | - | C |
| Browser context: Cmd+[ and Cmd+] back, forward | crates/ui/src/browser/mod.rs:65 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:1009 buttons `web.can_go_back`; rg `cmd+[` in browser.luau: empty, and those keys go to `route.back` (screens/shell/route.luau:4) | template? | C |
| Device screen: Cmd+R sends Command-R to simulator | crates/ui/src/device_panel/stream_view.rs:43 | MISSING | rg `SendCommand`, `DeviceScreen` in apps/zgx: empty; no Device panel | engine? | D |
| Composer text keys: arrows, Home, End, word moves, Undo, Redo, Select all, Cut, Copy, Paste, line delete | crates/ui/src/composer.rs:2196 | HAVE | apps/zgx/ui/ds/composer.luau:1786 `ui.textarea(EditorMenu.on({`, zgx's text field engine; keys not read one by one here, see composer region | - | A |
| Composer Enter or Cmd+Enter send, Shift+Enter newline (setting) | crates/ui/src/composer.rs:2280 | HAVE | apps/zgx/ui/ds/composer.luau:92 `send_with: (() -> string)?` "enter" or "mod_enter" | - | A |
| Escape stops the active agent (setting) | crates/ui/src/shell.rs:3123 | HAVE | apps/zgx/ui/screens/chat/store.luau:266 `prefs.escape_stops:peek()`, shell/init.luau:433 | - | A |
| Unhandled Tab and Shift+Tab walk focus | crates/ui/src/shell.rs:16613 | UNSURE | zgx engine's own focus; no script handler found (`focus_next` rg in ui/screens: empty). Settle: Tab through a Dev bundle's transcript links | core? | - |
| Keys follow keyboard layout (AZERTY Cmd+1 is Cmd+&) | crates/ui/src/shell.rs:704 | UNSURE | rg -i `equivalents`, `localize`, `azerty` in apps/zgx/ui and src/menu_bar.rs: only src/appshots/macos.rs:309. Menu accelerator may localize in muda. Settle: AZERTY layout on a Dev bundle | core? | - |
| Shortcut rebinding, conflict refusal, per-row Reset, Restore defaults | crates/ui/src/settings/shortcuts.rs:1 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:105 `M.bind`, `M.owner`, `M.reset_all`; rows are zgx's list above, so missing shortcuts have no row. Detail in the settings region | core? | - |

### App menus

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Zeron menu: About Zeron (native panel with version and commit) | crates/ui/src/app_menus.rs:174 | PARTIAL | zgx-desktop app_menu.rs:828 application menu has no About; rg `About` in src/menu_bar.rs: empty. Function lives at Settings, ui/screens/settings/about.luau:1 | core? | - |
| Zeron menu: Check for Updates… | crates/ui/src/app_menus.rs:176 | PARTIAL | no menu item (src/menu_bar.rs `Bar::of` adds only commands; keys.luau has none); the check is in ui/screens/settings/about.luau:1 | core? | O |
| Zeron menu: What's New… | crates/ui/src/app_menus.rs:177 | MISSING | rg `whats_new` in ui/screens and src: only onboarding comments (screens/onboarding/state.luau:42); no command | core? | D |
| Zeron menu: Settings | crates/ui/src/app_menus.rs:179 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:59 `menu = "File"`; there, in File instead of the app menu | template? | - |
| Zeron menu: Services submenu | crates/ui/src/app_menus.rs:184 | HAVE | zgx-desktop app_menu.rs:828 `muda::Submenu::new("Services", true)` | - | - |
| Zeron menu: Hide Zeron | crates/ui/src/app_menus.rs:186 | HAVE | zgx-desktop app_menu.rs:830 | - | - |
| Zeron menu: Hide Others | crates/ui/src/app_menus.rs:187 | HAVE | zgx-desktop app_menu.rs:831 | - | - |
| Zeron menu: Show All | crates/ui/src/app_menus.rs:188 | HAVE | zgx-desktop app_menu.rs:832 `show_all(None)` | - | - |
| Zeron menu: Quit Zeron | crates/ui/src/app_menus.rs:192 | HAVE | zgx-desktop app_menu.rs:834 `quit(None)` | - | - |
| Quit blocked by unsaved files, revealing the file (also Dock Quit, applicationShouldTerminate) | crates/ui/src/app_menus.rs:77 | MISSING | rg `should_terminate`, `prepare_quit`, `unsaved` in src/main.rs: empty; only ⌘W asks (panel/init.luau:2138). Comment init.luau:145 says what's kept is saved as it closes; a dirty editor buffer on Quit not confirmed | core? | - |
| Edit menu: Undo | crates/ui/src/app_menus.rs:204 | MISSING | keys.luau:60 is Edit's one item, `shell.find`; src/menu_bar.rs never adds one, rg `AppMenuEntry::Standard`, `StandardItem` in src and ui: empty | core? | - |
| Edit menu: Redo | crates/ui/src/app_menus.rs:205 | MISSING | same search | core? | - |
| Edit menu: Cut | crates/ui/src/app_menus.rs:207 | MISSING | same search; zgx-desktop can do it (app_menu.rs:663 `StandardItem::Cut`), zgx's bar does not ask | core? | - |
| Edit menu: Copy | crates/ui/src/app_menus.rs:208 | MISSING | same search | core? | - |
| Edit menu: Paste | crates/ui/src/app_menus.rs:209 | MISSING | same search | core? | - |
| Edit menu: Select All | crates/ui/src/app_menus.rs:211 | MISSING | same search | core? | - |
| Window menu: Minimize | crates/ui/src/app_menus.rs:217 | HAVE | zgx-desktop app_menu.rs:879 | - | - |
| Window menu: Zoom | crates/ui/src/app_menus.rs:218 | HAVE | zgx-desktop app_menu.rs:880 `maximize(Some("Zoom"))` | - | - |
| Window menu: Close Window | crates/ui/src/app_menus.rs:220 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:61 `shell.close` in File, titled Close; Window menu holds Bring All to Front instead | template? | - |

### Dialogs and confirm prompts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Dialog primitive: scrim, frosted card, dialog-in, Escape | crates/ui/src/popover.rs:851 | HAVE | apps/zgx/ui/ds/dialog.luau:102 `ui.modal`, used by screens listed below; adds close phase, danger focus on Cancel | - | - |
| Delete session? | crates/ui/src/shell.rs:17082 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:1206 `shell.sidebar.session.delete_title`; also settings/archived.luau:451 | - | A |
| Delete all archived sessions? | crates/ui/src/settings/archived.rs:189 | HAVE | apps/zgx/ui/screens/settings/archived.luau:476 `settings.archived.delete_all_title` | - | - |
| Remove project? | crates/ui/src/shell/spaces.rs:12143 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:1169 `shell.sidebar.project.remove_title` | - | - |
| Rename project | crates/ui/src/shell/spaces.rs:12078 | HAVE | apps/zgx/ui/screens/shell/project_editor.luau:663 `shell.sidebar.project.edit.title`, a fuller editor | - | - |
| New section and Edit section (name field) | crates/ui/src/shell/sidebar_sections.rs:846 | PARTIAL | apps/zgx/ui/screens/shell/sidebar.luau:982 creates at once with the default name; no name dialog | template? | A |
| Branch modal (create or rename branch, with busy state) | crates/ui/src/shell.rs:17203 | PARTIAL | plugin: plugins-builtin/git/history.luau:1444 and git/view.luau:142 `branches.new_title`; create only, rename not found | plugin? | C |
| Discard working tree changes? | crates/ui/src/shell.rs:17127 | PARTIAL | plugin: plugins-builtin/git/changes.luau:816 discard by paths (`discard.title_many`); not this tree-wide prompt from a worktree | plugin? | C |
| Couldn't discard changes (failure card) | crates/ui/src/shell.rs:17165 | UNSURE | plugin git changes.luau reports through Callouts (:735); a card for this case not found. Settle: force a discard failure in a Dev bundle | plugin? | C |
| Git inline confirm: Discard or Delete untracked file | crates/ui/src/pull_requests/git.rs:2314 | HAVE | plugin: plugins-builtin/git/changes.luau:816 `Dialog {`, a dialog rather than inline | - | C |
| Git inline confirm: Drop stash | crates/ui/src/pull_requests/git.rs:1011 | MISSING | rg -i `stash` in plugins-builtin/git: only `--autostash` (service.luau:931), no stash UI | plugin? | C |
| Git confirm: Checkout commit | crates/ui/src/pull_requests/git.rs:1171 | MISSING | rg -i `checkout.*confirm` in plugins-builtin/git: empty | plugin? | C |
| Git confirm: Cherry-pick | crates/ui/src/pull_requests/git.rs:1182 | MISSING | rg -i `cherry` in plugins-builtin/git: only state detection, service.luau:373 | plugin? | C |
| PR merge dialog (method, confirm) | crates/ui/src/pull_request_actions.rs:299 | MISSING | plugin github viewer.luau merge rows (:1509 to :1580); rg `Dialog`, `confirm` in plugins-builtin/github: only comment deletion. Merge has no confirm dialog | plugin? | C |
| Update prompt: Checking for updates…, Couldn't check, Up to date, Can't be installed yet, available, Stable switch, ready, download page | crates/ui/src/shell.rs:15795 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:167 `M.describe` states on a page; no modal. screens/engine/update.luau for engine | core? | O |
| Update all dialog (harness and machine updates) | crates/ui/src/shell/harness_updates.rs:1410 | MISSING | rg `Update all`, `update_all`, `UpdateAll` in ui/screens/settings, ds/provider_card.luau, src/agents.rs: empty | core? | O |
| Sign out? and Signing out… | crates/ui/src/shell.rs:16420 | PARTIAL | apps/zgx/ui/screens/settings/profile.luau:921 `settings.profile.sign_out.confirm_title` is the confirm; no Signing out… card after it | template? | - |
| Add action and Edit action | crates/ui/src/shell/actions_ui.rs:629 | HAVE | apps/zgx/ui/screens/panel/home.luau:649 `editor = ds.Dialog` | - | - |
| Delete action? | crates/ui/src/shell/actions_ui.rs:587 | HAVE | apps/zgx/ui/screens/panel/home.luau:698 `panel.home.editor.delete_title` | - | - |
| Delete permanently? (file, with focus on confirm) | crates/ui/src/files/rename.rs:348 | HAVE | apps/zgx/ui/screens/files/init.luau:125 `files.delete.title` | - | - |
| Discard unsaved changes? and "This file changed outside Zeron." reload bar | crates/ui/src/files/preview.rs:2236 | PARTIAL | apps/zgx/ui/ds/file_viewer.luau:753 `dirty:peek() or d.conflict`; a conflict state, words and confirm not the same bar | template? | - |
| Close with unsaved file or running terminal | crates/ui/src/shell.rs:7647 | HAVE | apps/zgx/ui/screens/panel/init.luau:2138 `panel.close_question.title`, `.running` and `.unsaved` | - | - |
| Rename device | crates/ui/src/settings/devices.rs:202 | HAVE | apps/zgx/ui/screens/settings/devices.luau:201 `settings.devices.dialog.title` | - | - |
| Add account login dialog | crates/ui/src/settings/accounts.rs:1579 | PARTIAL | apps/zgx/ui/screens/settings/sign_in_terminal.luau:128 sign-in terminal dialog; no multi-account step | core? | O |
| Add provider wizard | crates/ui/src/settings/add_provider.rs:1306 | PARTIAL | apps/zgx/ui/screens/settings/add_agent.luau:521 remove dialog and page flow; wizard steps in the settings region | core? | O |
| Provider instance inline "Delete?" | crates/ui/src/settings/harnesses.rs:711 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:521 `settings.providers.add.remove_title` | - | O |
| ACP unverified agent armed confirm | crates/ui/src/settings/add_provider/acp.rs:50 | UNSURE | ACP path not read in add_agent.luau; settings region owns it. Settle by reading add_agent.luau's ACP branch | core? | O |
| Agent profile editor dialog and confirm delete | crates/ui/src/settings/agent_profiles.rs:886 | MISSING | rg -i `agent.?profile` in ui/screens and ui/ds: empty | core? | A |
| Theme import dialog "Add a theme" | crates/ui/src/settings/appearance.rs:3514 | PARTIAL | apps/zgx/ui/screens/themes/page.luau:348 Import button opens a file pick, Callout on failure :354; no dialog | template? | A |
| Theme mapping review dialog | crates/ui/src/settings/appearance.rs:4191 | MISSING | rg `mapping` in screens/themes/page.luau: empty | core? | A |
| Adjust background | crates/ui/src/settings/appearance.rs:4052 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:112 `settings.appearance.wallpaper.adjust.title` | - | A |
| Model switch dialog (other provider, fork or continue) | crates/ui/src/pickers.rs:10411 | MISSING | rg -i `switch.*provider`, `model_switch`, `switch_agent` in ui/screens/chat and ds/model_picker.luau: empty. Wire exists per brief; UI not found | core? | O |
| What's New dialog | crates/ui/src/shell/whats_new.rs:705 | MISSING | rg `whats_new` in ui/screens: comments only | core? | D |
| Skill dialog and confirm uninstall | crates/ui/src/shell/skills.rs:683 | MISSING | rg -i `skill` in screens/settings/init.luau and screens/shell/settings.luau: empty; no such page. Only invocations in chat | core? | B |
| Playbook delete armed | crates/ui/src/shell.rs:3872 | MISSING | rg -i `playbook` across zgx: empty | engine? | - |
| Claude Code settings popover | crates/ui/src/composer/claude_config.rs:685 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:610 `settings.providers.agent_settings`; a settings dialog, not on the composer. Composer region owns | core? | A |
| Waiting for you card | crates/ui/src/composer/waiting.rs:505 | UNSURE | composer-pills region owns; dialog role only noted here | core? | A |
| Needs you and running tray card | crates/ui/src/shell/triage.rs:893 | MISSING | see Cmd+I row; composer-pills region owns | core? | A |
| Watch with the Supervisor sheet | crates/ui/src/tasks/center/watch_sheet.rs:369 | MISSING | rg `supervisor` as task watcher in ui/screens: empty (zgx supervisor is engine connection) | engine? | C |
| Authority and wake log card | crates/ui/src/supervisor.rs:2882 | MISSING | same search | engine? | C |
| Add project palette (dialog role) | crates/ui/src/shell/spaces.rs:11842 | HAVE | apps/zgx/ui/screens/shell/palette.luau:400 `add.page()`, screens/shell/add_project.luau | - | - |

### Toasts and notices

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Toast in bottom-right corner, frosted card | crates/ui/src/toast.rs:652 | HAVE | apps/zgx/ui/ds/toast.luau:1 "in the window's bottom corner", `right = 16`, mounted screens/shell/init.luau:645 `ds.toast.Host {}` | - | - |
| Kind Error: danger triangle, Role Alert | crates/ui/src/toast.rs:349 | HAVE | apps/zgx/ui/ds/toast.luau:50 `danger = "danger-triangle"`; stays until put away, gpui's goes in 4 s | - | - |
| Kind Success: check | crates/ui/src/toast.rs:350 | HAVE | apps/zgx/ui/ds/toast.luau:48 `success = "check-circle"` | - | - |
| Kind Info: info circle | crates/ui/src/toast.rs:351 | HAVE | apps/zgx/ui/ds/toast.luau:47 `info = "info-circle"`; also neutral and warning tones | - | - |
| Lasts four seconds | crates/ui/src/toast.rs:28 | HAVE | apps/zgx/ui/ds/toast.luau:44 `neutral = 4000, info = 4000, success = 4000`; warning 7 s, danger until dismissed | - | - |
| Countdown pauses while pointer is over the stack | crates/ui/src/toast.rs:297 | HAVE | apps/zgx/ui/ds/toast.luau:147 `timer.paused = hovered:peek()` | - | - |
| Countdown pauses while window is inactive | crates/ui/src/toast.rs:297 | MISSING | rg `active`, `window` in ds/toast.luau: only hovered pauses | template? | - |
| Collapsed stack: newest in front, two older peek above, each narrower | crates/ui/src/toast.rs:29 | MISSING | apps/zgx/ui/ds/toast.luau:246 lists up to `MAX` = 4 stacked with a gap, no overlap | template? | - |
| Hovering fans the stack into a list | crates/ui/src/toast.rs:380 | MISSING | no fan in ds/toast.luau; on_hover only pauses | template? | - |
| Rise in from below and fade | crates/ui/src/toast.rs:452 | HAVE | apps/zgx/ui/ds/toast.luau:258 `enter = motion.transition({ opacity = { 0, 1 }, y = { 16, 0 }` | - | - |
| Fade out, front sinking | crates/ui/src/toast.rs:464 | HAVE | apps/zgx/ui/ds/toast.luau:259 `exit = motion.transition({ opacity = { 1, 0 }, scale = { 1, 0.96 }`; shrinks instead of sinks | - | - |
| Swipe right to dismiss, short swipes spring back | crates/ui/src/toast.rs:584 | MISSING | rg `swipe`, `drag` in ds/toast.luau: empty. Has a hover × instead, gpui has no × | template? | - |
| Repeat of the front toast restarts it | crates/ui/src/toast.rs:165 | HAVE | apps/zgx/ui/ds/toast.luau:7 "Showing the same message again restarts it" | - | - |
| Action button chip that runs and closes | crates/ui/src/toast.rs:506 | HAVE | apps/zgx/ui/ds/toast.luau:36 `action: { label`, Button in Card | - | - |
| Toast class: "You're out of Cloud credits" with Add credits button to Billing | crates/ui/src/cloud.rs:471 | PARTIAL | apps/zgx/ui/screens/settings/billing.luau:181 only a Stripe failure toast; no out-of-credits with action found (rg `Add credits`) | core? | - |
| Toast class: link and id copied (Zeron link, Codex link, Harness session ID, Path) and "link is not ready yet" | crates/ui/src/shell.rs:8505 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:938 `shell.sidebar.copied`, :1006 `link_not_ready` | - | A |
| Toast class: deep link notices, "belongs to another workspace", "not found" | crates/ui/src/state.rs:4821 | MISSING | apps/zgx/src/links.rs:68 `eprintln!` only; person sees nothing | core? | - |
| Toast class: "Tell the agent what to change in the composer" | crates/ui/src/shell.rs:6627 | MISSING | no such message; rg `what to change` in ui: empty | template? | - |
| Toast class: handoff failed | crates/ui/src/shell.rs:7295 | MISSING | rg `handoff` in ui/screens/chat toast calls: empty | core? | A |
| Toast class: "The terminal opens from a chat" | crates/ui/src/shell.rs:7937 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:189 `chat.lanes.need_conversation` is the side-chat cousin; panel_call does nothing silently off a chat | template? | - |
| Toast class: "Engine not connected" and send errors | crates/ui/src/shell.rs:9621 | PARTIAL | apps/zgx/ui/screens/chat/link_notice.luau composer line carries connection state; no toast | template? | A |
| Toast class: pin errors, "Pins are still syncing" | crates/ui/src/shell.rs:9932 | UNSURE | sidebar pin in zgx writes shared places (screens/shell/sidebar.luau); no error path read. Settle: pin while offline in a Dev bundle | core? | A |
| Toast class: sign-in failed and cancel-failed | crates/ui/src/shell.rs:10684 | UNSURE | screens/settings/profile.luau has one toast; onboarding region of sign-in not read here | core? | - |
| Toast class: "No room for that reference here" | crates/ui/src/composer.rs:2096 | MISSING | rg `No room`, `length limit` in ui/screens/chat: empty | template? | A |
| Toast class: "Couldn't wake the Cloud agent" | crates/ui/src/state.rs:3559 | MISSING | rg `wake` near toast in ui/screens: empty | core? | - |
| Toast class: "Supervisor needs you: title" | crates/ui/src/shell/supervisor_actions.rs:194 | MISSING | no Supervisor in zgx | engine? | C |
| Toast class: PR actions, success and failure with hint, "Write a summary first", review too long | crates/ui/src/pull_request_actions.rs:140 | PARTIAL | plugin github viewer `viewer.merge.couldnt.*` inline (viewer.luau:1580), plugin toast through SDK; wording differs | plugin? | C |
| Toast class: PR repository errors, "Enter a repository as owner/name" | crates/ui/src/pull_requests.rs:960 | MISSING | no repository picker page in plugin; pr-git region owns | plugin? | C |
| Toast class: task errors and task images | crates/ui/src/shell/task_actions.rs:93 | MISSING | no Tasks page in zgx | core? | C |
| Toast class: skill installed, skill error, playbook error | crates/ui/src/shell/skills.rs:590 | MISSING | no such page | core? | B |
| Toast class: setup action failed | crates/ui/src/shell/actions_ui.rs:29 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:1096 toast there is port copied; setup action failure message not found | core? | - |
| Toast class: updates errors | crates/ui/src/shell/settings_updates.rs:473 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:167 `M.describe` says failures on the page; its one toast (:317) is version copied | template? | O |
| Toast class: billing success | crates/ui/src/settings/billing.rs:149 | HAVE | apps/zgx/ui/screens/settings/billing.luau:138 `toast.show { title = said, tone = "success" }` | - | - |
| Composer failure notice: red Error, amber Warning when offline, click dismisses, wraps | crates/ui/src/composer.rs:13589 | PARTIAL | apps/zgx/ui/ds/composer.luau:80 `Notice` with action and `dismissable`, screens/chat/composer.luau:423 link notice; no Copy button | template? | A |
| Transcript error chip: tile icon, red wash, label, wrapped message | crates/ui/src/transcript.rs:14208 | PARTIAL | apps/zgx/src/chat.rs:2453 `Some("error") => format!("> {}", p["message"]...`; a markdown quote, no chip, no tile | template? | A |
| Notice chip Copy message button, tooltip "Copy message" | crates/ui/src/notice.rs:109 | MISSING | rg `copy` in ds/banner.luau: empty; transcript's copy_message (ds/transcript.luau:289) is the message row's, not this | template? | A |
| Notice chip action under message ("Log in") | crates/ui/src/notice.rs:151 | PARTIAL | apps/zgx/ui/ds/banner.luau:38 `action` on Banner and Callout; rg `Log in`, `sign_in` in ds/transcript.luau: empty | core? | A |

### Popover mechanics

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Floating menu surface, frosted, shared tint | crates/ui/src/popover.rs:298 | HAVE | apps/zgx/ui/ds/menu.luau:324 `glass.style(props, "menu")`, used by ds/dropdown.luau:830 `ui.popover(Menu.panel` | - | A |
| Menu opens with 0.14 s fade and 2px drop | crates/ui/src/popover.rs:516 | UNSURE | ds/dropdown.luau:830 hands motion to zgx `ui.popover`; no script animation. Settle: frame capture of a dropdown in a Dev bundle | template? | - |
| Menu exit: fade with blur riding down, dead hit testing | crates/ui/src/popover.rs:449 | UNSURE | same; dialog has its own phase, popover left to zgx | template? | - |
| Click outside dismisses, and that press does not act on what is behind | crates/ui/src/popover.rs:449 | UNSURE | `ui.popover` closes on outside press (zgx); consuming the press not confirmed. Settle: click a button behind an open dropdown in a Dev bundle | core? | - |
| Trigger press on an open popup closes and stays closed | crates/ui/src/popover.rs:162 | HAVE | apps/zgx/ui/ds/dropdown.luau:815 "(Open, a press on it closes it, as a menu's trigger does.)" `on_click = toggle` | - | - |
| Tooltip with hover delay (260 to 500 ms by caller) | crates/ui/src/settings/widgets.rs:2013 | HAVE | apps/zgx/ui/ds/command_palette.luau:1567 `tooltip_delay = 500`, ds/tooltip.luau:14 | - | A |
| Tooltip above variant | crates/ui/src/settings/widgets.rs:2028 | HAVE | apps/zgx/ui/ds/hover_card.luau:14 `tooltip_placement = { side = "top"` | - | - |
| Hover card with data, same frosted surface | crates/ui/src/popover.rs:687 | HAVE | apps/zgx/ui/ds/hover_card.luau:32 `glass.style(props, "menu")` | - | A |
| Submenu hover intent: 300 ms grace, safe corridor toward the child, either side | crates/ui/src/popover/hover_intent.rs:144 | HAVE | apps/zgx/ui/ds/context_menu.luau:23 "Zeron's hover intent", :97 corridor, :302 `ui.after(GRACE` | - | A |
| Nested menu beside trigger, side chosen by room | crates/ui/src/popover.rs:612 | HAVE | apps/zgx/ui/ds/context_menu.luau:39 `submenu`, screens/shell/sidebar.luau:1057 | - | - |
| Contained dropdown: stays inside its dialog, flips above, never covers trigger | crates/ui/src/popover/contained.rs:18 | UNSURE | zgx draws node tooltips in a popup window (ds/hover_card.luau:7); `ui.popover` inside a dialog's bounds not read. Settle: open ds.Select near a dialog's foot | template? | - |
| Dropdown stacks above a dialog (priority 3) | crates/ui/src/popover/contained.rs:65 | UNSURE | zgx `ui.popover` over `ui.modal` not read in the zgx source, and no in-dialog ds.Select call confirmed. Settle with the same Dev bundle check as the row above | template? | - |
| Menu keys: up, down, Ctrl+N, Ctrl+P, Enter, Cmd+Enter, Escape, Backspace | crates/ui/src/popover.rs:263 | PARTIAL | apps/zgx/ui/ds/dropdown.luau:854 arrows and Enter; Ctrl+N and Ctrl+P only in palette (ds/command_palette.luau:1362) | template? | - |
| Menu row hover wash, fading | crates/ui/src/popover.rs:906 | HAVE | apps/zgx/ui/ds/menu.luau:25 "A row washes under the pointer", `lit` for keys | - | - |
| Keyboard highlight distinct from selected | crates/ui/src/popover.rs:945 | HAVE | apps/zgx/ui/ds/menu.luau:26 `lit` (a function) "the wash then follows it alone" | - | - |
| Menu heading, separator | crates/ui/src/popover.rs:964 | HAVE | apps/zgx/ui/ds/menu.luau:6 `Menu.Group { heading`, `Menu.Rule` | - | - |
| Key cap and key hints | crates/ui/src/popover.rs:1050 | HAVE | apps/zgx/ui/ds/kbd.luau:8 `Kbd { keys = "cmd+shift+n" }` | - | - |
| Dialog buttons: ghost, primary, danger | crates/ui/src/popover.rs:1323 | HAVE | apps/zgx/ui/ds/dialog.luau:14 "A destructive one (`tone = "danger"`)", Button | - | - |
| Skeleton rows while a menu loads | crates/ui/src/popover.rs:1375 | HAVE | apps/zgx/ui/ds/command_palette.luau header "it shows their rows' shapes while it waits"; ds/skeleton.luau used by screens/chat/session.luau | - | - |
| Error row in a menu | crates/ui/src/popover.rs:1449 | PARTIAL | screens/chat/where.luau:514 `r.state == "error"` per menu; no shared row | template? | - |
| Floating scrollbar rail: 3px thumb, 5 on hover, lingers 1.4 s, fades 0.26 s, drag | crates/ui/src/popover.rs:1465 | HAVE | apps/zgx/ui/ds/rail.luau:10 "a 3-point thumb, 5 under the pointer", used ds/file_tree.luau:3085 and ds/transcript.luau:56 | - | A |
| Horizontal scrollbar | crates/ui/src/popover.rs:2021 | MISSING | rg `horizontal.*rail`, `HorizontalScroll` in ui/ds: empty; ds/rail.luau is vertical | template? | - |
| Search highlight with explicit ranges | crates/ui/src/popover.rs:2456 | PARTIAL | fuzzy marks only; engine ranges unused, see content row | template? | - |
| Completion card for @ and $ menus | crates/ui/src/popover.rs:354 | HAVE | apps/zgx/ui/ds/composer.luau:29 "Mentions (ds/composer_mentions) open at the caret" | - | A |

### Links

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Inbound `zeron://notification/<target>`: banner click opens the chat | crates/ui/src/lib.rs:312 | HAVE | apps/zgx/src/links.rs:31 `zeron_notify::link_target(url)`, `Target::Chat`, followed at screens/shell/route.luau:584 | - | - |
| Inbound notification target agent updates: opens Providers | crates/ui/src/lib.rs:312 | HAVE | apps/zgx/src/links.rs:32 `AGENT_UPDATES_TARGET` to `Target::Settings("providers")` | - | O |
| Inbound `zeron://open/chat/<id>?workspace=` opens the chat in the right workspace | crates/ui/src/state.rs:4795 | HAVE | apps/zgx/src/links.rs:67 `Some(current) if current == workspace => tell(target)` | - | A |
| Link held until chats and workspace are known, then applied | crates/ui/src/state.rs:4807 | MISSING | apps/zgx/src/links.rs:69 `the workspace isn't known yet; the link wasn't opened`: dropped | core? | - |
| Link to another workspace, or unknown chat: toast says so | crates/ui/src/state.rs:4820 | MISSING | apps/zgx/src/links.rs:68 `eprintln!`; unknown chat opens with no notice at route.luau:593 | core? | - |
| Bad link format: notice | crates/ui/src/state.rs:4801 | MISSING | apps/zgx/src/links.rs:58 `eprintln!("zeron-zgx: links: not a Zeron link` | core? | - |
| Copy Zeron conversation link | crates/ui/src/links.rs:6 | HAVE | apps/zgx/src/sessions.rs:256 `conversation_link(&id, &w)`, menu at screens/shell/sidebar.luau:1006 | - | A |
| Copy Codex conversation link `codex://threads/` | crates/ui/src/links.rs:47 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:1015 `copy(`codex://threads/` | - | A |
| Agent markdown `zeron-file:` link opens in right root, outside-root read-only | crates/ui/src/workspace_links.rs:28 | PARTIAL | apps/zgx/ui/screens/chat/file_links.luau:48 resolves, with line anchors; apps/zgx/ui/screens/chat/session.luau:104 `if r and not r.outside` so a link outside the folder does not open, and only one root is tried | template? | A |
| Inline code path becomes a file link | crates/ui/src/workspace_links.rs:136 | MISSING | rg `inline_code`, `path_like` in ds/markdown.luau and chat/file_links.luau: empty | template? | A |
| `zeron-task:` link in transcript opens the task | crates/ui/src/transcript.rs:9249 | MISSING | rg `zeron-task`, `task_mention` in apps/zgx/ui and src: empty; renders as an unknown link | core? | C |
| Web link opens in browser panel or system browser (setting) | crates/ui/src/shell.rs:5975 | HAVE | apps/zgx/ui/screens/shell/init.luau:210 `Links.opener`, `prefs.open_links:peek() ~= "zeron"` | - | C |

### Coverage notes

- Assigned files: crates/ui/src/app_menus.rs, crates/ui/src/notice.rs, crates/ui/src/popover.rs, crates/ui/src/popover/contained.rs, crates/ui/src/popover/hover_intent.rs, crates/ui/src/shell/command_palette.rs, crates/ui/src/toast.rs: all appear in rows above. Tests in app_menus.rs (from :226), command_palette.rs (from :1822) and toast.rs (from :690) have no surface.
- `native_quit` and `about_panel` in app_menus.rs are the machinery behind the Quit-gate and About rows. `lib.rs` has no `actions!` of its own, contrary to the brief's pointer; it holds the inbound URL handler (:207).
- Rows citing zgx-desktop refer to `crates/zgx-desktop/src/app_menu.rs` in the pinned checkout `~/.cargo/git/checkouts/zgx-d8dd6e15d8b4009f/99a50ad`, the rev in apps/zgx/Cargo.toml:41.
- Earlier inventory: zgx-inventory.md lines 28, 34, 91, 146-155, 164, 265 and 298 map to palette, menu, shortcut and link rows here. Line 265's "no row drag" is confirmed; line 298's "fewer commands than the fork" is itemized in the shortcuts table. Line 154's Cmd+U is a stale comment, see its row. Line 155's panel Home keys B, F, T, S, K are not in gpui's shortcut lists; right-side region. Line 81's right-click menu: copy links, session id and delete have rows here; path, pin, section move and edit project are the sidebar region's.
- Not run, per brief: everything UNSURE needs a Dev bundle. Worth confirming first: Cmd+1 to 4 inside the palette, likely firing `shell.session_N` instead of the scope (marked PARTIAL from source), and whether the absent Edit menu items affect Cmd+C or Cmd+V in web pages and terminals, where shortcuts reach the app as menu commands (zgx-script command.rs:7 "Menus reach the app wherever focus is"; src/menu_bar.rs:3).
- `popover.rs` helpers with no surface of their own: `Loadable`, `menu_step`, `filter_indices` re-export, `MenuGeometry`, `reap_popup`, `pinned_layer`: internals of rows above. `picker_row` and `picker_icon_slot`: model-picker region. `search_row`, `search_input_frame`: covered by palette and dropdown search.
- zgx has things gpui's palette lacks, not gaps: pages inside the palette (New chat in…, Theme), Cmd+Enter second action, Pinned section, toggles (Frosted glass, Theme, Template, Themes rows), Reload Zeron, Reload interface, per-settings-page rows, Settings scope, Cmd+L path typing. zgx menu and key extras: File, View, Go menus, Pin (Cmd+Shift+P), Find (Cmd+F, screens/shell/init.luau:111), Cmd+[ and Cmd+] route back and forward (screens/shell/route.luau:4), Annotate (Cmd+Shift+I), browser zoom items, Keep template…, Use Zeron v3.
- Host toasts in zgx (src/plugins/host_bar.rs:412, template preview and signing keys) have no gpui counterpart.
- Could not fully check: the composer's text-edit key list was grouped into one row rather than checked key by key against zgx's input engine, composer region should hold the detail. Toast classes for settings pages other than those named were read by file count, not message by message.
- Belongs to other regions: PR page keys `/`, `c`, arrows, digits (crates/ui/src/shell.rs:16626 to 16642), pr-git. Type to focus and paste to focus (crates/ui/src/shell.rs:16644), composer-pills. Sidebar peek Esc (crates/ui/src/shell.rs:16606), frame-nav. Swipe nav armed state (crates/ui/src/shell/swipe_nav.rs:23), frame-nav. Session switcher thumbnails capture (crates/ui/src/shell/switcher.rs:1), frame-nav. Terminal `armed` close guard (crates/ui/src/terminal/panel.rs:285), right-side. Task deletion and quick capture panel (crates/ui/src/quick_capture.rs), tasks-supervisor.
