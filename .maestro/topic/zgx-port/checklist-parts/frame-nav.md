## Window frame, app rail, title bar and tabs, navigation, split

### App rail

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rail column itself: 46 wide, always there beside the sidebar, runs title bar to window foot | crates/ui/src/shell.rs:16106 | MISSING | Searched `app_rail`, `app-rail`, `rail` in ui/screens, ui/ds. Trap: apps/zgx/ui/screens/shell/view.luau:30 `M.rail = false` is the collapsed sidebar's island, not this; apps/zgx/ui/ds/rail.luau is a scrollbar | template? | A |
| Rail stays when the sidebar collapses and while Settings shows (no collapsed state of its own) | crates/ui/src/shell.rs:11339 | MISSING | No rail. zgx Settings covers the whole window: apps/zgx/ui/screens/shell/init.luau:477 `hidden = in_settings` on the chats | template? | A |
| Rail entry order: New chat, Inbox, Tasks, Quick capture, Skills, Pull requests, spacer, usage ring, voice, Help, update, Settings | crates/ui/src/app_rail.rs:40 | MISSING | No equivalent ordered list. zgx top actions are New chat and Search rows, apps/zgx/ui/ds/sidebar.luau:1999 | template? | A |
| Button look: 34 square, hover wash, active wash and bright glyph, focus ring | crates/ui/src/app_rail.rs:80 | MISSING | No rail buttons; `ds.IconButton` could draw it | template? | A |
| New chat entry with tooltip "New chat - shortcut" | crates/ui/src/app_rail.rs:42 | PARTIAL | apps/zgx/ui/ds/sidebar.luau:2009 `locale.s("ds.sidebar.new_chat")` is a sidebar row, plus apps/zgx/ui/screens/shell/init.luau:125 `runs["shell.new_chat"]`; no rail button, gone when the sidebar folds | template? | A |
| New chat active state on the empty canvas | crates/ui/src/shell.rs:15970 | MISSING | Searched for an active state on the New chat row in apps/zgx/ui/ds/sidebar.luau:2009 area, none on a rail | template? | A |
| Inbox entry (bell, opens Inbox route) | crates/ui/src/app_rail.rs:48 | MISSING | `Inbox` matches only internal structs in apps/zgx/src/engine/rpc.rs and apps/zgx/src/plugins/mod.rs; apps/zgx/ui/screens/shell/route.luau has no such route | core? | C |
| Tasks entry (opens Tasks, active on Tasks and Task Center) | crates/ui/src/app_rail.rs:54 | MISSING | Searched `createTask`, `WatchTasks`, `quick.?capture`: empty | core? | C |
| Tasks unseen badge (accent count, 99+ cap, from captures not yet seen) | crates/ui/src/app_rail.rs:115 | MISSING | Depends on Tasks and quick capture, both absent | core? | C |
| Quick capture entry: `+` under Tasks, tooltip "Quick capture to Tasks", toggles a popover | crates/ui/src/shell/quick_capture.rs:331 | MISSING | Searched `quick.?capture`, `capture_task`: empty | core? | C |
| Quick capture popover: input "New idea...  Enter to save", "To do - project" line, Esc close hint, list of just-added ideas, @ and $ completions | crates/ui/src/shell/quick_capture.rs:416 | MISSING | Same search, empty; zgx has no tasks to add to | core? | C |
| Skills entry (opens Skills page) | crates/ui/src/app_rail.rs:60 | MISSING | Inventory and fresh search: no Skills route in apps/zgx/ui/screens/shell/route.luau, only `$` picks in apps/zgx/ui/screens/chat/invocations.luau | core? | B |
| Pull requests entry | crates/ui/src/app_rail.rs:66 | PARTIAL | apps/zgx/plugins-builtin/github/board.luau:3 `("pages.add")` adds a board row under Search from the plugin; not a rail entry | plugin? | C |
| Usage ring: tightest window across accounts, brand glyph inside, tone by level | crates/ui/src/app_rail.rs:184 | MISSING | Settings has apps/zgx/ui/screens/settings/usage.luau and provider cards, but no ring on the window's chrome. Searched `ring`, `used_fraction` in apps/zgx/ui/screens/shell, apps/zgx/ui/ds/sidebar.luau | core? | B |
| Ring hot state: full red with `!` badge at limit or a limit-resume pending | crates/ui/src/shell.rs:16186 | MISSING | No ring. Searched `limit_resume` in apps/zgx/ui/screens/shell: empty | core? | B |
| Ring aria and tooltip: "Loading usage...", "No plan usage reported", "Usage: limit reached", "Usage: name - windows" | crates/ui/src/app_rail.rs:154 | MISSING | No ring | core? | B |
| Ring hover card: per account brand, plan, email, each window bar and percent, "Resets in", "Limit reached", error line, "used - updated X ago" | crates/ui/src/app_rail.rs:479 | MISSING | Closest is apps/zgx/ui/ds/provider_card.luau in Settings, not a hover over chrome | core? | B |
| Ring hover card footer "Click the ring for the Usage page", refreshes accounts on hover, bridges the gutter so the card stays under the pointer | crates/ui/src/shell.rs:16152 | MISSING | No ring | core? | B |
| Ring click opens Usage page | crates/ui/src/shell.rs:16240 | PARTIAL | Page exists as apps/zgx/ui/screens/settings/usage.luau; nothing on chrome opens it | template? | B |
| Voice trigger, offered only with Codex on this device, live orb in the button | crates/ui/src/shell/voice_stage.rs:130 | MISSING | Searched `voice`, `dictat`: only tokens and apps/zgx/src/sessions.rs:81 hiding orchestrator chats | engine? | D |
| Help button and menu: Docs, What's New, Keyboard shortcuts, Star Zeron on GitHub, Agent updates | crates/ui/src/shell/whats_new.rs:388 | PARTIAL | Only Star: apps/zgx/ui/screens/shell/sidebar.luau:685 "Star on GitHub" over the foot. Searched `help_menu`, `keyboard shortcuts` in ui/screens, ui/ds: no menu | core? | D |
| Update button in the rail: tooltip is the strip label, click does strip action | crates/ui/src/shell.rs:15695 | PARTIAL | apps/zgx/ui/screens/engine/update.luau:145 `on_click = if mine then restart` chip above the sidebar foot, for a stale engine only; app updates show only in Settings | core? | - |
| Settings entry: toggle, aria "Close settings" while open, tooltip with shortcut | crates/ui/src/shell.rs:16071 | PARTIAL | apps/zgx/ui/screens/shell/sidebar.luau:818 `on_settings = function` on the sidebar foot (only when the sidebar is open); apps/zgx/ui/screens/shell/init.luau:131 key opens; no toggle tooltip on chrome | template? | A |
| Rail wash follows inset tones or glass hover | crates/ui/src/shell.rs:16097 | MISSING | No rail | template? | A |
| Message rail in transcript: tick per prompt, active tick, in-view lit, hover grows tick, click scrolls, hidden below 2 prompts or 768 wide | crates/ui/src/rail.rs:706 | MISSING | Searched `minimap`, `prompt_rail`, `message_rail`, `tick` in apps/zgx/ui/screens/chat, apps/zgx/ui/ds/transcript.luau: only unrelated hits; ds/transcript.luau:1736 `Rail` is the scrollbar. Transcript region owns detail | template? | A |
| Message rail hover preview card: "Message from" sender, prompt clamp 3, reply clamp 4 | crates/ui/src/rail.rs:860 | MISSING | Same search, empty | template? | A |
| Message rail scrolls its ticks when too long, follows what is lit | crates/ui/src/rail.rs:191 | MISSING | Same search, empty | template? | A |
| Supervisor page rail: Full 384, Narrow 300, Strip 52 by window width | crates/ui/src/supervisor/rail.rs:11 | MISSING | Searched `Supervisor`, `WatchSupervisor`: only engine connection code (trap). Tasks-supervisor region owns detail | core? | C |
| Supervisor rail collapse and expand buttons "Collapse the tasks rail", "Show tasks" | crates/ui/src/supervisor/rail.rs:154 | MISSING | Same search, empty | core? | C |
| Supervisor rail strip: status dot tooltip "Watching N trees", mission rings with title tooltip and open count | crates/ui/src/supervisor/rail.rs:299 | MISSING | Same search, empty | core? | C |
| Supervisor rail sections: "Trees - N", "Done today - N", per-mission "Watched by the Supervisor", "Not watched", "Watch title" | crates/ui/src/supervisor/rail.rs:375 | MISSING | Same search, empty | core? | C |

### Window frame and surfaces

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Inset card setting: sidebar and content held in one rounded card, on or off | crates/ui/src/settings/appearance.rs:4645 | PARTIAL | Inset look always on via `$zeron.inset.*` tokens, apps/zgx/ui/screens/shell/page.luau:1303 `"$zeron.inset.active"`; no setting. Searched `inset_card`, `shell_frame` in settings: empty | core? | A |
| Window frame style chips Off, Dark, Glass, with description line per choice | crates/ui/src/settings/appearance.rs:1375 | MISSING | Searched `shell_frame`, `frame_shade` in apps/zgx/ui/screens/shell/appearance.luau, settings/wallpaper.luau, settings/appearance.luau: empty | core? | A |
| Frame painted: artwork runs under tab bar, rail, sidebar, darkened (Dark) or blurred and darkened (Glass) | crates/ui/src/chat_background.rs:115 | MISSING | zgx wallpaper only fills a new chat's page, apps/zgx/ui/screens/shell/init.luau:386 `route.current:get().name == "home"` | template? | A |
| Frame shade slider, percent value | crates/ui/src/settings/appearance.rs:1481 | MISSING | Same search, empty | core? | A |
| Frame blur slider, px value, shown only on Glass | crates/ui/src/settings/appearance.rs:1496 | MISSING | Same search, empty | core? | A |
| Frame sidebar chips Plain, Darker, Glass with description | crates/ui/src/settings/appearance.rs:1438 | MISSING | Same search, empty | core? | A |
| Sidebar blend chips Whole frame, Fade, hidden on Plain, fade over the tab bar start | crates/ui/src/settings/appearance.rs:1459 | MISSING | Same search, empty | core? | A |
| Card lifted with a shadow and stronger edge while framed | crates/ui/src/shell.rs:16331 | MISSING | zgx card has `$zeron.inset.edge`, no framed state | template? | A |
| Seam hairline in the title bar at the sidebar's edge, fades with it, gone while framed | crates/ui/src/shell.rs:11542 | MISSING | Searched seam in apps/zgx/ui/screens/shell/title_bar.luau, apps/zgx/ui/ds/title_bar.luau: none | template? | A |
| Chat background toggle "Show the artwork behind open conversations" | crates/ui/src/settings/appearance.rs:1541 | MISSING | Searched `chat_wallpaper`, `chat_background`, `ChatBackground`, `behind.*(chat or conversation)`: only new-chat plugin hits | core? | A |
| Artwork layer behind the open transcript, fades in when ready, follows the card's corners | crates/ui/src/chat_background.rs:307 | MISSING | Same search, empty | template? | A |
| Chat background preview miniature in Settings | crates/ui/src/settings/appearance.rs:2434 | MISSING | Same search, empty | core? | A |
| Placement chips Hero, Full | crates/ui/src/settings.rs:192 | MISSING | Same search, empty | core? | A |
| Opacity slider | crates/ui/src/settings/appearance.rs:2280 | MISSING | Same search, empty | core? | A |
| Blur slider, stepped levels | crates/ui/src/settings/appearance.rs:2310 | MISSING | Same search, empty | core? | A |
| Scrim switch "Darkens the artwork toward the bottom so text stays readable." | crates/ui/src/settings/appearance.rs:2337 | MISSING | Same search, empty | core? | A |
| Tab bar shade slider and the tab's shade fade into the page | crates/ui/src/settings/appearance.rs:2368 | MISSING | Same search, empty; no chat tabs either | core? | A |
| Terminal background mode chips Same as chat, Custom, Off with its own tuning | crates/ui/src/settings/appearance.rs:1586 | MISSING | Searched `background` in apps/zgx/ui/screens/panel/terminal.luau: none | core? | C |
| Surfaces choice: Theme default, Frosted, Opaque | crates/ui/src/settings/appearance.rs:4546 | PARTIAL | apps/zgx/ui/screens/settings/appearance.luau:310 `control = ds.Switch { value = material.frosted` is one on or off switch driving apps/zgx/ui/screens/shell/init.luau:467 window bg; no Theme default choice | core? | A |
| Glass tint slider | crates/ui/src/settings/appearance.rs:1262 | MISSING | Searched `glass_tint`, `glass tint`, `dim_backdrop`, `backdrop_brightness`: empty | core? | A |
| Dim bright backdrops switch "Keeps the glass dark over light windows behind Zeron." and brightness | crates/ui/src/settings/appearance.rs:1311 | MISSING | Same search, empty | core? | A |
| Floating menus and popovers on blurred glass, one recipe | crates/ui/src/frost.rs:20 | HAVE | apps/zgx/ui/ds/glass.luau:48 `"$zeron.menu.blur"`, called from apps/zgx/ui/screens/panel/init.luau:910 `require("@ds/glass").style(card, "menu")`; confirmed in use | - | A |
| Glass control plates: gradient track, accent plate on Stop, switch and slider fill, opaque thumb | crates/ui/src/glass.rs:82 | PARTIAL | apps/zgx/ui/ds/switch.luau:1 "flat and glassy: a translucent track" and plain knob; no lit-from-above gradient, rim or inner highlight | template? | A |
| Island of glass over artwork behind title bar controls, grows 28 to 32 | crates/ui/src/shell.rs:2787 | HAVE | apps/zgx/ui/ds/title_bar.luau:175 `island.glass(left_island)`, shown by apps/zgx/ui/screens/shell/title_bar.luau:170 `props.collapsed:get() and props.art()`; confirmed same condition | - | A |
| Per-pixel edge fades on scrollers over glass | crates/ui/src/edge_fade.rs:51 | HAVE | apps/zgx/ui/screens/panel/init.luau:1149 `fade_x = { STRIP_FADE, STRIP_FADE }`; a mask per apps/zgx/ui/ds/rail.luau:22 "edge `fade` masks everything inside it", so it holds over glass | - | A |
| Rolling label when a chip's text changes | crates/ui/src/roll_text.rs:123 | HAVE | apps/zgx/ui/ds/roll_text.luau, used at apps/zgx/ui/ds/working.luau:74 `RollText {` and apps/zgx/ui/ds/dropdown.luau:733; confirmed real callers | - | A |

### Title bar

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Traffic lights at Zeron's place, controls cluster starts 88 in | crates/ui/src/shell.rs:460 | HAVE | apps/zgx/ui/ds/title_bar.luau:64 `local TOGGLE_IN, ROW_PAD = 88, 10`; system buttons are native, `lights = true` is preview only | - | A |
| Fullscreen: cluster slides to 12 in as the lights hide, inset tweens | crates/ui/src/shell.rs:460 | MISSING | apps/zgx/ui/ds/title_bar.luau:187 `left = TOGGLE_IN` is fixed; searched `fullscreen` in ds/title_bar.luau, screens/shell/title_bar.luau, apps/zgx/src/main.rs: empty | core? | A |
| Windows and Linux caption buttons, cluster clears them, right pad reserved | crates/ui/src/shell.rs:498 | HAVE | apps/zgx/ui/ds/title_bar.luau:72 `local function window_buttons_right()` from `ui.window.controls`, apps/zgx/src/main.rs:530 `host.window_chrome(`; read code, not run on those platforms | - | A |
| Sidebar toggle with animated glyph that narrows as it closes, tooltip with shortcut | crates/ui/src/shell.rs:11697 | HAVE | apps/zgx/ui/ds/title_bar.luau:194 `control(locale.t("ds.title_bar.toggle_sidebar"), SidebarIcon {`, apps/zgx/ui/screens/shell/init.luau:134 key | - | A |
| Back button, disabled look when no history, occludes double-click while disabled | crates/ui/src/shell.rs:19824 | HAVE | apps/zgx/ui/ds/title_bar.luau:212 `control(locale.t("common.back"), Icon { name = "arrow-left"`, `props.can_back`; disabled look at :99 | - | A |
| Forward button | crates/ui/src/shell.rs:19824 | HAVE | apps/zgx/ui/ds/title_bar.luau:214 `control(locale.t("ds.title_bar.forward")`, wired at apps/zgx/ui/screens/shell/title_bar.luau:176 `on_forward = route.forward` | - | A |
| Back and Forward play the page enter slide | crates/ui/src/shell/swipe_nav.rs:76 | MISSING | apps/zgx/ui/screens/shell/route.luau:631 `function M.back()` moves the router only; searched `enter`, `slide` near it: none | template? | A |
| New tab `+` in the cluster, hidden on an empty canvas, fades in, tooltip "New tab" | crates/ui/src/shell/terminal_tabs.rs:354 | MISSING | Searched `titlebar-new-session`, `new_tab` in apps/zgx/ui/screens/shell, ds/title_bar.luau. apps/zgx/ui/screens/panel/init.luau:1071 `new_tab_button` is the panel's, a different job | template? | A |
| New tab menu rows: New chat, separator, New terminal, New Claude Code CLI, New Codex CLI, each with brand icon | crates/ui/src/shell/terminal_tabs.rs:403 | MISSING | Searched `claude`, `codex` in apps/zgx/ui/screens/panel/home.luau, terminal.luau, terminal_api.luau: no launch of an agent CLI in a terminal | core? | C |
| "Zeron" wordmark beside the toggle while the sidebar is open | crates/ui/src/shell.rs:11726 | MISSING | Searched `"Zeron"` in apps/zgx/ui/screens/shell and apps/zgx/ui/ds/sidebar.luau: only settings group and palette root | template? | A |
| Sidebar view options button on the title bar at the sidebar's trailing edge, slides with it | crates/ui/src/shell.rs:11767 | PARTIAL | View options exist (apps/zgx/ui/screens/shell/sidebar.luau:45 "the view options"), not located on the bar; sidebar region owns the menu | template? | A |
| Title bar drag moves the window, gaps between controls too | crates/ui/src/shell.rs:11564 | HAVE | apps/zgx/ui/ds/title_bar.luau:193 `window_drag = true`, apps/zgx/ui/screens/shell/page.luau:1641 `id = "shell-drag"` | - | A |
| Double-click the bar: system zoom | crates/ui/src/shell.rs:11600 | UNSURE | apps/zgx/ui/screens/shell/page.luau:1641 `window_drag = true`; no click handler in Luau, native behaviour lives in zgx's window. Double-click the bar in a Dev build to settle | core? | A |
| Triage pill "N needs you - M working" with stacked agent marks, needs in accent | crates/ui/src/shell/triage.rs:583 | MISSING | Searched `needs_you`, `needs you`, `triage`, `Working now`: only sidebar comments and apps/zgx/src/main.rs:205 refusal text. Composer-pills region owns the tray | template? | A |
| Triage pill tooltip "What needs you and what is running - shortcut", toggle key | crates/ui/src/shell/triage.rs:682 | MISSING | Same search; no `ToggleTray` line in apps/zgx/ui/screens/shell/keys.luau | template? | A |
| Tray entry: pill opens the tray with Needs you and Running, History and Tasks footer, Ask Supervisor | crates/ui/src/shell/triage.rs:773 | MISSING | Same search; apps/zgx/ui/ds/composer_dock.luau is per chat only | core? | A |
| Pill and tray hide while the panel takes over the whole band | crates/ui/src/shell/tabs.rs:2530 | MISSING | No pill | template? | A |
| Panel toggle at the right end with mirrored sidebar glyph | crates/ui/src/shell/tabs.rs:2481 | HAVE | apps/zgx/ui/screens/shell/title_bar.luau:145 `ds.IconButton {` with `ds.SidebarIcon { open = props.files, side = "right"`; on session and plugin pages | - | A |
| Change counts +N and -N inside the panel toggle | crates/ui/src/shell/tabs.rs:2329 | MISSING | apps/zgx/ui/screens/shell/title_bar.luau toggle holds only the glyph; searched `add_color`, counts near it: none | template? | A |
| Terminal button in the panel header | crates/ui/src/shell/tabs.rs:2441 | PARTIAL | Key only: apps/zgx/ui/screens/shell/init.luau:228 `runs["shell.toggle_terminal"]`, and panel home's choice; no header button | template? | C |
| Expand or collapse panel button | crates/ui/src/shell/tabs.rs:2451 | HAVE | apps/zgx/ui/screens/panel/init.luau:1187 `id = "panel-expand"`, `shell_view.toggle_expanded()` | - | A |
| Panel takeover: tabs hide, strip takes the whole band, aligned to the pane's gutter | crates/ui/src/shell/tabs.rs:2275 | PARTIAL | apps/zgx/ui/screens/panel/init.luau:14 `left` keeps the strip clear of the controls; there are no chat tabs to hide | template? | A |
| Handoff button and Tasks or tree view switches placed on the bar | crates/ui/src/shell/tabs.rs:2376 | MISSING | Searched `handoff`, `TaskCenter` in apps/zgx/ui/screens/shell: empty; transcript and tasks regions own them | core? | C |
| Bar swaps on the PR route: PR title, closable, pill stays | crates/ui/src/shell.rs:11498 | PARTIAL | apps/zgx/plugins-builtin/github/board.luau is a plugin page with apps/zgx/ui/screens/shell/title_bar.luau:141 `name == "session" or name == "plugin"`; no PR title on the bar | plugin? | C |

### Title bar tab strip

zgx has no chat tabs on the title bar. Searched `open_tabs`, `session-tab`, `session_tabs`, `tab_strip` across scope: only a comment at apps/zgx/ui/screens/panel/init.luau:2. Where the panel's strip has the same mechanic the row says so: panel tabs have it, chat tabs do not.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Strip of open chats, device-local, persisted order in `open_tabs` | crates/ui/src/shell/tabs.rs:1050 | MISSING | Same search, empty; sidebar is the only list | template? | A |
| Seed from the sidebar on first run, keep only active ones once | crates/ui/src/shell/tabs.rs:1189 | MISSING | Same search, empty | template? | A |
| Any selection becomes a tab (sidebar, palette, banner, send) | crates/ui/src/shell/tabs.rs:1263 | MISSING | Same search, empty | template? | A |
| Auto-open on a new run of a person-opened chat or on any new question, edge only | crates/ui/src/shell/tabs.rs:1083 | MISSING | Same search, empty | template? | A |
| Prune archived and deleted chats, keep just-sent ones | crates/ui/src/shell/tabs.rs:1252 | MISSING | Same search, empty | template? | A |
| Tab leading glyph: agent brand, spinner while working, computer-use cursor glyph, grip on hover | crates/ui/src/shell/tabs.rs:1806 | MISSING | Same search, empty | template? | A |
| Tab title, single line, truncates | crates/ui/src/shell/tabs.rs:1853 | MISSING | Panel tabs: apps/zgx/ui/screens/panel/init.luau FadeText `max_w = LABEL_MAX`; chat tabs none | template? | A |
| Trailing slot: close on selected or hovered, status dot else (asking, failed, done), never reflows | crates/ui/src/shell/tabs.rs:324 | MISSING | Panel tabs: apps/zgx/ui/screens/panel/init.luau:977 × under pointer, unsaved dot; chat tabs none | template? | A |
| Selected look: glass shadow, or folder tab joining the card on inset | crates/ui/src/shell/tabs.rs:442 | MISSING | Panel tabs use flat selected wash; no folder shape. Searched `folder` in apps/zgx/ui/screens/panel/init.luau: only icon name | template? | A |
| Draft tab "New session" wearing amber pen, session with unsent text wears both | crates/ui/src/shell/tabs.rs:1841 | MISSING | Same search; drafts live in apps/zgx/ui/screens/chat/shared.luau for the run | template? | A |
| Closing a tab is local: session keeps running, stays in sidebar, selection to neighbour, last to canvas | crates/ui/src/shell/tabs.rs:1277 | MISSING | Same search, empty | template? | A |
| Close an empty draft discards it; invested draft keeps its sidebar row | crates/ui/src/shell/tabs.rs:1288 | MISSING | Same search, empty | template? | A |
| Worktree or merged badge on a tab, hidden when a PR badge applies | crates/ui/src/shell/tabs.rs:1854 | MISSING | Same search; apps/zgx/ui/ds/session_row.luau shows row badges in the sidebar only | template? | A |
| Tab shrink evenly 216 to 144, then strip scrolls | crates/ui/src/shell/tabs.rs:265 | MISSING | Panel tabs size to title, never shrink: apps/zgx/ui/screens/panel/init.luau:25 "as wide as its title" | template? | A |
| Overflow edge fades both sides, wheel scrolls strip, not page | crates/ui/src/shell/tabs.rs:1968 | PARTIAL | Panel strip only: apps/zgx/ui/screens/panel/init.luau:1149 `fade_x`; chat tabs none | template? | A |
| Selected tab scrolled into view on selection change | crates/ui/src/shell/tabs.rs:1606 | PARTIAL | Panel strip only: apps/zgx/ui/screens/panel/init.luau:1056 `strip_offset:peek()` follow; chat tabs none | template? | A |
| Right-click menu: Close tab, Close others, Close to the right, Close to the left, rows hidden when empty | crates/ui/src/shell/tabs.rs:2571 | PARTIAL | Panel tabs only: apps/zgx/ui/screens/panel/init.luau:813 `panel.tab.close_others`; chat tabs none | template? | A |
| Menu row Close idle tabs: idle, not focused, not split, not draft | crates/ui/src/shell/tabs.rs:2626 | MISSING | Searched `idle` in apps/zgx/ui/screens/panel/init.luau: none | template? | A |
| Middle-click closes | crates/ui/src/shell/tabs.rs:1763 | PARTIAL | Panel tabs only: apps/zgx/ui/screens/panel/init.luau:880 `if e.button == "middle"`; chat tabs none | template? | A |
| Cmd+W closes the focused chat tab, never the window from a chat | crates/ui/src/shell/tabs.rs:1325 | PARTIAL | apps/zgx/ui/screens/shell/init.luau:150 `runs["shell.close"]` closes panel tab, split pane, then the window; a lone chat closes the window | template? | A |
| Drag reorder with 150ms sibling slide | crates/ui/src/shell/tabs.rs:1403 | PARTIAL | Panel tabs only: apps/zgx/ui/screens/panel/init.luau:926 `on_drag_over`, :1161 `animate = motion.layout(SLIDE)`; chat tabs none | template? | A |
| Real tab rides the strip under the pointer, its slot an invisible spacer | crates/ui/src/shell/tabs.rs:302 | PARTIAL | Panel tabs use a preview under the pointer and dim the source, apps/zgx/ui/screens/panel/init.luau:893 `drag_preview`; not the tab itself riding | template? | A |
| Width frozen for the whole drag | crates/ui/src/shell/tabs.rs:1626 | MISSING | Panel tabs size to title, nothing to freeze; no chat tabs | template? | A |
| Lift out 30px below the bar: slot closes, tab grows into a thumbnail with skeleton lines | crates/ui/src/shell/tabs.rs:101 | MISSING | Searched `thumb`, `lift` in apps/zgx/ui/screens/panel/init.luau: none | template? | A |
| Drag a tab to a split zone | crates/ui/src/shell/split.rs:818 | MISSING | apps/zgx/ui/screens/shell/split.luau:450 `M.dragged` takes sidebar rows and pane heads; apps/zgx/ui/screens/panel/init.luau:891 `{ panel_tab = id }` is panel groups only | template? | C |
| Split double chip: one pill, two halves, divider, each half clicks, closes, drags, spends two slots | crates/ui/src/shell/tabs.rs:515 | MISSING | Same search, empty; split shows in sidebar row strength only | template? | C |
| Task group box: tinted container with Mission icon and title, collapses on click | crates/ui/src/shell/tabs.rs:2023 | MISSING | Searched `tab_group`, `Mission`; panel groups in apps/zgx/ui/screens/panel/init.luau:64 are side-by-side panes, a different job | core? | C |
| Collapsed group keeps Lead and the selected tab, members animate width | crates/ui/src/shell/tabs.rs:2047 | MISSING | No tasks in zgx | core? | C |
| Lead tab always titled "Lead", members ordered by step | crates/ui/src/shell/tabs.rs:215 | MISSING | No tasks in zgx | core? | C |
| Group hidden-asks dot when a hidden member waits | crates/ui/src/shell/tabs.rs:2140 | MISSING | No tasks in zgx | core? | C |
| Group hover menu: Task page row, members with status dots | crates/ui/src/shell/tabs.rs:2160 | MISSING | No tasks in zgx | core? | C |
| Grouped tabs do not drag | crates/ui/src/shell/tabs.rs:1779 | MISSING | No tasks in zgx | core? | C |
| `term:` tab in the strip: brand icon, title, opens terminal in the main column | crates/ui/src/shell/terminal_tabs.rs:229 | MISSING | Terminals are panel tabs per session: apps/zgx/ui/screens/panel/init.luau:320 `state.open(k, "terminal")`; none in the main column | core? | C |
| Stored terminal tabs reattach from the engine after boot, wait for the list | crates/ui/src/shell/terminal_tabs.rs:298 | PARTIAL | apps/zgx/ui/screens/panel/terminal.luau:130 reattaches a kept terminal per panel tab; searched `ListTerminals`: no global list | core? | C |
| Terminal column with artwork behind it | crates/ui/src/shell/terminal_tabs.rs:574 | MISSING | apps/zgx/ui/screens/panel/terminal.luau has no background; searched `background` | core? | C |
| Close detaches a live terminal, kills an exited one | crates/ui/src/shell/terminal_tabs.rs:257 | PARTIAL | apps/zgx/ui/screens/panel/terminal.luau:12 `Terminal.closing` asks when busy; no detach-and-keep | core? | C |
| Sidebar Terminals section: rows with brand, dim when exited, hover × "Close terminal" | crates/ui/src/shell/terminal_tabs.rs:441 | MISSING | Searched `"Terminals"`, `terminals_section` in apps/zgx/ui/ds/sidebar.luau: empty. Sidebar region should cross-check | core? | C |
| Device tabs in the right pane with renamed labels, picker, float | crates/ui/src/shell/device_tabs.rs:132 | MISSING | Searched `HubDevice`, `device_hub`, `simulator`: empty (zgx Devices are machines). File is unassigned in the region lists | engine? | D |
| Settings, Tasks, Inbox, Usage, PR, Docs, Skills routes select no tab, strip stays | crates/ui/src/shell/terminal_tabs.rs:141 | MISSING | No strip; zgx Settings hides the chats, apps/zgx/ui/screens/shell/init.luau:477 | template? | A |

### Navigation

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| History: every route change pushes, new branch truncates ahead, replace leaves no dead Back | crates/ui/src/shell.rs:2176 | HAVE | apps/zgx/ui/screens/shell/route.luau:121 `local history = ui.state("shell_route_history"`, :205 `history:set`; also kept across a script reload | - | A |
| History entries for chat, settings section, Tasks, Task Center, Inbox, Usage, Supervisor, Docs, Skills, PR | crates/ui/src/shell.rs:2149 | PARTIAL | apps/zgx/ui/screens/shell/route.luau:9 `"home" or "session" or "settings"` plus plugin pages; other routes do not exist | core? | A |
| Draft history entry: walking back to a discarded draft lands on the canvas's current one | crates/ui/src/shell.rs:2154 | PARTIAL | Back reaches `home`, which shows the in-run draft; no entry per draft, no persisted drafts (apps/zgx/ui/screens/chat/shared.luau) | core? | A |
| Cmd+[ and Cmd+] | crates/ui/src/shell.rs:9136 | UNSURE | apps/zgx/ui/screens/shell/init.luau:26 comment says back and forward are "the router's own commands", apps/zgx/ui/screens/shell/route.luau:63 agrees; not in keys.LIST and no such binding in ui/screens or src except editor folds. Press it in a Dev build to settle | template? | A |
| Mouse back and forward buttons | crates/ui/src/shell.rs:9136 | HAVE | apps/zgx/ui/screens/shell/page.luau:294 "the mouse's back and forward too", :296 `pane.on_navigate`; Settings at apps/zgx/ui/screens/shell/init.luau:631 | - | B |
| Two-finger swipe commits Back or Forward | crates/ui/src/shell/swipe_nav.rs:154 | HAVE | apps/zgx/ui/screens/shell/page.luau:296 `pane.on_navigate = function(e)` calling `route.back()`, a single event with no tracking stage | - | B |
| Swipe tracking: commit at 110px or a flick, axis lock, stall and idle cancel, respects system swipe setting | crates/ui/src/swipe.rs:108 | UNSURE | zgx receives one `on_navigate` event from its window layer, so thresholds are not in repo Luau. Swipe with the system setting off in a Dev build to settle | core? | B |
| Horizontal scrollers keep the swipe first | crates/ui/src/swipe.rs:338 | UNSURE | apps/zgx/ui/ds/code_editor.luau:2713 scrolls by swipe; the page's `on_navigate` is outside it. Swipe on a wide code block in a Dev build to settle | core? | B |
| Edge pill: 56 round frosted dot with chevron sliding in from the edge, follows the finger | crates/ui/src/shell/swipe_nav.rs:305 | MISSING | Searched `swipe`, `edge_pill`, `chevron-left`, `navigate` in ui/screens, ui/ds: only `on_navigate` and editor comments. Needs tracking events | core? | B |
| Pill armed: grows 10 percent with a bounce, chevron brightens | crates/ui/src/shell/swipe_nav.rs:316 | MISSING | Same search, empty | core? | B |
| Pill with nothing to go to peeks only 6px, no arm | crates/ui/src/shell/swipe_nav.rs:293 | MISSING | Same search, empty | core? | B |
| Pill overshoot rubber band past the arm distance | crates/ui/src/swipe.rs:387 | MISSING | Same search, empty | core? | B |
| Pill pops and fades on commit, springs back on cancel | crates/ui/src/shell/swipe_nav.rs:262 | MISSING | Same search, empty | core? | B |
| Haptic tick on arm or commit | crates/ui/src/shell/swipe_nav.rs:161 | MISSING | apps/zgx/ui/ds/effort_slider.luau:194 is the only caller of `haptic.step`; no arm stage to fire on | core? | B |
| Destination page enters with a 32px slide and fade, reduced motion fades only | crates/ui/src/shell/swipe_nav.rs:274 | MISSING | Searched `enter`, `slide` around apps/zgx/ui/screens/shell/route.luau and the page.luau pane: none on history moves | template? | B |
| Swipe target includes draft entries | crates/ui/src/shell/swipe_nav.rs:147 | PARTIAL | apps/zgx/ui/screens/shell/route.luau:215 `function M.can_back` counts `home`; no per-draft entry | core? | B |
| Ctrl+Tab overlay: MRU switcher, first press lands on previous, release commits, Esc cancels | crates/ui/src/shell/switcher.rs:244 | MISSING | apps/zgx/ui/screens/shell/init.luau:167 `local function step(by` walks sidebar order and opens at once; searched `mru`, `recency`, `switcher`: only git and plugins | core? | A |
| Switcher card thumbnail: capture of the column taken as the selection leaves it | crates/ui/src/shell/switcher.rs:200 | MISSING | Same search; no window capture host for this | core? | A |
| Switcher card without a capture: title and last message, "No messages yet" | crates/ui/src/shell/switcher.rs:449 | MISSING | Same search, empty | template? | A |
| Switcher card foot: "project @ device" or device, status Working, Asking, Failed, Done | crates/ui/src/shell/switcher.rs:398 | MISSING | Same search, empty | template? | A |
| Switcher hover highlights, click commits, click outside closes | crates/ui/src/shell/switcher.rs:354 | MISSING | Same search, empty | template? | A |
| Switcher recency window and cap, keeps strip tabs | crates/ui/src/shell/switcher.rs:64 | MISSING | Same search, empty; no setting in apps/zgx/ui/screens/shell/keys.luau | core? | A |
| Ctrl+Tab with focus in the panel steps panel tabs | crates/ui/src/shell/tabs.rs:735 | HAVE | apps/zgx/ui/screens/shell/init.luau:170 `panel.step_tab`, apps/zgx/ui/screens/panel/init.luau:335 `function M.step_tab` | - | A |
| Cmd+1 to 9 jumps with sidebar hints | crates/ui/src/shell.rs:10081 | HAVE | apps/zgx/ui/screens/shell/init.luau:256 `for i = 1, 9 do` running `route.open_session(id)`; sidebar region covers hints | - | A |
| Back lands focus in the composer | crates/ui/src/shell.rs:9156 | UNSURE | `shared.focus:add` only at apps/zgx/ui/screens/shell/page.luau:1361, 1373 and apps/zgx/ui/screens/shell/init.luau:445; route.luau never focuses, the chat screen may. Press Back and type in a Dev build to settle | template? | A |
| Click on read-only content keeps keyboard in that pane, not back into an input | crates/ui/src/shell/navigation_focus.rs:38 | PARTIAL | apps/zgx/ui/screens/panel/init.luau:214 `function M.focus_moved()` tracks when the keyboard leaves the panel for Cmd+W; no pane fallback focus. Searched `focus_navigation`, fallback: empty | template? | A |
| Panel focus remembered: returning goes to panel or composer as it was | crates/ui/src/shell/navigation_focus.rs:90 | MISSING | Searched `right_was_focused`, `focus_restore` in apps/zgx/ui/screens/shell: only apps/zgx/ui/screens/shell/init.luau:379 `el:blur()` | template? | A |
| Closing a panel tab or surface puts focus back into the panel, else composer | crates/ui/src/shell/tabs.rs:788 | UNSURE | apps/zgx/ui/screens/panel/init.luau:667 `local function close_now`; focus after it is not visible in Luau. Close a focused tab in a Dev build to settle | template? | A |
| Copy transcript selection with Cmd+C once the pane holds focus | crates/ui/src/shell/navigation_focus.rs:56 | UNSURE | apps/zgx/ui/ds/transcript.luau:33 "gives scripts no selection, so the host reads it"; copy key is the window layer's. Select and press Cmd+C with no field focused to settle | core? | A |
| Leaving Settings puts focus back where it was | crates/ui/src/shell.rs:9083 | PARTIAL | apps/zgx/ui/screens/shell/init.luau:379 `el:blur()` clears focus so nothing lights up; does not put it back | template? | A |
| Window fit: too narrow hides oldest-opened column first, comes back as it widens | crates/ui/src/shell/panel_layout.rs:60 | HAVE | apps/zgx/ui/screens/shell/fit_policy.luau:21 `function M.panels(`, apps/zgx/ui/screens/shell/fit.luau:68 `function M.record`; a port of the same policy | - | A |
| Asking for a hidden panel promotes it | crates/ui/src/shell/panel_layout.rs:431 | HAVE | apps/zgx/ui/screens/shell/fit.luau:195 `function M.toggle_sidebar`, :207 `function M.toggle_panel`; apps/zgx/ui/ds/title_bar.luau:31 "a sidebar hidden for room comes back" | - | A |
| Columns split equally when the panel opens, drag remembered | crates/ui/src/shell/panel_layout.rs:374 | HAVE | apps/zgx/ui/screens/shell/page.luau:920 `files_w:set(keep + fit.content_split(`; :606 "as last split" | - | A |
| Double-click a seam goes back to default widths | crates/ui/src/shell/panel_layout.rs:412 | MISSING | Searched `on_double_click`, `double_click`, `click_count`: only apps/zgx/src/chat.rs tests | template? | A |
| Seam drag past a limit bounces | crates/ui/src/shell.rs:11330 | MISSING | Searched `bounce`: only debounce and comments | template? | A |
| Panel open and close motion with layout held | crates/ui/src/shell/panel_layout.rs:10 | HAVE | apps/zgx/ui/screens/shell/page.luau:870 "Which hold stands: the panel's glide's" | - | A |

### Split panes

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chats side by side (gpui a pair; zgx tree up to 6, rows and columns) | crates/ui/src/shell/split.rs:23 | HAVE | apps/zgx/ui/screens/shell/split.luau:41 `M.MAX = 6`, :366 `function M.drop`; zgx does more | - | C |
| Drag a sidebar row to a pane's edge to split | crates/ui/src/shell/split.rs:824 | HAVE | apps/zgx/ui/screens/shell/split.luau:457 `type(payload.session)`, apps/zgx/ui/screens/shell/page.luau:1184 `local function zone`, :1195 `splits.can_take(d)` | - | C |
| Drop verdicts: beside selected, replace a side, flip a member, drop on canvas just opens | crates/ui/src/shell/split.rs:168 | PARTIAL | apps/zgx/ui/screens/shell/split.luau:366 moves or inserts; no replace or flip since it grows the tree; off a session `focused` is nil so nothing happens, no open | template? | C |
| Drop zones while dragging: halves stop above the composer so a drop there mentions | crates/ui/src/shell/split.rs:553 | HAVE | apps/zgx/ui/screens/shell/page.luau:1525 "Its middle is left to the chat page", :1527 `local function landing` | - | C |
| "Add left split" and "Add right split" cards sliding in from the edges, dashed rule, grow when lifted, wider under pointer, dim when inert | crates/ui/src/shell/split.rs:916 | MISSING | zgx lights the half instead: apps/zgx/ui/screens/shell/page.luau:1550 `bg = "$zeron.inset.drop"`. Searched `Add left`, `split_card`: empty | template? | C |
| Inert drag (lone selected, draft, terminal) dims the zones | crates/ui/src/shell/split.rs:788 | PARTIAL | apps/zgx/ui/screens/shell/page.luau:1195 `d ~= id and splits.can_take(d)` shows no zone for those; no dim state | template? | C |
| Pane head: brand, title, close, 32 tall | crates/ui/src/shell/split.rs:631 | HAVE | apps/zgx/ui/screens/shell/page.luau:1431 `local head = ui.row {`, `pane_title` with `ds.Mark`, :1489 `label = "Close pane"` | - | C |
| Split glyph in the head: accent on focused, click focuses the other | crates/ui/src/shell/split.rs:689 | PARTIAL | Click on head or card focuses: apps/zgx/ui/screens/shell/page.luau:1353 `on_press`; no glyph | template? | C |
| Focus: click a pane focuses it, composer press hands the keyboard | crates/ui/src/shell/split.rs:680 | HAVE | apps/zgx/ui/screens/shell/page.luau:1353 `on_press`, :1361 `chat_shared.focus:add(1)`; zgx also dims the unfocused pane | - | C |
| Secondary pane has its own live transcript and composer | crates/ui/src/shell/split.rs:766 | HAVE | apps/zgx/ui/screens/shell/page.luau:1395 `data = { split = true, focused = focused }` through LaneTab; only the window's composer types, unfocused shows the draft | - | C |
| Close the focused pane: partner takes the column; close the other: pair dissolves | crates/ui/src/shell/split.rs:620 | HAVE | apps/zgx/ui/screens/shell/split.luau:400 `function M.close`, neighbour focused at :421; also Cmd+W at apps/zgx/ui/screens/shell/init.luau:159 | - | C |
| Seam drag resizes panes | crates/ui/src/shell.rs:8101 | MISSING | apps/zgx/ui/screens/shell/split.luau:9 "each of a node's parts as large as the others"; no ratio in `Node` | template? | C |
| Size veil W by H badge on each pane while the seam is held | crates/ui/src/shell/split.rs:565 | MISSING | No seam drag; searched `veil` in apps/zgx/ui/screens/shell/page.luau: none on split | template? | C |
| Persistence: split comes back when a member is opened; pair across launches | crates/ui/src/shell/split.rs:449 | HAVE | apps/zgx/ui/screens/shell/split.luau:53 `ui.persist("inset_split_trees"`, :315 `M.shown` from the focused chat | - | C |
| Member archived or deleted dissolves the pair | crates/ui/src/shell/split.rs:471 | PARTIAL | apps/zgx/ui/screens/shell/split.luau:330 drops deleted members; :293 "archived ones stay" | template? | C |
| Draft member: drop on a draft canvas splits, survives promotion | crates/ui/src/shell/split.rs:449 | MISSING | apps/zgx/ui/screens/shell/split.luau:310 `M.focused` only from `c.name == "session"`; drafts are not members | template? | C |
| Sidebar pair card: "Split" caption, close on hover, both rows joined | crates/ui/src/shell/split.rs:241 | PARTIAL | apps/zgx/ui/ds/sidebar.luau:63 `local function in_split` makes rows strong only; no card, no caption, no close | template? | C |
| Open a sidechat from a split pane's composer | crates/ui/src/shell/split.rs:389 | HAVE | gpui ignores the event and nothing opens. apps/zgx/ui/screens/shell/page.luau:1373 a pane focuses first, so slash commands run in the window's composer and open in the panel beside it; zgx does more | - | B |
| Task Center and PR chat panes reuse pane composer events | crates/ui/src/shell/split.rs:370 | MISSING | No Task Center; PR plugin has no chat dock. Other regions | core? | C |

### Chat drop zones

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Drop files from outside anywhere on the chat attaches | crates/ui/src/shell/chat_dropzone.rs:18 | HAVE | apps/zgx/ui/screens/chat/shared.luau:386 `function M.drop_zone`, `on_file_drop`; same on split panes apps/zgx/ui/screens/shell/page.luau:1277, focusing an unfocused pane first | - | A |
| Drop from the files pane attaches | crates/ui/src/shell/chat_dropzone.rs:24 | HAVE | apps/zgx/ui/screens/chat/shared.luau:377 `local function workspace_paths`, `M.add_to_chat(paths, payload.root)` | - | A |
| Drag a file's panel tab onto the chat attaches | crates/ui/src/shell/chat_dropzone.rs:42 | MISSING | apps/zgx/ui/screens/panel/init.luau:891 payload is `{ panel_tab = id }` with no `paths`; apps/zgx/ui/screens/chat/shared.luau:378 requires `payload.paths` | template? | A |
| "Drop to attach" scrim overlay | crates/ui/src/shell/chat_dropzone.rs:52 | HAVE | apps/zgx/ui/ds/drop_overlay.luau imported at apps/zgx/ui/screens/shell/page.luau:29, used at :1417 and the chat page | - | A |
| Session dragged onto a chat becomes a thread mention, "Drop to mention", row slides home | crates/ui/src/shell/chat_dropzone.rs:32 | HAVE | apps/zgx/ui/screens/chat/shared.luau:352 `function M.mention_chat`, apps/zgx/ui/screens/shell/page.luau:1428 `chat.composer.drop_to_mention` | - | A |

### App updates

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Update button label on chrome: "Update available - vX", "Downloading vX...", "Update ready - restart to apply", "Update failed: ...", "Restarting..." | crates/ui/src/app_update.rs:547 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:175 same states in Settings only; the chrome chip apps/zgx/ui/screens/engine/update.luau:128 is for a stale engine | core? | - |
| Advisory labels: "run `zeron update`", "download from GitHub", dismissable per version | crates/ui/src/app_update.rs:581 | PARTIAL | apps/zgx/ui/screens/settings/about.luau `unmanaged` line in `describe`; nothing on chrome, no dismiss | core? | - |
| Glyph Available: accent circle with download arrow | crates/ui/src/shell/update_glyph.rs:118 | MISSING | apps/zgx/ui/screens/engine/update.luau has an arrow chip for a stale engine only; searched `update_glyph`, `falling_arrow`: empty | template? | - |
| Glyph Downloading: tray, falling arrow loop, orbiting arc | crates/ui/src/shell/update_glyph.rs:120 | MISSING | Same search, empty | template? | - |
| Glyph Ready: pop scale, check then rotate-in restart icon, pulsing halos | crates/ui/src/shell/update_glyph.rs:129 | MISSING | Same search, empty | template? | - |
| Glyph Failed: red fill, click retries | crates/ui/src/shell.rs:15703 | MISSING | Same search, empty | template? | - |
| Check for Updates menu item | crates/ui/src/app_update.rs:597 | MISSING | Searched `check for updates`, `check_for_updates` in apps/zgx/src/menu_bar.rs, apps/zgx/src/main.rs, apps/zgx/ui/screens/shell: empty | core? | - |
| Update dialog: Checking with Cancel | crates/ui/src/shell.rs:15802 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:178 `s("checking")` inline, no dialog | core? | - |
| Update dialog: Couldn't check, Close, Try again | crates/ui/src/shell.rs:15807 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:193 `s("couldnt_check")` inline | core? | - |
| Update dialog: up to date, can't be installed yet | crates/ui/src/shell.rs:15816 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:191 `s("held"`, `up_to_date` inline | core? | - |
| Update dialog: available, Later or Download; Stable switch title; blocker with Open download page | crates/ui/src/shell.rs:15845 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:197 `available_stable`; `blocker` field in the host value; inline only | core? | - |
| Update dialog: Downloading with Hide, keep working line | crates/ui/src/shell.rs:15853 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:181 `s("downloading"` inline | core? | - |
| Update dialog: Ready, Later or Restart to update, install-on-quit wording | crates/ui/src/shell.rs:15859 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:183 `s("ready"` with restart action, inline | core? | - |
| Update dialog: Failed; Managed; source build can't update itself | crates/ui/src/shell.rs:15872 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:185 `s("download_failed"`, `unmanaged` inline | core? | - |
| Restart swaps and relaunches, install on quit | crates/ui/src/shell.rs:15773 | HAVE | apps/zgx/ui/screens/settings/about.luau:143 `host.call("about.apply")`, apps/zgx/src/about.rs:246 `fn install_on_quit` | - | - |
| Settings page Updates as its own section with "Update everything" header button | crates/ui/src/shell/settings_updates.rs:43 | MISSING | Searched `update_all`, `update all`, `update everything`: empty; zgx page is About & updates | core? | - |
| This Mac section: version row with state line, action | crates/ui/src/shell/settings_updates.rs:101 | HAVE | apps/zgx/ui/screens/settings/about.luau:167 `function M.describe`, updates section at :324 | - | - |
| Automatic updates switch, "Set by ZERON_AUTO_UPDATE" note | crates/ui/src/shell/settings_updates.rs:174 | PARTIAL | apps/zgx/src/about.rs:106 `automatic: bool` from env; no switch in about.luau (searched `automatic`) | core? | - |
| Agent CLIs section: per-harness row, status line, update policy select, Update | crates/ui/src/shell/settings_updates.rs:350 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:306 `on_update`, `update_policy` on each provider card; not gathered in one list | core? | O |
| Agent CLIs Update all, empty line "No agent CLI updates to show" | crates/ui/src/shell/settings_updates.rs:304 | MISSING | Searched `update_all`, `Update all`: empty | core? | O |
| Devices section: each machine with version, Online or Offline, "Up to date", "Update on that device", "Version unknown", "No paired devices." | crates/ui/src/shell/settings_updates.rs:519 | PARTIAL | apps/zgx/ui/screens/settings/devices.luau:40 `v{d.version}` shows version; no update status | core? | - |

### Sounds and haptics

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chime on run done, on input requested, on run failed | crates/ui/src/sound.rs:34 | HAVE | apps/zgx/ui/screens/settings/chimes.luau:51 `host.invoke("sound.play", ring)`, apps/zgx/src/settings.rs:282 with the same wav names | - | - |
| One chime for many at once, attention gate coalesces | crates/ui/src/sound.rs:372 | HAVE | apps/zgx/ui/screens/settings/chimes.luau:42 "One chime for many at once: the most urgent" | - | - |
| Connectivity lost or reconnecting plays attention, banner "Your device is offline" | crates/ui/src/shell.rs:5059 | MISSING | apps/zgx/ui/screens/settings/chimes.luau rings from chat status only; searched `connectivity`, `offline` there: none | core? | - |
| Voice start and stop chime | crates/ui/src/sound.rs:56 | MISSING | Searched `voice`; no voice in zgx | engine? | D |
| Appshot capture sound | crates/ui/src/sound.rs:66 | HAVE | apps/zgx/src/appshots/mod.rs:524 `play_sound();`, setting in apps/zgx/ui/screens/settings/appshots.luau | - | A |
| Computer-use click "Tink" | crates/ui/src/sound.rs:78 | MISSING | Searched `Tink`, `computer_click`, `play_click`: only a working word in apps/zgx/ui/ds/working.luau | engine? | B |
| Haptic on effort slider detent | crates/ui/src/pickers/compact.rs:815 | HAVE | apps/zgx/ui/ds/effort_slider.luau:194 `pcall(ui.invoke, "haptic.step")`, apps/zgx/src/haptics.rs:13 | - | A |

### Coverage notes

- crates/ui/src/edge_fade.rs: helper, row under Window frame; no other visible surface.
- crates/ui/src/frost.rs and crates/ui/src/glass.rs: helpers with rows under Window frame.
- crates/ui/src/rounded_clip.rs: paint helper clipping scrolled content to a card's corners, no surface of its own. zgx uses `overflow = "hidden"` with `rounded`.
- crates/ui/src/surface_chrome.rs: shared metrics and `tab_frame` for the panel strip and PR tabs; right-side and pr-git regions own those surfaces.
- crates/ui/src/swipe.rs: tracking state machine, rows under Navigation; `wheel_layer` and the watchdog have no surface. `ZERON_OPEN_DIALOG=swipe` at crates/ui/src/shell/swipe_nav.rs:94 is a capture knob, not a surface.
- crates/ui/src/shell/panel_layout.rs: rows under Navigation; width math otherwise.
- crates/ui/src/roll_text.rs: row under Window frame; its uses in chips belong to their regions.
- crates/ui/src/haptics.rs: rows under Navigation and Sounds.
- apps/zgx/ui/ds/tabs.luau: looked at; an underline or pill tabs component for sections of a page or panel, not a chat strip, so no row cites it. The panel strip is its own code in apps/zgx/ui/screens/panel/init.luau.
- crates/ui/src/rail.rs tick math and crates/ui/src/supervisor/rail.rs mission rows: rows here cover what shows; the transcript and tasks-supervisor regions own the rest.
- zgx-only things not in the tables because they start from zgx, so a template must not lose them: `#titlebar-actions` and its island (apps/zgx/ui/ds/title_bar.luau:238), session details toggle (apps/zgx/ui/screens/shell/title_bar.luau:86), pane head drag (apps/zgx/ui/screens/shell/page.luau:1459), stale engine chip (apps/zgx/ui/screens/engine/update.luau:128), Get beta updates (apps/zgx/ui/screens/settings/about.luau:160), panel tab groups (apps/zgx/ui/screens/panel/init.luau:64).
- Earlier inventory rows mapped: rail and frame Off/Dark/Glass, title bar, chat tabs, swipe, split, terminal dock and `term:`, wallpaper behind open chat, frost, sounds, haptics, stale engine chip, About. Its "Co" on glass and frost is narrowed here: only the frosted switch and menu glass exist.
- Not run, per the brief: every UNSURE names its settling test. Windows and Linux caption rows are read from code only. zgx's `ui.router` and `window_drag` live in the zgx framework, whose source is outside the search scope, so Cmd+[ and double-click zoom stay UNSURE.
- Other regions: crates/ui/src/shell/device_tabs.rs:132 is in no `_files-*.txt`, so it has one row here and needs an owner. Triage tray detail crates/ui/src/shell/triage.rs:583 (composer-pills). Sidebar view options menu crates/ui/src/shell/spaces.rs:5898 (sidebar). Right tab strip crates/ui/src/shell.rs:18771 and its header (right-side). Handoff button crates/ui/src/shell/handoff.rs:57 (transcript). Tasks and tree view switches crates/ui/src/shell/tabs.rs:2379 (tasks-supervisor). Voice stage crates/ui/src/shell/voice_stage.rs:130 and Help menu crates/ui/src/shell/whats_new.rs:388 have rail rows here only. Terminal panel crates/ui/src/terminal (right-side). Notification banners "Run finished", "Waiting on your input", "Run failed" at crates/ui/src/shell.rs:5044 (settings notifications). Sidebar hover peek crates/ui/src/shell/sidebar_peek.rs (sidebar). Quick capture global bar crates/ui/src/quick_capture.rs:34 and its toast :964 (tasks-supervisor; rail entry only here).
