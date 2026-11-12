# Brief: port gpui's Home panel to zgx's New chat page

Reina asked on 2026-11-13 where the gpui Home page's live activity went. It was never ported: zgx has only the Settings switch "Home widgets" (`builtin_home_widgets`, Appearance > New chat). Port the Home panel as gpui has it today, y chang.

## Reference (read these, extract the numbers)
- `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` sections "New chat canvas" (Hero anchor rows, Home panel scroll/card rows), "Needs you, Running, Recent cards (top of the Home panel)" and "Home panel widgets": every MISSING row there is in scope.
- gpui: `crates/ui/src/shell/triage.rs` (the three columns: Needs you, Running, Recent), `crates/ui/src/home.rs` (HomeView: collapse pill with live summary, Customize popover, two-column masonry of widgets: Pull requests, Git activity, This Mac, Running services, CI failures; polling only while visible: 3 s stats, 5 s services, 120 s git and PRs), `crates/ui/src/shell.rs` around 2411 / 17496 / 17610 / 18082 (hero anchor 0.3 raised while widgets are open, 0.5 when collapsed or all off; hero height; panel scroll with edge fades; bordered composer-wide opaque card).
- Engine RPCs already exist: `GetGitActivity`, `ListListeningServices`, `GetSystemStats`, `GetTodayRuns` (crates/engine/src/home_widgets.rs). zgx needs only host work: open them to the UI (apps/zgx/src/settings.rs ENGINE_METHODS or a host module) and the Luau page. No engine change.
- Not in scope (gpui removed them at d150555a1): the Chat/Work toggle, New task / Mission Control / Running agents tabs, Working now / Missions / Recent areas widgets.
- PR data: zgx's GitHub built-in plugin (apps/zgx/plugins-builtin/github, apps/zgx/src/plugins/github.rs) already lists PRs; reuse it for the Pull requests widget rather than a second fetch path. The widget's scope follows the composer's selected project, with the scope menu (All projects, each repo) as gpui.

## Behavior
1. On New chat, under the hero composer, the Home panel shows as gpui: the three-column card row (Needs you, Running, Recent) and the widget grid, inside one bordered, composer-wide card that scrolls with top and bottom edge fades.
2. The collapse pill (house icon + live summary, rotating chevron), Customize popover (per-widget toggles, Running services By Zeron / All ports), and the hero anchor glide (raised only while widgets are expanded) as gpui.
3. Rows open what they name (a chat, a PR, a service URL); Needs you rows carry Answer / Review / Open buttons as gpui; empty columns dim to 45%.
4. The Settings switch `builtin_home_widgets` off hides the whole panel; per-widget toggles persist as gpui's UiSettings.home_widgets does (find zgx's settings home for it).
5. Polling only while the panel is visible and the app is frontmost.
6. Copy through locale (en + every locale zgx ships).

## Lane rules
Read `.maestro/topic/zgx-port/lane-rules-1113.md` and follow it (worktree `.maestro/worktree/lane-h`, branch `lane-h` off current main, seed target, Dev 89 with its own root/name/bundle id/IPC port, mock engine, no sign-in, no port 27654, nothing under ~/.zeron, bless v2 if a template copy changes). Disk: run scripts/gc-target.sh before each build; if free space drops under 12 GB, stop building and write that in your report.

## Proof
- Dev 89 screenshots (mock data seeded: 2 asking chats, 3 running, 3 recent; a repo with commits; a listening dev server): panel expanded, collapsed, Customize open; light and dark. Compare item by item to gpui's layout (read its code for sizes) and list differences.
- Extend or add the smallest UI test that pins the behavior most likely to regress (panel hidden by the switch; a Needs you row opens its chat).
- Report: `.maestro/topic/zgx-port/lane-h-report.md`.
