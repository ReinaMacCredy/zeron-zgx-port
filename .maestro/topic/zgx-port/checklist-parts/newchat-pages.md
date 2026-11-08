## New chat page and whole pages

### New chat canvas

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Headline "What should we work on?" over the composer | crates/ui/src/composer.rs:14571 | MISSING | apps/zgx/ui/screens/chat/home.luau:53 is only `ui.slot("chat.home", ...)` for plugins; rg `What should`, `greeting` in ui/screens, ui/ds, locales: empty. Placeholder is "Do anything…" | plugin? | A |
| Playbook hero: question replaces the headline, subtitle line under it | crates/ui/src/composer.rs:14549, crates/ui/src/composer.rs:14578 | MISSING | rg `playbook` in apps/zgx ui and src: only `apps/zgx/ui/ds/file_icons_map.luau` | core? | A |
| Project chip in the composer footer | crates/ui/src/composer.rs:14191 | HAVE | apps/zgx/ui/screens/chat/composer.luau:967 `project = project, projects = where.projects`; drawn by apps/zgx/ui/ds/composer.luau:534; confirmed real project list via `Where.bind` | - | A |
| Project picker search box "Search projects…" | crates/ui/src/pickers.rs:2855 | HAVE | apps/zgx/ui/ds/composer.luau:603 `submenu(locale.t("ds.composer.project.label"), project, choices, 1, locale.s("ds.composer.project.search"), {`; wired at apps/zgx/ui/screens/chat/composer.luau:355 | - | A |
| "Don't work in a project" row | crates/ui/src/pickers.rs:5281 | HAVE | apps/zgx/ui/ds/composer.luau:547 "What working in no project is"; apps/zgx/ui/screens/chat/where.luau:40 `M.NO_PROJECT = "none"`; label "No project" | - | A |
| "New project" row in the project picker | crates/ui/src/pickers.rs:5298 | HAVE | apps/zgx/ui/screens/chat/composer.luau:970 `on_new_project` loads `@app/screens/shell/add_project` and calls `add.open()` | - | A |
| Project picker, recent or sectioned rows and scrollbar | crates/ui/src/pickers.rs:5270 | UNSURE | apps/zgx/ui/ds/composer.luau:579 lists `projects`; grouping and order differences need the two pickers side by side. model-picker region likely owns detail | template? | A |
| Plan switch beside the project chip | crates/ui/src/composer.rs:13026 | PARTIAL | apps/zgx/ui/ds/composer.luau:365 `plan_row(plan)`, wired at apps/zgx/ui/screens/chat/composer.luau:941 `plan = plan`: a row at the access panel's foot, not a chip on the footer, one click deeper | template? | A |
| Device popover "Search devices…" | crates/ui/src/pickers.rs:5028, crates/ui/src/pickers.rs:2862 | PARTIAL | apps/zgx/ui/ds/composer.luau:638 `submenu(locale.t("ds.composer.device.label"), device, choices, 1, locale.s("ds.composer.device.search"))` inside the where chip's panel (apps/zgx/ui/screens/chat/composer.luau:977); searched, but no separate chip | template? | A |
| Checkout chip: Current checkout or New worktree | crates/ui/src/composer.rs:14468, crates/ui/src/pickers.rs:4695, crates/ui/src/pickers.rs:7092 | PARTIAL | apps/zgx/ui/ds/composer.luau:405 `ds.composer.checkout.local` and :409 `checkout.worktree`, folded into a submenu at :648; same choices, one chip | template? | A |
| Ref or branch picker on a new chat | crates/ui/src/composer.rs:14468 | HAVE | apps/zgx/ui/screens/chat/composer.luau:980 `branches = where.branches`; apps/zgx/ui/screens/chat/where.luau:19 "Refs: the project's branches from git where it is (`ListRefs`...)" | - | A |
| Attach button on the hero composer | crates/ui/src/composer.rs:14199 | HAVE | apps/zgx/ui/screens/chat/composer.luau:985 `on_attach = function()`; composer-pills region covers attachment detail | - | A |
| Hero anchor: composer rises to 0.3 with widgets open, glides to 0.5 when collapsed or all off | crates/ui/src/shell.rs:2413, crates/ui/src/shell.rs:17496 | MISSING | apps/zgx/ui/screens/chat/composer.luau:936 `expanded = shown_new` floats it over the middle with no second anchor; no home grid exists to raise for (rg `home_grid`, `collapsed` on chat screens: nothing relevant) | core? | C |
| Wallpaper picture behind New chat | crates/ui/src/shell.rs:2814, crates/ui/src/shell.rs:17602 | HAVE | apps/zgx/ui/screens/shell/page.luau:316 `ds.Wallpaper { effect = appearance.effect_now, ...`; picture at :334 `ds.wallpaper.Picture { src = image.path ...` | - | A |
| Effect None | crates/ui/src/settings.rs:148 | HAVE | apps/zgx/ui/ds/wallpaper.luau:56 `M.EFFECTS = { "none", ...`; default read at :160 | - | A |
| Effect Dither | crates/ui/src/new_thread_background_effects.rs:297 | HAVE | apps/zgx/ui/ds/wallpaper.luau:235 `scene.layer_shader = effects.dither` | - | A |
| Effect ASCII | crates/ui/src/new_thread_background_effects.rs:220 | HAVE | apps/zgx/ui/ds/wallpaper.luau:238 `scene.layer_shader = effects.ascii` | - | A |
| Effect Halftone | crates/ui/src/new_thread_background_effects.rs:262 | HAVE | apps/zgx/ui/ds/wallpaper.luau:241 `scene.layer_shader = effects.halftone`, selectable at apps/zgx/ui/screens/settings/wallpaper.luau:22 | - | A |
| Effect Scanlines | crates/ui/src/new_thread_background_effects.rs:206 | HAVE | apps/zgx/ui/ds/wallpaper.luau:244 `scene.layer_shader = effects.scanlines`, selectable at apps/zgx/ui/screens/settings/wallpaper.luau:22 | - | A |
| Effects adapt to light and dark paper | crates/ui/src/new_thread_background_effects.rs:220, crates/ui/src/new_thread_background_effects.rs:262 | PARTIAL | apps/zgx/ui/ds/wallpaper.luau:242 `effects.halftone_params(4, strength() * share, light())` and :245 for scanlines take `light()`; ASCII at :239 has no light param, gpui's does | template? | A |
| Crossfade when the picture or effect changes | crates/ui/src/new_thread_background_effects.rs:31 | HAVE | apps/zgx/ui/ds/wallpaper.luau:155 `local FADE = 320`, and the comment "the new fades in over the old as the old fades out" | - | A |
| Wallpaper bottom fade into the canvas | crates/ui/src/new_thread_background_mask.rs:256 | HAVE | apps/zgx/ui/ds/wallpaper.luau:204 `fade = function() return { 0, if read(props.faded, true) then (box.height or 0) else 0 }` | - | A |
| Composer cutout: picture masked out under the pill at 0.5 reveal | crates/ui/src/new_thread_background_mask.rs:9, crates/ui/src/new_thread_background_mask.rs:129, crates/ui/src/new_thread_background_mask.rs:207 | MISSING | apps/zgx/ui/ds/wallpaper.luau has only `fade`; rg `cutout`, `mask` in apps/zgx/ui/ds/wallpaper.luau and apps/zgx/ui/screens/shell/page.luau: empty. Composer footer gets its own backing instead (`over_art`, apps/zgx/ui/screens/chat/composer.luau:964) | core? | A |
| Hero height: 72 percent of the window, 760 max, top anchored | crates/ui/src/shell.rs:2411, crates/ui/src/shell.rs:2809 | PARTIAL | apps/zgx/ui/screens/shell/page.luau:316 lays the wallpaper over the whole pane; no ratio or height cap (rg `0.72`, `760`: empty) | template? | A |
| Hero height shrinks to the pill's bottom while widgets are raised | crates/ui/src/shell.rs:17610 | MISSING | No raise state in apps/zgx/ui/screens/shell/page.luau; no widget grid to raise for | core? | C |
| Frosted-mode wallpaper opacity 0.84 | crates/ui/src/shell.rs:2410, crates/ui/src/shell.rs:2801 | UNSURE | apps/zgx/ui/screens/shell/page.luau applies no literal 0.84; the card sits over glass with its own fade. Compare both on Frost to settle | template? | A |
| Strip backdrop under the tab strip on inset shell | crates/ui/src/shell.rs:17618 | UNSURE | apps/zgx/ui/screens/shell/page.luau:39 comment "the wallpaper runs under it to the window's top"; the inset tone blend needs a look on a real window | template? | A |
| Wallpaper hands off to the chat background on send | crates/ui/src/shell.rs:17680 | PARTIAL | apps/zgx/ui/screens/shell/page.luau:318 `shown` returns `home() and not on_plugin()`, so it fades out on route change; no chat continuation layer (`chat_background.rs` is frame-nav's) | core? | A |
| Decode off the thread and prewarm before the canvas shows | crates/ui/src/shell.rs:17526, crates/ui/src/new_thread_background_effects.rs:368 | UNSURE | The zgx renderer loads `ui.image`; whether a first New chat pops needs a run | core? | A |
| Right pane on New chat: Terminal | crates/ui/src/shell.rs:5347, crates/ui/src/shell.rs:5376 | MISSING | apps/zgx/ui/screens/shell/view.luau:10 comment "A new chat shows none"; panel state is per session | core? | C |
| Right pane on New chat: Browser, kept while the draft has content | crates/ui/src/shell.rs:3566, crates/ui/src/shell.rs:4808 | MISSING | Same apps/zgx/ui/screens/shell/view.luau:10; rg `canvas_browser`, `prune` in apps/zgx: empty | core? | C |
| Home panel scroll with top and bottom edge fades | crates/ui/src/shell.rs:18082 | MISSING | No home panel in apps/zgx/ui/screens/chat/home.luau (63 lines, slot and first-project state only) | core? | C |
| Home panel card: bordered, composer-wide, opaque surface | crates/ui/src/shell.rs:18089 | MISSING | Same file; rg `home-panel`, `new-work` in apps/zgx: empty | core? | C |

### Needs you, Running, Recent cards (top of the Home panel)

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
| Usage limit auto-resume watch fed from this module | crates/ui/src/shell/harness_updates.rs:1067 | MISSING | rg `LIMIT_RESUME`, `auto_resume`, `AutoResume`, `LimitResume` in apps/zgx src and ui/screens: empty; composer-pills' `limit_notice` owns the notice | core? | B |

### Onboarding, the 3-step setup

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
| Help menu trigger on the rail, tooltip Help | crates/ui/src/shell/whats_new.rs:388 | MISSING | rg `rail-help`, `Help` in apps/zgx/src/menu_bar.rs and ui/screens/shell: empty. There is no rail (frame-nav) | core? | D |
| Help menu: Docs | crates/ui/src/shell/whats_new.rs:427 | MISSING | No Docs route | core? | D |
| Help menu: What's New | crates/ui/src/shell/whats_new.rs:435 | MISSING | See table note | core? | D |
| Help menu: Keyboard shortcuts | crates/ui/src/shell/whats_new.rs:447 | PARTIAL | apps/zgx/ui/screens/settings/shortcuts.luau is the page; no menu row reaching it | template? | D |
| Help menu: Star Zeron on GitHub | crates/ui/src/shell/whats_new.rs:459 | MISSING | rg `Star Zeron` in apps/zgx: empty | core? | D |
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
| Skills route, rail item | crates/ui/src/shell/skills.rs:139, crates/ui/src/app_rail.rs:60 | MISSING | See table note | plugin?/core? | B |
| Sidebar swap: "Skills" title, All skills, Harnesses heading | crates/ui/src/shell/skills.rs:279, crates/ui/src/shell.rs:3463 | MISSING | See table note | core? | B |
| Per-agent filter with brand mark and count | crates/ui/src/shell/skills.rs:299 | MISSING | See table note | core? | B |
| Page title and "N skills" | crates/ui/src/shell/skills.rs:354 | MISSING | See table note | core? | B |
| "Loading skills…" and "Could not load skills: ..." | crates/ui/src/shell/skills.rs:364 | MISSING | See table note | core? | B |
| "No skills installed for this harness." | crates/ui/src/shell/skills.rs:408 | MISSING | See table note | core? | B |
| Grid, two columns by width, fades on filter change | crates/ui/src/shell/skills.rs:367, crates/ui/src/shell/skills.rs:386 | MISSING | See table note | core? | B |
| Skill card: tile, title, description, hover | crates/ui/src/shell/skills.rs:429 | MISSING | See table note | core? | B |
| One skill grouped across agents | crates/ui/src/shell/skills.rs:104 | MISSING | See table note; apps/zgx/src/completion.rs:73 `ListSkills` asks per harness for the picker only | core? | B |
| Read a skill: dialog, Title, "Skill", description | crates/ui/src/shell/skills.rs:921, crates/ui/src/shell/skills.rs:937 | MISSING | See table note | core? | B |
| Dialog agent badges and path `~/...` | crates/ui/src/shell/skills.rs:780, crates/ui/src/shell/skills.rs:957 | MISSING | See table note | core? | B |
| Dialog SKILL.md body rendered as markdown | crates/ui/src/shell/skills.rs:801 | MISSING | See table note | core? | B |
| "Loading SKILL.md…", "Could not read SKILL.md", "This skill comes from the harness and has no SKILL.md on disk." | crates/ui/src/shell/skills.rs:808, crates/ui/src/shell/skills.rs:816, crates/ui/src/shell/skills.rs:820 | MISSING | See table note | core? | B |
| Turn off: "Use this skill" switch, every copy | crates/ui/src/shell/skills.rs:599, crates/ui/src/shell/skills.rs:738 | MISSING | See table note. `apps/zgx/ui/screens/settings/prefs.luau:104` `settings_skill_completion` is the `$` behavior per agent, not per skill. `enabled` flows from the engine (apps/zgx/src/completion.rs:261) | core? | B |
| More menu trigger | crates/ui/src/shell/skills.rs:761 | MISSING | See table note | core? | B |
| More menu: Open | crates/ui/src/shell/skills.rs:1030 | MISSING | See table note | core? | B |
| More menu: Reveal in Finder | crates/ui/src/shell/skills.rs:1036 | MISSING | See table note | core? | B |
| More menu: Copy Markdown, "Copied SKILL.md" toast | crates/ui/src/shell/skills.rs:591, crates/ui/src/shell/skills.rs:1042 | MISSING | See table note | core? | B |
| Dialog close, Escape closes menu then confirm then dialog | crates/ui/src/shell/skills.rs:530, crates/ui/src/shell/skills.rs:776 | MISSING | See table note | core? | B |
| Uninstall, Moves to Trash confirm: "Every harness that loads it loses it." | crates/ui/src/shell/skills.rs:837, crates/ui/src/shell/skills.rs:863 | MISSING | See table note | core? | B |
| Move to Trash, failure toast | crates/ui/src/shell/skills.rs:677, crates/ui/src/shell/skills.rs:851 | MISSING | See table note | core? | B |
| Try now: new chat, picks an agent that has it, seeds the skill | crates/ui/src/shell/skills.rs:612, crates/ui/src/shell/skills.rs:883 | MISSING | See table note | core? | B |
| `$` skill picker in the composer | crates/ui/src/composer/slash.rs:429 | HAVE | apps/zgx/ui/screens/chat/composer.luau:527 `given["$"] = Invocations.items(catalog, "skill")`; apps/zgx/src/completion.rs:73 `engine::get().call("ListSkills", params)` | - | B |
| Composer pill: skill token in the draft in accent color | crates/ui/src/composer.rs:7819 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:14 "a command's or a skill's in the accent"; token lands via `on_mention` at apps/zgx/ui/ds/composer.luau:253 | - | B |
| Pill link: skill name opens SKILL.md in the app | crates/ui/src/transcript.rs:14965 | MISSING | rg `open_skill`, `OpenSkill` in apps/zgx: empty; transcript region owns the gpui row | core? | B |

### Usage page

zgx's page is Settings > Usage (apps/zgx/ui/screens/settings/usage.luau), not a route with a rail entry. Host path exists: `usage.summary` (apps/zgx/src/usage.rs:24) to `GetUsageSummary`.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Usage whole-page route | crates/ui/src/shell.rs:8805, crates/ui/src/shell.rs:17413 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:15 `M.ID = "usage"`: a Settings page, not its own route; no rail ring click | core? | B |
| Page title and description | crates/ui/src/usage.rs:1288 | HAVE | apps/zgx/ui/screens/settings/usage.luau:348 `title = ui.t("settings.usage.title")`, description at apps/zgx/ui/locales/en.json:1801 | - | B |
| Token usage header: heading | crates/ui/src/usage.rs:275 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:129 `ui.t("settings.usage.spend.title")` section title; same place | template? | B |
| Metric switch Cost or Tokens | crates/ui/src/usage.rs:282 | HAVE | apps/zgx/ui/screens/settings/usage.luau:177 `ds.Segmented { value = metric, ... { value = "cost" ... { value = "tokens"` | - | B |
| Window switch: Past 24h, 7, 30, 90 days | crates/ui/src/usage.rs:293 | HAVE | apps/zgx/ui/screens/settings/usage.luau:185 `ds.Select { value = days` with window_1, 7, 30, 90; select instead of segmented | - | B |
| Refresh with tooltip, dim while loading | crates/ui/src/usage.rs:303 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:199 `ds.IconButton { icon = "refresh", label = ..., on_click = load }`; no busy dim, can overlap | template? | B |
| Summary headline, 36 pt | crates/ui/src/usage.rs:425 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:147 headline at `$font.size.xl`, smaller | template? | B |
| Caption "N sessions · API estimate" | crates/ui/src/usage.rs:339 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:166 sessions line; rg `API estimate` in locales: empty | template? | B |
| "Excludes N responses on models with no known price" | crates/ui/src/usage.rs:344 | HAVE | apps/zgx/ui/screens/settings/usage.luau:168 `ui.t("settings.usage.unpriced", { n = d.unpriced })` | - | B |
| Per-provider rows: dot, mark, name, sessions, amount, share line | crates/ui/src/usage.rs:348 | MISSING | apps/zgx/src/usage.rs:42 `summary_value` sends no `providers`; apps/zgx/ui/screens/settings/usage.luau has no provider rows | core? | B |
| Chart: filled smooth curves, one per provider, brand colors (Claude orange, Grok grey, Codex ink) | crates/ui/src/usage.rs:195, crates/ui/src/usage.rs:491 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:69 `bar`: single-series accent bars, `h = CHART_H` 112 vs 224; no per-provider series | core? | B |
| Chart title Daily or Hourly, cost or processed tokens | crates/ui/src/usage.rs:643 | MISSING | rg `Hourly`, `Daily` in apps/zgx/ui/screens/settings/usage.luau and locales: empty | template? | B |
| Y axis ticks and gridlines, nice scale | crates/ui/src/usage.rs:148, crates/ui/src/usage.rs:465 | MISSING | apps/zgx/ui/screens/settings/usage.luau has no axis | template? | B |
| X axis first, middle, last labels | crates/ui/src/usage.rs:630 | PARTIAL | apps/zgx/ui/screens/settings/usage.luau:233 `edge(false)` and `edge(true)`: first and last only | template? | B |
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
| Ring source: active accounts' usage, tightest window (ring on the rail) | crates/ui/src/account_usage.rs:24, crates/ui/src/app_rail.rs:139 | MISSING | rg `tightest`, `usage_ring`, `ring_label` in apps/zgx: empty. `ds/context_usage` is the context ring, not limits | core? | B |
| Probe on hover, 30 s minimum between forced | crates/ui/src/account_usage.rs:15 | MISSING | apps/zgx/src/agents.rs:1224 probes only after a reset. No hover trigger | core? | B |
| Poll every 5 min | crates/ui/src/account_usage.rs:17 | MISSING | apps/zgx/src/agents.rs:750, :912, :1028, :1226 `load_accounts` on load and after actions; rg `Duration` there: only `SIGN_IN_WAIT` and `RESET_SHOWN`, no interval | core? | B |
| Re-probe after a finished turn, 60 s floor | crates/ui/src/account_usage.rs:20, crates/ui/src/account_usage.rs:73 | MISSING | rg `last_completed_turn`, `lastCompletedTurn` in apps/zgx/src/agents.rs: empty | core? | B |
| Re-probe at the next window reset | crates/ui/src/account_usage.rs:136 | MISSING | rg `resetsAt` in agents.rs is read for display only | core? | B |
| Optimistic switch, restored on refusal | crates/ui/src/account_usage.rs:165 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:197 `on_switch`; settings page path. Optimism needs a run to confirm | core? | B |

### Background agents and shells pills (composer/background.rs)

Search terms for MISSING rows: rg `background-agents`, `agents_label`, `Open in pane`, `Show thinking`, `Background shells`, `No output yet`, `WatchBackgroundTask` in apps/zgx/ui/screens, ui/ds, src: empty. "Jump to latest" in zgx is the transcript's (apps/zgx/ui/ds/transcript.luau:24), not a shell log's.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Agents pill over the composer: animated glyph, "N agents", "· N done" in green | crates/ui/src/composer/background.rs:521 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:1 trays behind the pill; "Running 2 · cargo test · 2m 14s" folded header lists `backgroundTasks` (apps/zgx/src/chat.rs:3491, kind forced to process), not transcript-walked agents; no green done count | core? | A |
| Single agent: pill names it, review suffix | crates/ui/src/composer/background.rs:513 | MISSING | See table note | core? | A |
| Dot-grid working glyph with settle fade to done, stopped, failed | crates/ui/src/composer/background.rs:136, crates/ui/src/composer/background.rs:2157 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau uses `status` (ds/status) marks; no dot grid or settle tween found | template? | A |
| Pill rises and fades in, frosted | crates/ui/src/composer/background.rs:470 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:1 "the menus' glass" trays fold and open; no rise on a pill | template? | A |
| Roster popup: heading, Stop all, close | crates/ui/src/composer/background.rs:689 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:1002 draws Stop all only if `props.on_stop_all`, and rg `on_stop_all` in ui/screens is empty: ds only, not wired | core? | A |
| Roster row: indent by depth, glyph, title | crates/ui/src/composer/background.rs:787 | PARTIAL | Subagent rows in apps/zgx/ui/screens/panel/home.luau:165 and apps/zgx/ui/ds/session_lanes.luau:176 (running first); no depth indent. Detail card off behind `chat_lanes_enabled` (apps/zgx/ui/screens/chat/lanes.luau:45) | core? | A |
| Roster row: model tag with brand mark | crates/ui/src/composer/background.rs:1985 | MISSING | See table note | core? | A |
| Roster row: thinking chip | crates/ui/src/composer/background.rs:816 | MISSING | See table note | core? | A |
| Roster row: tokens chip, live token watch | crates/ui/src/composer/background.rs:826, crates/ui/src/composer/background.rs:1197 | MISSING | See table note | core? | A |
| Roster row: elapsed, Done, Stopped, Failed | crates/ui/src/composer/background.rs:1976 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:60 tasks have a started time, row shows how long; subagent list shows status | template? | A |
| Roster row: Stop per agent | crates/ui/src/composer/background.rs:778 | PARTIAL | apps/zgx/ui/screens/chat/composer.luau:1056 `on_stop_task` to `StopBackgroundTask` (apps/zgx/src/chat.rs:1796) for tasks in the tray; subagents in the panel have none | core? | A |
| Child thread rows with a kind tag, click opens | crates/ui/src/composer/background.rs:849, crates/ui/src/composer/background.rs:882 | PARTIAL | apps/zgx/ui/screens/panel/home.luau:13 lists side chats and forks and opens them; not in a roster | core? | A |
| Shells pill ">_" "N shells" | crates/ui/src/composer/background.rs:920 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:960 `if props.tasks` tray, fed by apps/zgx/src/chat.rs:3491 `background_tasks`; a tray header, not a pill | template? | A |
| Shells popover "Background shells", "N running" | crates/ui/src/composer/background.rs:1071 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau tasks tray heading and count | template? | A |
| Shell row: description, latest output line, elapsed | crates/ui/src/composer/background.rs:985 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:700 `t.detail` and name, elapsed; no latest output line (rg `WatchBackgroundTask`: empty) | core? | A |
| Shell Stop, "Stopping…" state, 15 s timeout | crates/ui/src/composer/background.rs:1878 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:722 `icon = "stop"`, `on_stop_task`; no Stopping state found | template? | A |
| Agent detail panel: head, chips (thinking, tokens, tools) | crates/ui/src/composer/background.rs:1326 | MISSING | See table note. zgx opens a subagent as a panel tab instead (apps/zgx/ui/screens/chat/session.luau:276 `on_open_subagent`) | core? | A |
| Agent detail: live feed with grouped tool rows | crates/ui/src/composer/background.rs:1465, crates/ui/src/composer/background.rs:1546 | PARTIAL | Whole transcript in a panel tab (apps/zgx/ui/screens/chat/lanes.luau view), not an inline feed | core? | A |
| Agent detail: Show thinking or Hide thinking | crates/ui/src/composer/background.rs:1419 | MISSING | See table note | core? | A |
| Agent detail: Copy | crates/ui/src/composer/background.rs:1435 | MISSING | See table note | core? | A |
| Agent detail: Open in pane | crates/ui/src/composer/background.rs:1451 | PARTIAL | A subagent opens as a panel tab directly (apps/zgx/ui/screens/chat/session.luau:276); no such link from a detail | core? | A |
| Shell detail: Copy | crates/ui/src/composer/background.rs:1754 | MISSING | See table note | core? | A |
| Shell detail log, tail pinned, Jump to latest | crates/ui/src/composer/background.rs:1771, crates/ui/src/composer/background.rs:1810 | MISSING | See table note | core? | A |
| Shell detail "No output yet" | crates/ui/src/composer/background.rs:1824 | MISSING | See table note | core? | A |
| Sidebar ring mark with count | crates/ui/src/composer/background.rs:140 | HAVE | apps/zgx/ui/ds/session_row.luau:23 `SessionRow.subagents(n)` "subagents running under it"; fed at apps/zgx/ui/screens/shell/sidebar.luau:463 `subagents = (c.running_subagents or 0) + ...` | - | A |

### Playbooks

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
