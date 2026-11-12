# gpui Zeron vs zgx: surface checklist

Walked from `crates/ui/src` outward, region by region, against `apps/zgx` as of 2026-11-05 (main moved from `a78222b52` to `263a9bb18` during the walk, working tree included). Code only: nothing was built or run. Line numbers can drift a few lines in files a peer is editing.

Verdicts: HAVE (same function, wired into the real app), PARTIAL (the row says what differs), MISSING (the row names what was searched), UNSURE (needs a run, the row says what would settle it). Landing is a guess: `plugin?`, `template?`, `core?` (Luau plus a host call on RPC that exists), `engine?` (new RPC, or a native host that lives only in `crates/ui` today). Usage is the group from `thread-usage-report.md`: A daily, B real not daily, C mostly built, D ritual or unused, O other named, `-` not named there.

| Region | HAVE | PARTIAL | MISSING | UNSURE | Rows |
|---|---|---|---|---|---|
| Frame | 40 | 43 | 118 | 7 | 208 |
| Sidebar | 102 | 40 | 83 | 8 | 233 |
| New chat and pages | 46 | 50 | 185 | 8 | 289 |
| Transcript | 135 | 63 | 35 | 4 | 237 |
| Annotations | 93 | 23 | 20 | 0 | 136 |
| Composer | 95 | 58 | 173 | 4 | 330 |
| Model picker | 36 | 40 | 103 | 4 | 183 |
| Right side | 98 | 45 | 73 | 5 | 221 |
| PR and Git | 102 | 66 | 93 | 3 | 264 |
| Tasks, Supervisor, Inbox | 43 | 29 | 190 | 0 | 262 |
| Settings | 102 | 65 | 175 | 1 | 343 |
| Palette | 108 | 47 | 69 | 12 | 236 |
| Native hosts | 25 | 29 | 119 | 2 | 175 |
| **Total** | **1025** | **598** | **1436** | **58** | **3117** |

Counts are rows, not features, and the grain is one thing a person can see or do. 148 rows cite the same gpui line as a row in another region, where two regions meet (composer pills, footer pickers, shortcuts); same-line verdict conflicts were reconciled, see Verification. 13 rows have no gpui location: zgx-only behaviour noted beside its gpui neighbour.

## Daily use: what zgx lacks

From usage group A only, MISSING or PARTIAL, in the report's order. Each item names the table to read.

1. **Threads across chats.** U21: `@` lists threads; Started thread, Message to/from, peer From rows, delegate chips with route badge and limit card, wake rows, child tabs with Open parent are built (Transcript > User message row, Sub-agent rows; Composer > At menu, Side chats). Left: the route badge's popover, open-by-label has no zgx door (no tray), looks on the Mac (U21-M1 to M6). Palette rows do not drag into a composer (Palette > card).
2. **`html_render`, mockups, live preview.** U23: the card, the dev server card, the sheet, the "Open in" cards and option picks into the composer's tray are built over the host moved to zeron_proto (Transcript > HTML cards). Left: the page live in WKWebView and the looks (U23-M1 to M8), the per-app chooser, the `html_preview` host (the agent's screenshots: not in U23).
3. **Attachments and quotes.** Images are 40-high chips, not 120 px tiles, long paste is drawn in `ds/` but no screen passes `on_paste_text`, so it lands as plain text; no pasted-text viewer (Composer > Attachments).
4. **Text annotations.** U22: Zeron's pill (Add to chat, Ask in side chat), comment input, numbered badges and tips, the composer's one chip and card, Zeron's delivery block read back as badges, and the Markdown preview are built (Annotations). Left: looks on the Mac (U22-M1 to M7), the wash by words not range, the anchor scaled on a rewrap rather than a text range, the pinned tip let go by a press only, no mic.
5. **Compaction and context.** Every compaction row is MISSING (Transcript > Compaction): `apps/zgx/src/chat.rs:2558` keeps only `switch` among system entries, so they are dropped, not drawn differently. Also `/compact`, Compact context button and resume card (Composer > Slash menu, Footer, Notices), Settings > Compaction and Lab, per-chat context in the picker.
6. **Model picker context card.** "Long context", 200K chip, 300K to 1M slider, "1M window · compacts at ~567K", "Switching to 200K compacts this chat (~202K in use)" are all MISSING; zgx shows two generic option rows, "Context Window" and "Auto-compact" (Model picker > Context row). Also no Cmd+digit, compact and full toggle, tooltips, row blurbs (Model picker > Tabs, Compact versus full).
7. **Agent profiles.** Split chip, drift dot, profiles card, edit page, Settings page, zero of it (Model picker > Profile half, Profiles card, Saving; Settings > Agent profiles).
8. **Pills and tray.** The pill row, sub-agent pill, `N Working` pill, roster, drill-in, cross-thread `? N Waiting` card and Cmd+I tray are MISSING; zgx's "Running N" tray lists shells only (Composer > Pill row, Roster, Answer pill; Frame > Title bar).
9. **tok/s and session statistics.** Working-row `· N tok/s`, the stats chip, cache TTL and the whole popover (Session cost and Session statistics, every number) are MISSING. The ring is there without its percent label or compact actions (Composer > Working row, Footer).
10. **Title bar tabs.** No chat tabs at all: strip, status glyphs, close rules, drag out, worktree badge. Tabs exist only in the side panel (Frame > Title bar tab strip). Ctrl+Tab overlay switcher MISSING (Frame > Navigation).
11. **App rail.** MISSING, along with the message tick rail in the transcript. `view.rail` in zgx is a different floating strip, off (Frame > App rail).
12. **Sidebar.** Drafts section, hover peek, Pin on hover, worktree and merged badges, diff counts, elapsed timer, background work label, send-truth states and most hover card lines are MISSING (Sidebar > Drafts, Session row, Hover card, Collapsed).
13. **New project picker.** Done in U13 (`u13-report.md`); left: no optimistic row, real Finder drag for Reina's hand (Sidebar > New project picker).
14. **Sub-agents in the transcript.** Spawn card, delegate chip, route badge and popover (Transcript > Sub-agent rows; Sidebar > Message badges).
15. **Wallpaper, frame, glass.** Window frame, Frame shade and blur, Frame sidebar, Sidebar blend, artwork behind an open chat, inset card, glass tint: all MISSING. Wallpaper exists only on New chat (Frame > Window frame; Settings > Appearance).
16. **Composer controls.** Shift+Tab plan and Start plan, access filtered by harness, session branch popover and worktree move, `Cmd+V` from parked focus (type to focus itself is PARTIAL), steer notice, queue "Sends after compaction" (Composer > Controls, Queue, Task completions).
17. **Persisted drafts.** Drafts do not survive a relaunch (Composer > Drafts).
18. **File links in replies.** Inline code naming a file does not become a link; no file row (Transcript > Markdown).

## Recent fork work: What's New 0.2.137

Entry-level verdicts summarised from the rows named.

| What's New entry | Verdict | zgx today | Rows |
|---|---|---|---|
| Comment on any text in a reply | PARTIAL | U22: Zeron's pill, comment input, badges, chip and card, Ask in side chat, the Markdown pane, Zeron's delivery. Looks on the Mac (U22-M1 to M7) | Annotations |
| All your agents' skills on one page | MISSING | Only `$` in the composer; a picked skill is accent text, not a pill | New chat and pages > Skills |
| Threads follow the worktree their agent moves to | PARTIAL | Footer shows project and branch with a worktree glyph, no folder name. No ahead or merged badge, no move, no `· removed` | Composer > Controls; Sidebar > Session row; Frame > tab strip |
| Menus in every task input, tasks that wait on each other | PARTIAL | U26: Tasks, Inbox, card and quick capture built (trimmed); a row says Blocked by or Depends on; no @ $ / menus in task inputs, no @ task becoming a dependency | Tasks, Supervisor, Inbox |
| See your running dev server in the chat | MISSING | Ports list and a browser tab in the panel, no card in the chat | Transcript > HTML cards; Right side > Browser |
| Let your artwork run under the tab bar and rail | MISSING | No frame, no rail, no tab bar | Frame > Window frame; Settings > Appearance |
| New project picker with pins and New folder | HAVE | U13. Left: no optimistic row | Sidebar > New project picker |
| Upstream: Cursor in your usage | PARTIAL | Settings > Usage exists (`8f270d149`). Neither app has Cursor token rows (`crates/proto/src/usage.rs:59`). Ring following the model not compared | New chat and pages > Usage |
| Upstream: quieter PR watches, tools for themes and plugins | PARTIAL | Plugins and Themes pages exist. Settings > Tools, which turns those tools off, is MISSING | Settings > Tools |
| Settings as a sidebar tree | PARTIAL | Flat list with headings. Search shows the path and reaches the row. No groups or guide line | Settings > Settings shell |
| Compaction page, Lab page | PARTIAL | U20: Compaction page built (Settings > Compaction); Lab not (out of U20) | Settings > Compaction, Lab |
| Limited agent key, "Agents use the full token" | MISSING | Switch absent. The key itself is engine behaviour | Settings > Lab |
| Very large image opens downscaled | UNSURE | Needs a 10000 px image in a reply | Transcript > Images |
| 120 px image previews in the composer | PARTIAL | A 40-high chip with a 56 thumb, not a 120 preview | Composer > Attachments |
| Dark to System follows the OS | UNSURE | Scheme control exists; the follow-up path needs a run | Settings > Appearance |
| Compaction queued no longer stalls, divider stays whole | HAVE | U20: the wait row from the session's plan; Luau `the queued divider stays whole…`, falsified | Transcript > Compaction |
| Home under New chat is one panel | MISSING | Slot and first-project state only | New chat and pages > Home |
| Titlebar pill, tray with Ask Supervisor | MISSING | No pill, no tray | Frame > Title bar; Composer > Side chats, tray rows |
| Quick capture puts extra text in notes | MISSING | No Quick capture | Tasks, Supervisor, Inbox > Quick capture |
| iPhone `@` pick fix | n/a | iOS is not zgx | not walked |

## Findings worth reading first

- **One fix point for many rows.** `apps/zgx/src/chat.rs:2558` drops every system entry except a harness switch, and `:2758` drops reply parts that are not text, reasoning, tool, image, visual or error. Compaction rows, dividers, fork markers, Claude cards and settled question records all die there.
- **`ENGINE_METHODS` gates Settings.** `apps/zgx/src/settings.rs:88` is the host's allowlist. The RPCs for Tools, Routing, Code review, Compaction and the like exist on the engine but are not on it, so these pages are `core?`, not `template?`.
- **`ds/` components that no screen passes data to.** Long paste, Stop all, dismiss todos, failed-upload Retry, dictation. They look present and are not. This is the trap in the earlier inventory.
- **Tool rows read "Used" plus `server.tool`** (`apps/zgx/src/chat.rs:3161`), and an opened MCP row prints the input as JSON (`call_text` at `:3234`), including a computer tool's typed text, which gpui withholds as a possible credential (`crates/ui/src/transcript.rs:1117`).
- **Edit menu has only Find** (`apps/zgx/ui/screens/shell/keys.luau:60`). Whether Cmd+C and Cmd+V in web pages and terminals still work needs a run (Palette > Keyboard shortcuts, UNSURE).
- **zgx is ahead in places.** Split holds up to 6 in a tree, pane heads drag; Find in chat, private text, plugins, templates, themes, members, zh-Hans. A port should not lose them.
- **Chat / Work toggle is already gone from gpui** (`d150555a1`; a search for it in `crates/ui/src` now finds only `ChatWorkTree`). Do not port it.
- **What the owner's wording and the code disagree on:** "Cmd+1..6" is Cmd+1..9 and only on the full picker; "stays highlighted" is a wash only while the comment input is open; the Supervisor holds a picker but never draws it.

## Landing notes

Plugins place at named selectors, and the picker's insides and new transcript row kinds have none. Luau cannot call RPC directly. So most gaps are `core?`. `engine?` mostly means moving a native host out of `crates/ui` rather than adding RPC: Computer use, Device panel, Voice, `html_render` preview. zgx depends on neither `zeron-ui` nor `zeron-engine` (`apps/zgx/Cargo.toml`), and `zeron-ui` cannot be a dependency without gpui. The plugin layer does exist on the fork's engine (`crates/rpc/src/lib.rs:686`, `:831`), so Git and GitHub via plugin stand.

## Window frame, app rail, title bar and tabs, navigation, split

### App rail

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rail column itself: 46 wide, always there beside the sidebar, runs title bar to window foot | crates/ui/src/shell.rs:16106 | HAVE | U9: apps/zgx/ui/screens/shell/rail.luau `M.Rail`, `#app-rail 0,0 46x949`, hook in screens/shell/init.luau inside `#shell-chats`; shots/u9-side-sidebar-dark.png | core | A |
| Rail stays when the sidebar collapses and while Settings shows (no collapsed state of its own) | crates/ui/src/shell.rs:11339 | HAVE | U9: `#app-rail` beside `#shell-sidebar 46,0 0x949` and beside `#shell-settings`; tests/app_rail.test.luau; shots/u9-side-collapsed-*.png, u9-side-settings-*.png | core | A |
| Rail entry order: New chat, Inbox, Tasks, Quick capture, Skills, Pull requests, spacer, usage ring, voice, Help, update, Settings | crates/ui/src/app_rail.rs:40 | PARTIAL | U9: one list, `entries` in apps/zgx/ui/screens/shell/rail.luau `M.Rail`: New chat, Pull requests, spacer, ring, Help, update, Settings. Inbox, Tasks, Quick capture, Skills and Voice join it with their pages, each one row | core | A |
| Button look: 34 square, hover wash, active wash and bright glyph, focus ring | crates/ui/src/app_rail.rs:80 | HAVE | U9: `RailButton` in apps/zgx/ui/screens/shell/rail.luau: 34 square, wash and ink ease 150 ms (gpui HOVER_FADE), held while lit, zgx focus ring; shots/u9-zgx-focus-ring.png; u9-report frames | core | A |
| New chat entry with tooltip "New chat - shortcut" | crates/ui/src/app_rail.rs:42 | HAVE | U9: `#rail-new-chat`, tooltip "New chat · ⌘N" from keys.combo, so a rebind follows; sidebar row removed | core | A |
| New chat active state on the empty canvas | crates/ui/src/shell.rs:15970 | HAVE | U9: lit while `route.current.name == "home"`; shots/u9-zgx-newchat-lit-dark.png | core | A |
| Inbox entry (bell, opens Inbox route) | crates/ui/src/app_rail.rs:48 | MISSING | `Inbox` matches only internal structs in apps/zgx/src/engine/rpc.rs and apps/zgx/src/plugins/mod.rs; apps/zgx/ui/screens/shell/route.luau has no such route | core? | C |
| Tasks entry (opens Tasks, active on Tasks and Task Center) | crates/ui/src/app_rail.rs:54 | MISSING | Searched `createTask`, `WatchTasks`, `quick.?capture`: empty | core? | C |
| Tasks unseen badge (accent count, 99+ cap, from captures not yet seen) | crates/ui/src/app_rail.rs:115 | MISSING | Depends on Tasks and quick capture, both absent | core? | C |
| Quick capture entry: `+` under Tasks, tooltip "Quick capture to Tasks", toggles a popover | crates/ui/src/shell/quick_capture.rs:331 | MISSING | Searched `quick.?capture`, `capture_task`: empty | core? | C |
| Quick capture popover: input "New idea...  Enter to save", "To do - project" line, Esc close hint, list of just-added ideas, @ and $ completions | crates/ui/src/shell/quick_capture.rs:416 | MISSING | Same search, empty; zgx has no tasks to add to | core? | C |
| Skills entry (opens Skills page) | crates/ui/src/app_rail.rs:60 | MISSING | Inventory and fresh search: no Skills route in apps/zgx/ui/screens/shell/route.luau, only `$` picks in apps/zgx/ui/screens/chat/invocations.luau | core? | B |
| Pull requests entry | crates/ui/src/app_rail.rs:66 | HAVE | U9: `#open-pull-requests` opens `/plugin/github/pulls`, gone with `plugins.pages` empty; its sidebar row filtered by `rail.sidebar_pages` | core + plugin page | C |
| Usage ring: tightest window across accounts, brand glyph inside, tone by level | crates/ui/src/app_rail.rs:184 | HAVE | U27c: built only while the Usage built-in is on (Settings → Plugins, screens/plugins/builtins), its limits watch with it; Luau builtins `each switch off…` (falsified: ring always built), Linux Dev: gone and back with no reload. U9: `#rail-usage` from `agents.on_device[""]`, active accounts with windows, mark inside, ink `context_usage.usage_ink`. Dead edge reports no accounts: data states proven by `set` on the named state | core | B |
| Ring hot state: full red with `!` badge at limit or a limit-resume pending | crates/ui/src/shell.rs:16186 | PARTIAL | U9: full red with `!` at a 100% window (`#rail-usage-limit`). Missing: a limit-resume pending, no Luau surface for `limit_resumes` | core; host for limit_resumes | B |
| Ring aria and tooltip: "Loading usage...", "No plan usage reported", "Usage: limit reached", "Usage: name - windows" | crates/ui/src/app_rail.rs:154 | HAVE | U9: four labels on `#rail-usage`, `ring_label`. "Loading" = `on_device[""]` absent, no loading flag exists | core | B |
| Ring hover card: per account brand, plan, email, each window bar and percent, "Resets in", "Limit reached", error line, "used - updated X ago" | crates/ui/src/app_rail.rs:479 | PARTIAL | U9: `#rail-usage-hover-card`: brand, plan, email (PrivateText), each window bar and percent, Limit reached, error line. Missing: per-window resets and `usageFetchedAt`, not sent by src/agents.rs `device_accounts_value`, so no "Resets in" or "updated X ago" | core; host for two fields | B |
| Ring hover card footer "Click the ring for the Usage page", refreshes accounts on hover, bridges the gutter so the card stays under the pointer | crates/ui/src/shell.rs:16152 | HAVE | U9: footer text, `agents.refresh_device("")` on hover, `tooltip_interactive` holds it under the pointer; tree proof in u9-report | core | B |
| Ring click opens Usage page | crates/ui/src/shell.rs:16240 | HAVE | U9: `route.settings("usage")`, lit on that page | core | B |
| Voice trigger, offered only with Codex on this device, live orb in the button | crates/ui/src/shell/voice_stage.rs:130 | MISSING | Searched `voice`, `dictat`: only tokens and apps/zgx/src/sessions.rs:81 hiding orchestrator chats | engine? | D |
| Help button and menu: Docs, What's New, Keyboard shortcuts, Star Zeron on GitHub, Agent updates | crates/ui/src/shell/whats_new.rs:388 | PARTIAL | U9: `#rail-help` popover: Keyboard shortcuts, Star Zeron on GitHub; click outside and Esc close. Docs, What's New, Agent updates come with their pages. Star banner removed from the sidebar | core | D |
| Update button in the rail: tooltip is the strip label, click does strip action | crates/ui/src/shell.rs:15695 | PARTIAL | U9: `#update-rail-button` from `update.which()`/`update.restart`: engine kinds "ours" and "theirs". "old" stays at the sidebar foot. App updates stay in Settings: no Luau strip state like gpui `AppUpdate::strip` | core; app updates later | - |
| Settings entry: toggle, aria "Close settings" while open, tooltip with shortcut | crates/ui/src/shell.rs:16071 | HAVE | U9: `#settings-trigger` toggles, label "Close settings" while open, tooltip with key; sidebar and settings-nav gears removed | core | A |
| Rail wash follows inset tones or glass hover | crates/ui/src/shell.rs:16097 | HAVE | U9: `$hover` over the window tone, inside `#shell` so the theme and glass carry; frame styles are U10 | core | A |
| Message rail in transcript: tick per prompt, active tick, in-view lit, hover grows tick, click scrolls, hidden below 2 prompts or 768 wide | crates/ui/src/rail.rs:706 | MISSING | Searched `minimap`, `prompt_rail`, `message_rail`, `tick` in apps/zgx/ui/screens/chat, apps/zgx/ui/ds/transcript.luau: only unrelated hits; apps/zgx/ui/ds/transcript.luau:1736 `Rail` is the scrollbar. Transcript region owns detail | template? | A |
| Message rail hover preview card: "Message from" sender, prompt clamp 3, reply clamp 4 | crates/ui/src/rail.rs:860 | MISSING | Same search, empty | template? | A |
| Message rail scrolls its ticks when too long, follows what is lit | crates/ui/src/rail.rs:191 | MISSING | Same search, empty | template? | A |
| Supervisor page rail: Full 384, Narrow 300, Strip 52 by window width | crates/ui/src/supervisor/rail.rs:11 | MISSING | Searched `Supervisor`, `WatchSupervisor`: only engine connection code (trap). Tasks-supervisor region owns detail | core? | C |
| Supervisor rail collapse and expand buttons "Collapse the tasks rail", "Show tasks" | crates/ui/src/supervisor/rail.rs:154 | MISSING | Same search, empty | core? | C |
| Supervisor rail strip: status dot tooltip "Watching N trees", mission rings with title tooltip and open count | crates/ui/src/supervisor/rail.rs:299 | MISSING | Same search, empty | core? | C |
| Supervisor rail sections: "Trees - N", "Done today - N", per-mission "Watched by the Supervisor", "Not watched", "Watch title" | crates/ui/src/supervisor/rail.rs:375 | MISSING | Same search, empty | core? | C |

### Window frame and surfaces

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Inset card setting: sidebar and content held in one rounded card, on or off | crates/ui/src/settings/appearance.rs:4645 | HAVE | U10: switch, apps/zgx/ui/ds/look.luau `inset_card` | - | A |
| Window frame style chips Off, Dark, Glass, with description line per choice | crates/ui/src/settings/appearance.rs:1375 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau `choice`, description per choice | - | A |
| Frame painted: artwork runs under tab bar, rail, sidebar, darkened (Dark) or blurred and darkened (Glass) | crates/ui/src/chat_background.rs:115 | HAVE | U10: apps/zgx/ui/screens/shell/frame.luau `framed_view`; shots u10-sbs-*; baked blur, not a backdrop blur | - | A |
| Frame shade slider, percent value | crates/ui/src/settings/appearance.rs:1481 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau, apps/zgx/ui/screens/shell/frame.luau | - | A |
| Frame blur slider, px value, shown only on Glass | crates/ui/src/settings/appearance.rs:1496 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau, shown on Glass only; ui/tests/appearance_frame.test.luau | - | A |
| Frame sidebar chips Plain, Darker, Glass with description | crates/ui/src/settings/appearance.rs:1438 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau, apps/zgx/ui/screens/shell/frame.luau | - | A |
| Sidebar blend chips Whole frame, Fade, hidden on Plain, fade over the tab bar start | crates/ui/src/settings/appearance.rs:1459 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau hidden on Plain, apps/zgx/ui/screens/shell/frame.luau `fade_x` 260 | - | A |
| Card lifted with a shadow and stronger edge while framed | crates/ui/src/shell.rs:16331 | HAVE | U10: page.luau `CARD_LIFT`, tokens `zeron.inset.framed_edge`, `framed_bg` | - | A |
| Seam hairline in the title bar at the sidebar's edge, fades with it, gone while framed | crates/ui/src/shell.rs:11542 | HAVE | U10: page.luau `#title-seam`, opacity tween, hidden framed or collapsed | - | A |
| Chat background toggle "Show the artwork behind open conversations" | crates/ui/src/settings/appearance.rs:1541 | HAVE | U10: shell/appearance.luau `chat_enabled` | - | A |
| Artwork layer behind the open transcript, fades in when ready, follows the card's corners | crates/ui/src/chat_background.rs:307 | HAVE | U10: page.luau `#page-chat-art`, apps/zgx/ui/screens/shell/frame.luau `Layer`, split panes too; crossfade 180 ms, hover on split panes not checked | - | A |
| Chat background preview miniature in Settings | crates/ui/src/settings/appearance.rs:2434 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau `chat_preview` | - | A |
| Placement chips Hero, Full | crates/ui/src/settings.rs:192 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau, apps/zgx/ui/screens/shell/frame.luau | - | A |
| Opacity slider | crates/ui/src/settings/appearance.rs:2280 | HAVE | U10: `chat_opacity` | - | A |
| Blur slider, stepped levels | crates/ui/src/settings/appearance.rs:2310 | HAVE | U10: `chat_blur`, step 4 | - | A |
| Scrim switch "Darkens the artwork toward the bottom so text stays readable." | crates/ui/src/settings/appearance.rs:2337 | HAVE | U10: `chat_scrim` | - | A |
| Tab bar shade slider and the tab's shade fade into the page | crates/ui/src/settings/appearance.rs:2368 | PARTIAL | U10: setting and the fade into the page; the selected tab's own fill waits for U11 | core? | A |
| Terminal background mode chips Same as chat, Custom, Off with its own tuning | crates/ui/src/settings/appearance.rs:1586 | MISSING | Searched `background` in apps/zgx/ui/screens/panel/terminal.luau: none | core? | C |
| Surfaces choice: Theme default, Frosted, Opaque | crates/ui/src/settings/appearance.rs:4546 | HAVE | U10: apps/zgx/ui/ds/material.luau `surface` | - | A |
| Glass tint slider | crates/ui/src/settings/appearance.rs:1262 | HAVE | U10: `frost_tint`, apps/zgx/ui/ds/glass_tint.luau | - | A |
| Dim bright backdrops switch "Keeps the glass dark over light windows behind Zeron." and brightness | crates/ui/src/settings/appearance.rs:1311 | HAVE | U10: `frost_dim`, `frost_brightness` | - | A |
| Floating menus and popovers on blurred glass, one recipe | crates/ui/src/frost.rs:20 | HAVE | apps/zgx/ui/ds/glass.luau:48 `"$zeron.menu.blur"`, called from apps/zgx/ui/screens/panel/init.luau:910 `require("@ds/glass").style(card, "menu")`; confirmed in use | - | A |
| Glass control plates: gradient track, accent plate on Stop, switch and slider fill, opaque thumb | crates/ui/src/glass.rs:82 | PARTIAL | U10 left: gpui uses plates on the dictation button and track and the compact effort slider, not on Settings switches or sliders (crates/ui/src/settings/widgets.rs `toggle_switch`); those surfaces are Voice and the effort picker, not touched here | template? | A |
| Island of glass over artwork behind title bar controls, grows 28 to 32 | crates/ui/src/shell.rs:2787 | HAVE | apps/zgx/ui/ds/title_bar.luau:175 `island.glass(left_island)`, shown by apps/zgx/ui/screens/shell/title_bar.luau:170 `props.collapsed:get() and props.art()`; confirmed same condition | - | A |
| Per-pixel edge fades on scrollers over glass | crates/ui/src/edge_fade.rs:51 | HAVE | apps/zgx/ui/screens/panel/init.luau:1149 `fade_x = { STRIP_FADE, STRIP_FADE }`; a mask per apps/zgx/ui/ds/rail.luau:22 "edge `fade` masks everything inside it", so it holds over glass | - | A |
| Rolling label when a chip's text changes | crates/ui/src/roll_text.rs:123 | HAVE | apps/zgx/ui/ds/roll_text.luau, used at apps/zgx/ui/ds/working.luau:74 `RollText {` and apps/zgx/ui/ds/dropdown.luau:733; confirmed real callers | - | A |

### Title bar

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Traffic lights at Zeron's place, controls cluster starts 88 in | crates/ui/src/shell.rs:460 | HAVE | apps/zgx/ui/ds/title_bar.luau:64 `local TOGGLE_IN, ROW_PAD = 88, 10`; system buttons are native, `lights = true` is preview only | - | A |
| Fullscreen: cluster slides to 12 in as the lights hide, inset tweens | crates/ui/src/shell.rs:460 | HAVE | apps/zgx/ui/ds/title_bar.luau `follow`; Back and Forward keep their place through `nav_closed_up`. Dev 60 in full screen: toggle 88 to 12, closed sidebar Back 120 to 54; shots u11-zgx-fullscreen* (u11) | core? | A |
| Windows and Linux caption buttons, cluster clears them, right pad reserved | crates/ui/src/shell.rs:498 | HAVE | apps/zgx/ui/ds/title_bar.luau:72 `local function window_buttons_right()` from `ui.window.controls`, apps/zgx/src/main.rs:530 `host.window_chrome(`; read code, not run on those platforms | - | A |
| Sidebar toggle with animated glyph that narrows as it closes, tooltip with shortcut | crates/ui/src/shell.rs:11697 | HAVE | apps/zgx/ui/ds/title_bar.luau:194 `control(locale.t("ds.title_bar.toggle_sidebar"), SidebarIcon {`, apps/zgx/ui/screens/shell/init.luau:134 key | - | A |
| Back button, disabled look when no history, occludes double-click while disabled | crates/ui/src/shell.rs:19824 | HAVE | apps/zgx/ui/ds/title_bar.luau:212 `control(locale.t("common.back"), Icon { name = "arrow-left"`, `props.can_back`; disabled look at :99 | - | A |
| Forward button | crates/ui/src/shell.rs:19824 | HAVE | apps/zgx/ui/ds/title_bar.luau:214 `control(locale.t("ds.title_bar.forward")`, wired at apps/zgx/ui/screens/shell/title_bar.luau:176 `on_forward = route.forward` | - | A |
| Back and Forward play the page enter slide | crates/ui/src/shell/swipe_nav.rs:76 | HAVE | apps/zgx/ui/screens/shell/page.luau `route.stepped` effect: 32 and fade, 260 ms outQuint; reduced: fade 150 (u11) | template? | A |
| New tab `+` in the cluster, hidden on an empty canvas, fades in, tooltip "New tab" | crates/ui/src/shell/terminal_tabs.rs:354 | HAVE | apps/zgx/ui/ds/title_bar.luau `titlebar-new-tab`, screens/shell/top_bar.luau `new_tab`; test "Back and Forward stand over the page" (u11) | template? | A |
| New tab menu rows: New chat, separator, New terminal, New Claude Code CLI, New Codex CLI, each with brand icon | crates/ui/src/shell/terminal_tabs.rs:403 | MISSING | Searched `claude`, `codex` in apps/zgx/ui/screens/panel/home.luau, apps/zgx/ui/screens/panel/terminal.luau, apps/zgx/ui/screens/panel/terminal_api.luau: no launch of an agent CLI in a terminal | core? | C |
| "Zeron" wordmark beside the toggle while the sidebar is open | crates/ui/src/shell.rs:11726 | HAVE | apps/zgx/ui/ds/title_bar.luau `titlebar-wordmark`, opacity the sidebar's reveal (u11) | template? | A |
| Sidebar view options button on the title bar at the sidebar's trailing edge, slides with it | crates/ui/src/shell.rs:11767 | HAVE | apps/zgx/ui/ds/sidebar.luau `options_x`, screens/shell/top_bar.luau: at the sidebar's end, never back over the toggle (u11) | template? | A |
| Title bar drag moves the window, gaps between controls too | crates/ui/src/shell.rs:11564 | HAVE | apps/zgx/ui/ds/title_bar.luau:193 `window_drag = true`, apps/zgx/ui/screens/shell/page.luau:1641 `id = "shell-drag"` | - | A |
| Double-click the bar: system zoom | crates/ui/src/shell.rs:11600 | HAVE | apps/zgx/ui/screens/shell/page.luau #shell-drag and session_tabs.luau `window_drag`; src/shell_tests.rs `a_double_click_on_the_strip_asks_for_the_title_bars_double_click`; the library's application.rs:4164 follows the system setting. The native zoom itself not driven: a tape does not reach it (u11) | core? | A |
| Triage pill "N needs you - M working" with stacked agent marks, needs in accent | crates/ui/src/shell/triage.rs:583 | MISSING | U17 owns it (SPEC); not in u11 | template? | A |
| Triage pill tooltip "What needs you and what is running - shortcut", toggle key | crates/ui/src/shell/triage.rs:682 | MISSING | U17 owns it (SPEC); not in u11 | template? | A |
| Tray entry: pill opens the tray with Needs you and Running, History and Tasks footer, Ask Supervisor | crates/ui/src/shell/triage.rs:773 | MISSING | U17 owns it (SPEC); not in u11 | core? | A |
| Pill and tray hide while the panel takes over the whole band | crates/ui/src/shell/tabs.rs:2530 | MISSING | U17 owns it (SPEC); not in u11 | template? | A |
| Panel toggle at the right end with mirrored sidebar glyph | crates/ui/src/shell/tabs.rs:2481 | HAVE | apps/zgx/ui/screens/shell/title_bar.luau:145 `ds.IconButton {` with `ds.SidebarIcon { open = props.files, side = "right"`; on session and plugin pages | - | A |
| Change counts +N and -N inside the panel toggle | crates/ui/src/shell/tabs.rs:2329 | PARTIAL | u14: beside the toggle, not inside: git plugin #git-toggle-totals, opens Changes at Branch, branch totals not review scope. Tabs and Expand keep clear only with u14/dep-titlebar-room.patch | template? | A |
| Terminal button in the panel header | crates/ui/src/shell/tabs.rs:2441 | PARTIAL | Key only: apps/zgx/ui/screens/shell/init.luau:228 `runs["shell.toggle_terminal"]`, and panel home's choice; no header button | template? | C |
| Expand or collapse panel button | crates/ui/src/shell/tabs.rs:2451 | HAVE | apps/zgx/ui/screens/panel/init.luau:1187 `id = "panel-expand"`, `shell_view.toggle_expanded()` | - | A |
| Panel takeover: tabs hide, strip takes the whole band, aligned to the pane's gutter | crates/ui/src/shell/tabs.rs:2275 | HAVE | apps/zgx/ui/screens/shell/page.luau passes `hidden = expanded` to the Strip; the panel's own strip takes the band (u11) | template? | A |
| Handoff button and Tasks or tree view switches placed on the bar | crates/ui/src/shell/tabs.rs:2376 | MISSING | Searched `handoff`, `TaskCenter` in apps/zgx/ui/screens/shell: empty; transcript and tasks regions own them | core? | C |
| Bar swaps on the PR route: PR title, closable, pill stays | crates/ui/src/shell.rs:11498 | PARTIAL | apps/zgx/plugins-builtin/github/board.luau is a plugin page with apps/zgx/ui/screens/shell/title_bar.luau:141 `name == "session" or name == "plugin"`; no PR title on the bar | plugin? | C |

### Title bar tab strip

zgx has no chat tabs on the title bar. Searched `open_tabs`, `session-tab`, `session_tabs`, `tab_strip` across scope: only a comment at apps/zgx/ui/screens/panel/init.luau:2. Where the panel's strip has the same mechanic the row says so: panel tabs have it, chat tabs do not.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Strip of open chats, device-local, persisted order in `open_tabs` | crates/ui/src/shell/tabs.rs:1050 | HAVE | apps/zgx/ui/screens/shell/split.luau `inset_split_trees` persisted; 29 tabs in order across a relaunch on Dev 60 (u11) | template? | A |
| Seed from the sidebar on first run, keep only active ones once | crates/ui/src/shell/tabs.rs:1189 | HAVE | apps/zgx/ui/screens/shell/tab_rules.luau `shell_tabs_seeded`, active chats in the sidebar's order (u11) | template? | A |
| Any selection becomes a tab (sidebar, palette, banner, send) | crates/ui/src/shell/tabs.rs:1263 | HAVE | apps/zgx/ui/screens/shell/split.luau: the focused chat with no tab gets a leaf at the end; test "each chat opened keeps its tab" (u11) | template? | A |
| Auto-open on a new run of a person-opened chat or on any new question, edge only | crates/ui/src/shell/tabs.rs:1083 | HAVE | apps/zgx/ui/screens/shell/tab_rules.luau edges; test "a chat starting a run" (u11). Side chats and delegated threads are not among zgx's chats, so not theirs | template? | A |
| Prune archived and deleted chats, keep just-sent ones | crates/ui/src/shell/tabs.rs:1252 | HAVE | apps/zgx/ui/screens/shell/tab_rules.luau `drop_lone`, split.luau (u11) | template? | A |
| Tab leading glyph: agent brand, spinner while working, computer-use cursor glyph, grip on hover | crates/ui/src/shell/tabs.rs:1806 | PARTIAL | apps/zgx/ui/screens/shell/session_tabs.luau `lead`: mark, working ring, grip. Computer-use cursor glyph left: zgx rows carry no computer presence (u11) | template? | A |
| Tab title, single line, truncates | crates/ui/src/shell/tabs.rs:1853 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `face_row` ds.FadeText (fades, as the design system does, not "…") (u11) | template? | A |
| Trailing slot: close on selected or hovered, status dot else (asking, failed, done), never reflows | crates/ui/src/shell/tabs.rs:324 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `corner`, room kept; test "a tab's corner" (u11) | template? | A |
| Selected look: glass shadow, or folder tab joining the card on inset | crates/ui/src/shell/tabs.rs:442 | HAVE | apps/zgx/ui/screens/shell/folder_tab.luau, shots u11-side-*; dark art +5 R, +2 G, +3 B on gpui all down the card, the tab with it (u11-report.md) | template? | A |
| Draft tab "New session" wearing amber pen, session with unsent text wears both | crates/ui/src/shell/tabs.rs:1841 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `DraftTab`, `pen`. One canvas draft, as zgx has; last in the strip, no drag (u11) | template? | A |
| Closing a tab is local: session keeps running, stays in sidebar, selection to neighbour, last to canvas | crates/ui/src/shell/tabs.rs:1277 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `close`, `neighbour`; test "closing a tab goes to the next" (u11) | template? | A |
| Close an empty draft discards it; invested draft keeps its sidebar row | crates/ui/src/shell/tabs.rs:1288 | PARTIAL | apps/zgx/ui/screens/shell/session_tabs.luau `close_draft` keeps a held draft for the next new chat; no sidebar row for it: U12/U15 (u11) | template? | A |
| Worktree or merged badge on a tab, hidden when a PR badge applies | crates/ui/src/shell/tabs.rs:1854 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `tree_badge`, src/sessions.rs `tree`; test "wears how far ahead" (u11) | template? | A |
| Tab shrink evenly 216 to 144, then strip scrolls | crates/ui/src/shell/tabs.rs:265 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau TAB_MAX, TAB_MIN, Strip effect; 144 with 29 tabs on Dev 60 (u11) | template? | A |
| Overflow edge fades both sides, wheel scrolls strip, not page | crates/ui/src/shell/tabs.rs:1968 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `bands`; tape on Dev 60: two fingers across move the strip (2005 to 2085), no history step. A vertical wheel does not move it (u11-report.md) | template? | A |
| Selected tab scrolled into view on selection change | crates/ui/src/shell/tabs.rs:1606 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau keep-showing effect; tests "each tab opened is in view" (u11) | template? | A |
| Right-click menu: Close tab, Close others, Close to the right, Close to the left, rows hidden when empty | crates/ui/src/shell/tabs.rs:2571 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `menu_items`; tests "Close tab", "Close others", "Close to the left" (u11) | template? | A |
| Menu row Close idle tabs: idle, not focused, not split, not draft | crates/ui/src/shell/tabs.rs:2626 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `idle_tabs`; test "Close idle tabs" (u11) | template? | A |
| Middle-click closes | crates/ui/src/shell/tabs.rs:1763 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `on_aux_click`, as the panel's tabs; not driven, the tools press the primary button only (u11) | template? | A |
| Cmd+W closes the focused chat tab, never the window from a chat | crates/ui/src/shell/tabs.rs:1325 | HAVE | apps/zgx/ui/screens/shell/init.luau `shell.close`; test "closing a tab goes to the next"; cmd+w on the draft tab on Dev 60 (u11) | template? | A |
| Drag reorder with 150ms sibling slide | crates/ui/src/shell/tabs.rs:1403 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `over_band`, SLIDE; pointer tape on Dev 60 and test "reorders by a drag" (u11) | template? | A |
| Real tab rides the strip under the pointer, its slot an invisible spacer | crates/ui/src/shell/tabs.rs:302 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `#session-tab-rider`, slot closes; shot u11-drag-riding (u11) | template? | A |
| Width frozen for the whole drag | crates/ui/src/shell/tabs.rs:1626 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau Strip effect returns while `drag` (u11) | template? | A |
| Lift out 30px below the bar: slot closes, tab grows into a thumbnail with skeleton lines | crates/ui/src/shell/tabs.rs:101 | PARTIAL | apps/zgx/ui/screens/shell/session_tabs.luau `left_band`, `lifted_card`: slot closes, card held by its top. It appears, no 160 ms morph: a drag preview has no clock. Its popup is not in `snapshot` (u11) | template? | A |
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
| Settings, Tasks, Inbox, Usage, PR, Docs, Skills routes select no tab, strip stays | crates/ui/src/shell/terminal_tabs.rs:141 | HAVE | apps/zgx/ui/screens/shell/session_tabs.luau `selected_key`: nil off the chats, the strip stays (u11) | template? | A |

### Navigation

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| History: every route change pushes, new branch truncates ahead, replace leaves no dead Back | crates/ui/src/shell.rs:2176 | HAVE | apps/zgx/ui/screens/shell/route.luau:121 `local history = ui.state("shell_route_history"`, :205 `history:set`; also kept across a script reload | - | A |
| History entries for chat, settings section, Tasks, Task Center, Inbox, Usage, Supervisor, Docs, Skills, PR | crates/ui/src/shell.rs:2149 | HAVE | apps/zgx/ui/screens/shell/route.luau: every zgx route; Tasks, Inbox and the rest are other units' routes when they land (u11) | core? | A |
| Draft history entry: walking back to a discarded draft lands on the canvas's current one | crates/ui/src/shell.rs:2154 | HAVE | zgx has one canvas draft, so `home` is the entry: Dev 60 cmd+n, a chat, cmd+[ lands on the canvas with its draft tab (u11) | core? | A |
| Cmd+[ and Cmd+] | crates/ui/src/shell.rs:9136 | HAVE | the router's commands; `key cmd+[` and `cmd+]` on Dev 60 step the history (u11) | template? | A |
| Mouse back and forward buttons | crates/ui/src/shell.rs:9136 | HAVE | apps/zgx/ui/screens/shell/init.luau root `on_navigate`, swipe.luau (u11) | - | B |
| Two-finger swipe commits Back or Forward | crates/ui/src/shell/swipe_nav.rs:154 | HAVE | zgx fork `on_swipe`, screens/shell/swipe.luau; tape on Dev 60, test "fingers across the page" (u11). Real trackpad feel not checked | - | B |
| Swipe tracking: commit at 110px or a flick, axis lock, stall and idle cancel, respects system swipe setting | crates/ui/src/swipe.rs:108 | HAVE | apps/zgx/ui/screens/shell/swipe_tracker.luau, Zeron's numbers; zgx fork elastic axis lock and system setting; tests "past the arm", "a flick" (u11) | core? | B |
| Horizontal scrollers keep the swipe first | crates/ui/src/swipe.rs:338 | HAVE | zgx fork `elastic.rs` scrollers first; crates/zgx/tests/navigation_swipes.rs (u11) | core? | B |
| Edge pill: 56 round frosted dot with chevron sliding in from the edge, follows the finger | crates/ui/src/shell/swipe_nav.rs:305 | HAVE | apps/zgx/ui/screens/shell/swipe.luau `Pill`; shot u11-pill-track (u11) | core? | B |
| Pill armed: grows 10 percent with a bounce, chevron brightens | crates/ui/src/shell/swipe_nav.rs:316 | HAVE | swipe.luau `lit`; shot u11-pill-armed, center 49.2, lit 1 (u11) | core? | B |
| Pill with nothing to go to peeks only 6px, no arm | crates/ui/src/shell/swipe_nav.rs:293 | HAVE | swipe_tracker.luau `center`; shot u11-pill-peek, lit 0, no step (u11) | core? | B |
| Pill overshoot rubber band past the arm distance | crates/ui/src/swipe.rs:387 | HAVE | swipe_tracker.luau `center`: 54 at the far end on Dev 60 (u11) | core? | B |
| Pill pops and fades on commit, springs back on cancel | crates/ui/src/shell/swipe_nav.rs:262 | HAVE | swipe.luau `spring_back`, POP_SCALE (u11) | core? | B |
| Haptic tick on arm or commit | crates/ui/src/shell/swipe_nav.rs:161 | HAVE | swipe.luau `tick` on arm or commit; felt on a trackpad not checked (u11) | core? | B |
| Destination page enters with a 32px slide and fade, reduced motion fades only | crates/ui/src/shell/swipe_nav.rs:274 | HAVE | apps/zgx/ui/screens/shell/page.luau `route.stepped` effect (u11) | template? | B |
| Swipe target includes draft entries | crates/ui/src/shell/swipe_nav.rs:147 | HAVE | swipe.luau asks `route.can_back`, which counts `home`; tape on Dev 60 lands on the canvas, forward returns (u11) | core? | B |
| Ctrl+Tab overlay: MRU switcher, first press lands on previous, release commits, Esc cancels | crates/ui/src/shell/switcher.rs:244 | HAVE | apps/zgx/ui/screens/shell/switcher.luau; `key "hold ctrl"` on Dev 60 and tests "Ctrl+Tab held up", "each press moves on" (u11) | core? | A |
| Switcher card thumbnail: capture of the column taken as the selection leaves it | crates/ui/src/shell/switcher.rs:200 | HAVE | switcher.luau `picture_of` with the fork's `snapshot(w, name)`, 40 kept; shot u11-switcher (u11) | core? | A |
| Switcher card without a capture: title and last message, "No messages yet" | crates/ui/src/shell/switcher.rs:449 | HAVE | switcher.luau `Card`, src/sessions.rs `preview`; shot u11-switcher (u11) | template? | A |
| Switcher card foot: "project @ device" or device, status Working, Asking, Failed, Done | crates/ui/src/shell/switcher.rs:398 | HAVE | switcher.luau `target_of`, STATE_WORDS (u11) | template? | A |
| Switcher hover highlights, click commits, click outside closes | crates/ui/src/shell/switcher.rs:354 | HAVE | switcher.luau; test "a click on a card goes to it"; ui.modal closes on a click outside (u11) | template? | A |
| Switcher recency window and cap, keeps strip tabs | crates/ui/src/shell/switcher.rs:64 | HAVE | switcher.luau `order`, Settings > Shortcuts rows; test "the cards' order" (u11) | core? | A |
| Ctrl+Tab with focus in the panel steps panel tabs | crates/ui/src/shell/tabs.rs:735 | HAVE | apps/zgx/ui/screens/shell/init.luau:170 `panel.step_tab`, apps/zgx/ui/screens/panel/init.luau:335 `function M.step_tab` | - | A |
| Cmd+1 to 9 jumps with sidebar hints | crates/ui/src/shell.rs:10081 | HAVE | apps/zgx/ui/screens/shell/init.luau:256 `for i = 1, 9 do` running `route.open_session(id)`; sidebar region covers hints | - | A |
| Back lands focus in the composer | crates/ui/src/shell.rs:9156 | HAVE | apps/zgx/ui/screens/shell/refocus.luau; test "a step back lands in the composer", Dev 60 (u11) | template? | A |
| Click on read-only content keeps keyboard in that pane, not back into an input | crates/ui/src/shell/navigation_focus.rs:38 | HAVE | no change needed: a click on chat text leaves focus on nothing, keys reach the root, a letter goes to the composer (Dev 60, u11) | template? | A |
| Panel focus remembered: returning goes to panel or composer as it was | crates/ui/src/shell/navigation_focus.rs:90 | HAVE | u14: dep-panel-focus.patch applied, refocus.luau uses keyboard_back; v2's copy patched too (fault shown on a v2 overlay); last tab with close-with-last goes to the composer | template? | A |
| Closing a panel tab or surface puts focus back into the panel, else composer | crates/ui/src/shell/tabs.rs:788 | HAVE | u14: test "closing a panel tab", falsified | template? | A |
| Copy transcript selection with Cmd+C once the pane holds focus | crates/ui/src/shell/navigation_focus.rs:56 | HAVE | apps/zgx/src/main.rs `copy_selection`; `shortcut_tests` cmd+c reaches the root. Not pressed on Dev: it writes the real clipboard (u11) | core? | A |
| Leaving Settings puts focus back where it was | crates/ui/src/shell.rs:9083 | HAVE | apps/zgx/ui/screens/shell/init.luau, refocus.luau; test "leaving settings" (u11). To the composer: the panel half is the patch above | template? | A |
| Window fit: too narrow hides oldest-opened column first, comes back as it widens | crates/ui/src/shell/panel_layout.rs:60 | HAVE | apps/zgx/ui/screens/shell/fit_policy.luau:21 `function M.panels(`, apps/zgx/ui/screens/shell/fit.luau:68 `function M.record`; a port of the same policy | - | A |
| Asking for a hidden panel promotes it | crates/ui/src/shell/panel_layout.rs:431 | HAVE | apps/zgx/ui/screens/shell/fit.luau:195 `function M.toggle_sidebar`, :207 `function M.toggle_panel`; apps/zgx/ui/ds/title_bar.luau:31 "a sidebar hidden for room comes back" | - | A |
| Columns split equally when the panel opens, drag remembered | crates/ui/src/shell/panel_layout.rs:374 | HAVE | apps/zgx/ui/screens/shell/page.luau:920 `files_w:set(keep + fit.content_split(`; :606 "as last split" | - | A |
| Double-click a seam goes back to default widths | crates/ui/src/shell/panel_layout.rs:412 | PARTIAL | panel's seam: apps/zgx/ui/screens/shell/page.luau, test (u11). Sidebar's: patch .maestro/topic/zgx-port/u11/dep-sidebar-seam.patch | template? | A |
| Seam drag past a limit bounces | crates/ui/src/shell.rs:11330 | PARTIAL | panel's seam: page.luau `panel_bump`, ds/motion.luau `edge_bounce`, moved by a transform rather than the layout; src/drop_tests.rs `the_panels_edge_run_into_its_limit` (u11). Sidebar's: same patch | template? | A |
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
| Update button label on chrome: "Update available - vX", "Downloading vX...", "Update ready - restart to apply", "Update failed: ...", "Restarting..." | crates/ui/src/app_update.rs:547 | PARTIAL | U29: the `cutover` build (the Zeron app itself, src/identity.rs) runs the app's own updater from the fork's feed (src/about.rs `app_feed`, Rust `about::update_tests`); still no chrome button. U27 part 5: the prompt (Check for Updates…) and About & updates say every state; no chrome button: the beta build's own updater is off (src/about.rs `Desktop::start` returns none under `beta`: the fork's feed carries the gpui app), so a chrome button or glyph for it would never show; the rail's Update entry stays the engine's (screens/engine/update.luau) | core? | - |
| Advisory labels: "run `zeron update`", "download from GitHub", dismissable per version | crates/ui/src/app_update.rs:581 | PARTIAL | apps/zgx/ui/screens/settings/about.luau `unmanaged` line in `describe`; nothing on chrome, no dismiss | core? | - |
| Glyph Available: accent circle with download arrow | crates/ui/src/shell/update_glyph.rs:118 | MISSING | U29: the `cutover` build updates itself now, so the glyph would show there; not built (template). U27 part 5 left: the beta build's own updater is off (src/about.rs `Desktop::start` returns none under `beta`: the fork's feed carries the gpui app), so a chrome button or glyph for it would never show; the rail's Update entry stays the engine's (screens/engine/update.luau). When the beta updates itself, the rail's Update entry is where it goes (template) | template? | - |
| Glyph Downloading: tray, falling arrow loop, orbiting arc | crates/ui/src/shell/update_glyph.rs:120 | MISSING | U27 part 5 left: the beta build's own updater is off (src/about.rs `Desktop::start` returns none under `beta`: the fork's feed carries the gpui app), so a chrome button or glyph for it would never show; the rail's Update entry stays the engine's (screens/engine/update.luau). When the beta updates itself, the rail's Update entry is where it goes (template) | template? | - |
| Glyph Ready: pop scale, check then rotate-in restart icon, pulsing halos | crates/ui/src/shell/update_glyph.rs:129 | MISSING | U27 part 5 left: the beta build's own updater is off (src/about.rs `Desktop::start` returns none under `beta`: the fork's feed carries the gpui app), so a chrome button or glyph for it would never show; the rail's Update entry stays the engine's (screens/engine/update.luau). When the beta updates itself, the rail's Update entry is where it goes (template) | template? | - |
| Glyph Failed: red fill, click retries | crates/ui/src/shell.rs:15703 | MISSING | U27 part 5 left: the beta build's own updater is off (src/about.rs `Desktop::start` returns none under `beta`: the fork's feed carries the gpui app), so a chrome button or glyph for it would never show; the rail's Update entry stays the engine's (screens/engine/update.luau). When the beta updates itself, the rail's Update entry is where it goes (template) | template? | - |
| Check for Updates menu item | crates/ui/src/app_update.rs:597 | HAVE | 48a0dcbcb + lane Z: in the application menu. U27 part 5: `shell.check_updates` "Check for Updates…" (screens/shell/keys.luau, made at load in screens/settings/init.luau) opens the update prompt; in File, not the app menu: zgx-desktop's application menu takes no script items (ReinaMacCredy/zgx crates/zgx-desktop app_menu.rs, a command naming the app menu), as Settings is in File. Luau update_prompt "Check for Updates… is a File menu command…"; U27-M31 | core? | - |
| Update dialog: Checking with Cancel | crates/ui/src/shell.rs:15802 | PARTIAL (Mac proof U27-M32) | U27 part 5: screens/shell/update_prompt.luau (loaded on first ask), About's own `describe` words and states; Cancel while it checks. Luau update_prompt (falsified) | core? | - |
| Update dialog: Couldn't check, Close, Try again | crates/ui/src/shell.rs:15807 | PARTIAL (Mac proof U27-M32) | U27 part 5: Close and Try again (asks the feed again). Luau update_prompt "a check that fails…" | core? | - |
| Update dialog: up to date, can't be installed yet | crates/ui/src/shell.rs:15816 | PARTIAL (Mac proof U27-M32) | U27 part 5: OK alone for both (`held` says why). Luau update_prompt | core? | - |
| Update dialog: available, Later or Download; Stable switch title; blocker with Open download page | crates/ui/src/shell.rs:15845 | PARTIAL | U27 part 5: Later and Update (About's word for Download), the Stable title from `available_stable`; Luau update_prompt "the app's own update…". Blocker with Open download page not built: a blocked install isn't `self_updating`, so it shows the engine's updater (U27-M32) | core? | - |
| Update dialog: Downloading with Hide, keep working line | crates/ui/src/shell.rs:15853 | PARTIAL (Mac proof U27-M32) | U27 part 5: Hide while the flow downloads ("You can keep working."). Luau update_prompt | core? | - |
| Update dialog: Ready, Later or Restart to update, install-on-quit wording | crates/ui/src/shell.rs:15859 | PARTIAL (Mac proof U27-M32) | U27 part 5: Later and Restart to update (`about.apply`: install and relaunch; the stub stands in, nothing installs in a test); install-on-quit wording About's. Luau update_prompt | core? | - |
| Update dialog: Failed; Managed; source build can't update itself | crates/ui/src/shell.rs:15872 | PARTIAL | U27 part 5: Failed says the download's error with Later and Retry; a development build shows the engine's updater ("Update from the Zeron app" for one it doesn't manage) with OK, where gpui says `zeron update` or source build. Luau update_prompt (U27-M32) | core? | - |
| Restart swaps and relaunches, install on quit | crates/ui/src/shell.rs:15773 | HAVE | apps/zgx/ui/screens/settings/about.luau:143 `host.call("about.apply")`, apps/zgx/src/about.rs:246 `fn install_on_quit` | - | - |
| Settings page Updates as its own section with "Update everything" header button | crates/ui/src/shell/settings_updates.rs:43 | MISSING | U27 part 5 left (with U27b): agent CLI updates stay on Providers' cards (one door); Update everything is Update all (UpdateHarnesses, PrepareRestart: restarts devices and the app), not opened in ENGINE_METHODS nor mockable without a real restart | core? | - |
| This Mac section: version row with state line, action | crates/ui/src/shell/settings_updates.rs:101 | HAVE | apps/zgx/ui/screens/settings/about.luau:167 `function M.describe`, updates section at :324 | - | - |
| Automatic updates switch, "Set by ZERON_AUTO_UPDATE" note | crates/ui/src/shell/settings_updates.rs:174 | PARTIAL | U29 after review: a released `cutover` build checks and offers; a found release downloads by itself and installs on quit only with `ZERON_AUTO_UPDATE` set (src/about.rs `automatic`; gpui's `autoUpdate` is not followed: the fork's feed doesn't yet tell zgx releases from gpui's, U27-M14 stays Reina's call; Rust `about::update_tests::the_zeron_app_updates_itself_from_the_fork_s_releases`, falsified); a debug cutover build has no app updater; the switch itself and its note are not drawn. Dev and beta keep `automatic: false`. Was: U27 part 5 left: src/about.rs keeps `automatic: false` on purpose (the fork's feed carries the gpui app); a switch would be inert or install the wrong app: Reina's call (U27-M14) | core? | - |
| Agent CLIs section: per-harness row, status line, update policy select, Update | crates/ui/src/shell/settings_updates.rs:350 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:306 `on_update`, `update_policy` on each provider card; not gathered in one list | core? | O |
| Agent CLIs Update all, empty line "No agent CLI updates to show" | crates/ui/src/shell/settings_updates.rs:304 | MISSING | U27 part 5 left: as Update everything above | core? | O |
| Devices section: each machine with version, Online or Offline, "Up to date", "Update on that device", "Version unknown", "No paired devices." | crates/ui/src/shell/settings_updates.rs:519 | PARTIAL (Mac proof U27-M33) | U27 part 5: About & updates' Devices section (gpui's `render_update_devices`): this device first, Updated above; each other with its system, version, Online or Offline, and Update on that device, Up to date or Version unknown against the newest release known (crates/update `version_newer` ported to Luau); Cloud's left out; No paired devices. Luau settings_in_place "Updates lists each device's Zeron…" (falsified) | core? | - |

### Sounds and haptics

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chime on run done, on input requested, on run failed | crates/ui/src/sound.rs:34 | HAVE | apps/zgx/ui/screens/settings/chimes.luau:51 `host.invoke("sound.play", ring)`, apps/zgx/src/settings.rs:282 with the same wav names | - | - |
| One chime for many at once, attention gate coalesces | crates/ui/src/sound.rs:372 | HAVE | apps/zgx/ui/screens/settings/chimes.luau:42 "One chime for many at once: the most urgent" | - | - |
| Connectivity lost or reconnecting plays attention, banner "Your device is offline" | crates/ui/src/shell.rs:5059 | MISSING | apps/zgx/ui/screens/settings/chimes.luau rings from chat status only; searched `connectivity`, `offline` there: none | core? | - |
| Voice start and stop chime | crates/ui/src/sound.rs:56 | MISSING | Searched `voice`; no voice in zgx | engine? | D |
| Appshot capture sound | crates/ui/src/sound.rs:66 | HAVE | apps/zgx/src/appshots/mod.rs:524 `play_sound();`, setting in apps/zgx/ui/screens/settings/appshots.luau | - | A |
| Computer-use click "Tink" | crates/ui/src/sound.rs:78 | MISSING | U27 part 5 left: no computer-use host in zgx yet (U25: click sounds stored, inert until it lands); the chime needs its click event (src, macOS) | engine? | B |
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


## Sidebar

### Sidebar header row

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Search row (opens Cmd+K) | crates/ui/src/shell/spaces.rs:5793 | HAVE | u12: kept; shot u12-zgx-status | - | A |
| Search label names the filtered project ("Search {project}") | crates/ui/src/shell/spaces.rs:5797 | HAVE | u12: ds/sidebar search_label prop, "Search {project}" | template? | A |
| Filter button in the header, accent tint when filtered, tooltip "Filter by project" or "Filter: X" | crates/ui/src/shell/spaces.rs:5833 | HAVE | u12: header IconButton, lit while filtered, tooltip "Filter by project" / "Filter: X"; shot u12-zgx-status | template? | A |
| New project button (folder plus, tooltip New project) | crates/ui/src/shell/spaces.rs:5870 | HAVE | u12: folder-plus in the header; shot u12-zgx-status | plugin? / template? | A |
| View options trigger "..." with tooltip "Sidebar view options", in the titlebar over the sidebar | crates/ui/src/shell/spaces.rs:5898, crates/ui/src/shell.rs:11767 | HAVE | u12: kept; the_sidebars_view_options_ride_its_end | - | A |

### Project filter dropdown

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Search field "Search projects..." | crates/ui/src/shell/spaces.rs:5043 | HAVE | u12: kept | - | A |
| "All projects" row | crates/ui/src/shell/spaces.rs:6016 | HAVE | u12: kept | - | A |
| Project rows with artwork, selected plate, narrowing the list | crates/ui/src/shell/spaces.rs:6094 | HAVE | u12: kept | - | A |
| One row per repository across devices (project_key fold) | crates/ui/src/shell/spaces.rs:4988, 3032 | HAVE | u12: oldest_checkout folds a repository once in the filter and the list | core? | A |
| Offline glyph (wifi-off) on a project with no reachable device | crates/ui/src/shell/spaces.rs:6116 | HAVE | u12: Dropdown item warn = offline(first). Not driven: a single-device mock has no offline project | template? | A |
| Right-click a filter row: Rename... and Remove... | crates/ui/src/shell/spaces.rs:6105, 12045, 12062 | HAVE | u12: Dropdown wrap_item ContextMenu, project_menu_of | template? | A |
| Pinned "New project" footer row | crates/ui/src/shell/spaces.rs:6159 | HAVE | u12: kept | - | A |
| Keyboard nav in the filter (arrows, Enter) | crates/ui/src/shell/spaces.rs:5094 | HAVE | u12: kept | - | A |
| Hiding the filter clears it | crates/ui/src/shell/spaces.rs:5227 | HAVE | u12: kept | - | A |
| A new project takes over an active filter | crates/ui/src/shell/spaces.rs:4140 | HAVE | u12: add_project.luau; tests/new_project.test.luau | template? | A |

### View options menu

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Menu structure: Organize, Sort, Show as hover submenus, current value on the row | crates/ui/src/shell/spaces.rs:5451 | HAVE | u12: .view-submenu rows; sidebar_tree, sidebar_empty_projects tests; shot u12-zgx-viewmenu | template? | A |
| Organize: By device, By project, None | crates/ui/src/shell/spaces.rs:5390 | HAVE | u12: sidebar_groups test | - | A |
| Organize: Inbox | crates/ui/src/shell/spaces.rs:5393, 2728 | HAVE | u12: three shelves; tests/sidebar_shelves.test.luau "Organize: Inbox"; falsified | core? | C |
| Sort: Last updated, Created | crates/ui/src/shell/spaces.rs:5394, proto sidebar_view.rs:38 | HAVE | u12: kept | - | A |
| Sort: Active first toggle | crates/ui/src/shell/spaces.rs:5201, proto sidebar_view.rs:49 | HAVE | u12: shell_sidebar_active_first, carried sidebarActiveFirst | template? | A |
| Show: Branch | crates/ui/src/shell/spaces.rs:5397, 6964 | HAVE | u12: kept | - | A |
| Show: Pull request | crates/ui/src/shell/spaces.rs:5398, 5207 | HAVE | u12: github plugin badge moved to .session-badges | template? | C |
| Show: Harness | crates/ui/src/shell/spaces.rs:5399 | HAVE | u12: kept | - | A |
| Show: Project icon | crates/ui/src/shell/spaces.rs:5400 | HAVE | u12: kept | - | A |
| Show: Location | crates/ui/src/shell/spaces.rs:5401 | HAVE | u12: shell_sidebar_show_location, carried sidebarShowProjectLabel | - | A |
| Show: Project filter | crates/ui/src/shell/spaces.rs:5402 | HAVE | u12: default on as gpui | - | A |
| Show: Working (Inbox shelf, dimmed outside Inbox) | crates/ui/src/shell/spaces.rs:5403, 2719 | HAVE | u12: shell_sidebar_show_working, carried sidebarWorkingShelf | core? | C |
| Show: Archived | crates/ui/src/shell/spaces.rs:5404, 5220 | HAVE | u12: default on as gpui | - | A |
| Compact switch | crates/ui/src/shell/spaces.rs:5667 | HAVE | u12: kept | - | A |
| Create Section | crates/ui/src/shell/spaces.rs:5713 | HAVE | u12: opens the dialog; tests/sidebar_shelves.test.luau "Create Section asks" | - | A |

### Grouping and ordering

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Pinned disclosure with count and chevron, a drop target | crates/ui/src/shell/spaces.rs:7955 | HAVE | u12: kept | - | A |
| Disclosure header look: muted label, always-on count, animated chevron | crates/ui/src/shell/spaces.rs:3054, 4032 | HAVE | u12: muted label, count, chevron, gpui gap; shots u12-zgx-status, u12-gpui-status | template? | A |
| Disclosure open and close height motion | crates/ui/src/shell/spaces.rs:3980, 3998 | HAVE | u12: kept | - | A |
| Sessions disclosure in the one-list mode | crates/ui/src/shell/spaces.rs:8030 | HAVE | u12: kept | - | A |
| Project groups, header wears the project icon, rows omit it | crates/ui/src/shell/spaces.rs:7404, 7784 | HAVE | u12: kept; shot u12-zgx-status | - | A |
| Chats group for project-less sessions, promoted to the top | crates/ui/src/shell/spaces.rs:3040, 7221 | HAVE | u12: Home monogram, first; shots u12-zgx-status, u12-gpui-status | template? | A |
| Device groups, this device first | crates/ui/src/shell/spaces.rs:7216 | HAVE | u12: sidebar_groups test | - | A |
| Group `+` on hover, "New chat in project" tooltip | crates/ui/src/shell/spaces.rs:7818 | HAVE | u12: kept | - | A |
| No-project group `+` "New chat on {device}" | crates/ui/src/shell/spaces.rs:7799, 7822 | HAVE | u12: ds.sidebar.new_chat_on (ds/sidebar new_in) | template? | A |
| Rows dimmed (0.45) on a New chat tab: project rows when no project is chosen, project-less rows otherwise | crates/ui/src/shell/spaces.rs:2786, 7366, 7609 | HAVE | u12: dim prop from route.chosen; shots u12-zgx-draft-focused, u12-gpui-draft-focused | template? | A |
| Group order by recency, sort inside groups | crates/ui/src/shell/spaces.rs:2798, 7197 | HAVE | u12: kept | - | A |
| Keyboard order equals drawn order | crates/ui/src/shell/spaces.rs:6193 | HAVE | u12: kept | - | A |
| Inbox shelf with Mark chats read on hover | crates/ui/src/shell/spaces.rs:2589, 7860 | HAVE | u12: head action on hover, on_mark_read | core? | C |
| Working shelf, the quick-collapse "Working (N)" line, ordered by started_at | crates/ui/src/shell/spaces.rs:2590, 2628 | HAVE | u12: shelf folds, starts folded, tests/sidebar_shelves.test.luau "shelves start folded"; falsified | core? | C |
| Settled shelf: slim rows, 10 then pages, Show N more | crates/ui/src/shell/spaces.rs:2591, 7713, 14346 | HAVE | u12: CARD_SLIM 36, 10 then 25, Show N more | core? | C |
| Inbox order (returns first, re-anchored on unsettle) | crates/ui/src/shell/spaces.rs:2605, 6596 | HAVE | u12: inbox_place rank by last message | core? | C |
| Step threads nested under a lead with chevron | crates/ui/src/shell.rs:13948, crates/ui/src/shell/spaces.rs:2836, 6803 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| Folded lead rollup "3 · 1 asking" with a dot | crates/ui/src/shell.rs:165, crates/ui/src/shell/spaces.rs:2908 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| "N more steps" row opening the task center | crates/ui/src/shell/spaces.rs:6890 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| Mission mark on a lead row: ring plus "Task · step 2 of 5" | crates/ui/src/shell/spaces.rs:2964, crates/ui/src/shell.rs:14470 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| Click a mission lead opens the task center, not the chat | crates/ui/src/shell.rs:14999 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| Split pair rows adjoined on one card | crates/ui/src/shell/spaces.rs:7225, 7648 | HAVE | u12: adjoin in ordered; split glyph | template? | C |
| Thread links by creator: child hidden when its opener is listed | crates/ui/src/state.rs:1230, 3778 | PARTIAL | u12: side chats nest; forked chats stay top-level on zgx where gpui nests them (acceptance list) | core? | A |
| Row line "by {creator}" (compact) or corner-arrow creator line (card) | crates/ui/src/shell.rs:13886, 14605 | HAVE | u12: created_by second line (compact) / corner arrow (card) | core? | A |
| Archived shelf: disclosure, 10 then 25 more, Unarchive under the pointer | crates/ui/src/shell/spaces.rs:8131, 8263 | HAVE | u12: default on as gpui | - | A |

### Custom sections

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Section header with count, "..." on hover | crates/ui/src/shell/sidebar_sections.rs:302, 330 | HAVE | u12: kept; shot u12-zgx-section-made | - | A |
| Menu: Edit section (dialog: title, "Group sessions however you like", field, Save) | crates/ui/src/shell/sidebar_sections.rs:811, 846, 889 | HAVE | u12: Dialog as gpui; tests/sidebar_shelves.test.luau "Create Section asks"; shot u12-zgx-section-edit | template? | A |
| Menu: Archive all, with a toast on partial failure | crates/ui/src/shell/sidebar_sections.rs:227, 262 | HAVE | u12: on_archive_all filters to live chats as gpui, moves off the open one, then sessions.archive_all with failure toast; test "Archive all goes back" | template? | A |
| Menu: Delete | crates/ui/src/shell/sidebar_sections.rs:220 | HAVE | u12: kept, through the keys in the test | - | A |
| Menu keyboard nav (arrows, Enter, Escape) | crates/ui/src/shell/sidebar_sections.rs:785 | HAVE | u12: section menu is now ui.menu: arrows, Enter, Escape; test drives ArrowDown ArrowDown Enter; driven on Dev 62; falsified | template? | A |
| New section dialog (Create section, 120 char limit, disabled when empty) | crates/ui/src/shell/sidebar_sections.rs:162, 846 | HAVE | u12: 120 limit, disabled empty; shot u12-zgx-section-dialog; falsified | template? | A |
| Empty section "Drop sessions here" | crates/ui/src/shell/sidebar_sections.rs:391 | HAVE | u12: shot u12-zgx-section-made | - | A |
| Reorder sections by dragging the header (lifted frosted card, siblings glide, home on outside release) | crates/ui/src/shell/sidebar_sections.rs:469, 722 | HAVE | u12: kept; section name fades in the lifted card | - | A |
| Sections sync through the engine (Local stays on device) | crates/ui/src/shell/sidebar_sections.rs:36, 72 | HAVE | u12: kept | - | A |
| Sections keep placed order | crates/ui/src/shell/spaces.rs:7207 | HAVE | u12: kept | - | A |

### Drafts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Drafts disclosure under Pinned with count | crates/ui/src/shell/spaces.rs:6281, 6338 | HAVE | u12: tests/sidebar_shelves.test.luau "words held"; falsified; shots u12-drafts, u12-gpui-drafts | core? | A |
| Draft row: amber pen, target line, prompt line, amber wash | crates/ui/src/shell/spaces.rs:6382, 6467 | HAVE | u12: shots u12-drafts, u12-gpui-drafts | core? | A |
| Discard X on hover | crates/ui/src/shell/spaces.rs:6402 | HAVE | u12: M.discard_draft | core? | A |
| Click opens the draft, frozen snapshot while open | crates/ui/src/shell/spaces.rs:6298, 6447 | HAVE | u12: draft_frozen built on leaving Home (draft_peek), row stays selected; Discard clears quotes and cargo; tests "a held draft's row stays", "the project filter hides a draft"; falsified | core? | A |

### Session row content (regular card)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card layout: project line, title line, meta line (78 px), two lines inside a project group | crates/ui/src/shell.rs:14523, 14592, 14687 | HAVE | u12: 78/54/36 as gpui, row height measured 59 inside a group with gap; pixel layout proven by shots, not tests | template? | A |
| Title, faded where cut | crates/ui/src/shell.rs:14158 | HAVE | u12: shot u12-zgx-status | - | A |
| Title bright and medium for Done or Asking until opened, idle recedes, working dims to 0.7 | crates/ui/src/shell.rs:14116, 14513, 14704 | HAVE | u12: recede() rule; shots u12-zgx-status, u12-gpui-status | template? | A |
| Project tile beside the label | crates/ui/src/shell.rs:14533 | HAVE | u12: kept | - | A |
| Project name in the row | crates/ui/src/shell.rs:14536 | HAVE | u12: kept | - | A |
| Status word plus icon in the corner (Working, Asking, Failed, Done) | crates/ui/src/shell.rs:190, 14427 | HAVE | u12: Working, Asking, Failed, Done; shots u12-zgx-status, u12-gpui-status | template? | A |
| Asking count "Asking 1/2", Plan ready | crates/ui/docs/sessions-sidebar.md:10, crates/ui/src/shell.rs:14104 | PARTIAL | u12: "Asking" only; chat.asks holds the kind, not the count or plan state | template? | A |
| Elapsed timer beside Working | crates/ui/src/shell.rs:14443 | HAVE | u12: elapsed_label; shot u12-zgx-status | core? | A |
| Background work label "2 subagents · 1 shell" and ring mark | crates/ui/src/shell.rs:14079, 14656 | HAVE | u12: tasks row field; shots | core? | A |
| Send-truth states: Queued amber, Failed on undelivered, Expired side chat | crates/ui/src/shell.rs:14084-14101, 13222 | MISSING | u12: left, per-chat outbox only for the open chat on zgx | core? | A |
| Triage word on the row (needs-you reason) | crates/ui/src/shell/triage.rs:188, crates/ui/src/shell.rs:14111 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| Time ago at rest | crates/ui/src/shell.rs:14452 | HAVE | u12: shot u12-zgx-status | - | A |
| Harness mark stack (every harness the chat ran on) | crates/ui/src/shell.rs:14680 | HAVE | u12: marks row field, stack | core? | A |
| Computer use presence glyph replaces the harness mark | crates/ui/src/shell.rs:14549, 14677 | MISSING | u12: left, Device/Voice land last | engine? | B |
| Unsent text: amber pen and amber row wash | crates/ui/src/shell.rs:14131, 14144, 14507 | HAVE | u12: unsent_ids, pen and wash | core? | A |
| Split side glyph (pane with filled half) | crates/ui/src/shell.rs:14493, 13552 | HAVE | u12: split_glyph | template? | C |
| Secondary wash on the other split member or folded lead | crates/ui/src/shell.rs:14132, 14142 | HAVE | u12: second_member | template? | C |
| Branch name with branch glyph | crates/ui/src/shell.rs:14576 | HAVE | u12: shot u12-zgx-status | - | A |
| Worktree icon before the branch | crates/ui/src/shell.rs:14550 | HAVE | u12: worktree icon. Real worktree not driven: Reina hand list | core? | A |
| Diff counts +N -N on the meta line | crates/ui/src/shell.rs:14556 | MISSING | u12: left, gpui state.reviews per chat, not watched here | core? | A |
| Work tree badge: ahead, arrow plus commits, tooltip "N commits not in {base}" | crates/ui/src/work_tree_badge.rs:9, 49 | HAVE | u12: SessionRow.tree_badge | core? | A |
| Work tree badge: merged check, tooltip "In {base}" | crates/ui/src/work_tree_badge.rs:15, 54 | HAVE | u12: SessionRow.tree_badge | core? | A |
| Work tree badge: dirty dot, tooltip "In {base}, N uncommitted files" | crates/ui/src/work_tree_badge.rs:11, 84 | HAVE | u12: SessionRow.tree_badge | core? | A |
| PR badge on the row, click opens it | crates/ui/src/shell.rs:14630 | HAVE | u12: github plugin at .session-badges | - | C |
| Subagent count on the row | crates/ui/src/shell.rs:14659, 13282 | HAVE | u12: kept | - | A |
| Remote session glyph (monitor, or cloud in compact) | crates/ui/src/shell.rs:14670, 13175 | HAVE | u12: monitor. Not driven: mock has no remote device | template? | A |
| Selected row: white card with shadow in light | crates/ui/src/shell.rs:14138, 14385 | HAVE | u12: card 255/254 sampled in light, Off inset on; shots u12-zgx-off-insettrue-light, u12-gpui-off-insettrue-light | template? | A |
| Row hover wash fades over 150 ms | crates/ui/src/shell.rs:13585 | HAVE | u12: motion.HOVER_MS 150 | template? | A |

### Session row content (compact)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| One-line row, 29 px | crates/ui/src/shell.rs:2314, 13609 | HAVE | u12: shot u12-zgx-compact-status | - | A |
| Status glyph leads the row, time trails | crates/ui/src/shell.rs:13292, 13801 | HAVE | u12: shot u12-zgx-compact-status; working glyph is a dashed ring where gpui draws braille dots | template? | A |
| Fixed trailing slot swaps time, archive, jump legend | crates/ui/src/shell.rs:13765 | HAVE | u12: kept; sidebar_jump_hints test | - | A |
| PR badge and work tree badge before the slot | crates/ui/src/shell.rs:13782 | HAVE | u12: tree_badge in compact, .session-badges | core? | A |
| Project filter or folder name hidden under show_label off | crates/ui/src/shell.rs:13660 | HAVE | u12: kept | - | A |

### Hover actions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Archive on hover with shortcut tooltip | crates/ui/src/shell.rs:14216 | HAVE | u12: kept | - | A |
| Unarchive on hover (archived shelf) | crates/ui/src/shell.rs:14220 | HAVE | u12: kept | - | A |
| Pin or Unpin on hover, "Pin chat" tooltip | crates/ui/src/shell.rs:14245 | HAVE | u12: ds.sidebar.pin_chat / unpin_chat | template? | A |
| Settle or Un-settle on hover | crates/ui/src/shell.rs:14268, 14308 | HAVE | u12: Inbox rows | core? | C |
| Lead chevron shows on hover or when folded | crates/ui/src/shell.rs:13983 | MISSING | u12: left, no step threads (U26) | core? | C |
| Archive pill follows a still pointer down the list | crates/ui/src/shell/spaces.rs:2222, crates/ui/src/shell.rs:14230 | UNSURE | u12: not provable synthetically: Reina hand list | template? | A |

### Hover card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card beside the row, frosted, no press | crates/ui/src/shell.rs:14726, 14892 | HAVE | u12: W 280; shots u12-zgx-hover-card, u12-gpui-hover-card | - | A |
| Timing: opens after 150 ms, instant within 400 ms of the last close | crates/ui/src/shell.rs:14906 | HAVE | u12: 150 ms, instant inside 400 ms; dwell frames in report | template? | A |
| Title line | crates/ui/src/shell.rs:14864 | HAVE | u12: one line as gpui | - | A |
| Project line with its icon | crates/ui/src/shell.rs:14795 | HAVE | u12: tile lead, Monogram | template? | A |
| Device line | crates/ui/src/shell.rs:14798 | HAVE | u12: kept | - | A |
| Branch line | crates/ui/src/shell.rs:14805 | HAVE | u12: kept | - | A |
| Harness and model line "Claude · Opus" | crates/ui/src/shell.rs:14812 | HAVE | u12: HARNESS_NAMES + model | core? | A |
| "Opened by {parent}" line | crates/ui/src/shell.rs:14820 | HAVE | u12: opened_by | core? | A |
| "N subagents running" line | crates/ui/src/shell.rs:14827 | HAVE | u12: subagents line | template? | A |
| "Error occurred" line | crates/ui/src/shell.rs:14838 | HAVE | u12: failed line | template? | A |
| PR footer "#N title" | crates/ui/src/shell.rs:14872 | HAVE | u12: kept | - | C |
| Time ago line (zgx only) | - | HAVE | u12: kept, zgx only by name | - | - |

### Right-click session menu, item by item

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rename | crates/ui/src/shell.rs:16864 | HAVE | u12: menu order as gpui; shot u12-zgx-menu | - | A |
| Add plan (when allowed) | crates/ui/src/shell.rs:16879 | MISSING | not ported, SPEC (Mission Control); U26 confirms | core? | C |
| Pin or Unpin | crates/ui/src/shell.rs:16906 | HAVE | u12: kept | - | A |
| Settle or Unsettle (Inbox) | crates/ui/src/shell.rs:16925 | HAVE | u12: on the menu in Inbox | core? | C |
| Expand or Collapse step threads | crates/ui/src/shell.rs:16949 | MISSING | u12: left, no step threads (U26) | core? | C |
| Archive | crates/ui/src/shell.rs:16913 | HAVE | u12: kept | - | A |
| Copy submenu, opens on hover | crates/ui/src/shell.rs:8328 | HAVE | u12: kept | - | A |
| Copy: Path | crates/ui/src/shell.rs:8456 | HAVE | u12: kept | - | A |
| Copy: Zeron conversation link, toast | crates/ui/src/shell.rs:8461, 8505 | HAVE | u12: kept | - | A |
| Copy: harness conversation link (Codex) | crates/ui/src/shell.rs:8466, links.rs:49 | HAVE | u12: kept | - | A |
| Copy: Harness session ID | crates/ui/src/shell.rs:8473 | HAVE | u12: kept | - | A |
| Delete... with "Delete session?" dialog | crates/ui/src/shell.rs:16982, 17083 | HAVE | u12: kept | - | A |
| Delete copy for a Cloud chat ("and its Cloud machine") | crates/ui/src/shell.rs:17072 | HAVE | u12: cloud copy; not driven, no Cloud on a dead edge | template? | A |
| Move to > sections, New section (zgx only) | - | HAVE | u12: zgx only, kept by name; refused with the notice while can_place says no; test "a section can't be made"; falsified | - | - |

### Rename inline

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Double-click a row edits the title in place | crates/ui/src/shell.rs:14997, 13726 | HAVE | u12: shots u12-zgx-rename, u12-gpui-rename | - | A |
| Rename reveals what hides the row (opens disclosure, section, pages Archived, opens the sidebar) | crates/ui/src/shell/spaces.rs:6697 | HAVE | u12: tests/sidebar_shelves.test.luau "a rename opens"; falsified | template? | A |
| "Clear the project filter to rename this session" notice | crates/ui/src/shell/spaces.rs:6717, 6756 | HAVE | u12: toast + opens the sidebar | template? | A |

### Drag and drop

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Drag a row to Pinned, to a section, or back to its group; pins reorder | crates/ui/src/shell/spaces.rs:4237, 4573 | HAVE | u12: driven Draft row into a section; shots u12-zgx-drag-dropped, u12-gpui-drag | - | A |
| Gap preview, neighbours slide, source slot collapses | crates/ui/src/shell/spaces.rs:4178, 7292 | HAVE | u12: kept; mid-drag not shot on zgx, driver has no hold | - | A |
| Lifted row rides the pointer, returns home on cancel | crates/ui/src/shell/spaces.rs:4408, 4468 | HAVE | u12: kept; feel on Reina hand list | - | A |
| Edge autoscroll while dragging (48 px band, 12 per 16 ms) | crates/ui/src/shell.rs:2329, crates/ui/src/shell/spaces.rs:4875 | HAVE | u12: kept | - | A |
| Drop on the page: split or chat mention | crates/ui/src/shell/split.rs:824, crates/ui/src/shell/chat_dropzone.rs:32 | HAVE | u12: kept | - | A |
| "Drop here to unpin" when no regular rows remain | crates/ui/src/shell.rs:15571 | HAVE | u12: drop_row regular when no regular rows remain | template? | A |
| Empty space and Archived refuse a drop | crates/ui/src/shell.rs:15643 | HAVE | u12: kept | - | A |

### Keyboard and jump hints

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Cmd held shows Cmd+N on the first nine rows | crates/ui/src/shell/spaces.rs:7370, 7476, crates/ui/src/shell.rs:14175 | HAVE | u12: sidebar_jump_hints test | - | A |
| Cmd+1 to 9 open a row, Ctrl+Tab cycles | crates/ui/src/shell/spaces.rs:6193 | HAVE | u12: kept | - | A |
| Archive and Pin shortcuts | crates/ui/src/shell.rs:14223 | HAVE | u12: kept | - | A |
| New chat and New project shortcuts | crates/ui/src/shell/spaces.rs:5870 | HAVE | u12: kept | - | A |

### Collapsed sidebar, hover peek, resize

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Toggle collapse, width eases | crates/ui/src/shell.rs:12146, 5324 | HAVE | u12: kept; must-stay-green toggle tests | - | A |
| Collapsed floating rail with flyouts (zgx only design) | - | PARTIAL | u12: unchanged, flag off | core? | - |
| Hover peek: pointer at the left edge floats the whole sidebar over the page | crates/ui/src/shell/sidebar_peek.rs:276 | HAVE | u12: tests/sidebar_shelves.test.luau "pointer at the left"; falsified; shots u12-zgx-collapsed, u12-zgx-peek. gpui peek not reachable: it needs an active window | core? | A |
| Peek motion: 120 ms open delay, 300 ms close delay, 120 ms slide, reverses from the painted position | crates/ui/src/shell/sidebar_peek.rs:6, 200 | HAVE | u12: 120/300/120 as sidebar_peek.rs; feel on Reina hand list | core? | A |
| Peek surface: frosted menu glass, inset 8, no shadow on glass | crates/ui/src/shell/sidebar_peek.rs:289 | HAVE | u12: shot u12-zgx-peek | core? | A |
| Peek held by open menu, inline rename, keyboard focus, drag; closed by modals | crates/ui/src/shell/sidebar_peek.rs:95, 119 | HAVE | u12: menu.held (also holds a popup: portals are not inside on_hover), rename, drag, pressed, keys; modals close it. Keys' hold ends at the next press or Escape: zgx has no focus-within signal, so Tab out is not seen. Test "the peek stays" | core? | A |
| Escape dismisses peek, no reopen until the pointer leaves the edge | crates/ui/src/shell/sidebar_peek.rs:244 | HAVE | u12: peek_dismiss, peek_suppressed, keyboard moves to the composer if the panel had it, as sidebar_peek.rs:262; test "the peek stays"; falsified | core? | A |
| Toggle while peeking pins it in place, no reflow | crates/ui/src/shell/sidebar_peek.rs:235 | HAVE | u12: tests/sidebar_shelves.test.luau "toggling the sidebar"; falsified | core? | A |
| Toggle tooltip names peek state | crates/ui/src/shell.rs:21131, 21155 | HAVE | u12: gpui's tooltip is the constant ShortcutId::ToggleSidebar.label() (crates/ui/src/shell.rs:11708), no peek state in it; zgx says the same | template? | A |
| Edge resize 242 to 400 | crates/ui/src/shell.rs:8018 | HAVE | u12: driven: 242 and 400; shot u12-zgx-seam-max | - | A |
| Double-click the edge resets width | crates/ui/src/shell.rs:17355, 20896 | HAVE | u12: tests/sidebar_shelves.test.luau "double click on the seam"; falsified | template? | A |
| Bounce nudge at the min and max | crates/ui/src/shell.rs:2437 | HAVE | u12: motion.edge_bounce; 22 frames after a drag past min on Dev 62; feel on Reina hand list | template? | A |
| Hairline highlight on the seam under the pointer | crates/ui/src/shell.rs:17289 | HAVE | u12: shot u12-zgx-seam | - | A |

### List behaviour, notices, empty and loading

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Resort glide when order changes, new rows fade in | crates/ui/src/shell.rs:15292, 15459 | HAVE | u12: kept | - | A |
| Only rows near the viewport are built | crates/ui/src/shell/spaces.rs:6998, 7513 | HAVE | u12: kept; 1000-session measurements in report | - | A |
| Edge fades on the scroll list | crates/ui/src/shell.rs:15604 | HAVE | u12: kept | - | A |
| Overscroll bounce on the list | crates/ui/src/shell.rs:15612 | UNSURE | u12: not synthetic-reachable: Reina hand list | template? | A |
| Connection pill | crates/ui/src/shell.rs:15188 | HAVE | u12: kept | - | A |
| Empty list "No sessions yet" | crates/ui/src/shell.rs:15591 | HAVE | u12: shot u12-zgx-empty | - | A |
| Loading: no skeleton, the empty line until chats arrive | crates/ui/src/shell.rs:15585 | HAVE | u12: shot u12-zgx-loading (first 3 s of a launch) | - | A |
| Pin write notices: "Engine not connected. Sidebar was not changed." and "Waiting for the engine..." | crates/ui/src/shell/sidebar_pins.rs:81, 88 | HAVE | u12: can_place on pin, drag, Move to, New section, section create, edit, delete and reorder; a reorder inside Pinned is no new pin; tests "reordering inside a full Pinned", "a section can't be made"; falsified | core? | A |
| "Couldn't save sidebar changes" and "Couldn't confirm sidebar changes" | crates/ui/src/shell/sidebar_pins.rs:187, 217 | HAVE | u12: place_failed + unconfirmed toasts. Not driven against a refusing engine | core? | A |
| Sidebar still syncing refusal, pin cap of 200 | crates/ui/src/shell/sidebar_sections.rs:115, crates/ui/src/shell/spaces.rs:982, 1062 | HAVE | u12: pin cap falsified; syncing only when signed in, as gpui remote | core? | A |
| Workspace search warmed on focusing a chat (no UI, felt on first @ or file search) | crates/ui/src/shell/search_warm.rs:28 | HAVE | u12: sessions.warm host action on focus | core? | - |
| Thread search scoring: words, title, project, branch, device, PR, archived half | crates/ui/src/shell/thread_search.rs:32 | PARTIAL | u12: unchanged, palette owner | core? | A |

### Project icon

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Repository artwork from known paths, 30 s deadline | crates/ui/src/shell/project_icon.rs:6, 142 | HAVE | u12: kept | - | A |
| Monogram on a hashed palette tone | crates/ui/src/shell/project_icon.rs:60, 71 | HAVE | u12: FNV-1a as gpui; shots u12-zgx-status, u12-gpui-status | - | A |
| Monogram brightens on row hover and selection | crates/ui/src/shell/project_icon.rs:102, 108 | HAVE | u12: Monogram lit | template? | A |
| Tooltip on the row's icon: project, then device | crates/ui/src/shell/project_icon.rs:218, 269 | HAVE | u12: string tooltip "project · device" (one line; gpui two lines, 350 ms) | template? | A |

### Project actions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rename project dialog | crates/ui/src/shell/spaces.rs:11969, 12086 | HAVE | u12: kept | - | A |
| Remove project? dialog naming session count and device | crates/ui/src/shell/spaces.rs:12136, 12144 | HAVE | u12: kept | - | A |

### New project picker

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Palette-glass dialog at Cmd+Shift+N, hint on the header | crates/ui/src/shell/spaces.rs:10596, 11857 | HAVE | apps/zgx/ui/ds/command_palette.luau; proved on Dev 62. Named: top 88 against gpui 232, as Cmd+K | - | A |
| Also a page of Cmd+K, Back returns | crates/ui/src/shell/spaces.rs:11482 | HAVE | apps/zgx/ui/screens/shell/add_project.luau; Luau test "the palette's New project slides"; left arrow and Back return, Esc closes as gpui | - | A |
| Open motion, fade and rise; close motion | crates/ui/src/shell/spaces.rs:10608 | HAVE | `rises` in apps/zgx/ui/ds/command_palette.luau: fade and 2 pt rise, 180 ms. Close is the modal's exit, about 18 frames against gpui 100 ms; frames in u13-report.md | template? | A |
| Devices step, Search devices... | crates/ui/src/shell/spaces.rs:8313 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `devices`; shot u13-zgx-devices-* | - | A |
| A single device skips straight to Home | crates/ui/src/shell/spaces.rs:8368 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `only_device`, page.enter; Dev 62 and Luau test, falsified | template? | A |
| Locations step: Home and drives | crates/ui/src/shell/spaces.rs:8667 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `locations_page`; shot u13-zgx-locations-* | - | A |
| Folders step: listing, descend | crates/ui/src/shell/spaces.rs:9033, 9022 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `folder_page`; click chooses, double click, Enter or right goes in; Luau test, falsified | - | A |
| "This folder" row with path | crates/ui/src/shell/spaces.rs:10919 | HAVE | apps/zgx/ui/screens/shell/add_project.luau: below a location root only, as gpui; Dev 62 | - | A |
| "Added" tag on a folder that is already a project | crates/ui/src/shell/spaces.rs:3618 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `is_added`, Item.tag; shot u13-zgx-added-*, Luau test, falsified | template? | A |
| Hover row buttons: New folder inside | crates/ui/src/shell/spaces.rs:3693 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `folder_item` actions; shot u13-zgx-hover-*, Luau test | core? | A |
| Hover row buttons: Pin or Unpin a folder | crates/ui/src/shell/spaces.rs:3712, 9542 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `shell_add_project_pins`, carried from `project_folder_pins`; Dev 62 restart, Luau test, falsified | template? | A |
| Hover row buttons: Add, Open | crates/ui/src/shell/spaces.rs:3735, 3767 | HAVE | apps/zgx/ui/screens/shell/add_project.luau; shot u13-zgx-hover-*, Luau test, falsified | template? | A |
| Pinned rail beside the browser | crates/ui/src/shell/spaces.rs:10370 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `step_rail`; shots u13-zgx-pins-*, u13-zgx-carried-pins | template? | A |
| Recent rail, parent folders of this device's projects | crates/ui/src/shell/spaces.rs:9568, 10385 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `recent_folders`; Dev 62, Luau test | template? | A |
| Locations rail, current one selected, tooltip path | crates/ui/src/shell/spaces.rs:10400 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `step_rail`; Dev 62, Luau test | template? | A |
| 720 px two-pane card on the Folders step | crates/ui/src/shell/spaces.rs:11828, 11839 | HAVE | apps/zgx/ui/ds/command_palette.luau Page.width, Page.rail; Dev 62 reads 720x493 | template? | A |
| New folder button with shortcut, inline row like a rename | crates/ui/src/shell/spaces.rs:9360, 10428, 11545 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `name_row`; Dev 62 on disk | core? | A |
| New folder row animates in and out, error fades under it | crates/ui/src/shell/spaces.rs:10552, 10585 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `name_shown`; frames in u13-report.md | core? | A |
| git init toggle in the new folder row | crates/ui/src/shell/spaces.rs:10438, 10453 | HAVE | `projects.create_folder` in apps/zgx/src/projects.rs; on disk with `.git` and without, Dev 62 | core? | A |
| Query offers "Create folder X in Y" | crates/ui/src/shell/spaces.rs:11009 | HAVE | apps/zgx/ui/screens/shell/add_project.luau page.tail; shot u13-zgx-create-*, Luau test, falsified | core? | A |
| "Update Zeron on this device to create folders" for older hosts | crates/ui/src/shell/spaces.rs:9485 | HAVE | apps/zgx/ui/screens/shell/add_project.luau create_folder; Luau test, falsified; wire text from rpc_probe on Dev 62. A remote device through the relay not driven | core? | A |
| Show hidden folders toggle, Cmd+Shift+. | crates/ui/src/shell/spaces.rs:9521, 11519 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `toggle_hidden`, `includeHidden` in src/projects.rs; Dev 62 by key and button, Luau test, falsified | template? | A |
| Drop a folder from Finder: overlay "Drop to add project" | crates/ui/src/shell/spaces.rs:10268, 11890, 11934 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `dropped`, `drop_card`; apps/zgx/tests/project_drop.rs dispatches the platform events, falsified. Real Finder drag left for Reina's hand | core? | A |
| Search folders finds matches anywhere under Home, "In Home" | crates/ui/src/shell/spaces.rs:8406, 3553 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `in_home`; Dev 62, shot u13-zgx-inhome | - | A |
| Index status "Indexing..." or "Searching..." | crates/ui/src/shell/spaces.rs:10702 | HAVE | apps/zgx/ui/screens/shell/add_project.luau page.status; Luau test, falsified. Dev index answered too fast to see the word | template? | A |
| Home index warmed on entry, released on close | crates/ui/src/shell/spaces.rs:8450 | HAVE | apps/zgx/ui/screens/shell/add_project.luau; Luau test | - | A |
| From GitHub results to clone here | crates/ui/src/shell/spaces.rs:10909 | HAVE | apps/zgx/ui/screens/shell/add_project.luau; Luau test | - | A |
| Paste a git URL: "Clone owner/repo here" | crates/ui/src/shell/spaces.rs:3495, 3794 | HAVE | apps/zgx/ui/screens/shell/add_project.luau; Dev 62 row, Luau test | - | A |
| Clone progress on the button "Cloning X..." | crates/ui/src/shell/spaces.rs:11658 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `add_label`; Luau test, falsified. A real clone not run on Dev | template? | A |
| Cloud repositories step, Private and On device tags | crates/ui/src/shell/spaces.rs:8649, 10861, 10870 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `cloud_page`; new_project_cloud tests | - | A |
| Cloud empty: "No repositories found" and hint | crates/ui/src/shell/spaces.rs:11103 | HAVE | apps/zgx/ui/screens/shell/add_project.luau; new_project_cloud tests | - | A |
| Crumb trail: New project > device > location > folders | crates/ui/src/shell/spaces.rs:11152 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `step_bar`; Dev 62, Luau test | template? | A |
| Deep paths fold into a "..." menu | crates/ui/src/shell/spaces.rs:3850, 10224 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `fold_menu`; shot u13-zgx-fold-menu, Luau test, falsified | template? | A |
| Back button and left and right arrow keys | crates/ui/src/shell/spaces.rs:11569, 10092 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `picker_keys`; Dev 62, Luau test | template? | A |
| Edit path (Cmd+L), pen button, click the empty trail | crates/ui/src/shell/spaces.rs:9635, 11456, 11599 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `edit_path`; Dev 62, Luau test | template? | A |
| Tab completion with ghost text | crates/ui/src/shell/spaces.rs:9790, 9894 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `path_completion`, Page.ghost; Dev 62, Luau test | template? | A |
| Typing `name/` or a path ending in a separator descends | crates/ui/src/shell/spaces.rs:8925 | HAVE | apps/zgx/ui/screens/shell/add_project.luau:471 `page.typed`, 338 `jump` | - | A |
| Typed path that fails: red border and reason under the field | crates/ui/src/shell/spaces.rs:11369, 11865 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `path_error`; shot u13-zgx-patherror, Luau test | template? | A |
| Error friendly words: no folder, not a folder, no access | crates/ui/src/shell/spaces.rs:3291 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `says`. It read no host failure before U13 (all "Something went wrong"); fixed, Dev 62, falsified | - | A |
| Retry button on a load error | crates/ui/src/shell/spaces.rs:11091 | HAVE | apps/zgx/ui/screens/shell/add_project.luau page.note; Dev 62 on an unreadable folder, shot u13-zgx-retry, Luau test, falsified | template? | A |
| Empty states: No devices, locations, folders, matches | crates/ui/src/shell/spaces.rs:11101-11132 | HAVE | apps/zgx/ui/screens/shell/add_project.luau:457, 683, 899 | - | A |
| Loading words "Loading locations..." | crates/ui/src/shell/spaces.rs:11144 | HAVE | apps/zgx/ui/screens/shell/add_project.luau:374, 682, 745 | - | A |
| Footer key hints per step | crates/ui/src/shell/spaces.rs:11690 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `step_foot`; shots | template? | A |
| Footer buttons: Cancel, primary with Cmd+Enter ("Add X", "Open X", "Create X") | crates/ui/src/shell/spaces.rs:11657, 11779 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `foot_button`; shots | template? | A |
| Adding a known folder just opens it | crates/ui/src/shell/spaces.rs:9177 | HAVE | apps/zgx/ui/screens/shell/add_project.luau:96 loop to `route.new_chat(p.id)` | - | A |
| Optimistic row, rollback on failure, inline error | crates/ui/src/shell/spaces.rs:9215, 9246 | PARTIAL | apps/zgx/ui/screens/shell/add_project.luau `M.add`: inline error done; no optimistic row, the sidebar row waits for the engine | template? | A |
| Return to composer: new chat in the project with the caret in the composer | crates/ui/src/shell/spaces.rs:4134, 4137 | HAVE | apps/zgx/ui/screens/shell/add_project.luau `refocus_chat`; Dev 62 reads Message focused after a new and a known project | template? | A |

### Message badges and route badge (assigned files, not sidebar surfaces)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Message pill for structured context: comments | crates/ui/src/badges.rs:37, crates/ui/src/transcript.rs:1775 | PARTIAL | apps/zgx/src/chat.rs:150 `split_comments`, carried as attachments to apps/zgx/ui/ds/user_message.luau:215; zgx draws its own shape | core? | A |
| Message pill: quoted selection, terminal | crates/ui/src/badges.rs:22 | PARTIAL | apps/zgx/src/chat.rs:151 `split_quotes` for quotes; no terminal split among the three at apps/zgx/src/chat.rs:150-152 | core? | A |
| Message pill: pull request | crates/ui/src/badges.rs:20 | MISSING | apps/zgx/src/chat.rs:150-152 parts comments, quotes, annotations only | core? | C |
| Pill hover card, one row per item (location, tag L or R, body) | crates/ui/src/badges.rs:73 | UNSURE | apps/zgx/ui/ds/user_message.luau not read to the detail; transcript region should settle it | core? | A |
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


## New chat page and whole pages

### New chat canvas

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Headline "What should we work on?" over the composer | crates/ui/src/composer.rs:14571 | PARTIAL (Mac proof U27-M25) | U27 part 4: `#new-chat-headline` in screens/chat/composer.luau (and the v2 copy): 30 on a 38 line, its foot 18 over the 28 above the pill (gpui `HERO_HEADLINE_*`), centred on the composer, there with a new chat's form only and fading out as it sends; `chat.home.headline` in both locales; Luau `the chat page's parts carry the names plugins place by` (falsified: shown on a session). Size, ink and place over the art: U27-M25 | plugin? | A |
| Playbook hero: question replaces the headline, subtitle line under it | crates/ui/src/composer.rs:14549, crates/ui/src/composer.rs:14578 | MISSING | U27 part 4: left. It shows only for a started playbook, and Playbooks (rows `-` below) are not built: gpui reads `zeron_engine::playbooks` in-process and zgx's host has no zeron-engine dependency and no playbook RPC. Landing: host `playbooks.list/create/start` (crates/engine/src/playbooks.rs's parse, folders and template) or an engine RPC, then the question and subtitle in `#new-chat-headline`'s place | core? | A |
| Project chip in the composer footer | crates/ui/src/composer.rs:14191 | HAVE | apps/zgx/ui/screens/chat/composer.luau:967 `project = project, projects = where.projects`; drawn by apps/zgx/ui/ds/composer.luau:534; confirmed real project list via `Where.bind` | - | A |
| Project picker search box "Search projects…" | crates/ui/src/pickers.rs:2855 | HAVE | apps/zgx/ui/ds/composer.luau:603 `submenu(locale.t("ds.composer.project.label"), project, choices, 1, locale.s("ds.composer.project.search"), {`; wired at apps/zgx/ui/screens/chat/composer.luau:355 | - | A |
| "Don't work in a project" row | crates/ui/src/pickers.rs:5281 | HAVE | apps/zgx/ui/ds/composer.luau:547 "What working in no project is"; apps/zgx/ui/screens/chat/where.luau:40 `M.NO_PROJECT = "none"`; label "No project" | - | A |
| "New project" row in the project picker | crates/ui/src/pickers.rs:5298 | HAVE | apps/zgx/ui/screens/chat/composer.luau:970 `on_new_project` loads `@app/screens/shell/add_project` and calls `add.open()` | - | A |
| Project picker, recent or sectioned rows and scrollbar | crates/ui/src/pickers.rs:5270 | PARTIAL (Mac proof U27-M26) | U27 part 4: read: gpui's list is flat too (pickers.rs `space-list`, no sections or recents), as zgx's Dropdown is, with its search and None / New project under a rule (ds/composer.luau `project_chip`). Its scroll budget (gpui 152 tall) and scrollbar: U27-M26 | template? | A |
| Plan switch beside the project chip | crates/ui/src/composer.rs:13026 | HAVE | Stale cell (U27 part 4 read): `plan_chip()` stands beside the project chip in the pill's toolbar (ds/composer.luau, `#composer-plan`), not in the access panel; tests composer_habits, composer_place, shell_keyboard | template? | A |
| Device popover "Search devices…" | crates/ui/src/pickers.rs:5028, crates/ui/src/pickers.rs:2862 | HAVE | Stale cell (U27 part 4 read): a new chat's own device chip in the draft row with its search (ds/composer.luau `ds.composer.device.search`); tests chat_where ("another device brings its projects…", "a device out of reach…") | template? | A |
| Checkout chip: Current checkout or New worktree | crates/ui/src/composer.rs:14468, crates/ui/src/pickers.rs:4695, crates/ui/src/pickers.rs:7092 | HAVE | Stale cell (U27 part 4 read): its own chip in the draft row (ds/composer.luau `CHECKOUTS`), hidden on Cloud; tests chat_where ("a send in a new worktree…", "a local checkout of a ref…") | template? | A |
| Ref or branch picker on a new chat | crates/ui/src/composer.rs:14468 | HAVE | apps/zgx/ui/screens/chat/composer.luau:980 `branches = where.branches`; apps/zgx/ui/screens/chat/where.luau:19 "Refs: the project's branches from git where it is (`ListRefs`...)" | - | A |
| Attach button on the hero composer | crates/ui/src/composer.rs:14199 | HAVE | apps/zgx/ui/screens/chat/composer.luau:985 `on_attach = function()`; composer-pills region covers attachment detail | - | A |
| Hero anchor: composer rises to 0.3 with widgets open, glides to 0.5 when collapsed or all off | crates/ui/src/shell.rs:2413, crates/ui/src/shell.rs:17496 | MISSING | apps/zgx/ui/screens/chat/composer.luau:936 `expanded = shown_new` floats it over the middle with no second anchor; no home grid exists to raise for (rg `home_grid`, `collapsed` on chat screens: nothing relevant) | core? | C |
| Wallpaper picture behind New chat | crates/ui/src/shell.rs:2814, crates/ui/src/shell.rs:17602 | HAVE | apps/zgx/ui/screens/shell/page.luau:316 `ds.Wallpaper { effect = appearance.effect_now, ...`; picture at :334 `ds.wallpaper.Picture { src = image.path ...` | - | A |
| Effect None | crates/ui/src/settings.rs:148 | HAVE | apps/zgx/ui/ds/wallpaper.luau:56 `M.EFFECTS = { "none", ...`; default read at :160 | - | A |
| Effect Dither | crates/ui/src/new_thread_background_effects.rs:297 | HAVE | apps/zgx/ui/ds/wallpaper.luau:235 `scene.layer_shader = effects.dither` | - | A |
| Effect ASCII | crates/ui/src/new_thread_background_effects.rs:220 | HAVE | apps/zgx/ui/ds/wallpaper.luau:238 `scene.layer_shader = effects.ascii` | - | A |
| Effect Halftone | crates/ui/src/new_thread_background_effects.rs:262 | HAVE | apps/zgx/ui/ds/wallpaper.luau:241 `scene.layer_shader = effects.halftone`, selectable at apps/zgx/ui/screens/settings/wallpaper.luau:22 | - | A |
| Effect Scanlines | crates/ui/src/new_thread_background_effects.rs:206 | HAVE | apps/zgx/ui/ds/wallpaper.luau:244 `scene.layer_shader = effects.scanlines`, selectable at apps/zgx/ui/screens/settings/wallpaper.luau:22 | - | A |
| Effects adapt to light and dark paper | crates/ui/src/new_thread_background_effects.rs:220, crates/ui/src/new_thread_background_effects.rs:262 | PARTIAL (Mac proof U27-M27) | U27 part 4: ASCII takes the paper too: ds/effects.luau `ascii` params[0].w from ds/wallpaper's `light()`; on light paper the dark parts take the glyphs, inked in their colour over a picture lifted towards white (gpui `ascii_pixels`), and the wallpaper's key names the paper so a scheme change redraws it. Halftone and scanlines already did. Shader output not testable headless: U27-M27 | template? | A |
| Crossfade when the picture or effect changes | crates/ui/src/new_thread_background_effects.rs:31 | HAVE | apps/zgx/ui/ds/wallpaper.luau:155 `local FADE = 320`, and the comment "the new fades in over the old as the old fades out" | - | A |
| Wallpaper bottom fade into the canvas | crates/ui/src/new_thread_background_mask.rs:256 | HAVE | apps/zgx/ui/ds/wallpaper.luau:204 `fade = function() return { 0, if read(props.faded, true) then (box.height or 0) else 0 }` | - | A |
| Composer cutout: picture masked out under the pill at 0.5 reveal | crates/ui/src/new_thread_background_mask.rs:9, crates/ui/src/new_thread_background_mask.rs:129, crates/ui/src/new_thread_background_mask.rs:207 | HAVE | Stale cell: U10 `ART_MASK` (ds/wallpaper.luau) with the pill's cutout at reveal 0.5 (screens/shell/frame.luau `wall.mask`, ds/composer_surface); U10's Mac shots u10-sbs-* | core? | A |
| Hero height: 72 percent of the window, 760 max, top anchored | crates/ui/src/shell.rs:2411, crates/ui/src/shell.rs:2809 | HAVE | Stale cell: U10 screens/shell/frame.luau `HERO_RATIO, HERO_MAX = 0.72, 760`; Luau appearance_frame "The art's hero is the window's 72%, 760 at most…" | template? | A |
| Hero height shrinks to the pill's bottom while widgets are raised | crates/ui/src/shell.rs:17610 | MISSING | No raise state in apps/zgx/ui/screens/shell/page.luau; no widget grid to raise for | core? | C |
| Frosted-mode wallpaper opacity 0.84 | crates/ui/src/shell.rs:2410, crates/ui/src/shell.rs:2801 | PARTIAL (Mac proof U27-M27) | U27 part 4 read: screens/shell/frame.luau `HERO_FROSTED = 0.84` while the material sees through (U10); its look on Frost: U27-M27 | template? | A |
| Strip backdrop under the tab strip on inset shell | crates/ui/src/shell.rs:17618 | PARTIAL (Mac proof U27-M27) | U27 part 4 read: U10 keeps the art under the tab strip with Inset card on and off (u10 "Off band" fix, sampled top band gpui 81,47,27 / zgx 79,45,26); the inset blend on a real window: U27-M27 | template? | A |
| Wallpaper hands off to the chat background on send | crates/ui/src/shell.rs:17680 | PARTIAL (Mac proof U27-M27) | U27 part 4 read: with Chat background on, the hero's art leaves (180 ms fade) as the pane's own `frame.Layer` (kind chat) comes in (U10); gpui crossfades the two on the transcript's route clock instead of each layer's own: U27-M27 | core? | A |
| Decode off the thread and prewarm before the canvas shows | crates/ui/src/shell.rs:17526, crates/ui/src/new_thread_background_effects.rs:368 | PARTIAL (Mac proof U27-M27) | U27 part 4 read: ds/wallpaper.luau `decode = "sync"` (U10: no blank frame between pictures); whether the first New chat after launch pops: U27-M27 | core? | A |
| Right pane on New chat: Terminal | crates/ui/src/shell.rs:5347, crates/ui/src/shell.rs:5376 | MISSING | apps/zgx/ui/screens/shell/view.luau:10 comment "A new chat shows none"; panel state is per session | core? | C |
| Right pane on New chat: Browser, kept while the draft has content | crates/ui/src/shell.rs:3566, crates/ui/src/shell.rs:4808 | MISSING | Same apps/zgx/ui/screens/shell/view.luau:10; rg `canvas_browser`, `prune` in apps/zgx: empty | core? | C |
| Home panel scroll with top and bottom edge fades | crates/ui/src/shell.rs:18082 | MISSING | No home panel in apps/zgx/ui/screens/chat/home.luau (63 lines, slot and first-project state only) | core? | C |
| Home panel card: bordered, composer-wide, opaque surface | crates/ui/src/shell.rs:18089 | MISSING | Same file; rg `home-panel`, `new-work` in apps/zgx: empty | core? | C |

### Needs you, Running, Recent cards (top of the Home panel)

U27 part 4: all rows Usage C, left. zgx has no Home panel: the Inbox page (U26) carries what needs you; three columns under the new chat composer would be a second door to it and to the sidebar's running rows. Not cheap: the columns, need rows with their Answer/Review/Open, the collapse ghost and the dim tween.

Search for this whole table: rg `Needs you`, `card-needs`, `work_card`, `triage`, `overview_chats` in apps/zgx/ui/screens, ui/ds, ui/account, src, plugins-builtin: empty. The zgx sidebar row carries a status for each chat (apps/zgx/ui/screens/shell/sidebar.luau:447 "Waiting on you beats working"), which is the same data in another place, not these cards.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Three-column card row inside the Home panel | crates/ui/src/shell/triage.rs:1363 | MISSING | See table note | core? | C |
| Needs you column: bell, title, count | crates/ui/src/shell/triage.rs:1370 | MISSING | See table note | core? | C |
| Need row: tint dot, title, meta line, click opens | crates/ui/src/shell/triage.rs:1449 | MISSING | See table note | core? | C |
| Need row Answer button (questions) | crates/ui/src/shell/triage.rs:1424 | MISSING | Answering exists only inside the chat (apps/zgx/ui/screens/chat/asks.luau); nothing lists asks across chats | core? | C |
| Need row Review button (plans) | crates/ui/src/shell/triage.rs:1424 | MISSING | See table note | core? | C |
| Need row Open button (failed, task, decision) | crates/ui/src/shell/triage.rs:1437 | MISSING | See table note | core? | C |
| Need meta: "Plan ready · N steps", "Asks: ...", "Asking", "Supervisor · why", "Task · reason", "Failed 5m ago" | crates/ui/src/shell/triage.rs:1546 | MISSING | See table note; Supervisor and Task kinds also need those features | core?/engine? | C |
| Failed and NotSent rows tint danger | crates/ui/src/shell/triage.rs:1535 | MISSING | See table note | core? | C |
| "N more waiting" row (opens the waiting list) | crates/ui/src/shell/triage.rs:1321 | MISSING | See table note | core? | C |
| "N more in the tray" row with the tray shortcut hint | crates/ui/src/shell/triage.rs:1323 | MISSING | See table note; the tray itself is composer-pills' | core? | C |
| Mark read: count swaps to the button when hovering Needs you with unread chats | crates/ui/src/shell/triage.rs:1354, crates/ui/src/shell/triage.rs:1379 | MISSING | See table note | core? | C |
| Answered row collapses and fades out (leaving ghost) | crates/ui/src/shell/triage.rs:1187 | MISSING | See table note | core? | C |
| Running column: gauge, title, count, "N more" with shortcut hint | crates/ui/src/shell/triage.rs:1391, crates/ui/src/shell/triage.rs:1330 | MISSING | See table note | core? | C |
| Running row meta: project · Working or N agents | crates/ui/src/shell/triage.rs:1222 | MISSING | See table note | core? | C |
| Recent column: clock icon, last three settled chats | crates/ui/src/shell/triage.rs:1404, crates/ui/src/shell/triage.rs:1466 | MISSING | See table note; the sidebar lists chats but no "Recent" group on New chat | core? | C |
| Recent row meta: project · Done 5m ago, green dot when completed | crates/ui/src/shell/triage.rs:1486 | MISSING | See table note | core? | C |
| Empty column dims to 45 percent with a tween | crates/ui/src/shell/triage.rs:1336, crates/ui/src/shell/triage.rs:1660 | MISSING | See table note | core? | C |

### Home panel widgets

U27 part 4: all rows Usage C, left. Needs gpui's engine RPCs (`GetGitActivity`, `ListListeningServices`, `GetSystemStats`, crates/engine/src/home_widgets.rs) opened in `apps/zgx/src/settings.rs` ENGINE_METHODS or a host module, the GitHub plugin's PR list for the PR card, polling only while shown, and the masonry grid with its customize popover: a page of its own, not cheap.

Search for this whole table: rg `GetSystemStats`, `GetGitActivity`, `ListListeningServices`, `GetTodayRuns`, `home_widgets`, `Customize`, `This Mac` in apps/zgx/src and apps/zgx/ui/screens: empty for all RPCs. All RPCs exist in the engine.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Collapse pill: house icon, live summary ("2 to review · 1 failing · 34 commits", or "Home") | crates/ui/src/home.rs:329, crates/ui/src/home.rs:1782 | MISSING | See table note | core? | C |
| Collapse chevron rotates, grid fades and slides 8 px | crates/ui/src/home.rs:351, crates/ui/src/home.rs:1825 | MISSING | See table note | core? | C |
| Customize button (widget icon, opens popover) | crates/ui/src/home.rs:1733 | MISSING | See table note | core? | C |
| Customize popover: Widgets heading, five toggles (Pull requests, Git activity, This Mac, Running services, CI failures) | crates/ui/src/home.rs:35, crates/ui/src/home.rs:369 | MISSING | See table note | core? | C |
| Customize popover: Running services By Zeron or All ports | crates/ui/src/home.rs:394 | MISSING | See table note; zgx panel Ports has no scope | core? | C |
| Two-column masonry packing by estimated rows | crates/ui/src/home.rs:722 | MISSING | See table note | template? | C |
| Widgets poll only while visible (3 s stats, 5 s services, 120 s git and PRs) | crates/ui/src/home.rs:27, crates/ui/src/home.rs:139 | MISSING | See table note | core? | C |
| Pull requests card: count, scope trigger | crates/ui/src/home.rs:771 | PARTIAL | apps/zgx/plugins-builtin/github/board.luau is the plugin's PR board page; no card on New chat, no follow-composer scope | plugin? | C |
| PR scope menu: All projects, each repo, follows the composer's project | crates/ui/src/home.rs:437, crates/ui/src/home.rs:621 | MISSING | rg `composer_pr_scope`, `All projects` in apps/zgx/plugins-builtin/github: empty | plugin? | C |
| PR empty lines: "Nothing waiting on you", "X has no GitHub repository", Loading, error | crates/ui/src/home.rs:792, crates/ui/src/home.rs:827 | MISSING | See PR card row | plugin? | C |
| "Waiting on your review · N" group, up to four rows with author | crates/ui/src/home.rs:805 | PARTIAL | apps/zgx/src/plugins/github.rs:295 asks filter `reviewing`, plugin board has the list; not this widget | plugin? | C |
| "Yours · N" group, up to five rows with review state | crates/ui/src/home.rs:816, crates/ui/src/home.rs:1317 | PARTIAL | Plugin board again (`apps/zgx/plugins-builtin/github/board.luau`), not a Home widget; pr-git region owns the labels | plugin? | C |
| PR row: icon, title, repo#n, CI glyph, right label, click opens PR | crates/ui/src/home.rs:1329 | PARTIAL | apps/zgx/plugins-builtin/github/board.luau:2 "Pull requests: a page of the GitHub plugin's own" has rows that open a PR; not on Home | plugin? | C |
| Git activity card: project menu with commit counts | crates/ui/src/home.rs:872, crates/ui/src/home.rs:925 | MISSING | See table note; apps/zgx/plugins-builtin/git has history per repo, no 14-day rollup | core? | C |
| Git chart: big commit count, "commits · 14 days", +N and -M | crates/ui/src/home.rs:1441 | MISSING | See table note | core? | C |
| Git chart: bars with weekday initials, last day lit | crates/ui/src/home.rs:1479, crates/ui/src/home.rs:1523 | MISSING | See table note | core? | C |
| Git chart: per-day hover chip "Mon, Oct 5 · 3 commits" | crates/ui/src/home.rs:1537 | MISSING | See table note | core? | C |
| This Mac card: device name, green dot, "10 CPU · 32 GB · 1.0 TB disk" | crates/ui/src/home.rs:972 | MISSING | See table note; Settings Devices are machines, no stats | core? | C |
| CPU, Mem, Disk meters with percent | crates/ui/src/home.rs:1023, crates/ui/src/home.rs:1051 | MISSING | See table note | core? | C |
| Meter hover chip: "42% of 10 cores", "12 / 32 GB" | crates/ui/src/home.rs:1110 | MISSING | See table note | core? | C |
| This Mac: "Unavailable on this system" | crates/ui/src/home.rs:986 | MISSING | See table note | core? | C |
| Running services card, mode label in the count slot | crates/ui/src/home.rs:1135 | PARTIAL | apps/zgx/ui/screens/panel/previews.luau:2 "The dev servers running for a session" via `previews.watch`; one chat's, in the panel home, not machine-wide | core? | C |
| Service row: dot, :port, project / worktree or command, framework, click opens localhost | crates/ui/src/home.rs:1164 | PARTIAL | apps/zgx/ui/screens/panel/previews.luau:12 fields `id, name, port, url, project...`; opens in a browser tab, per chat only | core? | C |
| "Nothing listening" and "+N more listening" | crates/ui/src/home.rs:1145, crates/ui/src/home.rs:1212 | PARTIAL | Panel home lists a chat's services; no machine-wide empty line or overflow count | core? | C |
| CI failures card: "All checks passing" | crates/ui/src/home.rs:1236 | MISSING | See table note | plugin? | C |
| CI row: failing check name, repo#n, age, click opens PR | crates/ui/src/home.rs:1241 | MISSING | rg `GetChangeRequest` use for a check name on a list: not in plugin board; See table note | plugin? | C |
| Today's runs | crates/ui/src/inbox.rs:233 | MISSING | Lives in Inbox (`GET_TODAY_RUNS`), not on the Home panel since `d150555a1`; rg `GetTodayRuns` in apps/zgx: empty. tasks-supervisor region owns the row | core? | C |

### Agent updates: foot card, Update all, Prepare Restart

U27 part 4: the B row is a stale cell (built, below); the `-` rows (foot card, Update all dialog, Prepare Restart) left: not Usage A or B, and Update all restarts devices and the app (part 5 owns app updates).

Trap: `apps/zgx/ui/screens/engine/update.luau` "Restart to update" is the engine's own update, not agents.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Foot-of-page card on New chat, one agent: marks, title, device | crates/ui/src/shell/harness_updates.rs:353, crates/ui/src/shell.rs:17796 | MISSING | rg `home-harness-update`, `agent updates`, `update available` on New chat in apps/zgx/ui/screens: empty. Update shows only on Settings > Providers | core? | - |
| Title by phase: available, waiting for idle, Preparing, Downloading, Updating, Verifying, updated, failed, check failed | crates/ui/src/shell/harness_updates.rs:395 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:940 `busy = c.updating()`; one busy state, no phase words | core? | - |
| "N agent updates" and "N agents updated" titles, device suffix, "· disconnected" | crates/ui/src/shell/harness_updates.rs:388, crates/ui/src/shell/harness_updates.rs:417 | MISSING | No multi-agent roll-up in apps/zgx; rg `agent updates`: empty | core? | - |
| Overlapping brand marks stack | crates/ui/src/shell/harness_updates.rs:163 | MISSING | See foot card row | core? | - |
| Activity spinner, green check all updated, danger triangle on failure | crates/ui/src/shell/harness_updates.rs:425 | MISSING | See foot card row | core? | - |
| Card expands to a scrolling list, click outside collapses, keyboard Enter and Space | crates/ui/src/shell/harness_updates.rs:522, crates/ui/src/shell/harness_updates.rs:766 | MISSING | See foot card row | core? | - |
| Per-agent row: mark, name, device, detail line, check when updated, tooltip with error or manual command | crates/ui/src/shell/harness_updates.rs:592 | PARTIAL | Per-agent card version and Update at apps/zgx/ui/ds/provider_card.luau:934; no detail line or manual-command tooltip | core? | - |
| Row text: "a → b", "Version x available", "Waiting for the current run", "Preparing update…", Installing, Verifying, "Updated to x", "Couldn't check for updates" | crates/ui/src/shell/harness_updates.rs:127 | MISSING | apps/zgx/src/agents.rs:565 sends only `latest`, policy and `updating`, not phase text | core? | - |
| "Disconnected · reconnect to update" | crates/ui/src/shell/harness_updates.rs:601 | MISSING | See foot card row | core? | - |
| Update action | crates/ui/src/shell/harness_updates.rs:109 | HAVE | apps/zgx/src/agents.rs:281 `.call("ApplyHarnessUpdate", params)`; apps/zgx/ui/screens/settings/providers.luau:307 `host.call("agents.update", id)` on the card's button | - | - |
| "View steps" action, opens Providers on that device | crates/ui/src/shell/harness_updates.rs:111, crates/ui/src/shell/harness_updates.rs:257 | MISSING | rg `View steps`, `manual_command`, `manualCommand` in apps/zgx: empty | core? | - |
| Cancel action while waiting, preparing or downloading | crates/ui/src/shell/harness_updates.rs:113 | MISSING | rg `CancelHarnessUpdate` in apps/zgx: empty | core? | - |
| "Retry update" and "Check again" | crates/ui/src/shell/harness_updates.rs:116, crates/ui/src/shell/harness_updates.rs:118 | MISSING | rg `CheckHarnessUpdates` in apps/zgx: empty; on error only a toast at apps/zgx/ui/screens/settings/providers.luau:309 | core? | - |
| Update policy per agent | crates/ui/src/settings/harnesses.rs:58 | HAVE | apps/zgx/src/agents.rs:297 `.call("SetHarnessUpdatePolicy", params)`; apps/zgx/ui/screens/settings/providers.luau:678 `agents.set_update_policy`; settings region owns the gpui row | - | - |
| "Update all" pill on the card, at two or more items | crates/ui/src/shell/harness_updates.rs:451, crates/ui/src/shell/harness_updates.rs:1760 | MISSING | rg `Update all`, `UpdateHarnesses` in apps/zgx: empty | core? | - |
| Update all dialog title "Update N machines?" and "Zeron x · N agent updates" line | crates/ui/src/shell/harness_updates.rs:1153, crates/ui/src/shell/harness_updates.rs:1425 | MISSING | See Update all pill row | core? | - |
| Update all table: Machine, Zeron, Agents, running columns; "This app · restarts last" | crates/ui/src/shell/harness_updates.rs:1511 | MISSING | See Update all pill row | core? | - |
| "N skipped" fold with name and reason (not connected, update on that device) | crates/ui/src/shell/harness_updates.rs:1569 | MISSING | See Update all pill row | core? | - |
| Warning "N running threads will be interrupted and can resume after the restart." | crates/ui/src/shell/harness_updates.rs:1161 | MISSING | See Update all pill row | core? | - |
| "Continue threads after restarts" checkbox | crates/ui/src/shell/harness_updates.rs:1639 | MISSING | See Update all pill row | core? | - |
| Dialog Cancel and Update, Escape closes | crates/ui/src/shell/harness_updates.rs:1705, crates/ui/src/shell.rs:8766 | MISSING | See Update all pill row | core? | - |
| Prepare Restart: run `PREPARE_RESTART`, update each device, app restarts last | crates/ui/src/shell/harness_updates.rs:1331, crates/ui/src/shell/harness_updates.rs:1370 | MISSING | rg `PrepareRestart` in apps/zgx: empty | core? | - |
| Failure toasts: "Could not update everything", "The app update failed", "Agent update (device): ..." | crates/ui/src/shell/harness_updates.rs:1356, crates/ui/src/shell/harness_updates.rs:1402, crates/ui/src/shell/harness_updates.rs:922 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:309 one toast `couldnt_update`; the other two have no flow | core? | - |
| Usage limit auto-resume watch fed from this module | crates/ui/src/shell/harness_updates.rs:1067 | HAVE | Stale cell (U27 part 4 read): src/chat.rs watches `WatchLimitResumes` for each open chat and feeds the composer's limit notice (Resume at reset, Cancel through `chat.limit` arm/cancel); Settings > Providers Auto-resume (part 1b). Tests composer_habits "a limit says who and when…", chat_threads "the limit card offers Switch or Wait…", settings_in_place "Providers: Auto-resume…" | core? | B |

### Onboarding, the 3-step setup

U27 part 4: the one D row left ("How Tasks and plans work, in Docs →"): zgx has no Docs route (below) for it to open.

zgx's path is its own, longer: 9 steps signed in and 4 without (apps/zgx/ui/screens/onboarding/state.luau:21-22), so rows below mark job equivalence, not step order.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Replaces the shell until finished, `onboardingCompleted`, fresh install only | crates/ui/src/shell.rs:4318 | HAVE | apps/zgx/ui/screens/onboarding/state.luau:48 `M.device_done = ui.persist("onboarding_done", ...`; own window, then `ui.invoke("app.open_main")` at apps/zgx/ui/screens/onboarding/actions.luau:309 | - | - |
| Full-window column page, fixed frame so Back and Continue never move | crates/ui/src/onboarding.rs:298 | HAVE | apps/zgx/ui/screens/onboarding/init.luau:145 `return Onboarding.Frame {`; apps/zgx/ui/ds/onboarding_frame.luau:206 `function M.Step` draws the shared footer | - | - |
| Step pills: Welcome, Your agents, Done; current outlined, checkmark on past | crates/ui/src/onboarding.rs:474 | PARTIAL | apps/zgx/ui/screens/onboarding/init.luau:27 comment "The dots are the frame's"; dots, not named pills | template? | - |
| "Step N of 3" footer text | crates/ui/src/onboarding.rs:850 | PARTIAL | Onboarding.Step takes `step` and `count` (apps/zgx/ui/screens/onboarding/appearance.luau:22), drawn as dots; no words | template? | - |
| Body fades between steps; header and footer hold still | crates/ui/src/onboarding.rs:311 | UNSURE | ds.Onboarding.Frame has its own motion; needs a run to compare | template? | - |
| Welcome: logo and "Welcome to Zeron" | crates/ui/src/onboarding.rs:594 | HAVE | apps/zgx/ui/locales/en.json:2459 `"title": "Welcome\nto Zeron"`, drawn by apps/zgx/ui/screens/onboarding/signin.luau:66 `local TITLE = ui.t("onboarding.signin.title")` | - | - |
| Welcome: pitch line naming phone and this Mac | crates/ui/src/onboarding.rs:616 | HAVE | apps/zgx/ui/locales/en.json:2461-2463 three lines (phone, machines, cloud); apps/zgx/ui/screens/onboarding/signin.luau:67 `LINES`; richer than one sentence | - | - |
| Sign in to sync | crates/ui/src/onboarding.rs:571 | HAVE | apps/zgx/ui/locales/en.json:2469 "Create an account" and :2467 "I already have an account"; apps/zgx/ui/screens/onboarding/signin.luau:248 | - | - |
| Use without an account | crates/ui/src/onboarding.rs:575 | HAVE | apps/zgx/ui/screens/onboarding/signin.luau:254 `aside = Onboarding.Quiet { label = ui.t("onboarding.skip_for_now")` | - | - |
| "Signed in as email" in place of the choice | crates/ui/src/onboarding.rs:552 | PARTIAL | A kept session passes over Sign in (apps/zgx/ui/screens/onboarding/init.luau:7 "A session that was kept starts on the look"); the email is not said on this step | template? | - |
| Appearance hint line "Appearance follows your Mac" | crates/ui/src/onboarding.rs:626 | HAVE | Stronger: a whole step, apps/zgx/ui/screens/onboarding/appearance.luau:37 `ds.AppearancePicker { scheme = ..., frosted = ..., accent = ...` | - | A |
| Sign-in wait page: "Finish logging in", spinner, "Waiting for your browser…", Cancel, Open browser again | crates/ui/src/shell.rs:11119 | PARTIAL | apps/zgx/ui/locales/en.json:2465 "Finish signing in in your browser.", :2468 "Waiting for the browser"; apps/zgx/ui/screens/onboarding/signin.luau:248 cancel; no "Open browser again" (rg in onboarding: empty) | template? | - |
| Sign-in canceling page | crates/ui/src/shell.rs:10869 | MISSING | rg `Canceling` in apps/zgx/ui/screens/onboarding: empty | core? | - |
| "Sync is ready": Bring my work, Start fresh, Switch now, Later | crates/ui/src/shell.rs:10909 | MISSING | rg `Bring my work`, `Start fresh`, `Switch now` in apps/zgx: empty; zgx has no local-to-synced switch step | engine? | - |
| "Setting up sync", handover spinner, "Switching to your synced workspace…" | crates/ui/src/shell.rs:10936 | MISSING | Same search | engine? | - |
| "Bringing your work over": import progress "Importing session N of M" | crates/ui/src/shell.rs:10969 | MISSING | Same search, rg `Importing` in apps/zgx: empty | engine? | - |
| "Your work is synced" and Continue | crates/ui/src/shell.rs:11029 | MISSING | Same search | engine? | - |
| "Import didn't finish": Later, Retry import | crates/ui/src/shell.rs:11050 | MISSING | Same search | engine? | - |
| "Restart to finish": Quit Zeron, Stop daemon and quit | crates/ui/src/shell.rs:11074 | MISSING | Same search | engine? | - |
| "Create your workspace" | crates/ui/src/shell.rs:19587 | HAVE | apps/zgx/ui/locales/en.json:2507 "Name your organization"; apps/zgx/ui/screens/onboarding/org.luau; `Failed` line at apps/zgx/ui/locales/en.json:2508 | - | - |
| "Or continue in a workspace you belong to" | crates/ui/src/shell.rs:19542 | PARTIAL | apps/zgx/ui/screens/onboarding/org.luau:53 `local org = actions.existing_org(orgs)` then `actions.work_in(org)`: picks one by itself; no list to choose from | template? | - |
| "Use a different account", "Cancel sync setup" | crates/ui/src/shell.rs:19621 | PARTIAL | apps/zgx/ui/screens/onboarding/appearance.luau:27 Sign out on the first signed-in step; no back out on org | template? | - |
| Log in gate "Log in to Zeron", wide Log in button | crates/ui/src/shell.rs:19420 | PARTIAL | Onboarding Sign in does this at setup; apps/zgx/ui/screens/shell/init.luau:349 "Signed out here...: setup again" returns to setup instead of a gate page | template? | - |
| Engine start failed gate with Retry | crates/ui/src/shell.rs:19401 | UNSURE | Did not find a shell gate; rg `Retry` on shell init: empty. Needs engine failure run; palette-chrome may own | core? | - |
| "Signed out" card, Retry local mode | crates/ui/src/shell.rs:18662 | MISSING | rg `Retry local mode`, `Signed out` in apps/zgx/ui/screens: empty | core? | - |
| Agents step titles: "Your agents", "Install an agent", Looking, Couldn't check | crates/ui/src/onboarding.rs:655 | HAVE | apps/zgx/ui/screens/onboarding/providers.luau:217 `ui.t("onboarding.providers.title_install")`; apps/zgx/ui/locales/en.json:2555-2560 | - | - |
| "Found Claude Code and Codex on this Mac" names the agents | crates/ui/src/onboarding.rs:669 | PARTIAL | apps/zgx/ui/locales/en.json:2560 says "Found # agents"; count, not names | template? | - |
| Agents step uses Settings Providers' rows | crates/ui/src/onboarding.rs:683 | HAVE | apps/zgx/ui/screens/onboarding/providers.luau:1 "in Settings → Providers' own cards (ds.ProviderCard)"; install row at :170 | - | - |
| Toolbar: refresh and device switcher, including Cloud | crates/ui/src/onboarding.rs:649, crates/ui/src/onboarding.rs:713 | MISSING | rg `refresh`, `device` in apps/zgx/ui/screens/onboarding/providers.luau: empty; "this Mac" only. Settings > Providers has the picker (apps/zgx/ui/screens/settings/providers.luau:730) | core? | - |
| Agent updates row on the agents step | crates/ui/src/onboarding.rs:706 | MISSING | See Agent updates foot card | core? | - |
| Skip for now while none are installed or unavailable | crates/ui/src/onboarding.rs:817 | HAVE | apps/zgx/ui/screens/onboarding/providers.luau:204 `aside = ui.show(checked, Onboarding.Quiet { label = ui.t("onboarding.skip_for_now")` | - | - |
| Continue dimmed until an agent is installed | crates/ui/src/onboarding.rs:823 | HAVE | apps/zgx/ui/screens/onboarding/providers.luau:207 `disabled = function() return kind() == "looking" or checked() end` | - | - |
| Done: check badge and "You're all set" | crates/ui/src/onboarding.rs:768 | HAVE | apps/zgx/ui/locales/en.json:2496; apps/zgx/ui/screens/onboarding/done.luau:94 `Onboarding.Form {` with tick rows | - | - |
| Done: "Sync on · 2 agents ready" | crates/ui/src/onboarding.rs:775 | PARTIAL | apps/zgx/ui/screens/onboarding/done.luau:74 and :80 rows say synced or local; agents count is not stated | template? | - |
| Done: "How Tasks and plans work, in Docs →" | crates/ui/src/onboarding.rs:781 | MISSING | No Docs in apps/zgx; rg `docs` in apps/zgx/ui/screens/onboarding: empty | core? | D |
| Done: "Add your first project" when none | crates/ui/src/onboarding.rs:788 | PARTIAL | apps/zgx/ui/screens/onboarding/done.luau:92 finishes to the main window, then apps/zgx/ui/screens/chat/home.luau:13 `first_project()` empty state offers Add a project | template? | - |
| Done: Start | crates/ui/src/onboarding.rs:831 | HAVE | apps/zgx/ui/screens/onboarding/done.luau:90 `label = ... ui.t("onboarding.done.open_zeron")`, `on_click = actions.finish` | - | - |
| Back | crates/ui/src/onboarding.rs:801 | HAVE | apps/zgx/ui/screens/onboarding/done.luau:88 `back = Onboarding.Back { on_click = props.on_back }` | - | - |
| Knob `ZERON_ONBOARDING=<step>` | crates/ui/src/onboarding.rs:41 | HAVE | apps/zgx/src/main.rs:23 doc `ZERON_ZGX_STEP=<step>`; apps/zgx/ui/screens/onboarding/state.luau:57 `ui.shared("onboarding.start", "signin")` | - | - |

### What's New

U27 part 4: all rows Usage D, left: gpui's release data (crates/ui/whats_new.toml), its bundled pictures and 38 live visuals (shell/intros) are its own; a card and dialog without them would say nothing. The Help menu rows belong with part 5's links.

Search for this whole table: rg `whats_new`, `What's New`, `Got it`, `See what`, `zeron_docs`, `zeron-docs` in apps/zgx/ui/screens, ui/ds, src, plugins-builtin: empty. apps/zgx/Cargo.toml:97 depends on `zeron-proto`, not `zeron-docs`. apps/zgx/ui/screens/onboarding/state.luau:45 keeps an empty `M.NEWS = {}` placeholder for a future news page.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Post-update card above the sidebar foot, one release | crates/ui/src/shell/whats_new.rs:509, crates/ui/src/shell.rs:15674 | MISSING | See table note | plugin?/core? | D |
| Card hero: live visual, or picture, or accent gradient with logo | crates/ui/src/shell/whats_new.rs:556 | MISSING | See table note | core? | D |
| Card entrance: 500 ms delay, spring rise | crates/ui/src/shell/whats_new.rs:91, crates/ui/src/shell/whats_new.rs:696 | MISSING | See table note | core? | D |
| Card shine sweep, once | crates/ui/src/shell/whats_new.rs:539 | MISSING | See table note | core? | D |
| Card text: "New · v0.2.137", first feature title, "+ N improvements and fixes", "See what's new →" | crates/ui/src/shell/whats_new.rs:607, crates/ui/src/shell/whats_new.rs:649 | MISSING | See table note | core? | D |
| Card dismiss × with tooltip Dismiss, marks seen | crates/ui/src/shell/whats_new.rs:651 | MISSING | See table note | core? | D |
| Card opens highlights, or the changelog with every release since last seen expanded | crates/ui/src/shell/whats_new.rs:336 | MISSING | See table note | core? | D |
| Boot logic: show once per version, skip during onboarding, advance silently | crates/ui/src/shell/whats_new.rs:56 | MISSING | See table note; `crates/docs` `resolve` is reusable | core? | D |
| Dialog Highlights: logo, "What's new?", "v... · date" | crates/ui/src/shell/whats_new.rs:757 | MISSING | See table note | core? | D |
| Feature section: title, description, details, picture or live visual | crates/ui/src/shell/whats_new.rs:113 | MISSING | See table note | core? | D |
| "Improvements and fixes" section with optional small visuals | crates/ui/src/shell/whats_new.rs:190 | MISSING | See table note | core? | D |
| Section stagger: 80 ms each | crates/ui/src/shell/whats_new.rs:298 | MISSING | See table note | core? | D |
| Dialog Changelog: back arrow, "Every release, newest first." | crates/ui/src/shell/whats_new.rs:766 | MISSING | See table note | core? | D |
| Changelog release row: chevron, date, "Version x", "(N updates)", fold | crates/ui/src/shell/whats_new.rs:814 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:384 "Release notes" row opens the GitHub tag page via `host.invoke("open_url", ...`; in-app list is not there | core? | D |
| "View changelog →" and "Got it" | crates/ui/src/shell/whats_new.rs:899, crates/ui/src/shell/whats_new.rs:911 | MISSING | See table note | core? | D |
| Frosted modal glass | crates/ui/src/shell/whats_new.rs:927 | MISSING | See table note | template? | D |
| Hidden while the sync flow overlay is up | crates/ui/src/shell/whats_new.rs:713 | MISSING | See table note | core? | D |
| Help menu trigger on the rail, tooltip Help | crates/ui/src/shell/whats_new.rs:388 | HAVE | Stale cell (U27 part 5 read): screens/shell/rail.luau `help()`, `#rail-help` with tooltip Help; Luau app_rail | core? | D |
| Help menu: Docs | crates/ui/src/shell/whats_new.rs:427 | MISSING | No Docs route | core? | D |
| Help menu: What's New | crates/ui/src/shell/whats_new.rs:435 | MISSING | See table note | core? | D |
| Help menu: Keyboard shortcuts | crates/ui/src/shell/whats_new.rs:447 | HAVE | Stale cell (U27 part 5 read): rail.luau `help-keybindings` opens Settings > Shortcuts; Luau app_rail | template? | D |
| Help menu: Star Zeron on GitHub | crates/ui/src/shell/whats_new.rs:459 | HAVE | Stale cell (U27 part 5 read): rail.luau `help-star` opens the repo; Luau app_rail | core? | D |
| Help menu: Agent updates with a count | crates/ui/src/shell/whats_new.rs:468 | MISSING | See Agent updates | core? | D |
| Live visuals on loop, reduced motion freeze, end-of-loop fade | crates/ui/src/shell/intros.rs:401, crates/ui/src/shell/intros.rs:427 | MISSING | rg `claude-config`, `working-now-tree`, `compaction-morph`, `new-chat-cards` in apps/zgx: empty | core? | D |
| Visuals, 4 since ids: tasks-home, mission-tabs, sidebar-mission, supervisor-conversation | crates/ui/src/shell/intros.rs:406 | MISSING | Same search | core? | D |
| Visuals, composer and transcript: claude-config, claude-command-cards, compaction-card, compact-ahead, compaction-morph, answer-pill, answer-pill-hero, text-annotation | crates/ui/src/shell/intros/release.rs:40 | MISSING | Same search; each redraws a surface, so a port can use pictures instead | core? | D |
| Visuals, tasks and triage: working-now-tree, task-mentions, gather-tasks, task-drag, task-depends, triage-tray, new-chat-cards, plan-approve-task, child-pane-tabs | crates/ui/src/shell/intros/release.rs:40 | MISSING | Same search | core? | D |
| Visuals, phones: phone-slash-popup, phone-subagents-pill, phone-chat-background, android-parity | crates/ui/src/shell/intros/release.rs:40 | MISSING | Same search | core? | D |
| Visuals, frame and settings: rail-update, settings-updates, settings-close, settings-tree, window-frame, swipe-dot, tab-drag, keep-awake | crates/ui/src/shell/intros/release.rs:40 | MISSING | Same search | core? | D |
| Visuals, others: skills-page, worktree-follow, live-preview, project-picker | crates/ui/src/shell/intros/release.rs:40 | MISSING | Same search | core? | D |
| Release pictures: bundled webp and jpg set | crates/ui/src/whats_new.rs:21 | MISSING | `zeron_docs::images` is not a zgx dep; crates/ui/assets/whats_new holds 95 files | core? | D |
| Release data: 10 entries in crates/ui/whats_new.toml | crates/ui/src/whats_new.rs:6 | MISSING | Same Cargo.toml note | core? | D |

### Docs route

U27 part 4: all rows Usage D, left: the 53-article corpus (crates/ui/docs) is not bundled in zgx; the route without it is empty.

Search for this whole table: rg `docs_search`, `Search docs`, `zeron_docs`, `Zeron docs`, `in-app docs` in apps/zgx/ui/screens, ui/ds, src, plugins-builtin: empty. Route set in apps/zgx/ui/screens/shell/route.luau:9 is home, session, settings, plugin. A plugin could add a page (`pages.add`), but the bundle is not in the SDK.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Docs route, back-forward entry | crates/ui/src/shell/docs.rs:25, crates/ui/src/shell.rs:17442 | MISSING | See table note | core? | D |
| Left list, 232 px, Overview row | crates/ui/src/shell/docs.rs:129, crates/ui/src/shell/docs.rs:178 | MISSING | See table note | core? | D |
| Search box "Search docs…" filtering the list | crates/ui/src/shell.rs:4094, crates/ui/src/shell/docs.rs:192 | MISSING | See table note | core? | D |
| "No articles match." | crates/ui/src/shell/docs.rs:173 | MISSING | See table note | core? | D |
| Section headings: Basics, Agents, Work, Tools, iPhone | crates/ui/src/shell/docs.rs:153, crates/ui/docs/index.toml:5 | MISSING | See table note | core? | D |
| Article row with its own icon, selected tab tween | crates/ui/src/shell/docs.rs:112, crates/ui/src/shell/docs.rs:157 | MISSING | See table note | core? | D |
| Overview: "Zeron docs" and the subtitle | crates/ui/src/shell/docs.rs:237 | MISSING | See table note | core? | D |
| Overview: section cards, up to three columns, icon, title, blurb, hover blend | crates/ui/src/shell/docs.rs:243 | MISSING | See table note | core? | D |
| Article: breadcrumb "Docs › Section", Docs link goes home | crates/ui/src/shell/docs.rs:312 | MISSING | See table note | core? | D |
| Article: title | crates/ui/src/shell/docs.rs:406 | MISSING | See table note | core? | D |
| Article: action buttons (Open Tasks, Open Supervisor, Open Inbox, Open Usage, Open Pull requests, Open changelog, Settings › X, article) | crates/ui/src/docs.rs:71, crates/ui/src/shell/docs.rs:329 | MISSING | See table note; most targets also missing | core? | D |
| Article: markdown body | crates/ui/src/shell/docs.rs:430 | MISSING | See table note; zgx has a transcript markdown renderer to reuse | core? | D |
| Article: Tip callout from a blockquote | crates/ui/src/shell/docs.rs:505 | MISSING | See table note | core? | D |
| Article: `zeron://` links run an action | crates/ui/src/docs.rs:67, crates/ui/src/shell/docs.rs:444 | MISSING | See table note | core? | D |
| Article: bundled images with border, or alt text | crates/ui/src/shell/docs.rs:455 | MISSING | See table note; 89 image references in crates/ui/docs | core? | D |
| Article: Previous and Next cards | crates/ui/src/shell/docs.rs:346 | MISSING | See table note | core? | D |
| Scroll with edge fade, one scroller per article | crates/ui/src/shell/docs.rs:85 | MISSING | See table note | core? | D |
| Bundled corpus: 53 articles in 5 sections | crates/ui/docs/index.toml | MISSING | See table note. `crates/docs` has `search` and `neighbors` ready | core? | D |

### Skills page

Search for this whole table: rg `SkillsPage`, `Try now`, `Move to Trash`, `disabled_skills`, `Use this skill` in apps/zgx: empty. `skill` hits are only the `$` completion path.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Skills route, rail item | crates/ui/src/shell/skills.rs:139, crates/ui/src/app_rail.rs:60 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; `#rail-skills` after Tasks (app_rail.rs order) opens `/plugin/zeron/skills`, the page loaded as it first shows (page.luau `boundary.screen`); Luau skills_page "the rail opens every agent's skills…" | plugin?/core? | B |
| Sidebar swap: "Skills" title, All skills, Harnesses heading | crates/ui/src/shell/skills.rs:279, crates/ui/src/shell.rs:3463 | PARTIAL | U27 part 4: zgx keeps its chats' sidebar on every page: All skills and each agent are a row of filters over the cards (`#skills-tabs`), the page's own title names the one shown; no Harnesses heading (default for Reina) | core? | B |
| Per-agent filter with brand mark and count | crates/ui/src/shell/skills.rs:299 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; each offered agent's mark (ds.AgentMark bare) and its count, All skills first; Luau skills_page (counts, the filter narrowing and naming the page); looks U27-M28 | core? | B |
| Page title and "N skills" | crates/ui/src/shell/skills.rs:354 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; 20 medium title, 13 subtitle "N skills" (ICU plural, both locales); Luau skills_page | core? | B |
| "Loading skills…" and "Could not load skills: ..." | crates/ui/src/shell/skills.rs:364 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; the subtitle says so while it lists and when the host refuses (an older host without the action: "this version of Zeron can't list them"); Luau skills_page "a list the host refuses says why…" | core? | B |
| "No skills installed for this harness." | crates/ui/src/shell/skills.rs:408 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; `#skills-none` under the filters; Luau skills_page Move to Trash test (an agent left with none) | core? | B |
| Grid, two columns by width, fades on filter change | crates/ui/src/shell/skills.rs:367, crates/ui/src/shell/skills.rs:386 | PARTIAL (Mac proof U27-M28) | U27 part 4: screens/skills (init, store), host src/skills.rs; two columns from min(width, 880) - 56 >= 560, one below (gpui's numbers), the grid built again with a 150 ms fade as the filter or the list changes; widths and fade: U27-M28 | core? | B |
| Skill card: tile, title, description, hover | crates/ui/src/shell/skills.rs:429 | PARTIAL (Mac proof U27-M28) | U27 part 4: screens/skills (init, store), host src/skills.rs; 34 tile (radius 0.3, the magic stick in gpui's branch ink #c4b4ff / #7f22fe), 13 medium title, 12 description, the card on `$zeron.secondary.bg` washing to `$hover` (gpui block_fill 0.045 and wash 0.08): fills U27-M28 | core? | B |
| One skill grouped across agents | crates/ui/src/shell/skills.rs:104 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; byte-equal copies under one name are one skill with every agent and path (gpui `identity`/`group`); Rust `skills::tests::equal_copies_under_one_name_are_one_skill_across_agents` | core? | B |
| Read a skill: dialog, Title, "Skill", description | crates/ui/src/shell/skills.rs:921, crates/ui/src/shell/skills.rs:937 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; a modal 580 wide: 40 round tile, the switch, More and Close, 20 semibold title, "Skill", the description to three lines; Luau skills_page dialog test; looks U27-M28 | core? | B |
| Dialog agent badges and path `~/...` | crates/ui/src/shell/skills.rs:780, crates/ui/src/shell/skills.rs:957 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; a badge per agent (mark and name) and the folder in mono with home as `~` (host `shown`); Rust skills test, Luau dialog test | core? | B |
| Dialog SKILL.md body rendered as markdown | crates/ui/src/shell/skills.rs:801 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; host `skills.read` (only a path the last list named), front matter left out (store `body`), ds/markdown in a block 42% of the window tall, 160 to 380; Luau dialog test | core? | B |
| "Loading SKILL.md…", "Could not read SKILL.md", "This skill comes from the harness and has no SKILL.md on disk." | crates/ui/src/shell/skills.rs:808, crates/ui/src/shell/skills.rs:816, crates/ui/src/shell/skills.rs:820 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; the three words by state; Luau skills_page "the harness's own skill…" (native, refused read) | core? | B |
| Turn off: "Use this skill" switch, every copy | crates/ui/src/shell/skills.rs:599, crates/ui/src/shell/skills.rs:738 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; the switch turns every copy's path off or on together (`skills_disabled`, a persist kept in screens/chat/invocations), and `$` leaves an off skill out by its path (host rows now carry `path`); Luau skills_page "Use this skill…", chat_invocations "`$` lists the skills…" (falsified: filter removed) | core? | B |
| More menu trigger | crates/ui/src/shell/skills.rs:761 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; `#skill-dialog-more` for a skill on disk only, its menu a ui.popover; Luau dialog tests | core? | B |
| More menu: Open | crates/ui/src/shell/skills.rs:1030 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; host `skills.open` (open with the system; refused in a template preview); Luau skills_page | core? | B |
| More menu: Reveal in Finder | crates/ui/src/shell/skills.rs:1036 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; host `skills.reveal` (files.rs `reveal_in_finder`); Luau skills_page | core? | B |
| More menu: Copy Markdown, "Copied SKILL.md" toast | crates/ui/src/shell/skills.rs:591, crates/ui/src/shell/skills.rs:1042 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; the file's text to the clipboard and the toast, once it was read; Luau skills_page | core? | B |
| Dialog close, Escape closes menu then confirm then dialog | crates/ui/src/shell/skills.rs:530, crates/ui/src/shell/skills.rs:776 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; the menu closes itself first (a panel of its own), then the modal's `on_close` takes back the Uninstall question, then the dialog; Luau dialog test (falsified: one Escape closing it all) | core? | B |
| Uninstall, Moves to Trash confirm: "Every harness that loads it loses it." | crates/ui/src/shell/skills.rs:837, crates/ui/src/shell/skills.rs:863 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; Uninstall turns the foot into the question, Cancel and Move to Trash (danger); Luau dialog and Move to Trash tests | core? | B |
| Move to Trash, failure toast | crates/ui/src/shell/skills.rs:677, crates/ui/src/shell/skills.rs:851 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; host `skills.trash` moves each copy's folder to ~/.Trash under a free name (gpui `move_skill_to_trash`), the card goes and the list is read again; a refusal toasts "Could not move the skill to the Trash: …" and keeps it; Rust `a_skill_goes_to_the_trash_as_its_folder_under_a_free_name`, Luau skills_page (falsified) | core? | B |
| Try now: new chat, picks an agent that has it, seeds the skill | crates/ui/src/shell/skills.rs:612, crates/ui/src/shell/skills.rs:883 | HAVE | U27 part 4: screens/skills (init, store), host src/skills.rs; a new chat on the agent shown if it has the skill, else the new chat's agent if it does, else its first (composer `shared.want_agent`), `$name` at the draft's head standing for its reference (with the agent's own command when it has one); Luau skills_page "Try now…" (falsified: no agent asked) | core? | B |
| `$` skill picker in the composer | crates/ui/src/composer/slash.rs:429 | HAVE | apps/zgx/ui/screens/chat/composer.luau:527 `given["$"] = Invocations.items(catalog, "skill")`; apps/zgx/src/completion.rs:73 `engine::get().call("ListSkills", params)` | - | B |
| Composer pill: skill token in the draft in accent color | crates/ui/src/composer.rs:7819 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:14 "a command's or a skill's in the accent"; token lands via `on_mention` at apps/zgx/ui/ds/composer.luau:253 | - | B |
| Pill link: skill name opens SKILL.md in the app | crates/ui/src/transcript.rs:14965 | MISSING | U27 part 4: left. A skill's token in the draft opens the composer's own menu; opening SKILL.md from it would be the file viewer on a path outside the chat's folder (or the Skills dialog), not reached | core? | B |

### Usage page

zgx's page is Settings > Usage (apps/zgx/ui/screens/settings/usage.luau), not a route with a rail entry. Host path exists: `usage.summary` (apps/zgx/src/usage.rs:24) to `GetUsageSummary`.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Usage whole-page route | crates/ui/src/shell.rs:8805, crates/ui/src/shell.rs:17413 | PARTIAL | U27c: the page, its palette entry and search rows hide while the Usage built-in is off (Luau builtins). apps/zgx/ui/screens/settings/usage.luau:15 `M.ID = "usage"`: a Settings page, not its own route; no rail ring click | core? | B |
| Page title and description | crates/ui/src/usage.rs:1288 | HAVE | apps/zgx/ui/screens/settings/usage.luau:348 `title = ui.t("settings.usage.title")`, description at apps/zgx/ui/locales/en.json:1801 | - | B |
| Token usage header: heading | crates/ui/src/usage.rs:275 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:129 `ui.t("settings.usage.spend.title")` section title; same place | template? | B |
| Metric switch Cost or Tokens | crates/ui/src/usage.rs:282 | HAVE | apps/zgx/ui/screens/settings/usage.luau:177 `ds.Segmented { value = metric, ... { value = "cost" ... { value = "tokens"` | - | B |
| Window switch: Past 24h, 7, 30, 90 days | crates/ui/src/usage.rs:293 | HAVE | apps/zgx/ui/screens/settings/usage.luau:185 `ds.Select { value = days` with window_1, 7, 30, 90; select instead of segmented | - | B |
| Refresh with tooltip, dim while loading | crates/ui/src/usage.rs:303 | PARTIAL (Mac proof U27-M29) | U27 part 4: screens/settings/usage.luau, host src/usage.rs; the button's name is its tooltip ("Refresh usage"), at half opacity while a read is out (`settings_usage_loading`); not caught by a test (the stub answers at once): U27-M29 | template? | B |
| Summary headline, 36 pt | crates/ui/src/usage.rs:425 | PARTIAL (Mac proof U27-M29) | U27 part 4: screens/settings/usage.luau, host src/usage.rs; 36 on a 42 line, semibold, once figures are in (the reading words stay smaller); U27-M29 | template? | B |
| Caption "N sessions · API estimate" | crates/ui/src/usage.rs:339 | HAVE | U27 part 4: screens/settings/usage.luau, host src/usage.rs; "N sessions · API estimate" in dollars, "N sessions" in tokens; the unpriced note on its own line in dollars, now "responses" as gpui says; Luau usage "Usage reads the window…" | template? | B |
| "Excludes N responses on models with no known price" | crates/ui/src/usage.rs:344 | HAVE | apps/zgx/ui/screens/settings/usage.luau:168 `ui.t("settings.usage.unpriced", { n = d.unpriced })` | - | B |
| Per-provider rows: dot, mark, name, sessions, amount, share line | crates/ui/src/usage.rs:348 | PARTIAL (Mac proof U27-M29) | U27 part 4: screens/settings/usage.luau, host src/usage.rs; host `providers` (zeron_proto UsageView, those with any use); each row: the dot (Claude's #d97757, Grok's grey, the rest the text's), the mark, the name, its sessions, its figure, and "N% of cost · X tokens" / "N% of tokens · $X"; Luau usage test. Dots and marks: U27-M29 | core? | B |
| Chart: filled smooth curves, one per provider, brand colors (Claude orange, Grok grey, Codex ink) | crates/ui/src/usage.rs:195, crates/ui/src/usage.rs:491 | PARTIAL | U27 part 4: left as bars (the accent, one a period), on gpui's axis now; curves per agent need the periods' per-agent figures (proto `by_provider`, not sent yet) and ds/chart's area drawn smooth, not reached | core? | B |
| Chart title Daily or Hourly, cost or processed tokens | crates/ui/src/usage.rs:643 | HAVE | U27 part 4: screens/settings/usage.luau, host src/usage.rs; `#usage-chart-title` by window and metric (gpui's four, both locales); Luau usage test | template? | B |
| Y axis ticks and gridlines, nice scale | crates/ui/src/usage.rs:148, crates/ui/src/usage.rs:465 | HAVE | U27 part 4: screens/settings/usage.luau, host src/usage.rs; `M.nice_scale` (gpui's: about four steps of 1, 2 or 5 times a power of ten), labels in a 56 column, a hairline each, the bars scaled to the axis's top; Luau usage test ($0 to $15, 0 to 1.5M; falsified: the peak as the top) | template? | B |
| X axis first, middle, last labels | crates/ui/src/usage.rs:630 | PARTIAL (Mac proof U27-M29) | U27 part 4: screens/settings/usage.luau, host src/usage.rs; first, middle and last period, upper case, 10 point, past the axis column; U27-M29 | template? | B |
| Chart hover: guide line and card with date, per-provider figures, Total | crates/ui/src/usage.rs:550, crates/ui/src/usage.rs:563 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:80 `tooltip = ds.Tooltip { says }`: per-bar "Oct 5: $1.20" | core? | B |
| Totals: Processed, Cached input, Uncached input, Output, Cache savings | crates/ui/src/usage.rs:721 | HAVE | apps/zgx/ui/screens/settings/usage.luau:260-264 `total("tokens", "processed")` through `total("savings", "savings")`; rows, not a grid | - | B |
| Breakdown switch Model or Day or Hour | crates/ui/src/usage.rs:909 | HAVE | apps/zgx/ui/screens/settings/usage.luau:294 `ds.Segmented { value = by, ... }` with `hourly` label at :303 | - | B |
| Model table: mark, name, Cost, Share, Tokens columns | crates/ui/src/usage.rs:798 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:315 row label, `{harness} · {share}`, one figure by metric; no mark | template? | B |
| Period table: per-provider columns, Total, Tokens | crates/ui/src/usage.rs:846 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:318 period name and one figure; no provider columns | core? | B |
| "No activity in this window." | crates/ui/src/usage.rs:792 | HAVE | apps/zgx/ui/screens/settings/usage.luau:313 `ds.EmptyState { icon = "clock-circle", title = ui.t("settings.usage.empty")`; apps/zgx/ui/locales/en.json:1816 | - | B |
| "Reading agent transcripts…" | crates/ui/src/usage.rs:1304 | HAVE | apps/zgx/ui/screens/settings/usage.luau:153 `ui.t("settings.usage.reading")`; apps/zgx/ui/locales/en.json:1803 | - | B |
| "The engine is not connected." and error strip | crates/ui/src/usage.rs:84, crates/ui/src/usage.rs:1301 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:153 `settings.usage.failed` "Couldn't read usage" in the headline slot; no reason | template? | B |
| Providers in the sums: Codex, Claude Code, Grok; rest uncounted in rows | crates/proto/src/usage.rs:59 | HAVE | Shared: apps/zgx/src/usage.rs:15 `zeron_proto::usage` `UsageView`; apps/zgx/ui/screens/settings/usage.luau:24 names those three | - | B |
| Plan limits section: heading, "Updated X · refreshes after each turn" | crates/ui/src/usage.rs:930, crates/ui/src/usage.rs:947 | MISSING | apps/zgx/ui/screens/settings/usage.luau:4 comment "Plan limits stay on Providers' cards (ds/provider_card)" | core? | B |
| Plan card: provider mark, name, plan label | crates/ui/src/usage.rs:1032 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:60 `plan: string` on Settings > Providers | core? | B |
| Plan usage error line | crates/ui/src/usage.rs:1049 | UNSURE | apps/zgx/ui/ds/provider_card.luau:354 region says limit reached words; a probe error needs a run | core? | B |
| Usage blocks per window: label, percent, reset, pace bar, marker | crates/ui/src/app_rail.rs:398 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:106 `meter(label, fraction)`: name, bar, percent. Session and week only, no pace marker | core? | B |
| Pace foot: in reserve or in deficit, Lasts until reset, Runs out in X, Limit reached | crates/proto/src/account_usage.rs:149 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:355 `limit_reached_at` only; rg `in reserve`, `Lasts until`, `Runs out in` in apps/zgx: empty | core? | B |
| Reset words over meters | crates/ui/src/usage.rs:1262 | HAVE | apps/zgx/ui/ds/provider_card.luau:406 `return resets() or locale.s("ds.provider_card.windows")` tooltip | - | B |
| Extra Usage line | crates/ui/src/app_rail.rs:416 | MISSING | rg `extra_usage`, `extraUsage`, `Extra Usage` in apps/zgx src and screens: empty | core? | B |
| Details fold: identity and "Updated X" | crates/ui/src/app_rail.rs:423 | MISSING | rg `Details` on provider card: none of this; usage is not folded | core? | B |
| Account switch trigger, menu "X accounts" | crates/ui/src/usage.rs:1103, crates/ui/src/usage.rs:1168 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:197 `on_switch` behind ⋯ on Settings > Providers; not on a Usage page | core? | B |
| Account row: email, plan, "In use", meters with reset tooltip | crates/ui/src/usage.rs:1198 | HAVE | apps/zgx/ui/ds/provider_card.luau:334 "the one in use marked, its two meters and its actions at the end"; meters at :409 and :410 `meter("ds.provider_card.session", session)` | - | B |
| Account row: reason when not usable | crates/ui/src/usage.rs:1226 | UNSURE | Card has its status lines at apps/zgx/ui/ds/provider_card.luau:354; compare with an expired login | core? | B |

### account_usage surfaces

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Ring source: active accounts' usage, tightest window (ring on the rail) | crates/ui/src/account_usage.rs:24, crates/ui/src/app_rail.rs:139 | HAVE | Stale cell: screens/shell/rail.luau `usage_ring` from `agents.on_device[""]`, the tightest active account; Luau app_rail "the ring says the tightest window…" | core? | B |
| Probe on hover, 30 s minimum between forced | crates/ui/src/account_usage.rs:15 | HAVE | Stale cell: the ring's hover and the accounts panel ask `agents.refresh_device`, forced at most every 30 s (`DEVICE_USAGE_MIN`); Luau model_accounts "opening the panel asks after the usage again" | core? | B |
| Poll every 5 min | crates/ui/src/account_usage.rs:17 | HAVE | Stale cell: src/agents.rs `DEVICE_USAGE_POLL` (5 min) loads every device's accounts again while the app is open | core? | B |
| Re-probe after a finished turn, 60 s floor | crates/ui/src/account_usage.rs:20, crates/ui/src/account_usage.rs:73 | HAVE | U27 part 4: src/agents.rs; `heard_sessions` (from src/sessions.rs's WatchSessions frames): a session on this device whose `lastCompletedTurn` moved (a first sighting only noted) looks at this Mac's usage again 5 s later, not within 60 s of the last forced look (account_usage.rs `note_turns`, `TURN_SETTLE`, `TURN_REFRESH_MIN`); Rust `a_turn_finished_here_looks_again_but_a_first_sighting_and_another_device_do_not` (falsified: a first sighting counted) | core? | B |
| Re-probe at the next window reset | crates/ui/src/account_usage.rs:136 | HAVE | U27 part 4: src/agents.rs; each load schedules the next look at the soonest `resetsAt` ahead of an account in use, plus 3 s (`next_reset`, `RESET_SETTLE`), the sooner of two set looks standing (`schedule_device`); Rust test above | core? | B |
| Optimistic switch, restored on refusal | crates/ui/src/account_usage.rs:165 | HAVE | Stale cell: src/agents.rs `switch_on` marks the row at once and puts the accounts back on a refusal, with the composer's "account not switched" toast (screens/chat/shared.luau `on_account`) | core? | B |

### Background agents and shells pills (composer/background.rs)

Search terms for MISSING rows: rg `background-agents`, `agents_label`, `Open in pane`, `Show thinking`, `Background shells`, `No output yet`, `WatchBackgroundTask` in apps/zgx/ui/screens, ui/ds, src: empty. "Jump to latest" in zgx is the transcript's (apps/zgx/ui/ds/transcript.luau:24), not a shell log's.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Agents pill over the composer: animated glyph, "N agents", "· N done" in green | crates/ui/src/composer/background.rs:521 | HAVE | U17 ui/screens/chat/pills.luau `M.Row`, words gpui's pill row "N Working · ✓ N Done"; Dev 64 `u17-fan-art-dark`. "N agents" stays the a11y label | core? | A |
| Single agent: pill names it, review suffix | crates/ui/src/composer/background.rs:513 | PARTIAL | U17 names it: `Roster.label`, `u17-long-pill-dark`. Review suffix left: nothing in zgx starts a reviewer (rg `StartReview`: empty) | core? | A |
| Dot-grid working glyph with settle fade to done, stopped, failed | crates/ui/src/composer/background.rs:136, crates/ui/src/composer/background.rs:2157 | HAVE | U17 ui/ds/pills.luau `Dots`, `Glyph`, 175 ms clock (`FRAMES` from background.rs); `u17-fan-enter-frames` | template? | A |
| Pill rises and fades in, frosted | crates/ui/src/composer/background.rs:470 | HAVE | U17 pills.luau `enter`, y 4 to 0, 150 ms; fill `$zeron.composer.tint/solid`; `u17-fan-enter-frames` | template? | A |
| Roster popup: heading, Stop all, close | crates/ui/src/composer/background.rs:689 | HAVE | U17 `M.RosterBody`; `u17-roster-art-dark`, `u17-cmp-roster-dark`. Stop all only when a row can stop: Luau test. After review: an in-window card, never a popover, so the composer keeps the keyboard (gpui's roster takes no focus); closes on a press outside, `press_outside`; `u17-ar-roster-dark`. | core? | A |
| Roster row: indent by depth, glyph, title | crates/ui/src/composer/background.rs:787 | HAVE | U17 `Roster.runs` with_nested from the run's doc; test `a run's own spawns are nested`, `a_runs_nested_spawns_are_read_from_its_doc`. Live nested spawn not seen: mock nests none | core? | A |
| Roster row: model tag with brand mark | crates/ui/src/composer/background.rs:1985 | HAVE | U17 `P.ModelTag`, mark by the model's maker (gpui shows the harness mark here; named in u17-report); `u17-cmp-roster-dark` | core? | A |
| Roster row: thinking chip | crates/ui/src/composer/background.rs:816 | HAVE | U17 chip from spawn effort, else the chat's, as gpui. Engine strips a spawn's effort from the doc, gpui the same: u17-report | core? | A |
| Roster row: tokens chip, live token watch | crates/ui/src/composer/background.rs:826, crates/ui/src/composer/background.rs:1197 | HAVE | U17 `chat.roster_watch`, one `WatchDocMessages openingTail` per listed doc while open; 135.5k on Dev 64 and Dev 72 | core? | A |
| Roster row: elapsed, Done, Stopped, Failed | crates/ui/src/composer/background.rs:1976 | HAVE | U17 `Roster.state_text`, `elapsed` from gpui `elapsed_label`; `u17-cmp-roster-dark`, test `the words: elapsed and tokens` | template? | A |
| Roster row: Stop per agent | crates/ui/src/composer/background.rs:778 | HAVE | U17 `stop_run`: `chat.stop_task` by the spawn's call, delegate by `chat.cancel_delegate`; test `Stop on one row stops that row alone`. Luau only: mock harness offers none, as gpui. After review: no host says so in a toast; test `a Stop that can't reach a host says so`. | core? | A |
| Child thread rows with a kind tag, click opens | crates/ui/src/composer/background.rs:849, crates/ui/src/composer/background.rs:882 | HAVE | U17 `Roster.runs` children; `u17-roster-art-light` "Kid", Agent tag, Asking | core? | A |
| Shells pill ">_" "N shells" | crates/ui/src/composer/background.rs:920 | HAVE | U17 `#pills-shells-pill`, words gpui's "N Running"; `u17-cmp-shells-dark` | template? | A |
| Shells popover "Background shells", "N running" | crates/ui/src/composer/background.rs:1071 | HAVE | U17 `ShellsBody`; `u17-shells-output-dark`. After review: an in-window card as the roster; `u17-ar-shells-dark`. | template? | A |
| Shell row: description, latest output line, elapsed | crates/ui/src/composer/background.rs:985 | HAVE | U17 `chat.shell_watch`, `WatchBackgroundOutput` while open; `u17-shells-output-dark` with `ZERON_MOCK_BACKGROUND=1` | core? | A |
| Shell Stop, "Stopping…" state, 15 s timeout | crates/ui/src/composer/background.rs:1878 | HAVE | U17 `ShellStop`; pressed on Dev 64: Stopping…, row gone, opened detail falls back to the list; tests in chat_tasks. After review: gated on gpui's `background-tasks-v1` through `session.shells_stoppable`; test `a device that can't stop a shell`. | template? | A |
| Agent detail panel: head, chips (thinking, tokens, tools) | crates/ui/src/composer/background.rs:1326 | HAVE | U17 `Detail`; `u17-cmp-detail-dark` | core? | A |
| Agent detail: live feed with grouped tool rows | crates/ui/src/composer/background.rs:1465, crates/ui/src/composer/background.rs:1546 | PARTIAL | U17 zgx's own `T.Transcript` in a 300 box (bubble, fold closed), not gpui's flat feed with the tree open; feed look is U21's. `u17-cmp-detail-dark` | core? | A |
| Agent detail: Show thinking or Hide thinking | crates/ui/src/composer/background.rs:1419 | HAVE | U17 `#pills-detail-thinking`; pressed on Dev 64 | core? | A |
| Agent detail: Copy | crates/ui/src/composer/background.rs:1435 | HAVE | U17 `#pills-detail-copy` | core? | A |
| Agent detail: Open in pane | crates/ui/src/composer/background.rs:1451 | HAVE | U17 `#pills-detail-open` | core? | A |
| Shell detail: Copy | crates/ui/src/composer/background.rs:1754 | HAVE | U17 `ShellDetail` | core? | A |
| Shell detail log, tail pinned, Jump to latest | crates/ui/src/composer/background.rs:1771, crates/ui/src/composer/background.rs:1810 | HAVE | U17 `ShellDetail`, pinned to its tail; `u17-shell-detail-dark` | core? | A |
| Shell detail "No output yet" | crates/ui/src/composer/background.rs:1824 | HAVE | U17 `ds.pills.no_output`; test `a shell's row says its latest line` | core? | A |
| Sidebar ring mark with count | crates/ui/src/composer/background.rs:140 | HAVE | apps/zgx/ui/ds/session_row.luau:23 `SessionRow.subagents(n)` "subagents running under it"; fed at apps/zgx/ui/screens/shell/sidebar.luau:463 `subagents = (c.running_subagents or 0) + ...` | - | A |

### Playbooks

U27 part 4: rows Usage `-`, left with the Playbook hero row above: no playbook RPC, gpui reads the files in-process (see that row for the landing).

Search: rg `playbook` in apps/zgx/src, ui/screens, ui/ds, ui/account, plugins-builtin: only `apps/zgx/ui/ds/file_icons_map.luau`. Gpui reads `zeron_engine::playbooks` directly, no RPC.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Settings > Playbooks page | crates/ui/src/shell/playbooks.rs:128, crates/ui/src/shell.rs:9602 | MISSING | See section note | engine? | - |
| New playbook button: creates a file, opens it | crates/ui/src/shell/playbooks.rs:75, crates/ui/src/shell/playbooks.rs:106 | MISSING | See section note | engine? | - |
| Note: "Playbooks are markdown files..." with the folder | crates/ui/src/shell/playbooks.rs:152 | MISSING | See section note | engine? | - |
| Reveal folder | crates/ui/src/shell/playbooks.rs:155 | MISSING | See section note | engine? | - |
| Row: tile, title, source and file name | crates/ui/src/shell/playbooks.rs:202 | MISSING | See section note | engine? | - |
| Row: Start, new chat in the right project, hero question | crates/ui/src/shell/playbooks.rs:28, crates/ui/src/shell/playbooks.rs:233 | MISSING | See section note | engine? | - |
| Built-in triage start, error toast naming `zeron triage` | crates/ui/src/shell/playbooks.rs:37 | MISSING | See section note | engine? | - |
| Row: Edit opens with the system | crates/ui/src/shell/playbooks.rs:250 | MISSING | See section note | engine? | - |
| Row: Delete, second click "Confirm delete", error toast | crates/ui/src/shell/playbooks.rs:89, crates/ui/src/shell/playbooks.rs:265 | MISSING | See section note | engine? | - |

### Coverage notes

- Files with no user-visible surface of their own:
  - crates/ui/src/account_usage.rs: data, probe scheduling and switch for this device's logins; its surfaces are the plan cards above and the rail ring (`app_rail.rs` is frame-nav's). Rows are under "account_usage surfaces".
  - crates/ui/src/new_thread_background_image.rs: decode helper for the picture (one function).
  - crates/ui/src/new_thread_background_mask.rs: cutout, fade and fit geometry; rows above. Its pan and zoom math also feeds Settings > Appearance Adjust (settings region); zgx has that dialog (apps/zgx/ui/screens/settings/appearance.luau:85).
  - crates/ui/src/docs.rs: action parsing and article body cache; rows under Docs.
  - crates/ui/src/whats_new.rs: changelog re-exports and picture decode; rows under What's New.
  - crates/ui/src/shell/intros.rs and crates/ui/src/shell/intros/release.rs: only live visuals for What's New; 34 ids enumerated from `VISUALS` (crates/ui/src/shell/intros/release.rs:40) and 4 from `SINCE_VISUALS` (crates/ui/src/shell/intros.rs:406), not read one by one. Their drawing code was not compared since nothing in zgx plays them.
- Things named in the brief that no longer exist in gpui, so no row:
  - Chat or Work toggle: removed at `d150555a1` ("the Chat/Work toggle, the New task / Mission Control / Running agents tabs and the Working now, Missions and Recent areas widgets are gone"). The project chip's "Don't work in a project" replaced it. Do not port it.
  - Release intro sheets: rg `sheet` in crates/ui/src/shell/intros.rs and crates/ui/src/shell/whats_new.rs: empty. What's New card and dialog are what remain.
  - Today's runs and system stats on Home: system stats is This Mac above. Today's runs moved to Inbox (crates/ui/src/inbox.rs:233), one row above pointing to tasks-supervisor.
  - Greeting: the only greeting in the code is crates/ui/src/inbox.rs:902 `inbox-greeting`; New chat has the headline row.
- Could not fully check:
  - UNSURE rows want a running window on each theme (Frost opacity, light paper, strip backdrop, prewarm pop) or an engine failure. Hard limits forbade running.
  - Project picker grouping was read only far enough to place it; model-picker region should own its row grain.
  - Cursor and Other: crates/proto/src/usage.rs:59 lists only Codex, Claude Code and Grok as token-usage providers, so no Cursor or Other row exists on the token half. On Plan limits, `reports_usage` (crates/proto/src/providers.rs:43) lets every provider but Antigravity and Fx show a card, Cursor included; the plan rows above cover them.
- zgx has and gpui does not (for the plan, not a gap):
  - Intro played over the desktop (apps/zgx/ui/intro.luau), card wall on sign-in (ds/card_wall), Make it yours, Claim username, Member card, Name organization, Invite, Connect GitHub (apps/zgx/ui/screens/onboarding/).
  - First project empty state on New chat (apps/zgx/ui/screens/chat/home.luau:13).
  - Plugin slot on New chat and `#new-chat-background` place; parallax scenes plugin (apps/zgx/plugins-builtin/parallax-scenes) following the pointer (apps/zgx/ui/ds/wallpaper.luau:90).
  - Codex banked resets dialog on Providers (apps/zgx/ui/screens/settings/providers.luau:191).
  - Cloud credits usage (apps/zgx/ui/screens/settings/cloud.luau).
- Ownership overlaps:
  - crates/ui/src/shell/triage.rs is in `_files-composer-pills.txt`. The Needs you, Running, Recent cards are covered here because they sit on this region's page. The tray and pill rows are composer-pills'.
  - crates/ui/src/composer/background.rs is assigned here, though it is the running-agents and shells pill, not the wallpaper. composer-pills should cross-reference these rows.
  - Sign-in gate pages in crates/ui/src/shell.rs:10804-11200 and 19395-19640 are listed under Onboarding since they render through `onboarding::render_page`.
- Other surfaces found that belong to another region:
  - crates/ui/src/shell/settings_updates.rs:304 "Update all" on Settings > Updates and crates/ui/src/shell/settings_updates.rs:56 open with this Mac only.
  - crates/ui/src/app_rail.rs:479 ring hover card and :665 "Click the ring for the Usage page" (frame-nav).
  - crates/ui/src/transcript.rs:14965 skill name link in a chip (transcript).
  - crates/ui/src/composer.rs:13026 Plan switch and crates/ui/src/composer/limit_notice.rs (composer-pills).
  - crates/ui/src/settings/wallpaper_colors.rs theme colors from the picture, crates/ui/src/settings/appearance.rs:1235 picker and Adjust dialog (settings).
  - crates/ui/src/chat_background.rs chat continuation of the wallpaper, crates/ui/src/shell/home_grid_tests.rs tests (frame-nav).
  - crates/ui/src/shell/voice_stage.rs and crates/ui/src/shell/terminal_tabs.rs also read the background (native-hosts, right-side).
  - crates/ui/src/inbox.rs:902 greeting and :233 today's runs (tasks-supervisor).


## Chat header and transcript

Reading key for this region: `apps/zgx/src/chat.rs` `message()` keeps a user entry's text and image parts, an assistant entry's text, reasoning, tool, image, visual and error parts, and a system entry only if it has a `switch` part or a same-chat `handoff`. Everything else is dropped silently: `chat.rs:2565` `.or_else(|| handoff_switch(entry))?` and `chat.rs:2758` `_ => continue`. Many MISSING rows below cite these two lines.

### Chat header

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chat title in the bar | crates/ui/src/shell/tabs.rs:2528 | PARTIAL | apps/zgx/ui/screens/shell/page.luau:503 `id = "page-title"` shows agent mark and title; gpui shows them as session tabs (tab strip itself is frame-nav's row) | template? | A |
| Hand off thread button (arrows glyph) | crates/ui/src/shell/handoff.rs:57 | MISSING | Searched `handoff`, `Hand off`, `hand_off` in ui/screens, ui/account, src: only the seam reader chat.rs:2618 | core? | O |
| Hand off button dimmed while busy or no targets | crates/ui/src/shell/handoff.rs:86 | MISSING | Same search; no button to dim | core? | O |
| Hand off menu: Continue in this thread (agent and model rows, in-place switch) | crates/ui/src/shell/handoff.rs:164 | MISSING | Same search. Composer model picker may switch agents (composer-pills or model-picker region); this menu does not exist | core? | O |
| Hand off menu: Continue in a new thread | crates/ui/src/shell/handoff.rs:172 | MISSING | Searched `ContinueInNewThread`, `continue_in`: empty | core? | O |
| Hand off menu: Hand off to project (folder rows for a project-less chat) | crates/ui/src/shell/handoff.rs:180 | MISSING | Same search; empty | core? | O |
| Right pane toggle with animated sidebar glyph and shortcut tooltip | crates/ui/src/shell/tabs.rs:2481 | HAVE | apps/zgx/ui/screens/shell/title_bar.luau:154 `ds.SidebarIcon { open = props.files, side = "right", size = 16 }`; toggles via fit.toggle_panel, tooltip names cmd+r | - | - |
| +N and -N change counts on the pane toggle | crates/ui/src/shell/tabs.rs:2499 | MISSING | apps/zgx/ui/screens/shell/title_bar.luau:145 button holds the icon only. Searched `#titlebar-actions` in plugins-builtin excluding SDK docs: empty | core? | C |

### User message row (RowKind::User)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Right-aligned user bubble with markdown | crates/ui/src/transcript.rs:11301 | HAVE | apps/zgx/ui/ds/transcript.luau:1522 `UserMessage {` draws the bubble; apps/zgx/ui/ds/user_message.luau passes `breaks = true` to Markdown | - | A |
| Show more and Show less on a long message (fade, chevron, a11y labels) | crates/ui/src/transcript.rs:9465 | HAVE | apps/zgx/ui/ds/user_message.luau:352 `ds.user_message.show_less`; height eases, fades at foot, Collapse and Expand labels at :331 | - | A |
| Collapsing near the end keeps the bubble in view (scroll follows the tween) | crates/ui/src/transcript.rs:4128 | UNSURE | apps/zgx/ui/ds/transcript.luau holds the reading place on width change; a collapse near the end needs running to see. Settle: fold a long last prompt at the end of a chat | - | - |
| Image attachment thumbnails above the bubble, opening the lightbox | crates/ui/src/transcript.rs:10428 | HAVE | apps/zgx/ui/ds/user_message.luau:279 `thumb(a, from, group, images, shown, pictures)`; set opens via Lightbox | - | A |
| Non-image attachment chip | crates/ui/src/transcript.rs:13781 | HAVE | apps/zgx/ui/ds/user_message.luau:282 `chip(a)`: glyph tile, name, kind | - | A |
| Appshot thumbnail with its app caption | crates/ui/src/transcript.rs:10503 | HAVE | apps/zgx/ui/ds/user_message.luau:273 `ds.user_message.appshot_label`; chat.rs:2484 `split_appshots` | - | A |
| Upload progress on a sent attachment (Uploading N%, Uploading Appshot, Appshot unavailable) | crates/ui/src/transcript.rs:10608 | MISSING | Searched `Uploading`, `upload`, `progress` in apps/zgx/ui/ds/user_message.luau: only a comment at :40 | core? | A |
| File mention chip inside the bubble | crates/ui/src/transcript.rs:9135 | HAVE | apps/zgx/ui/ds/markdown.luau:422 `mention_chip(span, r.a, r.x)`: file icon pill, opens in panel via apps/zgx/ui/screens/chat/session.luau:94 | - | A |
| Thread mention chip with the thread's brand mark, opens it | crates/ui/src/transcript.rs:9126 | PARTIAL (Mac proof U24-M9) | U24: ds/markdown `mention_chip` takes the chat's agent mark (ds/mark `glyph`, through transcript `chat_of`), the chat glyph for one not listed or a registry agent; inline span icons are not in the test tree, so the mark is proven on the Mac | template? | A |
| Task mention chip with status mark, Open task | crates/ui/src/transcript.rs:13702 | MISSING | Searched `zeron-task`, `zeron_task`, `TASK_MENTION` in apps/zgx: empty | core? | C |
| Attachment chip standing in for an upload (link glyph, click previews) | crates/ui/src/transcript.rs:13747 | MISSING | Searched `attachment_mentions`, `linked` in chat.rs, apps/zgx/ui/ds/markdown.luau, apps/zgx/ui/ds/user_message.luau: no such handling | core? | A |
| Sent pasted-text pill with Preview | crates/ui/src/transcript.rs:8487 | PARTIAL (Mac proof U24-M10) | U24: the sent row's pasted-text chip (ds/user_message `chip`, "Pasted text N") opens the viewer; Luau `kinds: a sent prompt's pasted text…`. zgx draws its 56-high attachment chip, gpui a 28-high pill | core? | A |
| Selection badge above the bubble, hover card with the passages | crates/ui/src/badges.rs:37 | HAVE | U22 (verified U24): ds/user_message `badge` with its HoverCard of each passage; Luau tests/chat_annotations ("1 selection" badge) | core? | A |
| Comments badge above the bubble, hover card with the comments | crates/ui/src/badges.rs:21 | PARTIAL | apps/zgx/src/chat.rs:2094 `fn comments_chip` parts them from the prompt as one chip; no hover card with each comment | - | C |
| Terminal badge above the bubble | crates/ui/src/badges.rs:22 | MISSING | Searched `Terminal selection`, `terminal_selection` in chat.rs: empty, block stays in the words | core? | C |
| Pull request badge above the bubble | crates/ui/src/badges.rs:20 | MISSING | Searched `PullRequest`, `Pull request` in chat.rs: empty | core? | C |
| Message from [logo] Chat caption over an agent-sent message | crates/ui/src/transcript.rs:9397 | HAVE | ds/transcript.luau `sender_line` (earlier unit, row was stale); Luau tests/chat_sender | core? | A |
| From [mark] thread, clock, hairline rule; peer message as left prose, not a bubble; several senders named | crates/ui/src/transcript.rs:11169 | HAVE | U21: `fromChatId` → `from_chat`, `steps`, `clock` (src/chat.rs), `Threads.From` + prose; Rust `a_message_from_another_thread_says_whose_and_what_woke`, Luau | core? | A |
| Auto-continue caption over a self-sent turn | crates/ui/src/transcript.rs:11256 | HAVE | U21: `from_chat` equal to the chat, `Threads.AutoContinue`; Luau | core? | A |
| Delegate wake row with Open subagent instead of a bubble | crates/ui/src/transcript.rs:5368 | HAVE | U21: `wake` ids from the delegated child, `Threads.Wake` with Open subagent; Luau | core? | A |
| Step handback reply set as a quote | crates/ui/src/transcript.rs:1814 | HAVE | apps/zgx/src/chat.rs:2480 `handback_quotes(&text).unwrap_or(text)` turns `<agent-response>` into a markdown quote | - | C |
| Supervisor wake row (Wake, N events, clock) | crates/ui/src/transcript.rs:5458 | MISSING | Searched `Wake`, `wake`, `supervisor_wake` in chat.rs, apps/zgx/ui/ds/transcript.luau: only the handback comment at chat.rs:2589 | core? | C |
| Resume prompt shown as a Resumed divider with the prompt as hint | crates/ui/src/transcript.rs:1760 | MISSING | Searched `RESUME_PROMPT`, `Resumed`: empty. It draws as a user bubble with the raw prompt | core? | - |
| Handoff packet row under a re-sent first turn | crates/ui/src/transcript.rs:1847 | MISSING | chat.rs:2476 user arm filters `Some("text")` only; packet part is dropped | core? | O |
| Optimistic echo dimmed to 65% | crates/ui/src/transcript.rs:11320 | MISSING | Searched `opacity`, `waiting` in apps/zgx/ui/ds/user_message.luau: empty; the bubble is full ink, the line under it says Sending | template? | - |
| A steer's user row landing mid-turn | crates/ui/src/transcript.rs:1742 | HAVE | apps/zgx/src/chat.rs:2471 `"user" =>` draws any user entry in doc order; a steer has no card of its own in gpui either | - | A |
| A steer in a long chat doesn't jump the view (Steered plus segment Complete in one commit) | crates/ui/src/transcript.rs:6634 | HAVE | U24: Luau `kinds: a steer in a long chat lands under the turn without jumping the view` (the reply settles, the steer lands, the next reply streams: the first prompts never come into view, no way back shown). Falsified with a row that scrolls to the top as a prompt lands | - | A |

### Hover strip under a message

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Reserved 32 lane so hover moves nothing | crates/ui/src/transcript.rs:11785 | HAVE | apps/zgx/ui/ds/transcript.luau:226 `local LANE = 32`; strip keeps height through the change | - | - |
| Timestamp on hover, user at the end, reply at the start | crates/ui/src/transcript.rs:11729 | HAVE | apps/zgx/ui/ds/transcript.luau:276 `row:get().at`, justify from `mine`; none while streaming | - | - |
| Copy message with check for 1.2 s, words only | crates/ui/src/transcript.rs:12030 | HAVE | apps/zgx/ui/ds/transcript.luau:255 `stop = ui.after(1200`; chat.rs:2656 `reply_copy_text` text parts only. U24: every settled message's lane is a Tab stop ("Message actions") that shows its strip, Copy the next stop, plain prompts and replies too (gpui's has no way by keys); Luau `kinds: Tab reaches every message's strip…`, `kinds: focus coming into a reply…` | - | - |
| Fork chat from here (reply hover) | crates/ui/src/transcript.rs:11984 | MISSING | apps/zgx/ui/ds/transcript.luau:313 is a plugin hook, nothing built in. Searched `"ForkChat"`: empty. `sessions.fork` copies to the last reply only, behind lanes | core? | - |
| Rewind to here (user hover) | crates/ui/src/transcript.rs:11985 | MISSING | Searched `Rewind`, `RewindChat` under the scope: empty | core? | - |
| Blocked fork or rewind stays dimmed; a click explains why | crates/ui/src/transcript.rs:4760 | MISSING | Same searches, empty | core? | - |
| Rewind confirm modal (prompt returns to the composer) | crates/ui/src/shell.rs:17203 | MISSING | Same searches, empty | core? | - |

### Working trailer (renders in transcript.rs, under the last row)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Spinner, rolling flavour word (Composing, Noodling...), ticking timer | crates/ui/src/transcript.rs:10959 | HAVE | apps/zgx/ui/ds/working.luau:74 `RollText`, 21 words, rotates each 7 s; used at apps/zgx/ui/ds/transcript.luau:659 | - | A |
| Sending with no timer before the turn starts | crates/ui/src/transcript.rs:10936 | HAVE | apps/zgx/ui/ds/working.luau:77 `locale.s("ds.working.sending")`; apps/zgx/ui/ds/transcript.luau:409 | - | A |
| Not delivered, click to retry | crates/ui/src/transcript.rs:10833 | HAVE | apps/zgx/ui/ds/transcript.luau:381 `ds.transcript.not_delivered`; apps/zgx/ui/screens/chat/session.luau:265 `store.retry`. Wording differs: send again | - | - |
| Queued, will send automatically, warning tint | crates/ui/src/transcript.rs:10927 | HAVE | U16: ds/working.luau `queued` in $warning, screens/chat/link_notice.luau `working_says` (gpui `send_would_queue`, stall included through `sessions.now.stalled`); Luau test "working row", shot u16-z-words-sheet (word forced on scratch: my engine respawned too fast to hold the real path) | - | - |
| Starting or Waking a Cloud machine | crates/ui/src/transcript.rs:10931 | HAVE | U16: chat.rs `follow_machine` polls CloudSessions while a send waits, `booting_word`; Rust `a_cloud_machine_says_what_the_send_waits_on`, Luau "working row", shot u16-z-words-sheet (word forced on scratch: a dead edge cannot raise it; never seen on a real Cloud machine) | - | - |
| Consulting advisor | crates/ui/src/transcript.rs:10938 | HAVE | U16: chat.rs `consulting_advisor` to session.consulting; same mock turn on Dev 64 and Dev 72, u16-pair-word-consulting, u16-g-words-sheet | - | - |
| Live tok/s beside the timer | crates/ui/src/transcript.rs:11001 | HAVE | U16: chat.rs `follow_rates` to chat.token_rate, ds/working.luau #working-rate; 44 vs 43-44 tok/s same mock turn, u16-z-turn-crop / u16-g-turn-crop. U27d: followed by `· N tokens` (Working row table) | - | A |

### Tool group header and tree (RowKind::ToolGroup)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Summary line (Ran 3 commands, edited 2 files, N failed) | crates/ui/src/transcript.rs:3172 | HAVE | apps/zgx/src/chat.rs:3034 `fn group_summary`; apps/zgx/ui/ds/activity.luau:681 `FadeText { title, roll = true` | - | - |
| Summary rolls as the group grows | crates/ui/src/transcript.rs:12727 | HAVE | apps/zgx/ui/ds/activity.luau:681 `roll = true` | - | - |
| Shimmer on the title while active | crates/ui/src/transcript.rs:3227 | PARTIAL | apps/zgx/ui/ds/activity.luau:680 `status.StatusIcon { kind = "working"` before the summary; no shimmer | template? | - |
| Disclosure chevron that rotates | crates/ui/src/transcript.rs:12719 | MISSING | apps/zgx/ui/ds/activity.luau:651 header button has no chevron, comment at :100 says deliberate | template? | - |
| Open while streaming, folds on settle, reader's choice kept | crates/ui/src/transcript.rs:12403 | HAVE | apps/zgx/ui/ds/activity.luau:570 `open()`, GROUPS_CHOSEN keeps it by key | - | - |
| Rows arrive one by one, connector grows | crates/ui/src/transcript.rs:12667 | HAVE | apps/zgx/ui/ds/activity.luau:719 `enter = { opacity = { 0, 1 }, y = { -6, 0 }`; trunk via tree_line | - | - |
| Rounded elbow tree off a trunk | crates/ui/src/transcript.rs:15361 | HAVE | apps/zgx/ui/ds/activity.luau:412 `tree_line.branch` with `$zeron.tree` | - | - |
| Compact mode: one work fold per turn | crates/ui/src/transcript.rs:2737 | HAVE | apps/zgx/src/chat.rs:2783 `fn compact_blocks`; apps/zgx/ui/screens/chat/session.luau:261 `prefs.compact_transcript` | - | - |
| Worked for 42s on a settled compact turn | crates/ui/src/transcript.rs:3560 | HAVE | apps/zgx/src/chat.rs:2821 `format!("Worked for {}", elapsed(secs))` | - | - |
| Worked-for hairline running out right of the label, fading in from the summary | crates/ui/src/transcript.rs:12771 | PARTIAL | Label rolls in apps/zgx/ui/ds/activity.luau:681; no trailing rule, no crossfade | template? | - |
| Note rows (Wrote: narration folded into compact work) | crates/ui/src/transcript.rs:846 | PARTIAL | chat.rs:2805 narration goes into the work body as text; no Wrote row wrapping it | template? | - |
| Genus split: agent, thread, computer and device groups never mix with tools | crates/ui/src/transcript.rs:476 | PARTIAL | chat.rs:2730 `is_agent(head) != is_agent(part)` splits agents only | core? | - |

### Tool rows by kind (tool_chip_content, crates/proto/src/view.rs:759)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Run: command | crates/proto/src/view.rs:762 | HAVE | apps/zgx/src/chat.rs:3147 `"exec" => ("exec", "Ran".into(), s("command"))`; terminal glyph | - | - |
| Read: path | crates/proto/src/view.rs:763 | HAVE | apps/zgx/src/chat.rs:3148 `("read", "Read".into()`; base name, document glyph | - | - |
| Write: path | crates/proto/src/view.rs:764 | HAVE | apps/zgx/src/chat.rs:3149 `("write", "Wrote".into()` | - | - |
| Edit: path | crates/proto/src/view.rs:765 | HAVE | apps/zgx/src/chat.rs:3150 `("edit", "Edited".into()` | - | - |
| Patch: path or workspace | crates/proto/src/view.rs:767 | HAVE | U24: chat.rs `tool_row` "Patched" with its file, or `workspace`; Rust `tool_rows_by_kind…` | template? | - |
| Search: pattern in path | crates/proto/src/view.rs:770 | HAVE | apps/zgx/src/chat.rs:3151 `("search", "Searched".into(), s("pattern"))`; chat.rs:3241 full text with path on open | - | - |
| Glob: pattern | crates/proto/src/view.rs:776 | HAVE | apps/zgx/src/chat.rs:3152 `("glob", "Listed".into()` | - | - |
| Fetch: url | crates/proto/src/view.rs:777 | HAVE | apps/zgx/src/chat.rs:3153 `("web", "Fetched".into(), s("url"))` | - | - |
| Web: query | crates/proto/src/view.rs:778 | HAVE | apps/zgx/src/chat.rs:3154 `("web", "Searched the web".into()` | - | - |
| Todo: N/M done | crates/proto/src/view.rs:781 | HAVE | U24: chat.rs `todo_count` "2/3 done" on the row; Rust `tool_rows_by_kind…` | template? | - |
| MCP: server and tool, widget glyph | crates/proto/src/view.rs:792 | HAVE | U24: kind `mcp`, ds/activity GLYPH `widget` (an unknown tool too, as gpui); Rust `tool_rows_by_kind…` | template? | - |
| MCP zeron tool's action label (tools::action_label) | crates/proto/src/view.rs:791 | PARTIAL (Mac proof U24-M4) | U24: wired as gpui's (zeron_proto `tools::action_label` for zeron's own server, Rust `tool_rows_by_kind…`), but on the live Dev the row reads `zeron.device`: the doc's `sanitize_tool_call` (crates/doc parts.rs `zeron_badge`) keeps no `action` for `device` or `set_thread`, so no transcript built from the doc can name the action. gpui reads the same doc; check on the Mac whether it shows `zeron · device` too | core? | A |
| Advisor row: chat glyph, no expand | crates/ui/src/transcript.rs:1043 | PARTIAL | U24: `is_advisor`: kind `advisor`, "Advisor", chat glyph; it still opens to its input where gpui's doesn't expand | core? | - |
| Cloud setup rows and summary (Set up or Woke the Cloud machine) | crates/proto/src/view.rs:801 | PARTIAL | U24: `cloud_setup_step`: kind `cloud`/`cloud_git` (cloud and git-branch glyphs), "Cloud" with its name; an all-setup group's line is zeron_proto `tool_group_summary` ("Set up the Cloud machine"). No test of its own | core? | - |
| Skill row: name instead of the word skill | crates/proto/src/view.rs:806 | HAVE | U24: `skill_name`: kind `skill`, "Used <name>"; Rust `tool_rows_by_kind…` | core? | B |
| Skill name in violet, click opens SKILL.md | crates/ui/src/transcript.rs:15152 | PARTIAL (Mac proof U24-M4) | U24: name in gpui's branch ink (#c4b4ff dark, #7f22fe light), a click on it opens its SKILL.md in the panel (Luau `kinds: a tool row's file name opens…`). Only a SKILL.md inside the chat's folder opens: zgx's file view opens nothing outside it, gpui opens it read-only | core? | B |
| Unknown tool: Tool, name | crates/proto/src/view.rs:807 | HAVE | apps/zgx/src/chat.rs:3169 `("exec", "Used".into(), Some(name))`; input on open at :3264 | - | - |
| Wait for agents: bot glyph | crates/ui/src/transcript.rs:14597 | HAVE | U24: kind `wait`, "Waited for agents", bot glyph; Rust `tool_rows_by_kind…`, Luau `kinds:` | template? | A |
| Computer rows: action label, app icon, grouped by app | crates/ui/src/transcript.rs:14909 | PARTIAL | (verified U24) chat.rs `computer_tool` names the row by the shared presentation (`computer_row` label), the group line by app (`computer_group_segment`); no app icon, the terminal glyph where gpui draws the cursor | core? | B |
| Computer call: named arguments, never raw input | crates/ui/src/transcript.rs:1118 | HAVE | (verified U24, built 4ebecbd) src/tool_details.rs `computer_row` rows: named arguments, never typed text or a clipboard value | core? | B |
| Computer JS action rows, hidden output | crates/ui/src/transcript.rs:2125 | HAVE | (verified U24, built 4ebecbd) `computer_row` `hidden`: a script's output is not shown | core? | B |
| Device rows: label, detail, smartphone glyph | crates/ui/src/transcript.rs:14889 | MISSING | Searched `device_call`, `smartphone` in chat.rs, apps/zgx/ui/ds/activity.luau GLYPH: empty | core? | D |
| Thought process row | crates/ui/src/transcript.rs:817 | HAVE | apps/zgx/src/chat.rs:3136 `"Thought process"`; apps/zgx/ui/ds/activity.luau:220 `thought_row` renders the words as markdown. Differs by owner's choice (comment at :206): one fold, faded at the foot | - | - |
| Thought fold: Show all N lines, Show fewer lines | crates/ui/src/transcript.rs:12589 | HAVE | apps/zgx/ui/ds/activity.luau:282 `ds.activity.show_all_lines`; gpui keeps the tail open while streaming, zgx doesn't, per same comment | - | - |

### Tool row parts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Failed row in danger tint | crates/ui/src/transcript.rs:15033 | HAVE | apps/zgx/ui/ds/activity.luau:373 `if now().failed then "$danger"` | - | - |
| Running row's glyph is the loader | crates/ui/src/transcript.rs:15233 | HAVE | apps/zgx/ui/ds/activity.luau:459 `ui.show(running, status.StatusIcon { kind = "working"` | - | - |
| File badge: file-type icon well and base name | crates/ui/src/transcript.rs:15079 | PARTIAL | apps/zgx/ui/ds/activity.luau:485 `FadeText` prints base name in mono; no icon, no pill | template? | - |
| Click file badge opens the file, without toggling | crates/ui/src/transcript.rs:15133 | HAVE | U24: ds/activity `.tool-target` click opens the tool's file (`path`) through the transcript's `open_link`, the row staying folded; a tool with no file still opens from its words. Luau `kinds: a tool row's file name…`, `kinds: a tool row without a file…`, both falsified | core? | - |
| +N and -N on the row | crates/ui/src/transcript.rs:15185 | HAVE | apps/zgx/ui/ds/activity.luau:503 `+{now().added or 0}`, :519 removed; from diffStats at chat.rs:3213 | - | - |
| Trailing chevron shown on row hover | crates/ui/src/transcript.rs:15265 | MISSING | apps/zgx/ui/ds/activity.luau:415 button has no trailing glyph | template? | - |
| Open: whole call block | crates/ui/src/transcript.rs:13043 | HAVE | apps/zgx/ui/ds/activity.luau:158 `call_block`, chat.rs:3228 `fn call_text` writes it as gpui's call_block | - | - |
| Open: output code block with counted tail | crates/ui/src/transcript.rs:14618 | HAVE | apps/zgx/ui/ds/tool_detail.luau:451 `ds.tool_detail.more_lines`, fold at 10 lines | - | - |
| Show full output (size), Loading, Couldn't load, retry | crates/ui/src/transcript.rs:12544 | HAVE | apps/zgx/ui/ds/tool_detail.luau:679 `ds.tool_detail.show_full`, locale :529 show_full_size, :530 loading_full; apps/zgx/src/tool_details.rs:74 `chat.tool_blob` calls `FetchToolBlob` | - | - |
| Show full diff | crates/ui/src/transcript.rs:12534 | HAVE | apps/zgx/ui/ds/tool_detail.luau:679 `what = c.what`; tool_details.rs:118 `.diff` ref | - | - |
| Stats rows; opening an edit fetches its diff at once | crates/ui/src/transcript.rs:13019 | PARTIAL | apps/zgx/ui/ds/tool_detail.luau:30 `a diff, from a line under the detail`: stats show, then a second click. Output does fetch on open | template? | - |
| Inline diff: hunks, dual numbers, signs, washes | crates/ui/src/transcript.rs:14618 | HAVE | apps/zgx/ui/ds/tool_detail.luau:37 lines drawn from ds/git, :86 two numbers and sign, 600 line cap at tool_details.rs:38 | - | - |
| Syntax colour in inline diffs | crates/ui/src/transcript.rs:12147 | MISSING | Searched `Syntax`, `syntax`, `tokens` in apps/zgx/ui/ds/tool_detail.luau: empty | template? | - |
| Image previews in an open tool row (Loading image, Image unavailable, click opens lightbox, menu) | crates/ui/src/transcript.rs:8803 | PARTIAL (Mac proof U24-M11) | U24: src/chat/tool_images.rs (gpui's `image_paths`: the file it read or wrote, image paths in its command, input and output, four at most, no UNC or device path) to `images`; ds/activity shows them opened as reply pictures (Loading, unavailable, right-click menu, the lightbox with the others). Rust `a_tools_pictures…`, Luau `kinds: a tool row opened shows the pictures…` (falsified). zgx sizes them as reply pictures, gpui in a 560×220 frame | core? | A |
| Lines selectable and copyable | crates/ui/src/transcript.rs:14618 | HAVE | apps/zgx/ui/ds/transcript.luau:1558 `SelectionMenu {` holds the list; apps/zgx/ui/ds/activity.luau:166 call text has no `selectable = false`, only the row button at :429 does | - | - |

### Sub-agent, delegate and thread rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Spawn row opens the subagent's transcript | crates/ui/src/transcript.rs:12923 | HAVE | U21: ds/transcript_threads.luau `Spawn` card, whole card opens `lanes.open_subagent`; Luau `threads: spawn cards say their tag and state, and open their subagent` | - | A |
| Spawn card: bordered, brand or model mark tile | crates/ui/src/transcript.rs:15887 | PARTIAL (Mac proof U21-M1) | U21: `Spawn` card (border, 18 tile, `agent_brand_icon` rule: the spawn's maker else the chat's mark); wired and Luau-tested; look unproven on the Mac | core? | A |
| Spawn card: model or agent-type tag on the right | crates/ui/src/transcript.rs:15209 | HAVE | U21: src/chat.rs `spawn_tag` (named model labelled by its maker's catalog, else `subagent_type`); Rust `rows_for_threads_across_chats_come_from_the_engine_s_parts`, Luau spawn test | core? | A |
| Spawn card: running mini spinner, failed danger tint | crates/ui/src/transcript.rs:15233 | PARTIAL (Mac proof U21-M1) | U21: spinner only while running, state in words (Running, Done, Failed, Stopped); Luau `threads: a spinner stands only beside what runs` (count 2, 0 once settled); tint is visual | template? | A |
| Spawn card: accent border while its tab is open; open arrow tile | crates/ui/src/transcript.rs:15279 | PARTIAL (Mac proof U21-M1) | U21: open state from the panel's `lanes_card.open_ids`; Luau `threads: an open tab gives its card the open state`; the edge colour is visual | template? | A |
| Agent spawn groups stay always open, no fold | crates/ui/src/transcript.rs:518 | HAVE | U21: ds/activity.luau a group of spawns, delegates or threads is a column of cards, no header or fold; Luau threads tests read them without opening | template? | A |
| Delegate chip: harness mark, title, role and model, state and elapsed, spinner, open arrow | crates/ui/src/transcript.rs:15697 | PARTIAL (Mac proof U21-M2) | U21: `Delegate` chip from the child's row (src/sessions.rs `delegated_end`, `route`, `delegated_by`); words Luau-tested ("Completed in 2m 3s", "Hit usage limit"), opens the child in this chat's panel; look on the Mac | core? | A |
| Route badge on delegate and thread rows | crates/ui/src/transcript.rs:12839 | PARTIAL | U21: `RouteBadge` (routed, chosen by agent, fell back (reason, resets at)), role in its tooltip; Rust `route_value`, Luau. gpui's hover popover (Ran as, Asked, Why, Routing and Usage links) not ported | core? | A |
| Native route row with Open subagent | crates/ui/src/transcript.rs:4866 | HAVE | U21: src/chat.rs `native_route_block` (delegateRoute without a child), `Delegate { native }` on the chat's own agent, nothing to open (gpui's has no open either); Rust + Luau | core? | A |
| Started thread line, title, Open, hairline | crates/ui/src/transcript.rs:15632 | HAVE | U21: `Started` (create_thread bound by subagentRef, title as listed now), Open opens the thread in this chat's panel; Luau `threads: Started thread ...` | core? | A |
| Message to [logo] Chat or Couldn't message (RowKind::SentMessage), dim while pending | crates/ui/src/transcript.rs:11329 | HAVE | U21: src/chat.rs `sent_blocks` (outgoing_messages, one a recipient); words differ per state (Sending to, Message to, Couldn't message); Rust `a_message_on_its_way_is_dimmed_and_not_once_it_lands` (0.65), Luau words; live on the Linux Dev | core? | A |
| Limit card under a delegate: Switch to X or Wait, countdown bar, Cancel, act button | crates/ui/src/limit_card.rs:96 | PARTIAL (Mac proof U21-M3) | U21: `LimitCard` from src/chat.rs `offered_limits`/`limit_value` (act_at, target), `chat.limit` hold/switch/wait; Luau `threads: the limit card offers ...`; mock can't give a delegate an offer (fixture); look on the Mac | core? | B |
| Limit notice in a chat's own composer | crates/ui/src/composer/limit_notice.rs:1 | HAVE | ds/composer_limit.luau, screens/chat/composer.luau `limit()` (earlier unit); Luau `a limit says who and when, and waiting says something else` | core? | B |

### Error and question rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Error chip with label Error | crates/ui/src/transcript.rs:14171 | PARTIAL (Mac proof U24-M5) | U24: chat.rs `error_block`: an error part is a line `error`; ds/transcript_rows `Error`: the danger-washed tile, "Error", the message wrapped whole. Luau `kinds: an error is its chip…`, Rust `tool_rows_by_kind…` | core? | - |
| Signed out or Limit reached label, Log in button | crates/ui/src/transcript.rs:14179 | PARTIAL | U24: zeron_proto `provider_problem`: "Signed out" / "Limit reached" with Log in; Log in opens Settings > Providers, where gpui signs that chat's provider in directly. Luau `kinds: an error…` | core? | B |
| Answered or closed question record: header, answer lines | crates/ui/src/transcript.rs:14433 | PARTIAL (Mac proof U24-M5) | U24: line `input` carries `outcome` and `answers` (zeron_proto `input_outcome`); ds/transcript_rows `Question` is gpui's `input_chip`: "Question" and `label → answer`, or "N questions" with a line each, a skipped answer quiet. Rust `tool_rows_by_kind…`, Luau `kinds: a question…` (falsified) | core? | A |
| Awaiting your answer row | crates/ui/src/transcript.rs:14491 | PARTIAL (Mac proof U24-M5) | U24: the same chip: "Question · Awaiting your answer…" while it waits; Luau `kinds: a question…`, transcript_lines | core? | A |

### Secret card (RowKind::SecretRequest)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card: label, reason with links, masked field, placeholder | crates/ui/src/transcript/secret_card.rs:111 | PARTIAL (Mac proof U24-M5) | U24: ds/transcript_rows `Secret`: "Asking for a secret", the card with its label, reason, masked field (ds/text_field `password`, no reveal, as gpui's `with_masked`) and the question's placeholder. The reason's web addresses aren't links yet. The driver tree and accessibility still carry the typed value: zgx core, U24-M15. Luau `kinds: a secret card…` | core? | B |
| Save securely | crates/ui/src/transcript/secret_card.rs:229 | PARTIAL (Mac proof U24-M6) | U24: `chat.answer_secret` sends AnswerSecret with the secret; Enter or Save securely, nothing sent while empty; the same in a split's pane, a lane and a run's log; a host without the action, or no answer, says it can't save and keeps its buttons; sent kept by request across a row made again. Luau `kinds: a secret card…` (falsified), `kinds: a split's pane…`, `kinds: on a host without…`, `kinds: a sent secret stays sent…` on the fixtures; the engine round trip only on the Mac | core? | B |
| Decline | crates/ui/src/transcript/secret_card.rs:288 | HAVE | U24: Decline sends AnswerSecret with none, from the card; Luau `kinds: Decline…`. (The composer's ask still declines too.) | template? | B |
| Kept out of chat note, 24 hours | crates/ui/src/transcript/secret_card.rs:7 | HAVE | U24: gpui's KEPT_OUT under the field, the failure in its place in warning; Luau `kinds:` | core? | B |
| Settled status row: Secret saved, Declined, Timed out, Cancelled | crates/ui/src/transcript/secret_card.rs:135 | HAVE | U24: zeron_proto `secret_status` (Pending on a settled reply is Cancelled, as gpui); the row with its shield and words, saved in success. Rust `tool_rows_by_kind…`, Luau `kinds:` | core? | B |

### Computer cards in the transcript

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Consent card (scope, app, Allow, Decline, Always) | crates/ui/src/transcript.rs:13863 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval`/`ComputerNotice` over src/chat.rs `computer_input`/`computer_notice_fields` (zeron_proto cards' words); Luau `computer: a consent card is gpui's…`, `Allow answers the engine…`, `Always allow sends…`, `an answer that fails…`; Rust `a_computer_ask_is_its_card…`; answered by `chat.answer_computer`; no app icon (cursor tile, as gpui off macOS) · was: Part dropped from the transcript at chat.rs:2758. Searched `Consent`, `consent` in chat.rs, screens/chat, apps/zgx/ui/ds/transcript.luau, apps/zgx/ui/ds/composer_ask.luau: empty; native-hosts owns the feature | core? | B |
| Bring to foreground card | crates/ui/src/transcript.rs:13979 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval`/`ComputerNotice` over src/chat.rs `computer_input`/`computer_notice_fields` (zeron_proto cards' words); Luau `computer: the foreground card answers Allow for this turn once…`; Rust `a_computer_ask_is_its_card…`; no app icon · was: Searched `Foreground`, `foreground` in the same files: empty | core? | B |
| Notices: Paused, Revoked, Left open with Show, Unavailable | crates/ui/src/transcript.rs:14037 | PARTIAL | (U25 part 2) ds/transcript_rows `ComputerApproval`/`ComputerNotice` over src/chat.rs `computer_input`/`computer_notice_fields` (zeron_proto cards' words); Revoked (stop, warning), Paused, Left open as rows, Unavailable as a card: Luau `computer: the engine's notes are gpui's…`; left: Left open's Show (raises the app, macOS only in gpui too; plan U25-M23) · was: (verified U24) chat.rs `system_row` `computer_notice` draws them as quiet lines (zeron_proto `computer_notice`, `revoked_label`), found by find; no Show action | core? | B |
| Control denied notice with action | crates/ui/src/transcript.rs:14095 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval`/`ComputerNotice` over src/chat.rs `computer_input`/`computer_notice_fields` (zeron_proto cards' words); warning card with the hint and Use for this request, prefilling /computer-use (gpui `enable_computer_use`): Luau `computer: Use for this request…` · was: (verified U24) chat.rs `denied_block`: one quiet line per tool; no action | core? | B |
| Setup required: Computer control needs X, Set up; Computer control is ready | crates/ui/src/transcript.rs:14121 | PARTIAL | (U25 part 2) ds/transcript_rows `ComputerApproval`/`ComputerNotice` over src/chat.rs `computer_input`/`computer_notice_fields` (zeron_proto cards' words); the note and its hint as a warning card, gpui's off-Mac branch; left: Computer control needs X with Set up, and Computer control is ready, need this app's own permission check (plan U25-M23) · was: Same drop; searched `Computer control`: empty | core? | B |

### Plan cards

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Plan proposal card with its steps | crates/ui/src/plan_proposal.rs:244 | PARTIAL | chat.rs:3343 `_ => "Allow this?"`: header Approve plan with Yes and No passes `is_approval` (chat.rs:3313), so it is the composer's approval, with the question's words. Steps come only as a tool row reading Used. Searched `proposal`, `ExitPlanMode`: empty | core? | - |
| Approve | crates/ui/src/plan_proposal.rs:267 | PARTIAL | Reachable as Allow once in that approval, chat.rs:1541 `"once" or "always"` answers Yes; a denial answers No. No card button | core? | - |
| Approve as Task (with disabled tooltip) | crates/ui/src/plan_proposal.rs:286 | MISSING | Searched `Approve as`: empty | core? | C |
| Edit plan | crates/ui/src/plan_proposal.rs:314 | MISSING | Searched `Edit plan`, `EditPlan`: empty | core? | - |
| Status pills: Waiting for your approval, Approving, Running here, Not approved | crates/ui/src/plan_proposal.rs:334 | MISSING | Same search, empty | core? | - |
| Task line, Step N of M pill, Open in Tasks | crates/ui/src/plan_proposal.rs:407 | MISSING | Searched `Open in Tasks`: empty | core? | C |
| Plan estimate card: Plan ready or approved, child count, model, agent picks | crates/ui/src/plan_estimate.rs:133 | MISSING | Searched `estimate`, `Relative`, `PlanPreview` under the scope: only scroll estimates in apps/zgx/ui/ds/transcript.luau and apps/zgx/ui/ds/markdown.luau | core? | C |
| Relative cost line, fallback explanation | crates/ui/src/plan_estimate.rs:340 | MISSING | Same search, empty | core? | C |
| Edit routing; Approve or Start with fallback | crates/ui/src/plan_estimate.rs:392 | MISSING | Same search, empty | core? | C |

### Review

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Review findings with per-finding Fixed, Skipped, Open | crates/ui/src/composer/review_chip.rs:104 | PARTIAL (Mac proof U27b-M2) | U27b: a block of the transcript where the review was asked (screens/chat/review.luau `Block`, the host's `review` row placed by src/chat/review.rs `place`): "N findings · reviewer", per finding severity, title, `path:line` file link, outcome Fixed (· commit) / Skipped (reason) / No change / Agent on it / Open, from the reviewer's delegation `findingOutcomes` (engine `ResolveReviewFindings`). Luau `Review runs the review…` (three findings, each outcome), Rust `a_finished_review_reads…` (outcome keys, fixable), `the_findings_block_stands…` (falsified: pushed at the end, fails); Linux mock Dev: ResolveReviewFindings F1 fixed, F3 skipped showed live, and again after an app restart | core? | B |

### Compaction (RowKind::Classifier, RowKind::Compaction, trailer wait)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Compaction queued, starts when the turn settles | crates/ui/src/transcript/compaction_card.rs:612 | HAVE | U20: ds/compaction.luau `Wait` from chat.rs `compaction_wait` (CompactionWait::of); Luau `the wait stands in the trailer's place…`, `the queued divider stays whole…` (falsified: right rule dropped); Rust `a_chat_says_which_compaction_it_waits_on…`. Mock cannot queue an agent compaction: fixture | core? | A |
| Checking whether to compact, with harness chip and timer | crates/ui/src/transcript/compaction_card.rs:171 | HAVE | U20: `Wait` checking head, agent mark and model chip, 1 s clock; Luau `the wait stands…` (clock counted, falsified); real mock classifier ran on the Linux Dev, too brief to catch, so the phase is proven by fixture | core? | A |
| Checking the agent's note | crates/ui/src/transcript/compaction_card.rs:169 | HAVE | U20: `agent_note` from compactPlan Agent; Luau `the wait stands…`; Rust `a_chat_says_which…` | core? | A |
| Compacting with Carry over or New task tag, tokens, elapsed against the usual time | crates/ui/src/transcript/compaction_card.rs:638 | HAVE | U20: tag, tokens, `usual` = median compaction duration (chat.rs); Luau `the wait stands…`, `a decision that compacts shows it on its own row…`; Linux Dev /compact with ZERON_MOCK_COMPACT=claude: Compacting · Ns ticking, chip Compacting | core? | A |
| Compacted card: pre to post tokens, duration, verdict tag, chevron | crates/ui/src/transcript/compaction_card.rs:800 | HAVE | U20: classifier row with its compaction folded in (chat.rs `merge_compaction_rows`, Rust falsified); Luau `each outcome's divider…`; Linux Dev: "Compacted · 212.0k → 69.0k · 8s" | core? | A |
| Compacted in the background, Swapped in tag, N turns as text | crates/ui/src/transcript/compaction_card.rs:798 | HAVE | U20: `background_copy` → Swapped in, `turns` from carried (chat.rs `carried_turns`, Rust); Luau `each outcome's divider…`. Mock cannot copy-compact here: fixture | core? | A |
| Not compacted, context kept | crates/ui/src/transcript/compaction_card.rs:813 | HAVE | U20: Luau `each outcome's divider…` (fixture: mock classifier never answers Same task) | core? | A |
| Not compacted, the classifier gave no answer | crates/ui/src/transcript/compaction_card.rs:818 | HAVE | U20: Luau `each outcome's divider…`; Linux Dev, real mock classifier at Check from 100K: "Not compacted · No answer · 212.0k · the classifier gave no answer", panel opened | core? | A |
| Classifier decision row | crates/ui/src/transcript/compaction_card.rs:823 | HAVE | U20: New/Carry without its compaction yet: "Classifier · 212.0k · 1.7s"; Luau `each outcome's divider…` | core? | A |
| Open panel: WHAT THE AGENT KEPT, Summary, Carried over, nothing carried | crates/ui/src/transcript/compaction_card.rs:951 | HAVE | U20: `kept_section`; Luau `the open panel…`, `a plain divider opens what the agent kept…`; click and Enter toggle, click outside keeps it | core? | A |
| Open panel: CLASSIFIER, Decision, Reason, Decided by, Context, Tokens | crates/ui/src/transcript/compaction_card.rs:1065 | HAVE | U20: `classifier_section`; Luau `the open panel…`; Linux Dev on the real mock record. Model shown as its id (gpui's display label not looked up) | core? | A |
| Open panel: what the classifier saw, First look, Second look, Reply | crates/ui/src/transcript/compaction_card.rs:1061 | HAVE | U20: link toggles the input and Reply, or the two looks side by side with the deciding one in the accent edge; Luau `the open panel…`; Dev Reply box | core? | A |
| Plain compaction divider (idle, agent), expanding what was kept | crates/ui/src/transcript/compaction_card.rs:1170 | HAVE | U20: text shown only with no sizes, as gpui; chevron only with a summary or carried; Luau `each outcome…`, `a plain divider opens…`; Dev /compact divider | core? | A |
| Rule animation: fill and fade as phases morph, icon crossfade | crates/ui/src/transcript/compaction_card.rs:340 | PARTIAL (Mac proof U20-M2) | U20: accent sweep 1400 ms loop at 30 fps while live (on_visible), green fill 320 ms and 400 ms fade on settle, icon crossfade 200 ms, words roll; 0 frames idle on Linux Dev before and after; feel and frame-by-frame are Mac | template? | A |
| Resume compaction card on an idle large Claude chat | crates/ui/src/composer.rs:6908 | HAVE | U20: chat.rs `resume_offer` through zeron_proto `resume_compaction_due`, gated by `compact_blocked` (Rust falsified); ds/compaction `Resume`; Luau `the resume card…` (Keep falsified). Not on Dev: needs Claude and 70 min idle | core? | A |

### Markers and dividers

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| System divider: centred label, hairlines, info glyph with hint tooltip | crates/ui/src/transcript.rs:14225 | PARTIAL | U24: ds/transcript `line_row` (verified): centred label, hairlines, the hint as its tooltip, found by find; no info glyph | core? | - |
| Forked from X divider, opens the source | crates/ui/src/transcript.rs:14295 | PARTIAL | (verified U24) a `fork` part and entry are a quiet "Forked from X" line; it doesn't open the source | core? | - |
| Sidechat of X divider | crates/ui/src/transcript.rs:11692 | MISSING | Same; searched `Sidechat of`: empty | core? | B |
| Switch seam [logo] From to [logo] To | crates/ui/src/transcript.rs:14396 | HAVE | apps/zgx/ui/ds/transcript.luau:331 `seam(m)`; chat.rs:2563 reads the `switch` part, marks from harness | - | O |
| Handoff divider naming both sides, view or hide | crates/ui/src/transcript.rs:12184 | PARTIAL | chat.rs:2618 `handoff_switch` draws same-chat handoff as the seam; no toggle | core? | O |
| Continued from X, Context handoff | crates/ui/src/transcript.rs:12206 | HAVE | (verified U24) chat.rs `system_row` `handoff`: "Continued from X" or "Context handoff"; Luau transcript_lines | core? | O |
| Open handoff: From, To, Context fields, Transferred context, footnote | crates/ui/src/transcript.rs:12294 | MISSING | Searched `Transferred context`: empty | core? | O |

### Claude cards (RowKind::ClaudeCommand, ClaudeConfigSummary)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| /context card: bar, legend, Autocompact buffer, Free | crates/ui/src/transcript/claude_cards.rs:448 | PARTIAL | U20: chat.rs `context_report` (proto parse_context), ds/compaction_context.luau; Rust `a_context_answer_becomes_the_card_s_bar_and_legend`, Luau `a /context card…`. Not drawn: the groups' folds, card chrome (Copy, Raw), tip and colours Mac U20-M5 | core? | A |
| /context actions: Compact now, Manage tools, Context settings | crates/ui/src/transcript/claude_cards.rs:635 | PARTIAL | U20: Compact now (chat.compact) and Context settings (to Settings > Compaction; gpui opens General); Manage tools left: zgx has no Tools page | core? | A |
| /usage card: Last 24h and 7d, What uses your limits, Open Usage page | crates/ui/src/transcript/claude_cards.rs:713 | PARTIAL | U24: drawn as the generic command card (its text, Copy as Markdown); no usage bars or Open Usage page | core? | B |
| /model card | crates/ui/src/transcript/claude_cards.rs:898 | PARTIAL (Mac proof U24-M7) | U24: ds/transcript_rows `model_card`: Model · Claude Code, the chosen model's pill, a chip each (the chat's live model lit, else the card's), the footnote; a pick is `store.configure` model. Luau `kinds: Claude Code's /model card…` | core? | A |
| /mcp card, Manage in Settings | crates/ui/src/transcript/claude_cards.rs:976 | PARTIAL | U24: drawn as the generic command card; no server list or Manage in Settings | core? | - |
| Pending card with timer; generic command output card, Retry | crates/ui/src/transcript/claude_cards.rs:359 | PARTIAL (Mac proof U24-M7) | U24: pending: spinner, the command, "Running in Claude Code…", seconds ticking once a second (Rust `a_running_claude_command_ticks_once_a_second`), an error card after gpui's STALE_PENDING_MS; generic: the command, "Claude Code · command output", its text in mono, the local footnote. Retry is not shown: zgx can't run a Claude Code command as a card | core? | A |
| Card chrome: fold toggle, Copy as Markdown with Copied, Raw | crates/ui/src/transcript/claude_cards.rs:92 | PARTIAL | U24: Copy as Markdown with its check for 1.2 s (Luau `kinds: Claude Code's cards…`, falsified); no fold toggle or Raw (the cards that have them aren't built) | core? | A |
| Only runs in Claude Code's terminal notice | crates/ui/src/transcript/claude_cards.rs:1068 | PARTIAL (Mac proof U24-M7) | U24: zeron_proto `terminal_only`: the dashed row "/status only runs in Claude Code's terminal."; its action button (Open Status…) isn't wired | core? | A |
| Claude config summary row, opens the config | crates/ui/src/composer/claude_config.rs:1296 | PARTIAL | U24: ds/transcript_rows `ConfigSummary`: the settings glyph and the summary; no Reopen (zgx has no Claude Code settings panel) | core? | A |

### HTML cards

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| html_render page card: globe, title, expand, page live above the reply | crates/ui/src/transcript/html_card.rs:480 | PARTIAL (Mac proof U23-M1) | U23: ds/html_card.luau `Card`, chat.rs `html_block` (after its tool, outside the compact fold), src/html_pages.rs reads the stored page and gives it zeron_proto's shared bootstrap (`themed_page`). Luau tests/chat_pages, Rust `a_published_page_is_a_block_after_its_tool…`. U23 review: pages load under `about:blank`; the bootstrap locks what zgx's channel calls and signs picks apart from heights (node test `a_pages_own_script_never_reads_the_nonces…`). Left: the page live in WKWebView and its look beside gpui. Lane Z: the page isolation is done on macOS (zgx `isolated`, a WKContentWorld for the bootstrap and its channel; app b3181ae8d + 60a99b25e; Dev 75 Z-M4); WebKitGTK's world left (U23-M12) | engine? | A |
| Page height follows content, capped at the agent's | crates/ui/src/transcript/html_card.rs:497 | PARTIAL (Mac proof U23-M2) | U23: zeron_proto `frame_height`/`overflows` through `html.frame`; capped once it overflowed. Luau test (420, 640, 900 → 600, then stays). Left: a real page's size script reaching the view through `window.zgx` | engine? | A |
| Page unavailable: not available on this device; macOS-only note | crates/ui/src/transcript/html_card.rs:568 | HAVE | U23: "This page is not available on this device." in the frame (Luau test). No macOS-only note: zgx shows pages on Linux too (WebKitGTK; a placeholder without it) | core? | A |
| Live localhost card: label, webview in the thread | crates/ui/src/transcript/html_card.rs:583 | PARTIAL (Mac proof U23-M3) | U23: ds/html_card `Live`, label from zeron_proto `live_url`, `ui.webview { src }` (Luau test). Left: a real dev server live in WKWebView | engine? | A |
| Live card: Reload | crates/ui/src/transcript/html_card.rs:679 | HAVE | U23: reloads and probes again (Luau test counts the probe) | engine? | A |
| Live card: open in browser arrow | crates/ui/src/transcript/html_card.rs:687 | HAVE | U23: `open_url` (Luau test) | core? | A |
| Live card: X is not responding, Retry | crates/ui/src/transcript/html_card.rs:728 | HAVE | U23: `html.reach` (the shipping app's `server_answers`), "localhost:5391 is not responding", Retry brings the page (Luau test). Probed on mount, Reload, Retry and a page error, not every 3 s (idle stays 0): see U23 defaults | core? | A |
| Live card on another device: Running on X | crates/ui/src/transcript/html_card.rs:605 | HAVE | U23: "Running on Build box" at min(height, 120) (Luau test) | core? | A |
| Expanded sheet: title, Live and Source, Close | crates/ui/src/transcript/html_card.rs:1171 | PARTIAL (Mac proof U23-M4) | U23: `ui.modal` sheet, title, Live and Source (zeron_proto `source_text`), Close, Escape (Luau test). Left: its look, a click outside on the Dev (the tests can't press a modal's backdrop), the backdrop dims where gpui's doesn't | engine? | A |
| Sheet: Save .html | crates/ui/src/transcript/html_card.rs:1175 | PARTIAL (Mac proof U23-M4) | U23: `ui.save_file` named by zeron_proto `page_file_name`, `html.save` writes the page as the agent wrote it. Wired; the save dialog isn't driven in tests | core? | A |
| Sheet: Open in browser (live page) | crates/ui/src/transcript/html_card.rs:1181 | PARTIAL (Mac proof U23-M4) | U23: wired (`open_url`), untested in the sheet | core? | A |
| html_open card under a reply naming .html: Website, path, page title | crates/ui/src/transcript.rs:10062 | HAVE | U23: ds/html_card `OpenCards`; targets by zeron_proto `html_link_targets` (moved from crates/ui html_open.rs), title by `read_title`; linked ones, code spans only once found, at most 3 counted after the disk check (Luau tests, Rust chat test) | core? | A |
| html_open: Open in split button with app icon, app chooser, Finding apps, Zeron | crates/ui/src/transcript.rs:10116 | PARTIAL (Mac proof U23-M6) | U23: split button, its app's icon, chooser with Zeron and Default browser, remembered (`html_open_app`). No per-app list (NSWorkspace's browsers): zgx's host has none yet | core? | A |
| html_open menu: Reveal in Finder, Copy path | crates/ui/src/transcript.rs:10275 | PARTIAL (Mac proof U23-M6) | U23: both rows; Copy path tested (the clipboard), Reveal through `files.reveal`, untested | core? | A |
| html_open disabled: on another device, no longer on disk | crates/ui/src/transcript.rs:10089 | HAVE | U23: "Website · on another device", "Website · no longer on disk", disabled (Luau tests) | core? | A |

### Images and visuals

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Generated or shown image in a reply, keeping its shape | crates/ui/src/transcript.rs:9836 | HAVE | apps/zgx/ui/ds/transcript.luau:518 `ReplyPicture.Single`; chat.rs:2710 `kind == Some("image")`; sized per apps/zgx/ui/ds/reply_picture.luau header | - | - |
| Several images in a row on a tray | crates/ui/src/reply_images.rs:180 | HAVE | apps/zgx/ui/ds/transcript.luau:515 `ReplyPicture.Run` | - | - |
| Markdown image from the chat's folder; refuses URLs | crates/ui/src/reply_images.rs:1 | HAVE | apps/zgx/ui/screens/chat/reply_images.luau:73 `has_scheme(src) then return nil`, :77 refuses network paths; apps/zgx/ui/screens/chat/session.luau:27 wires it | - | - |
| Loading image, Image unavailable states | crates/ui/src/transcript.rs:9876 | HAVE | apps/zgx/ui/ds/reply_picture.luau:707 `ds.reply_picture.not_shown`; frame holds its place while loading | - | - |
| Image right-click: Copy path, Copy image | crates/ui/src/transcript.rs:9060 | HAVE | apps/zgx/ui/ds/reply_picture.luau:602 `ds.reply_picture.copy_image_menu`, :607 copy_path, :612 show_in_finder; host apps/zgx/src/images.rs:21 | - | - |
| Lightbox: fitted, scrim, click or Esc closes, focus returns | crates/ui/src/image_viewer.rs:1 | HAVE | apps/zgx/ui/ds/transcript.luau:1551 `Lightbox.Host()` mounts apps/zgx/ui/ds/lightbox.luau, whose header documents scrim, Escape, focus return | - | A |
| Lightbox: pinch, cmd-scroll zoom about the pointer, drag pans, bounded | crates/ui/src/image_viewer.rs:81 | HAVE | apps/zgx/ui/ds/lightbox.luau:1084 `if e.cmd or e.ctrl then` zoom_to at the pointer; drag press at :1032, keys at :784 | - | A |
| Downscaled huge image preview (MAX_RASTER_SIDE, decode bounds, too large message) | crates/ui/src/image_media.rs:287 | UNSURE | zgx decodes in the host's `ui.image`; files.rs:422 has a too large message for Files, reply_picture has none. Settle: show a 10000 px image in a reply and watch memory | - | - |
| show_visual inline; nodes stack, grid, text, rule, space, stat, table, chart, canvas, scene, shader, button, tabs, toggle, slider, link | crates/ui/src/visuals.rs:623 | HAVE | apps/zgx/ui/ds/transcript.luau:496 `Visual { id = b.id`; apps/zgx/ui/ds/visual.luau header draws the same node set, host apps/zgx/src/visuals.rs | - | - |
| Loading visual; failed visual line; Copy error | crates/ui/src/visuals.rs:513 | HAVE | apps/zgx/ui/ds/visual.luau:1082 `ds.visual.loading`, :353 `ds.visual.copy_error`; apps/zgx/ui/ds/transcript.luau:523 display_failed | - | - |
| Mermaid: fence drawn as a diagram | crates/ui/src/markdown/render.rs:2543 | HAVE | (verified U24) ds/mermaid, host src/mermaid.rs; Luau tests/mermaid | plugin?/core? | - |
| Mermaid: Show source or Show diagram toggle | crates/ui/src/markdown/render.rs:2571 | HAVE | (verified U24) Luau tests/mermaid "Show source and Show diagram swap…" | plugin?/core? | - |
| Mermaid: failure notice with reason, source kept | crates/ui/src/markdown/render.rs:2552 | HAVE | (verified U24) Luau tests/mermaid "a fence that can't be drawn stays code, with why under it" | plugin?/core? | - |
| Mermaid: click enlarges in the lightbox | crates/ui/src/transcript.rs:9780 | HAVE | (verified U24) Luau tests/mermaid "a diagram opens in the lightbox" | plugin?/core? | - |

### Markdown

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Headings, paragraphs, lists, quotes, rule | crates/ui/src/markdown/render.rs:590 | HAVE | apps/zgx/ui/ds/markdown.luau:929 `b.t == "quote"`, :937 `b.t == "hr"`; rhythm in its header | - | - |
| Task list markers in a reply | crates/ui/src/markdown/render.rs:662 | HAVE | apps/zgx/ui/ds/markdown.luau:162 `task_of`; without `task` shows its marks, as gpui's transcript passes tasks None | - | - |
| Code block with syntax colour | crates/ui/src/markdown/render.rs:2794 | HAVE | apps/zgx/ui/ds/markdown.luau:525 `Syntax.lines(text, lang)` | - | - |
| Code block language label | crates/ui/src/markdown/render.rs:2733 | HAVE | apps/zgx/ui/ds/markdown.luau:580 `Syntax.name(props.lang)` | - | - |
| Code block Copy, Copied for 1.2 s | crates/ui/src/markdown/render.rs:2659 | HAVE | apps/zgx/ui/ds/markdown.luau:616 `ds.markdown.copied`, on_click at :608 | - | - |
| Code block Fit content toggle, kept across launches | crates/ui/src/markdown/render.rs:2853 | HAVE | apps/zgx/ui/ds/markdown.luau:472 `ui.persist("markdown_code_fit", false)`, button at :589 | - | - |
| Code block sideways scrolling with its own hover scrollbar | crates/ui/src/markdown/render.rs:252 | PARTIAL | apps/zgx/ui/ds/markdown.luau:628 `fade_x = { 16, 32 }`: scrolls and fades; no custom bar | template? | - |
| Table: frame, quiet header, columns by widest, sideways scroll | crates/ui/src/markdown/render.rs:949 | HAVE | apps/zgx/ui/ds/markdown.luau:939 `b.t == "table"`, :974 `fade_x`; rule in header | - | - |
| Math, inline and display, zatex | crates/ui/src/markdown/render.rs:808 | HAVE | apps/zgx/ui/ds/markdown.luau:858 `Math.Display(b.text`; host apps/zgx/src/math.rs; logic crates/ui/src/markdown/math.rs:66 | - | - |
| Math settings honoured: off shows source, font, size | crates/ui/src/markdown/math.rs:61 | HAVE | apps/zgx/ui/ds/math.luau:20 `M.render = ui.persist("math_render", true)`; settings at apps/zgx/ui/screens/settings/appearance.luau:388 | - | - |
| Math copies its TeX in a selection | crates/ui/src/markdown/render.rs:808 | UNSURE | apps/zgx/ui/ds/math.luau says screen readers hear TeX; canvas selection not visible in code. Settle: select across a formula and paste | - | - |
| Inline code chip | crates/ui/src/markdown/render.rs:1205 | HAVE | apps/zgx/ui/ds/markdown.luau:410 `span.bg = "$zeron.code.wash"`, radius 4.5 | - | - |
| Inline code naming a real file becomes a link (disk probe) | crates/ui/src/markdown/inline_code_links.rs:68 | HAVE | U24: src/chat/code_links.rs (gpui's `inline_code_links`: a span naming a file in the chat's folder, `:line`, a folder span as context, same names told apart, fences and a link's own code left) rewrites a settled reply of a chat on this device, as an absolute `file://` target as gpui's, so a name with no `.` (Makefile) opens too; Rust `a_code_span_naming_a_file…`, Luau `kinds: a file named with no `.`…`. A file outside the folder stays code (gpui links it read-only) | core? | A |
| Web link: click opens in Zeron or browser per setting | crates/ui/src/markdown/render.rs:208 | HAVE | apps/zgx/ui/ds/markdown.luau:433 `span.href = target`, :435 `Links.take(target)`; apps/zgx/ui/ds/links.luau:91 `M.open` falls back to `open_url` | - | - |
| Bare URLs autolinked | crates/markdown/src/parser.rs:677 | HAVE | apps/zgx/ui/ds/markdown.luau:277 `autolinked` | - | - |
| Hover destination card with the URL | crates/ui/src/markdown/link_destination.rs:26 | MISSING | apps/zgx/ui/ds/markdown.luau:416 link span has hover style only; searched `destination` in apps/zgx/ui/ds/markdown.luau, apps/zgx/ui/ds/links.luau: empty | template? | - |
| Long link text truncated with ellipsis to fit | crates/ui/src/markdown/link_presentation.rs:108 | MISSING | Searched `truncate`, `ellipsis` in apps/zgx/ui/ds/markdown.luau spans: empty | template? | - |
| Resolved file link gets a trailing file glyph | crates/ui/src/markdown/link_presentation.rs:286 | PARTIAL (Mac proof U24-M3) | U24: ds/markdown: a link the chat's panel opens gets gpui's 12-point arrow-up-right, 4 in, faint; one outside the folder or a web link none. Luau `kinds: a resolved file link…` (falsified) | template? | A |
| Paragraph that is one file link renders as a file row with icon tile | crates/ui/src/markdown/render.rs:2528 | PARTIAL (Mac proof U24-M3) | U24: ds/markdown `sole_file`: the 20-point well and the file's 14-point icon; a bare file name its icon knows too, inert. Luau `kinds: a resolved file link…` | template? | A |
| File link click opens in the panel, with line | crates/ui/src/markdown/render.rs:174 | HAVE | apps/zgx/ui/screens/chat/session.luau `panel.open_file` with line, column, end_line; resolver screens/chat/file_links. U24: Luau `kinds: a file link opens its file at its line…` asserts the line reaches the panel (`@12`, `@40`), falsified by dropping it | - | A |
| Web link menu: Open in Zeron, Open in external browser, Copy link address | crates/ui/src/markdown/link_interaction.rs:431 | HAVE | apps/zgx/ui/ds/links.luau:119 `M.web_items`: Open, the other place, Copy link | - | - |
| Web link menu: Open links in Zeron checkbox | crates/ui/src/markdown/link_interaction.rs:511 | MISSING | apps/zgx/ui/ds/links.luau web_items has no setting row; `app_first()` reads it only | template? | - |
| File link menu: Open in Zeron, Open with default app, Show in folder, Copy file path | crates/ui/src/markdown/link_interaction.rs:448 | PARTIAL | apps/zgx/ui/screens/chat/link_menu.luau:53 `Links.file { open, reveal, path }`; lacks Open with default app | template? | - |
| Keyboard in link menu: Tab, arrows, Esc | crates/ui/src/markdown/link_interaction.rs:336 | HAVE | apps/zgx/ui/ds/context_menu.luau:445 `k == "ArrowDown"`, :466 Escape; apps/zgx/ui/ds/menu_at.luau opens these menus. Tab key not confirmed | - | - |
| Streaming: only new blocks rebuilt | crates/ui/src/transcript.rs:1288 | HAVE | apps/zgx/ui/ds/transcript.luau:550 `key = if m.streaming then` incremental parse, block ids stable | - | - |
| Open markers mended while streaming | crates/ui/src/transcript.rs:2312 | UNSURE | Only apps/zgx/ui/ds/markdown.luau:7 header says so; the work is inside zgx's `ui.markdown`, not found in this checkout. Settle: stream `**bold` split across chunks | - | - |
| Veil: each new chunk fades in; reduced motion none; existing text doesn't replay | crates/ui/src/markdown/veil.rs:18 | HAVE | (verified U24, built earlier) ds/markdown `veil_chunks`; host tests/thought_streaming.rs | template?/core? | - |
| Private text | none | HAVE | zgx-only, no gpui surface: searched `private`, `blur`, `hide_email`, `PrivateText` in crates/ui/src. apps/zgx/ui/ds/private_text.luau:29 `M.hidden = ui.persist("private_text_hidden", true)` blurs emails in Settings; not used in the transcript | - | - |

### List, scroll, selection, find

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Virtualized transcript, thousands of rows | crates/ui/src/transcript.rs:16269 | HAVE | apps/zgx/ui/ds/transcript.luau:1563 `ui.list {` with measured rows, overscan 3 | - | - |
| Stick to the end as a reply grows; scrolled up stays | crates/ui/src/transcript.rs:6221 | HAVE | apps/zgx/ui/ds/transcript.luau:1706 `follow = true`, `at_end`. Spring versus list engine feel not compared | - | - |
| Send glide: prompt rises to the top, runway under it | crates/ui/src/transcript.rs:4144 | HAVE | apps/zgx/ui/ds/transcript.luau:875 `glide_from`, runway `need()` at :1395, sent-here rule at :692 | - | A |
| Per-chat scroll place restored | crates/ui/src/transcript.rs:4276 | HAVE | apps/zgx/ui/screens/chat/session.luau:138 `places[left] = shared.anchor:peek()`; apps/zgx/ui/ds/transcript.luau `put_back` | - | A |
| Reading place holds as the width changes | crates/ui/src/transcript.rs:4224 | HAVE | apps/zgx/ui/ds/transcript.luau:1077 `reading`, keep_reading at :1158 | - | - |
| Jump to latest pill above the composer (gpui words: Scroll to bottom) | crates/ui/src/shell.rs:18115 | HAVE | apps/zgx/ui/ds/transcript.luau:1777 `ds.transcript.jump_to_latest`; New reply with status dot while writing at :1796 | - | - |
| Edge fades under title bar and composer | crates/ui/src/transcript.rs:16285 | HAVE | apps/zgx/ui/ds/transcript.luau:1716 `fade = function()` | - | - |
| Transcript opening states: Opening, Syncing, Reconnecting, ring spinner | crates/ui/src/transcript.rs:5943 | PARTIAL | apps/zgx/ui/screens/chat/session.luau:67 `loading()` skeleton rows; no words | template? | - |
| Offline: this chat loads when you're back online | crates/ui/src/transcript.rs:5954 | HAVE | apps/zgx/ui/screens/chat/session.luau:209 `k == "offline"` EmptyState with Retry | - | - |
| Selection across messages, drag and copy | crates/ui/src/markdown/selection.rs:21 | HAVE | apps/zgx/ui/ds/transcript.luau:1558 `SelectionMenu {`, :1572 `row_text` copies rows scrolled away | - | - |
| Selection action: gpui Add to chat, Ask in side chat | crates/ui/src/annotations.rs:479 | PARTIAL | apps/zgx/ui/ds/transcript.luau:1362 `ds.transcript.mention`, :1363 attach; apps/zgx/ui/screens/chat/session.luau:264 wires both to the composer. Same add-to-chat job; no Ask in side chat, comment or highlight (annotations region) | core? | A |
| Find in chat (cmd-F bar, tally, next, previous) | none | HAVE | zgx-only: apps/zgx/ui/screens/chat/find.luau `M.Bar()`, keys.luau cmd+f. U24: it finds the words of every new row kind (lines, questions, the secret card, errors, Claude Code's cards) through ds/transcript_rows `texts`, marked where drawn; Luau `kinds: find in chat…` (falsified) | - | - |

### Coverage notes

- No user-visible surface of its own: crates/ui/src/markdown/mod.rs (module list); crates/ui/src/markdown/mermaid_cache.rs (diagram raster cache, cited under Mermaid rows); crates/ui/src/image_media.rs beyond the rows above (decode helpers, Enlarge image a11y at :154); crates/ui/src/html_render.rs (page assembly for the cards, cited there); crates/ui/src/review.rs (reviewer options, severity colours, card height, the UI lives in composer/review_chip.rs).
- Backing logic for rows above, no surface of their own: crates/ui/src/html_open.rs (html_open rows); crates/ui/src/tool_images.rs (image previews in a tool row); crates/ui/src/markdown/mermaid.rs (Mermaid rows).
- Not fully checked: a row's feel under running motion, since the brief forbids running the app. Rows marked UNSURE need it. The working line inside a subagent tab (gpui transcript.rs:10797, doc_override path) was not compared: zgx lanes draw it through ds/lane_tab, and `chat_lanes_enabled` is false for the card, so its reachability needs a run.
- Inventory coverage net (integrate-v02136/zgx-inventory.md): lines 50, 51, 52, 54, 55, 57, 58, 240, 241, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 186 (card half), 200 (findings half), 216, 234 all map to rows here. Line 243 and 242 belong to composer-pills. Line 190 belongs to annotations. Line 398 (unknown parts generic or lost) is answered: tool parts show as Used, other parts vanish, see the reading key at the top. Inventory verdict corrected: line 216 said secret not at all; since 2b543aa53 zgx reads and declines a secret but still cannot answer one.
- The brief's list items that turned out not to be transcript surfaces: Steered Complete is a doc commit with no row of its own (row kept for the scroll behaviour); Private text and Find in chat have no gpui surface, both are zgx-only; no chat-header rename, chat menu, or device chip exists in gpui's session title bar (rename is on the sidebar row at shell.rs:9707; the tab's right-click menu is at shell/tabs.rs:2571, the frame-nav region's).
- Security note worth carrying into the plan: chat.rs:3263 prints a computer tool's raw input JSON in an opened tool row, where gpui's transcript.rs:1117 withholds it because typed text can be a credential. The doc itself already holds that input; the difference is only in what is drawn on screen.
- Belongs to other regions, seen in passing:
  - Session tab strip and its right-click menu: crates/ui/src/shell/tabs.rs:2528, 2571 (frame-nav).
  - Triage pill in the title bar: crates/ui/src/shell/tabs.rs:2530 (composer-pills).
  - Tasks and Task Center view switch in the title bar: crates/ui/src/shell/tabs.rs:2379 (tasks-supervisor).
  - Right tab strip, pane terminal button, Expand panel: crates/ui/src/shell/tabs.rs:2438, 2441, 2451 (right-side).
  - Transcript scrollbar rail with hover ticks and preview card: crates/ui/src/rail.rs:706 (frame-nav). zgx's ds/rail.luau at transcript.luau:1736 is a plain scrollbar, no ticks.
  - Computer preview card inside the transcript: crates/ui/src/transcript.rs:6442 (native-hosts).
  - Text annotation layer: crates/ui/src/transcript.rs:16318 `self.annotations` (annotations).
  - Composer's Compacting chip: crates/ui/src/transcript/compaction_card.rs:153 (composer-pills).
  - Pasted text preview dialog: crates/ui/src/transcript.rs:4694 (composer-pills, crates/ui/src/pasted_text.rs).
  - zgx's session details toggle in the title bar, behind `chat_lanes_enabled` false: apps/zgx/ui/screens/shell/title_bar.luau:85 (right-side Sidecar row).


## Text annotations and browser element annotations

### Text annotations: selection and pill

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Selection pill appears when a drag settles | crates/ui/src/annotations.rs:195 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:458 `local Pill`, upstream zgx's glass pill (DECISIONS 2026-11-08), "Mention", "Add to chat", "Ask in side chat" in that order, no Attach, as a press lets go (`L.settle`, :348); each new selection its own pill. U27f: Luau tests/chat_annotations "the pill's three words…" (falsified: order swapped), a real drag on the Linux Dev | template? | A |
| Pill position: centered over the first selected line, below it when no room, clamped to the pane | crates/ui/src/annotations.rs:904 | HAVE (upstream's place, by decision) | apps/zgx/ui/ds/annotation_layer.luau:310 `place_of` upstream's: 6 under the selection's last line, ending where it ends; over its first line, starting with it, with no room below; else at the view's foot (clear of the composer and Jump to latest, `floor` in ds/transcript.luau:1591); kept 8 inside the view. U27f: Luau tests/chat_annotations; Linux Dev (pill 333,229 269x32 under a selection ending at 602,223) | template? | A |
| Pill stays on its text while scrolling | crates/ui/src/annotations.rs:1004 | HAVE (upstream's, by decision: a scroll takes it away) | apps/zgx/ui/ds/annotation_layer.luau:177 a scroll of more than a point puts the pill away; it fades where it stood; the selection stays. U27f: Luau tests/chat_annotations "a scroll takes the pill away…" (falsified), Linux Dev | template? | A |
| Pill look: 30 px, radius 14, border, opaque frosted fill, 1 px divider, segment hover | crates/ui/src/annotations.rs:465 | PARTIAL (Mac proof U27f-M1) | apps/zgx/ui/ds/annotation_layer.luau:458 upstream's look: menu glass (`glass.style(bar, "menu")`), round, a hair inset and a 1 border (`control.contain`), 32 high, each word a 26 pill (`$font.size.sm`, medium, `$hover` under the pointer), no dividers; colour and blur unsampled | template? | A |
| Add to chat button: stages an annotation and opens the comment input | crates/ui/src/annotations.rs:228 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:276 `local function add()` stages it on the chat's draft (`apps/zgx/ui/screens/chat/shared.luau` `add_annotation`) and opens the comment input. U27f: Luau tests/chat_annotations, side_chat_parity (side chat's own chip and badge); Linux Dev | template? | A |
| Ask in side chat button | crates/ui/src/annotations.rs:242 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:288 `local function side()`, in the pill and the selection's menu. U27f: Luau tests/chat_annotations; Linux Dev (a new side chat with "1 annotation" on its composer) | core? | B |
| Ask in side chat opens a side chat seeded with that text (parent resolved if already in a side chat; staged as a quote; card row has no Edit, transcript has no badge) | crates/ui/src/shell.rs:7157 | HAVE | apps/zgx/ui/screens/chat/lanes.luau:380 `function M.ask_side` the newest live side chat, else a new one, the text staged as an annotation with no anchor (no pencil, no badge); from a side chat, its parent's (lane_tab.luau:1091). U22: Luau tests/chat_annotations (the parent case untested, U22-M7) | core? | B |
| Selection clears when a pill action runs | crates/ui/src/annotations.rs:222 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:276 `SelectionMenu.clear()` in `add`, `side` and `mention` before acting. U27f: Luau tests/chat_annotations (Mention) | - | A |
| Pill leaves when the selection changes | crates/ui/src/annotations.rs:363 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:458 `ui.every(WATCH` in `Pill`: the selection gone, the pill goes; a new selection's pill replaces it (presence keyed by selection) | - | A |
| Mention (upstream zgx's word): the passage quoted into the draft at the caret as `> who: excerpt`, sent in full; nothing staged, no badge; a side chat's into its own draft | upstream zgx ds/transcript.luau (accccc852) | HAVE | apps/zgx/ui/ds/annotation_layer.luau:297 `mention`; apps/zgx/ui/screens/chat/shared.luau:476 `mention_in` (the chat page's caret through `composer_surface.field`, a side chat's own field, lane_tab.luau:1467; a split's pane the window composer's, as the chat page's, its own hidden composer never registered); apps/zgx/ui/ds/quote.luau:77 `insert`; `who` from ds/transcript.luau:1559 (upstream's), a preview's by its path; `M.take` expands the line to the whole passage, `restore` brings it back. U27f: Luau tests/chat_annotations "Mention puts the passage…" (falsified: caret ignored), side_chat_parity "a passage mentioned in a side chat's draft…" (upstream's test restored, falsified: no expand) and "…Mention goes into its own draft…" (falsified: into the parent's), files_annotations; after review: split_jump "Mention in a split's pane writes into that pane's chat…" (falsified: the pane's own hidden field), and the restored test now resends after the failure (falsified: `restore` dropping the passages); Linux Dev, chat page and side chat | template? | A |
| Keyboard: the pill takes no keys (they stay parked from the selection's press, so typing, a paste and a split's focus go on as with no pill); Tab or Shift+Tab reaches its words; Space and Enter press a word; Escape puts it away, keeps the selection and leaves the keys parked; a letter or a paste on a word goes on to the composer | upstream zgx (no keys) | PARTIAL (Mac proof U27f-M3, U27f-M8) | After review: apps/zgx/ui/ds/annotation_layer.luau `M.key` (the window root's Escape and Tab while a pill shows and nothing holds the keys, called first from screens/shell/init.luau's `on_key` through `typing.pill_key`), `away()` (a word holding the keys lets go of them before the pill goes, so focus never falls to the composer's Side chat tab or another split pane), the bar's `on_key` (a word's Escape; a letter or Cmd/Ctrl+V to `notes.keys`; Space, which zgx names " ", left to press the word). Luau: chat_annotations "the pill leaves the keys where they were…", shell_keyboard "with a selection's pill shown or put away…", side_chat_parity "typed with a side chat's pill showing…", split_jump "a selection's pill in a split's pane never moves the split…" (falsified: focus on mount, no blur, Space as a letter, no root key). Left to the Mac: a real Cmd+V with the keys parked (the harness's Ctrl+V on Linux is the baseline's red `shell_keyboard` row) and an input method's first key (U27f-M8) | template? | A |
| Motion: fades in with a 4-point rise over 160 ms, fades out in 90 ms where it stood; reduced motion: no rise | upstream zgx ds/transcript.luau (140 ms in its code; 160 ms per the brief) | PARTIAL (Mac proof U27f-M2) | apps/zgx/ui/ds/annotation_layer.luau:814 two presences, the setting read as each pill comes. U27f: Luau tests/chat_annotations "the pill rises a little…" (falsified: reduced rising). Linux Dev frames: 12 for the drag and fade-in, 7 for the fade-out, 0 over 10 s with it shown and after (software rendering) | template? | A |
| Side chats, splits and the right-pane Markdown get the same pill | crates/ui/src/annotations.rs:195 | HAVE | apps/zgx/ui/screens/chat/lane_tab.luau:1460: a side chat's Mention into its own field; a split's pane's Mention through the window composer (the chat page's default, `Shared.notes`), its hidden composer not registered (after review: the one shared path wrote into the other chat's draft); ds/file_viewer.luau the preview (default Mention under its path). U27f: Luau side_chat_parity (three words, Mention, Add to chat), files_annotations (three words, Mention); after review: split_jump "Mention in a split's pane…", "a selection's pill in a split's pane never moves the split…", "Add to chat in a split's pane gives the comment the keys…"; Linux Dev side chat. Hand check U27f-M4 | template? | A |
| Blank selection gives no pill | crates/ui/src/annotations.rs:215 | HAVE | apps/zgx/ui/ds/selection_menu.luau:36 `string.find(s.text, "%S")` a whitespace-only read returns nil | - | A |
| No pill where the transcript has no chat to quote into | crates/ui/src/annotations.rs:198 | HAVE | apps/zgx/ui/ds/transcript.luau `on_release = if props.annotate` without notes nothing is offered | - | A |

### Text annotations: comment input

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Input opens at once after Add to chat, focused, 296 px pill | crates/ui/src/annotations.rs:255 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:474 `local Editor` 296 wide, 45 high, its field focused as it mounts. U22: Luau tests/chat_annotations (focus); look U22-M2 | template? | A |
| Placeholder "Add an optional comment..." | crates/ui/src/annotations.rs:42 | HAVE | `ds.annotation.placeholder` in en and zh-Hans, on the field (read on the Linux Dev's tree) | template? | A |
| Fade-in, 125 ms | crates/ui/src/motion.rs:576 | PARTIAL (Mac proof U22-M2) | apps/zgx/ui/ds/annotation_layer.luau:595 `card.opacity` eases in over 125 ms | template? | A |
| Submit with Enter or the check button (trims, then focuses the composer) | crates/ui/src/annotations.rs:296 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:525 Enter (Shift+Enter a new line) and the check commit, trimmed (`apps/zgx/ui/screens/chat/shared.luau:313 set_comment_of`), the composer then taking the keys. U22: Luau tests/chat_annotations | template? | A |
| Comment is optional: empty still stages an annotation, sent as `(none)` | crates/ui/src/annotations.rs:300 | HAVE | apps/zgx/ui/screens/chat/shared.luau:295 an annotation's comment starts ""; sent as `User comment: (none)`. U22: Luau tests/chat_annotations | template? | A |
| Click outside commits the comment, composer not focused | crates/ui/src/annotations.rs:692 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:519 `on_blur` commits unless one of the card's own buttons was pressed. U22: Luau tests/chat_annotations | template? | A |
| Escape on a new annotation removes it | crates/ui/src/annotations.rs:311 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:521 Escape in the field cancels first: a new one removed, an edit kept. U22: Luau tests/chat_annotations, falsified | template? | A |
| Input opens above the first line, below it when no room | crates/ui/src/annotations.rs:908 | HAVE | apps/zgx/ui/ds/annotation_layer.luau `over_line` (kept for the input when the pill became upstream's). U27f: Luau tests/chat_annotations "with no room over the first line the input stands under it" now measures the input | template? | A |
| Edit card: 3-part row with trash, Cancel, Save (17 px radius, multi-line) | crates/ui/src/annotations.rs:572 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:474 the edit card: field over trash, Cancel (bordered) and Save (solid), radius 17. U22: Luau tests/chat_annotations; look U22-M2 | template? | A |
| Edit Cancel keeps the comment and pins its tip until a key or a click | crates/ui/src/annotations.rs:315 | PARTIAL | apps/zgx/ui/ds/annotation_layer.luau:230 `cancel` keeps it and pins its tip; a press in the transcript lets it go (`L.press`), a key doesn't (zgx gives the transcript no key hook ahead of the focused field). U22: Luau tests/chat_annotations | template? | A |
| Edit trash deletes the annotation | crates/ui/src/annotations.rs:326 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:242 `delete`. U22: Luau tests/chat_annotations | template? | A |
| Mic in the input when dictation is on | crates/ui/src/annotations.rs:523 | MISSING | zgx's comment input has no dictation (Usage D); left | core? | D |
| Switching chat commits an open input | crates/ui/src/annotations.rs:181 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:355 the layer's `on_cleanup` commits as the transcript is made for another chat. U22: Luau tests/chat_annotations | template? | A |
| Edit of an off-screen annotation scrolls its line into view | crates/ui/src/annotations.rs:1006 | HAVE | apps/zgx/ui/ds/transcript.luau:1443 the layer's `reveal`: its row scrolled to, then its line clear of the edges. U22: Luau tests/chat_annotations | core? | A |

### Text annotations: highlight and badge

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Highlight on annotated text. Code paints the wash only for the annotation whose input is open; closed annotations show no wash, only a badge (crates/ui/docs/conversation.md:97 says it stays highlighted) | crates/ui/src/annotations.rs:416 | PARTIAL (Mac proof U22-M3) | apps/zgx/ui/ds/markdown.luau:504 `ctx.wash` the open input's text washed in its message's paragraphs, only while the input is open (gpui's code); each quoted line washed where it first shows, not by range; code blocks not washed | core? | A |
| Wash color and inset: deep accent 0.5 dark or 0.28 light, 17 of a 23 px line | crates/ui/src/annotations.rs:132 | PARTIAL (Mac proof U22-M3) | apps/zgx/ui/ds/annotation_layer.luau:61 `M.wash_color` the accent at 0.5 dark, 0.28 light; not gpui's deep accent clamp, and a span's wash is its whole line, not 17 of 23 | core? | A |
| Anchor by text span and range, so the mark follows layout | crates/ui/src/markdown/render.rs:1833 | PARTIAL | apps/zgx/ui/ds/annotation_layer.luau:97 `anchor_of` the row the selection began in and its first line's place there; a rewrap scales that place by the row's height (:110 `dy_now`), not a text range (zgx gives scripts no range geometry; a host action over `Ui::find_rect` could) | core? | A |
| Numbered badge: 30 px, three round corners and a tail, white border, deep accent, semibold number, over the line at the column's right edge | crates/ui/src/annotations.rs:703 | PARTIAL (Mac proof U22-M3) | apps/zgx/ui/ds/annotation_layer.luau:673 `badge` 30, round but its 4-point tail, white edge, accent, semibold 13 white, 28.5 over the line at the column's right edge; accent, not deep accent | core? | A |
| Number counts this chat's annotations in order, closes up after a removal | crates/ui/src/annotations.rs:394 | HAVE | apps/zgx/ui/screens/chat/shared.luau:321 `annotations_of` counts the chat's annotations only. U22: Luau tests/chat_annotations (a plain selection staged first, a removal), falsified | template? | A |
| Badges on one line step left by 32 px | crates/ui/src/annotations.rs:1029 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:182 `step_of`. U22: Luau tests/chat_annotations | core? | A |
| Badge hover tip shows the comment, 280 px wide past 36 characters; no tip with no comment | crates/ui/src/annotations.rs:749 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:617 `Tip` 280 wide past 36 characters; none with no comment. U22: Luau tests/chat_annotations; look U22-M3 | core? | A |
| Badge stays on its text as the transcript scrolls; hidden while its row is not laid out | crates/ui/src/annotations.rs:1005 | HAVE | apps/zgx/ui/ds/annotation_layer.luau:745 `L.Here` the badges stand in their message's row, so they scroll with it and go with it. U22: Luau tests/chat_annotations | core? | A |

### Text annotations: composer chip and card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| One chip "1 annotation" or "N annotations", 130 x 32, chat-round-line icon | crates/ui/src/composer/annotation_chip.rs:35 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:929 `quotes_chip` one 130 by 32 chip, chat-round-line, "N annotations". U22: Luau tests/chat_annotations; look U22-M4 | template? | A |
| Chip × removes all annotations, shown on hover | crates/ui/src/composer/annotation_chip.rs:67 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:1000 its ×, shown with the pointer on it, takes all. U22: Luau tests/chat_annotations | template? | A |
| Hover opens a card (385 wide, max 420, scrolls); crossing chip to card keeps it open | crates/ui/src/composer/annotation_chip.rs:100 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:929 an interactive hover card (zgx `tooltip_interactive`): the pointer crosses into it; 385 wide, to 420 high then scrolls. U22: Luau tests/chat_annotations | template? | A |
| Card row head: "1." then "Selected text from path:" or "Selected text:" | crates/ui/src/composer/annotation_chip.rs:146 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:877 `note_row` "1.", then "Selected text:" or "Selected text from <path>:" | template? | A |
| Card row body: full quote, then "User comment:" and the comment when there is one | crates/ui/src/composer/annotation_chip.rs:219 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:877 the whole quote, then "User comment:" and the comment. U22: Luau tests/chat_annotations | template? | A |
| Card row pencil edits; shown only when the annotation has an anchor (not for a side chat seed) | crates/ui/src/composer/annotation_chip.rs:153 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:907 the pencil, only with an anchor (`editing`), taken by the surface that drew it. U22: Luau tests/chat_annotations | template? | A |
| Card row trash removes one | crates/ui/src/composer/annotation_chip.rs:171 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:877 the row's trash. U22: Luau tests/chat_annotations | template? | A |
| Editing an annotation from a file reopens that file; only the surface that drew it takes the edit | crates/ui/src/state.rs:1562 | PARTIAL | apps/zgx/ui/screens/chat/session.luau:115 a pencil no surface takes opens its file in the panel; only the surface that drew it takes the edit (notes filter by source). Untested (U22-M6) | core? | A |
| Composer chip row sits in the attachment strip beside comments and selections | crates/ui/src/composer.rs:8959 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:42 `export type Kind = "image"` passage, comment and pick chips share one strip (fragment cut before its first pipe) | - | A |

### Text annotations: delivery to the agent

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Wire: after the prompt, "Annotations (numbered; each quotes the text the user selected, then the user's comment on it):", then `N. Selected text:`, `> quote`, `User comment:`, `> comment` | crates/proto/src/quotes.rs:81 | HAVE | apps/zgx/ui/ds/quote.luau:134 `with_quotes` writes zeron_proto quotes.rs's bytes. U22: Rust annotation_tests `a_prompt_carries_its_annotations_as_zeron_writes_them` (equal to zeron_proto's), Luau tests/chat_annotations; falsified | template? | A |
| Wire: `from path` in the entry head names the source file | crates/proto/src/quotes.rs:82 | HAVE | apps/zgx/ui/ds/quote.luau:127 `entry` "Selected text from <path>:". U22: Rust annotation_tests | template? | A |
| Wire: no comment reads `User comment: (none)` | crates/proto/src/quotes.rs:89 | HAVE | apps/zgx/ui/ds/quote.luau:127. U22: Luau tests/chat_annotations, Rust | template? | A |
| Wire: comment and quote stay `>`-quoted, so typed text cannot fake an entry | crates/proto/src/quotes.rs:91 | HAVE | apps/zgx/ui/ds/quote.luau:119 `M.quoted`, Zeron's bytes (its own spoofing test holds for them) | template? | A |
| Wire: plain selections, "Selected text from this conversation (quoted):" then `> text` | crates/proto/src/quotes.rs:121 | HAVE | apps/zgx/ui/ds/quote.luau:134. U22: Luau tests/chat_annotations, Rust | template? | A |
| Text-less send: "Refer to the selected text below." | crates/proto/src/quotes.rs:65 | HAVE | apps/zgx/ui/ds/quote.luau `M.ONLY`. U22: Luau tests/chat_annotations | template? | A |
| Order in the prompt: words, annotations, selections, terminal, then comments | crates/ui/src/composer.rs:11175 | HAVE | apps/zgx/ui/screens/chat/outgoing.luau:111 the words with their element tokens, annotations, selections, then comments (no terminal source in zgx) | template? | A |
| Sent message: "N annotations" pill with a card (`N. Selected text` or `N. path`, quote, comment) | crates/proto/src/badges.rs:241 | HAVE | apps/zgx/src/chat.rs:3421 `quote_badges` (zeron_proto's extractors) and apps/zgx/ui/ds/user_message.luau:221 `badge`: a 24 pill and its card. U22: Rust `zerons_annotation_and_selection_blocks_show_as_its_badges`, Luau; look U22-M5 | core? | A |
| Sent message: "N selections" pill for plain quotes | crates/proto/src/badges.rs:151 | HAVE | apps/zgx/src/chat.rs:3421 and ds/user_message.luau:221. U22: Rust, Luau | core? | A |
| Same chat across apps: neither app parses the other's block, so a gpui annotation reads as raw prompt text in zgx and a zgx passage as raw text in gpui | crates/proto/src/badges.rs:39 | HAVE | zgx writes and reads Zeron's blocks through zeron_proto (apps/zgx/src/chat.rs:3421); an older zgx passage block still reads as its chip (:3465). U22: Rust tests | core? | A |

### Text annotations: rendered Markdown in the right pane

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Selection in the rendered file shows the same pill | crates/ui/src/files/markdown_preview.rs:1429 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1707 the same layer over the preview. U22: Luau tests/files_annotations | core? | A |
| Annotation names the file path | crates/ui/src/files/markdown_preview.rs:300 | HAVE | apps/zgx/ui/screens/files/init.luau:494 the path within the project. U22: Luau tests/files_annotations | core? | A |
| Badge and input drawn over the preview (column 24 px pads, preview width) | crates/ui/src/files/markdown_preview.rs:1471 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1774 badges in the text column inside its 24 pads, the input over the preview. U22: Luau tests/files_annotations; look U22-M6 | core? | A |
| Annotation goes to the chat that owns the file surface | crates/ui/src/files/preview.rs:2692 | HAVE | apps/zgx/ui/screens/files/init.luau:494 `w.target.chat`. U22: Luau tests/files_annotations | core? | A |
| Edit from the chip reopens the file and scrolls to the row | crates/ui/src/files/markdown_preview.rs:327 | PARTIAL | apps/zgx/ui/screens/chat/session.luau:115 opens the file; the preview's `reveal` scrolls to the line. Untested (U22-M6) | core? | A |
| Ask in side chat from the preview | crates/ui/src/annotations.rs:242 | HAVE | apps/zgx/ui/screens/files/init.luau:494 `side`: lanes.ask_side, as the transcript's (tested there) | core? | B |

### Text annotations: persistence and clearing

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Staged per chat, in memory, kept across chat switches; gone after restart | crates/ui/src/state.rs:1081 | HAVE | apps/zgx/ui/screens/chat/shared.luau:46 per chat drafts; an annotation and its anchor ride in its cargo item. U22: Luau tests/chat_annotations (switch and back) | - | A |
| Send takes them off the composer | crates/ui/src/composer.rs:11162 | HAVE | apps/zgx/ui/screens/chat/shared.luau `M.take`. U22: Luau tests/chat_annotations | - | A |
| Failed send returns chips, comments and anchors to the composer | crates/ui/src/composer.rs:11928 | HAVE | apps/zgx/ui/screens/chat/shared.luau `M.restore` puts the cargo back, annotations and anchors with it (tests/chat_paste "restore:") | core? | A |
| Discarding a chat's draft purges quotes and anchors | crates/ui/src/composer.rs:8837 | PARTIAL | apps/zgx/ui/screens/chat/shared.luau `discard_draft_of` clears the cargo with its annotations and anchors; a deleted chat's kept draft still lingers until restart | template? | A |
| Chat switch drops the pending pill and tip | crates/ui/src/annotations.rs:180 | HAVE | the transcript is made again per chat, its pill and tip with it | - | A |

### Older quote flow, and how it relates

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Single "Add to chat" pill staging a plain quote. Removed from gpui by merge dc72aff07 (`render_add_to_chat`, `add_selection_to_chat`); `Quote::new` remains for other callers | crates/ui/src/quotes.rs:1 | HAVE | zgx's pill is gpui's current two (Add to chat, Ask in side chat); the retired plain-quote pill is in neither. U22 | template? | A |
| Mention: passage as one draft line `> who: excerpt`, expanded whole on send. zgx only: gpui never had it (searched `Mention` as a selection action in crates/ui/src/transcript.rs) | - | HAVE | U22: removed, one door: the pill and the selection's menu offer gpui's two only. Quote.line/expand stay for a draft that holds a mention line | - | A |
| Attach: chip carried, sent as a block. zgx only under this name | - | HAVE | U22: folded into Add to chat (an annotation sent with `User comment: (none)`); a passage annotated twice is two, as gpui | - | A |
| Quote says who said it and when. zgx only | crates/proto/src/quotes.rs:13 | HAVE | U22: dropped: the prompt carries Zeron's block, which names no speaker or time (a default to show Reina) | - | A |
| Drag begun inside a word still quotes the whole word. zgx only | - | HAVE | apps/zgx/ui/ds/transcript.luau:1436 `text_of` (Quote.lead) | - | A |
| Selection context menu with Look Up, Copy, Select All, Mention, Attach. zgx only (searched `Look Up`, `Select All` in crates/ui/src/transcript.rs and markdown: none) | - | HAVE | apps/zgx/ui/ds/annotation_layer.luau:297 `L.offers`: Look Up, Copy, Select All, then Add to chat and Ask in side chat | - | A |
| Quoting inside a side chat pane: gpui runs the same annotation layer per Transcript | crates/ui/src/transcript.rs:5675 | PARTIAL (Mac proof U22-M7) | apps/zgx/ui/screens/chat/lane_tab.luau:1091 the same layer on its transcript, on its own chat's draft, its composer taking the keys; untested on the lane fixture | template? | B |
| Plain quote badge "N selections", hover card lists each | crates/ui/src/composer.rs:8963 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:929 the same chip for plain selections, its card listing each. U22: Luau tests/chat_annotations | template? | A |
| Hover × on the plain badge removes all plain quotes | crates/ui/src/composer.rs:9005 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:1000 the same × (tested on annotations) | template? | A |
| Terminal selection as a quote: "Selected text from this chat's terminal (quoted):", live while selected | crates/ui/src/state.rs:1522 | MISSING | no terminal selection source in zgx (right side's); left | core? | C |

### Browser annotate: entry and shortcut (all platforms)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Entry button on macOS: pencil, "Annotate elements, regions, and drawings" | crates/ui/src/browser/view.rs:714 | PARTIAL | U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/browser.luau:1059 `icon = "cursor",` a cursor toggle starts the picker, not the pencil; label says element picking, not regions and drawings | template? | C |
| Entry button on Linux and Windows: cursor square, "Annotate an element" or "Stop annotating" | crates/ui/src/browser/view.rs:676 | HAVE | U27c: gone while the Browser annotate built-in is off, and a running annotation stops; Luau builtins `Browser annotate off…` (falsified). apps/zgx/ui/screens/panel/browser.luau:1056 `ds.ToggleButton {` same job in the bar; zgx's model is this path on every platform | - | C |
| Button dimmed when no loaded page, or on a page error | crates/ui/src/browser/view.rs:715 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1067 `return not can_leave() or web.error ~= nil` confirmed on the toggle | - | C |
| Active state: accent tint, tooltip "Cancel annotation (Esc)" | crates/ui/src/browser/view.rs:709 | PARTIAL | U22 left: zgx's ToggleButton takes a fixed tooltip, so it can't say "Stop annotating" (gpui's Linux words) while on; the macOS words are U25's. apps/zgx/ui/screens/panel/browser.luau:1064 `tooltip = ui.t("panel.browser.annotate_tooltip"` toggle lights when on; tooltip stays the same text, shows the key | template? | C |
| Cmd+Shift+I. zgx only: gpui has no binding (searched `shift-i`, `cmd-shift`, `KeyBinding::new`, `-i"` in crates/ui/src: only `mod-i` ToggleTray and page key `cmd-shift-r`), despite the zgx comment saying the shipping app has it | - | HAVE | U27c: with Browser annotate off it has no key and does nothing, and the palette and Shortcuts leave it out; its View menu item stays, inert (zgx's `ui.command` has no hidden flag). apps/zgx/ui/screens/panel/browser.luau:154 `command("panel.annotate", ui.t("panel.browser.command.annotate"):get(), "View", "cmd+shift+i", function(s)` also listed at apps/zgx/ui/screens/shell/keys.luau:45 | - | C |
| Crosshair cursor over the page | crates/ui/src/browser/annotate/overlay.ts:402 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:261 `cursor.textContent = '*{cursor:crosshair!important}';` confirmed, removed on stop | - | C |
| Overlay colors and font from the app theme | crates/ui/src/browser/annotate/mod.rs:368 | HAVE | apps/zgx/ui/screens/panel/browser.luau:349 `local function annotate_theme(): { [string]: any }` passed to `start`; plain CSS vars, not gpui's T3 Tailwind sheet | - | C |
| Annotation ends on another tab, hide or close | crates/ui/src/browser/mod.rs:382 | HAVE | apps/zgx/ui/screens/panel/browser.luau:622 `if s.active ~= id and annotating:peek()[id] then` plus cleanup at :614 | - | C |
| Annotation ends on navigation or reload | crates/ui/src/browser/mod.rs:899 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1539 `if type(e) == "table" and e.kind == "committed" and annotating:peek()[id] then` confirmed | - | C |
| Escape cancels, from the page or the browser chrome | crates/ui/src/browser/view.rs:105 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:458 `const onKey = (e) => { if (e.isTrusted && e.key === 'Escape')` page side, with keyboard given to the page at apps/zgx/ui/screens/panel/browser.luau:573 | - | C |
| Keyboard moves to the composer when done | crates/ui/src/shell.rs:6104 | HAVE | apps/zgx/ui/screens/panel/browser.luau:671 `shared.focus:add(1)` only when the session picked something | - | C |
| Only real input picks; page scripts cannot | crates/ui/src/browser/annotate/overlay.ts:1035 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:413 `if (!e.isTrusted` guards each handler; nonce also checked at apps/zgx/ui/screens/panel/browser.luau:1527 | - | C |

### Browser annotate: macOS tools (T3 port, overlay.ts)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Floating toolbar on the page: Select, Region, Draw, Erase | crates/ui/src/browser/annotate/overlay.ts:800 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Read whole apps/zgx/ui/screens/panel/annotate_script.luau: no toolbar; one mode with click and drag | template? | C |
| Tool keys V, R, D, E | crates/ui/src/browser/annotate/overlay.ts:1198 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/annotate_script.luau:458 `const onKey = (e) =>` handles Escape only | template? | C |
| Select: hover outline, click toggles an element, Shift adds; mode stays until Attach | crates/ui/src/browser/annotate/overlay.ts:542 | PARTIAL | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/annotate_script.luau:408 `if (!more) stop('done');` a click without Shift picks and ends the mode; a second click does not unpick | template? | C |
| Selected label: tag, id, classes above the outline | crates/ui/src/browser/annotate/overlay.ts:260 | PARTIAL | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/annotate_script.luau:265 `const label = (el, r) => {` same words on hover, plus size; picked marks keep only a number | template? | C |
| Region tool: drag selects up to 20 leaf elements, or a region if none | crates/ui/src/browser/annotate/overlay.ts:995 | PARTIAL | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/annotate_script.luau:389 `const holder = (r) => {` drag makes one region pick; smallest containing element stands for it; never multi-selects | template? | C |
| Draw tool: freehand strokes | crates/ui/src/browser/annotate/overlay.ts:1082 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Searched `stroke`, `svg`, `Draw` in apps/zgx/ui/screens/panel/annotate_script.luau: only an svg skip in markup render | template? | C |
| Erase tool: click removes a target | crates/ui/src/browser/annotate/overlay.ts:958 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Searched `erase` in apps/zgx/ui/screens/panel/annotate_script.luau: none. Chip cross removes a pick instead | template? | C |
| Attach card by the selection, placed on the first free side | crates/ui/src/browser/annotate/overlay.ts:853 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Picks land at once, no card on the page | template? | C |
| Comment bubble: none on purpose. Card says "Attach, then describe the change in the chat"; the comment is typed in the composer | crates/ui/src/browser/annotate/overlay.ts:445 | PARTIAL | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/annotate_script.luau:403 `word('hint', 'Point at an element, or drag a region')` a hint with other words; composer takes the keyboard after, same principle | template? | C |
| Attach button or Enter ends the session, "Capturing…" state | crates/ui/src/browser/annotate/overlay.ts:1208 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/screens/panel/annotate_script.luau:405 `const deliver = (pick, more) => {` each pick posts immediately, no attach step | template? | C |
| Expand button opens the style panel; drag handle moves the card | crates/ui/src/browser/annotate/overlay.ts:891 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Searched `style panel`, `adjust`, `drag handle`: none | template? | C |
| Style panel, text: Font, Font size, Font weight, Line height | crates/ui/src/browser/annotate/overlay.ts:591 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Searched in apps/zgx/ui/screens/panel/annotate_script.luau: styles are read for capture only, never set | template? | C |
| Style panel, color: Text color, Background, Opacity | crates/ui/src/browser/annotate/overlay.ts:658 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. As above | template? | C |
| Style panel, border: Radius, Border color, Border width | crates/ui/src/browser/annotate/overlay.ts:677 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. As above | template? | C |
| Style panel, sizing: Width, Height, aspect lock, Padding, Margin, Gap | crates/ui/src/browser/annotate/overlay.ts:700 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. As above | template? | C |
| Style changes apply live and are undone on the page when the session ends | crates/ui/src/browser/annotate/overlay.ts:1147 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. As above | template? | C |
| Style changes appear in the draft as "Requested visual changes:" (only plain CSS values) | crates/ui/src/browser/annotate/mod.rs:217 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Searched `Requested visual` in apps/zgx: none | core? | C |
| Agent loses the tab while annotating, gets it back after; "Resume agent" when paused | crates/ui/src/browser/annotate/mod.rs:451 | MISSING | (U25, left: Usage C, not taken) U25 (browser annotate, macOS overlay): left by U22. Searched `take_over`, `paused`, `Resume agent`, `agent control` in apps/zgx/ui/screens/panel/browser.luau and apps/zgx/ui/ds/locale_en.luau: none | core? | C |

### Browser annotate: what is captured and delivered

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| macOS delivery: cropped screenshot as an Appshot chip titled by the page, favicon as its icon | crates/ui/src/browser/annotate/mod.rs:546 | MISSING | U25 (browser annotate, macOS overlay): left by U22. Searched `takeSnapshot`, `snapshot`, `screenshot`, `capture` in apps/zgx/ui/screens/panel/browser.luau and apps/zgx/src: no page capture. Appshot chip exists for other sources: apps/zgx/ui/ds/composer_cargo.luau:464 `elseif item.kind == "appshot" then` | engine? | C |
| Screenshot failure: "Couldn't capture the annotated area." | crates/ui/src/composer.rs:8185 | MISSING | U25 (browser annotate, macOS overlay): left by U22. No capture to fail | core? | C |
| macOS page context, untrusted: Page, URL, Targets, `<element_context>` with html, selector, source, styles, requested changes | crates/ui/src/browser/annotate/mod.rs:233 | PARTIAL | U25 (browser annotate, macOS overlay): left by U22. apps/zgx/ui/ds/annotation.luau:203 `function M.token(a: { [string]: any }): string` agent still gets page, selector, html, styles via the engine block; no source and no `before requested changes` | core? | C |
| React component name and source file:line via grab.ts (react-grab) | crates/ui/src/browser/annotate/grab.ts:37 | MISSING | U25 (browser annotate, macOS overlay): left by U22. Read whole apps/zgx/ui/screens/panel/annotate_script.luau; searched `react`, `grab`, `source`: none | core? | C |
| React devtools hook loaded before the page via init script (hook.ts) | crates/ui/src/browser/macos.rs:498 | MISSING | U25 (browser annotate, macOS overlay): left by U22. Searched `init_script`, `initialization_script`, `user_script`, `inject` in apps/zgx/ui/screens/panel/browser.luau, apps/zgx/ui/screens/panel/browser_api.luau, apps/zgx/src: none; runs only after load through `web:run` | engine? | C |
| Linux and Windows delivery: `[Annotation N](zeron-annotation:hex JSON)` token | crates/proto/src/annotation.rs:94 | HAVE | apps/zgx/ui/ds/annotation.luau:208 `[{M.label(b.index)}]({M.SCHEME}{hex})` same bytes, hand-written JSON at :158 in struct field order | - | C |
| Token limits match: html 2400, text 240, short 240, url 2048, path 8, styles 24 | crates/proto/src/annotation.rs:18 | HAVE | apps/zgx/ui/ds/annotation.luau:46 `local MAX_HTML, MAX_TEXT, MAX_SHORT, MAX_URL, MAX_PATH, MAX_STYLES = 2400, 240, 240, 2048, 8, 24` compared value by value | - | C |
| Agent receives `[Annotation N]` in place plus `<browser_annotations>`, one `<annotation>` per element, labeled untrusted | crates/proto/src/annotation.rs:250 | HAVE | apps/zgx/ui/screens/chat/composer.luau:705 `Annotation.with_annotations(` token rides the prompt; engine expands it at crates/proto/src/invocation.rs:211 for every sender. Text from the token, unchecked live | - | C |
| Captured fields: url, title, element, selector, path, role, name, text, html, rect, viewport, styles | crates/ui/src/browser/annotate.js:145 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:168 `url: scrubUrl(location.href), title: document.title, element: describe(el), selector: selector(el),` same fields, read in full | - | C |
| Secrets scrubbed from URLs and attributes before leaving the page; macOS overlay sends a raw 500-character outerHTML instead | crates/ui/src/browser/annotate.js:13 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:28 `const SECRET = /pass` and `scrubUrl`, ported from annotate.js (fragment shortened at the pipe) | - | C |
| Region pick described in words: `region W × H in element` | - | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:439 `region ${Math.round(r.width)}` zgx only in this form; gpui macOS sends regions as a screenshot and a count | - | C |

### Browser annotate: marks and chips (Linux and Windows model, what zgx ports)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Hint pill at page foot, moves to top if it would cover the target | crates/ui/src/browser/annotate.js:229 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:241 `.hint{position:fixed;left:50%;bottom:16px;` words differ: localized `Point at an element, or drag a region` | - | C |
| Hint count "N selected" | crates/ui/src/browser/annotate.js:363 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:403 `word('selected', '{n} selected')` confirmed | - | C |
| Hover ring and flag: tag, classes, W × H | crates/ui/src/browser/annotate.js:251 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:272 `${Math.round(r.width)} × ${Math.round(r.height)}` confirmed, same geometry constants | - | C |
| Numbered marks stay on picked elements, as a corner tab or a small flag | crates/ui/src/browser/annotate.js:283 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:314 `const paintMarks = () => {` drawn with flag only; adds dashed region marks. macOS gpui shows outlines only inside the session | - | C |
| New mark settle flash, 320 ms | crates/ui/src/browser/annotate.js:319 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:350 `.mark.new{animation:settle 320ms ease-out}` confirmed | - | C |
| Mark number set to match its chip | crates/ui/src/shell.rs:6123 | HAVE | apps/zgx/ui/screens/panel/browser.luau:643 `window.__zeronAnnotator.label({marker}, {shared.next_annotation()})` before the chip lands | - | C |
| Mark leaves when its chip does | crates/ui/src/composer.rs:8504 | HAVE | apps/zgx/ui/screens/panel/browser.luau:699 `window.__zeronAnnotator.sync([{now}])` zgx also renumbers the rest; gpui keeps the old numbers | - | C |
| Hovering the chip firms its mark | crates/ui/src/shell.rs:4156 | HAVE | apps/zgx/ui/screens/panel/browser.luau:730 `window.__zeronAnnotator.focus({n or 0})` zgx also scrolls an off-screen mark into view | - | C |
| Marks come back after reload or return. zgx only | - | HAVE | apps/zgx/ui/screens/panel/browser.luau:767 `local function restore_marks()` by selector, same page only | - | C |
| Session cap: 24 picks | crates/ui/src/browser/mod.rs:130 | HAVE | apps/zgx/ui/screens/panel/browser.luau:92 `local MOST_PICKS = 24` confirmed with `on_state("done")` at the cap | - | C |
| Click without Shift ends the session | crates/ui/src/browser/annotate.js:362 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:408 `if (!more) stop('done');` confirmed | - | C |
| Region drag. Not in annotate.js; macOS has its own tool | crates/ui/src/browser/annotate/overlay.ts:1107 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:433 `if (drag) {` over 8 px each way, Shift keeps the mode | - | C |
| Chip inline in the draft at the caret, referable mid-sentence, one undo step | crates/ui/src/composer.rs:3143 | PARTIAL | U22 left: zgx's draft is plain text, no inline chips (core). apps/zgx/ui/ds/annotation.luau:261 `function M.with_annotations(text: string, items: { { [string]: any } }): string` strip chip; tokens always follow the words; not in text undo | core? | C |
| Chip number and icon | crates/ui/src/composer.rs:1786 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:461 `glyph = Icon { name = "cursor", size = glyph_size - 2 }` number at :586 in accent, page address over the element's words | - | C |
| Chip hover card: tag, id and classes, W × H, first 4 lines of markup | crates/ui/src/composer.rs:5776 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:326 `local function pick_card(a: any): Node?` used as the chip tooltip at :565, `CARD_LINES = 4` | - | C |
| Remove a pick: delete its chip | crates/ui/src/composer.rs:8504 | HAVE | apps/zgx/ui/screens/chat/composer.luau:984 `on_remove_cargo = shared.remove_cargo,` chip cross, renumbered by `shared.renumber` | - | C |
| Per-pick note. zgx only: drawn and sent, never set | - | PARTIAL | U22 left: no caller still; gpui's path has none. apps/zgx/ui/screens/chat/shared.luau:170 `function M.note_cargo(id: string, note: string)` no caller in ui/screens, ui/ds or plugins-builtin; read at apps/zgx/ui/ds/composer_cargo.luau:512, sent at apps/zgx/ui/ds/annotation.luau:269 | template? | C |
| Sent message shows the pick: inline chip in the bubble | crates/ui/src/composer.rs:2060 | PARTIAL | U22 left: an inline chip in a bubble's text is core work. apps/zgx/src/chat.rs:2260 `fn annotation_chip(pick: &Pick) -> Value {` a trailing file-style chip under the message, not inline | core? | C |

### Coverage notes

- U22 (2026-11-07): the transcript and the Markdown preview share ds/annotation_layer (pill, comment input, badges, tips; the wash through ds/markdown); staged text is cargo kind "quote" (screens/chat/shared); the prompt carries Zeron's quotes.rs blocks and the host reads them back with zeron_proto's badges. The old Mention and Attach doors are gone. Report: u22-report.md.
- gpui has two browser annotators selected by `#[cfg(target_os = "macos")]` at crates/ui/src/browser/view.rs:671 and :705. macOS uses overlay.ts plus annotate/mod.rs (Appshot delivery); Linux and Windows use browser/annotate.js plus browser/mod.rs (token delivery). zgx (`annotate_script.luau`) ports annotate.js on every platform, so on macOS, Reina's platform, zgx behaves like gpui's other path.
- Files with no user-visible surface of their own: crates/ui/src/browser/annotate/bun.lock (lockfile), package.json (build deps), tsconfig.json (build config), styles.generated.ts (Tailwind sheet for overlay.ts), annotate.generated.js, grab.generated.js and hook.generated.js (build output of overlay.ts, grab.ts, hook.ts), well-formed.ts (JSON helper for lone surrogates), hook.ts (one import; covered by the devtools hook row with crates/ui/src/browser/macos.rs:498). crates/ui/src/quotes.rs is a re-export plus one test; its row is the retired pill. `run_annotate_demo` (crates/ui/src/browser/annotate/mod.rs:576, `ZERON_ANNOTATE_DEMO`) is a debug harness.
- Internals behind rows rather than rows: `AnnotationEvent` reveal plumbing in crates/ui/src/transcript.rs:6483, strip measuring in crates/ui/src/composer.rs:8918, poll loop in crates/ui/src/browser/mod.rs:676 (zgx replaces it with `window.zgx.postMessage`, annotate_script.luau:44).
- Inventory `.maestro/topic/integrate-v02136/zgx-inventory.md` lines mapped: 40 to chip rows, 57 and 254 to the older flow rows (its "HAVE, different look" for quotes is now PARTIAL), 70 and 191 to browser rows (its HAVE holds only for the non-macOS model), 151 to the Cmd+Shift+I row, 190 to all text annotation rows (now merged to main).
- apps/zgx/ui/screens/files/comments.luau is line review comments (gpui comments.rs), staged as cargo kind "comment", on editor lines, not selected text. It is not annotations; the Markdown rows name the difference. apps/zgx/ui/ds/selection_menu.luau is the shared context menu; its only quoting caller is ds/transcript.
- Could not fully check, because the brief forbids running the app: the failed-send path in zgx (read at chat.rs:1430 only), whether Escape reaches the picker when zgx's address bar has focus, and engine token expansion beyond reading crates/proto/src/invocation.rs:211.
- Docs vs code: crates/ui/docs/conversation.md:97 says annotated text "stays highlighted"; crates/ui/src/annotations.rs:416 lights the wash only while the input is open. The checklist follows the code.
- Other regions: browser "Resume agent" chip at crates/ui/src/browser/view.rs:731 and the rest of view.rs (address bar, back, forward, external open) belong to right-side. Files tree "Add to chat" at crates/ui/src/files/context_menu.rs:211 belongs to right-side (zgx `shared.add_to_chat`). Supervisor Discuss staging a plain quote at crates/ui/src/shell/supervisor_actions.rs:153 belongs to tasks-supervisor. Terminal selection source at crates/ui/src/terminal/panel.rs:1693 belongs to right-side. Message rail annotation display at crates/ui/src/rail.rs:65 and engine title display at crates/engine/src/workspace_host.rs:955 belong to transcript. Mention chips in sent bubbles at crates/ui/src/transcript.rs:13495 belong to transcript. Side chat composer tab at crates/ui/src/composer.rs:10143 belongs to composer-pills.


## Working row, pills, composer, footer

### Working row (under the turn)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Working spinner | crates/ui/src/transcript.rs:10791 | HAVE | apps/zgx/ui/ds/working.luau:73 `status.StatusIcon { kind = "working", size = 16 }`; used at apps/zgx/ui/ds/transcript.luau:405 | - | A |
| Rolling flavour word, 21 words including Composing, turns every 7 s | crates/ui/src/transcript.rs:3481 | HAVE | apps/zgx/ui/ds/working.luau:29 `"ds.working.words.composing"`, :43 `ROTATE = 7`, RollText at :74; same 21 words | - | A |
| Elapsed timer, digits roll | crates/ui/src/transcript.rs:10985 | HAVE | U16: ds/working.luau:116 #working-clock RollText; shots u16-z-turn-*, digit caught mid-roll in u16-z-words-sheet | - | A |
| Live `· N tok/s` on the row | crates/ui/src/transcript.rs:11006 | HAVE | U16: as the trailer row; one WatchTokenRate per chat on screen, a hidden side chat lane has none (`chat.lane_on_screen`), closed by dropping its Watch, Rust `one_rate_stream_for_each_chat_on_screen`, Dev 64 panel closed: rate gone. U27d (tok/s A): unchanged source (engine `WatchTokenRate`, its 200-token and 4 s gate, 500 ms publish, rounded); Linux mock Dev read 46 tok/s from 5-6 s into the turn; Luau `working row: the live rate…` | - | A |
| Live `· N tokens`, the turn's output so far, after the rate | none in gpui (DECISIONS 2026-11-08 tok/s A, mock/after-merge.html §4 A) | PARTIAL (Mac proof U27d-M1) | U27d: chat.rs `turn_tokens` (the turn's text and reasoning since the prompt, chars/4 as the engine's meter counts before a bill) to `chat.turn_tokens` / `chat.lane.{slot}.turn_tokens` as "1.2K" (`format_tokens`); ds/working.luau #working-tokens reads it on the clock's 1 s tick, no frame of its own (Linux Dev: every tokens repaint shared the clock's frame); gone with the row, 0 frames idle after. Rust `a_running_turns_output_is_its_words_since_the_prompt`, Luau `working row: the turn's output so far…`, falsified; look on the Mac | core? | A |
| "Sending…" bridge before the turn begins | crates/ui/src/transcript.rs:10936 | HAVE | apps/zgx/ui/ds/working.luau:77 `locale.s("ds.working.sending")`; set by apps/zgx/ui/screens/chat/composer.luau:773 `waiting = "sending"` | - | A |
| "Queued, will send automatically" word in warning ink while offline | crates/ui/src/transcript.rs:10927 | HAVE | U16: as the trailer row; real offline path not held on Dev, Reina to confirm with the link down | - | A |
| "Starting a Cloud machine" and "Waking the Cloud machine" words | crates/ui/src/transcript.rs:10931 | HAVE | U16: as the trailer row; Rust and Luau tests only for the state, never on a real Cloud machine | - | O |
| "Consulting advisor" word | crates/ui/src/transcript.rs:10938 | HAVE | U16: as the trailer row; Dev 64 and Dev 72 same mock turn | - | A |
| Compaction wait row replaces the trailer | crates/ui/src/transcript.rs:10838 | HAVE | U20: transcript.luau `waiting_line` and the last row's trailer give way to `Compaction.Wait`; Luau `the wait stands…` (Sending… gone, then back), `a compaction never moves the reading place or the composer` | core? | A |
| "Not delivered, click to retry" row | crates/ui/src/transcript.rs:10833 | HAVE | apps/zgx/ui/ds/transcript.luau:381 `locale.t("ds.transcript.not_delivered")` with on_retry at :394; wired apps/zgx/ui/screens/chat/session.luau:265 to `chat.retry` apps/zgx/src/chat.rs:335 | - | A |

### Pill row above the composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Pill row itself, stays put, slots left, side chat tab right | crates/ui/src/composer/background.rs:335 | HAVE | U17 ds/composer.luau `pill_row` out of flow; test `a pill coming or going moves neither`; `u17-split-narrow-dark`. U27a: unchanged with the deck on; rises by the deck pill's height and gap (36) while the folded deck pill shows, so the two stack (mockup 1B); test `the composer holds still as the deck comes…` (falsified: row left at -34, fails :151); Mac U27a-M3 | template? | A |
| Sub-agent pill, one run: title plus `· state` (title truncates to a floor) | crates/ui/src/composer/background.rs:521 | HAVE | U17 `Roster.label`, min 140; `u17-long-pill-dark` | core? | A |
| Working pill, many runs: glyph plus `N Working`, plus `· N done` in green | crates/proto/src/background.rs:188 | HAVE | U17 `u17-fan-art-dark`, `u17-fan-leave-frames`, plus the locked `· K Asking` | core? | A |
| Agents glyph: spinning dots while working, fades to settled state | crates/ui/src/composer/background.rs:2157 | HAVE | U17 `P.Dots`, `Glyph`; `u17-fan-leave-frames` | core? | A |
| Reviewer run shown in the agents pill with its suffix | crates/ui/src/composer/background.rs:515 | MISSING | U17 left: no reviewer in zgx, rg `StartReview` empty; arrives with the review surface | core? | B |
| Running pill: `>_` plus `N Running` for shells | crates/ui/src/composer/background.rs:920 | HAVE | U17 `#pills-shells-pill` replaces the chat composer's Running tray; `u17-cmp-shells-dark`. U27a: the deck gets no running tasks in either composer (gate removed in screens/chat/composer and lane_tab, ds/composer passes none); test `its tabs are Queue and Plan alone…` (falsified with tasks passed: it and two chat_pills tests fail) | template? | C |
| Sidebar and header running count `● N`, caps at `99+`, pulses | crates/ui/src/running_pill.rs:47 | PARTIAL | U17 count stays where a row has no fan; a row with one shows tiles (locked C). Header count not in U17 | template? | A |
| Pills slide in, ghost slides out on leaving | crates/ui/src/composer/background.rs:308 | HAVE | U17 `pill_slot` presence enter and exit; agents pill also gives way in a narrow pane; `u17-split-narrow-dark` | template? | A |
| Card floats above the pill row out of flow, open pill shows active | crates/ui/src/composer.rs:13805 | HAVE | U17 `ui.popover` real popup; `active`; `u17-cmp-waiting-dark` | template? | A |
| Popover dismiss: outside click, Esc, re-click | crates/ui/src/composer/ask_pill.rs:289 | HAVE | U17 pressed on Dev 64 from pill, tab and row; test `Escape closes a card first`. After review: keyboard back in the composer unless a press outside took it; pressed on Dev 64. | template? | A |

### Roster and drill-in

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Roster header `N of M working` or Subagents | crates/proto/src/background.rs:214 | HAVE | U17 `Roster.heading`; `u17-cmp-roster-dark` | core? | A |
| Roster Stop all | crates/ui/src/composer/background.rs:729 | HAVE | U17 `#pills-roster-stop-all` over the stoppable rows; Luau only on mock | core? | A |
| Roster close button | crates/ui/src/composer/background.rs:739 | HAVE | U17 `#pills-roster-close`; `u17-cmp-roster-dark` | template? | A |
| Roster row: glyph, title, indent by depth | crates/ui/src/composer/background.rs:786 | HAVE | U17 see Background agents rows above | core? | A |
| Roster row: model tag with brand mark | crates/ui/src/composer/background.rs:1985 | HAVE | U17 `P.ModelTag`, mark by the model's maker (gpui shows the harness mark here; named in u17-report); `u17-cmp-roster-dark` | core? | A |
| Roster row: thinking chip | crates/ui/src/composer/background.rs:817 | HAVE | U17 chip from spawn effort, else the chat's, as gpui. Engine strips a spawn's effort from the doc, gpui the same: u17-report | core? | A |
| Roster row: tokens chip, compact count | crates/ui/src/composer/background.rs:824 | HAVE | U17 `Roster.compact`; test `the words` | core? | A |
| Roster row: state text (elapsed, Done, Stopped, Failed) | crates/ui/src/composer/background.rs:1976 | HAVE | U17 `Roster.state_text` | core? | A |
| Roster row: per-run Stop, disabled by harness | crates/ui/src/composer/background.rs:778 | HAVE | U17 `stoppable` Claude Code spawn or delegate, none otherwise; test `a harness that can't stop one subagent alone` | core? | A |
| Roster child thread rows with kind tag Agent, Fork, Side chat | crates/ui/src/composer/background.rs:848 | HAVE | U17 `Roster.runs`, `ds.pills.kind`; test `a child's kind and state follow its chat` | core? | A |
| Drill-in: head with glyph, title, state, Stop | crates/ui/src/composer/background.rs:1357 | HAVE | U17 `Detail`; `u17-cmp-detail-dark`. After review: re-finds its run: state, Stop, tokens and elapsed live, gone clears it; test `a drill-in follows its run`. | core? | A |
| Drill-in chips: model, thinking, tokens, tools count | crates/ui/src/composer/background.rs:1367 | HAVE | U17 `Detail`; `u17-cmp-detail-dark` | core? | A |
| Drill-in live feed with grouped tools | crates/ui/src/composer/background.rs:1465 | PARTIAL | U17 zgx transcript via `pill-detail` lane; flat feed look left to U21 | template? | A |
| Drill-in Show or Hide thinking | crates/ui/src/composer/background.rs:1419 | HAVE | U17 `#pills-detail-thinking`; pressed on Dev 64, thought row and summary word go | template? | A |
| Drill-in Copy | crates/ui/src/composer/background.rs:1435 | HAVE | U17 `#pills-detail-copy` | template? | A |
| Drill-in Open in pane | crates/ui/src/composer/background.rs:1451 | HAVE | U17 `#pills-detail-open`, `lanes.open_subagent` | template? | A |
| Drill-in Jump to latest and "No output yet" | crates/ui/src/composer/background.rs:1810 | HAVE | U17 `ShellDetail`; `ds.pills.no_output`, test `a shell's row says its latest line` | template? | A |
| Shells menu heading "Background shells" and `N running` | crates/ui/src/composer/background.rs:1071 | HAVE | U17 `ShellsBody` | template? | C |
| Shell row: command, description | crates/ui/src/composer/background.rs:1020 | HAVE | U17 moved from the tray to `ShellsBody`; `u17-shells-output-dark` | - | C |
| Shell row: elapsed | crates/ui/src/composer/background.rs:964 | HAVE | U17 `ShellsBody` tick, stopped when the menu closes | - | C |
| Shell row: Stop | crates/ui/src/composer/background.rs:966 | HAVE | U17 `ShellStop`, pressed on Dev 64. After review: gated on `session.shells_stoppable`. | - | C |
| Shell row: latest output line | crates/ui/src/composer/background.rs:983 | HAVE | U17 `shell_line` from `chat.shell_output`; `u17-shells-output-dark` | core? | C |
| Shell drill-in log, Copy, Jump to latest | crates/ui/src/composer/background.rs:1702 | HAVE | U17 `ShellDetail`; `u17-shell-detail-dark` | core? | C |
| Stop all for shells | crates/ui/src/composer/background.rs:653 | HAVE | U21: Sidecar Stop all through screens/chat/roster.luau `stoppable` (agents that can stop, shells where stoppable, no other task kind), `Pills.stop_all`; Luau tests/sidecar_stop_all, falsified | template? | C |

### Answer pill and waiting card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Answer pill `? N Waiting` across threads | crates/ui/src/composer/waiting.rs:233 | HAVE | U17 waiting.luau `Pill`, `chat.waiting` from `follow_asks`; `u17-cmp-waiting-dark` | core? | A |
| Waiting card tab strip: glyph plus title per item, tablist | crates/ui/src/composer/waiting.rs:301 | HAVE | U17 waiting.luau `Card`, newest first as gpui; `u17-waiting-tabs-dark` | core? | A |
| Waiting card close | crates/ui/src/composer/waiting.rs:364 | HAVE | U17 `#pills-waiting-close` | template? | A |
| Who line: Question, Plan, or decision label plus `· from` | crates/ui/src/composer/waiting.rs:385 | PARTIAL | U17 Question and Plan; decision label left with Supervisor | core? | A |
| Question from another thread answered in place | crates/ui/src/composer/ask_pill.rs:419 | HAVE | U17 `chat.waiting_answer`; on Dev 64 three chats answered, echoes in their journals, `chat.session.id` never moved | core? | A |
| Secret question note "Open the thread to enter it" | crates/ui/src/composer/ask_pill.rs:491 | HAVE | U17 waiting.luau, test `a secret asked elsewhere isn't typed in the card` | core? | A |
| Plan body: steps, "Nothing runs until you approve." | crates/ui/src/composer/waiting.rs:654 | HAVE | U17 `plan_body`; `u17-waiting-plan-dark` | core? | A |
| Plan Approve | crates/ui/src/composer/waiting.rs:662 | HAVE | U17 pressed on Dev 64, "Plan: Yes" in that chat | core? | A |
| Plan Approve as Task, with blocked tooltip | crates/ui/src/composer/waiting.rs:690 | MISSING | U17 left: no Tasks on zgx | engine? | C |
| Decision body: title, detail, numbered options, keys 1 to 9 | crates/ui/src/composer/waiting.rs:706 | MISSING | U17 left: no Supervisor on zgx | core? | C |
| Footer "Esc to answer later" and keeps typed text | crates/ui/src/composer/waiting.rs:475 | HAVE | U17 picks in named `ui.state`; test `Esc defers a question` | template? | A |
| Footer Open thread or Open Supervisor | crates/ui/src/composer/waiting.rs:478 | PARTIAL | U17 Open thread, the only route change; no Supervisor | core? | A |
| Footer Dismiss for decisions | crates/ui/src/composer/waiting.rs:450 | MISSING | U17 left: no Supervisor on zgx | core? | C |
| Card lines up with the pill, 520 wide, slides on switch | crates/ui/src/composer/waiting.rs:550 | HAVE | U17 `CARD_W`, popover on the pill, enter x 8 to 0, 150 ms; `u17-cmp-waiting-dark` | template? | A |
| Own-thread question in the composer: header, page, text | crates/ui/src/composer.rs:12223 | HAVE | apps/zgx/ui/ds/composer_ask.luau:64 `head(kind, page, on_close, close_hint)`; apps/zgx/ui/screens/chat/composer.luau:1065 `question = asks.question` | - | A |
| Own-thread question options with numbers, keys 1 to 9 | crates/ui/src/composer.rs:12425 | HAVE | apps/zgx/ui/ds/composer.luau:1843 `string.match(e.key, "^(%d)$")`, picks `q.options` at :1845 | - | A |
| Multi-select with "Select one or more options." | crates/ui/src/composer.rs:12425 | HAVE | apps/zgx/ui/ds/locale_en.luau:613 `"Select one or more options."`; apps/zgx/ui/screens/chat/asks.luau:80 toggles when `q.multi` | - | A |
| Back, Next, Submit | crates/ui/src/composer.rs:12511 | HAVE | apps/zgx/ui/ds/composer.luau:1424 Back, :1432 next or submit; apps/zgx/ui/screens/chat/asks.luau:95 chat.question_back | - | A |
| Close without answering · Esc | crates/ui/src/composer.rs:12481 | HAVE | apps/zgx/ui/ds/locale_en.luau:612 `"Close without answering · Esc"`; apps/zgx/ui/ds/composer.luau `closes_on_escape` | - | A |
| Placeholder "Type your own answer, or pick an option above" and the picked variant | crates/ui/src/composer/ask_pill.rs:14 | HAVE | apps/zgx/ui/ds/composer.luau:1673 `ds.composer.placeholder.answer_picked` else `.answer` | - | A |

### Cmd+I tray and Needs you (triage)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Title bar triage pill: stacked marks, `+N` | crates/ui/src/shell/triage.rs:1886 | MISSING | Searched `triage`, `needs_you`, `Needs you`, `Working now` in ui/screens, ui/account, src: empty; apps/zgx/ui/ds/session_row.luau:633 ranks status for sidebar badges only | core? | C |
| Pill words `N need you · N Working` | crates/ui/src/shell/triage.rs:1862 | MISSING | Same search | core? | C |
| Pill tooltip with Cmd+I shortcut | crates/ui/src/shell/triage.rs:681 | MISSING | Searched `ToggleTray`, apps/zgx/ui/screens/shell/keys.luau list has no tray entry | template? | C |
| Cmd+I keyboard path, ToggleTray | crates/ui/src/shell.rs:20444 | MISSING | apps/zgx/ui/screens/shell/keys.luau has no such id | template? | C |
| Tray summary "N need you, N running" variants, "Nothing needs you" | crates/ui/src/shell/triage.rs:1879 | MISSING | Same search | core? | C |
| Ask Supervisor button in the tray header | crates/ui/src/shell/triage.rs:810 | MISSING | zgx supervisor is engine connection only; `Ask Supervisor` not found | engine? | C |
| Needs you section with row exit animation | crates/ui/src/shell/triage.rs:773 | MISSING | Same search | core? | C |
| Need row words: Plan ready, Asks:, Supervisor · reason, Task · reason, Failed | crates/ui/src/shell/triage.rs:1553 | MISSING | Same search | core? | C |
| Need row Open button | crates/ui/src/shell/triage.rs:978 | MISSING | Same search | core? | C |
| Running section, "Nothing running." | crates/ui/src/shell/triage.rs:922 | MISSING | Same search | core? | C |
| Running row: brand tile, status dot, title, project · ring label, elapsed | crates/ui/src/shell/triage.rs:1004 | MISSING | Same search | core? | C |
| Working-now tree: agent lines under a run with guide lines, click opens agent | crates/ui/src/shell/triage.rs:1016 | MISSING | Same search; home widget version is in crates/ui/src/home.rs (other region) | core? | C |
| `N more agents` overflow | crates/ui/src/shell/triage.rs:1146 | MISSING | Same search | core? | C |
| Tray footer History (opens Inbox) | crates/ui/src/shell/triage.rs:867 | MISSING | No Inbox in zgx routes | core? | C |
| Tray footer Tasks | crates/ui/src/shell/triage.rs:876 | MISSING | zgx `tasks` are background shells, no Tasks route | engine? | C |
| Esc and outside click close the tray | crates/ui/src/shell/triage.rs:897 | MISSING | No tray | template? | C |
| New work card Needs you with Answer, Review, Open and Mark read | crates/ui/src/shell/triage.rs:1374 | MISSING | Searched `Mark read`, `new-work-cards`: empty | core? | C |
| New work card Running, `N more` | crates/ui/src/shell/triage.rs:1391 | MISSING | Same | core? | C |
| New work card Recent, "Done {ago}" | crates/ui/src/shell/triage.rs:1404 | MISSING | Same | core? | C |
| "N more waiting" or "in the tray" lines | crates/ui/src/shell/triage.rs:1321 | MISSING | Same | core? | C |
| Mark read tooltip: clear unread dot, decisions stay | crates/ui/src/shell/triage.rs:1729 | MISSING | Same | core? | C |
| Empty card line "Nothing" | crates/ui/src/shell/triage.rs:1711 | MISSING | Same | core? | C |

### Composer surface and text

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Text input, wrap, caret, undo, word and doc motion | crates/ui/src/composer.rs:6395 | HAVE | apps/zgx/ui/ds/composer.luau:1789 `label = locale.t("ds.composer.message")` on the field, caret tokens at :1806 | - | A |
| Placeholder "Do anything…" | crates/ui/src/composer.rs:7493 | HAVE | U15: en.json chat.composer.placeholder was "Ask anything, @ to mention…"; now gpui's words; shot u15-empty-dark | - | A |
| Placeholder "What's on your mind?" with no project | crates/ui/src/composer.rs:7971 | HAVE | U15: screens/chat/composer.luau placeholder, new chat with no project; Dev 64 shot u15-newchat-dark | template? | A |
| Plan placeholders, cross-fade on flip | crates/ui/src/composer.rs:116 | HAVE | U15: ds/composer.luau presence 220 ms, ds.composer.placeholder.plan and plan_asks; Dev 64 shot u15-plan-on-dark | template? | A |
| Enter sends, Shift+Enter newline, send-with setting | crates/ui/src/composer.rs:2196 | HAVE | apps/zgx/ui/ds/composer.luau:1876 `enter_breaks`; apps/zgx/ui/screens/chat/composer.luau:1018 `prefs.send_with` | - | A |
| Cmd+Enter sends the newest queued row with an empty draft | crates/ui/src/queue.rs:138 | HAVE | apps/zgx/ui/ds/composer.luau:1878 `e.cmd and not has_text()` then `props.on_queue_send` | - | A |
| Esc: dismiss card, then stop agent per setting, then blur | crates/ui/src/composer/ask_pill.rs:289 | HAVE | U15: menu first (mentions.use), queue edit next (on_escape), then store.escape, then blur; menu then blur pressed on Dev 64, the middle two by test. zgx still blurs where gpui parks elsewhere: decision in u15-report | - | A |
| Markdown in input: markers greyed, faces, code wash | crates/ui/src/composer_markdown.rs:13 | HAVE | apps/zgx/ui/ds/markdown_edit.luau:7 highlight; apps/zgx/ui/ds/composer.luau:1810 `highlight = mentions.highlight` calls `markdown.highlight` | - | A |
| Fenced code highlighted with its grammar in the draft | crates/ui/src/composer_markdown.rs:38 | PARTIAL | U15: ds/markdown_edit.luau takes ds/syntax per fence with the wash, state numbers settle; test "a fence's lines"; shot u15-pair-fence-dark. gpui also sets the code font: the zgx editor span has no font family, listed as fork polish | core? | A |
| List continuation and undo on Shift+Enter | crates/ui/src/composer_markdown.rs:13 | HAVE | apps/zgx/ui/ds/composer.luau:1898 `markdown.newline(value:peek(), a, b)` | - | A |
| Grow: one line, then opened out, cap and scroll | crates/ui/src/composer.rs:13304 | HAVE | apps/zgx/ui/ds/composer.luau:17 geometry comment and `TEXT_MIN, TEXT_MAX = 76, 260` | - | A |
| Dock glide between new chat and session | crates/ui/src/composer_dock.rs:544 | HAVE | apps/zgx/ui/screens/chat/composer.luau:1177 `anime.animate(place, ...)`, snap at :1195 | - | A |
| Panel handoff fade when the composer changes column | crates/ui/src/composer_dock/panel_handoff.rs:34 | MISSING | U15: read crates/ui/src/composer_dock/panel_handoff.rs, 320 ms fade through. zgx measured: 336 to 174 at once on a chat with its panel open. An opacity fade from a session effect ran before layout and never fired; removed, not left half done | template? | A |
| Terminal dock reserve shifts the composer | crates/ui/src/composer_dock.rs:563 | MISSING | U15: hand-off U25, terminal dock | core? | C |
| Disabled state for gone chat | crates/ui/src/composer.rs:13404 | HAVE | U15: expired line now in place, see next row; missing or offline as before | template? | A |
| Sidechat expired line, "Expired after 24 hours" | crates/ui/src/composer.rs:13404 | HAVE | U15: screens/chat/lane_tab.luau #expired-sidechat replaces the composer; test "a side chat past its day", falsified | template? | B |

### Attachments and paste

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Image tile 120 px over the draft | crates/ui/src/composer.rs:368 | HAVE | U15: ds/composer_cargo.luau image 120 radius 12, gap 8, disc 18 at -6; tests chat_drop, chip; Luau | template? | A |
| File chip | crates/ui/src/composer.rs:9156 | HAVE | U15: 56 tile as gpui, no size meta in gpui either; ds/composer_cargo.luau | - | A |
| Paste image | crates/ui/src/composer.rs:4324 | HAVE | apps/zgx/ui/screens/chat/composer.luau:1000 `store.paste_image()`, host chat.paste_image | - | A |
| Paste files copied in Finder | crates/ui/src/composer.rs:2392 | HAVE | apps/zgx/ui/ds/composer.luau:1815 `e.files and #e.files > 0 and props.on_files` | - | A |
| Drop files, whole-chat "Drop to attach" scrim | crates/ui/src/shell.rs:18028 | HAVE | apps/zgx/ui/screens/chat/composer.luau:1309 `DropOverlay { shown = shared.carrying }`, zone at :1122 | - | A |
| Pick with the + button, "Attach images" tooltip | crates/ui/src/composer.rs:9489 | HAVE | apps/zgx/ui/screens/chat/composer.luau:986 `ui.open_files`; apps/zgx/ui/ds/composer.luau:1215 attach label | - | A |
| Remove × on hover with tooltip | crates/ui/src/composer.rs:9068 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:174 `ds.composer_cargo.remove`, wired apps/zgx/ui/screens/chat/composer.luau:984 | - | A |
| Image lightbox, previous and next | crates/ui/src/attachments.rs:1323 | HAVE | apps/zgx/ui/ds/composer.luau:1644 `Lightbox.open(images, at, group)` | - | A |
| Upload progress ring on a chip | crates/ui/src/loaders.rs:339 | HAVE | U15: premise wrong: gpui's composer has no ring, it is on the sent bubble (crates/ui/src/transcript.rs:10683). Props kept unused, not drawn | core? | A |
| Failed upload chip with Retry | crates/ui/src/composer.rs:11482 | HAVE | U15: premise wrong: gpui has no failed chip or Retry; the Error notice and a restored draft. zgx: failure card, shared.restore; tests chat_paste | core? | A |
| Size and type errors ("too large (24 MB max)", "not a valid image") | crates/ui/src/attachments.rs:373 | HAVE | U15: chat.stat_files before staging, words in shared.refused shown in the failure card; over 24 MiB links as gpui; tests "file over", "refused in one" | core? | A |
| Image-only send label "Attached image", "N attached images" | crates/ui/src/attachments.rs:220 | PARTIAL | U15: queue row reads the words (ds/composer_dock attached_images). Rail and first prompt labels are not this unit's path; empty bubble as gpui | core? | A |
| Inline attachment token "Image 1", mention by `@` | crates/ui/src/composer.rs:8637 | PARTIAL | U15: numbers at attach, @ picks a staged one by label (completions.luau attachments). No inline chip in zgx text, token reads as styled words | core? | A |
| "Attached image" and "Attached file" rows in `@` | crates/ui/src/composer/mentions.rs:706 | HAVE | U15: ds/composer_mentions.luau pinned above files with those details; mentions tests | core? | A |
| Linked file chip, tooltip "Linked, not copied: path" | crates/ui/src/composer.rs:3404 | HAVE | U15: ds/composer_cargo.luau; tests chat_drop | template? | A |
| Long paste becomes an attachment chip | crates/ui/src/composer.rs:7577 | HAVE | U15: at 5,000 chars as gpui (no line rule). Pressed on Dev 64 by Cmd+V: 4,999 stays in the draft, 5,000 goes to a chip; shot u15-paste-chip-dark. Sits in the strip, gpui inline: decision | template? | A |
| Pasted chip preview, "Click to show in text field" | crates/ui/src/pasted_text.rs:71 | HAVE | U15: open_pasted; tests chat_paste "viewer" | template? | A |
| Pasted text overlay viewer with line numbers, Close | crates/ui/src/pasted_text.rs:188 | HAVE | U15: ds/pasted_text.luau, mounted once at the shell root; opened from a sent bubble on Dev 64, shot u15-pasted-viewer-dark. gpui has a subtitle of N lines and no gutter, as here | core? | A |
| Appshot tile strip 208 by 128 with hover preview and remove | crates/ui/src/composer.rs:9220 | HAVE | U15: ds/composer_cargo.luau; gpui has no hover image, border lift and tooltip as here; tests appshots | template? | B |
| Appshot limit message, 96 MB | crates/ui/src/composer.rs:8137 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:112 `ui.t("chat.appshots.limit")` toast | - | B |
| Quote chips, staged passages | crates/ui/src/composer.rs:8957 | HAVE | apps/zgx/ui/screens/chat/shared.luau:131 attach_quote; apps/zgx/ui/ds/composer_cargo.luau:42 annotation kind for a quote; apps/zgx/ui/screens/chat/composer.luau:689 sends with_quotes | - | A |
| Staged review comments: one count badge | crates/ui/src/composer/staged_comments.rs:9 | HAVE | U15: ds/composer_cargo.luau; tests chat_comments | template? | C |
| Staged comments menu: list, per-row remove | crates/ui/src/composer/staged_comments.rs:89 | HAVE | U15: ds/composer_cargo.luau; tests chat_comments | template? | C |
| Clear all comments | crates/ui/src/composer/staged_comments.rs:163 | HAVE | U15: ds/composer_cargo.luau; tests chat_comments | template? | C |
| Chips fold past eight: "+N more", "Show less" | crates/ui/src/composer.rs:9059 | HAVE | U15: count rule gone; folds only past window height - 320, as a short window would run off | - | A |
| Inline mention chip painting and pads in the draft | crates/ui/src/composer/chip.rs:261 | PARTIAL | U15: left: the zgx editor draws spans with a square wash and no inline boxes, so no pill, well or icon slot. Tokens read in type and accent. Fork polish, in the report | core? | A |
| Mention path tooltip after a delay | crates/ui/src/composer.rs:5859 | MISSING | U15: left: needs a point to offset hit test on the editor from Luau; fork polish, in the report | core? | A |

### Predictions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Whole prediction as placeholder on an empty draft | crates/ui/src/composer.rs:642 | HAVE | U27c: none while the Predictions built-in is off, and the host then watches no chat for one, so the engine makes none (src/chat.rs `chat.predictions`, Rust `predictions_turned_off_take_the_shown_one…`, falsified). U15: ds/composer.luau shown_prediction; Dev 64 through the engine with a local fake chat-completions endpoint, no model; shot u15-prediction-empty-dark | core? | B |
| Ghost text after typed prefix | crates/ui/src/composer.rs:7977 | HAVE | U15: #composer-ghost placed by el:caret_rect (fork 50ef4515); Dev 64 at 434,868; shot u15-prediction-ghost-dark; tests "a prediction shows", "a draft the prediction" | core? | B |
| Tab accepts prediction | crates/ui/src/composer.rs:13843 | HAVE | U15: Dev 64: "Run" + Tab gave "Run the tests next."; "fix" + Tab left it; falsified | core? | B |
| Sending consumes the prediction | crates/ui/src/composer.rs:10833 | HAVE | U15: chat.prediction_consume, chat.send drops it; host side compile and unit level | core? | B |

### Slash menu: every entry

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `/model`, opens model picker | crates/proto/src/command_catalog.rs:239 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:19 `name = "model"`, run at :77 `open_model_picker()` | - | A |
| `/new` | crates/proto/src/command_catalog.rs:244 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:20 `name = "new"`, :79 `route.new_chat()` | - | A |
| `/resume`, command palette | crates/proto/src/command_catalog.rs:246 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:21, :81 `view.palette:set(true)` | - | A |
| `/settings` | crates/proto/src/command_catalog.rs:251 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:22, :83 `route.settings()` | - | A |
| `/diff`, open changes | crates/proto/src/command_catalog.rs:252 | MISSING | U15: left: panel has no changes tab, as before | plugin? | C |
| `/files` | crates/proto/src/command_catalog.rs:253 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:23, :85 `show_files()` | - | A |
| `/terminal` | crates/proto/src/command_catalog.rs:254 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:24, :87 `show_terminal()` | - | C |
| `/rename` | crates/proto/src/command_catalog.rs:256 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:25, :89 `sidebar.rename(session)` | - | A |
| `/stop` | crates/proto/src/command_catalog.rs:261 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:26, :91 `store.interrupt(session)` | - | A |
| `zeron:name` when the agent owns the name | crates/proto/src/command_catalog.rs:279 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:41 ``name = `zeron:{name}` `` | - | A |
| `/compact [focus]`, every harness | crates/proto/src/command_catalog.rs:10 | HAVE | U15: completion.rs order and flag; send intercept CompactChat; test "/btw and /compact", falsified. Not run against a harness that compacts (mock refuses) | core? | A |
| `/compact` blocked row with reason, dimmed | crates/ui/src/composer/slash.rs:687 | HAVE | U15: row "Mock does not support compaction" dimmed on Dev 64, pair u15-pair-slash-dark | core? | A |
| `/btw [prompt]` | crates/proto/src/command_catalog.rs:62 | HAVE | U15: listed first; send intercept opens a side chat, no turn here; test, falsified; on Dev 64 in the menu | core? | B |
| `/sidechat` typed, not listed | crates/proto/src/command_catalog.rs:115 | HAVE | U15: typed runs, filtered from the list | core? | B |
| `/computer-use [request]` | crates/proto/src/command_catalog.rs:39 | MISSING | U15: hand-off U25, filtered from the list on purpose | engine? | B |
| Claude terminal-only rows with "Terminal" tag, dimmed | crates/ui/src/composer/slash.rs:721 | HAVE | U15: terminal_only flag from completion.rs; ds/composer_mentions; tests the catalog. Not seen with Claude: no real harness | core? | B |
| Agent built-in commands | crates/ui/src/composer/slash.rs:129 | HAVE | apps/zgx/src/completion.rs:72 `ListCommands`; apps/zgx/ui/screens/chat/invocations.luau:95 rows, canonical link at :153 | - | A |
| Keeps only built-ins under `/` when skills are separate | crates/proto/src/command_catalog.rs:78 | HAVE | apps/zgx/ui/screens/chat/composer.luau:539 `if not prefs.completion(agent()).separate` appends skills, else `/` lists commands only | - | A |
| Loading skeleton rows | crates/ui/src/composer/slash.rs:645 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:304 `Skeleton.Row`, `loading()` | - | A |
| Empty messages by mode | crates/ui/src/composer/slash.rs:660 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:272 none_available or none_matching; apps/zgx/ui/screens/chat/composer.luau:1109 commands_or_skills | - | A |
| Error line in danger ink, "requires a connection" | crates/ui/src/composer/slash.rs:635 | HAVE | U15: failed line, PR 1237 shape; tests chat_invocations | template? | A |
| Warm prefetch so first `/` opens on rows | crates/ui/src/composer/slash.rs:402 | HAVE | U15: completions.luau warmed; tests | template? | A |
| Row icon, name, description, `<hint>` suffix | crates/ui/src/composer/slash.rs:707 | HAVE | U15: invocation_detail in completion.rs; Dev 64 "Side chat: ask about this chat without touching it · <prompt>" | core? | A |
| Scrollbar rail on overflow | crates/ui/src/composer/slash.rs:745 | HAVE | U15: ds/rail on the list, virtual: 1,200 rows build 8 options on Dev 64 | template? | A |
| Picked command becomes a chip and canonical link | crates/ui/src/composer.rs:1291 | PARTIAL | U15: canonical link at send, styled words in the draft; no inline chip in zgx text, same reason as chip painting | core? | A |

### At menu

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| File rows, search as typed | crates/ui/src/composer/mentions.rs:693 | HAVE | apps/zgx/ui/screens/chat/composer.luau:592 `files.search(target, t.query)`, rows at :600 with `file = not f.dir` | - | A |
| Folder rows | crates/ui/src/composer/mentions.rs:745 | HAVE | apps/zgx/ui/screens/chat/composer.luau:605 `dir = f.dir`; apps/zgx/ui/ds/composer_mentions.luau:211 `FileIcon { dir = item.dir }` | - | A |
| Thread rows in `@`: harness mark, title, status badge, project, "Threads" heading | crates/ui/src/composer/mentions.rs:430 | HAVE | U21: screens/chat/completions.luau `thread_items` (this device, own project first, 6, never the open chat), ds/composer_mentions.luau thread rows; Luau tests/chat_thread_mentions | core? | A |
| Mention self refused "This is the open thread" | crates/ui/src/composer.rs:8546 | HAVE | U15 drop path refused; U21 `@` leaves the open chat out (gpui's exclude); Luau `@ threads: the open chat can't be mentioned`, falsified | template? | A |
| Task rows in `@`: status icon, column word, project, "Tasks" heading | crates/ui/src/composer/mentions.rs:551 | HAVE | U26: screens/chat/completions.luau `task_items` (open first, this project first, 5 idle, 8 with a query), ds/composer_mentions Tasks after Threads; a pick puts `[title](zeron-task:<id>)` in the draft; Luau tests/chat_task_mentions.test.luau | engine? | C |
| `task ` scope, "Tasks only" line, 'Delete "task " to search everything' | crates/ui/src/composer/mentions.rs:782 | PARTIAL | U26: ds/mention_tokens `@task …` token past spaces, tasks alone, done ones too (Luau `@task scope`, falsified); no "Tasks only" line or its Delete hint | engine? | C |
| Empty lines "No files available", "No matching files, threads or tasks" | crates/ui/src/composer/mentions.rs:684 | HAVE | U15: ds/composer_mentions.luau; mentions tests | template? | A |
| Search failure lines "File search failed", "older zeron" | crates/ui/src/composer.rs:7160 | HAVE | U15: completions.luau search_failed, search_outdated; tests | template? | A |
| Arrow keys, Enter or Tab take, Esc dismiss | crates/ui/src/composer/mentions.rs:275 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:177 Arrow keys, :184 Enter or Tab, :190 Escape | - | A |
| Drag a sidebar thread to mention, "Drop to mention" scrim | crates/ui/src/composer.rs:8546 | HAVE | apps/zgx/ui/screens/chat/composer.luau:1311 `carrying_session`, `chat.composer.drop_to_mention` | - | A |

### Dollar menu and skills

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `$` skills list, gated by Use $ setting | crates/ui/src/composer/slash.rs:285 | HAVE | apps/zgx/ui/screens/chat/composer.luau:1101 `prefs.completion(agent()).dollar`; apps/zgx/ui/screens/chat/invocations.luau:99 `icon = "magic-stick"` | - | B |
| Display name "Code Review" from `code-review` | crates/proto/src/command_catalog.rs:126 | HAVE | U15: read completion.rs row label from the engine's skill name; mock skills only on Dev 64 | core? | B |
| Skill pill in the draft, violet | crates/ui/src/composer/chip.rs:242 | PARTIAL | U15: gpui's violet ink as $zeron.composer.token.skill, #c4b4ff and #7f22fe; no pill, same reason as chip painting | core? | B |

### Controls under and beside the draft

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Plan chip beside +, labelled when wide | crates/ui/src/composer.rs:13026 | HAVE | U15: #composer-plan, 22x13 track, label when open or pill >= 720; the access panel's plan row removed: one door. Shots | template? | A |
| Plan tooltips with Shift+Tab | crates/ui/src/composer.rs:13076 | HAVE | U15: gpui's two sentences by plan_asks | template? | A |
| Shift+Tab toggles plan | crates/ui/src/composer.rs:13847 | HAVE | U15: test, falsified; list outdent and an open menu first, as gpui | template? | A |
| Start plan send button with morph | crates/ui/src/composer.rs:13090 | HAVE | U15: 280 ms cubicBezier(.3,1.25,.5,1); Dev 64 shot u15-plan-on-dark | template? | A |
| Profile chip, model half | crates/ui/src/pickers.rs:5869 | MISSING | U15: hand-off U19 | core? | A |
| Profile chip, profile half, opens profiles-only card | crates/ui/src/pickers.rs:5890 | MISSING | U15: hand-off U19 | core? | A |
| Profile drift dot | crates/ui/src/pickers/profiles.rs:450 | MISSING | U15: hand-off U19 | core? | A |
| Access chip, tooltip when folded | crates/ui/src/pickers.rs:6933 | HAVE | apps/zgx/ui/ds/composer.luau:1363 `ds.composer.access.label`, fold to icon per the footer rules at :9 | - | A |
| Access: Supervised | crates/proto/src/agent.rs:605 | HAVE | apps/zgx/ui/ds/composer.luau:347 `value = "supervised", icon = "access-supervised"`, hint; apps/zgx/ui/ds/composer.luau:136 session binding | - | A |
| Access: Auto-accept edits | crates/proto/src/agent.rs:606 | HAVE | apps/zgx/ui/ds/composer.luau:351 `value = "edits"` | - | A |
| Access: Full access, danger tint | crates/ui/src/pickers.rs:7033 | HAVE | U15: gpui's is $warning with the triangle glyph; chip and panel row (Dropdown accent_ink, item.ink); shot u15-zoom200-draft | template? | A |
| Access list filtered by what the harness offers | crates/ui/src/pickers.rs:328 | HAVE | U15: catalog access_modes; note for a one-mode agent (chat.composer.access_only) | core? | A |
| Worktree badge ahead N, tooltip "N commits not in base" | crates/ui/src/work_tree_badge.rs:7 | HAVE | U15: session_place.badge, real base name; Dev 64 by a session value, shot u15-wt-ahead-dark | core? | A |
| Worktree badge merged, "In base, N uncommitted" | crates/ui/src/work_tree_badge.rs:10 | HAVE | U15: session_place.badge; Dev 64 by a session value, shot u15-wt-merged-dark | core? | A |
| Session footer label: Worktree · folder, Local checkout, Cloud | crates/ui/src/pickers.rs:6324 | HAVE | U15: session_place.fixed; test "a chat's footer"; "Local checkout" on Dev 64 | template? | A |
| "· removed" suffix | crates/ui/src/pickers.rs:6340 | HAVE | U15: ds.composer.footer_removed | core? | A |
| Live branch name, Detached, No ref | crates/ui/src/pickers.rs:6349 | HAVE | U15: session_place.fixed | template? | A |
| Session branch chip opens worktree and branch popover | crates/ui/src/pickers.rs:6740 | HAVE | U15: #composer-session-branch, Dropdown 320 wide; pressed on Dev 64, shot u15-branch-open-dark | core? | A |
| Worktree move: pick a worktree, setChatWorkTree | crates/ui/src/pickers.rs:3412 | HAVE | U15: chat.set_work_tree guarded; host compile and unit level, not run against a real second worktree | core? | A |
| "No worktree for name" note | crates/ui/src/pickers.rs:3397 | PARTIAL | U15: said in the notice line, gpui under a hairline in the popover: difference | core? | A |
| New chat checkout picker: Current checkout, New worktree | crates/ui/src/pickers.rs:7092 | HAVE | apps/zgx/ui/ds/composer.luau:404 CHECKOUTS local and worktree; apps/zgx/ui/screens/chat/where.luau plan | - | A |
| New chat branch list with search | crates/ui/src/pickers.rs:6184 | HAVE | apps/zgx/ui/ds/composer.luau:2030 `search = ...branch.search`; apps/zgx/ui/screens/chat/composer.luau:980 `where.branches` | - | A |
| Branch list sections Worktrees and Branches, per-row badge | crates/ui/src/pickers.rs:6795 | PARTIAL | U15: sections on a session's list, as gpui (session only); no per-row badge yet | template? | A |
| "Showing N of M refs", "No refs found." | crates/ui/src/pickers.rs:6922 | HAVE | U15: Dropdown cap and cap_words, after the filter so search reaches past 300; both pickers | template? | A |
| Device chip, new chat | crates/ui/src/pickers.rs:6127 | HAVE | apps/zgx/ui/ds/composer.luau:638 `ds.composer.device.label` submenu in the Work in panel, wired apps/zgx/ui/screens/chat/composer.luau:977 `where.devices` | - | O |
| Project chip, new chat | crates/ui/src/pickers.rs:6048 | HAVE | apps/zgx/ui/ds/composer.luau:603 project submenu, New project at :610 | - | A |
| Side chat tab on the composer's top edge | crates/ui/src/composer.rs:10150 | HAVE | U15: #composer-side-chat 114x42, no layout room, tucked; Dev 64; pair u15-pair-empty-dark. Is a Tab stop as gpui | template? | B |
| Tab tooltip "Side chat (/btw): ask on the side" with shortcut | crates/ui/src/composer.rs:10189 | HAVE | U15: chat.side_chat cmd+; (keys.luau one line, ui.command in composer.luau), hint follows a rebind; pressed on Dev 64: opens with the keys in its field, second press closes, as gpui; test lanes_in_place falsified; shot u15-sidechat-open-dark | template? | B |
| Dictation button | crates/ui/src/composer.rs:12643 | PARTIAL (Mac proof U28-M9) | U28: wired, see ### Voice (composer) "Composer mic button". U27c: hides while the Voice built-in is off | core | D |
| Dictation track, voice bars, clock | crates/ui/src/composer.rs:12943 | PARTIAL | U28: the track and its clock follow the composer's own dictation; bars not level-driven (### Voice composer rows) | core | D |
| Dictation status card: Getting ready, No speech, Hold to dictate, Dictation unavailable, Dictation stopped | crates/ui/src/composer.rs:12832 | HAVE | U28: see ### Voice (composer) "Status line" | core | D |
| Hold to talk shortcut Cmd+D | crates/ui/src/composer.rs:3730 | PARTIAL (Mac proof U28-M11) | U28: see ### Voice (composer) "Hold shortcut" | core | D |
| Send button | crates/ui/src/composer.rs:13237 | HAVE | apps/zgx/ui/ds/composer.luau:1398 `ds.composer.send_message`, disabled until text or cargo | - | A |
| Queue button while running | crates/ui/src/composer.rs:13235 | HAVE | apps/zgx/ui/ds/composer.luau:1398 `ds.composer.queue_message` when `running` | - | A |
| Stop button, red square | crates/ui/src/composer.rs:13184 | HAVE | apps/zgx/ui/ds/composer.luau:1410 `ds.composer.stop`, on_stop to chat.interrupt | - | A |
| Resume button on a stopped turn | crates/ui/src/composer.rs:13201 | HAVE | U15: #composer-resume; Dev 64 after Stop; tests "a stopped turn", "words typed", falsified | core? | A |
| Out of Cloud credits tooltip and block | crates/ui/src/composer.rs:13233 | HAVE | U15: send_block dims and explains, toast opens Billing; Luau suite; no Cloud on Dev | core? | O |
| Queued edit: "Save to queue" state on the button | crates/ui/src/composer.rs:13860 | HAVE | apps/zgx/ui/screens/chat/composer.luau:658 Send saves when editing; apps/zgx/ui/screens/chat/composer.luau:1044 on_queue_save | - | A |

### Queue and steer rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Queue tray, overlapping under the pill | crates/ui/src/queue.rs:362 | PARTIAL (Mac proof U27a-M1, U27a-M2) | U27a: the deck's Queue tab (ds/composer_deck over ds/composer_dock `queue_list`): folded to one line over the composer ("≡ 2 queued · Plan 3/5"), open as tabs Queue N, Plan k/n; folded by default (1B, Reina's mockup), where gpui's rows always stand. Tests composer_deck_1b, chat_queue (on the deck), Linux Dev shots u27a-linux-* | - | A |
| Primary action Steer | crates/ui/src/queue.rs:1289 | HAVE | U27a: the deck's rows are ds/composer_dock's `queue_row`; Linux Dev: two queued during a mock turn, Steer took row 1, the turn kept running; tests chat_queue, composer_deck_1b | - | A |
| Primary action Send next | crates/ui/src/queue.rs:1290 | HAVE | U15: asks.can_steer from the catalog; test "a row's one action"; gpui rule | core? | A |
| Primary action Send now | crates/ui/src/queue.rs:1291 | HAVE | U15: row with files; Dev 64 pair u15-pair-queued-file-dark; sent, chip in the transcript | core? | A |
| Action tooltips with key | crates/ui/src/queue.rs:112 | HAVE | apps/zgx/ui/ds/composer_dock.luau:405 `_hint`, `hint_last` with cmd+enter | - | A |
| Disabled "Waiting for provider capabilities" | crates/ui/src/queue.rs:1230 | HAVE | U15: steers nil with a new host; old host reads as today; test | core? | A |
| Grip drag to reorder, lifted row, ghost | crates/ui/src/queue.rs:663 | HAVE | U27a: `dock.queue_list` (ui.each reorder) inside the deck; test chat_queue `a row dragged takes its place at once…` on the deck | - | A |
| Keyboard reorder | crates/ui/src/queue.rs:1343 | HAVE | U27a: the same ui.each `reorder` and `item_label` in the deck (Alt+↑/↓); no test of the keys | - | A |
| Thumbnails on a row, image preview | crates/ui/src/queue.rs:1042 | HAVE | U15: queue[i].cargo; Dev 64; gpui draws an inline chip for a pasted text, difference | core? | A |
| "+N" more attachments with tooltip | crates/ui/src/queue.rs:775 | HAVE | U15: same; tests chat_queue | core? | A |
| Edit | crates/ui/src/queue.rs:556 | HAVE | U27a: in the deck's rows, shown under the pointer (upstream's deck, the mockup draws Steer ✕ only; gpui shows it at .72); tests composer_deck_1b, chat_actions, side_chat_queue | - | A |
| Remove, "Removing…" | crates/ui/src/queue.rs:571 | HAVE | U27a: ✕ after the primary action, .72 at rest as gpui (mockup "Steer ✕"); "Removing…" kept; tests chat_queue, composer_deck_1b | template? | A |
| Save to queue, Cancel while editing | crates/ui/src/queue.rs:606 | HAVE | apps/zgx/ui/ds/composer_dock.luau:432, :443; apps/zgx/ui/screens/chat/composer.luau:1044 and :1047 | - | A |
| "Editing in composer" and "Saving…" | crates/ui/src/queue.rs:816 | HAVE | U15: saving_row; tests | template? | A |
| "Editing on {device}" lock | crates/ui/src/queue.rs:543 | HAVE | apps/zgx/src/chat.rs:3449 `"Being edited on another device"`, apps/zgx/ui/ds/composer_dock.luau:49 `locked` disables actions; generic words | - | A |
| "Needs review" row | crates/ui/src/queue.rs:547 | HAVE | U15: queue[i].review; tests chat_queue | core? | A |
| "Sends after compaction" row | crates/ui/src/queue.rs:652 | PARTIAL | U15: words yes, no "m:ss left": host has no median | core? | A |
| Steer notice "This agent can't be steered mid-turn..." | crates/proto/src/agent.rs:695 | HAVE | U15: caption_line, with Steer set and words typed; gpui's condition. U27a: the caption stays with the deck on (upstream dropped it with its deck) | template? | A |
| Queued-message link notice "messages will send when you're back" | crates/ui/src/composer.rs:792 | HAVE | apps/zgx/ui/screens/chat/link_notice.luau, apps/zgx/ui/screens/chat/composer.luau:423 `LinkNotice.of { intent = ...#queue:get() > 0 }` | - | A |
| Removal failures "already left the queue", no safe removal | crates/ui/src/queue.rs:1397 | PARTIAL | U15: "gone" worded; "no safe removal" has no host word | template? | A |

### Todo panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Header Todo done/total | crates/ui/src/todo_panel.rs:454 | HAVE | U27a: the deck's Plan tab "Plan k/n", and "Plan k/n" in the folded pill; `dock.plan`; test chat_tasks `a plan waits folded…` | - | A |
| Header current item or "All done" | crates/ui/src/todo_panel.rs:395 | HAVE | apps/zgx/ui/ds/composer_dock.luau:888 `ds.composer_dock.all_done` | - | A |
| Expand and collapse | crates/ui/src/todo_panel.rs:390 | PARTIAL (Mac proof U27a-M2) | U27a: the deck's tab and chevron; nothing opens itself (1B), where gpui opens a plan with work left; test chat_tasks | - | A |
| Dismiss when finished | crates/ui/src/todo_panel.rs:498 | HAVE | U15: on_dismiss_todos; offered whenever idle, as gpui; Dev 64 u15-todo-later-dark | template? | A |
| Fold "N earlier" and "N later", hide and show | crates/ui/src/todo_panel.rs:530 | HAVE | apps/zgx/ui/ds/composer_dock.luau:642 `show_steps`, shows once `show_all`; no re-hide | - | A |
| Row glyphs done, active spin, pending | crates/ui/src/todo_panel.rs:645 | HAVE | apps/zgx/ui/ds/composer_dock.luau:104 step_ring and working ring under `live` | - | A |
| Tidies itself once done and settled | crates/ui/src/todo_panel.rs:198 | HAVE | U27a: the deck folds the plan once as it settles, opened by hand after it stays (upstream's deck refolded it every time); test chat_tasks `a plan tidies itself…` (falsified: refold each time, fails :108) | - | A |

### Notices above the composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Failure chip Warning or Error, click to clear | crates/ui/src/composer.rs:13584 | HAVE | U15: #composer-failure card, role alert, copy; click clears on Dev 64; composer foot does not move; shots u15-notice-*. U27a: the notice line stays above the composer with the deck on: upstream shows it as the deck's first alert, alerts stay off in 1B | - | A |
| Link notice, spinner or dot: Offline, Reconnecting, Syncing, Can't reach | crates/ui/src/composer.rs:792 | HAVE | apps/zgx/ui/screens/chat/link_notice.luau; apps/zgx/ui/screens/chat/composer.luau:423 | - | A |
| Compaction running chip with rolling words | crates/ui/src/composer.rs:13607 | HAVE | U20: ds/compaction `Chip` (RollText), above the composer; Luau `the composer's chip…`; Linux Dev /compact | core? | A |
| Resume compaction card: Compact, Keep full history | crates/ui/src/composer.rs:13648 | HAVE | U20: as the resume row above; colours Mac U20-M4 | core? | A |
| "Compaction failed: ..." | crates/ui/src/composer.rs:10082 | HAVE | U15: chat.compact rejection reason in the failure card; compile and Luau level | core? | A |
| Computer effort tip: Use Medium, Dismiss tip | crates/ui/src/composer.rs:13689 | MISSING | U15: hand-off U25 | engine? | B |
| Limit notice words: limit reached, Resets at | crates/ui/src/composer/limit_notice.rs:113 | PARTIAL | U15: ds/composer_limit.luau; tests "a limit", "a reset already past", falsified. No {window} word: host has no usage window here. Look by a session value on Dev 64, shot u15-limit-worktree-dark | core? | B |
| Limit: Waiting for the reset | crates/ui/src/composer/limit_notice.rs:40 | HAVE | U15: same; test; shot u15-limit-waiting-dark by a session value | core? | B |
| Limit: Switch to model | crates/ui/src/composer/limit_notice.rs:147 | HAVE | U15: ResolveLimitOffer or the model menu; test words; RPC compile level | core? | B |
| Limit: Wait for reset | crates/ui/src/composer/limit_notice.rs:173 | HAVE | U15: wait then arm, as gpui; RPC compile level | core? | B |
| Limit: Cancel | crates/ui/src/composer/limit_notice.rs:191 | HAVE | U15: SetLimitResume; RPC compile level | core? | B |
| Cannot send reasons: no agent, older engine, reference limit, Cloud credits | crates/ui/src/composer.rs:11050 | PARTIAL | U15: engine, credits, sizes, expired, compact worded; older engine and reference limit not worded | template? | A |
| Draft and staged files restored on failed send | crates/ui/src/composer.rs:11935 | HAVE | U15: shared.restore; tests "restore" | - | A |

### Review chip

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Review chip with +add and −del | crates/ui/src/composer/review_chip.rs:547 | PARTIAL (Mac proof U27b-M1) | U27c: "the built-in on" is now Settings → Plugins' Review row, key `builtin_review` (the engine package is gone: the engine forgot a built-in's off at every restart). U27b: the chip left the composer; the Review built-in's button in the chat header (`#titlebar-actions`, screens/shell/title_bar.luau → screens/chat/review.luau `Button`), shown only with something to review (host `reviewable`: counts in its scope, or a run) and the built-in on; the counts are in its scope menu, not on the button (mockup "◎ Review"). Counts reload as a turn starts or ends (review.rs `sessions_changed`, gpui's stats key). Luau `the chat's Review stands in its header…` (falsified: built-in gate off, fails :59); Linux mock Dev: appeared after a turn that left a change | core? | B |
| Chip states Busy tip, Refresh, Done, Stop | crates/ui/src/composer/review_chip.rs:596 | PARTIAL (Mac proof U27b-M1) | U27b: the header button says Reviewing and is disabled while the run goes (Luau `Review runs the review, says Reviewing and takes no second press…`; Dev: `#chat-review button "Reviewing" disabled`); done, the outcome is the transcript block (No issues found, Couldn't read the findings, Stopped, Review failed: why). No Stop on hover (left) | core? | B |
| Scope rows Uncommitted, Branch, Latest turn | crates/ui/src/composer/review_chip.rs:876 | PARTIAL (Mac proof U27b-M1) | U27b: on the header button's secondary click (no caret: one control in the header), proto `scope_rows` with counts, a pick is `review.scope`. Not driven by a test in U27b (the test API has no secondary click) nor on the Dev | core? | B |
| Scope Commit with submenu and "Filter commits…" | crates/ui/src/composer/review_chip.rs:1451 | MISSING | (U25, left) no commit picker | core? | B |
| Reviewer list, Auto and agents | crates/ui/src/composer/review_chip.rs:943 | MISSING | U27b: no per-run pick (the header is one door); the run takes Settings → Code review's reviewer: StartReview is sent no reviewer unless the chat picked one (it sent an explicit Auto before, which overrode Settings). Rust `the_review_runs_the_reviewer_settings_chose…` (falsified: Auto sent, fails); Dev: Settings reviewer Mock, the block says "Mock · mock-1" | core? | B |
| Reviewer model submenu, Default | crates/ui/src/composer/review_chip.rs:1190 | MISSING | (U25, left) | core? | B |
| Reviewer thinking row | crates/ui/src/composer/review_chip.rs:1324 | MISSING | (U25, left) | core? | B |
| Review now row | crates/ui/src/composer/review_chip.rs:1021 | PARTIAL (Mac proof U27b-M1) | U27b: the scope menu's last row, proto `start_label` ("Review uncommitted"); the button's tip says it too | core? | B |
| Findings card: Bug, Risk, Nit, state labels | crates/ui/src/composer/review_chip.rs:1653 | PARTIAL (Mac proof U27b-M2) | U27b: no card over the composer; the transcript block (Review findings row above): severity pill in gpui's `severity_colors`, title, reason, place, outcome badge | core? | B |
| Finding dismiss | crates/ui/src/composer/review_chip.rs:1757 | MISSING | U27b: the approved mockup's block has no Dismiss (Fix while Open only); the host's `review.dismiss` stays, unused | core? | B |
| Fix remaining | crates/ui/src/composer/review_chip.rs:1781 | PARTIAL (Mac proof U27b-M2) | U27b: "Fix all open" in the block's head and Fix on each open finding: `review.fix` (proto `take_fixable`: open, not handed, not outdated; `HandReviewFindings`), comments staged on that chat's composer. Luau `Fix stages that finding as one composer comment; Fix all open stages the open ones only` (falsified: Fix sent no id, fails :102), Rust `a_finished_review_reads…` (take_fixable(None) gives the open one only); Dev: Fix → "1 comment", Fix and Fix all gone | core? | B |

### Claude cards and settings panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `/context` card on Claude Code | crates/ui/src/composer/claude_cards.rs:93 | MISSING | Searched `claude_card`, `ClaudeCard`, `/context`, `ReadClaudeConfig` in src, ui: empty. Goes to the agent as text | core? | A |
| `/usage` and `/cost` card | crates/proto/src/app_commands.rs:79 | MISSING | Same | core? | B |
| `/model [name]` card | crates/ui/src/composer/claude_cards.rs:279 | MISSING | Same; zgx `/model` opens the picker only | core? | A |
| `/mcp` card | crates/proto/src/app_commands.rs:83 | MISSING | Same | core? | B |
| Terminal-only command card | crates/proto/src/app_commands.rs:85 | MISSING | Same | core? | B |
| Card retry and start from a new chat | crates/ui/src/composer/claude_cards.rs:184 | MISSING | Same | core? | B |
| Settings panel "Claude Code settings", tabs Status, Config, Stats | crates/ui/src/composer/claude_config.rs:560 | MISSING | Same | core? | B |
| Config filter, counts, `N shown`, row editing, Save | crates/ui/src/composer/claude_config.rs:811 | MISSING | Same | core? | B |
| Status pane "Asking Claude Code…" | crates/ui/src/composer/claude_config.rs:1150 | MISSING | Same | core? | B |
| Stats pane: Favorite model, Sessions, Active days, Current streak, Longest session, Tokens | crates/ui/src/composer/claude_config.rs:1218 | MISSING | Same | core? | B |
| Key hints Enter or Space change, Tab tab, Esc close | crates/ui/src/composer/claude_config.rs:735 | MISSING | Same | core? | B |
| Summary row with Reopen | crates/ui/src/composer/claude_config.rs:1377 | MISSING | Same | core? | B |

### Task completions and focus

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Task text `/` and `$` and `@` completions | crates/ui/src/composer/task_completions.rs:52 | MISSING | No Tasks in zgx; `tasks` there are shells | engine? | C |
| Type to focus: any printable key from parked focus types into the composer | crates/ui/src/shell.rs:16642 | HAVE | U15: screens/chat/typing.luau; Dev 64: typed "hello" with nothing focused, new chat too; test, falsified. Panel home letters win only while panel home shows | core? | A |
| Cmd+V from parked focus pastes into the composer | crates/ui/src/shell.rs:16729 | HAVE | U15: Dev 64 by the driver's paste stroke (fork 50ef4515): "pasted words" in the draft; clipboard saved and restored | core? | A |
| Focus returns after pick or attach | crates/ui/src/composer.rs:13348 | HAVE | apps/zgx/ui/screens/chat/shared.luau:195 `M.focus:add(1)` in attach_files | - | A |

### Drafts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Per-chat draft swap on navigation | crates/ui/src/draft_store.rs:212 | HAVE | apps/zgx/ui/screens/chat/shared.luau:82 `M.show`, apps/zgx/ui/screens/chat/composer.luau:653 | - | A |
| Draft saved to disk across launches | crates/ui/src/draft_store.rs:308 | MISSING | U29: the other interface's saved drafts come into the composer at cutover (src/migration.rs `drafts`, with their files copied; Rust `migration::tests::drafts_come_across_with_the_files_still_there`; Linux Dev run 3) and, after review, stay in `migrated-drafts.json` in the app folder, put back at each launch until each is sent or cleared (Rust `migration::tests::a_carried_draft_comes_back_each_launch_till_it_s_sent_or_cleared`, falsified); edits to one aren't kept, and zgx's own new drafts still last the run only (the other interface's file is left as it was). Was: apps/zgx/ui/screens/chat/shared.luau:4 "kept for the run, not saved across launches"; searched `composer-drafts`, `draft_store`: empty | core? | A |
| Unsent model and effort pick kept with the draft | crates/ui/src/draft_store.rs:33 | PARTIAL | apps/zgx/ui/screens/chat/shared.luau:31 M.picks per session, in memory | core? | A |
| Draft sessions for not-yet-created chats | crates/ui/src/draft_store.rs:53 | PARTIAL | composer new-chat key "" holds one new chat draft; Drafts section is sidebar region | core? | A |
| Prune drafts for deleted chats | crates/ui/src/draft_store.rs:277 | MISSING | apps/zgx/ui/screens/chat/shared.luau `kept` table has no prune (searched `prune`); memory only, so it ends with the run. Matters once drafts persist | core? | A |

### Footer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Stats chip: speedometer, `N turns M steps` | crates/ui/src/session_stats.rs:83 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Chip`, stats by chat.stats via stats_view through chat.rs `stats_value`; same mock turn "1 turn 0 steps" both; u16-pair-widths-dark | - | A |
| Stats chip tail `· N tok/s` | crates/proto/src/stats_view.rs:73 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Its rate now reads as the last turn's in the ring's card (`Last turn`, Footer table). Was: U16: ds/session_stats.luau `Chip`, stats by chat.stats via stats_view through chat.rs `stats_value`; "· 13 tok/s" both | - | A |
| Stats chip cache: clock, `3m`, `30s`, `cold`, warning low | crates/ui/src/session_stats.rs:128 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. The cache's time left is the ring card's `Cache` row (Footer table). Was: U16: `next_change` schedules one ui.after, 0 frames idle; words held to stats_view.rs test values; Luau "session stats"; "59m" both; 1m, 59s, 39s, warning 9s, cold on Dev, u16-pair-ttl. Under a minute both step by ten, but any gpui repaint also reads the live second (56s, 30s, 4s at the same moments): named difference | - | A |
| Popover "Session cost" heading | crates/ui/src/session_stats.rs:223 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover cost hero, exact, ≈ estimated, ≥ partial, "No known price" | crates/proto/src/stats_view.rs:130 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover total `N tokens` | crates/ui/src/session_stats.rs:173 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover split bar | crates/ui/src/session_stats.rs:175 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover legend Input | crates/proto/src/stats_view.rs:158 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover legend Cache read | crates/proto/src/stats_view.rs:160 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover legend Cache write | crates/proto/src/stats_view.rs:161 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover legend Output | crates/proto/src/stats_view.rs:163 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. The last turn's output is the ring card's `Output` row. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Popover note "Excludes N turns...", "Estimated from public API prices" | crates/proto/src/stats_view.rs:149 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: words from stats_view through `stats_value`; Rust `stats_value_says_what_stats_view_says`, Luau "session stats". Mock has no unpriced turn, so not seen on Dev | - | A |
| Popover "Session statistics" heading | crates/ui/src/session_stats.rs:272 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Row LLM time | crates/proto/src/stats_view.rs:107 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Row Tool time | crates/proto/src/stats_view.rs:108 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Row Avg time to first token (TTFT) | crates/proto/src/stats_view.rs:110 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Row Tokens per second (TPS) | crates/proto/src/stats_view.rs:114 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. The last turn's average is the ring card's `Last turn` row. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Row Cache TTL, ticking every second | crates/proto/src/stats_view.rs:122 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. The countdown is the ring card's `Cache` row, ticking 1 s only while the card shows. Was: U16: 1 s tick only while the card itself shows (`on_visible`); 10-11 frames in 10 s card open, 0 after it closes, by key with the pointer still on the chip; falsified by turning the gate off | - | A |
| Row Cache hit rate | crates/proto/src/stats_view.rs:125 | MISSING | U27d: the chip is gone by decision (DECISIONS 2026-11-08: "the session stats chip goes, folded into the context ring's card"; already off the footer since the v0.2.138 composer merge, its `Chip` and card deleted from ds/session_stats.luau); not a gap. Was: U16: ds/session_stats.luau `Card`; same chat u16d row by row in u16-report; u16-pair-card-dark/light, u16-pair-card-noart-dark/light; popcap fill 12 both dark, 254 vs 254-255 light | - | A |
| Context ring | crates/ui/src/context_usage.rs:253 | HAVE | apps/zgx/ui/ds/composer.luau:686 ring canvas; apps/zgx/ui/screens/chat/composer.luau:955 `tokens = s.context_tokens` | - | A |
| Ring percent label `42%` beside it | crates/ui/src/context_usage.rs:198 | HAVE | U16: ds/composer.luau:646 #composer-context-percent; 21% both on the same turn; Luau "says how full" | - | A |
| Ring colour steps amber 75, red 90 | crates/ui/src/context_usage.rs:193 | HAVE | U16: ds/context_usage.luau `f >= 0.9`, `f >= 0.75`; 80% amber, 95% red in both themes on Dev 64, u16-pair-ink. gpui draws accent with a dot in that shot because its mock has a compact plan (U20) | - | A |
| Ring hidden until a window is reported | crates/ui/src/context_usage.rs:335 | HAVE | apps/zgx/ui/ds/composer.luau:2159 `u.window ~= nil and u.window > 0` | - | A |
| Ring opens card on click | crates/ui/src/context_usage.rs:161 | HAVE | U16: ds/composer.luau `ring` ui.popover, click-sticky, hover door removed (gpui has click only); Luau "opens on a click and stays"; u16-pair-ring-dark/light. Hardware click for Reina to confirm | - | A |
| Card "Context window" head, percent, bar, lines | crates/ui/src/context_usage.rs:373 | HAVE | U16: ds/context_usage.luau `Body`, heading and two lines; percent head and bar removed as gpui's card has none; "212,000 / 1,000,000 tokens" and "788,000 tokens remaining" both | - | A |
| Card `Last turn` part under a rule: `Last turn  52 tok/s`, `Output  1.2K tokens`, `Cache  3:12 left` (Refreshing while a turn runs, Expired once cold); absent before a turn has ended | none upstream (DECISIONS 2026-11-08 tok/s B, mock/after-merge.html §4 B; numbers as gpui's stats card: proto `SessionStats::tokens_per_second`, `format_tokens`, `Cache::of`) | PARTIAL (Mac proof U27d-M2) | U27d: chat.rs `turn_base`/`last_turn` (the stats the latest turn added, seen starting in this run or a chat's first turn; kept by chat across views) into `chat.stats.last`; ds/context_usage.luau `TurnPart` in `Card`, 1 s tick only while it shows and a cache is known. Rust `the_last_turn_is_what_its_turn_added_to_the_stats`, `a_frame_without_stats_clears_them`; Luau `context card: …` (2), side chat in `a side chat's composer has the chat page's context ring…`; falsified 3 ways; Linux Dev: 13 tok/s, 288 tokens, 59:04 left, 1 frame/s open, 0 closed | core? | A |
| Card "not reported", "no limit", "waiting" lines | crates/ui/src/context_usage.rs:358 | HAVE | apps/zgx/ui/ds/context_usage.luau:45 `no_limit`, :47 `waiting`, :49 `unreported` | - | A |
| Ring source: replicated chat usage | crates/ui/src/context_usage.rs:1 | HAVE | apps/zgx/src/chat.rs:1107 `frame.get("contextUsage")`, :3472 published | - | A |
| Ring window overridden by a chat's auto-compact budget | crates/ui/src/context_usage.rs:308 | HAVE | U16: chat.rs `chat_budget` through zeron_proto::model_options; Rust `a_chats_picks_set_the_rings_window`, falsified. Mock has no budget, so not on Dev | - | A |
| Card Compact context button, disabled reasons | crates/ui/src/context_usage.rs:129 | DROPPED | Mac stretch lane Z d33eed33d: CardPart removed, as option A dropped compaction in the ring (up138-report); gpui keeps it. Was: U20: ds/compaction `CardPart`, `compact_blocked` (compacting, running, the agent's words); Luau `the ring's card…` | core? | A |
| Card "Idle for X; the prompt cache has expired." | crates/ui/src/context_usage.rs:100 | HAVE | U20: from the resume offer; Luau `the ring's card…` | core? | A |
| Card compact section: Compacting, Agent, Background, Idle with rows Prompt cache, Compacts at, Copy started, Swaps in | crates/proto/src/stats_view.rs:185 | HAVE | U20: chat.rs `compact_plan` (proto CompactSection), Prompt cache row ticking 1 s while the card shows (session_stats.cache_of); Rust and Luau `the ring's card…` | core? | A |
| Ring compact dot and busy colour | crates/ui/src/context_usage.rs:213 | PARTIAL (Mac proof U20-M4) | U20: #composer-context-dot, accent with a plan, `$zeron.status.working` while compacting; Luau `the ring's card…`; colour is Mac | core? | A |
| Copy chip "Compacting a copy · m:ss", "Copy ready ..." | crates/ui/src/pickers.rs:6420 | HAVE | U20: ds/compaction `CopyChip` beside the ring (gpui: after the stats chip), 1 s clock only while running; Luau `a copy compacting in the background…`; Rust compact_plan copy | core? | A |
| Footer terminal toggle | crates/ui/src/pickers.rs:6265 | HAVE | U16: ds/composer.luau:672 `terminal_button` #composer-terminal, screens/panel `terminal_shown`; pressed on Dev 64, panel "Terminal 1" opens, Kbd shows, second press closes; u16-pair-terminal-open | - | C |
| PR badge in composer footer | crates/ui/src/pickers.rs:6443 | HAVE | U16: plugins-builtin/github places after .composer-footer-status (the hook named in the brief is inside the pill, so a new footer selector); Rust `github_s_pull_request_stands_in_the_composer_s_footer` with a fake GitHub, falsified. Dev has no gh, so Reina to confirm on a real pull request | - | C |
| Footer fold steps as width shrinks | crates/ui/src/composer.rs:14187 | HAVE | U27e: steps re-cut by decision (DECISIONS 2026-11-08 after-merge 5): 1 the model's name shortens, 2 "Plan" goes, 3 the access mode to its icon, 4 where it works to its glyph, 5 the name to its least; the effort and the ring never go. Folded from the pill's own measure, not per frame (host `a_dragged_sidebar_edge_builds_no_list` green again), and a footer narrowed at once past the place chip folds rather than freezing at 0 (the side chat's "Mock 1 Mediu"); Luau composer_place `composer footer: …` ×3, falsified. U27d: no stats chip to fold any more (widths on the Mac, U27d-M5). U16: chip keeps cache and fades its label, ring and terminal keep; no chip or PR place with no git; no PR place in a side chat; u16-z-size-*, u16-g-size-*, u16-pair-widths-dark, split in u16-z-split-dark. At 605 with a 183 wide footer the cache word clips (named in u16-report) | - | A |

### Side chats and child threads

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| New side chat, not saved until first send | crates/ui/src/shell/side_chats.rs:310 | HAVE | apps/zgx/ui/screens/chat/lanes.luau:187 new_side_chat, :197 "A side chat's first message: the chat made"; apps/zgx/ui/screens/panel/home.luau:1128 | - | B |
| Fork chat into side tab | crates/ui/src/shell/side_chats.rs:69 | HAVE | apps/zgx/ui/screens/chat/lanes.luau:271 `M.fork`; apps/zgx/ui/screens/panel/home.luau:1131 | - | B |
| Forking state, "Couldn't fork on host", Retry | crates/ui/src/shell/side_chats.rs:600 | HAVE | apps/zgx/ui/screens/chat/lanes.luau:269 "Forking…" and :281 retry_fork | - | B |
| "Start a conversation before creating a side chat." | crates/ui/src/shell/side_chats.rs:71 | HAVE | apps/zgx/ui/screens/chat/lanes.luau:273 `chat.lanes.need_conversation` toast | - | B |
| Side chat tab in the right pane | crates/ui/src/shell/side_chats.rs:491 | HAVE | apps/zgx/ui/screens/panel/init.luau:1642 `tab.kind == "side_chat"`, apps/zgx/ui/screens/chat/lane_tab.luau:347 own ds.Composer | - | B |
| Side chat list | crates/ui/src/shell/side_chats.rs:249 | HAVE | apps/zgx/ui/screens/panel/home.luau:1050 `panel-home-side`; apps/zgx/ui/screens/chat/lanes.luau:20 | - | B |
| Session lanes card from title bar | crates/ui/src/shell/side_chats.rs:249 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:45 `chat_lanes_enabled` false; card built, off by flag | template? | B |
| Side chat's own context ring | crates/ui/src/shell/side_chats.rs:491 | HAVE | apps/zgx/ui/screens/chat/lane_tab.luau:372 `usage` | - | B |
| Deleted side chat removes its tab, closes empty pane | crates/ui/src/shell/side_chats.rs:410 | UNSURE | rg `remove`, `deleted`, `gone` in apps/zgx/ui/screens/panel/init.luau found no side-chat path; delete one with its tab open to settle | template? | B |
| Delegated thread line "Subagent of parent", Open parent | crates/ui/src/shell/side_chats.rs:445 | HAVE | U21: screens/chat/lane_tab.luau `owner_line` (child's `delegated_by`); Luau `children: a delegated task's chat ...` | core? | A |
| Open a child by kind, pending 10 s while it arrives | crates/ui/src/shell/children.rs:5 | HAVE | U21: screens/chat/lanes.luau `open_child`, `pending` (10 s); Luau `children: one asked for before it's listed ...`, `... within 10 seconds ...` | core? | A |
| Child kind marks Agent, Fork, Side chat with brand | crates/ui/src/shell/children.rs:19 | PARTIAL (Mac proof U21-M4) | U21: lane_tab `TabIcon`: an agent's thread or subagent its provider's mark, a fork git-branch, a side chat its icon; no test reads an icon | template? | A |
| Open agent of a thread by label | crates/ui/src/shell/children.rs:203 | PARTIAL | U21: lanes `open_agent_of` (parent opened, the spawn by its title, 10 s); Luau `children: an agent asked for by its label alone ...`; gpui's only door is the Cmd+I tray, MISSING in zgx, so no zgx surface calls it yet | core? | A |

### Coverage notes

- `crates/ui/src/links.rs`: no surface; link builders for workspace locators and harness conversation links.
- `crates/ui/src/workspace_links.rs`: no surface here; resolves agent-authored file links for the transcript (zgx counterpart is `screens/chat/file_links.luau`, checked by the transcript region).
- `crates/ui/src/loaders.rs`: shared spinners, cited above where they matter (upload ring). `splash_overlay` at :444 is a startup surface for the frame-nav region. `zeron_mark_loader`, `gradient_spinner`, `activity_grid` are helpers of rows above.
- `crates/ui/src/composer_dock.rs`: geometry and glide only; rows "Dock glide" and "Terminal dock reserve".
- `crates/ui/src/composer/chip.rs`: paint helpers; row "Inline mention chip painting".
- `crates/ui/src/composer/slash.rs`: holds the menu's rendering and fetching; the command names themselves live in `crates/proto/src/command_catalog.rs`, so that file is what the slash rows cite.
- `crates/ui/src/composer/background.rs` is not in my file list but the task assigns its pills to this region; another region's list has it, expect overlap and take these rows as the fine grain.
- Keep awake: no indicator exists in gpui. The engine holds `caffeinate` (`crates/engine/src/keep_awake.rs`) and the only surface is a Settings > General switch (`crates/ui/src/settings/shortcuts.rs:1423`), so no row here; the switch belongs to settings. Searched zgx for `keep.?awake`, `caffeinate`: empty.
- Not fully checked: pulse on zgx's subagent count, access row tint, whether skill labels go through `skill_display_name`. Each is marked in its row. I read code only, nothing was run. Line numbers were re-checked against the tree after the first draft.
- `crates/ui/src/transcript.rs` working trailer was read at :10791 to :11010; `compaction_wait` body not walked since its zgx verdict is MISSING whatever its words are.
- zgx-only, no gpui counterpart in these files: the footer's wallpaper tray (`apps/zgx/ui/ds/composer.luau:2211`, `class = "composer-tray"`).
- Agent kind in `@`: gpui's `crates/ui/src/composer/mentions.rs` has Threads, Tasks, attachments and Files, no separate agent rows (thread rows carry the harness mark). Agent `@` belongs to task cards, tasks-supervisor region.
- Approval in the pill (zgx `ds/composer_ask.luau` Approval with Deny and Allow, `can_always = false` at `screens/chat/asks.luau:105`) has no counterpart in my gpui files; gpui approvals are for the transcript region to compare.

Other regions' surfaces found here:
- `crates/ui/src/composer.rs:8858` PR chat chips and `pr-chat-card` mini composer: pr-git region.
- `crates/ui/src/composer.rs:14571` "What should we work on?" headline and new chat subtitle: newchat-pages region.
- `crates/ui/src/composer/annotation_chip.rs` and `crates/ui/src/annotations.rs`: annotations region, excluded per brief.
- `crates/ui/src/transcript/claude_cards.rs:337` renders the Claude cards with Retry inside the transcript: transcript region (the composer side is above).
- `crates/ui/src/home.rs` `running_agents`, Working now widget tree and `crates/ui/src/shell/intros/release.rs:889`: newchat-pages region.
- `crates/ui/src/shell.rs:13283` Subagents header with running pill: right-side or sidecar region.
- `crates/ui/src/shell/pane_tools.rs:226` is where the Review chip and findings mount: frame-nav or split region should note the slot.
- `crates/ui/src/app_rail.rs` and `crates/ui/src/account_usage.rs` usage ring on the rail: frame-nav region (the footer ring here is context only).
- `crates/ui/src/limit_card.rs` buttons shared with the limit notice: transcript or settings region.
- `crates/ui/src/quick_capture.rs` reuses task completions: tasks-supervisor or native-hosts region.


## Model picker and agent profiles

### Trigger chip in the composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chip: provider icon | crates/ui/src/pickers.rs:5760, 10276 | HAVE | apps/zgx/ui/ds/model_picker.luau:507 `mark = true`, drawn at apps/zgx/ui/ds/dropdown.luau:633 from the chosen item's mark or SVG; confirmed wired through apps/zgx/ui/ds/composer.luau:1232 | - | A |
| Chip: model name, rolling as it changes | crates/ui/src/pickers.rs:5770 | HAVE | apps/zgx/ui/ds/dropdown.luau `RollText { chosen, …`; U27e: the model chip's name ends in "…" past its width (Dropdown `name_max`), as gpui's `truncate()`, the roll kept (Luau chat_actions `a model's name rolls into place…`) | - | A |
| Chip: effort as a muted second tone | crates/ui/src/pickers.rs:10327, 5783 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:508 `detail = function()` shows the level; gpui says "X-High" (crates/proto/src/agent.rs:552), zgx "Extra high" (apps/zgx/src/chat.rs:980); an effort shaped as an option (Cursor) reads nothing | core? | A |
| Chip: Fast bolt with its 700 ms sheen (`FAST_TIER_BOLD`, accent) | crates/ui/src/pickers.rs:10365; crates/ui/src/motion.rs:2236 | MISSING | Searched `fast` and `bolt` in apps/zgx/ui/ds/composer.luau: only the state passed on (lines 120, 1235); Dropdown's trigger has no slot for it | template? | A |
| Chip: width glides when the label changes (RESIZE) | crates/ui/src/pickers.rs:5640 | UNSURE | apps/zgx/ui/ds/dropdown.luau:800 trigger has no width tween; RollText may ease its own width. A run changing the model settles it | template? | A |
| Chip: suffix gives way first under row pressure (`flex_shrink(1000.0)`) | crates/ui/src/pickers.rs:5789 | PARTIAL (Mac proof U27e-M1, U27e-M2) | U27e, by decision (DECISIONS 2026-11-08 after-merge 5, against gpui's order): the effort never gives way, the name shortens with "…" (72 at the footer's first step, 32 at its last), the chip as wide as what it says; ds/model_picker `NAME_AT`, ds/dropdown `name_max`; Luau composer_place `composer footer: short of room the model's name shortens first, its effort stays whole` and `…keeps its name's start, its effort and the ring`, both falsified. Looks on the Mac | template? | A |
| Chip: hover and open wash | crates/ui/src/pickers.rs:5813 | HAVE | apps/zgx/ui/ds/dropdown.luau:630 `if open:get() then TRIGGER[tone].hover.bg`; zgx chip is 24 tall, gpui 32 | - | A |
| Chip: loading states, pixel-glyph spinner for the icon, ghost bar for the name | crates/ui/src/pickers.rs:5746, 5765 | MISSING | Searched `skeleton`, `looking`, `Loading models` in apps/zgx/ui/ds/model_picker.luau, apps/zgx/ui/ds/dropdown.luau, apps/zgx/ui/screens/chat/composer.luau: none; the icon falls back to `chosen_mark() or "claude"` (apps/zgx/ui/ds/dropdown.luau:641) | template? | A |
| Chip: "No agents available" with the terminal icon | crates/ui/src/pickers.rs:10251, 10281 | MISSING | Searched `No agents` in apps/zgx/ui/ds and screens/chat: none | template? | A |
| Chip: instance name, "{instance} · {label}" | crates/ui/src/pickers.rs:10248 | MISSING | Searched `instance` in apps/zgx/ui/ds, screens/chat: none; apps/zgx/src/chat.rs:1919 only strips `instanceId` | core? | O |
| Chip placed at the trailing edge, panel aligned to it, above or below | crates/ui/src/pickers.rs:10104, 10381 | HAVE | apps/zgx/ui/ds/composer.luau:1239 `placement = { side = at, align = "end", offset = 6 }`, side from `menus_below` (line 1227) | - | A |

### Profile half of the split chip, active profile indicator

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Split chip: profile half with brand icon and bold name (held to `PROFILE_NAME_MAX`) | crates/ui/src/pickers.rs:5886 | PARTIAL (Mac proof U19-M1) | ds/composer.luau `profile_half`: AgentMark 16 + semibold name held to `profile_look.NAME_MAX` 96; apps/zgx/ui/tests/profiles.test.luau "a profiled chat's chip is two"; the icon is the chat's own agent (gpui's chip harness icon, pickers.rs:10277), proven by profiles.test.luau "the profile half wears the mark of the agent the chat runs on" (U19 after review) | core? | A |
| Split chip: 1x12 hairline between the halves | crates/ui/src/pickers.rs:5917 | PARTIAL (Mac proof U19-M1) | ds/composer.luau `profile_half`: `ui.div { w = 1, h = 12, bg = "$border" }` (gpui hairline 0.18) | core? | A |
| Active profile indicator: drift dot, 6 pt in `theme.warning` beside the name | crates/ui/src/pickers.rs:5903 | PARTIAL (Mac proof U19-M2) | ds/composer.luau `#picker-model-profile-drift` 6x6 `$warning`, from the host's `session.profile.edited` (src/agent_profiles.rs `applied`); apps/zgx/ui/tests/profiles.test.luau "the drift dot shows…", falsified | core? | A |
| Per-half hover: each half washes alone and is its own click target | crates/ui/src/pickers.rs:5871 | PARTIAL (Mac proof U19-M1) | Two click targets proven (apps/zgx/ui/tests/profiles.test.luau first test: the profile half opens the card, the model half the picker); each half's `$hover` wash is visual | core? | A |
| Profile half click opens the profiles-only card, tabs hidden, search "Search profiles…" | crates/ui/src/pickers.rs:2903, 2916, 7626 | HAVE | ds/profile_picker.luau (its own card, no tabs), search "Search profiles…"; apps/zgx/ui/tests/profiles.test.luau first test | core? | A |
| Chip cap grows with a profile (248 to 320) | crates/ui/src/pickers.rs:9598 | PARTIAL (Mac proof U19-M3) | ds/composer.luau `PROFILE_SHARE = MODEL_SHARE * 320 / 248` (zgx caps by share of the pill); composer box unmoved proven in apps/zgx/ui/tests/profiles.test.luau "applying a profile on a chat with none" | core? | A |
| Screen-reader name "{name} · Change profile" | crates/ui/src/pickers.rs:5890 | HAVE | ds/composer.luau `ds.profiles.change`; apps/zgx/ui/tests/profiles.test.luau finds `role:button "Planner · Change profile"` | core? | A |

### Opening, closing, motion

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Opening shortcut Cmd+/ ("Open model picker", default `mod-/`, rebindable) | crates/ui/src/settings.rs:2290; crates/ui/src/shell.rs:20447 | HAVE | apps/zgx/ui/screens/shell/keys.luau:37 `key = "cmd+/"`, runs shared.open_model_picker (apps/zgx/ui/screens/shell/init.luau:231) | - | A |
| `/model` slash command opens it | crates/ui/src/shell.rs:19968; crates/ui/src/shell/task_actions.rs:1187 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:76 `if name == "model"`, then open_model_picker | - | A |
| Click on the chip toggles; a press that found it open closes it | crates/ui/src/pickers.rs:2753 | HAVE | apps/zgx/ui/ds/dropdown.luau:792 `local function toggle()`, used at line 816 | - | A |
| Click outside dismisses, except with the switch dialog up or inside a nested list | crates/ui/src/pickers.rs:6624 | PARTIAL | apps/zgx/ui/ds/composer.luau:429 "zgx closes any popover on a press outside it"; no switch dialog to guard | - | A |
| Focus returns to the composer on close (`ReturnComposerFocus`) | crates/ui/src/pickers.rs:2673 | UNSURE | apps/zgx/ui/ds/dropdown.luau:868 Tab focuses the trigger; Escape and a click depend on `ui.popover`. A run settles it | template? | A |
| Open and close animation: 140 ms in, 100 ms out, 4 pt travel, frosted | crates/ui/src/motion.rs:572, 577; crates/ui/src/popover.rs:507 | UNSURE | Searched `anim`, `fade`, `duration`, `enter` on `popover` lines in apps/zgx/src: none; Menu.panel (apps/zgx/ui/ds/menu.luau:324) sets glass only. `ui.popover` lives in the zgx runtime; a run or its motion code settles it | template? | A |
| Page swap: card height resizes on RESIZE (200 ms) while the new page fades in | crates/ui/src/pickers/compact.rs:841, 873 | PARTIAL | Fold and open-out resize the list view (apps/zgx/ui/ds/dropdown.luau:526, `view_h`) but "at once" (line 114, 1093 `opacity` flips); no crossfade | template? | A |
| Picks do not close it: the panel stays open and returns to the options | crates/ui/src/pickers.rs:3678; crates/ui/src/pickers.rs:4562 | HAVE | apps/zgx/ui/ds/model_picker.luau:563 `keep_open = true`, line 564 folds on pick | - | A |

### Keyboard navigation

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Up and Down walk the model rows | crates/ui/src/pickers.rs:5506 | HAVE | apps/zgx/ui/ds/dropdown.luau:854 `if e.key == "ArrowDown"` | - | A |
| Enter picks the highlighted row | crates/ui/src/pickers.rs:5542 | HAVE | apps/zgx/ui/ds/dropdown.luau:860 `elseif e.key == "Enter"` | - | A |
| One moving highlight: hover moves the keyboard cursor | crates/ui/src/pickers.rs:7705 | HAVE | apps/zgx/ui/ds/dropdown.luau:382 "the highlight follows the keys too"; line 1010 `if hi:get() == item.value` | - | A |
| Panel: Up or Down opens the list on the model beside the selected one | crates/ui/src/pickers/compact.rs:894 | PARTIAL | apps/zgx/ui/ds/dropdown.luau:844 opens out, the highlight stays on the chosen row, one step short of gpui | template? | A |
| Panel: Enter or Space opens the list | crates/ui/src/pickers/compact.rs:905 | PARTIAL | apps/zgx/ui/ds/dropdown.luau:860 Enter runs `choose`; Space is not handled in `keys` (line 842) | template? | A |
| Panel: Tab and Shift+Tab cycle providers at their last-used model | crates/ui/src/pickers/compact.rs:906, 934 | MISSING | apps/zgx/ui/ds/dropdown.luau:868 Tab closes the panel instead | template? | A |
| Panel: F toggles Fast | crates/ui/src/pickers/compact.rs:888 | MISSING | `keys` (apps/zgx/ui/ds/dropdown.luau:842) handles arrows, Enter, Escape, Tab only | template? | A |
| Panel: Left, Right, Home, End set the effort without focusing the slider | crates/ui/src/pickers/compact.rs:914 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:389 `on_key` works only once the groove has focus | template? | A |
| Escape steps back: list to panel, panel closes | crates/ui/src/pickers.rs:5441; crates/ui/src/pickers/compact.rs:887 | HAVE | apps/zgx/ui/ds/model_picker.luau:568 `on_escape` folds when opened out, else lets it close | - | A |
| Full picker: Up and Down continue past the rows into the tray's settings | crates/ui/src/pickers.rs:5512 | MISSING | apps/zgx/ui/ds/dropdown.luau:419 the keys stop at items and actions; foot rows are not in that list | template? | A |
| Full picker: Left and Right step effort or context in place, Right opens a row's choices | crates/ui/src/pickers.rs:5447 | MISSING | Same `keys`; no left or right handling | template? | A |
| Nested choices: Up, Down, Enter, Escape or Left closes | crates/ui/src/pickers.rs:5408 | PARTIAL | Each option row is a Dropdown with its own keys (apps/zgx/ui/ds/model_picker.luau:374); Left does not close it | template? | A |
| Cmd+1..9 pick the Nth row, forwarded past the shell's session jumps | crates/ui/src/pickers.rs:5481, 2714; crates/ui/src/shell.rs:20433 | MISSING | Searched `cmd`, digits in apps/zgx/ui/ds/dropdown.luau `keys` and apps/zgx/ui/ds/model_picker.luau: none | template? | A |
| Cmd+Shift+F stars the highlighted model (compact list) | crates/ui/src/pickers.rs:5394 | MISSING | Same search; no such key | template? | A |
| Haptic tick at each effort stop | crates/ui/src/pickers/compact.rs:815 | HAVE | apps/zgx/ui/ds/effort_slider.luau:194 `pcall(ui.invoke, "haptic.step")` | - | A |

### Tabs, search, model rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Provider tab strip across the top, 32 pt brand tabs, 2 pt accent bar on the viewed one (full picker) | crates/ui/src/pickers.rs:7241, 7352, 9602 | HAVE | U18: ds/model_picker.luau `tab_of`, accent bar under the viewed tab; Luau `a new model wears NEW…` presses the Codex, Pi and Fx tabs | - | A |
| Tab tooltip naming the provider | crates/ui/src/pickers.rs:7381 | PARTIAL (Mac proof U18-M3) | U18: wired, `tab_of` sets `tooltip = label`; a tooltip shows only under a real pointer | template? | A |
| Strip scrolls, edges fade, viewed tab revealed on open | crates/ui/src/pickers.rs:7424 | PARTIAL (Mac proof U18-M3) | U18: `reveal_strip` scrolls the viewed tab into the strip on open; fade and scroll are visual | template? | A |
| Tab click on a new chat switches the draft's agent; on a chat only browses | crates/ui/src/pickers.rs:3570 | HAVE | U18: a tab press and Tab both go through `go_to_agent`: on a new chat the agent's last model, on a chat it browses. Luau `Tab on a new chat's panel moves to the next agent's last model; on a chat it only browses` | template? | O |
| Favorites tab "Starred", across providers | crates/ui/src/pickers.rs:7255, 9685 | HAVE | U18: `starred_tab`; stars are `ui.persist("model_favorites")`, not carried from gpui's `composer-defaults` | - | A |
| Opens on Starred on a new chat when stars exist (full picker) | crates/ui/src/pickers.rs:2924 | HAVE | U18: `on_open` takes the Starred tab on a new chat with stars in the full layout. Luau `a new chat's full list opens on its stars with ⌘ hints…` | template? | A |
| Empty Starred: "No starred models yet" plus a hint to hit a row's star | crates/ui/src/pickers.rs:7520 | HAVE | U18: `empty` returns `no_starred` and its hint | - | A |
| Starred rows keep a provider subline with mark and name (Favorites, full picker) | crates/ui/src/pickers.rs:7771 | PARTIAL | Each row wears its agent's mark; no provider name line under a starred row (U18 left: full layout only, rare) | template? | A |
| Profile tab in the strip (`LUCIDE_USER_ROUND`) | crates/ui/src/pickers.rs:7298 | PARTIAL | ds/model_picker.luau `#model-tab-profiles` (user-rounded) after Starred in the full layout; it opens the profiles card in the picker's place (two cards on one anchor), where gpui switches the rail inside one card; apps/zgx/ui/tests/profiles.test.luau | core? | A |
| Profile tab's applied dot: 5 pt accent, warning when drifted | crates/ui/src/pickers.rs:7300, 7337 | PARTIAL (Mac proof U19-M4) | ds/model_picker.luau `profile_dot`: 5x5 `$accent`, `$warning` drifted; no test reads it | core? | A |
| Provider instance tabs: mark, expands to its label when viewed, accent dot | crates/ui/src/pickers.rs:1960, 7400, 7412 | MISSING | U18 left, reason in u18-report.md "Rows left": needs `ListProviderInstances`, per-instance `ListModels` and `instanceId` through the catalog, `merged_config`, the send and the picker's tab keys; no engine here answers it | core? | O |
| Compact list header: back button, tooltip "Back · Esc" | crates/ui/src/pickers/compact.rs:628 | HAVE | U18: `back_head`, tooltip "Back · Esc"; Escape steps back (Luau `Escape steps back from the list, and closes the panel`); the tooltip itself is Mac proof U18-M3 | template? | A |
| Compact provider strip: icons that jump the one list to a group, tooltip name, "Jump to {name}", lit by scroll position | crates/ui/src/pickers/compact.rs:493, 522, 583 | HAVE | U18: icons jump the one list to their group, "Jump to {name}" (Luau `a catalog with no agents…` and `Fusion is picked like any model…` press "Jump to Codex", "Jump to Devin"); lit by scroll position is visual, Mac proof U18-M3 | template? | A |
| Compact strip: viewed tab scrolled into sight as the list scrolls; instance accent dot | crates/ui/src/pickers/compact.rs:516, 595 | PARTIAL (Mac proof U18-M3) | U18: list-driven group light wired (`reveal_strip`); instance accent dot left with instances | template? | A |
| One list of every provider, starred first (`ModelRail::All`) | crates/ui/src/pickers.rs:9685; crates/ui/src/pickers/compact.rs:392 | HAVE | U18: compact list is `ALL`, stars first (Luau `the list: stars float to the top…`) | template? | A |
| Search field with icon, autofocused, scoped placeholder "Search models…" | crates/ui/src/pickers.rs:7458, 2866 | HAVE | U18: "Search models…" in compact, "Search {agent} models…" in full | - | A |
| Search ranks label prefix, then substring, then description; stars break ties | crates/ui/src/pickers.rs:9657, 9674 | HAVE | U18: `rank`: prefix, then within the name, then the description, stars and catalog order breaking ties. Luau `a search ranks a prefix, then within the name, then the description` | core? | A |
| Search empty: "No models found" | crates/ui/src/pickers.rs:7518 | HAVE | U18: `not_found` with where it looked | - | A |
| Model row: icon and name | crates/ui/src/pickers/compact.rs:240, 249 | HAVE | apps/zgx/ui/ds/model_picker.luau items with `mark`, `svg`, `label`; drawn by ds/dropdown.luau | - | A |
| Row blurb: tooltip "{label} · {harness}" plus description, 500 ms delay (compact); gpui rows show no inline blurb otherwise | crates/ui/src/pickers/compact.rs:184, 211 | PARTIAL (Mac proof U18-M3) | U18: host passes `description` (Rust `the_picker_has_a_tab_per_agent_and_hears_what_is_new`); each row's `tip` is "{label} · {agent}" and the description; a tooltip under a real pointer is Mac proof | core? | A |
| Row attribution: description inline only when names collide or the row failed | crates/ui/src/pickers/compact.rs:176; crates/ui/src/pickers.rs:7671, 965 | HAVE | U18: `row_note` shows the description only when two rows share a name. Luau `…same-named rows say which`; a failed row's attribution needs instances (left) | core? | A |
| Shortcut hints on rows: `⌘{key}` chip, first nine rows, full picker only (owner's 1..6 is a six-row list; code is `if ix < 9`) | crates/ui/src/pickers.rs:7812 | HAVE | U18: `⌘{n}` on the first nine rows, full layout only. Luau `…opens on its stars with ⌘ hints…` (none in compact); ⌘1-9 pick (Luau `the list: … ⌘N picks`) | template? | A |
| Star toggle on a row: quiet until hover, fills when starred | crates/ui/src/pickers/compact.rs:268, 286; crates/ui/src/pickers.rs:7901 | HAVE | U18: `star`, quiet until hover, filled when starred; ⌘⇧F stars the highlighted row (Luau) | - | A |
| Star tooltip: "Add {label} to favorites", "Remove {label} from favorites", plus "⌘⇧F on the highlighted model" | crates/ui/src/pickers/compact.rs:193, 204 | PARTIAL (Mac proof U18-M3) | U18: `Tooltip` with "Add {label} to favorites" / "Remove…" and the ⌘⇧F line; shows only under a real pointer | template? | A |
| Star tint: accent (compact), warning (full) | crates/ui/src/pickers/compact.rs:302; crates/ui/src/pickers.rs:7935 | PARTIAL (Mac proof U18-M4) | U18: accent in compact, warning in full (`-- Starred, the accent (the warning's, in the full list)`); colour is Mac proof | template? | A |
| Starred rows float to the top of a provider's list | crates/ui/src/pickers.rs:9711 | HAVE | U18: `rank` sorts stars first. Luau `the list: stars float to the top…` | template? | A |
| Selected row: selected wash and ring | crates/ui/src/pickers.rs:7698 | HAVE | apps/zgx/ui/ds/dropdown.luau `$zeron.menu.selected` | - | A |
| Group or disabled rows: gpui has no header rows; groups are the compact strip's runs (`compact_groups`), and the non-pickable kinds are the next two rows | crates/ui/src/pickers/compact.rs:472 | HAVE | U18: the compact list's groups are the strip's runs, as gpui's `compact_groups`; an `inert` item takes no pick | template? | A |
| Selected-only row, description "Selected in this chat; absent from the current model list", does nothing on click | crates/ui/src/pickers.rs:4443, 4466, 4543 | HAVE | U18: an inert row for a model the catalog no longer lists. Luau `a model the catalog no longer lists says so, and picking it does nothing` | template? | A |
| Failed instance row: instance name with the error, a click retries | crates/ui/src/pickers.rs:4360, 4546 | MISSING | U18 left with provider instances | core? | O |
| "NEW" badge on a newly listed model (full picker) | crates/ui/src/pickers.rs:43, 7735 | HAVE | U18: host sets `new` from `newIds`; badge on full-layout rows. Rust `the_picker_has_a_tab_per_agent_and_hears_what_is_new`, Luau `a new model wears NEW…` | core? | A |
| Notice "New model available", "New models available" | crates/ui/src/pickers.rs:3032, 3054 | PARTIAL (Mac proof U18-M5) | U18: host keeps the engine's `announceIds` (`Chats::announce`, published as `catalog.announced`); screens/chat/model_switch.luau posts gpui's words by `ui.notify` while desktop notifications are on, once per window. Rust test above, Luau `a model new to the engine is told once…`, Linux Dev: `chat_models_announced` read "Codex · GPT-6 Sol" from the mock seed. The banner itself is the Mac's | core? | A |
| Loading skeleton rows, catalog and per tab | crates/ui/src/pickers.rs:7163, 7536 | HAVE | U18: host `catalog.tabs` says `loading` per agent; the tab holds skeleton rows. Luau `…a listing agent holds its rows…` | template? | A |
| Retry row on a catalog or refresh error, "Retry" | crates/ui/src/pickers.rs:6655, 7172, 7528, 7546 | HAVE | U18: a tab whose listing failed says why with Retry (`store.load_catalog`). Rust tabs test, Luau `…a failed one says why and retries` | core? | A |
| No-agents state: "No agents available", "Enable an installed agent in Settings → Providers, or install an agent CLI." | crates/ui/src/pickers.rs:7204 | HAVE | U18: panel title "No agents available", the list's hint naming Settings → Providers (Luau `a catalog with no agents shows the picker without failing`) | template? | A |
| Virtualized rows for very long catalogs (opencode) | crates/ui/src/pickers.rs:7492 | PARTIAL (Mac proof U18-M6) | U18: all rows are built: 205 rows, the list's first frame 70.7 ms (script 56.7 ms) on Linux Xvfb debug; Mac release number to take | core? | A |
| Hover config card for a model with a `lead` option (Devin Fusion): title, setting rows, switches, 252 wide | crates/ui/src/pickers.rs:1052, 7816, 7982 | PARTIAL | U18 left: the compact layout (default) puts Fusion's Lead first in its panel, as gpui's compact path; the full layout's hover card beside the row is not built (usage C) | template? | C |
| Card relabels Reasoning as "Effort", a two-choice option as a switch | crates/ui/src/pickers.rs:1068, 1078, 7988 | MISSING | U18 left with the hover card | template? | C |

### Compact versus full, panel header, Fast

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Compact and full toggle: "Switch to full picker", "Switch to compact picker", kept as a setting (default compact) | crates/ui/src/pickers/compact.rs:319, 351; crates/ui/src/settings.rs:2086 | MISSING | Searched `compact_model_picker`, `full picker` in apps/zgx: none; zgx has one form | template? | A |
| Full picker as a layout: 304 wide, tabs, search, list, pinned tray | crates/ui/src/pickers.rs:7623, 10309 | PARTIAL | Opened out, apps/zgx/ui/ds/model_picker.luau:580 `width = 300` matches its tabs, search, list and foot; it is a state, not a choice | template? | A |
| Compact panel: 256 wide, opens on the chosen model and its settings, list on demand | crates/ui/src/pickers/compact.rs:4, 1103 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:172 `expanded` opens folded the same way; 300 wide, one row of the list rather than a title | template? | A |
| Panel title: effort level, 14 pt bold and rolling, over the model name with a chevron leaning 3 pt on hover | crates/ui/src/pickers/compact.rs:1138, 1161, 1196 | PARTIAL | Folded row shows name and a chevron (apps/zgx/ui/ds/dropdown.luau:1070); level sits in the slider's header instead; no lean | template? | A |
| Panel title without a ladder: the name alone, 36 tall | crates/ui/src/pickers/compact.rs:35, 1182 | HAVE | apps/zgx/ui/ds/model_picker.luau:474 slider hidden with no levels, row remains | - | A |
| Panel title states: "Loading models…", "No agents available", "Select model" | crates/ui/src/pickers/compact.rs:685 | MISSING | Searched those strings in apps/zgx/ui: none | template? | A |
| Speed or Fast control beside the title, bare bolt, fills on | crates/ui/src/pickers/compact.rs:1222, 1262 | HAVE | apps/zgx/ui/ds/model_picker.luau:325 `bolt`, crossfade at line 350 `opacity = ui.tween(on` | - | A |
| Fast tooltip: "Fast mode on · Turn off", "Fast mode off · Turn on" | crates/ui/src/pickers/compact.rs:1236 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:333 `tooltip` "Fast mode" only | template? | A |
| Fast on a model without a ladder | crates/ui/src/pickers/compact.rs:1210; crates/ui/src/pickers.rs:8065 | HAVE | apps/zgx/ui/ds/model_picker.luau:416 `fast_row`, a switch row | - | A |
| Fast alive on the fill: sheen, streaks, breathing glow, halo under the thumb | crates/ui/src/pickers/compact.rs:961, 1397, 1495 | MISSING | apps/zgx/ui/ds/effort_slider.luau takes no fast prop (searched `fast`, `shimmer`: only the field's speed comments) | template? | A |
| Full picker's effort card: bolt, level name centred in accent, reset | crates/ui/src/pickers.rs:8680, 8746 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:545 title and level at the left, accessory at the right | template? | A |
| Reset effort and speed to defaults, dimmed at default | crates/ui/src/pickers.rs:8731, 4036 | MISSING | Searched `reset`, `RESTART` in apps/zgx/ui/ds/effort_slider.luau, apps/zgx/ui/ds/model_picker.luau: none | template? | A |
| Glass or stepped look: "Effort slider", "Slider style in the model picker.", Glass and Stepped | crates/ui/src/settings/shortcuts.rs:1311; crates/ui/src/pickers.rs:8764, 9403 | MISSING | Searched `Stepped`, `Glass`, `effort_slider` in zgx settings: one look, the ASCII field. Rail 28 pt with 44x32 pill (compact.rs:22) against a 24 pt groove (apps/zgx/ui/ds/effort_slider.luau:45) | template? | A |
| Tray or panel options scroll past six rows, scrollbar | crates/ui/src/pickers/compact.rs:61, 1346 | MISSING | apps/zgx/ui/ds/model_picker.luau:606 foot is a plain column | template? | A |

### Reasoning slider

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Effort slider with a stop per level | crates/ui/src/pickers/compact.rs:944, 1025 | HAVE | apps/zgx/ui/ds/model_picker.luau:483 `EffortSlider {`, levels from the catalog (apps/zgx/src/chat.rs:863); drawn as an ASCII field, gpui as accent glass | - | A |
| Slider dots: 4 pt dot at every stop including the ends, filled follow the front | crates/ui/src/pickers/compact.rs:1566 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:329 `A notch at each level between the ends`, 2x6, none at the ends | template? | A |
| Effort label, rolling | crates/ui/src/pickers/compact.rs:1167 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:563 `RollText` under a mono "REASONING" title gpui does not have; labels differ ("X-High" against "Extra high") | core? | A |
| Continuous drag, thumb under the pointer, retitles live | crates/ui/src/pickers/compact.rs:760, 998 | HAVE | apps/zgx/ui/ds/effort_slider.luau:258 `follow`; zgx commits on release (line 268), gpui at each stop | - | A |
| Thumb glide after a key or a model change | crates/ui/src/pickers/compact.rs:996; crates/ui/src/motion.rs:603 | HAVE | apps/zgx/ui/ds/effort_slider.luau:236 `anime.animate(pos, { value = x, duration = 140` | - | A |
| Press feedback: thumb lifts on a softer shadow, stepped disc swells | crates/ui/src/pickers/compact.rs:1420; crates/ui/src/pickers.rs:9452 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:213 `grow` sizes the thumb on hover and press; no lift | template? | A |
| Effort option shaped as a slider (Cursor's `effort`, `reasoning`) | crates/ui/src/pickers/compact.rs:70, 697 | PARTIAL | Such an option reaches zgx as a plain `option_row` (apps/zgx/src/chat.rs:872) | core? | A |
| Default level: High, else Medium, else first | crates/ui/src/pickers.rs:358 | HAVE | apps/zgx/src/chat.rs:867 `["high", "medium"]`; falls to the last level, gpui to the first | - | A |
| Effort follows the model: clamp, remembered per model | crates/ui/src/pickers.rs:387, 3718 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:195 keeps it or takes the model's start; no per-model memory in the picker | core? | A |

### Context row

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| A model's options as rows: name, value, chevron, nested list with "Default" and a check | crates/ui/src/pickers.rs:8361, 8585; crates/proto/src/model_catalog.rs:48, 69 | HAVE | apps/zgx/ui/ds/model_picker.luau:362 `option_row`, tag at line 372. On a Claude model these are the only context controls: "Context Window 1M" and "Auto-compact Auto" as two lists | - | A |
| Option row opens on hover with intent and a safe path to the list | crates/ui/src/pickers.rs:8218, 8622 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:395 `on_click = menu.toggle`, click only | template? | A |
| Context card: the two options merged, heading "Context" | crates/ui/src/pickers.rs:8780, 8902 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20 | template? | A |
| "Long context" toggle: pill switch, accent when on, flips between 200K and 1M | crates/ui/src/pickers.rs:8827, 4156 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20 | template? | A |
| Context row's 200K chip: zone button left of the track, warning fill when chosen | crates/ui/src/pickers.rs:8931, 9337 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20; tint Mac U18-M1 | template? | A |
| Slider 300K to 1M: track with stops 300K, 400K, 600K, 800K, then Auto labelled 1M | crates/ui/src/pickers.rs:8949, 1193; crates/proto/src/model_catalog.rs:84; crates/proto/src/model_options.rs:94 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20 | template? | A |
| Stop labels under the track, current bold, each clickable | crates/ui/src/pickers.rs:9026 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20 (clicks "600K") | template? | A |
| Track dimmed to 50% on 200K | crates/ui/src/pickers.rs:8960, 9062 | PARTIAL (Mac proof U18-M1) | opacity 0.5 tween in `context_card`; the look is Mac | template? | A |
| Thumb glide between stops | crates/ui/src/pickers.rs:4110, 4150 | PARTIAL (Mac proof U18-M2) | ds/effort_slider glide; feel is Mac | template? | A |
| Readout "1M window · compacts at ~567K" (owner's comma is a middle dot; 600K less 33K headroom) | crates/ui/src/pickers.rs:9066, 9079; crates/proto/src/model_options.rs:7, 28 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20: "compacts at ~567K", HEADROOM 33000 | core? | A |
| Readout's window name in warning tint on 200K | crates/ui/src/pickers.rs:9078 | PARTIAL (Mac proof U18-M1) | U18: warning ink on 200K in `context_card`; colour is Mac | template? | A |
| Yellow warning "Switching to 200K compacts this chat (~202K in use)" | crates/ui/src/pickers.rs:9089; crates/proto/src/model_options.rs:86 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20 | core? | A |
| Warning, selected form "~{in_use} in use; the next message compacts it" | crates/proto/src/model_options.rs:83 | HAVE | U18 built it (ds/model_picker.luau `context_card`), Luau `the context card: long context and its stops write one pick, the readout following` (tests/model_picker_keys); verdict set by U20 | core? | A |
| Warning line under a choice in the nested list | crates/ui/src/pickers.rs:8576 | MISSING | apps/zgx/src/chat.rs:889 a choice carries `id` and `label` only | core? | A |
| Card keys: Left and Right walk the stops, Enter flips long context | crates/ui/src/pickers.rs:5461, 4168, 4521 | MISSING | U20 checked: the card's slider has `keys = false` (ds/model_picker.luau); left, the picker is U18's file | template? | A |
| Picks stay coherent: 200K clears the compact stop's effect, one write for both | crates/ui/src/pickers.rs:4121; crates/proto/src/model_options.rs:28 | HAVE | U18 `set_context`: one options write for both; Luau test above | template? | A |

### Provider and model switch mid chat

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Dialog "Switch model?", "Your next response will be slower and use more tokens", harness-worded body | crates/ui/src/pickers.rs:3689, 10411; crates/proto/src/model_switch.rs:70 | HAVE | U18: screens/chat/model_switch.luau, gpui's words per agent. Luau `a pick on a chat with history asks first; yes lands it with its divider`; Linux Dev: Mock 1 → Fable 5 asked | template? | O |
| Dialog "Switch provider?", "{model} starts from a text copy of this chat", body on what is not carried | crates/ui/src/pickers.rs:3741; crates/proto/src/model_switch.rs:89, 27 | HAVE | U18: same module; Luau checks "Switch provider?" and "starts from a text copy of this chat" | template? | O |
| Dialog answers: "Yes, switch to {to}", "No, go back", "No, keep {model}", numbered, details under each | crates/ui/src/pickers.rs:10457; crates/proto/src/model_switch.rs:73 | HAVE | U18: numbered answers with details, "No, keep {model}" for a provider | template? | O |
| Dialog keys: 1 or Enter, 2 or Escape; hint "1 · 2 choose · ↵ confirm · esc cancel" | crates/ui/src/pickers.rs:5369, 10488 | HAVE | U18: 1 or Enter yes, 2 or Escape no, gpui's hint line; No brings the picker back (gpui's card stays under its dialog), yes gives the keys to the draft. Luau and Linux Dev | template? | O |
| Switch lands on confirm; zgx holds the pick until the next message | crates/ui/src/pickers.rs:3796 | HAVE | U18: a pick lands on the chat at once through `configure` (Luau `a model picked in a session lands on it at once`); with history only after yes | core? | O |
| Other tab only browses on an existing chat | crates/ui/src/pickers.rs:3571 | HAVE | U18: `go_to_agent` on a committed chat browses | - | O |
| Carry-over: new agent gets the chat as a text packet | crates/engine/src/provider_switch.rs:20; crates/engine/src/sessions.rs:4158 | HAVE | apps/zgx/src/chat.rs sends `setChatConfig` with `note` when the agent changes, so the engine builds the packet | - | O |
| Divider wording "Provider changed from {from} to {to}." with its hover hint | crates/proto/src/model_switch.rs:96, 34 | HAVE | U18: "Provider changed from {from} to {to}." with gpui's hint, from the dialog (`configure` note) and the send path (`provider_note`) | core? | O |
| Divider "Model changed from {from} to {to}." on a model change | crates/ui/src/pickers.rs:3801; crates/proto/src/model_switch.rs:77 | HAVE | U18: `configure` passes `note`/`note_hint`; Linux Dev transcript read "Model changed from Mock 1 to Fable 5." | core? | O |
| Transcript seam drawn "[mark] From → [mark] To" (transcript region) | crates/proto/src/model_switch.rs:34 | HAVE | apps/zgx/src/chat.rs:2558 `"system" =>`, role `switch`, with `from_mark`, `to_mark` | - | O |
| Previous-harness mark: overlapping stack of past agents on a chat | crates/ui/src/pickers.rs:9824, 9868; crates/proto/src/entities.rs:661; crates/ui/src/shell/spaces.rs:7471; crates/ui/src/composer/mentions.rs:178 | MISSING | U18 left: the stack is drawn in ds/sidebar.luau (excluded) and needs `previousHarnesses` read in apps/zgx/src/sessions.rs | core? | O |
| Profile applied across agents goes through the same dialog | crates/ui/src/pickers/profiles.rs:219 | HAVE | screens/chat/composer_profiles.luau `apply` → model_switch.use (its own key); apps/zgx/ui/tests/profiles.test.luau "another agent's profile … asks first", Linux Dev too | core? | A |
| Add provider entry point: not in the picker; the picker's empty state names Settings → Providers, the button is on that page | crates/ui/src/settings/harnesses.rs:305; crates/ui/src/pickers.rs:7228 | PARTIAL | Settings has apps/zgx/ui/screens/settings/add_agent.luau, an ACP registry flow; no `ProviderInstance` wizard (settings region) | core? | O |

### Every place the picker opens

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Composer, chat and new chat | crates/ui/src/composer.rs:7500 | HAVE | apps/zgx/ui/screens/chat/composer.luau:943 passes `effort`, `fast`, `options`; apps/zgx/ui/ds/composer.luau:1232 is the only `ModelPicker {` caller | - | A |
| Side chat and split pane composer | crates/ui/src/shell/side_chats.rs:917 | HAVE | U18: screens/chat/lane_tab.luau passes `fast`, `options`, `take`, `committed`, `context_tokens`; a pick lands on that chat with the same dialog. Luau `a side chat's own model shows in its picker…` (lanes_in_place) | template? | B |
| Task card's agent chip | crates/ui/src/tasks/card.rs:184, 1412 | MISSING | No task card in zgx: searched `TaskCard`, `Mission` routes in apps/zgx/ui/screens/shell/route.luau, apps/zgx/ui/screens/chat/init.luau: none | core? | C |
| Supervisor: holds a Pickers but never draws it, only `resolved` for its run config | crates/ui/src/supervisor.rs:1021, 1718 | MISSING | zgx `supervisor` is engine connection code; no such page | core? | C |
| Profile editor: its own choosers, not this picker (settings page and the picker's edit page) | crates/ui/src/pickers/profiles.rs:1141; crates/ui/src/settings/agent_profiles.rs:21 | HAVE | ds/profile_picker.luau edit page choosers; screens/settings/agent_profiles.luau Selects; apps/zgx/ui/tests/profiles.test.luau, apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Plan card: the code has no picker there; the plan flow sets plan mode through the permission picker | crates/ui/src/pickers.rs:2641 | HAVE | apps/zgx/ui/ds/composer.luau:365 `plan_row`, a switch in the access panel | - | A |
| Task completions: a picker never drawn, feeding the composer's slash list | crates/ui/src/composer/task_completions.rs:209 | MISSING | No Tasks in zgx; same search as the task card | core? | C |
| Title mode: Thread naming | crates/ui/src/pickers.rs:1413, 10228; crates/ui/src/settings/thread_naming.rs:29 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:142 a plain list with "Session agent"; no tabs or stars (settings region) | template? | B |
| Title mode: Predictions, Compaction classifier | crates/ui/src/settings/predictions.rs:31; crates/ui/src/settings/compaction.rs:42 | MISSING | Searched `compaction`, `classifier`, `predictions` in apps/zgx/ui/screens/settings: none (settings region) | core? | B |
| Commit-message mode: Source control, PR Git tab, label "Automatic" | crates/ui/src/pickers.rs:1421, 10228; crates/ui/src/settings/source_control.rs:84; crates/ui/src/pull_requests/git.rs:432 | MISSING | Searched `commit.?message` in apps/zgx/ui/screens/settings: none (settings and pr-git regions) | core? | C |
| Limit notice's button opens the model menu | crates/ui/src/composer/limit_notice.rs:164 | HAVE | screens/chat/composer.luau limit notice "Switch" calls `shared.open_model_picker()` (U15/U17) | template? | B |
| Reused slider: `LevelSlider` for "Thinking" in the Review chip and Code review settings | crates/ui/src/pickers/level_slider.rs:66; crates/ui/src/composer/review_chip.rs:1322; crates/ui/src/settings/code_review.rs:245 | MISSING | apps/zgx/ui/ds/effort_slider.luau has only the one caller (apps/zgx/ui/ds/model_picker.luau:483); Review absent from zgx | core? | B |

### Profiles card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Profiles card (`pickers/profiles.rs`): the list inside the picker, fits its content | crates/ui/src/pickers/profiles.rs:450; crates/ui/src/pickers.rs:6601 | PARTIAL (Mac proof U19-M5) | ds/profile_picker.luau: a Dropdown fitting its rows up to 440 (`view`); width 304 | core? | A |
| Search over name and notes, "No profiles found" | crates/ui/src/pickers/profiles.rs:32, 476 | HAVE | ds/profile_look.luau `matches`; apps/zgx/ui/tests/profiles.test.luau "search narrows by name and notes" | core? | A |
| "Profiles unavailable: {error}" | crates/ui/src/pickers/profiles.rs:473 | HAVE | apps/zgx/ui/tests/profiles.test.luau "profiles that don't list say why"; Linux Dev with `u19-wip/catalog-profiles-error.json` | core? | A |
| Row "No profile", "Keeps the model, drops instructions", dashed icon, check when none applied | crates/ui/src/pickers/profiles.rs:744; crates/proto/src/picker.rs:6 | HAVE | ds/profile_picker.luau `none` row (lucide-circle-dashed, check when none); host `chat.apply_profile` with no profile = proto `detach_profile`; apps/zgx/ui/tests/profiles.test.luau | core? | A |
| Profile row: brand badge 24 pt (`brand_badge`), name, summary line "Codex · GPT-5.6 · Supervised · X-High", "N tools off" | crates/ui/src/pickers/profiles.rs:541, 630; crates/ui/src/agent_profiles.rs:11, 28; crates/proto/src/entities.rs:2706 | PARTIAL (Mac proof U19-M5) | ds/profile_look.luau `badge`/`line` ("Claude · Opus · Auto-accept edits · Medium", "N tools off"); words proven in apps/zgx/ui/tests/profiles.test.luau; badge look on the Mac | core? | A |
| Applied row: accent wash, 3 pt left bar, check | crates/ui/src/pickers/profiles.rs:519, 641 | PARTIAL (Mac proof U19-M5) | ds/profile_picker.luau: `$zeron.popup.selected` wash (gpui accent_wash .5), 3-wide `$accent` bar at the card's edge, check | core? | A |
| Badge "Active", badge "Edited" in warning tint | crates/ui/src/pickers/profiles.rs:565; crates/proto/src/picker.rs:8 | PARTIAL (Mac proof U19-M5) | `$zeron.tone.accent.wash` / `$zeron.tone.warning.wash` (0.14 / 0.12, gpui 0.16); words in apps/zgx/ui/tests/profiles.test.luau | core? | A |
| Badge "by agent" (made by an agent through the MCP tool) | crates/ui/src/pickers/profiles.rs:582 | HAVE | apps/zgx/ui/tests/profiles.test.luau first test; apps/zgx/ui/tests/settings_agent_profiles.test.luau; seeded by an agent on the Linux Dev (`byAgent`) | core? | A |
| Drift line in warning tint: "{a} → {b}", "effort {a} → {b}", "{names} changed", "tools changed", "instructions changed" | crates/ui/src/pickers/profiles.rs:632, 155; crates/proto/src/picker.rs:143 | PARTIAL (Mac proof U19-M5) | Host `applied_value` (zeron_proto `drift`), words ds/profile_look.luau `drift_line` in both locales; apps/zgx/ui/tests/profiles.test.luau "effort High → Low", "instructions changed"; Linux Dev "Supervised → Full access" | core? | A |
| "Revert" re-applies the profile | crates/ui/src/pickers/profiles.rs:597 | HAVE | apps/zgx/ui/tests/profiles.test.luau drift test (card closes, as gpui's `animate_close`); Linux Dev | core? | A |
| "Save" writes the drift back into the profile | crates/ui/src/pickers/profiles.rs:607, 129 | HAVE | host `profiles.absorb` (zeron_proto `absorb`) → UpsertAgentProfile; apps/zgx/ui/tests/profiles.test.luau; Linux Dev | core? | A |
| "switch" tag on a profile of another agent | crates/ui/src/pickers/profiles.rs:649 | HAVE | apps/zgx/ui/tests/profiles.test.luau first test | core? | A |
| Pencil on row hover opens the edit page | crates/ui/src/pickers/profiles.rs:658 | HAVE | apps/zgx/ui/tests/profiles.test.luau edit page tests (hover, `#profile-quick-edit-<id>`) | core? | A |
| Footer row "Save current as profile", greys to "A profile can't hold an ACP agent yet" | crates/ui/src/pickers/profiles.rs:696, 734 | PARTIAL | Save current opens the page on the chat's picks (apps/zgx/ui/tests/profiles.test.luau); the ACP grey (`can_save`, harness `acp`) is wired, no test | core? | A |
| Keys: Up, Down, Enter on profile rows | crates/ui/src/pickers.rs:4508, 5515 | HAVE | apps/zgx/ui/tests/profiles.test.luau "Up, Down and Enter walk the card"; Linux Dev | core? | A |
| Applying a profile sets model, effort, access, options, instructions, disabled tools | crates/ui/src/pickers/profiles.rs:205; crates/proto/src/picker.rs:24 | HAVE | src/agent_profiles.rs `apply` (zeron_proto `apply_to`), Rust test `a_profile_lands_as_the_shipping_app_applies_it…`, falsified; new chat: composer_profiles `land` + send `profile` | core? | A |

### Saving or editing a profile from the picker

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Edit page header: back, brand badge, "New profile" or "Edit {name}" | crates/ui/src/pickers/profiles.rs:1000, 1033 | HAVE | apps/zgx/ui/tests/profiles.test.luau ("Edit Planner", "New profile", `#profile-edit-back`) | core? | A |
| Field Name, "Profile name", Enter saves | crates/ui/src/pickers/profiles.rs:336, 342, 1330 | HAVE | apps/zgx/ui/tests/profiles.test.luau "Enter in the name saves" | core? | A |
| Fields Agent and Model, each a chooser page; picking an agent clears the model | crates/ui/src/pickers/profiles.rs:1193, 1333, 930 | HAVE | Chooser pages, and another agent clearing the model: apps/zgx/ui/tests/profiles.test.luau "the edit page saves…" | core? | A |
| Fields Mode and Effort, "Keep current" first | crates/ui/src/pickers/profiles.rs:838, 845, 1343 | HAVE | apps/zgx/ui/tests/profiles.test.luau (effort Low, Keep current); Mode offers Full access alone to an agent listing none (gpui `offered_access_modes`): profiles.test.luau "the edit page offers Full access alone…" (U19 after review) | core? | A |
| Model option fields in pairs (Context Window, Auto-compact), "Keep current" | crates/ui/src/pickers/profiles.rs:1221, 1353; crates/ui/src/agent_profiles.rs:69 | PARTIAL | ds/profile_picker.luau `option_rows` in pairs with Keep current; no test picks one | core? | A |
| Field "When to use", "When to use this profile" | crates/ui/src/pickers/profiles.rs:339, 1256 | HAVE | apps/zgx/ui/tests/profiles.test.luau; Linux Dev | core? | A |
| Notes expand toggle, others fold to a summary row, count "~N / M tokens" | crates/ui/src/pickers/profiles.rs:1282, 1303, 1260; crates/ui/src/agent_profiles.rs:80, 90, 115 | HAVE | apps/zgx/ui/tests/profiles.test.luau Escape test (folded row, `~N / M tokens`) | core? | A |
| Error "Give the profile a name.", engine error in red | crates/ui/src/pickers/profiles.rs:402, 1360 | HAVE | apps/zgx/ui/tests/profiles.test.luau "the edit page saves…" (both errors' words) | core? | A |
| "Use current selection" | crates/ui/src/pickers/profiles.rs:1396 | HAVE | apps/zgx/ui/tests/profiles.test.luau "Save current as profile…" | core? | A |
| "More…" hands the draft to Settings > Agent profiles | crates/ui/src/pickers/profiles.rs:1409, 434; crates/ui/src/agent_profiles.rs:160 | HAVE | apps/zgx/ui/tests/profiles.test.luau (pending set), apps/zgx/ui/tests/settings_agent_profiles.test.luau (pending opens the editor); Linux Dev | core? | A |
| "Save", "Saving…" | crates/ui/src/pickers/profiles.rs:1412 | PARTIAL | Save proven; "Saving…" shows while the host's promise is out, untested (the fixtures settle at once) | core? | A |
| Escape steps out: choosing, then expanded, then page | crates/ui/src/pickers.rs:5378 | HAVE | apps/zgx/ui/tests/profiles.test.luau "Escape steps out of the edit page" | core? | A |

### Other pickers living in pickers.rs (composer footer, may overlap composer-pills)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Access chip and panel: heading "Permissions", modes with description and check, full access in warning | crates/ui/src/pickers.rs:6933, 7007 | HAVE | apps/zgx/ui/ds/composer.luau:347 `value = "supervised"` and the others, hints in en.json:584 | - | A |
| Access note "{name} can't ask before acting, so it always runs with {mode}."; modes per harness | crates/ui/src/pickers.rs:7011, 328 | HAVE | screens/chat/composer.luau `chat.composer.access_only` from the agent's `access_modes` (U15, Dev-proven there) | core? | A |
| Project chip, tooltip "Where the agent works", "No project" | crates/ui/src/pickers.rs:6048 | HAVE | ds/composer.luau `tooltip = locale.s("ds.composer.project.tip")` "Where the agent works" (U15) | template? | A |
| Project list: "No projects yet.", "No projects match.", "Don't work in a project", "New project" | crates/ui/src/pickers.rs:5185, 5232, 5294, 5314 | HAVE | en.json:606 `none_action`, `new`; apps/zgx/ui/ds/composer.luau:610 `on_click = on_new_project` | - | A |
| Device chip "This device", offline in warning; list "No devices match.", "You", "Out of credits" | crates/ui/src/pickers.rs:6127, 5028, 5093, 5139 | PARTIAL | apps/zgx/ui/screens/chat/where.luau:205 `you`, `offline`; searched "Out of credits" on the device list: only Cloud billing (en.json:1858) | core? | A |
| Checkout chip: "Current checkout", "Current worktree", "New worktree", "Cloud" | crates/ui/src/pickers.rs:4691, 4739, 7092 | PARTIAL | en.json:597 "Local checkout", "Worktree" with hints; other wording, no "Current worktree" | template? | A |
| Branch list: "Search refs…", "Worktrees" and "Branches" headers, "No refs found.", "Showing {shown} of {total} refs", "No project selected" | crates/ui/src/pickers.rs:6740, 6795, 6777, 6922, 6747 | PARTIAL | screens/chat/session_place.luau: "Search refs…", Worktrees and Branches headers, "No refs found.", "Showing {shown} of {total} refs" (U15/U16); "No project selected" not found | template? | A |
| Branch chip on a draft: "From {name}", "Select ref" | crates/ui/src/pickers.rs:4755 | PARTIAL | apps/zgx/ui/ds/composer.luau:2028 branch dropdown; wording differs | template? | A |
| Session footer: "Local checkout", "Worktree · {folder}", "· removed", "Detached", "No ref" | crates/ui/src/pickers.rs:6314, 6340, 6349 | HAVE | session_place.luau "Worktree · {folder}", "Detached"; ds/composer.luau "· removed" (U16) | core? | A |
| Session branch chip opens the list and switches refs (`pick_session_ref`) | crates/ui/src/pickers.rs:6378, 3392 | PARTIAL | session_place.luau opens the refs; a pick moves the chat to that worktree or the main checkout, it never switches a branch in place (gpui `pick_session_ref` does) | core? | A |
| Copy chip: "Compacting a copy · m:ss", "Copy ready · swaps when the turn ends", "Copy ready · waits for background work" | crates/ui/src/pickers.rs:74, 93, 6419 | HAVE | U20: ds/compaction `CopyChip`, as the footer row | core? | A |
| Terminal toggle button, tooltip "Terminal" | crates/ui/src/pickers.rs:128 | HAVE | ds/composer.luau `terminal_button`, `#composer-terminal` (U16) | template? | C |

### Coverage notes
- zgx picker as drawn today, folded (how it opens): (1) the chosen model's row, agent mark, name, chevron, on the selected wash; (2) a rule; (3) one row per option of that model, Lead first: on a Claude model "Context Window" with "1M" and a chevron, then "Auto-compact" with "Auto" and a chevron, each opening a list beside the panel with a "Default" tag; (4) the EffortSlider: mono "REASONING", the level's name rolling under it, Fast's bolt at the right when the model has Fast, a 24 pt groove filled with drifting ASCII glyphs tinted per level, notches between the ends, a pill thumb; (5) a model with Fast and no ladder gets a "Fast mode" switch row instead. Nothing else: no profile, no compact toggle, no context card, no warning.
- zgx picker opened out (a press on the model, an arrow, or typing): (1) the strip: star tab, then one 32 pt tab per agent that has models, accent bar under the shown one; (2) a rule, search "Search {agent} models…"; (3) rows for that tab only, in catalog order: mark, name, star on hover or when starred, chosen row washed; (4) the same foot as folded. Width 300. A pick folds it back and it stays open. Source: apps/zgx/ui/ds/model_picker.luau, apps/zgx/ui/ds/dropdown.luau:882, 1300; apps/zgx/src/chat.rs:855.
- Files with no user-visible surface of their own: crates/ui/src/pickers/level_slider.rs draws only inside the Review chip and Code review ("Thinking", row above). crates/ui/src/agent_profiles.rs: `brand_badge`, `summary`, `draft_summary`, `in_pairs`, `token_count`, `expand_toggle`, `folded_row` appear in rows above; `list`, `write`, `blank_draft`, `PendingProfileEdit`, `bump_agent_profiles` are RPC and plumbing. crates/ui/src/pickers.rs lines 337 to 900 are path and default helpers; `fixture_compact_*` (9226) is test only; `handoff_targets`, `new_thread_picks`, `hand_off_in_place` (10505 on) serve the handoff menu of another region.
- Earlier inventory mapped: rows 47, 222, 223 (picker, effort, Fast, compact toggle) to "Compact versus full" and "Reasoning slider"; 150 (Cmd+/) to "Opening"; 224 (provider switch) to "Provider and model switch": carry-over now confirmed through `provider_switch::apply`; 198 and 225 (profiles, split chip) to "Profile half", "Profiles card", "Saving or editing"; 287 (Add provider) to the Add provider row.
- Owner's wording against the code: "1M window, compacts at ~567K" renders with a middle dot; "Cmd+1..6" is Cmd+1..9 and only on the full picker, compact rows have no hints; "Add provider" has no button in the picker; "Supervisor" holds a picker but never draws it; "plan card" has no picker; "profile tabs in the strip" exist only on the full picker, the default compact panel reaches profiles through the chip's profile half, which needs a profile already applied.
- Could not fully check without running (brief forbids it): popover entrance and exit motion, chip width glide, focus return, large-catalog scrolling, each marked UNSURE. Line numbers in apps/zgx/ui/locales/en.json may shift with a peer's edits.
- Landing guesses: plugins cannot reach inside the picker's panel (`#chat-composer` is the nearest selector, apps/zgx/docs/plugins.md:85), so none is `plugin?`. `template?` assumes data the Luau already holds; rows needing catalog fields, `ListAgentProfiles`, instances or a config field say `core?`.
- Belongs to other regions: Settings > Agent profiles page crates/ui/src/settings/agent_profiles.rs and Settings > Compaction crates/ui/src/settings/compaction.rs:321 (settings); sidebar mark stack crates/ui/src/shell.rs:13706, 14680 (sidebar); `@` mention mark stack crates/ui/src/composer/mentions.rs:519 (composer-pills); computer effort hint "Desktop actions are faster at Medium effort", "Use Medium" crates/ui/src/composer.rs:13689 (composer-pills); stats chip and PR badge in the footer crates/ui/src/pickers.rs:6436, 6443 (composer-pills, pr-git); provider divider's packet view crates/ui/src/transcript.rs:18208 (transcript); shortcut rebinding crates/ui/src/settings/shortcuts.rs:893 (settings).


## Sidecar, right panel, files, terminal, browser, project actions

### Sidecar (live state column beside the transcript)

Searches behind every MISSING here: `sidecar`, `Sidecar`, `Live state`, `sidecar_collapsed` in `apps/zgx/ui/screens`, `ui/ds`, `src`, `plugins-builtin`: only hits are `src/tool_details.rs` and `ds/tool_detail.luau`, where "sidecar" means a tool output blob. The closest thing is the panel home page, which only shows inside the right panel while no tab is in front; PARTIAL below means that.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Fixed 260 column beside the transcript | crates/ui/src/shell/summary.rs:13 | HAVE | u14: apps/zgx/ui/screens/sidecar.luau `Column`, mounted in shell/page.luau #sidecar-slot; #sidecar 1247,42 260x902 on Dev 65; shot u14-z-art-inset-dark-dark | template? | C |
| Hidden on split, and with no chat selected | crates/ui/src/shell/summary.rs:261 | HAVE | u14: page.luau sidecar_shown; test sidecar.test "it stands beside a chat", falsified | template? | C |
| Auto rail when column <= 640 or right pane open | crates/ui/src/shell/summary.rs:264 | HAVE | u14: test "the panel open or a narrow column", falsified; threshold on the page column full_w, Dev 65 toggles | template? | C |
| Panel to rail flip: width tween, cross fade, slide, reduced motion | crates/ui/src/shell/summary.rs:946 | HAVE | u14: width tween 300 ms read 192 wide at 50 ms and 72 at 100 ms, cross fade 150, slide 18/12. Column built under reduced motion: 40 and 260 at 50 ms. Reduced turned on while a column stands still tweens until it is built again, named. Frames in report | template? | C |
| Header "Live state" | crates/ui/src/shell/summary.rs:1045 | HAVE | u14: Dev 65, sbs u14-sbs-column-dark | template? | C |
| Fold chevrons button "Fold the Sidecar", persisted collapse | crates/ui/src/shell/summary.rs:1011 | HAVE | u14: persisted screens/sidecar.luau::sidecar_collapsed, carried from sidecarCollapsed; test "folded by hand", falsified. No tooltip, as gpui | template? | C |
| Rail mode 40 wide | crates/ui/src/shell/summary.rs:14 | HAVE | u14: #sidecar 40 wide Dev 65; shot u14-zc-rail-dark | template? | C |
| Rail expand button "Expand the Sidecar" (also closes right pane) | crates/ui/src/shell/summary.rs:1394 | HAVE | u14: closes the panel too; test "the panel open or a narrow column" | template? | C |
| Rail section buttons: Workspace, Beside, Actions, tooltip with section label | crates/ui/src/shell/summary.rs:1415 | HAVE | u14: tooltip at the left, delay set to 260 ms as gpui, not read; section label; Dev 65 | template? | C |
| Rail running badge on Beside | crates/ui/src/shell/summary.rs:1421 | HAVE | u14: #sidecar-rail-badge, count running agents + working children | template? | C |
| Rail section popover: 262 wide frosted card, fade and slide, click out closes | crates/ui/src/shell/summary.rs:1464 | HAVE | u14: 262 wide menu glass, fade 160, slide 10 over 220, as tall as rows up to the window; click outside and again closes; test "a rail button opens", falsified. Popup window on macOS takes focus (autofocus false) unlike gpui | template? | C |
| Section heading plus "N agents running" count | crates/ui/src/shell/summary.rs:1095 | HAVE | u14: "N agents running"; Dev 65 | template? | C |
| Row tooltip after 500 ms: hint, or "label: value" | crates/ui/src/shell/summary.rs:170 | HAVE | u14: read 0.516 s on Dev 65; text as gpui: label and hint | template? | C |
| Workspace: machine row | crates/ui/src/shell/summary.rs:627 | HAVE | u14: Dev 65 | template? | C |
| Workspace: path row, tilde form, full path hint, "No workspace" | crates/ui/src/shell/summary.rs:634 | HAVE | u14: `Now.home` from the host, tilde read "~/work/sc" on Dev 65, full path as hint. "No workspace" written, no chat without a cwd seen | core? | C |
| Workspace: branch row in branch ink, "No branch" | crates/ui/src/shell/summary.rs:638 | HAVE | u14: ink sampled 127,34,254 light (gpui 117,41,244 darkest edge), c4b4ff dark; slot:zeron.panel.branch kept | core? | C |
| Workspace: commit row "sha, N ahead of base, up to date" | crates/ui/src/shell/summary.rs:648 | HAVE | u14: host home.comparison; "43b5a52 · 3 ahead of main" with an origin on Dev 65; commit_line words as gpui | plugin? | C |
| Workspace: Computer row with app name and tone dot | crates/ui/src/shell/summary.rs:666 | MISSING | u14 left: needs computer use, U25 | engine? | B |
| Computer preview thumbnail under the row, click pops out | crates/ui/src/shell/summary.rs:1125 | MISSING | u14 left: needs computer use, U25 | engine? | B |
| Computer row click cycle: toggle thumbnail, hide or reopen card, close float | crates/ui/src/shell/summary.rs:383 | MISSING | u14 left: needs computer use, U25 | engine? | B |
| Workspace: simulator or device rows (Apple or Android glyph, You or Agent) | crates/ui/src/shell/summary.rs:688 | MISSING | u14 left: needs the device panel, U28 | engine? | D |
| Beside: running sub-agent rows, status dot and live elapsed (1s, 2m, 3h, 4d) | crates/ui/src/shell/summary.rs:750 | HAVE | u14: live elapsed read 46s to 48s on Dev 65; 0 frames over 10 s on a chat with none running. `at` is the parent turn start, gpui reads the sub transcript | template? | A |
| Beside: spawn model chip tooltip "title, Agent, model" | crates/ui/src/shell/summary.rs:773 | HAVE | u14: "Audit payment flow · Agent · opus" read on Dev 65; chat.rs model and kind | core? | A |
| Beside: agent brand icon by model maker then harness, with tint | crates/ui/src/shell/summary.rs:782 | PARTIAL | u14: maker mark from model (gpt-5.5 OpenAI), else harness mark. On mock: bot, gpui draws its asterisk for mock, not checked on a real harness | core? | A |
| Beside: accent "Open" value when its tab is open | crates/ui/src/shell/summary.rs:752 | HAVE | u14: "Open" read in the card on Dev 65 with the lane in a panel tab; the column is a rail then, so it shows in the card | template? | A |
| Beside: "Previous agents (N)" fold with hairline, "N failed" and chevron | crates/ui/src/shell/summary.rs:802 | HAVE | u14: test "running agents lead"; 1 failed, chevron; shot u14-zc-previous-dark | template? | A |
| Beside: child threads (opened from or delegated by) with kind and status or "Xm ago", "Expired" | crates/ui/src/shell/summary.rs:813 | HAVE | u14: sessions.rs kind and expires; created ascending, as gpui. forkedFromChatId not folded by with_parents, named in report | core? | A |
| Beside: "N more" and "Show fewer" past 8 | crates/ui/src/shell/summary.rs:867 | HAVE | u14: pressed on Dev 65: 3 more, Show fewer, back | template? | A |
| Beside: running shell rows with command, elapsed and hover Stop | crates/ui/src/shell/summary.rs:887 | PARTIAL | u14: command, elapsed, hover Stop shown; pressing it reaches store.stop_task, mock keeps the row, so the stop itself not seen | template? | A |
| Beside: "Task: title" row with "step N of M", opens mission | crates/ui/src/shell/summary.rs:906 | MISSING | u14 left: Task and mission, U26 | engine? | C |
| Beside: "Stop all" foot row | crates/ui/src/shell/summary.rs:923 | HAVE | U21: shown only while something can stop (`Roster.stoppable`), stops gpui's `stoppable_runs` incl. delegated agents (TASK_CANCEL through `cancel_delegate`); Luau tests/sidecar_stop_all | template? | A |
| Beside: "Nothing beside this thread" empty line | crates/ui/src/shell/summary.rs:930 | HAVE | u14: #sidecar-panel-empty; shot u14-zc-empty-dark | template? | C |
| Actions section in the column and rail popover (rows themselves: see Project Actions) | crates/ui/src/shell/summary.rs:461 | HAVE | u14: screens/panel/actions.luau shared with panel home | template? | C |
| Actions section: run status tint Running, Done, Failed from terminal exit | crates/ui/src/shell/summary.rs:503 | HAVE | u14 after review: a report on a stream of the host's own (`terminal.run_report`), digits then BEL or the exit item, latest wins; shell 133;D, malformed, lost bridge read Running on Dev 64; rejected run Failed; lost engine no status | core? | C |
| Status and value tints: Text, Tone, Dot, Open value kinds | crates/ui/src/shell/summary.rs:1535 | HAVE | u14: own tokens zeron.sidecar.*: faint 133,133,137 dark and 121,121,128 light, equal to gpui | template? | C |
| Label and heading ink (labels primary, headings muted) | crates/ui/src/shell/summary.rs:187 | HAVE | u14: heading 163 dark, 98,98,105 light, equal to gpui; label 237 against 232 dark, 27 against 48 light, named | template? | C |
| Terminal dock under the sidecar | crates/ui/src/shell/summary.rs:991 | MISSING | u14 left: needs the dock, U25 | template? | C |
| Session lanes details card with title bar button | crates/ui/src/shell/summary.rs:699 | PARTIAL | u14: left as it was, off by default; the door decision is in u14-report | template? | C |

### Right panel (surface host)

zgx's terminal and side chats live here as tabs. Tab groups, the `+` button and the panel home page are zgx-only (see Coverage notes).

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Pane tool tabs always in the strip: Changes, Files, Browser | crates/ui/src/shell.rs:18713 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:1116 `id = "panel-open-browser"` lists kinds on the home page with keys; nothing fixed in the strip. Changes only from apps/zgx/plugins-builtin/git/init.luau:31 `zeron.tab(Repo.KINDS.changes` | template? | - |
| Pane tool: Device | crates/ui/src/shell/pane_tools.rs:17 | MISSING | `HubDevice`, `device_hub`, `simulator`: empty in screens, ds, src | engine? | D |
| Opening the pane lands on the last or default tool | crates/ui/src/shell/pane_tools.rs:140 | MISSING | apps/zgx/ui/screens/panel/init.luau:4 "Opening it shows its empty page". `last_pane`, `default_tool`: empty | template? | - |
| Changes tool head: Uncommitted and History segments | crates/ui/src/shell/pane_tools.rs:207 | PARTIAL | apps/zgx/plugins-builtin/git/init.luau:34 History is a second tab from the Git plugin, no segmented switch | plugin? | C |
| Changes tool head: Review chip and findings list | crates/ui/src/shell/pane_tools.rs:226 | MISSING | U25: the review chip and its findings are the composer's (screens/chat/review.luau, one door, as gpui's composer chip); the Git plugin's Changes head has none | core? | B |
| Tab chip with icon, title, active look | crates/ui/src/shell.rs:18950 | HAVE | apps/zgx/ui/screens/panel/init.luau:846 `role = "tab"`, make_icon at apps/zgx/ui/screens/panel/init.luau:752; confirmed for all tab kinds | - | - |
| Child tab kind badge: 20 square wash behind the mark, with brand tint | crates/ui/src/shell.rs:19062 | PARTIAL (Mac proof U25-M2) | (checked U25) apps/zgx/ui/screens/panel/init.luau `ds.Tile { size = 20, inside = make_icon() }`: every tab's icon stands on the 20-point neutral tile (`$zeron.secondary.bg`), a child's agent mark by `ds.AgentMark` in its brand ink (screens/chat/lane_tab.luau `TabIcon`). Differs: gpui washes only child tabs (wash 0.08, mark 12); zgx's mark is 14 and every kind has the tile | template? | A |
| Running dot on a working child tab | crates/ui/src/shell.rs:19083 | HAVE | U25: screens/panel/init.luau `.panel-tab-running`, 7 points at the tile's corner (-1, -1) in `$zeron.status.working`, while lane_tab.luau `M.running` (a side chat whose child row is `working`, a subagent whose spawn chip is `running`). Luau `a lane's tab wears the Working dot…` (falsified: a subagent always running, fails :464); Rust `panel_rest_tests::a_lanes_tab_at_rest_with_its_working_dot_runs_no_script`. Looks: U25-M2 | template? | A |
| Mini spinner replacing the icon while a browser tab loads or a subagent streams | crates/ui/src/shell.rs:19104 | MISSING | apps/zgx/ui/screens/panel/init.luau:758 favicon or globe only; the loading indicator is in the address bar (apps/zgx/ui/screens/panel/browser.luau:956) | template? | - |
| Favicon on a browser tab | crates/ui/src/shell.rs:18901 | HAVE | apps/zgx/ui/screens/panel/init.luau:758 `return if Browser then Browser.icon(tab) or ""` then `ui.image`; apps/zgx/ui/screens/panel/browser.luau:221 supplies it | - | - |
| File icon by file name on a file tab | crates/ui/src/shell.rs:19114 | HAVE | apps/zgx/ui/screens/panel/init.luau:780 `FileIcon { name = name, size = 14 }` from Files.tab_file | - | - |
| Unsaved dot that swaps for close on hover | crates/ui/src/shell.rs:19172 | HAVE | apps/zgx/ui/screens/panel/init.luau:983 `return dirty() and not hovered:get()` | - | - |
| Close button with "Close tab" tooltip | crates/ui/src/shell.rs:19158 | HAVE | apps/zgx/ui/screens/panel/init.luau:27 "at its end a dot ... and x under the pointer"; close(id) at apps/zgx/ui/screens/panel/init.luau:697 | - | - |
| Middle click closes | crates/ui/src/shell.rs:19019 | HAVE | apps/zgx/ui/screens/panel/init.luau:880 `if e.button == "middle" then` | - | - |
| Tab menu: Close tab, Close other tabs, Close tabs to the left, to the right | crates/ui/src/shell.rs:17007 | HAVE | apps/zgx/ui/screens/panel/init.luau:808 to apps/zgx/ui/screens/panel/init.luau:822 `panel.tab.close`, `close_others`, `close_left`, `close_right` | - | - |
| Tab menu extras for a side chat (the chat row menu) | crates/ui/src/shell.rs:18996 | HAVE | apps/zgx/ui/screens/panel/init.luau:579 `M.tab_menu` uses `sidebar.session_menu(tab.chat)` | - | A |
| Drag reorder with ghost and 150 ms slide of neighbours | crates/ui/src/shell.rs:19025 | HAVE | apps/zgx/ui/screens/panel/init.luau:887 `on_drag`, apps/zgx/ui/screens/panel/init.luau:893 `drag_preview`, apps/zgx/ui/screens/panel/init.luau:926 `on_drag_over` | - | - |
| Tooltip with detail path or kind on a tab | crates/ui/src/shell.rs:18966 | MISSING | apps/zgx/ui/screens/panel/init.luau:970 the only chip tooltip is on the close button (`panel.tab.close_tooltip`) | template? | - |
| Slim tabs when out of room | crates/ui/src/shell.rs:2457 | PARTIAL | apps/zgx/ui/screens/panel/init.luau:1150 `fade_overflow = true`: strip scrolls with faded edges instead of narrowing tabs | template? | - |
| Overflow button "more tabs" with a menu of hidden tabs | crates/ui/src/shell.rs:19277 | PARTIAL | apps/zgx/ui/screens/panel/init.luau:1150 scroll takes the job; no menu of hidden tabs. `right_more`, `more tabs`: empty | template? | - |
| Double click a device tab to rename it | crates/ui/src/shell.rs:18991 | MISSING | No device tabs in apps/zgx/ui/screens/panel/state.luau:21 `export type Kind` | engine? | D |
| Takeover expand and collapse of the panel | crates/ui/src/shell.rs:19355 | HAVE | apps/zgx/ui/screens/panel/init.luau:1187 `id = "panel-expand"` calling `shell_view.toggle_expanded()` | - | - |
| Panel width tween on open, close and takeover | crates/ui/src/shell/panel_layout.rs:10 | HAVE | apps/zgx/ui/screens/shell/page.luau:137 `motion.tween(gap_to, motion.sidebar)` and the width path at apps/zgx/ui/screens/shell/page.luau:183 `local base`; easing parity not run | - | - |
| Resize seam between chat and panel | crates/ui/src/shell.rs:21102 | HAVE | apps/zgx/ui/screens/shell/page.luau:1068 `cursor = "col_resize"`, apps/zgx/ui/screens/shell/page.luau:1069 `shell.page.resize_files` | - | - |
| Double click seam resets widths | crates/ui/src/shell/panel_layout.rs:412 | MISSING | `double`, `clicks`, `click_count` in apps/zgx/ui/screens/shell/page.luau: only apps/zgx/ui/screens/shell/page.luau:589, the title bar strip | template? | - |
| Edge bounce when the seam hits its limit | crates/ui/src/shell.rs:11317 | MISSING | `bounce` in screens/shell: empty | template? | - |
| Responsive fit: oldest open column hides first, hidden not closed | crates/ui/src/shell/panel_layout.rs:60 | HAVE | apps/zgx/ui/screens/shell/fit.luau:1 cites `horizontal_panel_fit`; fit.toggle_panel in the same file | - | - |
| Tabs and active tab kept per chat | crates/ui/src/shell.rs:18780 | HAVE | apps/zgx/ui/screens/panel/state.luau:126 `function M.of(key: string?): Session`, keyed `chat:<id>` in apps/zgx/ui/screens/panel/init.luau | - | - |
| Closing the last tab closes the pane | crates/ui/src/shell/files_panel.rs:441 | PARTIAL | apps/zgx/ui/screens/panel/init.luau:684 `close_panel_with_last_tab:peek() == true`: Settings General pref, off by default, so the pane stays on its home page | template? | - |
| Right pane on the New chat canvas, riding through the send | crates/ui/src/shell/files_panel.rs:498 | MISSING | apps/zgx/ui/screens/shell/view.luau:10 "A new chat shows" none | core? | - |
| Keys: Cmd E files, Cmd J terminal, Cmd R pane, Cmd W closes tab | crates/ui/src/shell.rs:596 | HAVE | apps/zgx/ui/screens/shell/keys.luau:39 `shell.toggle_files`, apps/zgx/ui/screens/shell/keys.luau:40, apps/zgx/ui/screens/shell/keys.luau:41; apps/zgx/ui/screens/panel/init.luau:376 `close_focused_tab` | - | - |
| Subagent tab: read only transcript, own jump pill | crates/ui/src/shell.rs:18503 | HAVE | apps/zgx/ui/screens/chat/lane_tab.luau:703 `if tab.kind == "subagent" then` branch, apps/zgx/ui/screens/chat/lane_tab.luau:657 `foot = if tab.kind == "subagent" then nil` | - | A |
| Sidechat tab: context line, transcript, own composer | crates/ui/src/shell.rs:18540 | HAVE | U25: screens/chat/lane_tab.luau `context_of`, gpui's `sidechat_context_line` words ("Sidechat of {title} · source transcript copied as reference-only context", both locales) above a side chat's transcript; none on a fork, an agent's thread or a split's pane. Luau `a side chat's tab names the chat it reads from…` (falsified: forks not left out, fails :477) | core? | B |
| Pane holding a chat paints the chat background layer | crates/ui/src/shell.rs:18559 | UNSURE | (U25) zgx draws a session's artwork as the card's picture in window coordinates (screens/shell/frame.luau `card_picture`, `#page-chat-art`); whether it runs on under the panel's side chat is a shot: U25-M3 | template? | A |
| Fade through when navigation changes the conversation column frame | crates/ui/src/composer_dock/panel_handoff.rs:14 | MISSING | `route_motion`, `fade_through`, `handoff` in screens/shell: empty; `apps/zgx/src/route_motion_tests.rs` is tests only | template? | - |

### Files pane

gpui: an Explorer tool plus one tab per file. zgx: one tab holding its tree beside its file (ds/files_pane.luau). Noted once here.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Virtualized tree with 27 row, chevron, file icon, name | crates/ui/src/files/tree.rs:250 | HAVE | apps/zgx/ui/ds/file_tree.luau:1062 `local view = math.max(600, (list_view.height or 0)) + 2 * ROW`; apps/zgx/ui/ds/file_tree.luau:95 `local ROW = 26`, wired through apps/zgx/ui/ds/files_pane.luau | - | - |
| Indent guides | crates/ui/src/files/tree.rs:26 | HAVE | apps/zgx/ui/ds/file_tree.luau:1911 `local function guides(id: number)` | - | - |
| Ignored entries dimmed | crates/ui/src/files/tree.rs:342 | HAVE | apps/zgx/ui/ds/file_tree.luau:2257 `opacity = if n.ignored then 0.5 else 1` | - | - |
| Git status tint on names, ancestors included | crates/ui/src/files/git_status.rs:42 | HAVE | apps/zgx/ui/ds/file_tree.luau:127 `local LETTER` plus name ink; folder dot; applied by apps/zgx/ui/screens/files/workspace.luau:623 `M.apply_git`. zgx adds the letter | - | - |
| "Git status unavailable" and "or incomplete" notice under the header | crates/ui/src/files/git_status.rs:148 | MISSING | `unavailable`, `incomplete`, `git_unavail` in screens/files and apps/zgx/src/files.rs: empty | core? | - |
| Status rows inside a folder: Loading, Empty folder | crates/ui/src/files/tree.rs:433 | PARTIAL | apps/zgx/ui/ds/file_tree.luau:645 `loading = true` and ds.file_tree.empty at apps/zgx/ui/ds/file_tree.luau:2901 for the whole tree; "Empty folder" row inside a folder not found | template? | - |
| Folder load error row with Retry | crates/ui/src/files/tree.rs:444 | PARTIAL | apps/zgx/ui/screens/files/init.luau:552 whole pane failure with try again; a per folder retry row not found (apps/zgx/ui/screens/files/workspace.luau keeps problem notices) | template? | - |
| "Load more" row for paged folders | crates/ui/src/files/tree.rs:493 | HAVE | apps/zgx/src/files.rs:692 `nextCursor` followed automatically, up to MAX_PAGES (apps/zgx/src/files.rs:96); no row needed by design | - | - |
| Tree scrollbar rail | crates/ui/src/files/tree.rs:105 | HAVE | apps/zgx/ui/ds/file_tree.luau:58 `local Rail = require("@self/rail")` | - | - |
| Keyboard: arrows, left and right fold, Enter or Space open | crates/ui/src/files/tree.rs:537 | HAVE | apps/zgx/ui/ds/file_tree.luau:1830 `elseif k == "ArrowUp" then`, apps/zgx/ui/ds/file_tree.luau:1862 `elseif k == "ArrowLeft" and n then` | - | - |
| Multi select with Cmd and Shift click | crates/ui/src/files/tree.rs:363 | HAVE | apps/zgx/ui/ds/file_tree.luau:1245 `local function select_range(to: number)`, apps/zgx/ui/ds/file_tree.luau:1261 `local function toggle_selected(id: number)` | - | - |
| Search field in the header | crates/ui/src/files/mod.rs:641 | HAVE | apps/zgx/ui/ds/file_tree.luau:2792 `locale.t("ds.file_tree.filter")` | - | - |
| Search results: flat fuzzy list | crates/ui/src/files/search.rs:548 | PARTIAL | apps/zgx/ui/ds/file_tree.luau:21 filter keeps matches in the tree with folders around them, matched letters marked; api.search at apps/zgx/ui/screens/files/api.luau:114 finds unread folders; no flat list | template? | - |
| Search states: Searching, No files found, "Showing the first 200 matches" | crates/ui/src/files/search.rs:555 | PARTIAL | apps/zgx/ui/ds/file_tree.luau:2899 `ds.file_tree.no_match` with clear filter at apps/zgx/ui/ds/file_tree.luau:2912; no Searching line or cap line | template? | - |
| Escape clears search and returns focus to the tree | crates/ui/src/files/mod.rs:1291 | HAVE | apps/zgx/ui/ds/file_tree.luau:23 lists Esc; apps/zgx/ui/ds/file_tree.luau:2849 clear filter | - | - |
| Eye toggle: "Show all files (even hidden)" | crates/ui/src/files/mod.rs:1326 | HAVE | apps/zgx/ui/ds/file_tree.luau:2872 `tool("ds.file_tree.show_ignored_files"` | - | - |
| Projectless root label "Files in cwd, device" | crates/ui/src/files/mod.rs:428 | MISSING | `projectless`, `files_in`: empty in screens/files | template? | - |
| Watch banner "File updates interrupted, retrying" with "Refresh now" | crates/ui/src/files/mod.rs:546 | MISSING | `interrupted`, `refresh_now`, `watch_lost` in screens/files and apps/zgx/src/files.rs: empty; apps/zgx/ui/screens/files/workspace.luau:1027 watches silently | core? | - |
| Watch keeps tree and open file current on disk changes | crates/ui/src/files/watch.rs:42 | HAVE | apps/zgx/ui/screens/files/workspace.luau:1027 `function M.watch` through apps/zgx/ui/screens/files/api.luau:140 to `files.watch` | - | - |
| Cloud chat asleep card: "Cloud agent is asleep", "Wake up", waking spinner | crates/ui/src/shell/files_panel.rs:282 | MISSING | apps/zgx/ui/screens/files/init.luau:552 `files.unreachable.title` with try again; `asleep`, `Wake`: empty in screens/files and panel | core? | - |
| Context menu: Add to chat | crates/ui/src/files/context_menu.rs:211 | HAVE | apps/zgx/ui/ds/file_tree.luau:1682 `ds.file_tree.add_to_chat`, wired at apps/zgx/ui/screens/files/init.luau:368 `on_add_to_chat` | - | - |
| Context menu: Copy path or Copy paths | crates/ui/src/files/context_menu.rs:213 | HAVE | apps/zgx/ui/ds/file_tree.luau:1687 copy_path and copy_paths; adds relative at apps/zgx/ui/ds/file_tree.luau:1695 | - | - |
| Context menu: Rename | crates/ui/src/files/context_menu.rs:216 | HAVE | apps/zgx/ui/ds/file_tree.luau:1712 `ds.file_tree.rename` with F2 | - | - |
| Context menu: Delete or Delete N items | crates/ui/src/files/context_menu.rs:202 | HAVE | apps/zgx/ui/ds/file_tree.luau:1730 trash or delete with count | - | - |
| Menu keys: arrows skip disabled, Enter, Escape | crates/ui/src/files/context_menu.rs:101 | HAVE | ds/context_menu used by apps/zgx/ui/ds/file_tree.luau:3053; apps/zgx/ui/ds/file_tree.luau:28 "A secondary click, the Menu key or shift F10" | - | - |
| Inline rename with validation "Enter a single file name" | crates/ui/src/files/rename.rs:173 | HAVE | apps/zgx/ui/ds/file_tree.luau:513 `name_needed`, apps/zgx/ui/ds/file_tree.luau:515 `name_slash`, apps/zgx/ui/ds/file_tree.luau:2107 `rename_named` | - | - |
| Delete dialog "Delete permanently?" with folder and buffer wording | crates/ui/src/files/rename.rs:348 | HAVE | apps/zgx/ui/ds/file_tree.luau:1736 confirm_trash and confirm_delete; apps/zgx/ui/screens/files/init.luau:18 "Deleting's question" | - | - |
| Drag rows to a folder, multi selection, autoscroll, spring open | crates/ui/src/files/drag.rs:201 | HAVE | apps/zgx/ui/ds/file_tree.luau:2346 `on_drag`, apps/zgx/ui/ds/file_tree.luau:2403 `on_drop`, apps/zgx/ui/ds/file_tree.luau:2412 `on_drag_spring` | - | - |
| Drop row "Move to workspace root" | crates/ui/src/files/drag.rs:111 | PARTIAL | apps/zgx/ui/ds/file_tree.luau:2709 dropping past the rows moves to the top; no labelled target | template? | - |
| Drag a path out to the composer as a chip, with ghost | crates/ui/src/files/mod.rs:189 | HAVE | apps/zgx/ui/ds/file_tree.luau:2352 `paths = paths_of(ids)`, apps/zgx/ui/screens/chat/shared.luau:377 `workspace_paths` | - | A |
| Mutation errors with batch counts "Moved 2 of 5" | crates/ui/src/shell/file_mutations.rs:196 | PARTIAL | apps/zgx/ui/screens/files/workspace.luau:1073 `not_moved`, apps/zgx/ui/screens/files/workspace.luau:1155 `not_deleted` per path; no N of M summary | template? | - |
| Editor header breadcrumb with hover path | crates/ui/src/files/preview.rs:2321 | HAVE | apps/zgx/ui/ds/file_viewer.luau:7 header; apps/zgx/ui/ds/file_viewer.luau:878 `show_in_tree` per folder | - | - |
| Header: Save button when dirty | crates/ui/src/files/preview.rs:2496 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1437 `locale.t("common.save")` | - | - |
| Header: Reveal file in tree | crates/ui/src/files/preview.rs:2519 | HAVE | apps/zgx/ui/ds/file_viewer.luau:878 `ds.file_viewer.show_in_tree`; apps/zgx/ui/ds/file_viewer.luau:16 Reveal | - | - |
| Header: Open in default editor | crates/ui/src/files/preview.rs:2531 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1658 `open_in_editor`, wired apps/zgx/ui/screens/files/init.luau:529 `on_open_editor` | - | - |
| Header: word wrap toggle | crates/ui/src/files/preview.rs:2544 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1286 `ds.file_viewer.wrap_lines`; Settings Files word wrap via apps/zgx/ui/screens/settings/prefs.luau | - | - |
| Header: Markdown preview or source | crates/ui/src/files/preview.rs:2440 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1228 `ds.file_viewer.preview` and `source` segmented | - | - |
| Badges and notices: Save failed, Save conflict, Deleted on disk, Changed on disk | crates/ui/src/files/preview.rs:2354 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1493 `deleted_on_disk`, apps/zgx/ui/ds/file_viewer.luau:1530 `changed_on_disk`, apps/zgx/ui/screens/files/workspace.luau:873 `not_saved` | - | - |
| Reload dialog: Keep Editing, Reload from Disk, Cancel, Discard and Reload | crates/ui/src/files/preview.rs:2255 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1534 `keep_mine`, apps/zgx/ui/ds/file_viewer.luau:1541 `common.reload` banner | - | - |
| Close with unsaved: Retry, Keep Open, Discard Changes | crates/ui/src/files/preview.rs:2186 | HAVE | apps/zgx/ui/screens/panel/init.luau:708 `why = "unsaved"` dialog before closing | - | - |
| Autosave | crates/ui/src/files/preview.rs:1496 | HAVE | apps/zgx/ui/screens/files/init.luau:392 `prefs.autosave:get()` into apps/zgx/ui/ds/file_viewer.luau:1154 | - | - |
| Code editor: edit, undo, syntax colour, font size | crates/ui/src/files/editor.rs:105 | HAVE | apps/zgx/ui/ds/code_editor.luau wired by apps/zgx/ui/ds/file_viewer.luau:1567; zgx adds find, go to line, folds | - | - |
| Editor context menu: Cut, Copy, Paste, Select All | crates/ui/src/files/mod.rs:828 | HAVE | apps/zgx/ui/ds/editor_menu.luau:10 `EditorMenu.on(props, { takes_paste`; host at apps/zgx/src/editor_menu.rs | - | - |
| Read only reasons: binary, encoding, symlink, permission, too large, mixed line endings, outside folder | crates/ui/src/files/preview.rs:3393 | PARTIAL | apps/zgx/ui/ds/file_viewer.luau:1627 binary, apps/zgx/ui/ds/file_viewer.luau:1651 large, apps/zgx/ui/screens/files/workspace.luau:886 generic `read_only`; no reason specific wording for symlink, permission, line endings, outside folder | template? | - |
| "Large file preview is truncated and read-only" | crates/ui/src/files/preview.rs:2862 | HAVE | apps/zgx/ui/screens/files/workspace.luau:745 `f.readonly == "tooLarge" or f.truncated`, apps/zgx/ui/ds/file_viewer.luau:1654 large body | - | - |
| Line link from chat opens and centres the line | crates/ui/src/files/preview.rs:577 | HAVE | apps/zgx/ui/screens/panel/init.luau:474 `Files.show_line(shown, path, at)` | - | A |
| Markdown preview: blocks, links, code copy | crates/ui/src/files/markdown_preview.rs:1071 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1716 `Markdown {`, apps/zgx/ui/ds/markdown.luau:596 `copy_code` | - | - |
| Markdown preview: task checkbox toggle writes the file | crates/ui/src/files/markdown_preview.rs:1139 | HAVE | apps/zgx/ui/ds/markdown.luau:76 `task`, apps/zgx/ui/ds/file_viewer.luau:1730 "A task's box" | - | - |
| Markdown preview: math | crates/ui/src/files/markdown_preview.rs:1136 | HAVE | apps/zgx/ui/ds/markdown.luau:45 `local Math = require("@self/math")` | - | - |
| Markdown preview: mermaid diagrams with "Rendering diagram" | crates/ui/src/files/markdown_preview.rs:1182 | MISSING | `mermaid` in screens, ds, src: only the comment at apps/zgx/ui/ds/markdown.luau:864 ("renderer of its own: .md-code.lang-mermaid") | core? | - |
| Markdown preview: workspace images, "Loading image", limit message | crates/ui/src/files/markdown_preview.rs:1237 | HAVE | apps/zgx/ui/ds/file_viewer.luau:1720 `image =` via apps/zgx/ui/screens/files/workspace.luau:570 `M.picture`; the limit message not found, not ported wording | - | - |
| Image preview with loading, removed and timeout errors | crates/ui/src/files/image_preview.rs:173 | HAVE | apps/zgx/ui/ds/file_viewer.luau:330 `image_view`, zoom at apps/zgx/ui/ds/file_viewer.luau:369, apps/zgx/ui/screens/files/api.luau:126 `files.image` | - | - |
| Review comment adder on a line | crates/ui/src/comment_ui.rs:18 | HAVE | apps/zgx/ui/screens/files/init.luau:467 `on_add_block`, apps/zgx/ui/ds/code_editor.luau:28 "A block stands between two lines" | - | - |
| Comment card: Edit, Remove, hover reveal | crates/ui/src/comment_ui.rs:50 | HAVE | apps/zgx/ui/screens/files/init.luau:462 `comments.remove(b.key)`, apps/zgx/ui/screens/files/comments.luau:64 `function M.edit` | - | - |
| Comment draft: Cancel, Comment or Save | crates/ui/src/comment_ui.rs:384 | HAVE | apps/zgx/ui/screens/files/init.luau:424 `files.comment.placeholder`, apps/zgx/ui/screens/files/init.luau:425 `files.comment.submit` | - | - |
| Comments follow edits (live anchor) | crates/ui/src/files/preview.rs:846 | HAVE | apps/zgx/ui/screens/files/init.luau:483 `comments.move(key, line)` through `on_block_moved` | - | - |
| Comments staged on the composer | crates/ui/src/comments.rs:1 | HAVE | apps/zgx/ui/screens/files/comments.luau:42 `attach_comment`, chip kind comment | - | - |
| Comments on a Markdown preview paragraph | crates/ui/src/files/preview.rs:1087 | MISSING | apps/zgx/ui/ds/file_viewer.luau:1567 `blocks` go to CodeEditor only; Markdown at apps/zgx/ui/ds/file_viewer.luau:1716 gets none | core? | - |
| Show or hide a comment marker in the gutter | crates/ui/src/files/preview.rs:2911 | MISSING | `hide_block`, `block_open`, `toggle_block`, `fold_block` in apps/zgx/ui/ds/code_editor.luau and apps/zgx/ui/screens/files/init.luau: empty | template? | - |
| Explorer footer: Subagents section with status glyph, title, time, 29 rows | crates/ui/src/files/sections.rs:870 | PARTIAL | (U25, left) apps/zgx/ui/screens/panel/home.luau `part("panel-home-subagents"…)`: the panel home holds the lanes (one door), as the sidebar's rows; a footer under the tree would be a second | template? | A |
| Explorer footer: running first, "Finished" fold split into Completed and Failed | crates/ui/src/files/subagents.rs:27 | MISSING | (U25, left) ds/panel_home.luau `Lanes`: Working first is the part's menu option; finished lanes show their check until seen; no Completed/Failed split | template? | A |
| Explorer footer: Chats section with "+" New side chat and Fork in its header | crates/ui/src/files/sections.rs:588 | PARTIAL | (U25, left) home.luau's group "+" (`on_new`) and the choices S and K: one door each | template? | A |
| Empty states: "Subagents will appear here", "Side chats will appear here" with pills | crates/ui/src/files/sections.rs:808 | MISSING | (U25, left) home.luau hides an empty part; New side chat and Fork are the home's own choices above it, so the pills would be second doors | template? | A |
| "Show N more" paged by 10 | crates/ui/src/files/sections.rs:1175 | PARTIAL | (U25, left) ds/panel_home.luau `LANE_FIRST = 5`, then the whole list, as the sidebar's groups page (gpui: 10, then 10 a page) | template? | A |
| Double click a side chat row: inline rename | crates/ui/src/files/sections.rs:451 | PARTIAL | (U25, tried and left) a click on a home row opens its tab, which takes the home's place, so a double click has no row left to land on; Rename is the row's menu (the sidebar's) | template? | A |

### Terminal

gpui's terminal is a bottom drawer under the conversation (and under the sidecar). zgx's is a tab in the right panel, drawn by `ui.terminal` from the zgx dependency (apps/zgx/Cargo.toml:41 feature `terminal`; dependency source crates/zgx-terminal/src/view.rs at rev 99a50ad). Rows below do not repeat that.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Bottom drawer in the main column, per chat | crates/ui/src/shell.rs:18215 | MISSING | apps/zgx/ui/screens/panel/terminal.luau:1 "A terminal tab"; no drawer in screens/chat or screens/shell | template? | C |
| Sidecar column stops above the drawer | crates/ui/src/terminal/dock.rs:15 | MISSING | u14 left: needs the drawer, U25 | template? | C |
| Composer, terminal and transcript share one same-frame height budget | crates/ui/src/terminal/dock.rs:15 | MISSING | No drawer; `reserved_height`, `above_terminal`: empty | template? | C |
| Drawer drag handle, 160 to 55 percent clamp, persisted height | crates/ui/src/shell.rs:18267 | MISSING | `terminal_height`, `terminal-resize`: empty | template? | C |
| Drawer 200 ms open and close tween, Cmd J | crates/ui/src/shell.rs:7951 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:41 `shell.toggle_terminal` toggles the panel tab; no drawer motion | template? | C |
| Footer "Terminal" button with kbd hint, accent while open | crates/ui/src/pickers.rs:128 | MISSING | `terminal` in apps/zgx/ui/screens/chat/composer.luau, apps/zgx/ui/screens/chat/dock.luau: empty | template? | C |
| Tab bar: tabs with OSC title, "Terminal N" fallback | crates/ui/src/terminal/panel.rs:584 | HAVE | apps/zgx/ui/screens/panel/terminal.luau:34 `function M.title(tab)`; apps/zgx/ui/screens/panel/state.luau:29 "for its title (Terminal 2)" | - | C |
| Close tab with "Close terminal" tooltip | crates/ui/src/terminal/panel.rs:2215 | HAVE | apps/zgx/ui/screens/panel/init.luau:970 panel close button; apps/zgx/ui/screens/panel/terminal.luau:59 `M.close` ends it | - | C |
| Closing a busy terminal asks first | crates/ui/src/terminal/panel.rs:2034 | HAVE | apps/zgx/ui/screens/panel/init.luau:712 `Terminal.closing(tab, function(busy` through apps/zgx/ui/screens/panel/terminal_api.luau:27 `terminal.status`. gpui's close has no question; zgx adds it | - | C |
| Middle click closes, drag reorder with ghost | crates/ui/src/terminal/panel.rs:2249 | HAVE | apps/zgx/ui/screens/panel/init.luau:880 and apps/zgx/ui/screens/panel/init.luau:887, the panel's own tabs | - | C |
| "New terminal" button | crates/ui/src/terminal/panel.rs:2324 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:1122 `panel-open-terminal` key T after "+" at apps/zgx/ui/screens/panel/init.luau:1071; no one click button | template? | C |
| "Hide terminal" chevron | crates/ui/src/terminal/panel.rs:2352 | PARTIAL | Panel collapse by apps/zgx/ui/screens/shell/keys.luau:41 only; no chevron on the tab | template? | C |
| Selection: word and line by click count, drag, autoscroll | crates/ui/src/terminal/panel.rs:1567 | HAVE | dependency zgx-terminal/src/view.rs:943 `2 => SelectionType::Semantic`; wired through apps/zgx/ui/screens/panel/terminal_api.luau:49 `ui.terminal` | - | C |
| Cmd C copies selection, Cmd V pastes | crates/ui/src/terminal/panel.rs:1870 | HAVE | zgx-terminal/src/view.rs:760 `fn copy`, view.rs:770 `fn paste_clipboard` | - | C |
| Copy flash on the selection | crates/ui/src/terminal/view.rs:573 | MISSING | `flash` in zgx-terminal/src/view.rs: empty | engine? | C |
| Scrollbar rail with drag | crates/ui/src/terminal/panel.rs:2013 | MISSING | `scrollbar`, `scroll_bar`, `rail` in dependency crates/zgx-terminal/src: empty | engine? | C |
| Mouse reports for programs that ask, Shift still selects | crates/ui/src/terminal/panel.rs:1767 | HAVE | dependency zgx-terminal/src/view.rs:900 `let reported = mode.intersects(TermMode::MOUSE_MODE) && !modifiers.shift` | - | C |
| Predicted local echo on slow links | crates/ui/src/terminal/panel.rs:1261 | MISSING | `predict` in zgx-terminal/src/view.rs: empty; apps/zgx/src/terminal.rs bridge only passes bytes | engine? | C |
| Low contrast program colours lifted | crates/ui/src/terminal/view.rs:460 | MISSING | `contrast` in dependency crates/zgx-terminal/src: empty | engine? | C |
| "[process exited N]" trailer | crates/ui/src/terminal/panel.rs:202 | MISSING | `process exited` in crates/zgx-terminal/src and apps/zgx/src/terminal.rs: empty; view.rs:406 only emits `TerminalEvent::Exited`, apps/zgx/src/terminal.rs:67 reads a status flag | core? | C |
| Stream reconnect with backoff | crates/ui/src/terminal/panel.rs:88 | PARTIAL | apps/zgx/src/terminal.rs:486 bridge attaches; apps/zgx/src/terminal.rs header says the session survives reloads; backoff not seen in what was read | core? | C |
| Failed tab message | crates/ui/src/terminal/panel.rs:708 | HAVE | apps/zgx/ui/screens/panel/terminal.luau:177 `ds.EmptyState` with `panel.terminal.failed`, offline and update wording | - | C |
| Agent opened terminal attaches as "Agent terminal" tab and opens the drawer | crates/ui/src/shell/actions_ui.rs:60 | MISSING | `WatchAgentTerminals`, `agent_terminal` in apps/zgx/src, ui/screens, ui/ds: empty | core? | C |
| Selection shared with the agent (`SetTerminalSelection`) | crates/ui/src/terminal/panel.rs:1686 | MISSING | `SetTerminalSelection`, `ListTerminals` in the same scope: empty | core? | C |
| Selection auto staged as a composer quote | crates/ui/src/state.rs:1522 | HAVE (Mac proof Z-M6) | Lane Z: zgx e514a095 `term.selection` (zgx-terminal view and the macOS Ghostty view), app at zgx 5ccb0e95 (dad6617ad); typing after a selection does not clear it yet. U25: screens/panel/terminal.luau stages `term.selection` through screens/chat/shared.luau `set_terminal_quote` (one `terminal-selection` quote, replaced, cleared), sent under ds/quote.luau `TERMINAL_HEADER` as zeron_proto `with_quotes` writes it. Luau `what's selected in a terminal rides…`; Rust `annotation_tests::a_prompt_carries_its_annotations_as_zeron_writes_them` (with `Quote::terminal`). Needs zgx core: `term.selection` (ReinaMacCredy/zgx crates/zgx-script/src/term.rs, set from zgx-terminal's view.rs as a drag selection ends or clears); until then nothing is staged | core? | A |
| Titlebar New tab menu: New terminal, Claude Code CLI, Codex CLI (`term:` tabs) | crates/ui/src/shell/terminal_tabs.rs:41 | MISSING | apps/zgx/ui/screens/panel/init.luau:1071 "+" goes to the home page; `term:`, `New Claude Code CLI`: empty. frame-nav region owns the file | engine? | C |
| Sidebar "Terminals" section with rows and close | crates/ui/src/shell/terminal_tabs.rs:457 | MISSING | `Terminals` in apps/zgx/ui/screens/shell/sidebar.luau: empty. frame-nav owns the file | template? | C |
| Full page terminal column and "Terminal background" setting | crates/ui/src/shell/terminal_tabs.rs:574 | MISSING | `terminal_background`, `Terminal background`: empty in screens/settings; apps/zgx/ui/screens/settings/appearance.luau:353 is the font line | template? | C |
| Theme owns terminal background, foreground, selection and ANSI | crates/ui/src/terminal/view.rs:60 | PARTIAL | apps/zgx/ui/ds/palettes.luau:8 "zgx's terminal paints a fixed palette"; apps/zgx/ui/ds/palettes.luau:59 `ansi` feeds other tokens only | engine? | C |

### Browser

Address suggestions, history, per site zoom, find in page, inspector, downloads and Settings Browser are zgx-only: gpui's `crates/ui/src/browser` and `shell.rs` have no such surface (`suggest`, `zoom`, `find`, `inspector` empty there). Listed in Coverage notes, no rows. Annotate rows excluded per the brief.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Back, Forward with disabled state | crates/ui/src/browser/view.rs:573 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1005 `common.back`, apps/zgx/ui/screens/panel/browser.luau:1017 `panel.browser.forward` | - | - |
| Reload | crates/ui/src/browser/view.rs:595 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1038 `common.reload`; apps/zgx/ui/screens/panel/browser.luau:1030 Stop is zgx's addition | - | - |
| Address field, "Website or localhost:3000" placeholder | crates/ui/src/browser/mod.rs:259 | HAVE | apps/zgx/ui/screens/panel/browser.luau:897 `panel.browser.address`, apps/zgx/ui/screens/panel/browser.luau:900 placeholder | - | - |
| Go to address button | crates/ui/src/browser/view.rs:638 | MISSING | Enter only; `panel.browser.go`, `go_to`: empty in apps/zgx/ui/screens/panel/browser.luau | template? | - |
| Open in default browser button | crates/ui/src/browser/view.rs:660 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:834 in the more menu, not in the bar | template? | - |
| Address validation wording | crates/ui/src/browser/model.rs:93 | HAVE | apps/zgx/ui/screens/panel/browser_api.luau:72 `M.normalize`, the header cites `normalize_address` | - | - |
| Local file address says "Open them from Files" | crates/ui/src/browser/model.rs:69 | HAVE | apps/zgx/ui/screens/panel/browser_api.luau:38 `LOCAL_FILE`; apps/zgx/ui/screens/panel/browser.luau:1595 `panel.browser.file_title` | - | - |
| Enter submits, Escape restores the address | crates/ui/src/browser/view.rs:113 | HAVE | apps/zgx/ui/screens/panel/browser_suggest.luau:559 `if open and k == "Enter" then`, apps/zgx/ui/screens/panel/browser_suggest.luau:566 `if open and k == "Escape" then` | - | - |
| Keys: Cmd L, Cmd T, Cmd W, Cmd shift R | crates/ui/src/browser/mod.rs:62 | HAVE | apps/zgx/ui/screens/panel/browser.luau:154 commands, apps/zgx/ui/screens/panel/browser.luau:157 `panel.new_browser_tab`, apps/zgx/ui/screens/panel/browser.luau:178 `panel.reload_page` | - | - |
| Keys: Cmd [ and Cmd ] | crates/ui/src/browser/mod.rs:39 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:113 "the router's here; back and forward are the bar's and WebKit's swipe" | core? | - |
| Mouse side buttons inert over the page | crates/ui/src/browser/view.rs:910 | UNSURE | Not visible in apps/zgx/ui/screens/panel/browser.luau; settle by pressing them over a page in a Beta | core? | - |
| Start page previews list: "Running on your device", service row, Open | crates/ui/src/browser/view.rs:132 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:1506 start page says ports are the panel home's (apps/zgx/ui/screens/panel/home.luau:1013 `panel-home-ports`); suggestions also list them | template? | - |
| Start page: "Looking for dev servers", "Start a dev server" hints | crates/ui/src/browser/view.rs:257 | MISSING | Strings sit unused at apps/zgx/ui/locales/en.json:2797. apps/zgx/ui/screens/panel/browser.luau:1510 `panel.browser.start.browse_title` only | template? | - |
| "Or enter a website address" | crates/ui/src/browser/view.rs:286 | MISSING | Not needed by zgx's start page, no equivalent | template? | - |
| Dev server open through the preview proxy | crates/ui/src/browser/mod.rs:188 | HAVE | apps/zgx/src/previews.rs:6 "its proxy gives each a `*.localhost` address", apps/zgx/ui/screens/panel/previews.luau:1 | - | - |
| Empty states: "Couldn't load this page" with Retry page or Enter an address | crates/ui/src/browser/view.rs:319 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1614 `panel.browser.failed_title` and offline, apps/zgx/ui/screens/panel/browser.luau:1621 `common.retry` | - | - |
| "Starting browser", "Opened in your browser" | crates/ui/src/browser/view.rs:321 | MISSING | No such states; `ui.web` page is immediate | template? | - |
| "Preview your work" empty page | crates/ui/src/browser/view.rs:325 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:1510 own wording | template? | - |
| Persistence notice for an unsupported profile store | crates/ui/src/browser/view.rs:915 | MISSING | `persistence` in apps/zgx/ui/screens/panel/browser.luau: empty | core? | - |
| "Localhost opens on this device" remote notice | crates/ui/src/browser/view.rs:920 | MISSING | `localhost`, `loopback`, `remote` in apps/zgx/ui/screens/panel/browser.luau: empty | template? | - |
| "Opens in your default browser" footer on platforms without embedded pages | crates/ui/src/browser/view.rs:924 | UNSURE | zgx-desktop has `webview2` and `webkitgtk` features, so the case may not exist; settle by building on each platform | template? | - |
| Profiles: website data per workspace scope, user, organization | crates/ui/src/browser/profile.rs:12 | HAVE | apps/zgx/ui/screens/panel/browser_data.luau:49 `function M.profile()`, apps/zgx/ui/screens/panel/browser_data.luau:57 `local user = account.user`, used at apps/zgx/ui/screens/panel/browser.luau:380 `profile = profile`; per account, no workspace scope split | - | - |
| New window requests open as a tab | crates/ui/src/browser/mod.rs:912 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1553 `on_new_window` | - | - |
| Page loading and title drive the tab | crates/ui/src/browser/mod.rs:337 | HAVE | apps/zgx/ui/screens/panel/browser.luau:262 `M.title`, apps/zgx/ui/screens/panel/init.luau:758 | - | - |
| Linux pages (GTK helper and WPE) | crates/ui/src/browser/linux/mod.rs:1 | UNSURE | apps/zgx/Cargo.toml:36 `webkitgtk` is a build feature; screen code is shared. Settle by running on Linux | engine? | - |
| Windows pages (WebView2) | crates/ui/src/browser/windows_webview.rs:1 | UNSURE | zgx-desktop Cargo.toml `webview2` feature, apps/zgx/Cargo.toml:41 does not list it. Settle by building on Windows | engine? | - |
| Agent browser tool host: list, open, state, navigate, click, type, scroll, screenshot | crates/ui/src/browser/automation.rs:22 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) `browser_control`, `ComputerHost`, `automation`, `WATCH_COMPUTER_HOST`: empty in apps/zgx/src and screens | engine? | B |
| Agent evaluate and diagnostics, gated by Developer access | crates/ui/src/browser/diagnostics.js:1 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) As above. Toggle lives in crates/ui/src/settings/computer.rs:1223, settings region | engine? | B |
| Agent created tab in the thread's panel, tab ownership errors | crates/ui/src/shell/browser_control.rs:146 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) As above | engine? | B |
| Pause when desktop is locked, stop or release per thread | crates/ui/src/browser/control_admission.rs:23 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) As above | engine? | B |
| "Resume agent" button after you take over | crates/ui/src/browser/view.rs:734 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) `Resume agent`, `resume_control`: empty in apps/zgx/ui/screens/panel/browser.luau | engine? | B |
| Escape take over while an agent drives | crates/ui/src/browser/control_host.rs:19 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) `EscapeKillSwitch` counterpart: empty | engine? | B |
| Permission UI for the agent browser | crates/ui/src/browser/control_host.rs:18 | MISSING | (U25, left: native control host, gpui crates/ui/src/browser/automation.rs and control_host.rs over WKWebView; in zgx it rides the computer host registration, plan U25-M6) No prompt found; gpui's own is the computer approval flow, native-hosts region | engine? | B |
| html_preview host: windowless page to PNG, height and console for the agent | crates/ui/src/browser/preview_host.rs:1 | MISSING | (U25, left) gpui's crates/ui/src/browser/preview_host.rs is a windowless WKWebView (objc2): not movable. zgx needs a core change (a windowless `ui.webview` snapshot to PNG, ReinaMacCredy/zgx crates/zgx-desktop webview) and a host watch of `WatchHtmlPreviewHost` answering `RespondHtmlPreview`: plan U25-M6 | engine? | A |
| Inline browser: live html_render card in the transcript | crates/ui/src/browser/inline.rs:1 | PARTIAL (Mac proof U23-M1) | U23: zgx's own `ui.webview` (WKWebView, WebKitGTK), kept by card id, six at most (the shipping app's MAX_LIVE_PAGES); see Transcript > HTML cards | engine? | A |
| Inline card: armed input, snapshot under chrome, links leave for the browser, crash and unreachable signals | crates/ui/src/browser/inline.rs:40 | PARTIAL (Mac proof Z-M4) | Lane Z: links leave for the browser and a script navigates nothing before it loads (zgx 5ccb0e95 `web:decide_navigation`, app 571925993); the bootstrap and channel in an isolated content world on macOS (zgx 6a52d723 + 2750660e `isolated`, app b3181ae8d + 60a99b25e; Dev 75 Z-M4: the page's world sees no channel, heights and picks still work); left: WebKitGTK's world. U23: new windows leave for the browser; a stored page's link leaves for the browser and the card loads its page again (`on_navigate`, Luau test), an interim for a per-view navigation policy in zgx core (ReinaMacCredy/zgx `crates/zgx-script/src/node.rs` `guarded_web`); a live page's error probes its server. No armed input or snapshots: zgx draws its chrome over the page itself. A stored page's crash isn't signalled | engine? | A |

### Project Actions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Action list per project, cached on switch | crates/ui/src/project_actions.rs:96 | HAVE | apps/zgx/ui/screens/panel/home.luau:313 `actions`, apps/zgx/ui/screens/panel/home.luau:88 `panel_home_actions`, through apps/zgx/ui/screens/panel/home_api.luau:31 to apps/zgx/src/session_home.rs | - | - |
| Live update when zeron.json or the tool changes actions | crates/ui/src/shell/actions_ui.rs:155 | MISSING | apps/zgx/ui/screens/panel/home.luau:349 "Loaded once for a project"; `WatchProjectActions` empty in apps/zgx/src | core? | - |
| Loading, unavailable with Retry | crates/ui/src/project_actions.rs:201 | HAVE | apps/zgx/ui/screens/panel/home.luau:716 `actions_loading`, apps/zgx/ui/screens/panel/home.luau:733 `panel-home-actions-retry` | - | - |
| Hidden on an engine without the call | crates/ui/src/project_actions.rs:262 | HAVE | apps/zgx/ui/screens/panel/home.luau:710 `s.state == "unsupported"`, from apps/zgx/ui/screens/panel/home_api.luau:14 refusing as `unsupported` | - | - |
| Run: one click runs in a terminal tab of its own | crates/ui/src/shell/actions_ui.rs:467 | HAVE | apps/zgx/ui/screens/panel/home.luau:435 `props.open_action`, apps/zgx/ui/screens/panel/terminal.luau:115 `home_api.run_action`; a panel tab, not the drawer | - | - |
| Run status: Running, Done, Failed | crates/ui/src/shell/summary.rs:503 | HAVE | u14: see Sidecar actions | core? | - |
| Setup action label suffix | crates/ui/src/project_actions.rs:225 | HAVE | apps/zgx/ui/screens/panel/home.luau:511 `panel.home.setup_suffix` | - | - |
| Action icon set: Play, Test, Lint, Configure, Build, Debug | crates/ui/src/project_actions.rs:245 | HAVE | apps/zgx/ui/screens/panel/home.luau:90 `ACTION_ICONS` | - | - |
| Hover gear "Edit action" | crates/ui/src/shell/summary.rs:527 | HAVE | apps/zgx/ui/screens/panel/home.luau:520 `panel-home-edit-action` | - | - |
| Import row from zeron.json | crates/ui/src/shell/summary.rs:534 | HAVE | apps/zgx/ui/screens/panel/home.luau:545 `import_row` with `panel.home.import` badge | - | - |
| Project file issue line | crates/ui/src/shell/summary.rs:546 | HAVE | apps/zgx/ui/screens/panel/home.luau:761 `s.snapshot.issue` | - | - |
| Add action | crates/ui/src/shell/summary.rs:555 | HAVE | apps/zgx/ui/screens/panel/home.luau:767 `panel-home-add-action` | - | - |
| Editor dialog: Edit or Add title, Name, Command, Icon | crates/ui/src/shell/actions_ui.rs:628 | HAVE | apps/zgx/ui/screens/panel/home.luau:649 `ds.Dialog`, apps/zgx/ui/screens/panel/home.luau:662 name, apps/zgx/ui/screens/panel/home.luau:663 command, apps/zgx/ui/screens/panel/home.luau:668 icons | - | - |
| Editor: "Run automatically on worktree creation" | crates/ui/src/shell/actions_ui.rs:724 | HAVE | apps/zgx/ui/screens/panel/home.luau:670 `ds.Checkbox { value = setup` | - | - |
| Editor validation: name required, 80 chars, command required, 16384 bytes | crates/ui/src/shell/actions_ui.rs:270 | HAVE | apps/zgx/ui/screens/panel/home.luau:389 to apps/zgx/ui/screens/panel/home.luau:397 | - | - |
| Delete with confirm "Delete action?" | crates/ui/src/shell/actions_ui.rs:588 | HAVE | apps/zgx/ui/screens/panel/home.luau:698 `confirm_delete`, apps/zgx/ui/screens/panel/home_api.luau:41 `delete_action` | - | - |
| Saving state | crates/ui/src/shell/actions_ui.rs:769 | HAVE | apps/zgx/ui/screens/panel/home.luau:657 `panel.home.editor.saving` | - | - |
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


## PR page, Git page, Changes pane, history

Note on transport. zgx's GitHub plugin asks through `gh` on this Mac (`zeron.run("gh", ...)`, `apps/zgx/plugins-builtin/github/gh.luau:154`), not the engine's change request RPC, for every list, detail, diff, and write. Only the per-session PR watch goes through the engine (`WatchCheckoutChangeRequest`, `apps/zgx/src/plugins/github.rs:8`). Consequence: a project or chat whose checkout is on another device has its repository resolved from this Mac's folder (`pulls.luau:523`), and no device can be picked. The plugin layer these depend on is on the engine now (`LIST_PLUGINS`, `SET_BUILTIN_PLUGINS`, crates/rpc/src/lib.rs:686, :831).

### PR board (page and list)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Board as sidebar page with its own route | crates/ui/src/pull_requests.rs:2338 | HAVE | from plugin: apps/zgx/plugins-builtin/github/init.luau:99 `zeron.page { id = "pulls"` real page in sidebar, builds Board | - | C |
| Page title "Pull requests" with open count beside it | crates/ui/src/pull_requests.rs:2437 | HAVE | U27 part 3: plugins-builtin/github/board.luau head: the total beside the title (`.github-board-total`, max of GitHub's count and the rows loaded, gpui's pull_request_count) once the list is GitHub's; Rust `github_s_board_lists_a_project_s_pull_requests_by_filter_and_opens_one`; looks U27-M21 | plugin? | C |
| Refresh button with spinner while refreshing | crates/ui/src/pull_requests.rs:2447 | PARTIAL (Mac proof U27-M21) | U27 part 3: board.luau `refreshing`: the refresh button gives way to a ProgressRing while a refresh or a quiet re-ask is out; not caught by a test (the fake answers at once) | plugin? | C |
| Refresh tooltip with freshness "Loaded Xm ago · Refresh pull requests" | crates/ui/src/pull_requests.rs:2411 | HAVE | U27 part 3: board.luau `loaded_at` (the page's `fetchedAt`), tooltip "Loaded just now · Refresh pull requests" / "Loaded Nm ago · …" worked out as the pointer comes onto it, name "Refresh pull requests"; Rust board test (hover, tooltip text) | plugin? | C |
| Keeps last results on failed refresh and toasts "Showing the last loaded results." | crates/ui/src/pull_requests.rs:2367 | PARTIAL (Mac proof U27-M21) | U27 part 3: board.luau: a quiet refresh refused keeps the rows and toasts "Couldn't refresh pull requests. Showing the last loaded results."; not provable in the fixture (a refresh within 15 s answers from pulls.luau's cache, so the refused gh is never asked) | plugin? | C |
| Stale first page re-asked behind what shows (5 min) and 15 s refresh guard | crates/ui/src/pull_requests.rs:2411 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:253 `old > FRESH_SECONDS`, apps/zgx/plugins-builtin/github/pulls.luau:509 `os.time() - at < 15` | - | C |
| Repository menu trigger (label, tooltip, "Detecting repository…", "Choose repository") | crates/ui/src/pull_requests.rs:1186 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:357 `Dropdown { value = project_value` picks a project and shows found repo as text at :371; picks project, not repository | plugin? | C |
| Repository menu: Projects group with per-row "Finding repository…" | crates/ui/src/pull_requests.rs:1345 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:318 `project_options` lists projects by name with search; no per-row finding state | plugin? | C |
| Repository menu: "Recent repositories" group | crates/ui/src/pull_requests.rs:1442 | MISSING | searched `recent`, `Recent` in plugins-builtin/github: nothing | plugin? | C |
| Repository menu: type owner/repository, Open button, validation toast | crates/ui/src/pull_requests.rs:597 | MISSING | searched `owner/`, `valid_repository` in apps/zgx/plugins-builtin/github/board.luau and apps/zgx/plugins-builtin/github/pulls.luau: only project folders; host validator apps/zgx/src/plugins/github.rs:198 is unused by the board | plugin? | C |
| Device switcher chip and "Desktop devices" menu (This device, Offline) | crates/ui/src/pull_requests.rs:1950 | MISSING | searched `device`, `Desktop` in apps/zgx/plugins-builtin/github/board.luau and apps/zgx/plugins-builtin/github/pulls.luau: nothing; gh runs on this Mac (apps/zgx/plugins-builtin/github/pulls.luau:280 `Its folder on this Mac`). Changes the verdict: gh direct cannot reach another device | core? | C |
| Filter tray Authored, Reviewing, All with fade | crates/ui/src/pull_requests.rs:2498 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:392 `Tabs {` over FILTER_KEYS, apps/zgx/plugins-builtin/github/pulls.luau:469 `author:@me` and :471 `review-requested:@me` | - | C |
| Search field with magnifier, placeholder, clear button | crates/ui/src/pull_requests.rs:579 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:412 `SearchField { value = query`; apps/zgx/ui/ds/search_field.luau:70 `clearable = true` | - | C |
| "N of M pull requests" line while searching | crates/ui/src/pull_requests.rs:2712 | HAVE | U27 part 3: board.luau foot: while searching "{shown} of {total} pull requests" (matched of loaded, gpui's), else GitHub's shown of total; Rust board test ("1 of 3 pull requests"); falsified | plugin? | C |
| Sort menu: Recently updated, Least recently updated, Newest, Oldest, Largest, Smallest | crates/ui/src/pull_requests.rs:1564 | MISSING | searched `sort`, `Sort` in plugin: only fixed `sort:updated-desc` at apps/zgx/plugins-builtin/github/pulls.luau:467 | plugin? | C |
| Needs you toggle pill | crates/ui/src/pull_requests.rs:2630 | MISSING | searched `needs`, `Needs` in plugins-builtin/github: nothing | plugin? | C |
| Starred toggle pill | crates/ui/src/pull_requests.rs:2637 | MISSING | searched `star`, `Star`: only `start`; no stars setting in plugin | plugin? | C |
| Star button on each row (Star or Unstar, tooltip, saved setting) | crates/ui/src/pull_requests.rs:131 | MISSING | same search as above; `pull_request_stars` absent from apps/zgx | plugin? | C |
| Groups: Needs attention, Awaiting review, Approved, Drafts | crates/ui/src/pull_requests.rs:3035 | MISSING | apps/zgx/plugins-builtin/github/board.luau:454 flat `for _, item in items:peek()`; searched `group`, `attention`, `Awaiting` in plugin: nothing | plugin? | C |
| Group header: chevron rotates, label, count, collapse, aria expanded | crates/ui/src/pull_requests.rs:3070 | MISSING | no groups (row above) | plugin? | C |
| Row glyph by draft state, colored by tone | crates/ui/src/pull_requests.rs:3378 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:173 `Badge.PullRequest { state = (if item.isDraft` glyph in badge at row end; no tone from CI or blockers | plugin? | C |
| Row title with full title tooltip | crates/ui/src/pull_requests.rs:3373 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:155 `FadeText { item.title` shows and fades; no tooltip with full title | plugin? | C |
| Row author avatar and name, "Unknown author" | crates/ui/src/pull_requests.rs:3399 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:170 `people.face(who(login, ...), 16)`, name at :171; no-author wording differs (blank) | - | C |
| Row list badge (number, state) | crates/ui/src/pull_requests.rs:3418 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:173 `Badge.PullRequest` with number | - | C |
| Row CI text with short head SHA | crates/ui/src/pull_requests.rs:3460 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:91 CI word in status line; no short SHA | plugin? | C |
| Row CI tooltip: state, full commit, what is missing, "Next: action" | crates/ui/src/pull_requests.rs:3438 | MISSING | searched `Next`, `missing`, `assess` in apps/zgx/plugins-builtin/github/board.luau: nothing; assessment lives in `zeron_proto::change_request_assessment` | plugin? | C |
| Row status text (Draft, Changes requested, Merge conflicts, Approved) | crates/ui/src/pull_requests.rs:3473 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:77 `local function status(item: Item)` same words | - | C |
| Row diff stats +N -N with exact tooltip | crates/ui/src/pull_requests.rs:3487 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:156 `Badge.DiffStat`; no "N additions, N deletions" tooltip | plugin? | C |
| Row date (compact relative, "Opened" variant) with exact date tooltip | crates/ui/src/pull_requests.rs:3193 | MISSING | searched `updatedAt`, `createdAt`, `ago` in apps/zgx/plugins-builtin/github/board.luau: `age` used only for re-ask; no date on a row | plugin? | C |
| Row layouts by width: Narrow, Compact, Wide | crates/ui/src/pull_requests.rs:3102 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:71 `NARROW = 640` tightens gutters only; rows have one layout | plugin? | C |
| Wide window split: list beside detail, slide tween, divider | crates/ui/src/pull_requests.rs:2880 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:427 `props.panel.open_tab` opens in the page's panel (resizable right pane) with tab; no slide tween or own list row form | plugin? | C |
| Compact list row in split (title, author and number, accent bar when selected) | crates/ui/src/pull_requests.rs:3247 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:188 `selected = props.chosen` selection wash on the same row; no accent bar, no compact form | plugin? | C |
| Up and Down arrows step PR in split list; Esc parks focus | crates/ui/src/pull_requests.rs:2898 | MISSING | searched `on_key`, `arrow` in apps/zgx/plugins-builtin/github/board.luau: nothing (ListRow click only) | plugin? | C |
| Virtualized board list keeping place across rebuilds | crates/ui/src/pull_requests.rs:2779 | MISSING | apps/zgx/plugins-builtin/github/board.luau:473 plain `ui.column` of rows, no `ui.list` | plugin? | C |
| Board skeleton during first load | crates/ui/src/pull_request_skeleton.rs:31 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:491 `skeleton.Row { lead = 24` four rows in a card | - | C |
| Load more with remaining count, "Loading more…", "Try again" | crates/ui/src/pull_requests.rs:1901 | HAVE | U27 part 3: board.luau `more_state`: "Load N more" (what's left, a page of 30 at most), "Loading more…" while asked (disabled), "Try again" when refused with the list kept; Rust board test (refused page: rows stay, Try again, then the page) | plugin? | C |
| Empty: "Choose a repository" with Choose repository action | crates/ui/src/pull_requests.rs:2125 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:495 `norepo` and :482 `idle` empty states, no action button | plugin? | C |
| Empty: "Ready when you are" with Load pull requests action | crates/ui/src/pull_requests.rs:2129 | MISSING | apps/zgx/plugins-builtin/github/board.luau loads as soon as a project is chosen; no such state. Likely no port needed | plugin? | C |
| Empty per filter (Authored, Reviewing, All) with "Show all pull requests" action | crates/ui/src/pull_requests.rs:2134 | HAVE | U27 part 3: board.luau empty state's action "Show all pull requests" (filter All, search cleared) on Authored and Reviewing; the same action as no results, tested there (Rust board test) | plugin? | C |
| No results (search or view) with Show all action | crates/ui/src/pull_requests.rs:2746 | HAVE | U27 part 3: board.luau: "Show all pull requests" on the no-match state clears the search and picks All; Rust board test (click, rows back, a search without author:@me asked) | plugin? | C |
| Errors by kind: gh missing, sign in, rate limit, load failure, device offline, update Zeron on device, Try again | crates/proto/src/pull_request/board.rs:279 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:502 `banner.Callout` with raw reason and Try again; apps/zgx/plugins-builtin/github/gh.luau:66 `plain(why)` rewords some; no device kinds | plugin? | C |
| "Could not detect repository" toasts and detection timeout | crates/ui/src/pull_requests.rs:803 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/board.luau:291 falls to `norepo` empty state, no timeout word | plugin? | C |
| Board state kept: project and filter between runs | crates/ui/src/pull_requests.rs:233 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:202 `zeron.store("board", { project = nil` | - | C |
| Scrollbar rail and edge fade on list | crates/ui/src/pull_requests.rs:2763 | HAVE | from plugin: apps/zgx/plugins-builtin/github/board.luau:568 `ui.scroll { fade = { 16, 16 }, fade_overflow = true` | - | C |
| Bottom page dock: Pull requests or Git segmented control with count | crates/ui/src/pull_requests/git.rs:4708 | MISSING | searched `PageTab`, `Pull requests or Git`: board page has no Git tab; Git lives in a chat's panel | plugin? | C |

Not present in gpui, listed so nobody looks: kanban columns and card drag. `rg 'drag'` on pull_requests.rs hits only the scrollbar rail (:2278, :2324); the board is grouped rows.

### PR detail: frame, header, navigation

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Detail opens as full page or split, per setting | crates/ui/src/shell.rs:17463 | PARTIAL | from plugin: viewer in a panel tab, apps/zgx/plugins-builtin/github/init.luau:94 `zeron.tab("github-pr"`; no full-page route | plugin? | C |
| Setting "Open pull requests in" (Native, Browser tab, External) actually routes the click | crates/ui/src/shell.rs:5977 | PARTIAL | apps/zgx/ui/screens/settings/prefs.luau:40 `M.pull_requests = ui.persist("settings_pull_requests", "native")` drawn in Settings; `rg` finds no reader outside settings: plugin always opens a tab | plugin?/core? | C |
| PR link clicked in chat opens native detail or Browser tab | crates/ui/src/shell.rs:5964 | MISSING | searched `/pull/`, `pull_link`, `github.com` in ui/screens, apps/zgx/ui/ds/links.luau, apps/zgx/ui/ds/markdown.luau: no route; links go out by the normal link path | core? | C |
| Titlebar: title line "Pull request N: title" | crates/ui/src/pull_request_detail.rs:681 | PARTIAL | from plugin: tab title only, apps/zgx/plugins-builtin/github/init.luau:52 `now.title`, number when no title; no titlebar string in zgx | plugin? | C |
| Titlebar action: Refresh pull request | crates/ui/src/pull_request_detail.rs:739 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1970 `icon = "refresh"`, on_click refresh | - | C |
| Titlebar action: Copy link with "Link copied" check | crates/ui/src/pull_request_detail.rs:750 | HAVE | U27 part 3: plugins-builtin/github/viewer.luau header actions: Copy link (copy glyph) writes the pull request's URL, then "Link copied" with a check for 1.5 s (gpui's `pr-copy-url`); Rust `github_s_viewer_merges_closes_and_reviews_a_pull_request` (clipboard, label); zgx has no titlebar string, so it sits in the header's actions | plugin? | C |
| Titlebar action: Open in default browser | crates/ui/src/pull_request_detail.rs:773 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1978 `icon = "arrow-up-right"`, `zeron.open_url(d.url or url)` | - | C |
| Titlebar action: Close pull request (dismiss view) | crates/ui/src/pull_request_detail.rs:782 | HAVE | apps/zgx/ui/screens/panel/init.luau:28 `click or × closes it`, Cmd+W at :30; the PR is a panel tab | - | C |
| Header title wraps, 20pt | crates/ui/src/pull_request_detail.rs:1692 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2013 `git.header({ ... title = d.title` | - | C |
| Header meta: avatar, author, "Deleted account" | crates/ui/src/pull_request_detail.rs:1722 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2017 `author = who(d.author)`; missing author reads "someone", not "Deleted account" | plugin? | C |
| Header meta: repository item | crates/ui/src/pull_request_detail.rs:1734 | MISSING | apps/zgx/ui/ds/git.luau:103 header has state, number, title, author, opened, branch, base, stats; searched `repository` in viewer page(): not passed | plugin? | C |
| Header meta: number item | crates/ui/src/pull_request_detail.rs:1739 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2015 `number = d.number` | - | C |
| Header meta: "Loaded Xm ago" | crates/ui/src/pull_request_detail.rs:1750 | MISSING | searched `Loaded`, `fetched` in apps/zgx/plugins-builtin/github/viewer.luau: none; viewer shows `opened` age instead (:2018) | plugin? | C |
| Section pill dock: Summary, Code, Activity with slide | crates/ui/src/pull_request_detail.rs:1052 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2034 `git.tabs` same three with counts, as top tabs under the header; not a floating dock | plugin? | C |
| Pill: number and Back to pull requests | crates/ui/src/pull_request_detail.rs:1358 | MISSING | panel tab, no back affordance; searched `Back to`, `pill` in github plugin: none. Not needed in tab model | plugin? | C |
| Show or Hide pull request tabs chevron on the pill | crates/ui/src/pull_request_detail.rs:1405 | MISSING | searched `Hide pull`, `Show pull` in plugin: none | plugin? | C |
| Digit keys 1-3 select tab | crates/ui/src/shell/pr_chat.rs:151 | MISSING | searched `on_key` in github plugin: only apps/zgx/plugins-builtin/github/viewer.luau:376 (a details fold) | plugin? | C |
| Esc closes the PR when focus is parked | crates/ui/src/shell/pr_chat.rs:216 | MISSING | no key handler (above) | plugin? | C |
| Cmd or Ctrl+C copies selected description text | crates/ui/src/pull_request_detail.rs:2552 | UNSURE | apps/zgx/ui/ds/markdown.luau:29 says text is selectable through whatever holds it; need a drag-select in a running PR tab to settle | plugin? | C |
| Load failure with Try again | crates/ui/src/pull_request_detail.rs:1885 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2111 `title = T.s("viewer.failed_title")`, :2116 try again | - | C |
| Summary skeleton while loading (fields, Current assessment, Checks, Hand off, Verification, Checkout) | crates/ui/src/pull_request_skeleton.rs:151 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2101 `progress.ProgressRing` and "loading" words, no skeleton | plugin? | C |
| Cached detail shows at once, refresh behind, 5 min | crates/ui/src/pull_request_detail.rs:847 | HAVE | from plugin: apps/zgx/plugins-builtin/github/pulls.luau:288 `gh.cached(key, ...)` with FRESH_SECONDS | - | C |
| Device-aware load ("Connect to your device to load this pull request") | crates/ui/src/pull_request_detail.rs:847 | MISSING | from plugin: gh on this Mac only, apps/zgx/plugins-builtin/github/pulls.luau:270 `gh.graphql(DETAIL`; no device. Changes the verdict: engine RPC `GetChangeRequest` would resolve per device (apps/zgx/src/plugins/github.rs:113) | core? | C |

### PR detail: Summary

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Field row Status chip (Open, Draft, Merged, Closed tones) | crates/ui/src/pull_request_detail.rs:1924 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2014 `state = state_of(d)` in header badge | - | C |
| Field row Review chip, "No review decision" | crates/ui/src/pull_request_detail.rs:1934 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2010 `Badge.Review { state = review_of(d)` | - | C |
| Field row Branch | crates/ui/src/pull_request_detail.rs:1944 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2019 `branch = d.headRefName`, :2020 base | - | C |
| Field row Changes (+N -N) | crates/ui/src/pull_request_detail.rs:1950 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:2021 `added = d.additions or 0` | - | C |
| Labels row: colored chips, "None" | crates/ui/src/pull_request_actions.rs:577 | MISSING | searched `labels`, `Labels` in github plugin: no label data or draw (viewer `label` hits are control labels) | plugin? | C |
| Change labels picker: search, checkmarks, "no labels", "more than listed", triage-access tooltip, toasts | crates/ui/src/pull_request_actions.rs:598 | MISSING | same search; no `addLabels` mutation in apps/zgx/plugins-builtin/github/pulls.luau | plugin? | C |
| Reviewers row (people, teams, requested) | crates/ui/src/pull_request_actions.rs:579 | MISSING | searched `reviewRequests`, `Reviewer`, `requested`: apps/zgx/plugins-builtin/github/viewer.luau:1429 lists past verdicts only, no requested list | plugin? | C |
| Request a review picker: search people with access, withdraw, write-access tooltip, toasts | crates/ui/src/pull_request_actions.rs:605 | MISSING | same search; no `requestReviews` mutation in apps/zgx/plugins-builtin/github/pulls.luau | plugin? | C |
| Checks card: toggle with count and rollup chip, expand | crates/ui/src/pull_request_detail.rs:1981 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1731 `git.checks_block { list = list, open = checks_open` ; failing puts it first (:1750) | - | C |
| Check row: name, status chip, link opens details | crates/ui/src/pull_request_detail.rs:2064 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:200 `checks_of`, :213 `zeron.open_url(link)` | - | C |
| Checks empty copy | crates/ui/src/pull_request_detail.rs:2025 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1735 `checks.none_body` or `unavailable_body` | - | C |
| Current assessment card: blockers, "No blockers reported", "Assessment incomplete" | crates/ui/src/pull_request_detail.rs:2113 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1480 `standing(d)` says draft, conflicts, behind, why not yet, ready; inside merge section, not as assessment with missing-data list | plugin? | C |
| Assessment: "Next: action" line | crates/ui/src/pull_request_detail.rs:2137 | MISSING | searched `Next`, `Fix failing`, `Address requested`: none in plugin | plugin? | C |
| Assessment: commit chip "Commit abc1234" with tooltip | crates/ui/src/pull_request_detail.rs:2150 | MISSING | searched `headRefOid` in viewer draw: only used for asks | plugin? | C |
| Description rendered markdown, "No description provided." | crates/ui/src/pull_request_detail.rs:2194 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1744 `prose(body, ...)` else `viewer.no_description` | - | C |
| Description media: images load through allowed hosts, placeholders, "Loading image…", "Image unavailable here" | crates/ui/src/pull_request_media.rs:337 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:252 `picture(src)`, apps/zgx/plugins-builtin/github/html.luau parses HTML, ds lightbox; "network" grant; no unavailable-host wording read | plugin? | C |
| HTML in descriptions converted (img, details) | crates/ui/src/pull_request_media.rs:68 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:352 details fold, apps/zgx/plugins-builtin/github/html.luau | - | C |
| Image lightbox, Escape closes, retry opens in browser | crates/ui/src/pull_request_interactions.rs:467 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:332 `Lightbox.open` and :2192 `Lightbox.Host()`; no "Couldn't load image, click to open in browser" fallback read | plugin? | C |
| Avatars from GitHub with fallback | crates/ui/src/pull_request_media.rs:523 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:137 `who(author)`, gradient via people | - | C |
| Hand off to an agent card: Review, Address feedback, Fix checks, Resolve conflicts | crates/ui/src/pull_request_handoff.rs:103 | MISSING | searched `Hand off`, `handoff` in github plugin: none. pull_request_handoff prompts live in zeron_proto | plugin? | C |
| Handoff: "Finding a checkout…", no-checkout error, Add project action | crates/ui/src/pull_request_handoff.rs:148 | MISSING | as above | plugin? | C |
| Handoff opens new session with prompt ready | crates/ui/src/pull_request_handoff.rs:59 | MISSING | as above | plugin? | C |
| Verification block (commands to run) | crates/ui/src/pull_request_handoff.rs:214 | MISSING | searched `Verification` in plugin: none | plugin? | C |
| Checkout block with Copy checkout command | crates/ui/src/pull_request_handoff.rs:253 | HAVE | U27 part 3: viewer.luau Summary's last section "Checkout": `gh pr checkout N --repo owner/name` (proto checkout_command) and Copy checkout command (clipboard, toast); Rust viewer merge test (text, clipboard); looks U27-M22 (not mono yet) | plugin? | C |

### PR detail: merge, approve, comment

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Merge card: title, "Into base once you confirm." | crates/ui/src/pull_request_actions.rs:257 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1635 `viewer.merge.title` section, :1561 ready words | - | C |
| Merge method chooser, allowed methods only | crates/ui/src/pull_request_actions.rs:216 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1643 options, :1664 `RadioGroup { value = method` | - | C |
| Merge button with "Merging…", blocked on conflicts | crates/ui/src/pull_request_actions.rs:283 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1683 `viewer.merge.merging`, :1511 conflicts row | - | C |
| Merge confirm dialog with Cancel and Escape | crates/ui/src/pull_request_actions.rs:299 | HAVE | U27 part 3: viewer.luau merge button opens ds Dialog "Merge pull request?", "This merges #N into base using squash." (proto merge_confirm), its confirm the method's label; Escape and Cancel leave it; Rust viewer merge test (nothing merged before the confirm, Escape, then confirm merges); falsified | plugin? | C |
| Permission gating (`can_write`, methods from controls) | crates/ui/src/pull_request_actions.rs:198 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1472 `may_write(d)` | - | C |
| Review trigger button "Review" or "Reviewing…" with menu | crates/ui/src/pull_request_actions.rs:983 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:535 and :546 Request changes and Approve as flat buttons beside Comment; no menu | plugin? | C |
| Review: Approve | crates/ui/src/pull_request_actions.rs:1052 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1774 `gh.review(d.id or "", event, body)`, label at :546 | - | C |
| Review: Request changes needs text, tooltip "Write a summary in the box first" | crates/ui/src/pull_request_actions.rs:1055 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:532 `Asking for changes needs words`, :535 | - | C |
| Review: Comment as review | crates/ui/src/pull_request_actions.rs:1058 | MISSING | apps/zgx/plugins-builtin/github/pulls.luau:439 accepts COMMENT, viewer only offers approve and changes plus plain comment | plugin? | C |
| Review menu note: own PR gets comment review only | crates/ui/src/pull_request_actions.rs:1099 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1767 `not d.viewerDidAuthor` hides verdicts; no note | plugin? | C |
| Review length limit and empty-summary toast | crates/ui/src/pull_request_actions.rs:948 | PARTIAL | from plugin: empties disable; no 60,000 byte check in viewer (`rg 60` none) | plugin? | C |
| Action toasts: merged, approved, changes requested, couldn't | crates/ui/src/pull_request_actions.rs:176 | PARTIAL | U27 part 3: viewer.luau toasts "Pull request merged", "Pull request approved", "Changes requested", "Review submitted" on success (merged and approved in the Rust viewer merge test); a refusal stays in zgx's banner where it was asked (one door), not a toast | plugin? | C |
| Comment composer floating at bottom of Activity | crates/ui/src/pull_request_interactions.rs:238 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:574 `TextArea` in CommentBox inline in Summary and Activity (not docked) | plugin? | C |
| Comment placeholder "Type @ to mention someone", mention popup, avatars, arrow keys, accept | crates/ui/src/pull_request_interactions.rs:307 | MISSING | searched `mention`, `Mention` in apps/zgx/plugins-builtin/github/viewer.luau: none | plugin? | C |
| Comment draft kept per PR across reopen, in-flight survives closing view, failure returns draft | crates/ui/src/pull_request_interactions.rs:229 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:499 failure restores body; draft `ui.use_state("")` at :490 lost on close | plugin? | C |
| "Posting comment" line and Send tooltip | crates/ui/src/pull_request_interactions.rs:277 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1000 optimistic `send(entry, ...)` holds entry; no words | plugin? | C |

### PR detail: Code tab

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Changed files tree with filter "Find a changed file…", "No matching files" | crates/ui/src/pull_request_code.rs:586 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1312 and apps/zgx/ui/ds/git_changes.luau:794 filter, one level of folder headers that fold (:192); gpui indents a real tree by depth (pull_request_code.rs:641) | template? | C |
| Tree keyboard stepping | crates/ui/src/pull_request_code.rs:600 | MISSING | searched `on_key`, `e.key` in apps/zgx/ui/ds/git_changes.luau and viewer code(): no key handler | template? | C |
| Narrow: "Choose a changed file" popover | crates/ui/src/pull_request_code.rs:802 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1307 narrow list opens the file in place (one list, different form) | - | C |
| Previous file, Next file, "File N of M" | crates/ui/src/pull_request_code.rs:815 | MISSING | searched `Previous`, `File .* of`, `next_file` in viewer and ds git_changes: none | plugin? | C |
| Expand all or Collapse all files | crates/ui/src/pull_request_code.rs:855 | MISSING | searched `Expand all`, `Collapse all`: only per-folder fold in apps/zgx/ui/ds/git_changes.luau:192 | plugin? | C |
| Unified or split toggle | crates/ui/src/pull_request_code.rs:867 | HAVE | apps/zgx/ui/ds/git_changes.luau:779 `ToggleButton { on = props.split or git.prefs.split` used by viewer via Changes.panel | - | C |
| Copy diff | crates/ui/src/pull_request_code.rs:878 | HAVE | U27 part 3: viewer.luau Code tab file menu (secondary click): Copy diff writes GitHub's whole diff (gpui's toolbar button `pr-copy-patch`; zgx has no Code toolbar, so the file's menu); Rust `github_s_viewer_shows_each_file_s_diff_in_code` | plugin? | C |
| Copy path per file | crates/ui/src/pull_request_code.rs:530 | HAVE | U27 part 3: viewer.luau Code tab file menu: Copy path, in both widths' lists; Rust `github_s_viewer_shows_each_file_s_diff_in_code` (clipboard) | plugin? | C |
| Sticky file header in the stream | crates/ui/src/pull_request_code.rs:540 | HAVE | apps/zgx/ui/ds/git_changes.luau:405 `local sticky = ui.computed` used by the list | - | C |
| Virtualized diff rows | crates/ui/src/pull_request_code.rs:895 | HAVE | apps/zgx/ui/ds/git_changes.luau:239 `ui.list` at line grain | - | C |
| Diff skeleton and tree skeleton | crates/ui/src/pull_request_skeleton.rs:293 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1245 `progress.ProgressRing` in foot; no skeleton | plugin? | C |
| Retry diff, "Couldn't load the diff" | crates/ui/src/pull_request_detail.rs:2222 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1249 `viewer.code.failed`, :1250 try again | - | C |
| Too-large diff handling | crates/ui/src/pull_request_code.rs:844 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:89 `MAX_LINES = 2000`, :1253 cut note | - | C |

### PR detail: Activity

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Message rows: avatar, actor, time, body | crates/ui/src/pull_request_detail.rs:2316 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1802 `events_of(d)`, apps/zgx/ui/ds/git.luau:1321 `M.activity` | - | C |
| Empty: "No activity yet", "Comments and reviews will…" | crates/ui/src/pull_request_detail.rs:2284 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1874 `viewer.activity.empty_title` | - | C |
| Banner "Inline review threads are unavailable" | crates/ui/src/pull_request_detail.rs:2252 | MISSING | searched `unavailable` around Activity in viewer: only checks wording | plugin? | C |
| Inline review thread chip: path:line, Resolved, Unresolved, Outdated, Reply | crates/ui/src/pull_request_detail.rs:2381 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1810 outdated and :1813 reply in "where", :762 location; no Resolved or Unresolved word in Activity | plugin? | C |
| Open review comment on GitHub link | crates/ui/src/pull_request_detail.rs:2437 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1824 `where_label`, apps/zgx/ui/ds/git.luau:1219 `where_chip` | - | C |
| Thread Reply action with Reply composer | crates/ui/src/pull_request_actions.rs:1116 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1118 `gh.reply(url, t.id, text)` on Code tab threads; not on Activity rows | - | C |
| Thread Resolve or Unresolve | crates/ui/src/pull_request_actions.rs:1171 | HAVE | from plugin: apps/zgx/plugins-builtin/github/viewer.luau:1139 `gh.resolve(url, t.id, now)`; Code tab | - | C |

### PR chat dock and pr_chat

All searched together: `ask ai`, `pr_chat`, `prchat`, `Open as thread`, `github-pr` chat in apps/zgx: no PR chat of any kind. zgx does have side chats on the wire (`2b543aa53`), so the engine path exists.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Ask AI orb in dock, tooltip "Ask AI  /", unread count, working mark, draft dot | crates/ui/src/pull_request_chat.rs:139 | MISSING | search above | plugin?/core? | C |
| Press / on a PR to open chat | crates/ui/src/shell/pr_chat.rs:125 | MISSING | search above | core? | C |
| Chat sheet over the page with cap height, expand and fold | crates/ui/src/shell/pr_chat.rs:1273 | MISSING | search above | core? | C |
| Header: sessions button "Chat sessions" | crates/ui/src/shell/pr_chat.rs:1323 | MISSING | search above | core? | C |
| Sessions menu: rows with title, detail, live state, "New chat" draft row "Not sent yet" | crates/ui/src/shell/pr_chat.rs:1490 | MISSING | search above | core? | C |
| Header status "Nd left" or "expired" | crates/ui/src/shell/pr_chat.rs:534 | MISSING | search above | core? | C |
| Header: New chat button | crates/ui/src/shell/pr_chat.rs:1357 | MISSING | search above | core? | C |
| Header: Open as thread (promote) | crates/ui/src/shell/pr_chat.rs:1363 | MISSING | search above | core? | C |
| Header: Fold chat | crates/ui/src/shell/pr_chat.rs:1374 | MISSING | search above | core? | C |
| Context chips on composer (PR context, removable) | crates/ui/src/shell/pr_chat.rs:880 | MISSING | search above | core? | C |
| Continue pills with suggested prompts (sparkle) | crates/ui/src/shell/pr_chat.rs:1620 | MISSING | search above | core? | C |
| "back to previous" divider and day labels (Today, Yesterday) | crates/ui/src/shell/pr_chat.rs:1457 | MISSING | search above | core? | C |
| Resumes newest session per PR, idle expiry, retarget on PR change, parks on leave | crates/ui/src/shell/pr_chat.rs:245 | MISSING | search above | core? | C |
| Chat mint on project with checkout and any permission | crates/ui/src/shell/pr_chat.rs:763 | MISSING | search above | core? | C |

### PR badges elsewhere and change_requests surfaces

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Sidebar row badge: glyph, number, state color, click opens (normal, compact and child rows) | crates/ui/src/shell.rs:13792, :13932, :14639 | HAVE | from plugin: apps/zgx/plugins-builtin/github/init.luau:32 `at = ".session-title"`, apps/zgx/plugins-builtin/github/badge.luau:45 `Badge.PullRequest { state` | - | C |
| Badge hover tooltip card "PR #N · State" and title | crates/ui/src/change_requests.rs:67 | PARTIAL | from plugin: apps/zgx/plugins-builtin/github/badge.luau:9 "No tooltip, on purpose"; state and title in the session hover card (apps/zgx/plugins-builtin/github/card_row.luau:50) | template? | C |
| Setting: show PR on sidebar rows | crates/ui/src/shell.rs:4250 | MISSING | searched `show_pull`, `sidebar.*pull` in ui and plugin: none (plugin can be turned off whole) | plugin? | C |
| Right pane details row with PR badge | crates/ui/src/files/sections.rs:1102 | HAVE | from plugin: apps/zgx/plugins-builtin/github/init.luau:90 `slot:zeron.panel.details`, apps/zgx/plugins-builtin/github/panel_row.luau:61, checks badge at :90 | - | C |
| Title bar tab with PR or work-tree badge | crates/ui/src/shell/tabs.rs:1859 | MISSING | searched `.session-tab`, `tab` places in github plugin: only sidebar, card, panel, git slot places | plugin? | C |
| Composer branch chip with PR badge or work tree | crates/ui/src/pickers.rs:6363 | MISSING | searched `composer`, `branch` places in github plugin: none; apps/zgx/ui/ds/composer_dock.luau has no PR | plugin? | C |
| Per-session PR watch by cwd, branch, device | crates/ui/src/change_requests.rs:364 | HAVE | apps/zgx/src/plugins/github.rs:17 `watch_params`, :8 `WatchCheckoutChangeRequest` | - | C |
| Watch on old device marked unsupported | crates/ui/src/change_requests.rs:268 | PARTIAL | apps/zgx/src/plugins/github.rs:49 `Retry` backs off and retries; no per-device unsupported state read | core? | C |
| Conversation branch rule (source branch first) | crates/ui/src/change_requests.rs:420 | HAVE | apps/zgx/src/plugins/github.rs:23 `session["source_branch"]` before `branch` | - | C |
| PR chip in History rows, click opens | crates/ui/src/history.rs:3777 | HAVE | from plugin: apps/zgx/plugins-builtin/github/git_history.luau:8 `git.commit` slot; apps/zgx/plugins-builtin/git/history.luau:603 `zeron.slot("commit"` | - | C |

### Git page: frame and toolbar

zgx has no Git page. Git is two chat panel tabs (Changes, History) plus a commit tab, from plugin. Each row below says what the panel tabs do instead. Git work runs in a plugin service on the checkout's device with that device's `git` (`git/service.luau`, `repo.luau:197 zeron.service(device):call`), so devices are reachable, unlike the GitHub plugin.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Git tab in the PR route, chat-style column, page dock "PRs" and "Git" | crates/ui/src/pull_requests/git.rs:4600 | MISSING | searched `PageTab`, `pages` in git plugin: apps/zgx/plugins-builtin/github/init.luau:30 only `zeron.tab(Repo.KINDS.changes`; a `zeron.page` could host it, but the model needs a session (apps/zgx/plugins-builtin/git/view.luau:346 `tab.no_session_title`) | plugin? | C |
| Git works without a chat, per project | crates/ui/src/pull_requests/git.rs:4650 | MISSING | apps/zgx/plugins-builtin/git/view.luau:346 empty state "No chat here. Git shows a chat's checkout." | plugin? | C |
| Project and repository menu on Git toolbar | crates/ui/src/pull_requests/git.rs:4838 | MISSING | follows the chat, no picker; searched `project` in apps/zgx/plugins-builtin/git/view.luau: none | plugin? | C |
| Device switcher on Git toolbar | crates/ui/src/pull_requests/git.rs:4839 | MISSING | device is the chat's: apps/zgx/plugins-builtin/git/repo.luau:197; no switch | plugin? | C |
| Empty "Pick a project" | crates/ui/src/pull_requests/git.rs:1644 | MISSING | no page, so no such state (see above) | plugin? | C |
| Checkout menu: Main checkout, Agent worktrees, "No agent worktrees in this project", detached label | crates/ui/src/pull_requests/git.rs:1778 | MISSING | searched `worktree`, `Worktree` in git plugin: comments only; chat decides checkout | plugin? | C |
| Pull chip | crates/ui/src/pull_requests/git.rs:1876 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:130 `zeron.s("pull.button"`, apps/zgx/plugins-builtin/git/view.luau:327 in ⋯ | - | C |
| Push chip with ahead count | crates/ui/src/pull_requests/git.rs:1885 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:154 `zeron.s("push.button"`, Publish branch at :152 | - | C |
| Sync menu: "Pushing branch…", "Pulling up into branch…", Push confirm, Close | crates/ui/src/pull_requests/git.rs:1904 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/changes.luau:698 `push.pushing` progress in dock; no confirm before push, no pull progress menu | plugin? | C |
| Compact toolbar under 760 pt | crates/ui/src/pull_requests/git.rs:1882 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:28 width split, apps/zgx/plugins-builtin/git/changes.luau:56 `props.wide` | - | C |
| Agent busy banner, three policies (Safe actions only, Read-only, Allow everything) | crates/ui/src/pull_requests/git.rs:4254 | MISSING | U27 part 3 left: the plugin could read its session's status ("working") and a choice setting, but zgx's plugin settings page draws a manifest's labels in English only (ui/screens/plugins/settings.luau `label_of`), so the policy would not read in zh-Hans; not built | plugin? | C |
| Reasons a checkout or cherry-pick waits ("An agent is running…", "Commit or stash…") | crates/ui/src/pull_requests/git.rs:1099 | PARTIAL | from plugin: en.json `code.dirty` after the fact for a branch switch; agent reason absent | plugin? | C |
| Commit orb in dock: count, draft dot, tooltip "Commit  c", c key opens | crates/ui/src/pull_requests/git.rs:4749 | MISSING | commit box is always there at Changes foot, apps/zgx/plugins-builtin/git/changes.luau:782; searched `orb`, key `c`: only panel-home letter C opens Changes (apps/zgx/plugins-builtin/git/init.luau:68) | plugin? | C |
| Esc dismisses overlay first | crates/ui/src/pull_requests/git.rs:4537 | MISSING | no key handling in apps/zgx/plugins-builtin/git/view.luau; ds menus close themselves | plugin? | C |
| Toasts: Checked out, Created branch, Cherry-picked, Committed | crates/ui/src/pull_requests/git.rs:1313 | PARTIAL | U27 part 3: plugins-builtin/git: "Committed abc1234 to branch" (changes.luau, the service's sha), "Checked out main." and "Created x and checked it out." (view.luau); Rust `git_commits_and_pushes_and_a_refused_push_pulls_first` (commit, checkout); no cherry-pick in zgx's Git to toast | plugin? | C |

### Git page: commit composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Working tree header, "Reading the working tree…", "Could not read" | crates/ui/src/pull_requests/git.rs:2456 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:444 `tab.asking`, :460 try again | - | C |
| "Partial snapshot: only the first files are listed." | crates/ui/src/pull_requests/git.rs:2562 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:510 `changes.partial` | - | C |
| Staged and Changes sections with counts and empties | crates/ui/src/pull_requests/git.rs:2572 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/changes.luau:255 one list with a checkbox per file; no two sections | template? | C |
| Stage all, Unstage all | crates/ui/src/pull_requests/git.rs:2016 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:284 `stage_all = Checkbox`, apps/zgx/plugins-builtin/git/service.luau:788 stage, :800 unstage | - | C |
| File row: status, path, stage or unstage with tooltip | crates/ui/src/pull_requests/git.rs:2123 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:255 `box(f)`, menu at :337 | - | C |
| File row: Discard with tooltip, inline confirm (Delete for untracked) | crates/ui/src/pull_requests/git.rs:2188 | PARTIAL | U27 part 3: changes.luau discard dialog for one untracked file: "Delete history.md?", "It is untracked, so this can't be undone.", Delete (gpui's words); Rust `git_stages_and_discards_after_asking`; zgx asks in a dialog, not gpui's inline confirm under the row | plugin? | C |
| Discard all | crates/ui/src/changes.rs:3879 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:330 `more.discard_all` then dialog :824 | - | C |
| File row click opens inline diff with Staged or Unstaged tag | crates/ui/src/pull_requests/git.rs:2645 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:298 `lines_of`, opens in place when narrow, beside when wide | - | C |
| Commit message box, Cmd+Enter | crates/ui/src/pull_requests/git.rs:3293 | HAVE | U27 part 3: changes.luau commit TextArea `on_submit` (⌘↵) commits as the button would, refused while it couldn't; Rust `git_commits_and_pushes_and_a_refused_push_pulls_first`; falsified | plugin? | C |
| Generate commit message: Write with AI, Rewrite, "Writing… Esc to stop" | crates/ui/src/pull_requests/git.rs:3015 | MISSING | U27 part 3 left: GenerateCommitMessage (engine RPC, a model run) needs a plugin permission the engine doesn't know (crates/engine/src/plugins/manifest.rs KNOWN_PERMISSIONS, crates/** off limits) or a model run behind an unrelated permission; not built | core? | C |
| "Written by model · ..." note; error "Could not write a message"; "model picked above is for this commit only" | crates/ui/src/pull_requests/git.rs:3339 | MISSING | U27 part 3 left: with Write with AI (row above) | core? | C |
| Instruction and default model button to Settings | crates/ui/src/pull_requests/git.rs:3089 | MISSING | U27 part 3 left: with Write with AI and Settings > Source control | core? | C |
| Commit kind menu: Commit, Amend, Commit all; More commit options | crates/ui/src/pull_requests/git.rs:3185 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/changes.luau:761 `commit.amend`, :754 `commit.and_push` (extra); Commit all absent | plugin? | C |
| "Stage files first" disabled tooltip | crates/ui/src/pull_requests/git.rs:3071 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/changes.luau:749 disabled state; failure copy en.json `code.nothing_staged`; no tooltip | plugin? | C |
| Button label "Commit N files", "Committing…" | crates/ui/src/pull_requests/git.rs:3005 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:660 `commit.files` | - | C |
| Stash button | crates/ui/src/pull_requests/git.rs:2738 | MISSING | searched `stash`, `Stash` in git plugin: only `--autostash` on pull (apps/zgx/plugins-builtin/git/service.luau:931) | plugin? | C |
| Stash menu: Stash all (N files), Stashed list, Pop, Delete, delete confirm, "No stashes" | crates/ui/src/pull_requests/git.rs:2789 | MISSING | as above | plugin? | C |
| Pop conflict note ("The stash is kept") | crates/ui/src/pull_requests/git.rs:330 | MISSING | as above | plugin? | C |
| Cherry-pick banner with Abort cherry-pick | crates/ui/src/pull_requests/git.rs:3378 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/changes.luau:215 `state.cherry_pick` notice with commit-to-finish words; no Abort | plugin? | C |

### Git page: commit panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Commit panel beside graph, or full width when compact, "Back to history" | crates/ui/src/pull_requests/git.rs:3433 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:685 `CommitDetail`, :744 `history.back` when narrow | - | C |
| Panel resize handle with persisted width | crates/ui/src/pull_requests/git.rs:3515 | MISSING | searched `resize_handle`, `Splitter`, `cursor` in apps/zgx/plugins-builtin/git/history.luau: `on_resize` only measures; panel tab itself resizes | plugin? | C |
| Close the commit button | crates/ui/src/pull_requests/git.rs:3478 | PARTIAL | from plugin: commit opens as its own tab too (apps/zgx/plugins-builtin/git/repo.luau:614); wide list has no × in CommitDetail | plugin? | C |
| Virtualized commit file list | crates/ui/src/pull_requests/git.rs:192 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:907 `Changes` list, apps/zgx/ui/ds/git_changes.luau:239 | - | C |
| Sticky commit file header | crates/ui/src/pull_requests/git.rs:3580 | HAVE | apps/zgx/ui/ds/git_changes.luau:405 `sticky` | - | C |
| Header: subject, Author, Date, Parents | crates/ui/src/pull_requests/git.rs:3961 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:747 subject, :812 committer, :837 parents, :713 open parent | - | C |
| Copy SHA with Copied | crates/ui/src/pull_requests/git.rs:4003 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:644 `sha_chip`, :672 copied | - | C |
| Open diff or Fold diff | crates/ui/src/pull_requests/git.rs:4012 | MISSING | searched `Fold diff`, `Open diff`: files open one by one | plugin? | C |
| Cherry-pick with confirm | crates/ui/src/pull_requests/git.rs:3990 | MISSING | searched `cherry` in apps/zgx/plugins-builtin/git/history.luau, apps/zgx/plugins-builtin/git/service.luau: only state reading at apps/zgx/plugins-builtin/git/service.luau:377 | plugin? | C |
| "Merge commits cannot be cherry-picked here." | crates/ui/src/pull_requests/git.rs:3725 | MISSING | as above | plugin? | C |
| Checkout commit or ref, detached HEAD confirm, "Checked out" state | crates/ui/src/pull_requests/git.rs:3714 | MISSING | searched `Check out`, `detached` in apps/zgx/plugins-builtin/git/history.luau: en.json `code.detached` only as push failure; switch takes a branch (apps/zgx/plugins-builtin/git/view.luau:90) | plugin? | C |
| Branch switcher: switch branch, new branch | crates/ui/src/pull_requests/git.rs:3714 (commit header Checkout), :134 (BranchForm) | HAVE | from plugin, different place: apps/zgx/plugins-builtin/git/view.luau:38 `branch_switcher(m)` chip in the Changes head, search at :111, current tag at :68, New branch dialog at :131 and :144; gpui switches from a commit or ref, zgx from a list | - | C |
| Create branch form: name, Check it out checkbox, Create, Cancel | crates/ui/src/pull_requests/git.rs:3844 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:1446 Dialog, `history.branch_from` always switches; no checkbox | plugin? | C |
| Row states: "Reading the commit…", "No file changes", "Working…" | crates/ui/src/pull_requests/git.rs:3692 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:896 skeleton, :900 `no_files_title` | - | C |
| Diff row notes: Binary, too large, no text, Loading diff | crates/ui/src/pull_requests/git.rs:4486 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:306 binary, :313 cut, :319 loading; history shares | - | C |
| Commit file rows a11y labels, focus | crates/ui/src/pull_requests/git.rs:4083 | PARTIAL | ds/list_row and ds/git_changes roles; row label read, focus order not checked | template? | C |
| Scroll stays smooth with long diffs (virtualized fix) | crates/ui/src/pull_requests/git.rs:200 | UNSURE | apps/zgx/ui/ds/git_changes.luau:1 says a thousand files cost the visible slice; only a running 1000-file commit settles the feel | template? | C |

### History and graph

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Graph with lanes, bends, colors | crates/ui/src/history.rs:3288 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:237 `draw_row`, apps/zgx/plugins-builtin/git/graph.luau | - | C |
| Graph hover lights a path, row dims others | crates/ui/src/history.rs:169 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:62 comment on GraphFocus, :286 `hit`, :525 `on_path` | - | C |
| Graph geometry shrinks with width, compact rail | crates/ui/src/history.rs:83 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:67 `Geometry`, :60 COMPACT_ENTER | - | C |
| Graph geometry morph animation between modes | crates/ui/src/history.rs:92 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:354 `ui.tween` on opacity; no path morph | template? | C |
| View mode: Show all commits or Show branch tips | crates/ui/src/history.rs:1493 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:1321 `history.all_branches` toggles every branch vs this one; no tips view | plugin? | C |
| Row transition when view changes | crates/ui/src/history.rs:182 | MISSING | no row motion read in list(); apps/zgx/plugins-builtin/git/history.luau:551 opacity only | template? | C |
| Count label in head | crates/ui/src/history.rs:1249 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:1301 `head_all`, :1303 `head`, :1296 `found` | - | C |
| Fetch all with spinner, "Fetching…" | crates/ui/src/history.rs:1482 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:1336 `history.fetch`, :1332 ring | - | C |
| Fetch failed line | crates/ui/src/history.rs:4463 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:1372 `history.fetch_failed` | - | C |
| Search: expanding control, tooltip, Close search, animated collapse | crates/ui/src/history.rs:1552 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:1354 always-open `SearchField`; no expand motion | template? | C |
| Search: sha prefix or fuzzy over sha and subject | crates/ui/src/history.rs:20 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/service.luau:627 `--grep={query}` substring on message, sha matched among loaded rows (:622); not fuzzy | plugin? | C |
| Compare pill with ahead and behind tooltip | crates/ui/src/history.rs:1795 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:1247 `history.base_tip` | - | C |
| Column header row (Commit, Author, Date) | crates/ui/src/history.rs:2995 | MISSING | searched `column`, `Column` in apps/zgx/plugins-builtin/git/history.luau: none; a row is subject, chips, time | plugin? | C |
| Column resize with ghost | crates/ui/src/history.rs:360 | MISSING | as above | plugin? | C |
| Column drag reorder with ghost | crates/ui/src/history.rs:363 | MISSING | as above | plugin? | C |
| Columns menu: Author, Date, Reset | crates/ui/src/history.rs:3198 | MISSING | as above | plugin? | C |
| Author display menu: Avatar or Name | crates/ui/src/history.rs:3162 | MISSING | searched `Avatar`, `display` in apps/zgx/plugins-builtin/git/history.luau: fixed face; no setting | plugin? | C |
| Author cell: face, tooltip name and email | crates/ui/src/history.rs:3824 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:408 tooltip `{c.author} <{c.email}>`, GitHub face via slot apps/zgx/plugins-builtin/github/git_history.luau:185 | - | C |
| Date cell | crates/ui/src/history.rs:3899 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:608 `when_short`, :615 tooltip whole | - | C |
| SHA cell with click to copy, Copied | crates/ui/src/history.rs:3916 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:617 sha text when wide, copy via row menu :1108; not click to copy on the row | plugin? | C |
| Ref chips: branch, remote, tag with tooltip | crates/ui/src/history.rs:3679 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:180 `chip(r, max_w)` by kind | - | C |
| Ref overflow: Expand or Collapse group, count | crates/ui/src/history.rs:3571 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:193 `more_badge` with list in tooltip; no expand in place | plugin? | C |
| Uncommitted changes row at top | crates/ui/src/history.rs:3965 | MISSING | searched `uncommitted`, `Uncommitted`, `working` in apps/zgx/plugins-builtin/git/history.luau: none | plugin? | C |
| Commit row click opens commit | crates/ui/src/history.rs:4168 | HAVE | from plugin: apps/zgx/plugins-builtin/git/history.luau:1097 `open_commit` | - | C |
| Column header right click opens the columns menu | crates/ui/src/history.rs:3042 | MISSING | no columns in zgx (rows above) | plugin? | C |
| Load more, Loading, Retry row | crates/ui/src/history.rs:4029 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:1176 `history.older` and loading; retry at :1403 is for the page, not the row | plugin? | C |
| Empties: "No repository selected", "Loading history…", "No matching commits", "No branch tips found", "No commits found" | crates/ui/src/history.rs:4377 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/history.luau:1430 none found, :1438 empty, :896 skeleton; no branch tips one | plugin? | C |
| Scroll anchor kept across updates | crates/ui/src/history.rs:196 | UNSURE | apps/zgx/plugins-builtin/git/history.luau:944 `settle` and keyed rows; needs a live fetch while scrolled | plugin? | C |
| Column widths and view mode persisted | crates/ui/src/history.rs:334 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/repo.luau:155 keeps history_all on the model while the window is; not across launches read | plugin? | C |

### Right pane Changes (changes.rs)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Changes tab in right pane, opens from panel home | crates/ui/src/changes.rs:1 | HAVE | from plugin: apps/zgx/plugins-builtin/git/init.luau:30 `zeron.tab(Repo.KINDS.changes`, :92 `empty_page.changes` | - | C |
| Scope menu: Working tree, Branch changes, Latest turn | crates/ui/src/changes.rs:3941 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:168 `scope_chip`, :178 labels and about line | - | C |
| Last turn is always known | crates/ui/src/changes.rs:574 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/init.luau:107 noted only when a window sees the chat start ("its turn began unseen"), apps/zgx/plugins-builtin/git/service.luau:1001 `turn_start`; gpui reads engine turn state | core? | C |
| Base ref selector: search, list, "No branches", "No matching branches", keys | crates/ui/src/changes.rs:3972 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:206 `base_chip`, :269 search, en.json `branches.no_match` | - | C |
| Header strip: scope label, +N, −N | crates/ui/src/changes.rs:4180 | HAVE | apps/zgx/ui/ds/git_changes.luau:771 `Badge.DiffStat`, head words in `M.panel` at :719 | - | C |
| "Partial snapshot" badge | crates/ui/src/changes.rs:4230 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:510 `changes.partial` | - | C |
| Split view toggle, unified default | crates/ui/src/changes.rs:3665 | HAVE | apps/zgx/ui/ds/git_changes.luau:779 `ToggleButton`, persisted `ds.git.diff_split` (apps/zgx/ui/ds/git.luau:461) | - | C |
| Wrap long lines toggle | crates/ui/src/changes.rs:3680 | HAVE | apps/zgx/ui/ds/git_changes.luau:780 `git.prefs.wrap` | - | C |
| Expand all or Collapse all files | crates/ui/src/changes.rs:2400 | MISSING | searched `Expand all`, `Collapse all` in ds and git plugin: folder folds only | template? | C |
| Refresh button | crates/ui/src/changes.rs:3863 | PARTIAL | from plugin: live by apps/zgx/plugins-builtin/git/repo.luau:335 `:on("changed"`, Fetch in ⋯ apps/zgx/plugins-builtin/git/view.luau:324; no manual refresh | plugin? | C |
| Discard changes button with shell-owned confirm | crates/ui/src/changes.rs:3879 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:330, apps/zgx/plugins-builtin/git/changes.luau:824 dialog | - | C |
| Live watch of the checkout | crates/ui/src/changes.rs:1720 | HAVE | from plugin: apps/zgx/plugins-builtin/git/service.luau:1235 `keep_watched`, apps/zgx/plugins-builtin/git/repo.luau:289 `watch = true` (own watch, not `WatchCheckoutDiffs`) | - | C |
| Stream messages: "Diff stream interrupted - retrying", "Diff watch unavailable" | crates/ui/src/changes.rs:1720 | PARTIAL | from plugin: en.json `reason.*` when a call fails; apps/zgx/plugins-builtin/git/repo.luau:60 SAFETY re-ask quietly; no live banner | plugin? | C |
| "Preparing diff…" | crates/ui/src/changes.rs:5037 | HAVE | from plugin: apps/zgx/plugins-builtin/git/view.luau:444 `tab.asking` | - | C |
| Empty per scope: No uncommitted changes, No changes vs base, No changes this turn | crates/ui/src/changes.rs:644 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:581, :594, :602 | - | C |
| "No turn recorded yet" | crates/ui/src/changes.rs:4989 | HAVE | from plugin: en.json `code.no_turn` shown by apps/zgx/plugins-builtin/git/view.luau:452 | - | C |
| "Older Zeron" notice | crates/ui/src/changes.rs:4995 | HAVE | from plugin: en.json `reason.old_engine` | - | C |
| File header: chevron fold, path, BIN tag, +N −N | crates/ui/src/changes.rs:3382 | HAVE | apps/zgx/ui/ds/git_changes.luau:48 file row, :239 list; apps/zgx/ui/ds/git.luau:865 `diff_head` | - | C |
| File header: Open in file browser button with tooltip | crates/ui/src/changes.rs:3533 | MISSING | apps/zgx/plugins-builtin/git/changes.luau:545 `git.diff_head(..., nil)` no action; searched `open_file`, `Open in` in git plugin: none | plugin? | C |
| Sticky file header | crates/ui/src/changes.rs:3544 | HAVE | apps/zgx/ui/ds/git_changes.luau:405 `sticky` | - | C |
| Virtualized line rows | crates/ui/src/changes.rs:975 | HAVE | apps/zgx/ui/ds/git_changes.luau:1 comment and `ui.list` at :239 | - | C |
| Hunk headers | crates/ui/src/changes.rs:4264 | HAVE | apps/zgx/ui/ds/git.luau:731 `hunk_row` | - | C |
| Notice rows ("New file", "Binary file - contents not shown") | crates/ui/src/changes.rs:4249 | PARTIAL | from plugin: apps/zgx/plugins-builtin/git/changes.luau:306 binary; no new-file notice read | plugin? | C |
| Syntax highlighting | crates/ui/src/changes.rs:163 | HAVE | apps/zgx/ui/ds/git_changes.luau:510 `git.highlight(lines, f.path)` | - | C |
| Shared horizontal scroll across diff | crates/ui/src/changes.rs:224 | HAVE | apps/zgx/ui/ds/git.luau:885 "The diff scrolls sideways as one column" | - | C |
| Diff: gutter add-comment button on hover | crates/ui/src/changes.rs:4773 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:413 `on_comment`, `ranges = true` at :502 | - | C |
| Comment draft "Request a change…" | crates/ui/src/changes.rs:2713 | HAVE | from plugin: apps/zgx/plugins-builtin/git/changes.luau:479 `Inline.Composer`, :485 `comment.placeholder` | - | C |
| Comment card in diff with Edit and Remove | crates/ui/src/changes.rs:3301 | PARTIAL (Mac proof U27-M20) | U27 part 3: plugins-builtin/git/changes.luau: each comment on the chat's draft is a card under its last line (location chip, note, Edit and Remove on the comment actions group, shown under the pointer or keys); Edit opens the writer with its words under the same lines and resends under its key (screens/chat/shared.luau `attach_comment` updates the chip in place); Remove is the new `zeron.uncompose_comment` (host `plugin.<id>.uncompose_comment`, "compose"); `composed()` now carries the note; Rust `git_s_diff_comments_go_to_the_chat_s_draft_and_mark_their_lines`, Luau chat_comments; both falsified; looks against gpui on the Mac | plugin? | A |
| locate_file jump from file browser to its diff | crates/ui/src/changes.rs:1567 | MISSING | searched `locate`, `reveal` in git plugin: reveal is inline composer only | plugin? | C |
| Per-commit pinned diff tab from History | crates/ui/src/changes.rs:604 | HAVE | from plugin: apps/zgx/plugins-builtin/git/repo.luau:614 `open_commit`, apps/zgx/plugins-builtin/git/init.luau:37 | - | C |
| Panel home Changes and History rows, keys C and H | crates/ui/src/changes.rs:2019 | HAVE | from plugin: apps/zgx/plugins-builtin/git/init.luau:92 and :93, letters at :68 | - | C |
| Panel home branch row with diff stat, opens Branch scope | crates/ui/src/changes.rs:574 | HAVE | from plugin: apps/zgx/plugins-builtin/git/branch_row.luau:73 `home.diff_label`, apps/zgx/plugins-builtin/git/init.luau:101 | - | C |

### Coverage notes

- `crates/ui/src/pull_request_test_support.rs`: test fixtures only, no surface.
- `crates/ui/src/pull_requests/git.rs` from :4864, `changes.rs` from :5115, `history.rs` from :4622, `shell/pr_chat.rs` from :1710, `pull_request_code.rs` from :987, `pull_request_actions.rs` from :1308, `pull_request_interactions.rs` from :528, `change_requests.rs` from :427, `pull_requests.rs` from :3739: tests, not walked.
- `crates/ui/src/pull_request_chat.rs`: covered by the chat dock rows. Remaining helpers in `shell/pr_chat.rs` (index save, prune, park, settle) have no surface of their own.
- Not run. Nothing was launched, so motion rows and scroll feel come from code only.
- `gh` versus engine RPC changes these verdicts: the device switcher and device-aware load are MISSING because gh runs on this Mac (`pulls.luau:270`), and the host's proxy (`apps/zgx/src/plugins/github.rs:113`, `GetChangeRequest`, `ListChangeRequestPage`, `PostChangeRequestComment`, `ResolveChangeRequestThread`) exists but the plugin's board and viewer do not use it. Engine RPC also covers labels and reviewers (`LIST_CHANGE_REQUEST_LABEL_CANDIDATES`, `LIST_CHANGE_REQUEST_REVIEWER_CANDIDATES`, `GET_CHANGE_REQUEST_CONTROLS`, crates/rpc/src/lib.rs:482-486) but the proxy's op list at github.rs:159 does not expose them, so moving those rows to RPC needs a host change. With `gh` and GraphQL they stay plugin-reachable.
- Notifications: gpui has no PR status notifications (crates/engine/src/desktop_notify.rs has no PR case, `rg` for `notify` with `change`, `pull`, `merged` in crates/ui/src/state.rs is empty). zgx has them, from plugin: notices.luau:69 `zeron.notify({` on merged, closed, review wanted, changes requested, failing. A gain, keep it.
- Chat PR link routing: `apps/zgx/ui/screens/chat/where.luau` matches `github` only for Cloud projects; it does not route `/pull/` links or read `prefs.pull_requests`.
- zgx-only, no gpui row to map, keep in the port: merge, rebase and revert state notices with conflict counts (changes.luau:213), History row context menu (history.luau:1108 copy id, :1115 copy subject, :1123 new branch here, :1132 plugin entries; gpui rows have none), Close and Reopen PR and Mark ready or Back to draft menu (viewer.luau:1942-1956), Update branch (viewer.luau:1514), delete branch after merge (viewer.luau:1670), inline line comments plus edit and delete your comment on the Code tab (viewer.luau:1195, :1127, :1133), Create pull request in Changes head opening GitHub's page (git_slot.luau:91), Commit and push (changes.luau:754), Publish branch and Pull then push recovery (changes.luau:152, :713), Refresh pull requests command (watch.luau:464), pull conflict and auth wording (git/locales/en.json `code.*`). `ds/github_block.luau` is Settings > Cloud's GitHub connect (settings region), not PR.
- Coverage net `.maestro/topic/integrate-v02136/zgx-inventory.md`: line 124 maps to Changes and History rows; line 125 to board and detail rows; line 201 to chat dock, Git page, handoff rows; line 277 to Generate commit message rows. Line 105 and 118 (Cloud GitHub) belong to settings and onboarding.
- Belongs elsewhere: Settings > Source Control (crates/ui/src/settings/source_control.rs, commit instruction, default model, chat history Keep per PR, New chat when idle, agent busy policy) to settings. Setting "Open pull requests in" (crates/ui/src/settings/shortcuts.rs:1390) to settings; its zgx row prefs.luau:40 has no reader. Home PR and CI widgets (crates/ui/src/home.rs:713) to newchat-pages. Composer branch chip (crates/ui/src/pickers.rs:6363) to composer-pills or model-picker. Pane tool picker "Changes or History" (crates/ui/src/shell/pane_tools.rs:207) and diff scope in right pane frame to right-side. Files tab git status dots (crates/ui/src/files/git_status.rs) to right-side. Comment chip in composer (crates/ui/src/comment_ui.rs) to annotations. Work tree badge (crates/ui/src/work_tree_badge.rs, shell/tabs.rs:1859) to sidebar or frame-nav.


## Tasks, Task Center, Supervisor, Inbox, Quick capture

zgx data path today: no host call reaches tasks or the Supervisor. `apps/zgx/src` calls `Mutate` only for chat, space and config ops (`src/chat.rs:1387`, `src/projects.rs:88`), and watches `WatchSessions` and `WatchChats` (`src/chat.rs:434`, `:462`), never `WatchTasks`, `WatchTaskSteps` or `WatchSupervisor`. Existing RPC for this region (`crates/rpc/src/lib.rs`): `WatchTasks` :285, `WatchTaskSteps` :286, `Mutate` :290, `EnsureSupervisor` :95, `WatchSupervisor` :96, `GetSupervisorSettings` :97, `SetSupervisorSettings` :98, `RequestSupervisorCheck` :101, `GetTodayRuns` :465, `GetSessionStats` :191. Mutate ops the gpui UI sends: createTask, updateTask, deleteTask, startTask, startTasks, assignTask, addTasksToThread, approvePlan, takeBackPlanApproval, editTaskPlan, updateTaskStep, retryTaskStep, setMissionSupervised, setTreeWatched, setWatchEverything, resolveSupervisorItems, resumeSupervisorStep. The plugin permission table (`apps/zgx/docs/plugins.md:41-57`) has no task or Supervisor read, so `plugin?` is not offered below. Landing cells name the RPC.

### Tasks page: frame, header, filters

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Tasks route and history entry | crates/ui/src/shell.rs:4277 | HAVE | rail `#rail-tasks` → `/plugin/zeron/tasks` (screens/shell/page.luau, built-in page); Luau tests/tasks_page.test.luau `the rail opens Tasks` | core? (WatchTasks, WatchTaskSteps) | C |
| Page title "Tasks" | crates/ui/src/tasks.rs:920 | PARTIAL | screens/tasks/init.luau Header; Luau tests/tasks_page.test.luau; looks Mac proof U26-M1, U26-M2 | core? | C |
| Subtitle "N to do" or "Nothing to do" | crates/ui/src/tasks.rs:897 | HAVE | `#tasks-subtitle`; Luau tests/tasks_page.test.luau `the rail opens Tasks`, `a host without tasks` | core? | C |
| List or Kanban switch in the title bar | crates/ui/src/shell/task_actions.rs:1400 | PARTIAL | `#tasks-view` Segmented in the page header, not the title bar (U26 default); Luau tests/tasks_page.test.luau `the board: four columns`; Mac proof U26-M1 | core? | C |
| List to Kanban morph (FLIP, column rise, header fade) | crates/ui/src/tasks/morph.rs:10 | MISSING | trimmed in the U26 mockup: the views swap in place, no FLIP morph | core? | C |
| Filter chips All, Plans, Trees with counts | crates/ui/src/tasks.rs:1938 | MISSING | trimmed in the U26 mockup: Plans and Trees are Mission Control's; with one kind left the chips go | core? | C |
| Filter empty line "Nothing matches this filter." | crates/ui/src/tasks.rs:2127 | MISSING | trimmed in the U26 mockup: no filter chips | core? | C |
| Escape ladder (drag, picker, menu, card, picks) | crates/ui/src/tasks.rs:3045 | PARTIAL | Escape closes the card (page `on_key`, card `on_key`) and clears the add row; no drag, picker or picks to cancel (trimmed); Luau tests/tasks_page.test.luau `keyboard all the way` | core? | C |

### Tasks page: list rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Row checkbox "Mark as done" or "Mark as not done" | crates/ui/src/tasks.rs:956 | HAVE | `M.Check` (role checkbox); Luau tests/tasks_page.test.luau `the check ticks a task done and back` | core? (Mutate updateTask) | C |
| Checkbox as plan progress ring | crates/ui/src/tasks.rs:934 | MISSING | trimmed in the U26 mockup: plans are Mission Control's | core? (WatchTaskSteps) | C |
| Done title struck through | crates/ui/src/tasks.rs:1192 | PARTIAL | `ui.rich` span `strike`; Luau tests/tasks_page.test.luau (Done group); look Mac proof U26-M2 | core? | C |
| "New" tag on a captured task | crates/ui/src/tasks.rs:2683 | HAVE | store `captured`; Luau tests/quick_capture.test.luau `a capture is New on Tasks` | core? | C |
| Row meta: project name | crates/ui/src/tasks.rs:1054 | HAVE | `M.meta`; Luau tests/tasks_page.test.luau `each row says its one state` | core? | C |
| Row meta: due label (due today, tomorrow, yesterday, date) | crates/ui/src/tasks/logic.rs:88 | HAVE | store `due_label` (logic.rs words, zh-Hans too); Luau tests/tasks_page.test.luau | core? | C |
| Overdue due label in red | crates/ui/src/tasks.rs:1063 | PARTIAL | `$danger`; Luau tests/tasks_page.test.luau (overdue row); colour Mac proof U26-M2 | core? | C |
| Row meta: Plan kind badge | crates/ui/src/tasks/tree.rs:533 | MISSING | trimmed in the U26 mockup: plans are Mission Control's | core? | C |
| Row meta: agent brand marks, up to 3 | crates/ui/src/tasks.rs:985 | MISSING | trimmed in the U26 mockup: plan rows only (Mission Control) | core? | C |
| NeedsYou labels on a plan row (Not sent, Lead asks you, Lead stopped on an error, Step N asks you, Step N failed, Plan ready, Ready to review) | crates/proto/src/entities.rs:1205 via crates/ui/src/tasks.rs:1038 | MISSING | trimmed in the U26 mockup: plan rows only (Mission Control); a plain task says its thread's word or Not sent | core? (WatchTasks, WatchSupervisor) | C |
| Plan label Planning | crates/proto/src/mission.rs:71 via crates/ui/src/tasks.rs:1038 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| "N/M steps" | crates/ui/src/tasks.rs:1045 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| "N running" and "N need you" step counts | crates/ui/src/tasks.rs:1010 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Linked thread line: brand, title, status word (Working, Asked you a question, Failed, Ready for you) | crates/ui/src/tasks.rs:1074 | HAVE | thread title and `linked_word` (zeron_doc `linked_label` words); the line follows its thread (each line carries its state) and finds archived and side chats (store `chats`); Luau tests/tasks_page.test.luau `each row says its one state`, `a row's word and column follow its thread`, `a task linked to an archived chat`; no brand mark | core? | C |
| "Not sent" on a row | crates/ui/src/tasks.rs:1028 | HAVE | Luau tests/tasks_page.test.luau `each row says its one state` (falsified: dropping the send_error check shows Ready for you) | core? | C |
| "Chat deleted" on a row | crates/ui/src/tasks.rs:1111 | HAVE | Luau tests/tasks_page.test.luau `each row says its one state` | core? | C |
| "Blocked by" (open) or "Depends on" (all done), each dep title, done deps ticked and struck | crates/ui/src/tasks.rs:1119 | HAVE | `#task-row-blocked-<id>`; Luau tests/tasks_page.test.luau | core? (WatchTasks) | C |
| Row image thumbnails | crates/ui/src/tasks.rs:1678 | PARTIAL | `M.Thumbs` 28 pt, up to 3, lightbox; Luau tests/tasks_page.test.luau (`#task-thumb-t2-1`); pictures Mac proof U26-M6 | core? | C |
| Click a row: card if unlinked, Task Center if linked | crates/ui/src/tasks.rs:425 | PARTIAL | a row always opens the card (Task Center trimmed); Luau tests/tasks_page.test.luau | core? | C |
| Row hover gutter: Select check | crates/ui/src/tasks.rs:1361 | MISSING | trimmed in the U26 mockup: no multi-pick or gather | core? | C |
| Cmd-click picks, Shift-click picks a range | crates/ui/src/tasks.rs:790 | MISSING | trimmed in the U26 mockup: no multi-pick or gather | core? | C |
| Row hover gutter: grip "Drag to reorder" | crates/ui/src/tasks.rs:1394 | MISSING | trimmed in the U26 mockup: no drag; order is the add order | core? | C |
| Drag reorder with order keys | crates/ui/src/tasks.rs:576 and crates/ui/src/tasks/logic.rs:8 | MISSING | trimmed in the U26 mockup: no drag (new tasks get a top key, src/tasks.rs `top_order_key`) | core? (Mutate updateTask) | C |
| Lifted row shadow and sibling shift animation | crates/ui/src/tasks/drag.rs:183 | MISSING | trimmed in the U26 mockup: no drag | core? | C |
| Multi-drag count badge | crates/ui/src/tasks.rs:1312 | MISSING | trimmed in the U26 mockup: no drag | core? | C |
| Drag edge autoscroll | crates/ui/src/tasks/drag.rs:170 | MISSING | trimmed in the U26 mockup: no drag | core? | C |
| Escape cancels a drag | crates/ui/src/tasks.rs:590 | MISSING | trimmed in the U26 mockup: no drag | core? | C |
| Row right-click menu: Edit | crates/ui/src/tasks.rs:490 | MISSING | trimmed in the U26 mockup: a click opens the card; Edit is that | core? | C |

### Tasks page: selection bar and gather

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Floating selection bar, rise animation, "N selected" | crates/ui/src/tasks.rs:1432 | MISSING | trimmed in the U26 mockup: no multi-pick or gather | core? | C |
| "Start in one thread" | crates/ui/src/tasks.rs:1497 | MISSING | trimmed in the U26 mockup: no gather | core? (Mutate startTasks) | C |
| "Add to thread…" | crates/ui/src/tasks.rs:1504 | MISSING | trimmed in the U26 mockup: no gather; one task assigns from its card | core? (Mutate addTasksToThread) | C |
| "Clear" picks | crates/ui/src/tasks.rs:1513 | MISSING | trimmed in the U26 mockup: no gather | core? | C |
| Thread picker popover: heading, brand, title, status word | crates/ui/src/tasks.rs:1556 | MISSING | trimmed in the U26 mockup: no gather; the card's @ field picks a thread | core? | C |
| Thread picker empty "No threads on this device yet" | crates/ui/src/tasks.rs:1644 | MISSING | trimmed in the U26 mockup: no gather | core? | C |
| Thread picker footnote "A running thread gets them when its turn ends" | crates/ui/src/tasks.rs:1657 | MISSING | trimmed in the U26 mockup: no gather | core? | C |

### Tasks page: add row

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Add row, dashed circle, placeholder "Add a task, or press Tab to add notes and start it" | crates/ui/src/tasks.rs:1762 | PARTIAL | `M.AddRow` dotted ring (zgx has dotted, not dashed); Luau tests/tasks_page.test.luau `the add row` | core? (Mutate createTask) | C |
| Enter saves, title clipped to the max chars | crates/ui/src/tasks/logic.rs:57 | HAVE | store.create trims; host `create_params`; Luau tests/tasks_page.test.luau, Rust tasks::tests::a_new_task_goes_above_every_open_one | core? | C |
| Tab saves and opens the card on notes | crates/ui/src/tasks.rs:1783 | HAVE | the card's body is built again when the task arrives after the engine's answer; Luau tests/tasks_page.test.luau `the add row` (the fixture answers before its watch publishes; title, close and focus on `#task-card-notes`) | core? | C |
| Esc clears the add row | crates/ui/src/tasks.rs:1791 | HAVE | Luau tests/tasks_page.test.luau `the add row` | core? | C |
| @ $ / menus on the add row (TaskCompletions) | crates/ui/src/tasks.rs:1809 | MISSING | trimmed in the U26 mockup: menus only in the chat composer; the add row is plain text | core? | C |
| Add image button with tooltip | crates/ui/src/tasks.rs:1816 | MISSING | trimmed in the U26 mockup: images are added on the card | core? | C |
| Drop image files on the add row, accent border | crates/ui/src/tasks.rs:1777 | MISSING | trimmed in the U26 mockup: images are added on the card | core? | C |
| Paste images into the add row | crates/ui/src/tasks.rs:271 | MISSING | trimmed in the U26 mockup: images are added on the card | core? | C |
| Add tray: thumbs with hover remove | crates/ui/src/tasks.rs:1703 | MISSING | trimmed in the U26 mockup: images are added on the card | core? | C |
| Error toasts: not an image, Couldn't add, Engine not connected | crates/ui/src/tasks/images.rs:42 | PARTIAL | card's Add image filters to png, jpg, webp, gif and toasts "Couldn't add {name}." (card.luau `add_images`); no Engine not connected toast; Mac proof U26-M6 | core? | C |

### Tasks page: Trees rows and Done group

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Tree row: status glyph, Tree kind badge, title, agents line, warning tint on asks | crates/ui/src/tasks.rs:1867 | MISSING | trimmed in the U26 mockup: Trees are Mission Control's | core? (WatchChats, WatchSessions; zeron_doc::tree has the rollup) | C |
| Tree rows: running plus done today | crates/ui/src/tasks/index.rs:8 | MISSING | trimmed in the U26 mockup: Trees are Mission Control's | core? | C |
| Done toggle, chevron, count | crates/ui/src/tasks.rs:1839 | HAVE | `#tasks-done-toggle`; Luau tests/tasks_page.test.luau `the check ticks` | core? | C |
| Done group rows | crates/ui/src/tasks.rs:1986 | HAVE | Luau tests/tasks_page.test.luau `the check ticks` | core? | C |
| Status glyph set: spinner, entering motion | crates/ui/src/tasks/tree.rs:568 | MISSING | trimmed in the U26 mockup: Trees are Mission Control's | core? | C |

### Tasks page: board (Kanban)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Four columns To do, Working, Needs you, Done | crates/ui/src/tasks.rs:2322 | HAVE | `#tasks-column-<col>` over store `state` (proto `task_status` and `needs_you`, missions' plans and steps too: `WatchTaskSteps` through the host), split in one pass; Luau tests/tasks_page.test.luau `the board: four columns`, `a mission's state follows its plan` | core? | C |
| Column head: tone dot, title, count | crates/ui/src/tasks.rs:2298 | PARTIAL | Luau tests/tasks_page.test.luau; colours Mac proof U26-M2 | core? | C |
| Board card: title clamped to 3 lines, "New" tag, thumbs | crates/ui/src/tasks.rs:2187 | PARTIAL | `BoardCard` `lines = 3`; Luau tests/tasks_page.test.luau; looks Mac proof U26-M1 | core? | C |
| Board card: step bar by step status | crates/ui/src/tasks.rs:2273 | MISSING | trimmed in the U26 mockup: steps are Mission Control's | core? | C |
| Board card footer: brand, project or "No project", live elapsed | crates/ui/src/tasks.rs:2209 | PARTIAL | project or No project and the thread's word; no brand mark or live elapsed (a ticking clock would cost idle frames); Luau tests/tasks_page.test.luau | core? | C |
| Board card footer on a plan: marks, N/M, running, need you | crates/ui/src/tasks.rs:2193 | MISSING | trimmed in the U26 mockup: plans are Mission Control's | core? | C |
| Drag card to a column, only To do and Done accept, drop tint, ghost | crates/ui/src/tasks.rs:2402 | MISSING | trimmed in the U26 mockup: no drag; the card's menu marks done and not done | core? (Mutate updateTask) | C |
| Board card right-click Edit | crates/ui/src/tasks.rs:2178 | MISSING | trimmed in the U26 mockup: a click opens the card | core? | C |

### Task card (slide-in)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card panel slide, frost backdrop, click out | crates/ui/src/tasks/card.rs:224 | PARTIAL (Mac proof U26-M5, U26-M10) | slides from the right, popup glass; a press on the page's backdrop or anywhere outside the card in the window closes it (card `press_outside` from the shell's `on_press`), a pick in its own menus does not; Luau tests/tasks_page.test.luau `a click outside closes the card`, `a press outside the page closes the card too`; motion and glass Mac proof U26-M5 | core? | C |
| Close button | crates/ui/src/tasks/card.rs:2210 | HAVE | `#task-card-close` | core? | C |
| More options menu: Mark as done or not done, Delete | crates/ui/src/tasks/card.rs:2112 | HAVE | `#task-card-menu`; Luau tests/tasks_page.test.luau `the card saves its title … deletes from its menu` | core? (Mutate deleteTask) | C |
| Title field "Task title" | crates/ui/src/tasks/card.rs:313 | HAVE | saves 500 ms after the last key (card.luau `saved`); a space or arrow stays in the field (the page takes no bare key while a field is editing); Luau tests/tasks_page.test.luau `the card saves its title a pause after typing`, `typing after a row click types` | core? (Mutate updateTask) | C |
| Notes field "Add a note", Shift+Enter newline | crates/ui/src/tasks/card.rs:321 | HAVE | `#task-card-notes` textarea, same autosave; arrows stay in it; Luau tests/tasks_page.test.luau `typing after a row click types` | core? | C |
| @ $ / menus on title and notes | crates/ui/src/tasks/card.rs:2199 | MISSING | trimmed in the U26 mockup: menus only in the chat composer | core? | C |
| Autosave with debounce, save-failure toast and restore | crates/ui/src/tasks/card.rs:549 | PARTIAL | debounce and flush on close as gpui; a refused save toasts the engine's words (store `settle`); the field keeps what was typed rather than restoring the saved text; Luau tests/tasks_page.test.luau `a refused start says the engine's words` | core? | C |
| Due select: No date, Today, Tomorrow | crates/ui/src/tasks/card.rs:1152 | HAVE | `#task-card-due` (ds.Select); host patch tested in Rust tasks::tests::an_update_is_the_engines_patch_and_empty_clears | core? | C |
| Project select with "No project" | crates/ui/src/tasks/card.rs:1217 | HAVE | `#task-card-project` | core? | C |
| Add image chip | crates/ui/src/tasks/card.rs:1246 | PARTIAL | the ＋ Add image tile (`#task-card-add-image`), ui.open_files and `tasks.upload_image`; Mac proof U26-M6 | core? | C |
| Image strip with hover remove, "＋ Add image" tile | crates/ui/src/tasks/images.rs:326 | PARTIAL | 56 pt thumbs, hover ×; past 12 the rest are left off with gpui's "A task or step holds up to 12 images." (Luau tests/tasks_page.test.luau `images past twelve`); Mac proof U26-M6 | core? | C |
| Thumb missing: gallery glyph, tooltip "could not be loaded" | crates/ui/src/tasks/images.rs:285 | PARTIAL | gallery glyph and tooltip "This image could not be loaded"; Mac proof U26-M6 | core? | C |
| Image gallery lightbox with prev and next | crates/ui/src/tasks/images.rs:398 | PARTIAL | ds/lightbox Thumb over the task's images; Mac proof U26-M6 | core? | C |
| "Hand it to" block with New chat or Thread switch | crates/ui/src/tasks/card.rs:1438 | HAVE | `#task-card-hand-off`; Luau tests/tasks_page.test.luau `assigning to a thread` | core? | C |
| Agent and model pick on the card | crates/ui/src/tasks/card.rs:1411 | PARTIAL | shows the new chat composer's model (`chat_new_defaults`); no picker on the card (U26 default) | core? | C |
| "Run in" select, "{space} on {device}" options | crates/ui/src/tasks/card.rs:1265 | MISSING | trimmed in the U26 mockup: runs in the task's project on this device | core? | C |
| "Folder…" button, "Run here" prompt | crates/ui/src/tasks/card.rs:1359 | MISSING | trimmed in the U26 mockup: runs in the task's project | core? | C |
| "Runs on {device}" hint | crates/ui/src/tasks/card.rs:1463 | MISSING | trimmed in the U26 mockup: this device only | core? | C |
| Start button, "Starting…", ⌘↩ hint and shortcut | crates/ui/src/tasks/card.rs:1473 | PARTIAL (Mac proof U26-M7) | `#task-card-start` → `tasks.start` (engine `startTask` with the composer's picks); ⌘↩ starts the open card's own task only (unlinked, not done, New chat hand-off), from its title too; a refusal toasts and gives Start back; Luau tests/tasks_page.test.luau `⌘↩ starts the open card's own task alone`, `a refused start says the engine's words`; not run on a live engine here | core? (Mutate startTask) | C |
| Plan first switch and hint | crates/ui/src/tasks/card.rs:1687 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Step agents: Lead picks or Same as lead | crates/ui/src/tasks/card.rs:1745 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Plan mode: plan.md or Steps only | crates/ui/src/tasks/card.rs:1766 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Review switch "Let me review the plan before it runs" or "Show me the plan before it runs" | crates/ui/src/tasks/card.rs:1779 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Plan, Reads, Steps field labels | crates/ui/src/tasks/card.rs:1838 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Reads: chips, backspace removes, remove button | crates/ui/src/tasks/card.rs:1852 | MISSING | trimmed in the U26 mockup: Mission Control | core? (Mutate updateTask) | C |
| Reads chip tooltip by state (Still working, Waiting on you, Its last turn failed, Context only) | crates/ui/src/tasks/card.rs:2532 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Reads hint "Enter adds the first match. Pick up to 5." and "No chat matches" | crates/ui/src/tasks/card.rs:1916 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Reads warning: tools leave out read_thread | crates/ui/src/tasks/card.rs:1979 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Reads hint "Optional. The lead reads them before it plans." | crates/ui/src/tasks/card.rs:1990 | MISSING | trimmed in the U26 mockup: Mission Control | core? | C |
| Assign with @: field, matches popover, "Enter picks the first match" | crates/ui/src/tasks/card.rs:1526 | HAVE | `#task-card-assign`, matches listed under it (completions `thread_items`); Luau tests/tasks_page.test.luau `assigning to a thread` | core? (Mutate assignTask) | C |
| Assigned chip with Clear | crates/ui/src/tasks/card.rs:1576 | HAVE | `#task-card-assign-picked`, `#task-card-assign-clear` | core? | C |
| "Send task" button and help line | crates/ui/src/tasks/card.rs:1670 | PARTIAL | `#task-card-send` → `assignTask send=true`; help line is the field's hint; Luau tests/tasks_page.test.luau covers Link only | core? (Mutate assignTask) | C |
| "Link only" | crates/ui/src/tasks/card.rs:1653 | HAVE | Luau tests/tasks_page.test.luau `assigning to a thread links it, sends only when asked, and opens nothing` | core? | C |
| Linked block: brand, title, status, elapsed | crates/ui/src/tasks/card.rs:2345 | PARTIAL | title and the thread's word; no brand or elapsed (`#task-card-linked`) | core? | C |
| Warning "Not sent: {error}" with Retry | crates/ui/src/tasks/card.rs:2394 | HAVE | `#task-card-retry-send` → assign send=true | core? (Mutate assignTask) | C |
| "Unassign" and "Open thread" | crates/ui/src/tasks/card.rs:2416 | HAVE | Unassign patches the link alone, as gpui's (a send error stays); Luau tests/tasks_page.test.luau `assigning to a thread` (Unassign); Rust tasks::tests::a_task_reads_as_the_page_reads_it_and_a_deleted_one_not_at_all (`unassign_params`) | core? | C |
| Done card: "Open chat", "Mark as not done" | crates/ui/src/tasks/card.rs:2459 | HAVE | `#task-card-open-chat`, `#task-card-reopen` | core? | C |

### Task Center: page, header, views

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Task Center route, deep link by task id | crates/ui/src/shell/task_actions.rs:778 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (WatchTasks, WatchTaskSteps) | C |
| Slide between Tasks or Inbox and the center | crates/ui/src/shell/task_actions.rs:949 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Slide between center and a chat | crates/ui/src/shell/task_actions.rs:876 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| "Task page" tab button on member chats | crates/ui/src/shell/tabs.rs:2201 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Add plan on the chat menu, with blocker reasons | crates/ui/src/shell.rs:16898 and crates/ui/src/tasks.rs:2563 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate createTask, updateTask) | C |
| Failure notices: Answer failed, Could not leave plan mode | crates/ui/src/shell/task_actions.rs:264 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Doc pane (plan.md beside the center, its composer) | crates/ui/src/shell/task_actions.rs:1105 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| "← Tasks" back crumb | crates/ui/src/tasks/center.rs:1449 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Gone state "This tree is gone." with "Back to Tasks" | crates/ui/src/tasks/center.rs:1421 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Kind badge morph Tree to Plan | crates/ui/src/tasks/center.rs:527 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Mission header: title, status | crates/ui/src/tasks/center/spine.rs:1646 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Header status "Needs you · plan review, N threads, N questions" | crates/ui/src/tasks/center/spine.rs:1720 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (WatchSessions) | C |
| Header action Approve and run | crates/ui/src/tasks/center/spine.rs:1773 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate approvePlan) | C |
| Header action Answer | crates/ui/src/tasks/center/spine.rs:1790 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Header action "Retry {step}" | crates/ui/src/tasks/center/spine.rs:1809 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate retryTaskStep) | C |
| Header action Add plan | crates/ui/src/tasks/center/spine.rs:1847 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Header Reopen or Mark as done | crates/ui/src/tasks/center/spine.rs:1857 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Header More menu | crates/ui/src/tasks/center/spine.rs:1881 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Header sub line: Lead, started or finished, took | crates/ui/src/tasks/center/spine.rs:1913 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Header step segments, tooltip per step, N/M, N working | crates/ui/src/tasks/center/spine.rs:1984 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Segment popover: Open thread, Approve and run, Answer, Skip, Retry | crates/ui/src/tasks/center/spine.rs:2143 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate updateTaskStep, retryTaskStep) | C |
| Send error strip "Not sent to the lead" with Dismiss | crates/ui/src/tasks/center.rs:1488 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Reads row on the page | crates/ui/src/tasks/center.rs:1515 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Spine, Outline, Timeline switch in the title bar | crates/ui/src/shell/task_actions.rs:1383 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| View morph between the three | crates/ui/src/tasks/center/view_morph.rs:79 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |

### Task Center: spine

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Lead card: role, agent or "Not started", "The lead is planning" | crates/ui/src/tasks/center/spine.rs:539 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Plan ready line "the lead waits for you" with Approve and run | crates/ui/src/tasks/center/spine.rs:611 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate approvePlan) | C |
| Held approval "Plan approved · can take back", Take back | crates/ui/src/tasks/center/spine.rs:649 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate takeBackPlanApproval) | C |
| Overview section, Edit, empty "The lead has not written the overview yet." | crates/ui/src/tasks/center/spine.rs:692 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Fold or show the steps, "Show N steps" | crates/ui/src/tasks/center/spine.rs:501 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Spine links and dots, status color | crates/ui/src/tasks/tree.rs:408 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Step card: "Step N", title, agent or "Not started" | crates/ui/src/tasks/center/spine.rs:872 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Step status words Done, Skipped, Waiting on lead, Planned, Working, Failed, Needs you, Stopped, Interrupted | crates/doc/src/tree.rs:34 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Step note "This step is waiting for you." or stopped-before-finished note | crates/ui/src/tasks/center/spine.rs:1086 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Step actions Answer, Retry, Skip, Reopen, Restore | crates/ui/src/tasks/center/spine.rs:1101 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate updateTaskStep) | C |
| Spec toggle "Spec" or "Add spec", empty "No spec yet." | crates/ui/src/tasks/center/spine.rs:1215 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Spec actions Edit, Add image, Remove, Open thread | crates/ui/src/tasks/center/spine.rs:1348 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Step tag pills Edited, New, Removed, New order | crates/ui/src/tasks/center.rs:1601 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Drag a planned step to reorder, ghost | crates/ui/src/tasks/center.rs:1194 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Step context menu: Open lead thread, Show or Fold steps, Reopen or Skip, Edit spec, Open thread, Add image, Move up, Move down, Remove | crates/ui/src/tasks/center.rs:2099 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Add step ghost "Add a step" | crates/ui/src/tasks/center/spine.rs:1524 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Spec editor: "Step title", body hints, images, Ctrl+↵ save, Esc cancel, Cancel, Save | crates/ui/src/tasks/center.rs:1638 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Warning "This step's thread has started, so new images will not reach it." | crates/ui/src/tasks/center.rs:1707 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Edit bar Undo, Send to lead | crates/ui/src/tasks/center.rs:1848 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate editTaskPlan) | C |
| Live drawer: thread transcript and composer, slide in | crates/ui/src/tasks/center/spine.rs:2881 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Live header: Lead or step, Open thread, "has not started · messages go to the lead" | crates/ui/src/tasks/center.rs:1909 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Drawer empty "The lead has not started yet." | crates/ui/src/tasks/center.rs:2029 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Marker "Outside the plan" | crates/ui/src/tasks/center/spine.rs:2977 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Inset agents under a step, "Started N" | crates/ui/src/tasks/center/spine.rs:2992 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Agent card: Agent or Sub-agent, Open | crates/ui/src/tasks/center/spine.rs:3119 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Tree lead card: Lead, "No plan", Add plan, hint "A plan turns this tree into a Task in place." | crates/ui/src/tasks/center/spine.rs:3258 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |

### Task Center: outline, timeline, watch sheet

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Outline column head "Tree", "Click a row to see it here" | crates/ui/src/tasks/center/outline.rs:403 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Outline row: role Lead, Step N, Agent, Sub-agent, word, tooltip | crates/ui/src/tasks/center/outline.rs:19 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Tree page header: status pill, "Needs you · {title}", Add plan, Reopen or Mark as done, More | crates/ui/src/tasks/center/outline.rs:127 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Tree page sub line: Lead, No plan | crates/ui/src/tasks/center/outline.rs:225 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Detail pane: "Started by", SPEC box | crates/ui/src/tasks/center/outline.rs:462 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Detail pane Open thread, Open, empty lines (sub-agent, not started, Loading the thread) | crates/ui/src/tasks/center/outline.rs:575 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Split layout and tree page | crates/ui/src/tasks/center/outline.rs:680 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Timeline bars by thread, ticks, "now" line | crates/ui/src/tasks/center/timeline.rs:219 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Timeline legend: Working, Needs you, Done, Planned, dotted line | crates/ui/src/tasks/center/timeline.rs:153 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Timeline wait segment tooltip "Waiting on an answer since", "Waited" | crates/ui/src/tasks/center/timeline.rs:535 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Watch button, Watched or Watch, eye glyph | crates/ui/src/tasks/center/watch_sheet.rs:88 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate setTreeWatched) | C |
| Watch sheet "on {device}, not watched" | crates/ui/src/tasks/center/watch_sheet.rs:116 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Watch sheet: Watching, Last, Next lines and description | crates/ui/src/tasks/center/watch_sheet.rs:188 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (WatchSupervisor) | C |
| Sheet actions Open Supervisor, Stop watching, Cancel, Start watching, "Watch everything is on" | crates/ui/src/tasks/center/watch_sheet.rs:317 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Sheet Authority: Decide for me, Change a task's goal or spend | crates/ui/src/tasks/center/watch_sheet.rs:391 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (GetSupervisorSettings, SetSupervisorSettings) | C |

### Mission strip, tasks strip, strip_tree, thread_tree

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Mission strip above the composer: arc, title, reveal | crates/ui/src/shell/mission_strip.rs:17 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | template?/core? (WatchTasks) | C |
| Strip role chip (Lead, Step N) | crates/ui/src/shell/mission_strip.rs:124 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| "Task page" open button | crates/ui/src/shell/mission_strip.rs:63 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Fold or show the steps of the tree | crates/ui/src/shell/mission_strip.rs:93 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Gathered head "N tasks in this thread", "N of M done", fold, progress bar | crates/ui/src/shell/mission_strip.rs:188 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Gathered task row: tick, title opens card, "Mark done" on hover | crates/ui/src/shell/mission_strip.rs:350 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? (Mutate updateTask) | C |
| Tree rows under the strip: lead head, label rows, status, title, brand | crates/ui/src/tasks/strip_tree.rs:426 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Tree fold "+N", "Show N under", "Fold" | crates/ui/src/tasks/strip_tree.rs:625 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Tree row click opens the thread or sub-agent | crates/ui/src/shell/mission_strip.rs:504 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Tree row menu: Open thread, Brief | crates/ui/src/tasks/strip_tree.rs:354 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |
| Link lines, dots, spinner, shimmer label, live tick | crates/ui/src/tasks/tree.rs:408 and :602 | MISSING | not ported, SPEC (Mission Control); U26 mockup trims it | core? | C |

### Supervisor page: head and state

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Supervisor route, entry from tray, watch sheet, palette | crates/ui/src/shell/supervisor_actions.rs:30 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (WatchSupervisor) | C |
| Title "Supervisor" | crates/ui/src/supervisor.rs:2836 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| "Full authority" chip with tooltip | crates/ui/src/supervisor.rs:2853 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (GetSupervisorSettings) | C |
| Gear "Authority and wake log", tooltip, menu | crates/ui/src/supervisor.rs:2772 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Status dot by state | crates/ui/src/supervisor.rs:2356 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| State Watching with Last and Next parts | crates/ui/src/supervisor.rs:2474 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (WatchSupervisor) | C |
| State Working with Woke parts, "Lead check" | crates/ui/src/supervisor.rs:2492 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| State Stopped "by you", Held line, "Nothing held yet." | crates/ui/src/supervisor.rs:2506 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| State Off lines ("No Supervisor thread. Tasks and trees run unwatched.", waiting, starting) | crates/ui/src/supervisor.rs:2517 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| State Couldn't start, Couldn't run | crates/ui/src/supervisor.rs:2529 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Actions Open the conversation, Resume or Resuming…, Start the Supervisor, Try again | crates/ui/src/supervisor.rs:2672 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (EnsureSupervisor) | C |
| EnsureSupervisor on page open, failure when no agents | crates/ui/src/supervisor.rs:1773 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (EnsureSupervisor) | C |
| Model choice for start: headless Pickers::new_for_tasks, no picker drawn on the page; the visible picker is the conversation composer's | crates/ui/src/supervisor.rs:1021 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (EnsureSupervisor) | C |
| Check on open (RequestSupervisorCheck) | crates/ui/src/supervisor.rs:1125 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (RequestSupervisorCheck) | C |
| Authority panel rows: Message a Lead or Peer, Re-brief, Pause a step, Start a new plan, Decide for me, Change goal or spend | crates/ui/src/supervisor.rs:2963 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (SetSupervisorSettings) | C |
| "Watch everything" switch | crates/ui/src/supervisor.rs:3027 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (Mutate setWatchEverything) | C |
| "Check in on its own" Off, 30 min, 60 min | crates/ui/src/supervisor.rs:3058 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (SetSupervisorSettings) | C |
| Authority read error and Loading | crates/ui/src/supervisor.rs:2947 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Wake log "Wake log · N" rows, Dropped, No events, empty line | crates/ui/src/supervisor.rs:3809 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (WatchSupervisor) | C |
| Mission chips with live tree and Done lines ("Done · N of M") | crates/ui/src/supervisor.rs:3089 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Watch toggle for a tree | crates/ui/src/supervisor.rs:878 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (Mutate setTreeWatched) | C |

### Supervisor page: feed

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Filter chips All, Needs you, Questions, Interventions, Resources with counts | crates/ui/src/supervisor/inbox.rs:194 and crates/ui/src/supervisor/feed.rs:36 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Groups: per task, "Supervisor and shared", folded | crates/ui/src/supervisor/inbox.rs:421 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Row: unread dot, time, hover tools "Reply (Discuss)", "Open thread" | crates/ui/src/supervisor/inbox.rs:755 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Needs item: "Raised by Lead" or "Raised by Supervisor", option segments | crates/ui/src/supervisor/inbox.rs:46 and :665 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (Mutate resolveSupervisorItems) | C |
| Input row: Question N, Approval, "Typed answer", "Reply in conversation" | crates/ui/src/supervisor/inbox.rs:866 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Answer hold: "Sending to X", "Sent to X", Undo | crates/ui/src/supervisor/inbox.rs:1039 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Send failure "Could not send:" | crates/ui/src/supervisor/inbox.rs:1035 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Sheet footer: "Send N to X", "Reply with a note" | crates/ui/src/supervisor/inbox.rs:1130 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Discuss: quote "Needs you: …", "Options:", "Open decisions on" into the conversation composer | crates/ui/src/shell/supervisor_actions.rs:147 and crates/ui/src/supervisor/inbox.rs:54 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Question row: states Open, Settled, Dropped | crates/ui/src/supervisor/inbox.rs:1304 and crates/ui/src/supervisor.rs:371 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Intervention row: kinds Message, Answer, Re-brief, Start a plan, Pause a step, Resume a step, Decision, Approve a plan, Change the goal | crates/ui/src/supervisor/inbox.rs:1363 and crates/ui/src/supervisor.rs:310 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Effect chips Sent, Lead ran a turn, Plan edited, Step paused, Resource freed, "No effect yet" | crates/ui/src/supervisor.rs:332 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Correction failure "Could not send the correction" | crates/ui/src/supervisor/inbox.rs:1427 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Resume the paused step, failure line | crates/ui/src/supervisor/inbox.rs:1480 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (Mutate resumeSupervisorStep) | C |
| Approval line: "Approved by the Supervisor", Take back, failure | crates/ui/src/supervisor/inbox.rs:1525 and crates/ui/src/supervisor.rs:132 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (Mutate takeBackPlanApproval) | C |
| Resource row: Free, Held, Checking…, Clear, Contended, Not verified, "Verified by", "No longer shared" | crates/ui/src/supervisor/inbox.rs:1584 and crates/ui/src/supervisor.rs:642 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Answered row "→ choice", Answered, Closed | crates/ui/src/supervisor/inbox.rs:1673 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| "Earlier · N" fold | crates/ui/src/supervisor/inbox.rs:1721 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Calm state "Nothing needs you" and its lines | crates/ui/src/supervisor/inbox.rs:1878 and crates/ui/src/supervisor.rs:3758 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Toast or banner "Supervisor needs you", by recency | crates/ui/src/shell/supervisor_actions.rs:177 | MISSING | Supervisor waits for Reina's word (U26 default) | core? (WatchSupervisor) | C |

### Supervisor page: conversation and brief

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Bottom toggle "Conversation", last-message preview | crates/ui/src/supervisor.rs:3303 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Conversation pane, close, status, composer placeholder "Talk to the Supervisor about architecture and direction…" | crates/ui/src/supervisor.rs:3212 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Brief drawer: "Brief · {step} · {who}", "Brief · Lead", close, "This task is gone." | crates/ui/src/supervisor.rs:3382 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |
| Brief blocks TASK, SPEC (Overview, Step notes), MESSAGES IT GOT, Not started | crates/ui/src/supervisor.rs:3532 | MISSING | Supervisor waits for Reina's word (U26 default) | core? | C |

### Inbox page

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Inbox route | crates/ui/src/shell.rs:8822 | HAVE | `#rail-inbox` → `/plugin/zeron/inbox`; Luau tests/inbox_page.test.luau `the rail opens Inbox` | core? | C |
| Title "Inbox", History line with tray combo | crates/ui/src/inbox.rs:898 | PARTIAL | the line names the sidebar's Inbox, not a ⌘I tray (zgx has none; U26 default); Luau tests/inbox_page.test.luau | core? | C |
| Banner "N things need you right now." | crates/ui/src/inbox.rs:348 | PARTIAL | counts as gpui's tray past its waits: chats asking with no question waiting in `chat.waiting`, chats failed, then open tasks Not sent or Ready to review; Open goes to the first (a task opens its card); Luau tests/inbox_page.test.luau `the banner counts as the tray does`. Left: no Supervisor decisions (not ported), and a question just answered while its chat still reads asking counts until the chat moves on (zgx's host does not say `ask_answered`) | core? | C |
| "Open tray" button with kbd hint | crates/ui/src/inbox.rs:396 | PARTIAL | `#inbox-open` "Open" opens the newest chat that needs you (no tray in zgx); Luau tests/inbox_page.test.luau | core? | C |
| History tile "Today", rows Failed, Finished, Stopped, You answered | crates/ui/src/inbox.rs:404 | HAVE | `tasks.today` over `GetTodayRuns` since the work day began in local time; Failed from the session's last turn outcome (host `errored`, seen or not, as gpui's `last_turn_outcome`); Luau tests/inbox_page.test.luau `today's history`, `a run whose last turn errored reads Failed after its chat was seen`; Rust sessions::tests::a_chat_s_row_is_built_again_only_as_it_changes | core? (GetTodayRuns) | C |
| History empty and loading lines | crates/ui/src/inbox.rs:512 | HAVE | both lines and "Today’s runs did not load."; seen on the Linux Dev (empty) | core? | C |
| "Today's tasks" tile with count | crates/ui/src/inbox.rs:692 | HAVE | store `today_tasks` (proto `today_tasks`); Luau tests/inbox_page.test.luau `today's tasks` | core? (WatchTasks) | C |
| Task row: check, title, meta In {chat}, Overdue, Today | crates/ui/src/inbox.rs:546 | HAVE | Luau tests/inbox_page.test.luau `today's tasks` | core? (Mutate updateTask) | C |
| Row click opens the task card overlay | crates/ui/src/inbox.rs:158 | HAVE | Luau tests/inbox_page.test.luau `today's tasks` (and Escape closes) | core? | C |
| Add row "Add a task for today, or press Tab to hand it to an agent", @ $ / menus | crates/ui/src/inbox.rs:650 | PARTIAL | due today; Tab opens the card on notes (gpui hands it to an agent); no @ $ / menus; Luau tests/inbox_page.test.luau `the add row makes a task due today` | core? (Mutate createTask) | C |
| "All tasks" link | crates/ui/src/inbox.rs:684 | HAVE | Luau tests/inbox_page.test.luau | core? | C |
| "Your day so far" tile | crates/ui/src/inbox.rs:730 | MISSING | trimmed in the U26 mockup: digest and hour bars left out (U26 default) | core? (GetTodayRuns) | C |
| Day digest: prompts, ", now" | crates/ui/src/inbox.rs:773 | MISSING | trimmed in the U26 mockup: digest left out | core? | C |
| Day empty and load-failure lines | crates/ui/src/inbox.rs:737 | MISSING | trimmed in the U26 mockup: digest left out | core? | C |
| Esc closes the card | crates/ui/src/inbox.rs:981 | HAVE | Luau tests/inbox_page.test.luau `today's tasks` | core? | C |
| Mark all read (button "Mark read" in the tray card; page has none) | crates/ui/src/shell/triage.rs:1717 | PARTIAL | unchanged: no mark-all (gpui's is in the tray, which zgx lacks) | core? (Mutate markChatSeen) | C |

### Rail entries

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Rail Inbox button | crates/ui/src/app_rail.rs:48 | HAVE | screens/shell/rail.luau `page_entry`; Luau tests/inbox_page.test.luau | template?/core? | C |
| Rail Tasks button | crates/ui/src/app_rail.rs:56 | HAVE | Luau tests/tasks_page.test.luau | template?/core? | C |
| Rail unread badge: only Tasks has one, count of unseen captures; Inbox has none (`item == RailItem::Tasks`) | crates/ui/src/shell.rs:16039 | HAVE | `#rail-tasks-badge` counts captures Tasks hasn't shown; Luau tests/quick_capture.test.luau | core? | C |
| Rail quick capture button, tooltip "Quick capture to Tasks" | crates/ui/src/shell/quick_capture.rs:331 | MISSING | left out (U26 default, one door fewer): ⌘⌥N and the File menu open it; a rail `+` also pushed `tests/archived_list.rs` rows past the test tree's 200-line budget | core? | C |
| Rail capture popover: "New idea…  Enter to save", "To do · {project}", Esc, @ $ / menus | crates/ui/src/shell/quick_capture.rs:468 | MISSING | no rail button (above); the in-window capture card stands in | core? (Mutate createTask) | C |

### Quick capture

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Global double Option, works from any app, rebindable | crates/ui/src/lib.rs:663 and crates/ui/src/appshots/macos.rs:405 | MISSING | needs a native macOS host (a double-tap chord); zgx's in-window ⌘⌥N instead (keys.luau `shell.quick_capture`, rebindable); Mac proof U26-M3 | engine? | C |
| Conflict with Appshot chord | crates/ui/src/appshots/shortcut.rs:192 | MISSING | no chord hotkey (above) | engine? | C |
| Native macOS panel: no focus steal, stays on deactivate, rounded, resizes to content | crates/ui/src/quick_capture/macos.rs:45 | MISSING | in-window ui.modal, not a native panel (U26 default) | engine? | C |
| Panel on the active display, focus back to the prior app | crates/ui/src/quick_capture/macos.rs:9 | MISSING | in-window | engine? | C |
| Input "Jot down an idea…" | crates/ui/src/quick_capture.rs:34 | HAVE | `#quick-capture-input`; Luau tests/quick_capture.test.luau | core? | C |
| @ $ / menus in a floating menu window | crates/ui/src/quick_capture.rs:441 | MISSING | trimmed in the U26 mockup: plain text | engine?/core? | C |
| # project picker in the text | crates/ui/src/quick_capture.rs:105 | MISSING | trimmed in the U26 mockup: captures go to No project | core? | C |
| Project chip and menu | crates/ui/src/quick_capture.rs:702 and :811 | MISSING | trimmed in the U26 mockup: captures go to No project | core? | C |
| Today chip (due today) | crates/ui/src/quick_capture.rs:727 | MISSING | trimmed in the U26 mockup: no due on capture | core? | C |
| Attach: chip, paste, pick | crates/ui/src/quick_capture.rs:298 and :737 | MISSING | trimmed in the U26 mockup: images on the card | core? | C |
| Title versus notes split on save | crates/ui/src/quick_capture.rs:75 | HAVE | capture.luau `split`; Luau tests/quick_capture.test.luau `Shift+Enter starts the notes` | core? (Mutate createTask) | C |
| @ task mention becomes a dependency | crates/ui/src/quick_capture.rs:116 | MISSING | trimmed in the U26 mockup: plain text | core? | C |
| Hints ⏎ save, ⌘⏎ save and open, ⇧⏎ notes, Esc | crates/ui/src/quick_capture.rs:757 | PARTIAL | ⏎ save, ⇧⏎ notes, esc close; no ⌘⏎ save and open; Luau tests/quick_capture.test.luau | core? | C |
| Toast "Added to To do: {title}", Undo, Open | crates/ui/src/quick_capture.rs:923 | PARTIAL | ds.toast with Undo (one action per toast, no Open); Luau tests/quick_capture.test.luau `the toast's Undo` (falsified: skipping the save fails `its command opens it`) | core? (Mutate deleteTask) | C |
| Toast in its own native window over other apps | crates/ui/src/quick_capture.rs:976 and crates/ui/src/shell/quick_capture.rs:182 | MISSING | in-window toast | engine? | C |
| Captured store: "New" until Tasks opens, unseen count | crates/ui/src/quick_capture.rs:49 | HAVE | store `captured` (persisted); Luau tests/quick_capture.test.luau | core? | C |

### Coverage notes

- No user-visible surface of their own, listed in a row's gpui cell only as data: `crates/ui/src/tasks/thread_tree.rs` (TreeSource adapter), `crates/ui/src/tasks/index.rs` (tree index adapter), `crates/ui/src/tasks/logic.rs` (order keys, due labels, title clip), `crates/ui/src/supervisor/feed.rs` (feed kinds and filter logic), `crates/ui/src/tasks/morph.rs` and `crates/ui/src/tasks/center/view_morph.rs` (motion only).
- All verdicts come from reading gpui and from labels and identifiers searched in `apps/zgx/ui/screens`, `ui/ds`, `ui/account`, `src`, `plugins-builtin`; nothing was run. Generic words (Done, Open, Edit, Retry, Last, Next, Working, Clear) hit unrelated zgx code, so rows use the longer label or the debug id.
- The earlier inventory rows in this region (`zgx-inventory.md:184`, `:185`, `:187`, `:211`, `:212`) map to Quick capture, Blocked by, Tasks and Task Center, Supervisor, Inbox here, and their "no" verdict still holds. `:213` (rail) maps to Rail entries here and frame-nav. `:199` (delegate_task) is in settings and composer regions.
- "Inbox" in the brief covers three different gpui things: the page (`inbox.rs`), the Supervisor's feed (`supervisor/inbox.rs`, the code module is called inbox but the page is the Supervisor's), and the sidebar organization (see below). The Inbox page has no filter and no Mark all read in gpui: `render` at `crates/ui/src/inbox.rs:876` shows no chips, and Mark read is in the tray. The only filter chips are on the feed and the Tasks page, so there is no Inbox filter row to port.
- Could not settle without running: exact Kanban drag tint and timeline tick spacing are read from code only; verdicts do not depend on it.
- Other regions: `crates/ui/src/supervisor/rail.rs:124` Supervisor's roster rail, "Watching N trees", "Open in Tasks" (frame-nav). `crates/ui/src/shell/triage.rs:70` tray NeedsYou labels and `:1717` Mark read (composer-pills). `crates/ui/src/shell/sidebar_sections.rs:1105` sidebar Inbox organization and Settle menu, and `crates/ui/src/shell.rs:4385` `inbox:working`, `inbox:settled` (sidebar). `crates/ui/src/shell/command_palette.rs:277` "Open inbox", "Open Supervisor", "Tasks" (palette-chrome). `crates/ui/src/composer/task_completions.rs` the @ $ / engine for task inputs (composer-pills). `crates/ui/src/settings/shortcuts.rs:2083` Quick capture binding row, `crates/ui/src/settings/mission_delegation.rs` (settings). `crates/ui/src/shell/summary.rs:900` sidecar mission block (right-side). `crates/ui/src/transcript.rs` task mention marks and plan-card blocker via `crate::tasks::mention_mark`, `chat_plan_blocker` (transcript). `crates/ui/src/shell/intros.rs` Mission Control intro cards using `zeron_proto::mission::INTRO_PAGES` (newchat-pages). `crates/ui/src/lib.rs:448` opening the Supervisor from a notification (native-hosts).


## Settings

### Settings shell

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Settings container: floating panel over a frosted, dimmed backdrop; clicking the backdrop closes | crates/ui/src/shell.rs:12376-12400 | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:200 `function M.View()` is a full window page; no scrim, no click-out | template? | - |
| Close X at the top right of the page | crates/ui/src/shell.rs:12259 `settings-close` | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:273 `settings.shell.back` Back to chats instead; no X | template? | - |
| Tree nav: 11 groups with icon, nested pages under the open group | crates/ui/src/shell.rs:12685 render_settings_tree | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:274 `items = function()` flat list with `{ heading = ... }`; no groups to open or close, other group names (Personal, Browser, Devices, Organization, Workspace, Cloud, Zeron) | template? | - |
| Group chevron that turns and page list that collapses with animation | crates/ui/src/shell.rs:12723,12780 | MISSING | searched `collapse`, `chevron` in apps/zgx/ui/ds/settings.luau nav and apps/zgx/ui/screens/shell/settings.luau; flat list has neither | template? | - |
| Guide line down the nested pages | crates/ui/src/shell.rs:12826 `border_l_1` | MISSING | no nesting in apps/zgx/ui/ds/settings.luau Nav, so no guide; searched `guide` | template? | - |
| Open group lands on the page last open in it | crates/ui/src/shell.rs:12879 open_settings_group | MISSING | no groups; apps/zgx/ui/screens/shell/settings.luau:259 `on_choose` opens the row's page | template? | - |
| Arrow, Home and End keys move between groups | crates/ui/src/shell.rs:12738 | MISSING | apps/zgx/ui/ds/settings.luau:668 `role = "tablist"` with rows `role = "tab"`, but no `on_key`, `Arrow` or `key ==` in M.Nav (:577 on); other ds parts that do this have ArrowDown handlers | template? | - |
| BETA badge on the Lab group | crates/ui/src/shell.rs:12758 beta_badge | MISSING | no Lab group or page in apps/zgx/ui/screens/settings/init.luau:63-77 | core? | - |
| Page title | crates/ui/src/shell.rs:12460 section.label() | HAVE | apps/zgx/ui/ds/settings.luau:84 `function M.Page` titles every page; each page passes `title = ui.t(...)` | - | - |
| One-line page summary under the title (25 summaries) | crates/ui/src/shell.rs:1060 summary(), 12469 | PARTIAL | apps/zgx/ui/ds/settings.luau:154 `props.description` shown only where passed; General and Notifications pass none (apps/zgx/ui/screens/settings/general.luau:217, apps/zgx/ui/screens/settings/notifications.luau:94) | template? | - |
| Header action slot beside the title (per page) | crates/ui/src/shell.rs:12435 settings_header_action | PARTIAL | apps/zgx/ui/ds/settings.luau Page has trail props (Archived uses Delete all at title's end, apps/zgx/ui/screens/settings/archived.luau:7); no generic per page parity | template? | - |
| Crossfade with rise on page change (leaving layer and incoming layer) | crates/ui/src/shell.rs:12243-12258, 12496-12502 | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:379 `ui.presence(...)` swaps the page with no `enter` or `exit` here; no rise, no cross layer | template? | A |
| Search field atop the nav, magnifier, `/` hint glyph that fades, clear X | crates/ui/src/shell.rs:12511-12594 | PARTIAL | apps/zgx/ui/screens/settings/search.luau:312 `ds.SearchField { ... shortcut = "cmd+f"` has clear and shortcut hint; no `/` glyph | template? | - |
| Cmd+F focuses search | crates/ui/src/shell.rs:12305 | HAVE | apps/zgx/ui/screens/settings/search.luau:443 `function M.focus()`, called by the shell's Find command | - | - |
| Bare `/` focuses search | crates/ui/src/shell.rs:12316 | MISSING | searched `"/"` in apps/zgx/ui/ds/settings.luau, apps/zgx/ui/screens/settings/search.luau, apps/zgx/ui/screens/shell/settings.luau: no hit | template? | - |
| Escape clears the query first, then closes Settings | crates/ui/src/shell.rs:12295-12303 | HAVE | apps/zgx/ui/ds/search_field.luau:71 `escape_clears = true`; apps/zgx/ui/screens/shell/settings.luau:198 comment and apps/zgx/ui/screens/shell/init.luau:625 Escape leaves | - | - |
| Search hits replace the nav only; page stays open | crates/ui/src/shell.rs:12608-12662 | HAVE | apps/zgx/ui/screens/settings/init.luau:129 `settings.head(search.Field, { replaces = ...})`; apps/zgx/ui/screens/shell/settings.luau:320 `hide_rows`; the page column is untouched | - | - |
| Tree and hits swap with fade and small rise | crates/ui/src/shell.rs:12608-12624 NAV_FADE NAV_RISE | MISSING | apps/zgx/ui/screens/settings/search.luau:434 `ui.show(...)` plain show and hide; no fade | template? | - |
| Hit row with path: title over "Group › Page" | crates/ui/src/shell.rs:1100 search_path, 12979 | HAVE | apps/zgx/ui/screens/settings/search.luau:155 `where = ... {page_title} · {section}` and :392 draws it | - | - |
| Hit row page icon and match tint | crates/ui/src/shell.rs:12979 | HAVE | apps/zgx/ui/screens/settings/search.luau:387 `Icon { name = icon_of(...)`, :281 `$zeron.match.wash`; zgx has more than gpui here | - | - |
| Results head "N results" and "No settings match" with swap fade | crates/ui/src/shell.rs:12933-12966 | PARTIAL | apps/zgx/ui/screens/settings/search.luau:418 `settings.search.empty` line on none; no count, no fade | template? | - |
| Hits arrive and leave with their own animation | crates/ui/src/shell.rs:12916-12927 | MISSING | apps/zgx/ui/screens/settings/search.luau:411 `ui.each` with key only, no enter or exit | template? | - |
| Beta tag on a Lab hit | crates/ui/src/shell.rs:12977 `beta` | MISSING | no Lab pages indexed in zgx | core? | - |
| Keyword search on list pages and rows | crates/ui/src/shell.rs:1110 keywords | HAVE | apps/zgx/ui/screens/settings/search.luau:46 `M.index` with `terms`; same weights idea as settings/search.rs | - | - |
| Pick a hit: page glides to the row (crates/ui/src/settings/search/reveal.rs) | crates/ui/src/settings/search/reveal.rs:239 place_at | PARTIAL | apps/zgx/ui/screens/settings/search.luau:217 `scroll:set(...)` jumps; no glide | template? | - |
| Pick a hit: row washes and fades (flash) | crates/ui/src/settings/search/reveal.rs:312 wash | PARTIAL | apps/zgx/ui/screens/settings/search.luau:234 `opacity = ... M.lit` for 1600 ms; on and off, no eased fade in this call | template? | - |
| Pick a hit in a hidden row opens its parent first (delay, sub rows, Advanced look) | crates/ui/src/settings/search.rs:108-134 | PARTIAL | zgx rows like `autosave_delay` sit under `ui.show`; a hit on one while its parent is off has no anchor to land on (apps/zgx/ui/screens/settings/files.luau:43); no parent mapping | core? | - |
| Keyboard through hits | crates/ui/src/shell.rs:12985 tab_index | HAVE | apps/zgx/ui/screens/settings/search.luau:320 ArrowDown, ArrowUp, Enter; zgx has more than gpui | - | - |
| Cloud and Billing shown only when offered | crates/ui/src/shell.rs:943 shown_in_nav | HAVE | apps/zgx/ui/screens/settings/init.luau:91 `if not cloud.offered() then return {}` and :101 search index follows | - | - |
| Settings reopen on the page left | crates/ui/src/shell.rs:26813 test, reopenable | HAVE | apps/zgx/ui/screens/shell/route.luau:90 `ui.persist("shell_last_route"` | - | - |
| Old slugs still resolve (`harnesses`, `agents`, `conversations`, `triage`) | crates/ui/src/shell.rs:996 from_slug | PARTIAL | apps/zgx/ui/screens/settings/init.luau:137 maps only `account` to `profile` | core? | - |
| Tab wraps inside Settings without entering the workspace | crates/ui/src/shell.rs:12322 move_settings_focus | UNSURE | whole window page in zgx, so no workspace behind it; needs a keyboard run to settle | template? | - |

### Appearance

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Color scheme cards with live miniature preview (System, Light, Dark) | crates/ui/src/settings/appearance.rs:4471,2497 | PARTIAL (Mac proof U27-M9) | U27b: ds/appearance_picker.luau `Schemes` (setup's own cards, each a small window in the theme its scheme wears now, `palettes.scheme.*`) stacked under Appearance's Mode; ui/tests/themes_in_place.test.luau "three cards"; look U27-M9 | template? | A |
| Light theme select | crates/ui/src/settings/appearance.rs:4505,3052 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:221 `themes.use_for(kind, id)`, zgx's own theme store, not gpui's | - | A |
| Dark theme select | crates/ui/src/settings/appearance.rs:4508,3052 | HAVE | same row, apps/zgx/ui/screens/settings/appearance.luau:255 `theme_row("dark")`; hidden when the scheme is Light | - | A |
| Accent color swatches | crates/ui/src/settings/appearance.rs:4525-4590 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:305 `ds.AppearancePicker.Accents { value = ds.look.accent }`, persisted in apps/zgx/ui/ds/look.luau:39 | - | A |
| Accent helper line, including "Wallpaper colors are enabled" | crates/ui/src/settings/appearance.rs:4572 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau helper says "Wallpaper colors are enabled" while on; ui/tests/appearance_frame.test.luau "Match wallpaper colors" | - | A |
| Match wallpaper colors switch | crates/ui/src/settings/appearance.rs:4595, wallpaper_colors.rs:80 | HAVE | U10: apps/zgx/ui/ds/look.luau `wallpaper_colors`, `wallpaper_theme`; host `wallpaper.keep`/`wallpaper.color` in apps/zgx/src/settings.rs `main_color` | - | A |
| Reduce motion, three way select System, On, Off, with helper | crates/ui/src/settings/appearance.rs:4945,2015 | HAVE | U10: apps/zgx/ui/ds/motion.luau `choice`, `choose`, persist `motion_follow_system`; Select past Advanced look; ui/tests/appearance_frame.test.luau "Reduce motion" | - | A |
| Fonts and layout section | crates/ui/src/settings/appearance.rs:5148 | HAVE | Section has family pickers, sizes, width; math moved past Advanced look as gpui has it | - | A |
| Interface font family picker with search and "No matching fonts" | crates/ui/src/settings/appearance.rs:157,2867 | HAVE | Stale row: picker with search exists, `ds.Dropdown` in appearance.luau, ui/tests/appearance_fonts.test.luau | - | A |
| Interface font size | crates/ui/src/settings/appearance.rs:5104,3025 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:338 `ds.look.text_size`, applied at apps/zgx/ui/ds/look.luau:90; 12 to 16 | - | A |
| Terminal font family | crates/ui/src/settings/appearance.rs:158,2867 | MISSING | searched `Terminal font`, `terminal_font`; apps/zgx/ui/screens/settings/prefs.luau:20 says code size is "not terminals" | core? | C |
| Terminal font size | crates/ui/src/settings/appearance.rs:5105 | MISSING | same search as above: empty | core? | C |
| Code and diff font family | crates/ui/src/settings/appearance.rs:159,2867 | HAVE | Stale row: same picker, monospaced only, ui/tests/appearance_fonts.test.luau | - | A |
| Code and diff font size | crates/ui/src/settings/appearance.rs:5106 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:358 `prefs.code_font_size`, read at apps/zgx/ui/screens/files/init.luau:508; defaults differ, 13 against 12.5 | - | A |
| Warning strip when a chosen font is not on this device | crates/ui/src/settings/appearance.rs:5149-5165 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau `font_gone`, `#font-missing-*`; ui/tests/appearance_frame.test.luau "Conversation width resets" | - | A |
| Conversation width slider | crates/ui/src/settings/appearance.rs:569 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:373 `prefs.conversation_width`, read by apps/zgx/ui/screens/chat/session.luau:77, apps/zgx/ui/screens/chat/composer.luau:1276, apps/zgx/ui/screens/chat/dock.luau:68 | - | A |
| Conversation width Reset button | crates/ui/src/settings/appearance.rs:714 | HAVE | U10: Reset on the row, resets to zgx default 660, gpui default is 736; ui/tests/appearance_frame.test.luau | - | A |
| Advanced look disclosure, opened by a search hit | crates/ui/src/settings/appearance.rs:404, 5168 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau `#appearance-advanced`, `ADVANCED` opens on a search hit; ui/tests/appearance_frame.test.luau "Advanced look" | - | A |
| Glass select: Theme default, Frosted, Opaque | crates/ui/src/settings/appearance.rs:4542,4622 | HAVE | U10: apps/zgx/ui/ds/material.luau `surface` persist, two-way with `frosted`; Theme default comes to Frosted, zgx themes carry no recommendation | - | A |
| Glass tint slider (dark frosted only) | crates/ui/src/settings/appearance.rs:1293 | HAVE | U10: apps/zgx/ui/ds/material.luau `frost_tint`, apps/zgx/ui/ds/glass_tint.luau `tuned` | - | A |
| Dim bright backdrops switch | crates/ui/src/settings/appearance.rs:1311 | HAVE | U10: apps/zgx/ui/ds/material.luau `frost_dim` | - | A |
| Backdrop brightness slider | crates/ui/src/settings/appearance.rs:1346 | HAVE | U10: apps/zgx/ui/ds/material.luau `frost_brightness` | - | A |
| Inset card switch | crates/ui/src/settings/appearance.rs:4652 | HAVE | U10: apps/zgx/ui/ds/look.luau `inset_card`, page.luau paddings; frame hidden with it off | - | A |
| Window frame: Off, Dark, Glass | crates/ui/src/settings/appearance.rs:1431, settings.rs:277 | HAVE | U10: apps/zgx/ui/screens/shell/frame.luau `View`; shots u10-sbs-*; ui/tests/appearance_frame.test.luau "The frame runs" | - | A |
| Frame sidebar: Plain, Darker, Glass | crates/ui/src/settings/appearance.rs:1454, settings.rs:308 | HAVE | U10: apps/zgx/ui/screens/shell/frame.luau `look_blur`, `extra_shade`; shots u10-sbs-*-plain, -darker | - | A |
| Sidebar blend: Whole frame, Fade | crates/ui/src/settings/appearance.rs:1475, settings.rs:336 | HAVE | U10: apps/zgx/ui/screens/shell/frame.luau `fades`, `#shell-frame-look`; shots u10-sbs-*-fade | - | A |
| Frame shade slider | crates/ui/src/settings/appearance.rs:1481 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau `slider_row`, apps/zgx/ui/screens/shell/frame.luau | - | A |
| Frame blur slider (Glass frame only) | crates/ui/src/settings/appearance.rs:1496 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau, baked by host `wallpaper.blurred`; ui/tests/appearance_frame.test.luau "Appearance: the frame's rows" | - | A |
| Reveal sidebar on hover switch | crates/ui/src/settings/appearance.rs:4691 | HAVE | Stale row: apps/zgx/ui/screens/settings/appearance.luau `sidebar_hover` row on screens/shell/view.luau `shell_sidebar_hover` (U12), carried from `sidebarHoverEnabled` | core? | A |
| New thread background row: tile, name, Choose image, Replace image, Remove | crates/ui/src/settings/appearance.rs:4749-4838 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:503-543; apps/zgx/ui/screens/settings/wallpaper.luau:64 `host.call("wallpaper.keep"`, same managed copy idea, zgx's own persisted image | - | A |
| Background image gone: "Image unavailable" state | crates/ui/src/settings/appearance.rs:4741 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:514 `wallpaper.missing()` | - | A |
| Adjust dialog: drag to place, zoom | crates/ui/src/settings/appearance.rs:3655 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:85 `adjust_dialog`, press drag at :134, slider at :180, wheel at :155 | - | A |
| Adjust dialog: Reset, Zoom in and Zoom out buttons | crates/ui/src/settings/appearance.rs:3946,3961,3988 | HAVE | U10: `#wallpaper-adjust-reset`, Zoom in, Zoom out; ui/tests/appearance_frame.test.luau "Adjust" | - | A |
| Adjust dialog: "Background changed" and "Preparing preview" states | crates/ui/src/settings/appearance.rs:3800-3804 | HAVE | U10: apps/zgx/ui/screens/settings/wallpaper.luau `adjust_blocked`, `#wallpaper-adjust-state`; ui/tests/appearance_frame.test.luau "Adjust" | - | A |
| Wallpaper folder: path, Choose folder | crates/ui/src/settings/appearance.rs:4853-4877, wallpaper.rs:27 | HAVE | U10: apps/zgx/ui/screens/settings/wallpaper.luau `choose_folder` via ui.open_folder; persist `shell_wallpaper_folder`; system dialog itself not driven, harness `pick_folder` was | - | A |
| Wallpaper Shuffle button and its shortcut | crates/ui/src/settings/appearance.rs:4880, wallpaper.rs:248 randomize | HAVE | U10: apps/zgx/ui/screens/settings/wallpaper.luau `shuffle`, apps/zgx/ui/ds/shuffle_order.luau, keys.luau cmd+u; live on Dev 60, ui/tests/appearance_frame.test.luau "Shuffle", "⌘U" | - | A |
| Background effect select with description (None, Dither, ASCII, Halftone, Scanlines) | crates/ui/src/settings/appearance.rs:4895, settings.rs:166 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:554 `wallpaper.EffectSelect(appearance.effect)`; apps/zgx/ui/ds/wallpaper.luau:56 same five | - | A |
| Chat background switch | crates/ui/src/settings/appearance.rs:1528 | HAVE | U10: shell/appearance.luau `chat_enabled`; ui/tests/appearance_frame.test.luau "A chat shows" | - | A |
| Chat background live preview | crates/ui/src/settings/appearance.rs:1559 | HAVE | U10: apps/zgx/ui/screens/settings/appearance.luau `chat_preview`, `#chat-background-preview`; shot u10-zgx-settings-chatbg* | - | A |
| Background Placement: Hero, Full | crates/ui/src/settings/appearance.rs:2254, settings.rs:203 | HAVE | U10: apps/zgx/ui/screens/shell/frame.luau `layer_height`; ui/tests/appearance_frame.test.luau "A chat shows"; shots u10-sbs-*-chat-* | - | A |
| Background Opacity slider (this is the "tab opacity" in the brief; no gpui label by that name) | crates/ui/src/settings/appearance.rs:2280 | HAVE | U10: shell/appearance.luau `chat_opacity` | - | A |
| Background Blur slider | crates/ui/src/settings/appearance.rs:2310 | HAVE | U10: `chat_blur`, step 4, baked | - | A |
| Background Scrim slider | crates/ui/src/settings/appearance.rs:2337 | HAVE | U10: `chat_scrim`, a switch as in gpui, `.art-scrim`; ui/tests/appearance_frame.test.luau | - | A |
| Tab bar shade slider | crates/ui/src/settings/appearance.rs:2368 | PARTIAL | U10: setting, fade into the page `#shell-tab-fade` and band with frame Off painted; selected-tab fill waits for U11's chat tabs | core? | A |
| Terminal background: Same as chat, Custom, Off | crates/ui/src/settings/appearance.rs:1616, settings.rs:396 | MISSING | searched `terminal_background`: empty | core? | C |
| Terminal background preview and custom tuning rows | crates/ui/src/settings/appearance.rs:1645-1663 | MISSING | same search: empty | core? | C |
| Pause animations in background | crates/ui/src/settings/appearance.rs:4995 | HAVE | U27: apps/zgx/ui/ds/motion.luau `pause_in_background` (persist `motion_pause_background`) makes `reduced()` true while `ui.window.active` is false; row in Appearance's Motion; ui/tests/settings_motion.test.luau; carried; feel U27-M6 | core? | A |
| Smooth scrolling | crates/ui/src/settings/appearance.rs:5036 | HAVE (Mac proof Z-M3) | Lane Z: zgx 01bcadac (Chrome glide, `ui.window.smooth_scrolling`), app 66b960948 (the row, off under reduced motion). Was: U27 left: zgx's `ui.scroll` has no wheel smoothing to switch (types/zgx.d.luau: none); needs a zgx core option on the scroll container (ReinaMacCredy/zgx `crates/zgx-script`); a switch alone would change nothing | core? | A |
| Theme library: Add theme and Imported list | crates/ui/src/settings/appearance.rs:4400-4423 | HAVE | apps/zgx/ui/screens/themes/page.luau:433 `themes.page.import`, apps/zgx/ui/screens/themes/state.luau:49 `ui.call("themes.import", path)`; a page of its own, not a row group | - | A |
| Theme library: Linked list, Link to source, Reload | crates/ui/src/settings/appearance.rs:3266,4287,4442 | HAVE | U27b: Add a theme's Link to source (host `themes.add` link, zeron_theme InstallMode::Link); a linked one under Yours says "Linked file · path" (gpui's separate Linked heading: a byline here); Reload in its ⋯ menu (`themes.reload`); Rust `themes::tests::a_linked_theme_reloads_…`, Luau themes_in_place "a linked theme reloads…" | core? | A |
| Library entry: Reveal, Review, Duplicate as editable, Unlink | crates/ui/src/settings/appearance.rs:4303-4351 | HAVE | U27b: ⋯ menu Reload, Reveal (`themes.reveal`, src/files.rs reveal_in_finder; the file manager itself U27-M10), Review mapping, Duplicate as editable (`custom-themes/<id>.zeron-theme.json`, origin editable), Unlink; Rust `a_duplicate_is_an_editable_file_…`; Luau themes_in_place | core? | A |
| Library entry: Remove | crates/ui/src/settings/appearance.rs:4369 | HAVE | apps/zgx/ui/screens/themes/page.luau:240 `themes.page.remove`, apps/zgx/ui/screens/themes/state.luau:204 `function M.remove` | - | A |
| Last known good warning on a broken linked theme | crates/ui/src/settings/appearance.rs:4256, 5071 | HAVE | U27b: a failed Reload keeps the family (zeron_theme `reload`), saved with its warning; the row says "Using last known good · <why>"; Rust and Luau tests (falsified) | core? | A |
| Add a theme dialog: Source, Browse, Detected themes, Details, Analyze, Import selected | crates/ui/src/settings/appearance.rs:3113-3580 | HAVE | U27b: screens/themes/page.luau Add a theme: Source + Browse…, Import a copy / Link to source, Analyze theme (`themes.analyze`), Detected themes with a checkbox each and what didn't compile, Import selected (`themes.add` with the ids); gpui's per-variant Details are the Review dialog; a dropped file still imports a copy at once (zgx's drop, a second way kept); look U27-M10 | core? | A |
| Theme mapping review dialog and report panel | crates/ui/src/settings/appearance.rs:2722,4176 | HAVE | U27b: Review mapping dialog (`themes.review`: each variant's mappings role ← key value, fell back, dropped, adjusted, warnings, checks from zeron_theme ImportReport); Rust and Luau tests; look U27-M10 | core? | A |
| Render math switch | crates/ui/src/settings/appearance.rs:502 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:391 `ds.Switch { value = math_.render` (apps/zgx/ui/ds/math.luau) | - | - |
| Math font select | crates/ui/src/settings/appearance.rs:457,539 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:396 `value = math_.face`, disabled while math is off | - | - |
| Math size select | crates/ui/src/settings/appearance.rs:476,553 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:415 `value = math_.size` | - | - |

### Plugins: Zeron's built-ins (zgx only, DECISIONS 2026-11-08)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Settings → Plugins lists nine built-ins first, mockup order and words, each "Built-in", with a switch, all on in a fresh store (both locales) | - | PARTIAL (Mac proof U27c-M1) | U27c: screens/plugins/builtins `LIST`, rows in screens/plugins/page.luau (`core_row`), words `plugins.builtin.*` en and zh-Hans; git, GitHub and Parallax scenes follow, tagged Built-in too; Luau builtins `Settings → Plugins lists Zeron's nine first…`; Linux Dev | core | B |
| A built-in can't be removed | - | HAVE | U27c: its trash button disabled, "<name> is part of Zeron", as the engine's built-ins; Luau builtins | core | B |
| Each switch takes its doors away at once and brings them back, no reload | - | HAVE | U27c: doors read `Builtins.on(id)`: Review's header button, Usage's ring, page and palette entry, Appshots' page, Shortcuts row and shortcut, Predictions' ghost text and General section, Browser annotate's bar toggle and key, Voice's mic; Luau builtins (falsified twice) and tests/review_plugin; Linux Dev: no reload counted. U28: Voice also Settings → Voice and Shortcuts' Hold to dictate; Device: Settings → Device hub, the home's Device row, an open tab, the auto-open (Luau builtins, voice, device_hub, device_tab) | core | B |
| A switch survives a reload and a relaunch | - | HAVE | U27c: one `ui.persist` key each (`builtin_<id>`), Keep awake's the engine's `keepAwakeWhileWorking`; Luau builtins `a switch turned off stays off…` (falsified: `ui.state`), Linux Dev reload and relaunch | core | B |
| Home widgets and Device switches | - | PARTIAL | U27c: listed and kept. U28: Device now takes its doors away: Settings → Device hub, the panel home's Device row, an open Device tab (says so), the hub's watch and the auto-open (Luau builtins, device_hub, device_tab). Home widgets stays inert (no grid) | core | C |

### General

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Session switcher shows: All or this window | crates/ui/src/settings/shortcuts.rs:1139 | HAVE | U27: on General as gpui (moved from Shortcuts, one door): screens/settings/shortcuts.luau `switcher_section` on screens/shell/switcher.luau `shell_switcher_window`; ui/tests/settings_chat.test.luau; carried from `switcherWindow` | core? | A |
| Session switcher shows at most, stepper | crates/ui/src/settings/shortcuts.rs:1203 | HAVE | U27: General, `shell_switcher_limit` select (gpui's stepper as a select); carried from `switcherLimit` | core? | A |
| Ctrl+Tab cycles tabs | crates/ui/src/settings/shortcuts.rs:1244 | HAVE | U27: General, `shell_switcher_cycles_tabs`; search lands on General (ui/tests/settings_chat.test.luau); carried | core? | A |
| Thinking level shortcut, modifier select (macOS) | crates/ui/src/settings/shortcuts.rs:1072 | MISSING | U27 left: zgx has no thinking-level step keys at all (gpui shell.rs `step_reasoning`, mod+-/+); a modifier choice would be inert, and cmd+= / cmd+- are the browser's and the viewer's zoom here; the keys belong to the composer region first | core? | A |
| Compact model picker switch | crates/ui/src/settings/shortcuts.rs:1277 | MISSING | U27 left: U18's recorded default is one layout door (the picker panel's button); `compactModelPicker` is carried (carried_settings.rs) | core? | A |
| Effort slider style: Glass, Stepped | crates/ui/src/settings/shortcuts.rs:1316 | MISSING | U27 left: Reina locked one slider form (DECISIONS 2026-11-06, effort slider in U18); a Stepped style is a new design for Reina to ask for | core? | A |
| Keep this Mac awake while agents work | crates/ui/src/settings/shortcuts.rs:1431 | PARTIAL (Mac proof U27c-M4) | U27c: Settings → Plugins' Keep awake built-in is this switch (one door, there, not on General): it reads and writes the engine's own `keepAwakeWhileWorking` in its ui-settings.json, the key gpui's switch writes (host `keep_awake.get`/`keep_awake.set`, src/settings.rs); Rust `keep_awake_is_the_engine_s_own_key_on_until_turned_off`, Luau builtins, Linux Dev wrote the file both ways. The engine's `caffeinate` (macOS) not seen here | core | - |
| Open pull requests in: Pull request view, In-app browser, Default browser | crates/ui/src/settings/shortcuts.rs:1385, settings.rs:814 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:285 select writes `prefs.pull_requests`; rg of that key outside settings finds no reader, so it changes nothing | core? | C |
| Predictions: Show predictions switch | crates/ui/src/settings/predictions.rs:462 | HAVE | U27c: the section and its search row hide while the Predictions built-in is off (Luau builtins). U27: apps/zgx/ui/screens/settings/predictions.luau on General, `GetPredictionSettings`/`SetPredictionSettings` added to ENGINE_METHODS (src/settings.rs test); ui/tests/settings_predictions.test.luau | core? | B |
| Predictions: Predict with, Agent or Custom API | crates/ui/src/settings/predictions.rs:190,435 | HAVE | U27: segmented Agent or Custom API, local until a custom API is saved, Agent drops it (gpui's); ui/tests/settings_predictions.test.luau | core? | B |
| Predictions: Agent model select with Reset | crates/ui/src/settings/predictions.rs:258,273 | HAVE | U27: catalog models select, Session agent default, Reset while one is set | core? | B |
| Predictions: Custom API, Base URL, Model fields | crates/ui/src/settings/predictions.rs:326 | HAVE | U27: `#predictions-base-url`, `#predictions-model`, saved on commit or Save; read back on the next visit (test) | core? | B |
| Predictions: Paste key, Remove key, Save, Keychain status | crates/ui/src/settings/predictions.rs:312-372 | HAVE | U27: Paste key from the clipboard (`apiKey`, write-only), Remove key, Save, Key saved or No key line; the engine keeps the key | engine? | B |
| Worktrees: device select | crates/ui/src/settings/worktrees.rs:117 | MISSING | apps/zgx/ui/screens/settings/general.luau:331 this Mac only, no target device | core? | - |
| Custom worktree location switch | crates/ui/src/settings/worktrees.rs:695,732 | HAVE | apps/zgx/ui/screens/settings/general.luau:196 `change(... "SetWorktreeSettings", settings)` through `settings.engine`, same RPC | - | - |
| Worktree folder typed | crates/ui/src/settings/worktrees.rs:612 | HAVE | apps/zgx/ui/screens/settings/general.luau:347 `ds.TextField { value = folder`, on_commit calls SetWorktreeSettings | - | - |
| Worktree folder Browse dialog: Home, Up, subfolders, Use this folder, more folders note | crates/ui/src/settings/worktrees.rs:388,474-570,680 | MISSING | apps/zgx/ui/screens/settings/general.luau typed path only; searched `Use this folder`, `browse`: empty | core? | - |
| Worktree Reset to default | crates/ui/src/settings/worktrees.rs:643 | MISSING | switch off keeps folder; no reset action in apps/zgx/ui/screens/settings/general.luau | template? | - |
| Set by ZERON_WORKTREES_DIR line, switch held | crates/ui/src/settings/worktrees.rs:620 | HAVE | apps/zgx/ui/screens/settings/general.luau:323 `w.environmentOverride` | - | - |
| Worktree load error with Retry | crates/ui/src/settings/worktrees.rs:615,659 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:317 says the failure; no Retry button | template? | - |
| Credit Zeron in commits | crates/ui/src/settings/worktrees.rs:222 | HAVE | apps/zgx/ui/screens/settings/general.luau:380 `"SetCommitCredit"`, same RPC; held on for Cloud at :383 | - | - |

### Chat

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Page exists on its own, split from General | crates/ui/src/settings/shortcuts.rs:1566, shell.rs:1050 | HAVE | U27: apps/zgx/ui/screens/settings/chat.luau, Personal after General: Composer (send, follow-up, Escape), Transcript (compact), Thread naming; ui/tests/settings_chat.test.luau | template? | A |
| Send messages with: Enter or Cmd Enter | crates/ui/src/settings/shortcuts.rs:936,959 | HAVE | apps/zgx/ui/screens/settings/general.luau:241 `value = prefs.send_with`, read at apps/zgx/ui/screens/chat/composer.luau:1019; zgx own store | - | A |
| Follow-up behavior: Queue, Steer | crates/ui/src/settings/shortcuts.rs:1004,1029 | HAVE | Stale row: `prefs.follow_up` since U15, now on Chat; kept at the next launch (ui/tests/settings_chat.test.luau, falsified); carried from `followUpBehavior` | core? | A |
| Follow-up helper line explaining the modifier | crates/ui/src/settings/shortcuts.rs:849-857 | HAVE | Stale row: Chat's follow-up description names the other send key, as gpui's `follow_up_description` | template? | A |
| Stop active agent with Escape | crates/ui/src/settings/shortcuts.rs:1348 | HAVE | apps/zgx/ui/screens/settings/general.luau:251 `prefs.escape_stops`, read at apps/zgx/ui/screens/chat/store.luau:266 | - | A |
| Compact mode | crates/ui/src/settings/shortcuts.rs:968 | HAVE | apps/zgx/ui/screens/settings/general.luau:246 `prefs.compact_transcript`, read at apps/zgx/ui/screens/chat/session.luau:262 | - | A |
| Thread naming select: session agent or a model | crates/ui/src/settings/thread_naming.rs:155 | HAVE | apps/zgx/ui/screens/settings/general.luau:164 `SetTitleSettings`, same RPC | - | - |
| Thread naming Reset button | crates/ui/src/settings/thread_naming.rs:120 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:142 `session_agent` option does the job; no Reset button | template? | - |
| Thread naming helper and Loading line | crates/ui/src/settings/thread_naming.rs:139-145 | HAVE | apps/zgx/ui/screens/settings/general.luau:298 `ui.t("settings.general.thread_naming.auto")`, :295 failure stated | - | - |

### Files

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Autosave switch | crates/ui/src/settings/files.rs:125 | HAVE | apps/zgx/ui/screens/settings/files.luau:41 `prefs.autosave`, read at apps/zgx/ui/screens/files/init.luau:393 | - | - |
| Autosave delay select, shown while on | crates/ui/src/settings/files.rs:91,157 | HAVE | apps/zgx/ui/screens/settings/files.luau:52 `prefs.autosave_delay`, same reader | - | - |
| Word wrap | crates/ui/src/settings/files.rs:171 | HAVE | apps/zgx/ui/screens/settings/files.luau:63 `prefs.word_wrap`, read at apps/zgx/ui/screens/files/init.luau:390 | - | - |
| Show hidden and ignored files | crates/ui/src/settings/files.rs:202 | HAVE | apps/zgx/ui/screens/settings/files.luau:73 `prefs.show_all_files`, read at apps/zgx/ui/screens/files/workspace.luau:28 | - | - |

### Notifications

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Desktop notifications | crates/ui/src/settings/notifications.rs:293 | HAVE | apps/zgx/src/settings.rs:445 `"notificationsEnabled"` in the same `ui-settings.json` that crates/engine/src/desktop_notify.rs:202 reads | - | - |
| Agent updates banner | crates/ui/src/settings/notifications.rs:318 | HAVE | apps/zgx/src/settings.rs:447 `"agentUpdateNotifications"`, same file | - | - |
| Only when in the background | crates/ui/src/settings/notifications.rs:354 | HAVE | apps/zgx/src/settings.rs:446 `"notificationsBackgroundOnly"`, same file; apps/zgx/src/settings.rs:99 SetViewportFocus | - | - |
| Session sounds | crates/ui/src/settings/notifications.rs:191 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:134 `prefs.sounds`, played by apps/zgx/ui/screens/settings/chimes.luau:50; zgx own store | - | - |
| Task completed sound | crates/ui/src/settings/notifications.rs:210 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:138 `prefs.sound("done")` | - | - |
| Input required sound | crates/ui/src/settings/notifications.rs:239 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:142 `prefs.sound("request")` | - | - |
| Errors and disconnections sound | crates/ui/src/settings/notifications.rs:263 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:146 `prefs.sound("attention")` | - | - |
| Child row dimmed while parent is off | crates/ui/src/settings/notifications.rs:177 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:72 `under(parent, ...)` opacity and disabled | - | - |

### Shortcuts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| List of bindings in named groups | crates/ui/src/settings/shortcuts.rs:868 GROUP_ORDER, 1625 | PARTIAL | apps/zgx/ui/screens/settings/shortcuts.luau:69 `ORDER` Sessions, Panels, Go, App against gpui Appearance, Files, Browser, Panels, Sessions, Projects, Jump | template? | - |
| Click a binding, press keys, Escape cancels | crates/ui/src/settings/shortcuts.rs:664,721 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:193 `Shortcut.Recorder {`, :208 on_change | - | - |
| Conflict refused, "Shortcuts must be unique" | crates/ui/src/settings/shortcuts.rs:1647 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:209 `local owner = s.owner(combo, id)` then `settings.shortcuts.taken`, names whose it is; apps/zgx/ui/screens/shell/keys.luau:124 `ui.shortcut_owner` | - | - |
| Key rule hint, "Use Control, Option or Command" | crates/ui/src/settings/shortcuts.rs:805 | HAVE | U27b: gpui's rule is the Appshot hotkey's: its recorder (screens/settings/appshots.luau) says it in place of "Press a shortcut…" when a key with no modifier is pressed; ui/tests/appshots.test.luau | template? | - |
| Reset on a rebound row | crates/ui/src/settings/shortcuts.rs:735-744 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:180 `ui.t("settings.shortcuts.reset")`, :188 `s.reset(id)`, shown while `s.customized(id)` | - | - |
| Restore defaults | crates/ui/src/settings/shortcuts.rs:266 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:234 `ui.t("settings.shortcuts.restore")`, `s.reset_all()` | - | - |
| Bindings: Random wallpaper | crates/ui/src/settings.rs ShortcutId::RandomWallpaper | HAVE | Stale row: apps/zgx/ui/screens/shell/keys.luau `shell.random_wallpaper` cmd+u (U10), listed in Shortcuts | core? | A |
| Bindings: Hold to dictate | crates/ui/src/settings.rs ShortcutId::ToggleDictation | HAVE | U28: Settings → Shortcuts' Voice section: Hold to dictate with its keys and Change (opens Voice); a shell shortcut given its keys is refused "… is already assigned to Hold to dictate in Settings → Voice."; Luau voice `Settings → Shortcuts lists Hold to dictate…` · was: apps/zgx/ui/screens/shell/keys.luau LIST has none; no dictation | core | D |
| Bindings: Side chat | crates/ui/src/settings.rs ShortcutId::ToggleBtw | HAVE | Stale row: apps/zgx/ui/screens/shell/keys.luau `chat.side_chat` cmd+; (U21), listed in Shortcuts | core? | B |
| Bindings: Needs you and running | crates/ui/src/settings.rs ShortcutId::ToggleTray | MISSING | U27 left: zgx has no Cmd+I tray (U26 default: the Inbox page and sidebar's Inbox stand in), so nothing to bind | core? | A |
| Bindings: Reload browser page | crates/ui/src/settings.rs ShortcutId::BrowserReload | HAVE | apps/zgx/ui/screens/panel/browser.luau:178 `command("panel.reload_page", ...` bound there; not in the shell's LIST, so whether Settings shows it needs a run | - | - |
| Bindings: Save file | crates/ui/src/settings.rs ShortcutId::SaveFile | PARTIAL | apps/zgx/ui/ds/file_viewer.luau:1146 `local function save()`, :1437 Save button, used by apps/zgx/ui/screens/files/init.luau:385; not in apps/zgx/ui/screens/shell/keys.luau LIST, so not rebindable in Settings | core? | - |
| Bindings: Jump to session 1 to N | crates/ui/src/settings.rs ShortcutId::JumpSession | HAVE | apps/zgx/ui/screens/shell/keys.luau:54 `id = shell.session_{i}, key = cmd+{i}` built into LIST | - | - |
| Bindings: New session, New project, Archive session, Open model picker, Toggle sidebar, right sidebar, files, terminal, Next and Previous session | crates/ui/src/settings.rs ShortcutId | HAVE | apps/zgx/ui/screens/shell/keys.luau:34-50 titles New chat, New project, Archive session, Choose model, Toggle sidebar, panel, files, terminal, Next and Previous session | - | - |
| Note under Next and Previous, "Navigate within the focused pane" | crates/ui/src/settings/shortcuts.rs:442 | HAVE | U27b: the two rows' line; ui/tests/settings_in_place.test.luau "Shortcuts lists" | template? | - |
| Notice text for bindings owned by Appshots or Voice | crates/ui/src/settings/shortcuts.rs:821 | HAVE | U27b: taking Appshots' hotkey for a shell shortcut is refused, "… is already assigned to Capture Appshot in Settings → Appshots."; test. Voice is U28's | template? | - |

### Appshots

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Overview: "Take an Appshot" hero and desktop only line | crates/ui/src/settings/appshots.rs:548-565 | HAVE | U27: apps/zgx/ui/screens/settings/appshots.luau intro row with the desktop-only line; ui/tests/settings_appshots_page.test.luau; look U27-M2 | template? | A |
| Enable Appshots | crates/ui/src/settings/appshots.rs:572,694 | HAVE | U27c: this stays the shortcut's own switch (gpui's `appshotsEnabled`, carried); the Appshots built-in off hides this page and Shortcuts' Appshot row and turns the shortcut off with it (`Appshots.active`); Luau builtins. apps/zgx/ui/screens/settings/appshots.luau:181 `value = Appshots.enabled`, apps/zgx/ui/screens/chat/appshots.luau:47 `invoke("appshots.configure"` | - | A |
| Hotkey: chord of two modifier keys, select | crates/ui/src/settings/appshots.rs:53-57,707 | PARTIAL | U27 left: a modifier-only chord needs a host listener for bare modifiers (src/appshots, macOS) and Input Monitoring; the recorder takes a combination, as gpui's Linux one | core? | A |
| Hotkey status line, Listening | crates/ui/src/settings/appshots.rs:147-169 | HAVE | U27: Enable row's line as gpui's `enable_status` (Off, Listening: press keys, unavailable, Screen Recording, platform); ui/tests/settings_appshots_page.test.luau (falsified) | template? | A |
| Destination | crates/ui/src/settings/appshots.rs:630-636,720 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:209 `value = Appshots.destination` automatic, last, new | - | A |
| Capture sound | crates/ui/src/settings/appshots.rs:652,739 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:186 `value = Appshots.sound` | - | A |
| Capture sound Preview | crates/ui/src/settings/appshots.rs:668-675 | PARTIAL (Mac proof U27-M2) | U27: `#appshots-sound-preview` invokes host `sound.play` "appshot" (src/settings.rs, src/appshots `play_sound`); invocation tested, the sound heard is the Mac's | template? | A |
| Reset glyph per row, Restore defaults | crates/ui/src/settings/appshots.rs:255,500,581 | HAVE | U27: reset glyph on Enable, Capture sound, Global shortcut, Destination while off gpui's default; Restore defaults in the page's trail, disabled at defaults; kept at the next launch (test) | template? | A |
| Quick capture chord | crates/ui/src/settings/appshots.rs:85,763 | MISSING | searched `quick_capture`, `Quick capture`: empty | core? | C |
| Input Monitoring permission | crates/ui/src/settings/appshots.rs:17 | MISSING | U27 left: needed only for gpui's modifier chord (above), which zgx's host doesn't listen for | core? | A |
| Screen Recording permission | crates/ui/src/settings/appshots.rs:21 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:228 `row("capture"`, Appshots.request at :151 | - | A |
| Accessibility permission | crates/ui/src/settings/appshots.rs:25 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:240 `row("text"` | - | A |
| Permission walkthrough, Grant, Hide steps, Open pane, watching, Restart app | crates/ui/src/settings/permission_guide.rs:375-570 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:145 `grant` asks then opens System Settings; no steps, no watching, no Restart | core? | B |
| Permission states: Granted, Denied, Not requested yet, Set up, Checking, Unavailable | crates/ui/src/settings/permission_guide.rs:183-188 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:36 badge Ready or Required only | template? | B |
| Recheck permissions with Rechecking state | crates/ui/src/settings/appshots.rs:820-836 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:259 `on_click = Appshots.refresh` | - | A |

### Providers

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Device select at the top (with Cloud) | crates/ui/src/settings/harnesses.rs:1356-1405 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:730 `devices_page.picker`, `agents.target`; computers only, no Cloud entry | core? | O |
| Check for agents and updates button | crates/ui/src/settings/harnesses.rs:386 | MISSING | apps/zgx/ui/screens/settings/providers.luau:754 loads once a visit; no refresh button | template? | O |
| Moved note, "Settings › Updates" link | crates/ui/src/settings/harnesses.rs:348,360 | PARTIAL | zgx keeps policy on the card dialog, apps/zgx/ui/screens/settings/providers.luau:664; no link | template? | O |
| Harness rows with mark, name, version | crates/ui/src/settings/harnesses.rs:1503-1600 | HAVE | apps/zgx/ui/screens/settings/providers.luau:241 `ds.ProviderCard.Card {` on `agents.load` | - | O |
| Enable or disable an agent | crates/ui/src/settings/harnesses.rs:1600 | HAVE | apps/zgx/ui/screens/settings/providers.luau:238 `agents.set_enabled(id, flipped)`, same engine path by host `agents.set_enabled` | - | O |
| Row badge No account or account count | crates/ui/src/settings/harnesses.rs:1550 | PARTIAL | apps/zgx/ui/ds/provider_card.luau accounts listed on the card; no compact count badge in apps/zgx/ui/screens/settings/providers.luau | template? | O |
| Update, Retry update, Cancel on a row | crates/ui/src/settings/harnesses.rs:1586-1596 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:307 `host.call("agents.update", id)`; toast on failure; no Retry or Cancel labelled | core? | O |
| Install, Installing, Cancel install, install hint | crates/ui/src/settings/harnesses.rs:83-114,1709,1722 | HAVE | apps/zgx/ui/screens/settings/providers.luau:424 `ds.ProviderCard.InstallRow(... agents.install(a.id)`; host has `agents.cancel_install` | - | O |
| Auto-resume after usage limits | crates/ui/src/settings/harnesses.rs:1259 | PARTIAL (Mac proof U27-M12) | U27b: Providers row, host `settings.auto_resume` (the first LimitResumes off WatchLimitResumes, then let go) and SetAutoResumeLimits in ENGINE_METHODS (Rust allowlist test); this computer's only (hidden for another device); ui/tests/settings_in_place.test.luau "Auto-resume"; the live engine read not run here | core? | B |
| fx hint "Configure your model provider with fx login" | crates/ui/src/settings/harnesses.rs:1503 | MISSING | searched `fx login`: empty | template? | O |
| Instances on a row: Uses default login, Sign in, Edit, Delete with confirm | crates/ui/src/settings/harnesses.rs:583-713 | MISSING | searched `ProviderInstance`, `provider_instance` in ui and src: empty | core? | O |
| Provider instances error strip with Retry | crates/ui/src/settings/harnesses.rs:1839,1872 | MISSING | same search: empty | core? | O |
| Agent updates error strip with Retry updates | crates/ui/src/settings/harnesses.rs:1924,1934 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:457 `ds.ProviderCard.Unavailable` covers the load; no updates only strip | template? | O |
| Completion: Use $ for skills | crates/ui/src/settings/completion.rs:40 | HAVE | apps/zgx/ui/screens/settings/providers.luau:654 `completion("dollar")`, read at apps/zgx/ui/screens/chat/composer.luau:1101; zgx own store; in a dialog | - | B |
| Completion: Separate / commands | crates/ui/src/settings/completion.rs:46 | HAVE | apps/zgx/ui/screens/settings/providers.luau:659 `completion("separate")`, read at apps/zgx/ui/screens/chat/composer.luau:539 | - | B |
| Accounts section with usage per account | crates/ui/src/settings/accounts.rs:1778 | HAVE | apps/zgx/ui/ds/provider_card.luau:106 `meter(`, apps/zgx/ui/screens/settings/providers.luau:317 `accounts`; host `agents.load` | - | B |
| Active mark "In use" | crates/ui/src/settings/accounts.rs:1165 | HAVE | apps/zgx/ui/screens/settings/providers.luau:324 `active` | - | B |
| Switch to this account | crates/ui/src/settings/accounts.rs:1292,1342 | HAVE | apps/zgx/ui/screens/settings/providers.luau:355 `agents.switch(id, acc.id)` | - | O |
| Remove account | crates/ui/src/settings/accounts.rs:1308 | HAVE | apps/zgx/ui/screens/settings/providers.luau:360 `agents.remove(id, acc.id)` | - | O |
| Account actions menu | crates/ui/src/settings/accounts.rs:1246 | HAVE | apps/zgx/ui/ds/provider_card.luau:285 `ui.menu(Menu.panel {` with switch :296, remove :319, used by apps/zgx/ui/screens/settings/providers.luau:241 | - | O |
| Usage meters: Session and Week, resets tooltip | crates/ui/src/settings/accounts.rs:126,1951 | HAVE | apps/zgx/ui/ds/provider_card.luau:83 `resets_at`, :106 meter | - | B |
| Usage states: Checking usage, Usage unavailable, Credentials unavailable | crates/ui/src/settings/accounts.rs:1089-1100 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:353-379 limit reached and reset lines; searched `usage_unavailable`, `checking` per account: only page level `unavailable` at :1044 | template? | B |
| Refresh usage button | crates/ui/src/settings/accounts.rs:1796 | MISSING | searched `refresh` in apps/zgx/ui/ds/provider_card.luau and apps/zgx/ui/screens/settings/providers.luau: empty | template? | B |
| Sign-in dialog: waiting, Reopen sign-in page, paste code, Add account, Verifying, Retry, Close | crates/ui/src/settings/accounts.rs:309-323,1453-1575 | HAVE | apps/zgx/ui/screens/settings/providers.luau:264 `on_open_page`, :340 `on_code`, :343 `settle`; inline on the card, not a dialog | - | O |
| Add an API key, Paste a key, Save key | crates/ui/src/settings/accounts.rs:159,950,1039 | HAVE | apps/zgx/ui/screens/settings/providers.luau:291 `agents.set_key(id, var, value)` | - | O |
| Sign in or Signed in or Not signed in line | crates/ui/src/settings/accounts.rs:1616-1625 | HAVE | apps/zgx/ui/screens/settings/providers.luau:270 `signed_in`, :273 `signed_in_as`, :282 sign out | - | O |
| Retry loading accounts | crates/ui/src/settings/accounts.rs:1673 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:457 Unavailable retry reloads all, no per card retry | template? | O |
| Native sub-agents per agent | crates/ui/src/settings/routing.rs:1147 policy in Routing | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:639 `SetNativeSubagents` a per agent switch; gpui has a three way policy on Routing, and no caller of that RPC in crates/ui | core? | - |
| Add provider button | crates/ui/src/settings/harnesses.rs:317 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:435 `settings.providers.add.row_label` opens a registry page, not the wizard | core? | O |
| Wizard: step bar Provider, Identity, Config, Sign in | crates/ui/src/settings/add_provider.rs:54-57 | MISSING | searched `Identity`, `Instance ID` in apps/zgx/ui/screens/settings/add_agent.luau: empty | core? | O |
| Wizard: choose harness, Not installed, search agents | crates/ui/src/settings/add_provider.rs:168,848,877 | PARTIAL | apps/zgx/ui/screens/settings/add_agent.luau:264 search over registry only; built in harnesses are not instance targets | core? | O |
| Wizard Identity: Label, Instance ID, Accent color | crates/ui/src/settings/add_provider.rs:963-980 | MISSING | no ProviderInstance in zgx (search above) | core? | O |
| Wizard Config: Binary path, separate home, Launch arguments, Environment | crates/ui/src/settings/add_provider.rs:1011-1036,1102 | MISSING | same search: empty; env exists only for registry agents, apps/zgx/ui/screens/settings/providers.luau:685 | core? | O |
| Wizard Sign in step: Done, Skip for now | crates/ui/src/settings/add_provider.rs:1147 | MISSING | same search: empty; sign in happens on the card after adding | core? | O |
| Wizard Edit provider | crates/ui/src/settings/add_provider.rs:1249 | MISSING | same search: empty | core? | O |
| Add provider footer pointer text | crates/ui/src/settings/add_provider.rs:1279 | MISSING | none in apps/zgx/ui/screens/settings/add_agent.luau | template? | O |
| ACP: search registry, rows, install states | crates/ui/src/settings/add_provider/acp.rs:743,931-941 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:97 `registry_page`, :165 `add.added`, host `acp_registry.load`, `acp_registry.add` calling ListAcpRegistry, AddAcpAgent | - | O |
| ACP: agent detail, Docs, Source, Version, Distribution | crates/ui/src/settings/add_provider/acp.rs:1007,1149-1195 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:309-334 facts by, version, license, source, runs, checked | - | O |
| ACP: no checksum warning | crates/ui/src/settings/add_provider/acp.rs:993 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:295 `add.checked.none` | - | O |
| ACP: Local ACP command, Executable, Arguments, env | crates/ui/src/settings/add_provider/acp.rs:773-797 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:544 `own_page`, name, command, env, through `acp_registry.add_own` (AddOwnAgent) | - | O |
| ACP: Enter manually by registry ID | crates/ui/src/settings/add_provider/acp.rs:754-761 | MISSING | no ID field in apps/zgx/ui/screens/settings/add_agent.luau | template? | O |
| ACP: sign-in methods step, Retry sign-in, Cancel | crates/ui/src/settings/add_provider/acp.rs:1235-1267 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:285 `login_methods`, :288 `on_sign_in_with` on the card; not a wizard step | template? | O |
| ACP: empty result, No compatible agents found | crates/ui/src/settings/add_provider/acp.rs:883 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:216 `add.no_match_title` | - | O |

### Tools

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Hero art, wires that light up | crates/ui/src/settings/tools/art.rs:85 | PARTIAL | U27: apps/zgx/ui/screens/settings/tools.luau status card (headline, body, tag, Turn all) without gpui's wire art (tools/art.rs); look U27-M3 | core? | - |
| Status headline: Saving, Every tool is live, No Zeron tools | crates/ui/src/settings/tools.rs:271-290 | HAVE | U27: `#tools-headline` Saving…, Every tool is live, N of M tools on, No Zeron tools; ui/tests/settings_tools.test.luau | core? | - |
| Turn all on, Turn all off | crates/ui/src/settings/tools.rs:343,349 | HAVE | U27: `#tools-all-on`, `#tools-all-off`; Computer and Device hub left to their own pages (gpui flips them too); test | core? | - |
| Group row: switch, count, opens | crates/ui/src/settings/tools.rs:572,712 | HAVE | U27: zeron_proto's listed groups from host `settings.tool_groups` (src/settings.rs, Rust test), counts from proto's `received`, mono count, switch, open chevron; test (falsified) | core? | - |
| Group state tag: SAVING, ALL LIVE, PARTIAL, OFF | crates/ui/src/settings/tools.rs:682-688 | HAVE | U27: the status card's tag; a group's count reads n/m while partial | core? | - |
| Single tool switch | crates/ui/src/settings/tools.rs:526 | HAVE | U27: each tool's switch to `disabledTools`; test | core? | - |
| Note: whole group off, your choices kept | crates/ui/src/settings/tools.rs:496 | HAVE | U27: `#tools-off-<group>`; test | core? | - |
| Note: Off while X is off | crates/ui/src/settings/tools.rs:526 | HAVE | U27: a tool whose `needs` is off says so and is held; test | core? | - |
| Linked groups: Same switch as Settings > Computer or Device hub | crates/ui/src/settings/tools.rs:376-386 | PARTIAL | U27: Computer's note and Open to Settings > Computer use, its switch read-only here; Device hub's note only (U28 builds that page) | core? | - |
| Applies to every chat line, Loading, error strip | crates/ui/src/settings/tools.rs:100,731-737 | HAVE | U27: page line (gpui's SUBTITLE), Loading…, Callout with Retry, "Could not save" on a refusal | core? | - |

### Agent profiles

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| New profile header button | crates/ui/src/settings/agent_profiles.rs:96 | HAVE | screens/settings/agent_profiles.luau `#profile-new`; apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Profile list, empty text, intro line | crates/ui/src/settings/agent_profiles.rs:1353,1486 | PARTIAL | List and intro proven (apps/zgx/ui/tests/settings_agent_profiles.test.luau); the empty text is wired, untested | core? | A |
| Reorder profiles | crates/ui/src/settings/agent_profiles.rs:559 | HAVE | host `profiles.reorder`; apps/zgx/ui/tests/settings_agent_profiles.test.luau; Linux Dev | core? | A |
| Edit a row | crates/ui/src/settings/agent_profiles.rs:1447 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Global System prompt with Save | crates/ui/src/settings/agent_profiles.rs:279-301 | HAVE | host `profiles.system_prompt`/`set_system_prompt`; apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Editor: Name | crates/ui/src/settings/agent_profiles.rs:961 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Editor: Agent select | crates/ui/src/settings/agent_profiles.rs:617,968 | PARTIAL | ds.Select of the catalog's agents, no brand marks (gpui's have them); untested | core? | A |
| Editor: Model select, Keep current | crates/ui/src/settings/agent_profiles.rs:644-651 | PARTIAL | wired, untested | core? | A |
| Editor: Mode select | crates/ui/src/settings/agent_profiles.rs:679 | PARTIAL | wired with each mode's hint, untested | core? | A |
| Editor: Effort select | crates/ui/src/settings/agent_profiles.rs:704 | PARTIAL | wired, untested | core? | A |
| Editor: harness option selects | crates/ui/src/settings/agent_profiles.rs:738-750 | PARTIAL | wired in pairs, untested | core? | A |
| Editor: Instructions | crates/ui/src/settings/agent_profiles.rs:843 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau (filled and saved); token count when opened out (Linux Dev "~3 / 4K tokens") | core? | A |
| Editor: When to use | crates/ui/src/settings/agent_profiles.rs:850 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Editor: folded rows, Tools summary | crates/ui/src/settings/agent_profiles.rs:906-934 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau ("3 off", folded rows, Escape folds first); Linux Dev | core? | A |
| Profile tools: Zeron tools list | crates/ui/src/settings/agent_profiles.rs:1042 | HAVE | host `profiles.tools` (zeron_proto `listed_tool_groups`, GetToolSettings ceiling); apps/zgx/ui/tests/settings_agent_profiles.test.luau; Linux Dev | core? | A |
| Profile tools: Claude built-in, asked from Claude Code | crates/ui/src/settings/agent_profiles.rs:1141-1149 | HAVE | ListHarnessTools; apps/zgx/ui/tests/settings_agent_profiles.test.luau; Linux Dev | core? | A |
| Profile tools: MCP servers, none in config | crates/ui/src/settings/agent_profiles.rs:1180-1183 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |
| Profile tools: Not found group | crates/ui/src/settings/agent_profiles.rs:1224 | PARTIAL | host `unlisted_rules`; wired, untested | core? | A |
| Editor: Remove with confirm, Cancel, Save, name required | crates/ui/src/settings/agent_profiles.rs:520,798-824 | HAVE | apps/zgx/ui/tests/settings_agent_profiles.test.luau | core? | A |

### Routing

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Roles table header: Role, Harness, Model, Reasoning, Quota | crates/ui/src/settings/routing.rs:498-511 | PARTIAL (Mac proof U27-M11) | U27b: screens/settings/routing.luau, Get/SetRoutingSettings in ENGINE_METHODS (Rust test); each role a row with its picks under its name (Settings' measure), no table header; ui/tests/settings_routing.test.luau | core? | - |
| Role row: harness select with Off, Same as parent | crates/ui/src/settings/routing.rs:710-711 | HAVE | U27b: Harness for <role>: Off (agent decides), Same as parent, each offered agent (host `routing.harnesses`, ACP left out as gpui); test | core? | - |
| Role row: model select | crates/ui/src/settings/routing.rs:758 | HAVE | U27b: Model for <role>: Default and the agent's models (`review.models`); test | core? | - |
| Role row: reasoning select | crates/ui/src/settings/routing.rs:825-831 | HAVE | U27b: Reasoning for <role>: Default and the model's levels, else the agent's; shown only where there are levels; test | core? | - |
| Role row: quota cell, no data note | crates/ui/src/settings/routing.rs:528,561 | PARTIAL | U27b: bar and "Codex 42% · resets …" or "<agent>: no quota data" from PreviewRoutes (host `settings.routing_preview`, Rust test); gpui also falls back to the Usage page's local account snapshot, which zgx's page doesn't read | core? | B |
| Off row: agent picks harness and model, Parent's model | crates/ui/src/settings/routing.rs:606-615 | HAVE | U27b: "Agent picks harness and model for this role", "Parent's model · Parent's reasoning"; test | core? | - |
| When out of quota select, Recommended badge | crates/ui/src/settings/routing.rs:876-927 | HAVE | U27b: select with each policy's detail, Native's label "(Recommended)" as gpui's trigger says it; test | core? | - |
| Fallback list, Add, Remove | crates/ui/src/settings/routing.rs:937,1002,1068 | HAVE | U27b: numbered list, Remove each, Add fallback with the agents' models not listed; test | core? | - |
| Mid-run limit | crates/ui/src/settings/routing.rs:946 | HAVE | U27b: Segmented Ask, 10 s, 30 s; test | core? | - |
| Claude Code native sub-agents policy | crates/ui/src/settings/routing.rs:1124-1172 | HAVE | U27b: Routing's Native sub-agents select (RoutingSettings.native); Providers' per-agent switch is another engine setting (SetNativeSubagents), kept; test | core? | - |
| What agents are told preview | crates/ui/src/settings/routing.rs:1182-1189 | HAVE | U27b: PreviewRoutes' guidance in mono, "Nothing yet" while nothing is routed; test | core? | - |
| Delegation depth stepper | crates/ui/src/settings/mission_delegation.rs:146,167 | HAVE | U27b: NumberStepper 1 to 5, Get/SetDelegationSettings in ENGINE_METHODS; test | core? | - |
| Delegated tasks per chat stepper | crates/ui/src/settings/mission_delegation.rs:155,174 | HAVE | U27b: NumberStepper 1 to 32; test | core? | - |

### Code review

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Reviewer select (Default, profiles) | crates/ui/src/settings/code_review.rs:189-205 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/code_review.luau over GetReviewSettings/SetReviewSettings (`settings.engine`) and `review.reviewers`/`review.models` (zeron_proto `ReviewerOptions`); Luau `code review settings:` (2), Rust `the_reviewer_list_is_gpui_s…`; Auto names whom it picks, a saved pick the list lacks keeps its slot · was: searched `GetReviewSettings` in ui and src: empty; U27b: the header's Review now runs this pick (StartReview sent no reviewer; Rust `the_review_runs_the_reviewer_settings_chose…`, Dev "Mock · mock-1") | core? | B |
| Reviewer thinking select | crates/ui/src/settings/code_review.rs:247-271 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/code_review.luau over GetReviewSettings/SetReviewSettings (`settings.engine`) and `review.reviewers`/`review.models` (zeron_proto `ReviewerOptions`); Luau `code review settings:` (2), Rust `the_reviewer_list_is_gpui_s…`; a segmented Default + levels where gpui has its LevelSlider · was: same search: empty; U27b: the header's Review now runs this pick (StartReview sent no reviewer; Rust `the_review_runs_the_reviewer_settings_chose…`, Dev "Mock · mock-1") | core? | B |
| Reviewer model select | crates/ui/src/settings/code_review.rs:297-329 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/code_review.luau over GetReviewSettings/SetReviewSettings (`settings.engine`) and `review.reviewers`/`review.models` (zeron_proto `ReviewerOptions`); Luau `code review settings:` (2), Rust `the_reviewer_list_is_gpui_s…`; Default + the agent's models · was: same search: empty; U27b: the header's Review now runs this pick (StartReview sent no reviewer; Rust `the_review_runs_the_reviewer_settings_chose…`, Dev "Mock · mock-1") | core? | B |
| Review instructions with Save | crates/ui/src/settings/code_review.rs:359-383 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/code_review.luau over GetReviewSettings/SetReviewSettings (`settings.engine`) and `review.reviewers`/`review.models` (zeron_proto `ReviewerOptions`); Luau `code review settings:` (2), Rust `the_reviewer_list_is_gpui_s…`; Save enabled only when changed · was: same search: empty | core? | B |

### Source control

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Commit message presets: Default, Conventional, Match repo style | crates/ui/src/settings/source_control.rs:21-32 | MISSING | U27 part 3 left: nothing reads them until Write with AI exists (Generate commit message row: needs an engine permission) | core? | C |
| Instruction text | crates/ui/src/settings/source_control.rs:288 | MISSING | U27 part 3 left: as the presets | core? | C |
| Default model, Reset | crates/ui/src/settings/source_control.rs:270,298 | MISSING | U27 part 3 left: as the presets | core? | C |
| PR chat history: Keep per PR, Fresh every time | crates/ui/src/settings/source_control.rs:311-358 | MISSING | U27 part 3 left: zgx has no PR chat dock (its 14 rows MISSING, Usage C, a whole surface) | core? | C |
| New chat when idle | crates/ui/src/settings/source_control.rs:368 | MISSING | U27 part 3 left: as PR chat history | core? | C |
| While an agent is running: Safe actions only, Read-only, Allow everything | crates/ui/src/settings/source_control.rs:40-53,380 | MISSING | U27 part 3 left: with the agent busy banner row (Git page: frame and toolbar): plugin settings labels have no zh-Hans | core? | C |

### Compaction

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Compact idle chats before the cache expires | crates/ui/src/settings/compaction.rs:18,408 | HAVE | U20: screens/settings/compaction.luau, ENGINE_METHODS +Get/SetCompactionSettings; Luau `compaction settings:` x3; Linux Dev read the real engine's values | core? | A |
| Idle threshold | crates/ui/src/settings/compaction.rs:421 | HAVE | U20: segmented 100K/150K/200K; Luau `compaction settings: each change…` | core? | A |
| Let agents compact themselves | crates/ui/src/settings/compaction.rs:19,473 | HAVE | U20: the `compact` tool's switch through Get/SetToolSettings (added to ENGINE_METHODS); Luau | core? | A |
| In tasks | crates/ui/src/settings/compaction.rs:20,485 | HAVE | U20: `missions`; Luau | core? | A |
| Remind at or Check from: Off, 100K, 150K, 200K | crates/ui/src/settings/compaction.rs:504-514 | HAVE | U20: name follows `mode`; Linux Dev: Check from 100K written to the engine's harness-prefs.json | core? | A |
| Load and save error lines | crates/ui/src/settings/compaction.rs:326 | HAVE | U20: load error Callout with Retry, a refused save put back with its words under the rows (#compaction-refused); Luau `a refused change goes back…` | core? | A |

### Lab

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Lab page, summary, BETA | crates/ui/src/shell.rs:1053 label Experimental, 9574 | HAVE | U27: apps/zgx/ui/screens/settings/lab.luau "Experimental" under a Lab heading, gpui's summary, Beta badge at the title (the nav's BETA badge is the shell's row); ui/tests/settings_lab.test.luau | core? | - |
| Compact ahead of time | crates/ui/src/settings/compaction.rs:21,531 | HAVE | U27: Lab, `compactAhead` through SetCompactionSettings on Compaction's states; test (falsified) | core? | A |
| Compact new tasks: Reminder, Classifier | crates/ui/src/settings/compaction.rs:545-557 | HAVE | U27: Lab segmented `mode` threshold or classifier, Compaction's Remind at follows; test | core? | A |
| Classifier: Agent model, Jev TypeSafe, Jev OpenRouter | crates/ui/src/settings/compaction.rs:438-447 | HAVE | U27: Lab, macOS only as gpui (Keychain); `jev` set or cleared; test with platform macos | core? | A |
| Classifier model | crates/ui/src/settings/compaction.rs:458 | HAVE | U27: Lab, catalog models select on `classifier` (TitleSettings), shown while the source is Agent model | core? | A |
| Jev key: Paste key, Remove key, Keychain status | crates/ui/src/settings/compaction.rs:137,270-299 | HAVE | U27: Lab, `jevApiKey` write-only from the clipboard, Remove key, Key saved or No key with the source's address; test | engine? | A |
| Agents use the full token | crates/ui/src/settings/compaction.rs:579 | HAVE | U27: Lab, Agent access, `agentsUseFullToken` through SetToolSettings; test | core? | - |
| App API switch | crates/ui/src/settings/compaction.rs:597 | MISSING | U27 left on purpose: acceptance list, App API on Beta stays off | core? | - |
| Zeron Beta row, Open | crates/ui/src/settings/compaction.rs:616-634 | MISSING | dropped on purpose (guess): zgx is the Beta itself, so nothing here opens it | - | - |

### Computer use

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Status hero: available, needs permission, reconnecting, unavailable | crates/ui/src/settings/computer.rs:160-217 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); `settings.computer_status` (src/settings.rs, gpui's availability_view/needs_setup/status_line ported over zeron_proto types, Rust `the_computer_status_reads_as_gpui_says_it`); no local permission check, no Set up · was: searched `GetComputerSettings`, `computer_settings` in ui and src: empty | engine? | B |
| Computer control toggle, any chat | crates/ui/src/settings/computer.rs:1201,1732,1756 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); round trip falsified · was: same search: empty | engine? | B |
| Set up button, permission setup notice | crates/ui/src/settings/computer.rs:1275-1280 | MISSING | (U25 part 2, left: permission setup is macOS native, plan U25-M23) · was: same search: empty | engine? | B |
| Permissions: Accessibility, Screen Recording, Input Monitoring rows and guide | crates/ui/src/settings/computer.rs:37-45, permission_guide.rs:375 | MISSING | (U25 part 2, left: macOS permission rows and guide, plan U25-M23) · was: same search: empty | engine? | B |
| Reconnected count line | crates/ui/src/settings/computer.rs:1292 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); the attention row's detail, from `settings.computer_status` (Rust test) · was: same search: empty | engine? | B |
| Developer access for Zeron browser | crates/ui/src/settings/computer.rs:1228,1767 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); `browserDeveloperAccess` · was: same search: empty; apps/zgx/ui/screens/settings/browser.luau:201 inspectable is another setting | engine? | B |
| Always-allowed apps list, Remove, empty | crates/ui/src/settings/computer.rs:1001,1061,1769 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); name, bundle id, Remove, the empty line; no app icons (monitor glyph, gpui's fallback) · was: same search: empty | engine? | B |
| Getting started, three steps, Got it, Show and Hide guide | crates/ui/src/settings/computer.rs:1551-1617 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); three steps, Appshots line, Got it and Show/Hide guide; acknowledged is this app's persist `guide_acknowledged` (carried) · was: same search: empty | engine? | B |
| Recent Computer actions: effects, Refresh, Load older, Show and Hide history | crates/ui/src/settings/computer.rs:93-97,851-983,1628 | MISSING | (U25 part 2, left: GetComputerAuditHistory paging and gpui's history titles not built; Usage B) · was: same search: empty | engine? | B |
| Advanced: Desktop driver, revision, host | crates/ui/src/settings/computer.rs:261-272,1677-1694 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); Show/Hide, revision against this build's and the registered host, from `settings.computer_status` · was: same search: empty | engine? | B |
| Advanced: Desktop abilities | crates/ui/src/settings/computer.rs:1705-1715 | MISSING | (U25 part 2, left: capability summary not built; Usage B) · was: same search: empty | engine? | B |
| Cursor colors: Stock, Custom, Fill, Rim, Reset | crates/ui/src/settings/computer.rs:1150-1155,1332-1371 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); Stock/Custom, Fill and Rim (#rrggbb normalized), Reset; nothing applies them until the zgx desktop host (U25-M22) · was: same search: empty | engine? | B |
| Preview: auto show, Compact, Large | crates/ui/src/settings/computer.rs:1399-1445 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); auto switch, Compact/Large, Reset; no preview card yet (U25-M22) · was: same search: empty | engine? | B |
| Placement: Floating card, Rail plus thumbnail | crates/ui/src/settings/computer.rs:1466-1487 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); Floating card / Rail + thumbnail, Reset · was: same search: empty | engine? | B |
| Click sounds: Foreground, Foreground and background, Off | crates/ui/src/settings/computer.rs:1518-1538 | PARTIAL (Mac proof U25-M21) | (U25 part 2) screens/settings/computer.luau over GetComputerSettings/SetComputerSettings (`settings.engine`), editable only on macOS as gpui's; Luau `computer use settings:` (4); this app's persist `click_sounds` (carried from gpui's `computerClickSounds`); nothing plays them until the zgx desktop host (U25-M22) · was: same search: empty | engine? | B |

### Voice

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Codex voice device select, local and remote hosts | crates/ui/src/dictation/model.rs:373,399, shell.rs:9490 | PARTIAL (Mac proof U28-M10) | U28: screens/settings/voice.luau `voice_hosts`: This device, then each of your other devices, disabled offline or without remote voice (host `voice.remote` → src/sessions.rs `device_supports(id, zeron_proto::voice::remote::CAPABILITY)`), a saved one gone as unavailable; key `codex_voice_device` (U29 migration row `codexVoiceDevice`); Luau voice `voice settings: gpui's rows…`. Nothing in zgx starts a call yet (### Voice below), so the choice is kept, not used · was: searched `Codex voice`, `VoiceConfig` in ui and src: only apps/zgx/src/sessions.rs:81 hiding a call's orchestrator chat | core | D |
| Codex voice style select | crates/ui/src/dictation/model.rs:340,423 | PARTIAL (Mac proof U28-M10) | U28: screens/settings/voice.luau `M.VOICES` (gpui's `DEFAULT_VOICES`), Codex default first, a saved one kept; key `codex_voice` (U29 row `codexVoice`); Luau voice `…the voice style is kept` (Maple chosen). Kept, not used: no call in zgx yet · was: same search | core | D |
| Dictation switch, model download progress | crates/ui/src/dictation/model.rs:438-494 | PARTIAL (Mac proof U28-M8) | U28: screens/settings/voice.luau: the switch downloads the model first ("670 MB download", "Downloading · 168 of 670 MB", a progress bar, pressed again: Cancel, "Download cancelled."), then turns Dictation on (even with the page left meanwhile); off keeps the model; host src/voice.rs `voice.download` / `voice.cancel` fetches gpui's pinned crates/voice/model.json files into the same folder (`<engine data>/models/parakeet-tdt-0.6b-v3-int8`), size and sha256 checked, `verified` marked last; Luau voice `voice settings: gpui's rows…`, Rust voice `a_download_checks_each_file…` (served locally: a tampered file is refused and not kept, cancel), `the_pinned_model_is_gpui_s…`. A real 670 MB download is the Mac's U28 review: a host without Voice's calls (older than the page) shows the page, says Dictation isn't available here, and throws nothing (Luau voice `Settings → Voice on a host without Voice's calls…`, falsified). · was: searched `dictat`, `Hold to dictate`, `Microphone`, `speech_model`: empty | core | D |
| Microphone select, Disconnected microphone | crates/ui/src/dictation/model.rs:286-300,516 | PARTIAL (Mac proof U28-M9) | U28: screens/settings/voice.luau `M.input_options`: System default (with the default's name), each microphone, a saved one unplugged as "Disconnected microphone", polled every 3 s while shown; key `dictation_input`; Luau voice `…the microphone lists the system's first…`. The host lists none outside a mock (`voice.inputs`: zgx has no recorder yet, src/voice.rs), so on the Mac the list is System default only until crates/voice is wired · was: same search: empty | core | D |
| Dictation shortcut row | crates/ui/src/dictation/model.rs:561 | HAVE | U28: screens/settings/voice.luau Shortcut row, ds/shortcut_recorder over `dictation_key` (default `cmd+d`, gpui's `mod-d`; U29 row `keymap.toggleDictation`); also Settings → Shortcuts' Voice section, Hold to dictate, with a Change that opens Voice and a refusal of its keys for a shell shortcut (Luau voice `Settings → Shortcuts lists Hold to dictate…`) U28 review: a combination the shell, a command or the palette holds, or the composer's own (⌘Enter, ⌘A/C/V/X/Y/Z, ⌘/⌥ arrows), is refused in gpui's words ("… is already assigned to …", "… is reserved for the composer."), the key kept (Luau voice `Settings → Voice's shortcut refuses keys…`, falsified). · was: same search: empty | core | D |
| Speech model, Parakeet v3, Remove | crates/ui/src/dictation/model.rs:580-595 | HAVE | U28: screens/settings/voice.luau Speech model section while the folder exists ("Parakeet v3 · 670 MB"), Remove (`voice.remove`: refused `busy` while dictating, `remove_failed`), Dictation off with it; Luau voice `…Remove takes it away`, Rust voice `the_pinned_model…` (remove, gone already is fine) · was: same search: empty | core | D |

### Device hub

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Device hub switch | crates/ui/src/settings/device_hub.rs:622 | HAVE | U28: screens/settings/device_hub.luau over `ConfigureDeviceHub { enabled }` (src/settings.rs ENGINE_METHODS opens ListHubDevices, ConfigureDeviceHub, TestDeviceHost; src/device.rs answers them, the host's mock hub on a mock Dev, `outdated` from an engine without them); reads the hub back; Luau device_hub `device hub settings: gpui's rows…`; Rust settings `device_hub_s_methods_are_settings_and_go_to_the_hub`, device `an_old_engine_reads_outdated…`. Live hub start on the Mac: U28-M2 · was: searched `HubDevice`, `device_hub`, `DeviceHost`: empty | core | D |
| Tool rows: Running, Required, Installed | crates/ui/src/settings/device_hub.rs:575-579 | HAVE | U28: screens/device/model.luau `version_rows` from the local host's `tools.hub`; Luau device_hub `…gpui's rows…` · was: same search: empty | core | D |
| Check versions, Update to vN, update failed | crates/ui/src/settings/device_hub.rs:22,664-693 | PARTIAL (Mac proof U28-M2) | U28: Check versions (`ListHubDevices inspectOnly`), Update to the required version (`ListHubDevices` without inspectOnly), "Update failed" line; Luau device_hub `a failed update says so…`. A real update is the Mac's · was: same search: empty | core | D |
| Platform support, Refresh | crates/ui/src/settings/device_hub.rs:748-759 | PARTIAL (Mac proof U28-M2) | U28: model.luau `platform_status` (Xcode / Android: not detected, no simulator, no AVD, ready) on device_hub and the wizard, Refresh lists again; Luau device_hub, device_tab. Real Xcode and Android SDK readings are the Mac's · was: same search: empty | core | D |
| Agent device access | crates/ui/src/settings/device_hub.rs:791-807 | HAVE | U28: `ConfigureDeviceHub { agentAccessEnabled }`, its status (installing, starting, failed detail); Luau device_hub `…gpui's rows…` · was: same search: empty | core | D |
| Auto-show floating preview | crates/ui/src/settings/device_hub.rs:21,818 | PARTIAL | U28: the switch, key `device_auto_float` (default on, gpui's `deviceAutoFloat`; U29 row `deviceAutoFloat`), kept over a launch (Luau device_hub `…the floating preview's switch is kept over a launch`). zgx has no floating device window (### Device panel), so an agent's device opens a tab either way (Defaults to record) U28 review: the switch did nothing (an agent's device opens a tab either way), so its row is no longer listed until zgx has a floating window; the key is kept and migrated (Luau device_hub `…no floating preview's switch…`). · was: same search: empty | core | D |
| Device hosts list, status, Test connection, Remove | crates/ui/src/settings/device_hub.rs:357-451,846 | HAVE | U28: device_hub.luau hosts list with each host's status (hostStatuses), Test connection (`TestDeviceHost`, its checks as lines), Remove (`ConfigureDeviceHub { deviceHosts }` without it); Luau device_hub `device hosts: …`; Rust device mock `the_mock_hub_sets_up…` (validates hosts as the engine does). A real SSH host: U28-M7 · was: same search: empty | core | D |
| Add host form: Name, SSH target, Identity file, Port, Save host, checks | crates/ui/src/settings/device_hub.rs:141-164,485-537,851 | HAVE | U28: device_hub.luau form, checked as zeron_proto `SshDeviceHostConfig::validate` (model.luau `draft`: port, id, reserved `local`, name, target, absolute identity file), Save host, a refusal under it; Luau device_hub `device hosts: Add host's form checks what's typed…` · was: same search: empty | core | D |

### Devices

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Sections: This device, Other devices | crates/ui/src/settings/devices.rs:442,447 | PARTIAL | apps/zgx/ui/screens/settings/devices.luau:170 `ds.Settings.Each(list` one list, this device by badge | template? | - |
| Device row: name, platform, Online or Offline, last seen | crates/ui/src/settings/devices.rs:271,361 | HAVE | apps/zgx/ui/screens/settings/devices.luau:176 `M.describe(d:get(), clock:get())`, ticks each minute | - | - |
| This device badge | crates/ui/src/settings/devices.rs:2 | HAVE | apps/zgx/ui/screens/settings/devices.luau:179 `ds.Badge { ui.t("settings.devices.this_device")` | - | - |
| Cloud device reads Cloud or Asleep | crates/ui/src/settings/devices.rs:3 | MISSING | apps/zgx/ui/account/sessions.luau:186 `if not d.cloud and d.platform ~= "cloud"` leaves Cloud machines out; searched `asleep`: empty | core? | - |
| Copy ID, Copied | crates/ui/src/settings/devices.rs:386,391 | MISSING | searched `copy`, `clipboard` in apps/zgx/ui/screens/settings/devices.luau: empty | template? | - |
| Rename dialog | crates/ui/src/settings/devices.rs:205-238 | HAVE | apps/zgx/ui/screens/settings/devices.luau:189 `renaming_open:set(true)`, :69 `local function rename()` | - | - |
| Empty text and scope line | crates/ui/src/settings/devices.rs:53-55,427 | HAVE | apps/zgx/ui/screens/settings/devices.luau:164 `ds.EmptyState {`; scope wording differs | - | - |

### Updates

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Version row with status | crates/ui/src/shell/settings_updates.rs:607,632-718 | HAVE | apps/zgx/ui/screens/settings/about.luau:34 `version`, :131 `host.call("about.check"` | - | O |
| Check for Updates, Download, Retry, Restart to update, Open download page | crates/ui/src/shell/settings_updates.rs:251-278,686 | HAVE | apps/zgx/ui/screens/settings/about.luau:143 `host.call("about.apply"`, comment :7 Restart to update. U29: in a released `cutover` build these drive crates/update's channel for the app (the fork's feed, src/about.rs `app_feed`; a debug cutover build has no app updater, U29 review); the decision proven against fixture manifests (Rust `about::update_tests::a_release_is_offered_as_the_checker_decides`); About says "Zeron updates itself" and its Release notes are the fork's (Luau settings_in_place "as the Zeron app itself…", falsified). A real update is Mac proof U29-M3 | - | O |
| Automatic updates switch, ZERON_AUTO_UPDATE note | crates/ui/src/shell/settings_updates.rs:174-193 | PARTIAL | U29: the behaviour under `cutover` (App updates' row); no switch drawn. Was: U27 part 5 left as U27b: src/about.rs keeps `automatic: false` on purpose; Reina's call, U27-M14 | core? | O |
| Update everything header button | crates/ui/src/shell/settings_updates.rs:49-63 | MISSING | U27 part 5 left as U27b: one door (Providers' cards); Update all restarts devices and the app (UpdateHarnesses, PrepareRestart not opened), no mock for it | core? | O |
| Agent CLIs list, Update all | crates/ui/src/shell/settings_updates.rs:304-346 | MISSING | U27 part 5 left: as Update everything | core? | O |
| Agent row Update policy | crates/ui/src/shell/settings_updates.rs:369 | HAVE | apps/zgx/ui/screens/settings/providers.luau:678 `host.call("agents.set_update_policy"` notify, auto, off, same three (harnesses.rs:61-72) | - | O |
| Agent update errors | crates/ui/src/shell/settings_updates.rs:474,508 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:308 toast on Update failure; policy failure toast at :679 | template? | O |
| Devices list: Updated above, Update on that device, Up to date, Version unknown, No paired devices | crates/ui/src/shell/settings_updates.rs:535-561 | PARTIAL (Mac proof U27-M33) | U27 part 5: About & updates' Devices section (Window frame > App updates "Devices section" row). Luau settings_in_place "Updates lists each device's Zeron…" (falsified) | core? | O |
| Updates are off in this build | crates/ui/src/shell/settings_updates.rs:111 | PARTIAL | U27b left: zgx's dev build still updates its engine (about.luau `app.not_packaged`), so gpui's "off" would be wrong there | template? | O |

### Cloud

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Cloud row: turn on, Retry, Turning off, Sandbox state, needs sync note | crates/ui/src/settings/cloud.rs:590-591,742-810 | PARTIAL | U27b left: zgx's recorded design (cloud.luau: on for every account that has it, no switch); CloudEnable/CloudDelete go to the edge (turning off deletes every sandbox), so not in a mock-only cloud; U27-M13 | core? | - |
| Usage with range select, bars, credits left, Out of credits | crates/ui/src/settings/cloud.rs:1183,1246,1297 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:34-38 ranges, :154 `cloud.usage(from, to)`, :219 `usage.out` | - | B |
| GitHub row: Connect, Reconnect, Disconnect, Try again, Cancel, needs reconnect | crates/ui/src/settings/cloud.rs:876-956 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:325 `ds.GitHubBlock {` on account/github; same device flow | - | - |
| GitHub code: copy, Open GitHub, approval wait | crates/ui/src/settings/cloud.rs:1133-1165 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:308 `ui.clipboard.write(code)`, GitHubBlock `code` | - | - |
| Repositories: count line, Choose on GitHub, refresh, Private badge | crates/ui/src/settings/cloud.rs:1008-1088 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:386-431 `repos.title`, `repos.choose`, `repos.refresh`, `repos.private` | - | - |
| Presence words: Online, Available, Asleep, Starting, Offline | crates/ui/src/cloud.rs:87-91 | PARTIAL | U27b left: Cloud's words are its sandboxes' (CloudSessions), not a Settings row zgx draws; devices say online or offline (devices.luau); for the cloud chat surfaces | core? | - |

### Billing

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Credits card: Plan credits, Extra credits, resets | crates/ui/src/settings/billing.rs:471-497 | HAVE | apps/zgx/ui/screens/settings/billing.luau:284-307 `credits.title`, `plan_label`, `extra_label` on apps/zgx/ui/account/billing.luau | - | - |
| Plan cards: Current, Switch, Choose | crates/ui/src/settings/billing.rs:521-552,833 | HAVE | apps/zgx/ui/screens/settings/billing.luau:330-356 | - | - |
| Plan line: past due, Ends, Renews | crates/ui/src/settings/billing.rs:574-588 | HAVE | apps/zgx/ui/screens/settings/billing.luau:95-99 | - | - |
| Manage subscription | crates/ui/src/settings/billing.rs:619-621 | HAVE | apps/zgx/ui/screens/settings/billing.luau:452 `plan.manage` | - | - |
| Extra credits packs stepper, Buy | crates/ui/src/settings/billing.rs:656-756 | HAVE | apps/zgx/ui/screens/settings/billing.luau:490-505 `extra.packs`, `extra.buy` | - | - |
| Change notices: Added N, You're on, won't renew | crates/ui/src/settings/billing.rs:269-284 | HAVE | apps/zgx/ui/screens/settings/billing.luau:78-87 `changed.plan`, `ended`, `will_renew`, `added` | - | - |
| Finish in your browser notice, Dismiss | crates/ui/src/settings/billing.rs:787-794 | HAVE | Stale row: apps/zgx/ui/screens/settings/billing.luau `settings.billing.pending` Callout with Dismiss; ui/tests/cloud_billing.test.luau ("Finish in your browser") | template? | - |
| Billing isn't set up, load error | crates/ui/src/settings/billing.rs:869,884 | HAVE | apps/zgx/ui/screens/settings/billing.luau:536 `load_failed`, :547 `unavailable.title` | - | - |

### Archived

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Archived list with title, time, device and location meta | crates/ui/src/settings/archived.rs:282,301 | HAVE | apps/zgx/ui/screens/settings/archived.luau:145 row; zgx adds a search box the gpui page lacks | - | - |
| Unarchive | crates/ui/src/settings/archived.rs:414-416 | HAVE | apps/zgx/ui/screens/settings/archived.luau:207 `settings.archived.restore` hover button and menu at :225 | - | - |
| Delete all with confirm | crates/ui/src/settings/archived.rs:192-215,528 | HAVE | apps/zgx/ui/screens/settings/archived.luau:289 `delete_all`, :279 body; deletes only those confirmed | - | - |
| Partial failure message | crates/ui/src/settings/archived.rs:607-608 | HAVE | apps/zgx/ui/screens/settings/archived.luau:313 `settings.archived.couldnt_delete", { n = failed }` | - | - |
| Pages: Previous, Next | crates/ui/src/settings/archived.rs:475-509 | PARTIAL | U27b left: Show more does the job (one door); Previous/Next would be a second way to page | template? | - |
| Empty state, Nothing archived | crates/ui/src/settings/archived.rs:443-451 | HAVE | apps/zgx/ui/screens/settings/archived.luau:393 `empty_title`, :394 `empty_body` | - | - |

### Playbooks

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| New playbook | crates/ui/src/shell/playbooks.rs:115-124 | MISSING | U27b left: playbooks are zeron_engine's (`playbooks::list/create`, triage), a crate apps/zgx doesn't link (its build and disk), with no engine RPC to list them; starting one seeds the composer (pages part) | plugin? | - |
| Intro line, Reveal folder | crates/ui/src/shell/playbooks.rs:152-155 | MISSING | U27b left: same as New playbook | plugin? | - |
| Playbook row: Start, Edit, Delete with confirm | crates/ui/src/shell/playbooks.rs:233-269 | MISSING | U27b left: same as New playbook | plugin? | - |

### Account

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Sync row: Enable sync, Setting up, Finish sync setup | crates/ui/src/shell/settings_account.rs:55-77 | PARTIAL | U27b left: zgx's sign-in is the sync (onboarding), with no separate setting-up or restart stage to show; the signed-out Sign in row stands for Enable sync | core? | - |
| Sign out, Removes credentials | crates/ui/src/shell/settings_account.rs:86-88 | HAVE | apps/zgx/ui/screens/settings/profile.luau:58 `local function sign_out()`, `auth.sign_out` | - | - |

### Coverage notes
- crates/ui/src/settings.rs: store for `ui-settings.json`, enums read in rows above (settings.rs:166-398 effects, frame, terminal modes, 542-568 math faces, 814 PR destinations, 1477 switcher window, 1653 harness names); no surface of its own.
- crates/ui/src/appearance.rs: applies scheme, accent, surface, writing `ui-settings.json`; no surface of its own. zgx keeps these in `ui.persist` keys (look.luau:39, material.luau:7, shell/appearance.luau:54), not shared with gpui.
- crates/ui/src/cloud.rs: Cloud presence helpers, row under Cloud.
- crates/ui/src/provider_instances.rs: engine client for instances and ACP login (LIST_PROVIDER_INSTANCES, UPSERT_PROVIDER_INSTANCE, SEARCH_ACP_REGISTRY, PREPARE_ACP_AGENT); no surface; note zgx calls a different engine path (ListAcpRegistry, AddAcpAgent).
- crates/ui/src/settings/composer.rs: remembered composer defaults per harness, no visible surface, only tests and state.
- crates/ui/src/settings/widgets.rs: shared parts for all pages (select, section, card_row, toggle, collapse, beta_badge); no own surface. zgx counterpart is apps/zgx/ui/ds/settings.luau.
- crates/ui/src/settings/search.rs: SettingId closed set; every id maps to a row above.
- crates/ui/src/settings/wallpaper.rs: folder scan and random pick, rows Wallpaper folder and Shuffle. wallpaper_colors.rs: row Match wallpaper colors.
- crates/ui/src/settings/tools/art.rs: drawing for the Tools hero row.
- crates/ui/src/shell/settings_account.rs: rows under Account. Other files read: crates/ui/src/shell/settings_updates.rs, crates/ui/src/shell/playbooks.rs, crates/ui/src/dictation/model.rs, not on my file list but they draw pages I was asked for.
- zgx only pages, not gaps: Members (screens/settings/members.luau), Plugins (screens/plugins/page.luau), Templates (screens/templates/page.luau), Themes (screens/themes/page.luau, overlaps Theme library above), Browser and History (screens/settings/browser.luau, browser_history.luau), Usage as a Settings page (screens/settings/usage.luau on `GetUsageSummary`; gpui has it as a nav page in another region), About links and Get beta updates (about.luau:367-397), Account extras (photo, name, title, member card, username, signing keys, delete account in profile.luau and signing_keys.luau), Codex banked resets (ds.ProviderCard.ResetsDialog, providers.luau:205), per-plugin settings pages drawn from a plugin's manifest (screens/plugins/settings.luau, src/plugins/settings.rs).
- zgx only rows: Wallpaper select None or Your picture with plugin wallpapers (appearance.luau:482); on General: Language (general.luau:221), Hide emails (general.luau:263), Close panel with last tab (general.luau:253, read by screens/panel/init.luau:684). rg of `close.*last tab` in crates/ui/src/settings found no gpui row. No gpui row for language or hide emails either.
- Store note for HAVE rows: engine or shared file: worktree folder, commit credit, thread naming (same RPC through `settings.engine`, ENGINE_METHODS at apps/zgx/src/settings.rs:88), desktop banners (same `ui-settings.json` keys), agent actions and accounts (host in apps/zgx/src/agents.rs), update policy. Same behaviour on zgx's own `ui.persist`, so not shared with gpui: send key, Escape stops, compact mode, files prefs, sounds, sizes, math, accent, scheme, wallpaper. A person switching apps does not carry these over.
- ENGINE_METHODS allows only commit credit, worktrees, titles, native subagents and viewport focus. GetToolSettings, GetRoutingSettings, GetReviewSettings, GetDelegationSettings, GetPredictionSettings, GetCompactionSettings, GetComputerSettings and ListAgentProfiles are all in crates/rpc/src/lib.rs, so those pages land `core?` once allowed. crates/ui/src/settings/source_control.rs calls no engine method (its choices live in gpui's settings), so a port also needs them read where the engine or Git plugin acts.
- The Lab's Agents use the full token and App API rows go through tool settings (crates/ui/src/settings/compaction.rs uses GET_TOOL_SETTINGS and SET_TOOL_SETTINGS).
- Not run: nothing was launched per the brief. Rows marked UNSURE say what run would settle them. ui/ds/provider_card.luau and ui/ds/shortcut_recorder.luau were read by grep, not line by line. plugins-builtin/github was searched by word, not read, for PR chat settings.
- Inventory rows mapped: Settings tree nav and Lab, Providers and accounts, Add provider wizard, Tools toggle, Routing, Code review, Source control, Appshots, Notifications, Archived, Cloud and Billing, Devices, Computer use, Device panel settings, Agent profiles, delegate_task settings, Compaction settings, composer predictions settings, CLI update card (Update all row), and the wallpaper row all have rows above. Inventory verdict "Appshots Có" is too generous: chord, Preview, Quick capture and walkthrough are gaps. Inventory "Source control Một phần" is really only worktree and commit credit, which sit under General here; the Source control page itself is all MISSING.
- Belongs elsewhere: Zeron-wide search `crates/ui/src/shell.rs:1868 settings_hits` covered here; `settings` slash command and Cmd+, in frame-nav or composer; `apps/zgx/ui/screens/settings/usage.luau` compared in the newchat-pages or pills region against crates/ui/src/usage.rs; PR destination effect in pr-git; Sidebar hover peek feature behaviour (crates/ui/src/shell.rs sidebar) in sidebar; profile chip and model picker tools in model-picker; Harness Update all island on Home (crates/ui/src/shell/harness_updates.rs) in newchat-pages.
- Surprise worth a look: `prefs.pull_requests` in zgx is saved but nothing reads it.


## Command palette, shortcuts, menus, dialogs, toasts, popovers, links

### Command palette: card, motion, input

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Palette opens and closes on Cmd+K (second press dismisses) | crates/ui/src/shell/command_palette.rs:506 | HAVE | apps/zgx/ui/screens/shell/init.luau:128 `view.palette:set(not view.palette:peek())`; apps/zgx/ui/ds/command_palette.luau `cmd and (k == "k"` closes from inside | - | - |
| Frosted glass card, 560 wide, over a dim scrim | crates/ui/src/shell/command_palette.rs:1655 | HAVE | apps/zgx/ui/ds/command_palette.luau:2077 `backdrop_blur = function()` on `material.frosted`, in `ui.modal` at :2106 | - | A |
| Fade and 2px rise on open (DIALOG_IN) | crates/ui/src/shell/command_palette.rs:1733 | HAVE | apps/zgx/ui/ds/command_palette.luau:2087 `opacity = { 0, 1 }, scale = { 0.97, 1 }, duration = OPEN.duration`; a 180 ms scale plus fade, not a 2px rise, same job | - | - |
| Sink out on close: fade with blur riding down, card occluded while leaving (MENU_OUT) | crates/ui/src/shell/command_palette.rs:585 | MISSING | apps/zgx/ui/ds/command_palette.luau has only an `on_mount` animation, and passes `open = props.open` straight to `ui.modal` (:2107); apps/zgx/ui/ds/dialog.luau does its own `shown` phase for this and the palette has none. Searched `exit`, `leaving`, `closing` | template? | - |
| Card top fixed as results change, only foot moves; same line as New project palette | crates/ui/src/shell/command_palette.rs:1719 | HAVE | apps/zgx/ui/ds/command_palette.luau:2110 `placement = { x = "center", y = "start"`, list height tweened `motion.tween(ui.computed(list_h), GROW)` | - | - |
| Search field with magnifier and placeholder "Search threads, commands and files…" | crates/ui/src/shell/command_palette.rs:513 | HAVE | apps/zgx/ui/screens/shell/palette.luau:515 `locale.s("shell.palette.search")`, apps/zgx/ui/ds/command_palette.luau search row | - | - |
| Cmd+K key cap at the end of the search field | crates/ui/src/shell/command_palette.rs:1554 | HAVE | U27c: palette.luau root `shortcut` = keys.combo("shell.palette") (follows a rebind), drawn by ds/command_palette.luau's field cap. Luau palette_habits "a row's keys follow"; look U27-M15 | template? | - |
| Footer legend: arrows Navigate, return Open, Esc Close | crates/ui/src/shell/command_palette.rs:1559 | HAVE | apps/zgx/ui/ds/command_palette.luau:2051 `Kbd { keys = "enter" }`, :2060 up and down, :2063 esc; verb follows the row | - | - |
| Pointer motion moves the highlight, scrolling under a resting pointer does not | crates/ui/src/shell/command_palette.rs:997 | HAVE | apps/zgx/ui/ds/command_palette.luau:1860 comment and handler "Motion alone moves the highlight" | - | - |
| Up and down wrap; first row returns to top with header visible | crates/ui/src/shell/command_palette.rs:1007 | HAVE | apps/zgx/ui/ds/command_palette.luau:1369 `k == "ArrowUp"` then `move(-1)`, "round the ends" in header comment | - | - |
| Enter activates once while held | crates/ui/src/shell/command_palette.rs:180 | HAVE | apps/zgx/ui/ds/command_palette.luau:1385 `if not e["repeat"] then activate(hi:peek(), cmd)` | - | - |
| Escape closes the palette at once and restores previous focus | crates/ui/src/shell/command_palette.rs:566 | HAVE | U27c: apps/zgx/ui/screens/shell/palette.luau root `escape_closes`, ds/command_palette.luau Escape at the root closes whatever is typed (a page opened over it still goes back first; New project's palette keeps its steps); focus back to what had it (a sidebar row, the composer). Luau palette_habits "opens over the composer", "Escape gives the keys back" (falsified) | template? | - |
| Click outside dismisses | crates/ui/src/shell/command_palette.rs:1548 | HAVE | apps/zgx/ui/ds/command_palette.luau:2106 `ui.modal` closes on backdrop (`dismiss_on_backdrop` default, zgx-script node.rs) | - | - |
| Results max height from viewport, edge fades only where rows hide | crates/ui/src/shell/command_palette.rs:1629 | HAVE | apps/zgx/ui/ds/command_palette.luau:1922 `fade = function()` "Each edge fades only where there is more to scroll that way" | - | - |
| Search term highlight in rows | crates/ui/src/shell/command_palette.rs:1597 | HAVE | apps/zgx/ui/ds/command_palette.luau:706 `hits_of` letters matched, marked per header comment | - | - |
| Row drag: lift a thread row out of the palette (palette hides under the drag) | crates/ui/src/shell/command_palette.rs:597 | PARTIAL (Mac proof U27-M16) | U27c: ds/command_palette.luau Item `drag`, palette.luau `session_drag` (the sidebar's `{ session }` payload, `split.dragging`); the palette closes once the drag holds the row (`ui.after(0)`, so the row's end is still heard). A test's drag gives no frames mid-drag: the hide and drop are Mac-proven | core? | A |
| Row drop onto a composer as @thread mention, into a split or side chat; accepted drop closes palette | crates/ui/src/shell/command_palette.rs:606 | PARTIAL (Mac proof U27-M16) | U27c: the composer's drop zone (screens/chat/shared.luau `drop_zone`) and the split take the same payload as the sidebar's; accepted, the palette stays closed and forgets the search. Not drivable in a Luau test (the modal's scope holds until a frame) | core? | A |
| Unaccepted drop returns the palette with focus; Escape cancels the drag | crates/ui/src/shell/command_palette.rs:616 | PARTIAL (Mac proof U27-M16) | U27c: let go where nothing takes it, the palette is back with its search, scope and the field's focus. Luau palette_habits "a lifted row let go" (falsified). Escape cancelling is zgx's (input_drag.rs), on the Mac list | core? | A |

### Command palette: tabs and scopes

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Tab chip: All | crates/ui/src/shell/command_palette.rs:198 | HAVE | apps/zgx/ui/ds/command_palette.luau:209 `{ id = "all", label = "ds.command_palette.scope.all" }`, with a count gpui lacks | - | - |
| Tab chip: Threads | crates/ui/src/shell/command_palette.rs:199 | HAVE | apps/zgx/ui/ds/command_palette.luau:210 `{ id = "sessions"`, called Sessions | - | A |
| Tab chip: Commands | crates/ui/src/shell/command_palette.rs:200 | HAVE | apps/zgx/ui/ds/command_palette.luau:211 `{ id = "commands"` | - | - |
| Tab chip: Files | crates/ui/src/shell/command_palette.rs:201 | HAVE | apps/zgx/ui/ds/command_palette.luau:212 `{ id = "files"`, used while root has `search`, apps/zgx/ui/screens/shell/palette.luau:513 `search = search_files` | - | - |
| Tab and Shift+Tab step tabs, wrapping | crates/ui/src/shell/command_palette.rs:1524 | HAVE | apps/zgx/ui/ds/command_palette.luau:1402 `set_scope(if e.shift then -1 else 1)` | - | - |
| Cmd+1 to Cmd+4 select tab, outranking session jumps | crates/ui/src/shell.rs:694 | HAVE | U27c: screens/shell/init.luau `shell.session_N` asks ds/command_palette.luau `scope_key(n)` first (as ⌘L's `type_path`): open at its root, the palette's Nth scope, else the jump. ⌘5 is Settings with Files shown. Luau palette_habits "with the palette open, the menu's ⌘1–⌘4" (falsified); the real key U27-M15 | core? | - |
| Key cap on each tab (Cmd+1 etc.) | crates/ui/src/shell/command_palette.rs:1496 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1566 `tooltip = ui.shortcut_text(`; a tooltip, not a cap on the chip. Shows row count and a Tab legend instead | template? | - |

### Command palette: sections and states

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Section header Recent Files (empty query, opened first then changed) | crates/ui/src/shell/command_palette.rs:810 | HAVE | apps/zgx/ui/screens/shell/palette.luau:302 `shell.palette.recent_files`, :314 opened_files then the search's answer to nothing | - | - |
| Section header Quick Actions | crates/ui/src/shell/command_palette.rs:247 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:382 `shell.palette.actions`; same job, also splits into App, Go to, Settings, Templates, Themes | template? | - |
| Section header Recent Threads (latest active, focused one aside) | crates/ui/src/shell/command_palette.rs:936 | HAVE | U27c: with nothing typed, Sessions lists chats by last activity (ds `by_recency`), the chat open left out until searched for (`search_only`, palette.luau). zgx's palette-used Recent and Pinned stay above it; the section is titled Sessions. Luau palette_habits "the chat open is left out" (falsified) | template? | A |
| Section header Threads with match ranking | crates/ui/src/shell/command_palette.rs:954 | HAVE | apps/zgx/ui/screens/shell/palette.luau:56 `shell.palette.sessions`, fuzzy ranking in apps/zgx/ui/ds/command_palette.luau header comment | - | A |
| Section headers Files and In Files | crates/ui/src/shell/command_palette.rs:251 | HAVE | apps/zgx/ui/screens/shell/palette.luau:302 and :345 `shell.palette.in_files` | - | - |
| "Searching…" or "Indexing…" status beside a section title | crates/ui/src/shell/command_palette.rs:97 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1522 `loading:get() or searching:get()` swaps the magnifier for a spinner; no words and nothing per section. apps/zgx/ui/screens/shell/palette.luau:358 retries while indexing | template? | - |
| Search failure text: "The session's device runs an older zeron", "device is unreachable", "Search failed" | crates/ui/src/shell/command_palette.rs:159 | MISSING | apps/zgx/ui/ds/command_palette.luau:757 the fail branch only `searching:set(false)`; apps/zgx/ui/screens/shell/palette.luau:325 forwards err, :363 `function() end`. rg `unreachable`, `older` in both: empty | template? | - |
| Empty: "Looking for recent files…" | crates/ui/src/shell/command_palette.rs:1463 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1105 region shows skeleton rows while loading, without these words | template? | - |
| Empty: "No recent files" with hint | crates/ui/src/shell/command_palette.rs:1465 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:1943 `nothing_in_scope` plus "elsewhere" count; generic, not this message | template? | - |
| Empty: "No results" with "Try a command, chat title, project, or device." | crates/ui/src/shell/command_palette.rs:1468 | HAVE | apps/zgx/ui/ds/command_palette.luau:1953 `ds.command_palette.empty.no_matches` with `nothing_matches`, q named | - | - |
| Min two characters before workspace search; content search waits 80 ms; retries while indexing | crates/ui/src/shell/command_palette.rs:24 | HAVE | apps/zgx/ui/ds/command_palette.luau:734 `#wanted < SEARCH_MIN`, :742 `SEARCH_WAIT`; apps/zgx/ui/screens/shell/palette.luau:335 `waits = { 500, 1000, 2000 }` | - | - |

### Command palette: every action and result kind

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Command: New chat, with shortcut cap | crates/ui/src/shell/command_palette.rs:273 | HAVE | U27c: palette.luau `key_of("shell.new_chat")` (also New project, Toggle sidebar, Archive, Settings): the cap follows Settings → Shortcuts. Luau palette_habits "a row's keys follow" (falsified) | template? | A |
| Command: New terminal | crates/ui/src/shell/terminal_tabs.rs:43 | MISSING | rg `terminal` in apps/zgx/ui/screens/shell/palette.luau: empty; Cmd+J exists but no row | template? | C |
| Command: New Claude Code CLI | crates/ui/src/shell/terminal_tabs.rs:44 | MISSING | same search; no CLI launch row | core? | C |
| Command: New Codex CLI | crates/ui/src/shell/terminal_tabs.rs:45 | MISSING | same search | core? | C |
| Command: New project, with shortcut cap | crates/ui/src/shell/command_palette.rs:275 | HAVE | apps/zgx/ui/screens/shell/palette.luau:396 `shortcut = "cmd+shift+n"`, opens add_project page | - | - |
| Command: Open settings, with Cmd+, cap | crates/ui/src/shell/command_palette.rs:276 | HAVE | apps/zgx/ui/screens/shell/palette.luau:482 `shortcut = if id == "general" then "cmd+,"`, plus one row per settings page | - | - |
| Command: Open inbox | crates/ui/src/shell/command_palette.rs:277 | MISSING | rg `inbox` in apps/zgx/ui/screens/shell/palette.luau: empty; no Inbox route in zgx | core? | C |
| Command: Open Supervisor | crates/ui/src/shell/command_palette.rs:278 | MISSING | rg `supervisor` in apps/zgx/ui/screens/shell/palette.luau: empty | engine? | C |
| Command: Open usage | crates/ui/src/shell/command_palette.rs:279 | PARTIAL | U27c: "Settings: Usage" (palette.luau's settings pages, typing "usage" finds it) opens zgx's Usage page; one door, not a second "Open usage" command. Its own row waits on the pages part (U27 part 4) | template? | B |
| Command: Tasks | crates/ui/src/shell/command_palette.rs:280 | MISSING | rg `task` in apps/zgx/ui/screens/shell/palette.luau: empty | core? | C |
| Command: Archive thread, only when a focused unarchived chat exists, shortcut cap | crates/ui/src/shell/command_palette.rs:281 | HAVE | apps/zgx/ui/screens/shell/palette.luau:424 `shell.palette.archive_session`, shown for open session not working | - | A |
| Command rows' brand and tool icons | crates/ui/src/shell/command_palette.rs:285 | HAVE | apps/zgx/ui/screens/shell/palette.luau:383 `icon = "pen-new-square"` and each row's icon | - | - |
| Result: thread row with title, time ago, project at device | crates/ui/src/shell/command_palette.rs:1298 | HAVE | apps/zgx/ui/screens/shell/palette.luau:57 `session = { status = c.status, time = c.updated, agent = c.agent, project`, device :66 | - | A |
| Result: thread row branch (setting-gated) | crates/ui/src/shell/command_palette.rs:1316 | HAVE | U27c: palette.luau reads the sidebar's Show (`ui.shared("sidebar.view")` details): branch and agent mark only while shown, as gpui's. Luau palette_habits "a row's keys follow" (falsified) | template? | A |
| Result: thread row pull request badge | crates/ui/src/shell/command_palette.rs:1324 | PARTIAL | apps/zgx/ui/ds/command_palette.luau:67 and :639 draws `pr:` but apps/zgx/ui/screens/shell/palette.luau `session_items` never sets it | core? | C |
| Result: thread row harness marks and live status | crates/ui/src/shell/command_palette.rs:1329 | HAVE | apps/zgx/ui/screens/shell/palette.luau:58 `status`, :60 `agent` | - | A |
| Search finds archived threads, marked | crates/ui/src/shell/command_palette.rs:958 | HAVE | apps/zgx/ui/screens/shell/palette.luau:87 `for _, c in now.archived`, `archived = archived`; adds Unarchive on Cmd+Enter | - | A |
| Search finds child threads (no sidebar row) | crates/ui/src/shell/command_palette.rs:959 | HAVE | U27c: palette.luau lists `now.children` (side chats) as sessions found by search only, opened in their parent (screens/chat/lanes.luau `open_thread`). Luau palette_habits "side chats come by search alone" (falsified) | template? | A |
| Search matches project, branch, device | crates/ui/src/shell/command_palette.rs:974 | HAVE | apps/zgx/ui/ds/command_palette.luau header "title over project, branch, device" | - | A |
| Search matches PR number, title and refs | crates/ui/src/shell/command_palette.rs:965 | MISSING | session_items passes no PR data; rg `pr` in apps/zgx/ui/screens/shell/palette.luau: empty | core? | C |
| Result: file row with file-type icon, name, parent folder | crates/ui/src/shell/command_palette.rs:1202 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:304 `icon = "document"`, :305 hint folder; one generic icon, no per-type icon | template? | - |
| Result: folder row reveals in files tree | crates/ui/src/shell/command_palette.rs:1097 | MISSING | apps/zgx/ui/screens/shell/palette.luau:319 "(Files: a folder isn't something it opens.)" filters dirs out | template? | - |
| Result: content line, path:line plus mono preview with match ranges | crates/ui/src/shell/command_palette.rs:1247 | PARTIAL | apps/zgx/ui/screens/shell/palette.luau:344 label is the trimmed line, :348 hint `base_name:line`; not mono, ranges not drawn from the engine's | template? | - |
| Content row opens file at line and column | crates/ui/src/shell/command_palette.rs:1076 | HAVE | apps/zgx/ui/screens/shell/palette.luau:352 `open_at(path, { line = line, column = column })`, via apps/zgx/src/files.rs:911 SearchWorkspaceContent | - | - |
| Result: Import action row, with "Import" trailing word | crates/ui/src/shell/command_palette.rs:311 | MISSING | rg `import`, `project_action`, `action` in apps/zgx/ui/screens/shell/palette.luau: only `Actions` section title | core? | - |
| Result: "Add action… · project" row | crates/ui/src/shell/command_palette.rs:315 | MISSING | same search; the editor exists at apps/zgx/ui/screens/panel/home.luau:649 but no palette row | template? | - |
| Result: Playbook row, Triage row with debug icon | crates/ui/src/shell/command_palette.rs:318 | MISSING | rg -i `playbook` across ui/screens, src, plugins-builtin: empty | engine? | - |

### Keyboard shortcuts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Cmd+D Hold to dictate | crates/ui/src/settings.rs:2277 | PARTIAL (Mac proof U28-M11) | U28: see ### Voice (composer) "Hold shortcut" · was: apps/zgx/ui/ds/composer.luau:226 has `on_dictate`; rg `dictat` in apps/zgx/ui/screens/chat/composer.luau: empty, and no key in apps/zgx/ui/screens/shell/keys.luau | core | D |
| Capture Appshot: both Command keys chord (default on Mac) | crates/ui/src/settings.rs:2280 | PARTIAL | apps/zgx/ui/screens/chat/appshots.luau:31 `ui.persist("appshots_shortcut", "ctrl+alt+space")`; global hotkey exists, chord default differs | core? | A |
| Quick Capture global key | crates/ui/src/settings.rs:2324 | PARTIAL | keys.luau `shell.quick_capture` cmd+alt+n opens Tasks' capture while the app has the keys; gpui's is a global hotkey (needs a host hotkey like Appshots', src/appshots): not in U27 | engine? | C |
| Cmd+U Random wallpaper | crates/ui/src/settings.rs:2278 | HAVE | Stale row: apps/zgx/ui/screens/shell/keys.luau `shell.random_wallpaper` cmd+u, init.luau `wallpaper.shuffle()`; Luau appearance_frame (`shell.random_wallpaper`). Real key U27-M15 | template? | A |
| Cmd+S Save file (shell level, rebindable) | crates/ui/src/shell.rs:20258 | PARTIAL | apps/zgx/ui/ds/code_editor.luau:2458 `e.cmd and k == "s"`; only while the editor has the keys, not in apps/zgx/ui/screens/shell/keys.luau so not rebindable | template? | - |
| Cmd+Shift+R Reload browser page | crates/ui/src/browser/mod.rs:67 | HAVE | apps/zgx/ui/screens/panel/browser.luau:178 `panel.reload_page`, apps/zgx/ui/screens/shell/keys.luau:48 | - | C |
| Cmd+B Toggle left sidebar | crates/ui/src/settings.rs:2284 | HAVE | apps/zgx/ui/screens/shell/init.luau:134 `fit.toggle_sidebar()`, apps/zgx/ui/screens/shell/keys.luau:38 | - | A |
| Cmd+R Toggle right sidebar | crates/ui/src/settings.rs:2285 | HAVE | apps/zgx/ui/screens/shell/init.luau:137 `fit.toggle_panel()`, apps/zgx/ui/screens/shell/keys.luau:39 | - | C |
| Cmd+E Toggle files panel | crates/ui/src/settings.rs:2286 | HAVE | apps/zgx/ui/screens/shell/init.luau:227 `panel_call("toggle_files")`, apps/zgx/ui/screens/panel/init.luau:325 | - | C |
| Cmd+J Toggle terminal | crates/ui/src/terminal/panel.rs:66 | HAVE | apps/zgx/ui/screens/shell/init.luau:228 `panel_call("toggle_terminal")`, apps/zgx/ui/screens/panel/init.luau:329 | - | C |
| Cmd+N New session | crates/ui/src/settings.rs:2288 | HAVE | apps/zgx/ui/screens/shell/init.luau:125 `route.new_chat()`, apps/zgx/ui/screens/shell/keys.luau:33 | - | A |
| Cmd+Shift+N New project (toggles the palette) | crates/ui/src/shell.rs:20467 | HAVE | apps/zgx/ui/screens/shell/init.luau:267 `add.shown:set(false)` or `add.open()`, not on settings | - | - |
| Cmd+/ Open model picker | crates/ui/src/shell.rs:20447 | HAVE | apps/zgx/ui/screens/shell/init.luau:231 `chat.open_model_picker`, apps/zgx/ui/screens/chat/init.luau:55 | - | A |
| Cmd+; Side chat | crates/ui/src/shell.rs:20453 | HAVE | Stale row: keys.luau `chat.side_chat` cmd+; (made by its screen, U21); Luau panel_home. Real key U27-M15 | core? | B |
| Cmd+I Needs you and running tray | crates/ui/src/shell.rs:20444 | MISSING | rg `cmd+i"`, `tray`, `triage` in ui/screens/shell: empty (`cmd+shift+i` is Annotate) | core? | A |
| Ctrl+Tab and Ctrl+Shift+Tab: session step, or right pane tab when pane has focus | crates/ui/src/shell/tabs.rs:721 | HAVE | apps/zgx/ui/screens/shell/init.luau:170 `panel.step_tab` first, then sidebar order, :182 and :185 | - | A |
| Ctrl+Tab held: MRU switcher overlay with thumbnail cards, release commits, Esc cancels | crates/ui/src/shell/switcher.rs:244 | HAVE | Stale row: apps/zgx/ui/screens/shell/switcher.luau (U26), init.luau `step` asks it first; Luau session_switcher (5 tests). Feel on the Mac (U26's list) | core? | - |
| Cmd+Shift+A Archive session | crates/ui/src/shell.rs:20416 | HAVE | apps/zgx/ui/screens/shell/init.luau:239 `sidebar.archive(id)`, apps/zgx/ui/screens/shell/keys.luau:35 | - | A |
| Cmd+1 to Cmd+9 Jump to session 1 to 9 | crates/ui/src/shell.rs:20427 | HAVE | apps/zgx/ui/screens/shell/init.luau:257 `sidebar.order:peek()[i]`, apps/zgx/src/shortcut_tests.rs:281 | - | A |
| Cmd held shows jump numbers on sidebar rows | crates/ui/src/shell.rs:20438 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:896 `M.jump_hints`, :891 `key_pressed` | - | A |
| Open model menu takes Cmd+digit as model slot | crates/ui/src/shell.rs:20427 | PARTIAL | ds/model_picker.luau ⌘1–9 picks the Nth row when it hears the key (hints in model_picker_in_place); in the app the menu's `shell.session_N` has the key first. U27c gave the palette that deferral (ds/command_palette `scope_key`); the picker needs the same register from its key handler and panel: not done | core? | A |
| Cmd+K Command palette | crates/ui/src/shell.rs:637 | HAVE | apps/zgx/ui/screens/shell/keys.luau:58 `shell.palette`, apps/zgx/ui/screens/shell/init.luau:128 | - | - |
| Cmd+, Settings (fixed key, toggles) | crates/ui/src/app_menus.rs:149 | HAVE | U27c: init.luau `shell.settings` leaves settings when open (`route.leave_settings`), as gpui's `toggle_settings` (also the v2 copy). Luau palette_habits "⌘, opens Settings and a second leaves"; real key U27-M15 | template? | - |
| Cmd+Q Quit | crates/ui/src/app_menus.rs:155 | HAVE | zgx-desktop app_menu.rs:834 `PredefinedMenuItem::quit(None)`, at pinned rev 99a50ad; unsaved gate is a separate row below | - | - |
| Cmd+H Hide | crates/ui/src/app_menus.rs:156 | HAVE | zgx-desktop app_menu.rs:830 `PredefinedMenuItem::hide(None)` | - | - |
| Alt+Cmd+H Hide others | crates/ui/src/app_menus.rs:157 | HAVE | zgx-desktop app_menu.rs:831 `hide_others(None)` | - | - |
| Cmd+M Minimize | crates/ui/src/app_menus.rs:158 | HAVE | zgx-desktop app_menu.rs:879 `PredefinedMenuItem::minimize(None)` | - | - |
| Cmd+W cascade: right pane surface, then focused tab, then window with unsaved gate | crates/ui/src/app_menus.rs:111 | HAVE | Stale row: init.luau `shell.close`: panel tab, split pane, then the session tab (`session_tabs.close_showing`), never the window from the chats; Luau session_tabs "closing a tab goes to the next…". Real key U27-M15 | core? | A |
| Reasoning step down and up: Cmd+-, Cmd+=, Cmd++ (modifier setting) | crates/ui/src/shell.rs:654 | MISSING | rg -i `step_reasoning`, `reasoning.*(step or shortcut)`, `effort.*(step or next)` in ui: empty. zgx binds Cmd+= and Cmd+- to zoom (apps/zgx/ui/screens/panel/browser.luau:211) | core? | A |
| Browser context: Cmd+L focus address | crates/ui/src/browser/mod.rs:62 | HAVE | apps/zgx/ui/screens/panel/browser.luau:163 `panel.focus_address`, apps/zgx/ui/screens/shell/keys.luau:47 | - | C |
| Browser context: Cmd+T new tab | crates/ui/src/browser/mod.rs:63 | HAVE | apps/zgx/ui/screens/panel/browser.luau:157 `panel.new_browser_tab`, apps/zgx/ui/screens/shell/keys.luau:46 | - | C |
| Browser context: Cmd+W close tab | crates/ui/src/browser/mod.rs:64 | HAVE | apps/zgx/ui/screens/shell/init.luau:152 `panel.close_focused_tab` | - | C |
| Browser context: Cmd+[ and Cmd+] back, forward | crates/ui/src/browser/mod.rs:65 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:1009 buttons `web.can_go_back`; rg `cmd+[` in apps/zgx/ui/screens/panel/browser.luau: empty, and those keys go to `route.back` (apps/zgx/ui/screens/shell/route.luau:4) | template? | C |
| Device screen: Cmd+R sends Command-R to simulator | crates/ui/src/device_panel/stream_view.rs:43 | MISSING | rg `SendCommand`, `DeviceScreen` in apps/zgx: empty; no Device panel | engine? | D |
| Composer text keys: arrows, Home, End, word moves, Undo, Redo, Select all, Cut, Copy, Paste, line delete | crates/ui/src/composer.rs:2196 | HAVE | apps/zgx/ui/ds/composer.luau:1786 `ui.textarea(EditorMenu.on({`, zgx's text field engine; keys not read one by one here, see composer region | - | A |
| Composer Enter or Cmd+Enter send, Shift+Enter newline (setting) | crates/ui/src/composer.rs:2280 | HAVE | apps/zgx/ui/ds/composer.luau:92 `send_with: (() -> string)?` "enter" or "mod_enter" | - | A |
| Escape stops the active agent (setting) | crates/ui/src/shell.rs:3123 | HAVE | apps/zgx/ui/screens/chat/store.luau:266 `prefs.escape_stops:peek()`, apps/zgx/ui/screens/shell/init.luau:433 | - | A |
| Unhandled Tab and Shift+Tab walk focus | crates/ui/src/shell.rs:16613 | UNSURE | zgx engine's own focus; no script handler found (`focus_next` rg in ui/screens: empty). Settle: Tab through a Dev bundle's transcript links | core? | - |
| Keys follow keyboard layout (AZERTY Cmd+1 is Cmd+&) | crates/ui/src/shell.rs:704 | UNSURE | rg -i `equivalents`, `localize`, `azerty` in apps/zgx/ui and apps/zgx/src/menu_bar.rs: only apps/zgx/src/appshots/macos.rs:309. Menu accelerator may localize in muda. Settle: AZERTY layout on a Dev bundle | core? | - |
| Shortcut rebinding, conflict refusal, per-row Reset, Restore defaults | crates/ui/src/settings/shortcuts.rs:1 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:105 `M.bind`, `M.owner`, `M.reset_all`; rows are zgx's list above, so missing shortcuts have no row. Detail in the settings region | core? | - |

### App menus

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Zeron menu: About Zeron (native panel with version and commit) | crates/ui/src/app_menus.rs:174 | HAVE | Lane Z 3fdceadf3: About Zeron in the application menu, opens Settings > About & updates (not AppKit's panel). zgx-desktop app_menu.rs:828 application menu has no About; rg `About` in apps/zgx/src/menu_bar.rs: empty. Function lives at Settings, apps/zgx/ui/screens/settings/about.luau:1 | core? | - |
| Zeron menu: Check for Updates… | crates/ui/src/app_menus.rs:176 | HAVE | 48a0dcbcb: in the application menu (zgx APPLICATION_MENU). U27 part 5: in File (zgx-desktop's app menu takes no script items, ReinaMacCredy/zgx crates/zgx-desktop app_menu.rs), opening the update prompt (Window frame > App updates). Luau update_prompt; U27-M31 | core? | O |
| Zeron menu: What's New… | crates/ui/src/app_menus.rs:177 | MISSING | rg `whats_new` in ui/screens and src: only onboarding comments (apps/zgx/ui/screens/onboarding/state.luau:42); no command | core? | D |
| Zeron menu: Settings | crates/ui/src/app_menus.rs:179 | HAVE | 48a0dcbcb: in the application menu (`menu = "Application"`). Was: apps/zgx/ui/screens/shell/keys.luau:59 `menu = "File"`; there, in File instead of the app menu | template? | - |
| Zeron menu: Services submenu | crates/ui/src/app_menus.rs:184 | HAVE | zgx-desktop app_menu.rs:828 `muda::Submenu::new("Services", true)` | - | - |
| Zeron menu: Hide Zeron | crates/ui/src/app_menus.rs:186 | HAVE | zgx-desktop app_menu.rs:830 | - | - |
| Zeron menu: Hide Others | crates/ui/src/app_menus.rs:187 | HAVE | zgx-desktop app_menu.rs:831 | - | - |
| Zeron menu: Show All | crates/ui/src/app_menus.rs:188 | HAVE | zgx-desktop app_menu.rs:832 `show_all(None)` | - | - |
| Zeron menu: Quit Zeron | crates/ui/src/app_menus.rs:192 | HAVE | zgx-desktop app_menu.rs:834 `quit(None)` | - | - |
| Quit blocked by unsaved files, revealing the file (also Dock Quit, applicationShouldTerminate) | crates/ui/src/app_menus.rs:77 | MISSING | rg `should_terminate`, `prepare_quit`, `unsaved` in apps/zgx/src/main.rs: empty; only ⌘W asks (apps/zgx/ui/screens/panel/init.luau:2138). Comment init.luau:145 says what's kept is saved as it closes; a dirty editor buffer on Quit not confirmed | core? | - |
| Edit menu: Undo | crates/ui/src/app_menus.rs:204 | HAVE | U27c: apps/zgx/src/menu_bar.rs `EDIT`: the platform's standard items in an Edit menu after File, Find under them; their keys held so a plugin's is dropped, not the bar. Rust menu_bar_tests::the_edit_menu_has_the_platform_s_items_and_keeps_their_keys; on the Mac U27-M17 | core? | - |
| Edit menu: Redo | crates/ui/src/app_menus.rs:205 | HAVE | U27c: as Undo (menu_bar.rs `EDIT`, same Rust test); U27-M17 | core? | - |
| Edit menu: Cut | crates/ui/src/app_menus.rs:207 | HAVE | U27c: as Undo (menu_bar.rs `EDIT`, same Rust test); U27-M17 | core? | - |
| Edit menu: Copy | crates/ui/src/app_menus.rs:208 | HAVE | U27c: as Undo (menu_bar.rs `EDIT`, same Rust test); U27-M17 | core? | - |
| Edit menu: Paste | crates/ui/src/app_menus.rs:209 | HAVE | U27c: as Undo (menu_bar.rs `EDIT`, same Rust test); U27-M17 | core? | - |
| Edit menu: Select All | crates/ui/src/app_menus.rs:211 | HAVE | U27c: as Undo (menu_bar.rs `EDIT`, same Rust test); U27-M17 | core? | - |
| Window menu: Minimize | crates/ui/src/app_menus.rs:217 | HAVE | zgx-desktop app_menu.rs:879 | - | - |
| Window menu: Zoom | crates/ui/src/app_menus.rs:218 | HAVE | zgx-desktop app_menu.rs:880 `maximize(Some("Zoom"))` | - | - |
| Window menu: Close Window | crates/ui/src/app_menus.rs:220 | PARTIAL | apps/zgx/ui/screens/shell/keys.luau:61 `shell.close` in File, titled Close; Window menu holds Bring All to Front instead | template? | - |

### Dialogs and confirm prompts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Dialog primitive: scrim, frosted card, dialog-in, Escape | crates/ui/src/popover.rs:851 | HAVE | apps/zgx/ui/ds/dialog.luau:102 `ui.modal`, used by screens listed below; adds close phase, danger focus on Cancel | - | - |
| Delete session? | crates/ui/src/shell.rs:17082 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:1206 `shell.sidebar.session.delete_title`; also apps/zgx/ui/screens/settings/archived.luau:451 | - | A |
| Delete all archived sessions? | crates/ui/src/settings/archived.rs:189 | HAVE | apps/zgx/ui/screens/settings/archived.luau:476 `settings.archived.delete_all_title` | - | - |
| Remove project? | crates/ui/src/shell/spaces.rs:12143 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:1169 `shell.sidebar.project.remove_title` | - | - |
| Rename project | crates/ui/src/shell/spaces.rs:12078 | HAVE | apps/zgx/ui/screens/shell/project_editor.luau:663 `shell.sidebar.project.edit.title`, a fuller editor | - | - |
| New section and Edit section (name field) | crates/ui/src/shell/sidebar_sections.rs:846 | HAVE | Stale cell (U27 part 5 read): ds/sidebar.luau `section_dialog`: New section and Edit section ask for the name in a dialog, from the view options' Create Section and a section's Edit section, as gpui's; the session menu's New section (screens/shell/sidebar.luau) is zgx's quick way. Luau sidebar_shelves "Create Section asks for a name in a dialog…" | template? | A |
| Branch modal (create or rename branch, with busy state) | crates/ui/src/shell.rs:17203 | PARTIAL | plugin: apps/zgx/plugins-builtin/git/history.luau:1444 and apps/zgx/plugins-builtin/git/view.luau:142 `branches.new_title`; create only, rename not found | plugin? | C |
| Discard working tree changes? | crates/ui/src/shell.rs:17127 | PARTIAL | plugin: apps/zgx/plugins-builtin/git/changes.luau:816 discard by paths (`discard.title_many`); not this tree-wide prompt from a worktree | plugin? | C |
| Couldn't discard changes (failure card) | crates/ui/src/shell.rs:17165 | UNSURE | plugin git apps/zgx/plugins-builtin/git/changes.luau reports through Callouts (:735); a card for this case not found. Settle: force a discard failure in a Dev bundle | plugin? | C |
| Git inline confirm: Discard or Delete untracked file | crates/ui/src/pull_requests/git.rs:2314 | HAVE | plugin: apps/zgx/plugins-builtin/git/changes.luau:816 `Dialog {`, a dialog rather than inline | - | C |
| Git inline confirm: Drop stash | crates/ui/src/pull_requests/git.rs:1011 | MISSING | rg -i `stash` in plugins-builtin/git: only `--autostash` (apps/zgx/plugins-builtin/git/service.luau:931), no stash UI | plugin? | C |
| Git confirm: Checkout commit | crates/ui/src/pull_requests/git.rs:1171 | MISSING | rg -i `checkout.*confirm` in plugins-builtin/git: empty | plugin? | C |
| Git confirm: Cherry-pick | crates/ui/src/pull_requests/git.rs:1182 | MISSING | rg -i `cherry` in plugins-builtin/git: only state detection, apps/zgx/plugins-builtin/git/service.luau:373 | plugin? | C |
| PR merge dialog (method, confirm) | crates/ui/src/pull_request_actions.rs:299 | MISSING | plugin github apps/zgx/plugins-builtin/github/viewer.luau merge rows (:1509 to :1580); rg `Dialog`, `confirm` in plugins-builtin/github: only comment deletion. Merge has no confirm dialog | plugin? | C |
| Update prompt: Checking for updates…, Couldn't check, Up to date, Can't be installed yet, available, Stable switch, ready, download page | crates/ui/src/shell.rs:15795 | PARTIAL (Mac proof U27-M32) | U27 part 5: screens/shell/update_prompt.luau, opened by Check for Updates… (Window frame > App updates rows). Luau update_prompt (3 tests, falsified) | core? | O |
| Update all dialog (harness and machine updates) | crates/ui/src/shell/harness_updates.rs:1410 | MISSING | U27 part 5 left: Update all restarts devices and the app (UpdateHarnesses, PrepareRestart); agent updates stay on Providers' cards (one door) | core? | O |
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
| ACP unverified agent armed confirm | crates/ui/src/settings/add_provider/acp.rs:50 | UNSURE | ACP path not read in apps/zgx/ui/screens/settings/add_agent.luau; settings region owns it. Settle by reading add_agent.luau's ACP branch | core? | O |
| Agent profile editor dialog and confirm delete | crates/ui/src/settings/agent_profiles.rs:886 | HAVE | Stale cell (U27 part 5 read): U19 screens/settings/agent_profiles.luau, the editor a `ds.Dialog` (New and Edit profile), Remove asked once more (`confirm_remove`); Luau settings_agent_profiles, profiles | core? | A |
| Theme import dialog "Add a theme" | crates/ui/src/settings/appearance.rs:3514 | PARTIAL (Mac proof U27-M10) | Stale cell (U27 part 5 read): U27b Add a theme dialog in screens/themes/page.luau; Luau themes_in_place | template? | A |
| Theme mapping review dialog | crates/ui/src/settings/appearance.rs:4191 | PARTIAL (Mac proof U27-M10) | Stale cell (U27 part 5 read): U27b Review mapping dialog (screens/themes/page.luau, host `themes.review`); Rust themes::tests | core? | A |
| Adjust background | crates/ui/src/settings/appearance.rs:4052 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:112 `settings.appearance.wallpaper.adjust.title` | - | A |
| Model switch dialog (other provider, fork or continue) | crates/ui/src/pickers.rs:10411 | PARTIAL (Mac proof U18-M7) | Stale cell (U27 part 5 read): U18 screens/chat/model_switch.luau, the picker's switch dialog (fork or continue) | core? | O |
| What's New dialog | crates/ui/src/shell/whats_new.rs:705 | MISSING | rg `whats_new` in ui/screens: comments only | core? | D |
| Skill dialog and confirm uninstall | crates/ui/src/shell/skills.rs:683 | PARTIAL (Mac proof U27-M28) | Stale cell (U27 part 5 read): U27 part 4 Skills page dialog and Move to Trash question; Luau skills_page | core? | B |
| Playbook delete armed | crates/ui/src/shell.rs:3872 | MISSING | rg -i `playbook` across zgx: empty | engine? | - |
| Claude Code settings popover | crates/ui/src/composer/claude_config.rs:685 | PARTIAL | U27 part 5 left: the composer region's; zgx has no Claude Code settings panel on the composer (Composer > Claude cards rows); the agent's settings are a dialog on Settings > Providers | core? | A |
| Waiting for you card | crates/ui/src/composer/waiting.rs:505 | HAVE | Stale cell (U27 part 5 read): U17 screens/chat/waiting.luau card over the pill (Composer > Answer pill and waiting card rows, HAVE) | core? | A |
| Needs you and running tray card | crates/ui/src/shell/triage.rs:893 | MISSING | U27 part 5 left: U26's recorded default, no Cmd+I tray; the Inbox page carries what needs you (Composer > Cmd+I tray rows) | core? | A |
| Watch with the Supervisor sheet | crates/ui/src/tasks/center/watch_sheet.rs:369 | MISSING | rg `supervisor` as task watcher in ui/screens: empty (zgx supervisor is engine connection) | engine? | C |
| Authority and wake log card | crates/ui/src/supervisor.rs:2882 | MISSING | same search | engine? | C |
| Add project palette (dialog role) | crates/ui/src/shell/spaces.rs:11842 | HAVE | apps/zgx/ui/screens/shell/palette.luau:400 `add.page()`, apps/zgx/ui/screens/shell/add_project.luau | - | - |

### Toasts and notices

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Toast in bottom-right corner, frosted card | crates/ui/src/toast.rs:652 | HAVE | apps/zgx/ui/ds/toast.luau:1 "in the window's bottom corner", `right = 16`, mounted apps/zgx/ui/screens/shell/init.luau:645 `ds.toast.Host {}` | - | - |
| Kind Error: danger triangle, Role Alert | crates/ui/src/toast.rs:349 | HAVE | apps/zgx/ui/ds/toast.luau:50 `danger = "danger-triangle"`; stays until put away, gpui's goes in 4 s | - | - |
| Kind Success: check | crates/ui/src/toast.rs:350 | HAVE | apps/zgx/ui/ds/toast.luau:48 `success = "check-circle"` | - | - |
| Kind Info: info circle | crates/ui/src/toast.rs:351 | HAVE | apps/zgx/ui/ds/toast.luau:47 `info = "info-circle"`; also neutral and warning tones | - | - |
| Lasts four seconds | crates/ui/src/toast.rs:28 | HAVE | apps/zgx/ui/ds/toast.luau:44 `neutral = 4000, info = 4000, success = 4000`; warning 7 s, danger until dismissed | - | - |
| Countdown pauses while pointer is over the stack | crates/ui/src/toast.rs:297 | HAVE | apps/zgx/ui/ds/toast.luau:147 `timer.paused = hovered:peek()` | - | - |
| Countdown pauses while window is inactive | crates/ui/src/toast.rs:297 | HAVE | U27 part 5: ds/toast.luau `held()`: the pointer over the stack or `ui.window.active` false. Luau toasts "a toast's countdown waits while the window isn't the one in front…" (falsified) | template? | - |
| Collapsed stack: newest in front, two older peek above, each narrower | crates/ui/src/toast.rs:29 | MISSING | U27 part 5 left ('-' usage): the stack's shape is a redesign of ds/toast (overlap, a fan on hover, a drag to dismiss) to judge beside gpui on the Mac; zgx keeps its list and hover × | template? | - |
| Hovering fans the stack into a list | crates/ui/src/toast.rs:380 | MISSING | U27 part 5 left ('-' usage): the stack's shape is a redesign of ds/toast (overlap, a fan on hover, a drag to dismiss) to judge beside gpui on the Mac; zgx keeps its list and hover × | template? | - |
| Rise in from below and fade | crates/ui/src/toast.rs:452 | HAVE | apps/zgx/ui/ds/toast.luau:258 `enter = motion.transition({ opacity = { 0, 1 }, y = { 16, 0 }` | - | - |
| Fade out, front sinking | crates/ui/src/toast.rs:464 | HAVE | apps/zgx/ui/ds/toast.luau:259 `exit = motion.transition({ opacity = { 1, 0 }, scale = { 1, 0.96 }`; shrinks instead of sinks | - | - |
| Swipe right to dismiss, short swipes spring back | crates/ui/src/toast.rs:584 | MISSING | U27 part 5 left ('-' usage): the stack's shape is a redesign of ds/toast (overlap, a fan on hover, a drag to dismiss) to judge beside gpui on the Mac; zgx keeps its list and hover × | template? | - |
| Repeat of the front toast restarts it | crates/ui/src/toast.rs:165 | HAVE | apps/zgx/ui/ds/toast.luau:7 "Showing the same message again restarts it" | - | - |
| Action button chip that runs and closes | crates/ui/src/toast.rs:506 | HAVE | apps/zgx/ui/ds/toast.luau:36 `action: { label`, Button in Card | - | - |
| Toast class: "You're out of Cloud credits" with Add credits button to Billing | crates/ui/src/cloud.rs:471 | HAVE | Stale cell (U27 part 5 read): screens/chat/composer.luau `credits_out` toast with Add credits (`chat.add_credits`, Billing); Luau composer_habits | core? | - |
| Toast class: link and id copied (Zeron link, Codex link, Harness session ID, Path) and "link is not ready yet" | crates/ui/src/shell.rs:8505 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:938 `shell.sidebar.copied`, :1006 `link_not_ready` | - | A |
| Toast class: deep link notices, "belongs to another workspace", "not found" | crates/ui/src/state.rs:4821 | HAVE | U27 part 5: src/links.rs tells `notice` (bad, with crates/notify's why; other_workspace); screens/shell/route.luau shows them as Info toasts, and "The linked conversation was not found" for a chat's link whose chat isn't here once the chats are. Luau shell_relaunch "a chat's link opens its chat; …" (falsified), Rust links::tests | core? | - |
| Toast class: "Tell the agent what to change in the composer" | crates/ui/src/shell.rs:6627 | MISSING | no such message; rg `what to change` in ui: empty | template? | - |
| Toast class: handoff failed | crates/ui/src/shell.rs:7295 | MISSING | U27 part 5 left: zgx has no hand-off (Chat header > Hand off rows, MISSING, O): nothing to fail | core? | A |
| Toast class: "The terminal opens from a chat" | crates/ui/src/shell.rs:7937 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:189 `chat.lanes.need_conversation` is the side-chat cousin; panel_call does nothing silently off a chat | template? | - |
| Toast class: "Engine not connected" and send errors | crates/ui/src/shell.rs:9621 | HAVE | Stale cell (U27 part 5 read): screens/shell/sidebar.luau `can_place`: "Engine not connected. Sidebar was not changed." (gpui's mutate notice); a send's failure is the composer's failure card (ds/composer `notice_line`, gpui's composer Notice). Luau sidebar_shelves, composer_habits | template? | A |
| Toast class: pin errors, "Pins are still syncing" | crates/ui/src/shell.rs:9932 | HAVE | Stale cell (U27 part 5 read): screens/shell/sidebar.luau `can_place` and place watch: Pins are still syncing, still syncing, pin cap, couldn't save or confirm; Luau sidebar_shelves | core? | A |
| Toast class: sign-in failed and cancel-failed | crates/ui/src/shell.rs:10684 | UNSURE | apps/zgx/ui/screens/settings/profile.luau has one toast; onboarding region of sign-in not read here | core? | - |
| Toast class: "No room for that reference here" | crates/ui/src/composer.rs:2096 | MISSING | U27 part 5 left: no zgx input that takes a reference has a length limit (the composer has none; task inputs take no `@ $ /`, U26's default), so no reference is ever cut | template? | A |
| Toast class: "Couldn't wake the Cloud agent" | crates/ui/src/state.rs:3559 | MISSING | rg `wake` near toast in ui/screens: empty | core? | - |
| Toast class: "Supervisor needs you: title" | crates/ui/src/shell/supervisor_actions.rs:194 | MISSING | no Supervisor in zgx | engine? | C |
| Toast class: PR actions, success and failure with hint, "Write a summary first", review too long | crates/ui/src/pull_request_actions.rs:140 | PARTIAL | plugin github viewer `viewer.merge.couldnt.*` inline (apps/zgx/plugins-builtin/github/viewer.luau:1580), plugin toast through SDK; wording differs | plugin? | C |
| Toast class: PR repository errors, "Enter a repository as owner/name" | crates/ui/src/pull_requests.rs:960 | MISSING | no repository picker page in plugin; pr-git region owns | plugin? | C |
| Toast class: task errors and task images | crates/ui/src/shell/task_actions.rs:93 | MISSING | no Tasks page in zgx | core? | C |
| Toast class: skill installed, skill error, playbook error | crates/ui/src/shell/skills.rs:590 | PARTIAL | U27 part 5 read: U27 part 4's Skills page toasts Copied SKILL.md and a refused Move to Trash; no install flow and no Playbooks | core? | B |
| Toast class: setup action failed | crates/ui/src/shell/actions_ui.rs:29 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:1096 toast there is port copied; setup action failure message not found | core? | - |
| Toast class: updates errors | crates/ui/src/shell/settings_updates.rs:473 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:167 `M.describe` says failures on the page; its one toast (:317) is version copied | template? | O |
| Toast class: billing success | crates/ui/src/settings/billing.rs:149 | HAVE | apps/zgx/ui/screens/settings/billing.luau:138 `toast.show { title = said, tone = "success" }` | - | - |
| Composer failure notice: red Error, amber Warning when offline, click dismisses, wraps | crates/ui/src/composer.rs:13589 | HAVE | Stale cell (U27 part 5 read): ds/composer.luau `notice_line` failure card: red Error or amber Warning (offline), a click puts it away, it wraps, Copy message (`ds.composer.notice_copy`) | template? | A |
| Transcript error chip: tile icon, red wash, label, wrapped message | crates/ui/src/transcript.rs:14208 | PARTIAL (Mac proof U24-M5) | Stale cell (U27 part 5 read): U24 ds/transcript_rows `Error`: the tile, danger wash, label, message wrapped; Luau transcript_kinds "an error is its chip…" | template? | A |
| Notice chip Copy message button, tooltip "Copy message" | crates/ui/src/notice.rs:109 | PARTIAL (Mac proof U27-M34) | U27 part 5: the transcript's error chip copies its words whole (`error-copy-<key>`, labelled Copy error so it isn't the message strip's Copy message; tooltip gpui's "Copy message"); the composer's failure card had its Copy. Luau transcript_kinds "an error is its chip…" (falsified) | template? | A |
| Notice chip action under message ("Log in") | crates/ui/src/notice.rs:151 | PARTIAL | U27 part 5 read: U24's Log in sits on the chip's header and opens Settings > Providers (U24's default); gpui's sits under the message and signs in | core? | A |

### Popover mechanics

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Floating menu surface, frosted, shared tint | crates/ui/src/popover.rs:298 | HAVE | apps/zgx/ui/ds/menu.luau:324 `glass.style(props, "menu")`, used by apps/zgx/ui/ds/dropdown.luau:830 `ui.popover(Menu.panel` | - | A |
| Menu opens with 0.14 s fade and 2px drop | crates/ui/src/popover.rs:516 | UNSURE | apps/zgx/ui/ds/dropdown.luau:830 hands motion to zgx `ui.popover`; no script animation. Settle: frame capture of a dropdown in a Dev bundle | template? | - |
| Menu exit: fade with blur riding down, dead hit testing | crates/ui/src/popover.rs:449 | UNSURE | same; dialog has its own phase, popover left to zgx | template? | - |
| Click outside dismisses, and that press does not act on what is behind | crates/ui/src/popover.rs:449 | UNSURE | `ui.popover` closes on outside press (zgx); consuming the press not confirmed. Settle: click a button behind an open dropdown in a Dev bundle | core? | - |
| Trigger press on an open popup closes and stays closed | crates/ui/src/popover.rs:162 | HAVE | apps/zgx/ui/ds/dropdown.luau:815 "(Open, a press on it closes it, as a menu's trigger does.)" `on_click = toggle` | - | - |
| Tooltip with hover delay (260 to 500 ms by caller) | crates/ui/src/settings/widgets.rs:2013 | HAVE | apps/zgx/ui/ds/command_palette.luau:1567 `tooltip_delay = 500`, apps/zgx/ui/ds/tooltip.luau:14 | - | A |
| Tooltip above variant | crates/ui/src/settings/widgets.rs:2028 | HAVE | apps/zgx/ui/ds/hover_card.luau:14 `tooltip_placement = { side = "top"` | - | - |
| Hover card with data, same frosted surface | crates/ui/src/popover.rs:687 | HAVE | apps/zgx/ui/ds/hover_card.luau:32 `glass.style(props, "menu")` | - | A |
| Submenu hover intent: 300 ms grace, safe corridor toward the child, either side | crates/ui/src/popover/hover_intent.rs:144 | HAVE | apps/zgx/ui/ds/context_menu.luau:23 "Zeron's hover intent", :97 corridor, :302 `ui.after(GRACE` | - | A |
| Nested menu beside trigger, side chosen by room | crates/ui/src/popover.rs:612 | HAVE | apps/zgx/ui/ds/context_menu.luau:39 `submenu`, apps/zgx/ui/screens/shell/sidebar.luau:1057 | - | - |
| Contained dropdown: stays inside its dialog, flips above, never covers trigger | crates/ui/src/popover/contained.rs:18 | UNSURE | zgx draws node tooltips in a popup window (apps/zgx/ui/ds/hover_card.luau:7); `ui.popover` inside a dialog's bounds not read. Settle: open ds.Select near a dialog's foot | template? | - |
| Dropdown stacks above a dialog (priority 3) | crates/ui/src/popover/contained.rs:65 | UNSURE | zgx `ui.popover` over `ui.modal` not read in the zgx source, and no in-dialog ds.Select call confirmed. Settle with the same Dev bundle check as the row above | template? | - |
| Menu keys: up, down, Ctrl+N, Ctrl+P, Enter, Cmd+Enter, Escape, Backspace | crates/ui/src/popover.rs:263 | HAVE (Mac proof Z-M2) | Lane Z: zgx da76cba3 core `ui.menu` Ctrl+N/P and Backspace out of a submenu; Cmd+Enter chooses (tested). U27 part 5: ds/dropdown and ds/context_menu take Ctrl+N and Ctrl+P as the arrows (the palette did already). Luau sidebar_shelves "a session's menu walks with Ctrl+N…" (falsified). zgx core's `ui.menu` (a section's menu) keeps the arrows alone (ReinaMacCredy/zgx crates/zgx-script menu keys); Cmd+Enter and Backspace not | template? | - |
| Menu row hover wash, fading | crates/ui/src/popover.rs:906 | HAVE | apps/zgx/ui/ds/menu.luau:25 "A row washes under the pointer", `lit` for keys | - | - |
| Keyboard highlight distinct from selected | crates/ui/src/popover.rs:945 | HAVE | apps/zgx/ui/ds/menu.luau:26 `lit` (a function) "the wash then follows it alone" | - | - |
| Menu heading, separator | crates/ui/src/popover.rs:964 | HAVE | apps/zgx/ui/ds/menu.luau:6 `Menu.Group { heading`, `Menu.Rule` | - | - |
| Key cap and key hints | crates/ui/src/popover.rs:1050 | HAVE | apps/zgx/ui/ds/kbd.luau:8 `Kbd { keys = "cmd+shift+n" }` | - | - |
| Dialog buttons: ghost, primary, danger | crates/ui/src/popover.rs:1323 | HAVE | apps/zgx/ui/ds/dialog.luau:14 "A destructive one (`tone = "danger"`)", Button | - | - |
| Skeleton rows while a menu loads | crates/ui/src/popover.rs:1375 | HAVE | apps/zgx/ui/ds/command_palette.luau header "it shows their rows' shapes while it waits"; apps/zgx/ui/ds/skeleton.luau used by apps/zgx/ui/screens/chat/session.luau | - | - |
| Error row in a menu | crates/ui/src/popover.rs:1449 | PARTIAL | apps/zgx/ui/screens/chat/where.luau:514 `r.state == "error"` per menu; no shared row | template? | - |
| Floating scrollbar rail: 3px thumb, 5 on hover, lingers 1.4 s, fades 0.26 s, drag | crates/ui/src/popover.rs:1465 | HAVE | apps/zgx/ui/ds/rail.luau:10 "a 3-point thumb, 5 under the pointer", used apps/zgx/ui/ds/file_tree.luau:3085 and apps/zgx/ui/ds/transcript.luau:56 | - | A |
| Horizontal scrollbar | crates/ui/src/popover.rs:2021 | MISSING | rg `horizontal.*rail`, `HorizontalScroll` in ui/ds: empty; apps/zgx/ui/ds/rail.luau is vertical | template? | - |
| Search highlight with explicit ranges | crates/ui/src/popover.rs:2456 | PARTIAL | fuzzy marks only; engine ranges unused, see content row | template? | - |
| Completion card for @ and $ menus | crates/ui/src/popover.rs:354 | HAVE | apps/zgx/ui/ds/composer.luau:29 "Mentions (ds/composer_mentions) open at the caret" | - | A |

### Links

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Inbound `zeron://notification/<target>`: banner click opens the chat | crates/ui/src/lib.rs:312 | HAVE | apps/zgx/src/links.rs:31 `zeron_notify::link_target(url)`, `Target::Chat`, followed at apps/zgx/ui/screens/shell/route.luau:584 | - | - |
| Inbound notification target agent updates: opens Providers | crates/ui/src/lib.rs:312 | HAVE | apps/zgx/src/links.rs:32 `AGENT_UPDATES_TARGET` to `Target::Settings("providers")` | - | O |
| Inbound `zeron://open/chat/<id>?workspace=` opens the chat in the right workspace | crates/ui/src/state.rs:4795 | HAVE | apps/zgx/src/links.rs:67 `Some(current) if current == workspace => tell(target)` | - | A |
| Link held until chats and workspace are known, then applied | crates/ui/src/state.rs:4807 | PARTIAL | U27 part 5: src/links.rs asks the engine for the open workspace again every 500 ms for 30 s; screens/shell/route.luau holds a chat's link until the chats are ready. The wait is not driven by a test (needs an engine): U27-M35 | core? | - |
| Link to another workspace, or unknown chat: toast says so | crates/ui/src/state.rs:4820 | HAVE | U27 part 5: as the deep link notices row (Toasts). Luau shell_relaunch (falsified) | core? | - |
| Bad link format: notice | crates/ui/src/state.rs:4801 | HAVE | U27 part 5: src/links.rs `refused`: "That link can't be opened" with crates/notify's why. Rust links::tests, Luau shell_relaunch | core? | - |
| Copy Zeron conversation link | crates/ui/src/links.rs:6 | HAVE | apps/zgx/src/sessions.rs:256 `conversation_link(&id, &w)`, menu at apps/zgx/ui/screens/shell/sidebar.luau:1006 | - | A |
| Copy Codex conversation link `codex://threads/` | crates/ui/src/links.rs:47 | HAVE | apps/zgx/ui/screens/shell/sidebar.luau:1015 `copy(`codex://threads/` | - | A |
| Agent markdown `zeron-file:` link opens in right root, outside-root read-only | crates/ui/src/workspace_links.rs:28 | PARTIAL | U27 part 5: a link to an absolute path outside the chat's folder opens in its panel by that path, read only (the engine's ReadWorkspaceFile for a chat target, `outsideWorkspace`): the viewer says "Read-only: outside this chat's folder." and takes no typing; tool rows, code spans' glyph and the link menu's Open the same (U24's "outside isn't a link" tests now gpui's). Luau files_in_place "a file outside the chat's folder opens read only…", transcript_kinds, chat_links, link_menus (falsified). Left: other roots (a parent chat's checkout, project roots) aren't tried, so such a path opens read only where gpui opens it editable in its owner | template? | A |
| Inline code path becomes a file link | crates/ui/src/workspace_links.rs:136 | HAVE | Stale cell (U27 part 5 read): U24 src/chat/code_links.rs (Transcript > Markdown "Inline code naming a real file becomes a link", HAVE) | template? | A |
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


## Native hosts

Search scope for every MISSING below is the brief's: `apps/zgx/ui/screens`, `ui/ds`, `ui/account`, `src`, `plugins-builtin`.

### Computer use

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Computer tools work at all with only this app open (desktop host registers with the engine) | crates/ui/src/computer/registration.rs:155 | MISSING | (U25 part 2, left: needs the zgx desktop host, plan U25-M22) the gpui-free host moved to crates/computer-host (zeron-computer-host, 169 tests on Linux); zgx registers nothing yet · was: empty: `WATCH_COMPUTER_HOST_REQUESTS`, `computer_`, `cua` in zgx src; only hits are `computer-modern` (math font) and `computers` (machines) | engine? | B |
| Task consent card: "Allow Zeron to use {app}?" or "Allow Zeron to use this Mac?" | crates/ui/src/transcript.rs:13914 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; its own card, no longer the composer's question (gpui `pending_input_request`, Rust test) · was: apps/zgx/src/chat.rs:3338 `if is_approval(questions)` is false for these options, so it falls to the generic question picker in the composer; no card, only reachable while a gpui app hosts Computer | core? | B |
| Call consent card: "Approve this tool call?" | crates/proto/src/computer/cards.rs:268 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; title, what the call would do (consent_detail), Allow once / Deny · was: same generic question path as the task card; tool and params not shown as a card | core? | B |
| Consent card app icon, or cursor tile when unknown | crates/ui/src/computer/cards.rs:260 | PARTIAL | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; the cursor tile; left: the running app's icon (macOS, plan U25-M23) · was: empty: `running_app_icon`, `consent` in zgx src and ds; generic question has no icon slot for it | core? | B |
| Elevated Risk banner with per-app reason (terminals, messages, browsers, files) | crates/ui/src/computer/cards.rs:318 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; zeron_proto `elevated_risk`, warning wash and edge (edge is the 0.28 token, gpui 0.4) · was: empty: `Elevated Risk`, `elevated_risk`, `risk` for consent in scope | core? | B |
| First-use disclosure line on the card | crates/ui/src/computer/cards.rs:349 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; until GetComputerSettings says approvedOnce, gone once one is allowed · was: empty: `COMPUTER_FIRST_USE_DISCLOSURE`, `Computer use lets Zeron` in scope | core? | B |
| Consent buttons: Allow this conversation or Allow once, Always allow (verified bundle only), Deny | crates/proto/src/computer/cards.rs:286 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; Deny, Always allow (verified bundle only), Allow filled last; each sends its proto label · was: generic question shows the option labels as sent, so "Always allow Safari" reads as a raw option; no primary or bundle-verified logic on the client | core? | B |
| Settled consent row: "Allowed X for this task", "Always allowed X", "Declined X", "Cancelled" | crates/ui/src/transcript.rs:13875 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; zeron_proto `consent_event_label`, at once on answer and after the engine's · was: empty: `consent_event_label`, `Allowed` for tools in apps/zgx/src/chat.rs; the ask leaves no row | core? | B |
| Consent send failure line on the card | crates/ui/src/transcript.rs:13852 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; Answer failed: {why}, buttons kept · was: no consent card to carry it; generic ask failure not compared | core? | B |
| Foreground approval card: "Bring {app} to the front?", Allow for this turn, No | crates/ui/src/transcript.rs:14010 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; title and detail, No / Allow for this turn, answered once; no app icon · was: same generic question path (apps/zgx/src/chat.rs:3338); no app icon or detail line | core? | B |
| Foreground outcome row: "You allowed X to come to the front" or "You kept X in the background" | crates/ui/src/transcript.rs:2505 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; zeron_proto `foreground_outcome_label` · was: empty: `foreground_outcome_label`, `come to the front` in scope | core? | B |
| Revoked row: "Desktop access revoked by you", with "(Esc)" when Escape stopped it | crates/ui/src/transcript.rs:14057 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; stop glyph in warning, (Esc) by `revoked_label` · was: apps/zgx/src/chat.rs:2558 `"system" =>` reads only a `switch` or handoff part and returns nil otherwise (`?` at line 2565), so the note never reaches the page | core? | B |
| Paused row: "Paused while you used X" | crates/ui/src/transcript.rs:14064 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; quiet cursor row · was: same system-note drop at apps/zgx/src/chat.rs:2558 | core? | B |
| Left-open row: "Left 2 Ghostty windows open" with a Show action that raises the app | crates/ui/src/transcript.rs:14067 | PARTIAL | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; the row; left: Show (activates the app, macOS, plan U25-M23) · was: same system-note drop; empty: `activate_app_named`, `windows open` | core? | B |
| Unavailable card: "Computer is unavailable for this turn" with hint | crates/ui/src/transcript.rs:14086 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; warning card with the engine's hint · was: same system-note drop | core? | B |
| Control-denied card: "Computer is off for ordinary turns", Use for this request (prefills /computer-use) | crates/ui/src/transcript.rs:14095 | PARTIAL (Mac proof U25-M20) | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; Use for this request prefills /computer-use and focuses the composer · was: empty: `Use for this request`, `capability_denied`, `COMPUTER_DENIED` in scope | core? | B |
| Setup card: "Computer control needs {permissions}" with Set up | crates/ui/src/transcript.rs:14132 | PARTIAL | (U25 part 2) ds/transcript_rows `ComputerApproval` over src/chat.rs `computer_input` (zeron_proto cards); Luau tests/transcript_computer.test.luau; the note and hint; left: naming the missing permissions and Set up (plan U25-M23) · was: same system-note drop; no Computer setup page to open | core? | B |
| Ready card: "Computer control is ready" once permissions land | crates/ui/src/transcript.rs:14121 | MISSING | (U25 part 2, left: needs this app's permission check, plan U25-M23) · was: empty: `Computer control is ready` in scope | core? | B |
| Tool row label: "Click", "Type in Ghostty", "Open an app" (one title per tool) | crates/ui/src/transcript.rs:14909 | PARTIAL | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) apps/zgx/src/chat.rs:3161 `("exec", "Used".into(), Some(format!("{}.{tool}"` shows "Used zeron.computer_click"; no action words | core? | B |
| Tool row driven-app icon, cursor glyph otherwise | crates/ui/src/transcript.rs:15458 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) generic tool row uses kind `exec`; empty: `COMPUTER_CURSOR`, app icon for tools in apps/zgx/src/chat.rs | core? | B |
| Tool detail rows, batched JS action labels, hidden output for screenshots and clipboard | crates/ui/src/transcript.rs:1118 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `computer_call_rows`, `computer_output_hidden` in zgx src; zeron-proto is a dep (apps/zgx/Cargo.toml:97), so the logic is callable | core? | B |
| `/computer-use` prefix and "Add a request after /computer-use." error | crates/ui/src/composer.rs:10835 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `computer-use`, `parse_computer_invocation` in `apps/zgx/ui/screens/chat/zeron_commands.luau` and src | core? | B |
| Send preflight: missing permission jumps to Computer setup instead of sending | crates/ui/src/composer.rs:10890 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `OpenComputerSetup`, `preflight` for computer in scope | engine? | B |
| Effort tip card: "Desktop actions are faster at Medium effort", Use Medium, Dismiss tip | crates/ui/src/composer.rs:13686 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `Desktop actions are faster`, `computer_effort_hint` in scope | core? | B |
| Preview card, live window frame over the transcript's top right | crates/ui/src/computer/preview_card.rs:564 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `ComputerPreview`, `WatchComputerEvents`, `GetComputerStillFrame` in src; stills via RPC exist, live frames come from the host | core?/engine? | B |
| Preview placeholder: "Connecting to {app}..." with spinner | crates/ui/src/computer/preview_card.rs:95 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Preview "Screen Recording is off" line with Set up pill | crates/ui/src/computer/preview_card.rs:654 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Preview status pill: "Click · Calculator · Background action" or "Temporary foreground", "Live" | crates/ui/src/computer/preview.rs:284 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Preview badge: "Agent controlling this computer", "Another conversation is controlling" (with why), "Input paused", "Reconnecting to desktop", "Desktop unavailable" with failure history | crates/ui/src/computer/preview.rs:222 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card; empty: `Input paused`, `Agent controlling` in scope | core? | B |
| Preview hover controls: menu, pop out or dock, hide | crates/ui/src/computer/preview_card.rs:814 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Preview menu: Hide for this task, Hide for all active tasks, Move to floating window, Move to sidebar | crates/ui/src/computer/preview_card.rs:438 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Preview drag to float, clamped to window, grab cursor | crates/ui/src/computer/preview_card.rs:297 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Preview green check flash when the task ends | crates/ui/src/computer/preview_card.rs:393 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Transcript column insets for the docked preview | crates/ui/src/computer/preview_card.rs:102 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no preview card | core? | B |
| Sidecar preview thumbnail under the Computer row, click pops it out | crates/ui/src/computer/thumbnail.rs:46 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `thumbnail` for computer in `ui/screens/panel`; the Computer row itself (shell/summary.rs:666) is cl-right-side's | core? | B |
| Driving glyph on sidebar row (accent, warning when paused) | crates/ui/src/computer/presence.rs:228 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `presence`, `COMPUTER_CURSOR`, `computer` in `ui/screens/shell` | core? | B |
| Driving glyph on the title bar tab | crates/ui/src/shell/tabs.rs:639 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) same search; tabs region should not count it twice | core? | B |
| Status menu item: cursor plus stacked driven-app icons, pulses while driving | crates/ui/src/computer/native/status_item.rs:232 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `NSStatusBar`, `statusItem` in zgx src; zgx docs list no status item either | engine? | B |
| Status menu: header "Computer Use Controls", "No Active Sessions" | crates/ui/src/computer/status_menu.rs:12 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no status item | engine? | B |
| Status menu: "Stop Using {app}" per app, across every chat driving it | crates/ui/src/computer/status_menu.rs:94 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no status item; empty: `ComputerRevokeDesktop` in src | engine? | B |
| Status menu: "Open chat" or "Open chat · {title}" | crates/ui/src/computer/status_menu.rs:107 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) no status item | engine? | B |
| Overlay ring and agent cursor on screen | vendor/cua-driver/crates/cursor-overlay (driven from crates/ui/src/computer/host.rs:1809) | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `set_agent_cursor`, `cua-driver` in zgx src; `cua-driver` is not spawned here | engine? | B |
| Agent cursor colors applied (fill, rim, shadow) | crates/ui/src/computer/cursor_preference.rs:18 | MISSING | (U25 part 2, left: needs the zgx desktop host, plan U25-M22) the colors are kept in Settings → Computer use; applying them is the desktop host's · was: empty: `CuaCursorStyle`, `AgentCursorColors` in scope; picker UI is cl-settings's | engine? | B |
| Activation shield: panel over the window, "Zeron is activating this window" | crates/ui/src/computer/native/shield.rs:33 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `shield` except the `shield-check` icon (apps/zgx/ui/screens/templates/consent.luau) | engine? | B |
| Escape kill switch stops the task, with its notice | crates/ui/src/computer/native/escape_monitor.rs:25 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `escape_monitor`, `CGEventTap` in zgx src | engine? | B |
| Take-over: using the driven window pauses input, resumes after | crates/ui/src/computer/preview.rs:953 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `takeover`, `user_takeover`, `TakeoverEvent` in zgx src | engine? | B |
| Permission Set up opens the right System Settings pane, per grant | crates/ui/src/computer/native/permissions.rs:185 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) apps/zgx/src/appshots/mod.rs:35 has the capture and accessibility URLs for Appshots only; no Input Monitoring URL, no Computer path | core? | B |
| Set-up failure text: "Move this app to Applications and reopen", "Quit the other copies..." | crates/ui/src/computer/native/permissions.rs:313 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `permission_setup_identity_mismatch` in scope | engine? | B |
| Native browser tool label "Use the Zeron browser" and its host | crates/proto/src/computer/presentation.rs:51 | MISSING | (U25, left: computer use is last in U25's order and was not started; plan U25-M7) empty: `computer_zeron_browser`, `browser_control` in zgx src; host is shell/browser_control.rs (cl-right-side or browser region) | engine? | B |

### Device panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Device as a right-panel tab, added from the tab menu | crates/ui/src/shell/device_tabs.rs:104 | HAVE | U28: the panel's home (zgx's door for a new tab) offers Device (letter D) while the Device built-in is on, from a chat on this computer with an engine that has devices, and none open (screens/panel/home.luau); a `device` tab kind in screens/panel/init.luau and its v2 copy, body screens/device/panel.luau; kept with the tab (state `device_target`, title); Luau device_tab `the panel's home offers a Device tab…`, `the Device built-in off takes the home's Device row away…` (also run against the v2 copy) · was: empty: `HubDevice`, `device_hub`, `simulator`, `emulator`, `simctl`, `adb`; `apps/zgx/ui/screens/settings/devices.luau` is machines, not simulators | core | D |
| Device tab unavailable reasons: only from a thread, chat's own computer, engine too old | crates/ui/src/shell/device_tabs.rs:19 | PARTIAL | U28: screens/device/model.luau `unavailable` (thread, computer, engine), panel.luau `M.unavailable`; the home leaves Device out while one holds and an open tab says the engine one (Luau device_tab `an engine without devices…`). gpui says the reason on its disabled row; zgx's home has no disabled rows, so the reason isn't said there · was: same search | core | D |
| Device tab title with description tooltip | crates/ui/src/shell/device_tabs.rs:236 | HAVE | U28: the tab's title is Rename's, else the device's, else Device; its tooltip the name and "This machine · Android 16" (gpui's `device_tab_detail`), panel init.luau and v2; Luau device_tab `the picker groups…` (hover; falsified: tooltip removed, failed at :127) · was: same search | core | D |
| Device tab Rename in its menu, inline input, Escape reverts | crates/ui/src/shell/device_tabs.rs:318 | HAVE | U28: the tab's menu has Rename once it shows a device; a field in the tab, all chosen; Enter or leaving keeps, nothing typed is the device's name again, Escape puts it back; Luau device_tab `Rename names the tab…` U28 review: no Rename with Device off (Luau device_tab `with Device off, a device's tab offers no Rename`, falsified). · was: same search | core | D |
| Agent-opened device auto-opens a tab, or floats | crates/ui/src/shell/device_tabs.rs:429 | PARTIAL | U28: screens/device/panel.luau `follow` (the hub watched while Device is on, as gpui always watches it) and panel init.luau `open_device_tab`: a device opened in a chat elsewhere gets a Device tab there (a tab on its picker takes it), the panel opened if that chat shows, never twice, never for the tab's own open, and not again once its tab was closed (gpui's `dismissed`); Luau device_tab `a device the chat's agent opens…` (falsified twice: follow removed, `shows` always false). No float: zgx has no floating device window (left) · was: same search; empty: `WatchDeviceHub` in src | core | D |
| Picker: simulators and emulators grouped by platform, Running or Stopped, Open or Start | crates/ui/src/device_panel/mod.rs:861 | HAVE | U28: model.luau `picker_groups` (per host, iOS then Android, Running first then by name, "Mac mini · iOS Simulators" with several hosts), rows "This machine · iOS 27.0 · Running", Open or Start (`OpenHubDevice`), Opening...; Luau device_tab `the picker groups…` · was: same search; empty: `ListHubDevices` in src | core | D |
| Picker empty and failed lines, "No Android virtual devices found...", Refresh devices | crates/ui/src/device_panel/mod.rs:876 | HAVE | U28: panel.luau picker: the empty line, the failed line (the hub's detail), the Android hint, Refresh devices; Luau device_tab `the picker's states…` · was: same search | core | D |
| Host note lines per host in the picker | crates/ui/src/device_panel/mod.rs:968 | HAVE | U28: model.luau `host_notes` ("Mac mini · Connection failed: Connection refused"); Luau device_tab `the picker's states…` · was: same search | core | D |
| Dismissable device error line | crates/ui/src/device_panel/mod.rs:1159 | HAVE | U28: panel.luau `#device-panel-error` with Dismiss; Luau device_tab `iOS keys go as HID usages…` · was: same search | core | D |
| Banners: host detail, "Starting X... This can take a minute." | crates/ui/src/device_panel/mod.rs:1037 | HAVE | U28: panel.luau banners: the host's detail, the booting line for this chat's devices, the host update card; Luau device_tab `the picker's states…` · was: same search | core | D |
| Loading screen: "Step 1 of 2: open device", "Step 2 of 2: connect video", progress segments | crates/ui/src/device_panel/loading.rs:29 | HAVE | U28: panel.luau `loading`: the tile, name, line, what's happening, two segments; step 1 while the hub opens it, step 2 over the screen until its first frame; Luau device_tab `the picker's states…` (step 1 held open) · was: same search | core | D |
| "Powering off device..." message | crates/ui/src/device_panel/mod.rs:1106 | HAVE | U28: More → Power off (`CloseHubDevice { shutdown }`), the message while it runs, the picker after; Luau device_tab `Rename names the tab…` · was: same search | core | D |
| "Saved screenshot to ..." toast | crates/ui/src/device_panel/mod.rs:712 | PARTIAL (Mac proof U28-M5) | U28: rail Save screenshot (`HubDeviceScreenshot`), Capturing..., the toast for 4 s; Luau device_tab `iOS keys…`. A real simulator's file is the Mac's · was: same search | core | D |
| Setup wizard: "Set up devices", three steps with step indicator | crates/ui/src/device_panel/setup.rs:619 | HAVE | U28: panel.luau `setup` (Enable, Check support, Agent control), its step tabs; Luau device_tab `the panel's home offers a Device tab; its wizard has three steps…` · was: same search; empty: `ConfigureDeviceHub` in src | core | D |
| Setup step 1: "Enable the device hub" switch with progress | crates/ui/src/device_panel/setup.rs:433 | HAVE | U28: `ConfigureDeviceHub { enabled }`, its status as it starts; Luau device_tab (wizard) · was: same search | core | D |
| Setup step 2: "Check simulator support", Xcode and Android status, Check again | crates/ui/src/device_panel/setup.rs:454 | PARTIAL (Mac proof U28-M2) | U28: platform cards (model `platform_status`), Check again; Luau device_tab (wizard); real readings the Mac's · was: same search | core | D |
| Setup step 3: "Allow agent control" switch | crates/ui/src/device_panel/setup.rs:477 | HAVE | U28: `ConfigureDeviceHub { agentAccessEnabled }`; Luau device_tab (wizard) · was: same search | core | D |
| Setup footer: Cancel, Back, Continue, Done | crates/ui/src/device_panel/setup.rs:539 | HAVE | U28: Cancel closes the tab, Back, Continue, Done (`onboardingCompleted`, Saving...); Luau device_tab (wizard) · was: same search | core | D |
| Host update card with Retry | crates/ui/src/device_panel/setup.rs:654 | HAVE | U28: panel.luau `host_update` (installing, starting, failed with its note and Retry), in the wizard and over the picker; Luau device_tab `the picker's states…` · was: same search | core | D |
| Stream view: live video of the device | crates/ui/src/device_panel/stream_view.rs:1581 | PARTIAL (Mac proof U28-M3) | U28: src/device.rs `device.stream`: `WatchHubDeviceFrames { codec: "mjpeg" }`, each JPEG decoded off the window's thread (latest wins), shown as `ui.image { src = "host:device/<key>" }` with its size on the shared `device_frames`; mock Dev: three still PNG frames (ui/assets/device) then holds. Rust device `a_frame_is_its_jpeg…`, `the_mock_hub…`; Luau device_tab `iOS keys… a frame replaces the picture`; Linux Dev. gpui's H.264 (avcc) path is not built: zgx asks for MJPEG; a real stream and its rate are the Mac's U28 review: the hub's watch and every stream are watched again on each engine connection (a restart, a late engine at launch: Rust device `the_hub_and_each_stream_are_watched_again_on_every_connection`, falsified twice); streams only while the panel shows the tab (Luau device_tab `a Device tab streams only while the panel shows it…`, falsified; Linux mock Dev: panel closed `device_frames` empty, reopened streams again). · was: empty: `WatchHubDeviceFrames`, `native_surface` in zgx src; zgx-desktop has `native_surface` (docs/native-surfaces.md, CoreVideo to Metal) but no Luau-level call here | core | D |
| Touch by pointer, scroll wheel, trackpad pinch on the screen | crates/ui/src/device_panel/stream_view.rs:1897 | PARTIAL (Mac proof U28-M4) | U28: press, drag and release as `SendHubDeviceInput { touch: begin/move/end }` in fractions of the screen; Luau device_tab `the picker groups…`. Wheel and pinch not built (left) U28 review: input goes one call at a time in order, moves queued behind one merged into the newest (gpui's `send_inputs`; Luau device_tab `device input goes one call at a time…`, falsified). Landscape frames aren't rotated nor touch mapped through it (left, U28-M4 step 5). · was: same search; empty: `SendHubDeviceInput` in src | core | D |
| Typing into the device from the keyboard (`DeviceScreen` keys) | crates/ui/src/device_panel/stream_view.rs:1705 | PARTIAL (Mac proof U28-M4) | U28: the screen takes the keys: iOS as HID usages (shift for capitals), Android as text and its keycodes; Luau device_tab `iOS keys go as HID usages…`, `the picker groups…` · was: same search | core | D |
| Reconnect button, "Input disconnected, reconnecting...", "Connecting video...", no-video and decoder lines | crates/ui/src/device_panel/stream_view.rs:1820 | PARTIAL | U28: "Connecting video..." until the first frame (step 2); Reconnect, input disconnected and decoder lines not built (left: the stream's state rows) U28 review: a stream the engine ends says so, still, with Try again and no spinner (`device_frames[key].failed`; Rust device test above, Luau device_tab `a stream the engine ends…`, falsified). · was: same search | core | D |
| Rail: Home, plus Rotate on iOS or Back, Recents, rotate menu on Android | crates/ui/src/device_panel/rail.rs:92 | PARTIAL | U28: Home on both, Back on Android (`SendHubDeviceInput { button }`); Luau device_tab. Rotate, Recents not built (left) · was: same search; note `apps/zgx/ui/ds/rail.luau` is a scrollbar | core | D |
| Rail: light or dark flip | crates/ui/src/device_panel/rail.rs:390 | MISSING | U28 left: not in the brief's list for the tab; its engine calls (`RunHubDeviceAction`, orientation) not opened · was: same search | core? | D |
| Rail: Device tools drawer toggle, Save screenshot, Capturing | crates/ui/src/device_panel/rail.rs:421 | PARTIAL | U28: Save screenshot and Capturing (as the toast row); the tools drawer not built (left, its RPCs not opened) · was: same search; empty: `HubDeviceScreenshot` in src | core | D |
| Rail: Device text size popover | crates/ui/src/device_panel/rail.rs:453 | MISSING | U28 left: not in the brief's list for the tab; its engine calls (`RunHubDeviceAction`, orientation) not opened · was: same search | core? | D |
| Rail: Rotate menu, Portrait, Landscape | crates/ui/src/device_panel/rail.rs:539 | MISSING | U28 left: not in the brief's list for the tab; its engine calls (`RunHubDeviceAction`, orientation) not opened · was: same search | core? | D |
| Rail: More menu: Float over chat, Close panel, Power off | crates/ui/src/device_panel/rail.rs:631 | PARTIAL | U28: More: Close panel (the tab goes, the device stays open, as gpui), Power off; Float over chat not built (no float) · was: same search; empty: `ShutdownHubDevice` in src | core | D |
| Rail: Flat view and Restore 3D view; "Turn off accessibility frames to use 3D" | crates/ui/src/device_panel/rail.rs:236 | MISSING | U28 left: needs a 3D scene of a device in zgx (a GPU view, docs/gpu-views.md, or zgx-desktop `native_surface`); not built · was: same search | engine? | D |
| Fold controls: Fold shape, Device stance, Fold and Unfold; Android fold pill | crates/ui/src/device_panel/rail.rs:266 | MISSING | U28 left: hinge and fold need `SetHubDeviceHinge`/`HubDeviceFold` and the device's 0x82 frame (memory zeron-device-panel); with no 3D or fold view in zgx, not built · was: same search; empty: `HubDeviceFold`, `SetHubDeviceHinge` in src | core? | D |
| Hinge poses: Closed, Book, Open, Laptop, Tent | crates/ui/src/device_panel/fold.rs:40 | MISSING | U28 left: hinge and fold need `SetHubDeviceHinge`/`HubDeviceFold` and the device's 0x82 frame (memory zeron-device-panel); with no 3D or fold view in zgx, not built · was: same search | core? | D |
| 3D device scene: per-model body shape, live screen, drag to orbit, snap to views | crates/ui/src/device_panel/scene3d.rs:363 | MISSING | U28 left: needs a 3D scene of a device in zgx (a GPU view, docs/gpu-views.md, or zgx-desktop `native_surface`); not built · was: empty: `scene3d`, `metal` in zgx src; zgx has GPU views (docs/gpu-views.md), visuals use wgpu | engine? | D |
| Duo view: two leaves on a hinge in 3D | crates/ui/src/device_panel/duo3d.rs:15 | MISSING | U28 left: needs a 3D scene of a device in zgx (a GPU view, docs/gpu-views.md, or zgx-desktop `native_surface`); not built · was: same search | engine? | D |
| Floating device window over the chat | crates/ui/src/device_panel/float.rs:531 | MISSING | U28 left: zgx has no floating window over the chat (would be a zgx-desktop child window); an agent's device opens a tab instead · was: same search | engine? | D |
| Float handle: Open in right panel, Close floating preview, grip | crates/ui/src/device_panel/float.rs:379 | MISSING | U28 left: zgx has no floating window over the chat (would be a zgx-desktop child window); an agent's device opens a tab instead · was: same search | core? | D |
| Tools drawer, docked when the panel is wide, overlay when narrow | crates/ui/src/device_panel/mod.rs:743 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search | core? | D |
| Tools App: Foreground, Terminate, Relaunch, Open URL, Launch bundle or package | crates/ui/src/device_panel/tools.rs:687 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search; empty: `RunHubDeviceAction`, `WatchHubDeviceAppState` in src | core? | D |
| Tools Simulator: Appearance, Text size, Liquid Glass, Color filter, accessibility toggles | crates/ui/src/device_panel/tools.rs:755 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search | core? | D |
| Tools Emulator: Appearance, Text size, Rotate to, Reduce Motion, Network | crates/ui/src/device_panel/tools.rs:893 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search | core? | D |
| Tools Location: city presets, Latitude, Longitude, Set, Clear | crates/ui/src/device_panel/tools.rs:1005 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search | core? | D |
| Tools Permissions: app id, each permission, Grant, Reset, Revoke | crates/ui/src/device_panel/tools.rs:1061 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search | core? | D |
| Tools Push notification: alert text, Send | crates/ui/src/device_panel/tools.rs:1113 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search | core? | D |
| Tools Event log, "No events yet." | crates/ui/src/device_panel/tools.rs:1132 | MISSING | U28 left: the tools drawer's RPCs (`RunHubDeviceAction`, `WatchHubDeviceAppState`, `WatchHubDeviceEvents`) not opened; not built · was: same search; empty: `WatchHubDeviceEvents` in src | core? | D |

### Voice

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Footer Start voice mic, tooltip "Start voice · Codex orchestrator", hidden without Codex | crates/ui/src/shell/voice_stage.rs:130 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: empty: `StartVoice`, `Start voice`, `orb`, `VoiceV2` in scope; no voice crate in apps/zgx/Cargo.toml | engine? | D |
| Footer live orb, tooltips "Voice is live · open" and "Hide voice · Esc" | crates/ui/src/shell/voice_stage.rs:179 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search; no orb file (`rg --files apps/zgx/ui` for orb, voice, waveform is empty) | engine? | D |
| Failed start popover, warning dot, Dismiss; next press retries | crates/ui/src/shell/voice_stage.rs:215 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | engine? | D |
| Rejection reasons: Codex required, ChatGPT sign-in, official installer, microphone, Busy | crates/ui/src/voice.rs:389 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search; words live in crates/ui, enum in zeron-proto | engine? | D |
| Voice stage: full window, blooms out of the footer | crates/ui/src/shell/voice_stage.rs:352 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Stage orb reacting to microphone and speaker levels | crates/ui/src/orb/orb.rs:336 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search; `zeron_orb` is gpui-free, painter is not | core? | D |
| Stage caption: live words veil in, old turn fades out | crates/ui/src/shell/voice_stage.rs:489 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search; `zeron_veil` not a zgx dep | core? | D |
| Call bar: clock and host name ("This device") | crates/ui/src/shell/voice_stage.rs:580 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Call bar: Mute, key M | crates/ui/src/shell/voice_stage.rs:617 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Call bar: Transcript, "Codex is asking you something" when waiting | crates/ui/src/shell/voice_stage.rs:642 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Call bar: End | crates/ui/src/shell/voice_stage.rs:678 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Stage: Back to chats, Esc keeps the call running | crates/ui/src/shell/voice_stage.rs:710 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Composer orb above the orchestrator chat, Open voice | crates/ui/src/shell/voice_stage.rs:279 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search | core? | D |
| Call start and end sounds | crates/ui/src/voice.rs:138 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: empty: `play_voice`, voice sound in zgx src | core? | D |
| Hidden orchestrator chat stays off the sidebar | crates/ui/src/voice.rs:1 | HAVE | apps/zgx/src/sessions.rs:473 `if id.starts_with(ORCHESTRATOR)`, filters the chat list with prefix `voice-orchestrator-` (line 82) | - | D |
| Remote or chosen voice device: this device streams audio to Codex there | crates/ui/src/voice/remote.rs:1 | MISSING | U28 left: the Codex voice call (stage, orb, call bar, remote voice) is not U28's brief (Settings → Voice and the composer's mic are) · was: same search; `zeron-voice-media` and `zeron-voice-session` are not zgx deps | engine? | D |
| Microphone permission flow | crates/ui/src/voice/permissions.rs:1 | MISSING | U28 left: the permission is the recorder's (crates/voice, not a zgx dependency yet); a refused microphone's words are shown (### Voice, Status line) · was: empty: `microphone` outside ds; no `AVCapture` in zgx src or Cargo.toml | engine? | D |
| Composer mic button, hold to talk, labels "Hold to dictate", "Release to transcribe" | crates/ui/src/composer.rs:12643 | PARTIAL (Mac proof U28-M9) | U28: ds/composer.luau wires its own dictation (ds/dictation `session`) over its draft in every composer: the mic shows once Voice is on, Dictation is on and the model is here; pressed it listens, let go it writes; a tap says to hold; its name follows the phase (Hold to dictate, Release to transcribe, Transcribing...); host `dictation.start/finish/cancel` (src/voice.rs; a mock Dev hears a fixed line). Luau voice `the composer's mic…` over a fake microphone, builtins. The zgx host has no recorder: a real Mac session says Dictation unavailable until crates/voice is wired (left) U28 review: a build without a recorder (the zgx host today) says `capable` false: no mic, no hold, the switch inert, "Dictation isn’t available in this build of Zeron…", nothing downloaded (Rust voice `a_build_without_a_recorder…`, Luau voice `a host with no recorder…`, both falsified). · was: apps/zgx/ui/ds/composer.luau:1385 draws the mic with `on_click = props.on_dictate`, always shown (line 1936); no screen passes `on_dictate` (`rg dictat ui/screens` empty), so the button is dead | core | D |
| Hold shortcut, default Cmd+D, with assistive tap | crates/ui/src/settings.rs:2277 | PARTIAL (Mac proof U28-M11) | U28: the composer hears its hold shortcut (`dictation_key`, Cmd+D; Ctrl off the Mac): down starts, the letter's key up finishes, a tap says to hold; Luau voice `dictation: the hold shortcut…`. Real key timing is the Mac's U28 review: Voice off, the shortcut starts nothing and a take under way lets go (Luau voice `Voice off: the hold shortcut starts nothing…`, falsified). · was: empty: `toggle_dictation`, `mod-d` in zgx ui and src | core | D |
| Status line: Getting ready, Listening, Transcribing, No speech, Dictation unavailable, Dictation stopped | crates/ui/src/composer.rs:12832 | HAVE | U28: in the track Getting ready / Listening / Transcribing; under the composer, until dismissed or the next try, No speech detected, Hold to dictate, Dictation unavailable (a refused microphone says how to allow it), Dictation stopped; one line that changes in place, fading in as gpui's; Luau voice `dictation: silence says No speech detected…`, `the composer's mic…` · was: ds has only the word "Listening" on its track (apps/zgx/ui/ds/composer.luau:1557); empty: other states in locale_en | core | D |
| Dismiss or Cancel dictation button | crates/ui/src/composer.rs:12803 | HAVE | U28: Cancel in the track (and Escape), Dismiss on the status line; Luau voice `the composer's mic…`, `dictation: silence…` · was: apps/zgx/ui/ds/composer.luau:1208 `on_click = props.on_cancel_dictation`, ds only, not wired | core | D |
| Listening track: glass plate, live waveform from mic level, morph in and out | crates/ui/src/composer.rs:12943 | PARTIAL | U28: the track shows while dictating (ds `voice_track`); its bars are not driven by a level (no recorder in the host: left) · was: apps/zgx/ui/ds/composer.luau:1518 `voice_track()` with shader bars, ds only, not wired; its bars are not driven by audio | core | D |
| One minute limit and warning clock | crates/ui/src/dictation.rs:186 | HAVE (clock colour Mac proof U28-M12) | U28: ds/dictation `LIMIT_S` lets go at a minute; the track's clock counts and warns in its last ten (ds/composer, now driven by the composer's own dictation); Luau voice (state machine); the clock's look is the Mac's (U28-M12) U28 review: the limit and the transcribing limit now proven (Luau voice `dictation: the minute's limit lets go for you…`, LIMIT_S and FINALIZE_MS made short; falsified); the clock warns from `Dictation.LIMIT_S`. · was: apps/zgx/ui/ds/composer.luau:323 `VOICE_LIMIT, VOICE_WARN = 60, 10`, ds only, not wired | core | D |
| Escape cancels dictation | crates/ui/src/composer.rs:4573 | HAVE | U28: Escape while listening cancels, nothing written; Luau voice `dictation: silence…` (cancel:3) · was: apps/zgx/ui/ds/composer.luau:1832 `if dictating() and e.key == "Escape"`, ds only, not wired | core | D |
| On-device transcription (Parakeet), text lands in the draft | crates/ui/src/dictation.rs:76 | PARTIAL (Mac proof U28-M9) | U28: what's heard lands where the draft ends, only if the draft is as dictation found it (a changed draft lets go); Luau voice over a fake transcript; a mock Dev hears a fixed line. Recording and Parakeet are crates/voice (cpal, parakeet-rs), gpui-free but not a zgx dependency yet (left: the next step, on the Mac, as its ONNX runtime is too big for this machine) · was: empty: `parakeet`, `zeron-voice` in apps/zgx/Cargo.toml | engine? | D |
| Settings card: Dictation switch with download progress and cancel | crates/ui/src/dictation/model.rs:494 | PARTIAL (Mac proof U28-M8) | U28: same as ### Voice (Settings) "Dictation switch" · was: no Voice page in `apps/zgx/ui/screens/settings/init.luau`; empty: `Downloading`, `dictation_enabled` | core | D |
| Settings card: Microphone select, System default, Disconnected microphone | crates/ui/src/dictation/model.rs:516 | PARTIAL (Mac proof U28-M9) | U28: same as ### Voice (Settings) "Microphone select" · was: same search | core | D |
| Settings card: Shortcut row, "Hold to talk, release to transcribe" | crates/ui/src/dictation/model.rs:561 | HAVE | U28: same as ### Voice (Settings) "Dictation shortcut row" · was: same search | core | D |
| Settings card: Speech model Parakeet v3, Remove, its errors | crates/ui/src/dictation/model.rs:580 | HAVE | U28: same as ### Voice (Settings) "Speech model" · was: same search | core | D |
| Settings card: Codex voice device, "End the call to change devices", unavailable device | crates/ui/src/dictation/model.rs:373 | PARTIAL (Mac proof U28-M10) | U28: same as ### Voice (Settings) "Codex voice device"; "End the call to change devices" needs a call (none in zgx yet) · was: same search | core | D |
| Settings card: Codex voice style | crates/ui/src/dictation/model.rs:340 | PARTIAL (Mac proof U28-M10) | U28: same as ### Voice (Settings) "Codex voice style" · was: same search | core | D |

### Appshots

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Global shortcut captures the front window while another app has focus | crates/ui/src/appshots/macos.rs:531 | PARTIAL | apps/zgx/src/appshots/macos.rs:117 `fn RegisterEventHotKey(` works for key plus modifier only; default is `ctrl+alt+space` (mod.rs:44), comment there says "the shipping app's", which is wrong on macOS | core? | - |
| Default macOS hotkey: press both Command keys; also both Option, both Shift | crates/ui/src/appshots/shortcut.rs:7 | MISSING | empty: `chord`, `command-command`, `double` in src/appshots and settings; `Shortcut::parse` (mod.rs) requires a named key | core? | - |
| Input Monitoring grant the chord needs | crates/ui/src/appshots/macos.rs:498 | MISSING | settings page has only capture and text; empty: `input_monitoring` in zgx | core? | - |
| "None": no hotkey at all | crates/ui/src/appshots/shortcut.rs:124 | MISSING | apps/zgx/ui/screens/settings/appshots.luau `combo_of` always yields a combination; no clear path | template? | - |
| Capture flash animation over the captured window | crates/ui/src/appshots/macos.rs:1018 | MISSING | empty: `flash` in apps/zgx/src/appshots and ds | core? | - |
| Capture sound | crates/ui/src/appshots.rs:36 | HAVE | apps/zgx/src/appshots/mod.rs:539 `include_bytes!("../../../../crates/ui/assets/sounds/appshot.wav")`, same wav, played on success when on | - | - |
| ScreenCaptureKit first, CoreGraphics fallback, full-screen Spaces work | crates/ui/src/appshots/macos.rs:662 | HAVE | apps/zgx/src/appshots/macos.rs:393 `ScreenCaptureKit Appshot failed ({error}); using CoreGraphics`, same order | - | - |
| Window text via Accessibility, sent as untrusted observed content | crates/ui/src/appshots.rs:756 | HAVE | apps/zgx/src/chat.rs:1346 `crate::appshots::with_appshots(&words, &shots)`, full path from send to engine | - | - |
| Zeron comes forward after a capture | crates/ui/src/appshots/macos.rs:1128 | HAVE | apps/zgx/src/appshots/mod.rs:528 `macos::foreground_after_capture();` on success | - | - |
| "Switch to another app to capture an Appshot." and other capture errors | crates/ui/src/shell.rs:4780 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:150 `toast.show` with the host's message; a toast where gpui uses the composer's error line | - | - |
| Permission error points to Settings > Appshots (words, not a link, in both) | crates/ui/src/appshots.rs:592 | HAVE | apps/zgx/src/appshots/mod.rs:81 same text, "Open Zeron Settings → Appshots" | - | - |
| Composer chip: window picture with app icon on its corner | crates/ui/src/composer.rs:9220 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:464 `elseif item.kind == "appshot" then`, pushed by apps/zgx/ui/screens/chat/appshots.luau:129; a chip's size rather than gpui's strip tile | - | - |
| Chip tooltip: "{title} / {app}", title dropped when it echoes the app | crates/ui/src/composer.rs:714 | PARTIAL | apps/zgx/ui/screens/chat/appshots.luau:67 name is title or app, meta `{app} · Appshot`; no echo rule | template? | - |
| Chip click previews the picture | crates/ui/src/composer.rs:9314 | HAVE | apps/zgx/ui/ds/composer.luau:1636 `(c.kind == "image" or c.kind == "appshot")` feeds the lightbox; line 1653 uses it since screens pass no `on_open_cargo` | - | - |
| Chip hover remove | crates/ui/src/composer.rs:9264 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:171 `local function cross(item`, remove from the cargo strip | - | - |
| Chip entrance animation | crates/ui/src/composer.rs:8147 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:771 `enter = { opacity = { 0, 1 }, scale = { 0.9, 1 }`, generic to chips | - | - |
| 96 MB staged limit with message | crates/ui/src/composer.rs:8137 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:39 `M.MAX_STAGED = 96 * 1024 * 1024`, toast at line 112 | - | - |
| Destination: Automatic, Last session, New session | crates/ui/src/shell.rs:4711 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:110 `function M.land(shot: any)` routes on the persisted destination | - | - |
| Automatic picks the session you just used or just sent to, within a recent window | crates/ui/src/appshots.rs:273 | PARTIAL | apps/zgx/ui/screens/chat/appshots.luau:121 is open session, else new chat; no recency window or last-interaction memory | template? | - |
| Sent message card: picture, "{App} · Appshot", window title | crates/ui/src/transcript.rs:10471 | HAVE | apps/zgx/ui/ds/user_message.luau:265 `local shot = a.appshot`, tagged by apps/zgx/src/chat.rs:2503 | - | - |
| Sent card app icon | crates/ui/src/transcript.rs:10570 | MISSING | apps/zgx/ui/ds/user_message.luau:269 column has the picture and two lines; no icon in it | template? | - |
| Sent card states: "Uploading Appshot...", "Loading Appshot...", "Appshot unavailable" | crates/ui/src/transcript.rs:10536 | MISSING | empty: `Uploading Appshot`, `Appshot unavailable` in locale_en and user_message | template? | - |
| Context block hidden from the shown message | crates/ui/src/appshots.rs:1071 | HAVE | apps/zgx/src/chat.rs:2484 `crate::appshots::split_appshots(&words)` before display | - | - |
| Queued message keeps its Appshots | crates/ui/src/appshots.rs:805 | HAVE | apps/zgx/ui/screens/chat/store.luau:90 `appshots: { any }?` on the queued message, filled by apps/zgx/ui/screens/chat/composer.luau:783 `Appshots.of_cargo(carried)` | - | - |
| A failed send restores its Appshots to the composer | crates/ui/src/composer.rs:8792 | UNSURE | apps/zgx/ui/screens/chat/composer.luau:801 says "the draft stays"; settle by failing a send with a staged Appshot and checking the chip stays | core? | - |
| Linux portal window picker, "Select window" | crates/ui/src/appshots/linux/portal.rs:222 | MISSING | apps/zgx/src/appshots/mod.rs:31 `#[cfg(target_os = "macos")] mod macos;` only; no Linux backend. macOS has no picker in either app | core? | - |
| Linux X11 capture and AT-SPI text | crates/ui/src/appshots/linux/x11.rs:294 | MISSING | same; empty: `atspi`, `x11` in src/appshots | core? | - |
| `zeron appshot` command captures in the running app | crates/ui/src/appshots.rs:672 | MISSING | apps/zgx/src/main.rs:208 `Appshots from the command line aren't in this app yet` | core? | - |

### UI driver

The brief calls the zgx driver uncommitted. `git log` shows `apps/zgx/src/app_api.rs`, `crates/mcp/src/ui_driver/zgx.rs` and `scripts/run-zgx-dev.sh` landed in d6692a36c and `git status --short` shows only `.omo/`, `.openidea/`, `skills/`, so these rows read committed code. The rename `zeron ui` to `zeron app` also landed there (`zeron ui` still works, hidden). `zgx-script` below is the zgx git dependency at rev 99a50ad (apps/zgx/Cargo.toml:45), read in `~/.cargo/git/checkouts`. Every zgx row needs `--inspect`, which a beta build never passes (docs/app-api.md:20); gpui observe works in every build.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Descriptor, `zeron app list`, `--target` | crates/ui/src/ui_driver/server.rs:188 | HAVE | apps/zgx/src/app_api.rs:48 `protocol: UiDriverProtocol::Zgx`; same run-dir descriptor, written at main.rs:827 under `--inspect` | - | O |
| `app_inspect` and `app_drive` reach the app | crates/mcp/src/ui_driver.rs:589 | HAVE | crates/mcp/src/ui_driver.rs:596 `return zgx::request(app, request).await;`, and a test keeps the drive refusal for the caller's engine | - | O |
| `launch` and `quit` of a Dev app, `--mock` | crates/mcp/src/ui_driver/launch.rs:100 | HAVE | crates/mcp/src/ui_driver/launch.rs:101 `(ZGX_SCRIPT, "zgx-dev", "Zeron Beta Dev")`; scripts/run-zgx-dev.sh sets `ZERON_ZGX_MOCK=1` | - | O |
| `tree` | crates/ui/src/ui_driver/tree.rs:1 | HAVE | crates/proto/src/ui_driver.rs:18 `"tree"`, passed through by crates/mcp/src/ui_driver/zgx.rs:102 as `cmd` | - | O |
| `snapshot`, PNG file, works on a locked Mac | crates/ui/src/ui_driver/capture.rs:67 | HAVE | crates/mcp/src/ui_driver/zgx.rs:129 `fn kept_snapshot(` copies to `~/.zeron/run/shots` or `path` | - | O |
| `state` | crates/ui/src/ui_driver/mod.rs:377 | PARTIAL | (U25, left: Usage O, not taken) zgx-script inspect.rs:791 `"state" =>` lists named script states; gpui's gives route, windows, clock. Different content, same name | core? | O |
| `wait` | crates/ui/src/ui_driver/selector.rs:1 | HAVE | zgx-script inspect.rs:1233 `"wait" =>`, listed in crates/proto/src/ui_driver.rs:29 | - | O |
| `frames` | crates/ui/src/ui_driver/frames.rs:1 | HAVE | zgx-script inspect.rs:1059 `"frames" =>`, where each frame's time went | - | O |
| `frames` or `track` with `during` | crates/ui/src/ui_driver/frames.rs:1 | MISSING | (U25, left: Usage O, not taken) crates/mcp/src/ui_driver/zgx.rs:11 `during` is in `NATIVE_FIELDS`, refused before sending | core? | O |
| `track` | crates/ui/src/ui_driver/frames.rs:1 | MISSING | (U25, left: Usage O, not taken) docs/app-api.md:43 "Not on zgx until a port needs them: `clock`, `compare`, `audit`, `track`, scenario files" | core? | O |
| `audit` (accessibility rules) | crates/ui/src/ui_driver/audit.rs:1 | MISSING | (U25, left: Usage O, not taken) docs/app-api.md:43; zgx `lint` is a script linter, not this | core? | O |
| `compare` against an HTML mockup | crates/ui/src/ui_driver/compare.rs:1 | MISSING | (U25, left: Usage O, not taken) docs/app-api.md:43; refused by zgx.rs `wire` | core? | O |
| `record`: a person's clicks and keys into a scenario file, secrets redacted | crates/ui/src/ui_driver/record.rs:1 | PARTIAL | (U25, left: Usage O, not taken) zgx inspect `record` plus `replay` tape a scroll gesture only (zgx docs/agents/inspect.md:172); no clicks, no scenario file | core? | O |
| `zeron app scenario` file runner | crates/mcp/src/ui_driver.rs:1 | MISSING | (U25, left: Usage O, not taken) docs/app-api.md:43 | core? | O |
| `clock`: pause and step animations | crates/ui/src/ui_driver/clock.rs:1 | MISSING | (U25, left: Usage O, not taken) docs/app-api.md:43; gpui's `motion_clock` has no zgx call found | core? | O |
| Drive: `click`, `drag`, `scroll`, `key`, `type`, `set` | crates/ui/src/ui_driver/input.rs:1 | HAVE | crates/proto/src/ui_driver.rs:36 `ZGX_DRIVE_COMMANDS`, test at crates/mcp/src/ui_driver/zgx.rs confirms the mapping of `node`, `to`, `keys` | - | O |
| Drive: `move` | crates/ui/src/ui_driver/input.rs:1 | HAVE | crates/proto/src/ui_driver.rs:38 `"hover"` does the job under another name; `move` itself is refused | - | O |
| Drive: `press`, `action` (AccessKit action on an element, gpui action by name) | crates/ui/src/ui_driver/input.rs:1 | MISSING | (U25, left: Usage O, not taken) crates/mcp/src/ui_driver/zgx.rs test: `(json!({ "action": "press" }), "has no `press`")`; `command` is the nearest | core? | O |
| Selectors: role, name, ref, `select`, `nth`, coordinates | crates/ui/src/ui_driver/selector.rs:1 | PARTIAL | (U25, left: Usage O, not taken) crates/mcp/src/ui_driver/zgx.rs:11 refuses `ref`, `select`, `nth`, `x`, `y`; zgx's own `node` grammar (`#id`, `"Name"`, `role:button`, `@12`) replaces them | core? | O |
| Reading and driving pages inside a web view | crates/ui/src/ui_driver/web.rs:61 | UNSURE | (U25, left: Usage O, not taken) crates/ui/src/ui_driver/web.js has no zgx port; zgx inspect docs do not mention web views. Settle by running `tree` on an open HTML pane | core? | O |
| Observe on a release build | crates/ui/src/ui_driver/server.rs:193 | MISSING | (U25, left: Usage O, not taken) docs/app-api.md:20 "`--inspect`, never a beta build"; a beta cannot be observed at all | core? | O |

### Other

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `ZERON_FRAME_STATS=1` frame cost logging (a log, not an overlay; no visible surface in gpui) | crates/ui/src/frame_stats.rs:8 | PARTIAL | zgx-script inspect.rs:1059 `"frames" =>` gives frame time on demand; no always-on log | core? | - |
| PR page floating chat orb: count, working, dot marks | crates/ui/src/dock_orb.rs:49 | MISSING | empty: `\borb\b`, `chat_float` in plugins-builtin/github and git; `dock` there is a commit dock. Not a voice surface; callers are pull_request_chat.rs:151 and pull_requests/git.rs:4761 | plugin? | C |

### Coverage notes

- Files with no user-visible surface of their own:
  - crates/ui/src/computer.rs: module root plus the `ZERON_CUA_PROBE` proof knob.
  - crates/ui/src/computer/driver.rs: finds the bundled binary.
  - crates/ui/src/computer/desktop_lifecycle.rs: cleanup on quit.
  - crates/ui/src/computer/runtime_ownership.rs: driver runtime directory marker.
  - crates/ui/src/computer/protected_surfaces.rs: tracks whether a consent or setup card is showing, read by shell/browser_control.rs:112 and the host.
  - crates/ui/src/computer/host/client.rs, crates/ui/src/computer/host/process.rs, crates/ui/src/computer/host/seams.rs, crates/ui/src/computer/host/support.rs, crates/ui/src/computer/host/tests.rs: cua-driver process and protocol, tests.
  - crates/ui/src/computer/native.rs, crates/ui/src/computer/native/desktop_events.rs, crates/ui/src/computer/native/escape_classifier.rs, crates/ui/src/computer/native/frame_tap.rs, crates/ui/src/computer/native/probe.rs, crates/ui/src/computer/native/release_held_input.rs, crates/ui/src/computer/native/window_frame_stream.rs, crates/ui/src/computer/native/window_info.rs: event, frame and window mechanism behind the rows above.
  - crates/ui/src/device_panel/geometry.rs: layout math.
  - crates/ui/src/device_panel/h264.rs, crates/ui/src/device_panel/metal3d.rs: decode and Metal rendering for the stream and 3D rows.
  - crates/ui/src/dictation/glass.rs, crates/ui/src/dictation/meter.rs, crates/ui/src/dictation/waveform.rs, crates/ui/src/dictation/permission.m: the listening track's plates, level envelope, bars, and the microphone permission call.
  - crates/ui/src/orb/mod.rs, crates/ui/src/orb/paint.rs: re-export and painter for the orb row.
  - crates/ui/src/appshots/linux/mod.rs, crates/ui/src/appshots/linux/atspi.rs: Linux backend wiring, covered by its rows.
  - crates/ui/src/ui_driver/mod.rs, crates/ui/src/ui_driver/server.rs, crates/ui/src/ui_driver/tree.rs: dispatch and socket, covered by rows; crates/ui/src/ui_driver/web.js is the web.rs page script.
  - crates/ui/src/window_capture.rs: pixels only, used by shell/switcher.rs:42 (frame-nav's card) and ui_driver/capture.rs:67, web.rs:61.
- Control-on disclosure card: `render_computer_notice` has a branch, but transcript.rs:1964 returns no row for `Disclosure`, so it is not visible and has no row.
- Landing, shared host code, measured by `gpui` count per file:
  - Free of gpui, can lift to a shared crate rather than be rewritten: computer/host.rs and host/*, native.rs and native/*, driver.rs, runtime_ownership.rs, desktop_lifecycle.rs, cursor_preference.rs; device_panel/h264.rs, duo3d.rs; dictation/meter.rs; voice/remote.rs, voice/permissions.rs; appshots/linux/atspi.rs, portal.rs, mod.rs. status_item.rs is gpui-free but consumes status_menu.rs's model, which has only `App` and `Entity` to strip. scene3d.rs has 9 gpui mentions, not separated further.
  - zgx deps today are zeron-cli, proto, launch, notify, update, visual, plugin-guard (apps/zgx/Cargo.toml:96), not zeron-ui or zeron-engine; `zeron-ui` itself cannot be a dep without gpui. So `engine?` in these rows means move the host out of crates/ui, not add a new RPC: the engine methods exist (crates/rpc/src/lib.rs:424 hub, :543 Computer host, plus `*VoiceV2`).
  - Must be redrawn in Luau: preview_card.rs, thumbnail.rs, cards.rs, device_panel/mod.rs, stream_view.rs, tools.rs, rail.rs, setup.rs, float.rs, shell/device_tabs.rs, shell/voice_stage.rs, dictation/model.rs, orb painter.
  - Device video: zgx-desktop has `native_surface` for CoreVideo BGRA and NV12 on Metal (zgx docs/native-surfaces.md), so h264.rs to a CVPixelBuffer could land without a CPU readback, but no Luau call exposes it in this app; rg of apps/zgx/src is empty. The 3D scene would go through zgx GPU views (docs/gpu-views.md), not read further.
  - Status item, shield, overlay ring and Escape tap are AppKit or cua-driver and live outside the drawn UI, so zgx's renderer is not the limit for them; empty in zgx-desktop too for `NSStatusBar`.
  - Nothing here is `plugin?` except the PR orb: apps/zgx/src/plugins/grants.rs has no Computer, simulator or Voice grant (`zeron.devices` is machines), and these need host calls.
- Could not fully check:
  - Generic question path for consent was read, not run; the labels shown there are inferred from `ask_value`.
  - Web pages under the zgx driver, and failed-send Appshot restore (see UNSURE rows); not run because of the read-only limit.
  - zgx GPU view fit for the 3D scene: named from the zgx docs list only.
- Belongs to another region:
  - crates/ui/src/settings/computer.rs, settings/device_hub.rs, settings/appshots.rs, settings/devices.rs: in cl-settings's file list, including per-app Always allow list (settings/computer.rs:1001), action history, cursor colors, preview size and placement. Against zgx: `screens/settings/appshots.luau` exists, no Computer page, no Device hub page.
  - crates/ui/src/shell/summary.rs:666 Sidecar Computer row and summary.rs:676 device rows ("You", "Agent"): cl-right-side.
  - crates/ui/src/transcript.rs:14909 `device_chip_content`, device tool rows: cl-transcript.
  - crates/ui/src/computer/cards.rs `computer_card` and `computer_event_row` are shared renderers: crates/ui/src/transcript/secret_card.rs:133 (cl-transcript) and the composer's resume compaction card at crates/ui/src/composer.rs:13640 (cl-composer-pills) use them.
  - Settings > Voice rows come from crates/ui/src/dictation/model.rs, my file, and are in the Voice table here: cl-settings should not repeat them.
  - crates/ui/src/dock_orb.rs callers pull_request_chat.rs:151, pull_requests/git.rs:2626 and 4761: cl-pr-git should reference the orb row above.
  - crates/ui/src/appshots.rs:657 `start_quick_capture` and the chord's Quick capture half (settings/appshots.rs:77): quick capture, cl-tasks-supervisor or cl-palette-chrome.
  - apps/zgx/ui/screens/settings/shortcuts.luau:109 Appshot row and crates/ui/src/settings/shortcuts.rs:883: cl-settings.
- Usage: `.maestro/topic/zgx-port/thread-usage-report.md` has no Appshots line, so those rows stay `-`. Section 5 of it names the zgx driver as the first thing to port, which is a stronger signal than its O tag.
- Inventory coverage (`.maestro/topic/integrate-v02136/zgx-inventory.md`): line 60 Appshots, line 92 and 293 settings page (cl-settings), line 194 Computer use, line 195 Device panel, line 232 Dictation, line 233 Voice and dock orb (dock orb is the PR page's, not voice), line 302 UI driver (stale: `ui_driver` now reaches zgx), line 393 host only in gpui. Line 98 and 297 Devices are machines.


## Regions not fully checked

- **Nothing was run.** Every verdict comes from reading code. Motion, feel, and anything UNSURE need a Dev bundle; each UNSURE row says what to do.
- **Animation is checked only where a row names it.** `crates/ui/src/motion.rs` and `motion/` were not walked as surfaces. Reina's third-most-frequent complaint is animation, so a row saying HAVE does not mean it feels the same.
- **Looks are not compared.** Colour, spacing, type and borders were not judged. A HAVE means the same job, not the same polish.
- **Files assigned to no region, read only for what they feed:** `lib.rs`, `state.rs`, `theme.rs`, `theme_library.rs` (its Settings rows are under Appearance), `typography.rs`, `motion.rs`, `motion/`, `asset_http.rs`, `syntax_cache.rs`, `file_icons.rs`, `file-icons.json`, `icons.rs`, `smooth_scroll.rs`, `overscroll.rs`. `_tests.rs` and `tests/` files were excluded throughout. Every other file in `crates/ui/src` (350 of 365) is named in a row or a region's coverage notes; a script confirmed that.
- **zgx framework internals.** `ui.router`, `window_drag`, and text-edit keys live in the zgx dependency, outside the search scope; Cmd+[, double-click zoom and composer text editing keys stay UNSURE or are grouped into one row. The terminal was read in the dependency checkout at rev 99a50ad; whether it draws with Ghostty on macOS is unsettled (`apps/zgx/Cargo.toml:41` lists no `ghostty` feature).
- **Read by grep, not line by line:** `ui/ds/provider_card.luau`, `ui/ds/shortcut_recorder.luau`, and `plugins-builtin/github` for PR chat settings.
- **Not walked:** iOS and Android (outside zgx, share the engine); the Companion (on `feat/companion`, not on main).
- **Settings toast classes** other than those named were counted by file, not message by message.
- **Build and install from head, Dev bundles (usage O):** tooling, not surfaces. `scripts/run-zgx-dev.sh` and `zeron app launch --zgx` exist and the driver port landed at `d6692a36c`; see Native hosts > UI driver.

## Verification

Done on this file's rows by script and by reading, nothing from memory:

- Parsed from this file: all 3,113 rows have 6 cells and a valid verdict. All 5,721 file citations, gpui and zgx, resolve to a real file and a line in range.
- Region readers sometimes wrote a bare filename. These were expanded here by checking which candidate holds the quoted code or has that line; 51 with neither were expanded by the region's main folder, so a citation of `init.luau` or `home.luau` with no quote may point at a sibling.
- Every HAVE row's quoted code was searched for in its cited file: 746 found verbatim, 38 trimmed or paraphrased (types dropped, arguments elided), 91 cite a line with no code quote. Treat those 129 as a little weaker.
- 36 HAVE rows were drawn at random, 3 per region, and 25 of their cited lines were read in source. All did the claimed job; one had drifted 6 lines from a peer's commit and was fixed.
- False-MISSING net: 465 quoted labels from MISSING rows were searched across zgx source and `en.json`. 56 hit; 14 of those rows were read, the rest were common words on sight. None overturned a verdict: matches were a different feature's string or an orphaned locale entry. So the net found no false MISSING, within its reach.
- Coverage nets: the task's region list and the usage report's feature names were matched to rows by keyword; the only zero hits are the Companion, which is not on main, and a wording miss for Continue in a new thread, which has a row. Region readers mapped the earlier inventory's rows to theirs. It is superseded: its "has it, not compared in detail" rows now have real comparisons, and several narrowed (glass, frost, Appshots, Shortcuts).
- 13 gpui lines where two regions disagreed were read. 8 are different grain and stand. 5 were corrected: the agents pill and roster (3 lines, 8 rows in all, because zgx's tray is shells only), Automatic updates, and the footer Terminal button.

Weaker than it looks: a MISSING verdict rests on searches coming back empty, plus label checks, not on reading every line of zgx. Region tables were written by separate readers; I sampled them rather than re-reading 3,113 rows.
