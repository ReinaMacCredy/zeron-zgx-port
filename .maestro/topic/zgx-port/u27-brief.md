# Brief: U27, Phase 5 remaining pages

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U26 committed).
SPEC: "PR and Git by extending the plugins, Home, Skills, Settings, updates, intros, palette and system."
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`:
- `## PR page, Git page, Changes pane, history` (all sections), by extending the built-in plugins under `apps/zgx/plugins-builtin/` (find the PR and Git plugins), not core.
- `## New chat page and whole pages`: `### New chat canvas`, `### Needs you, Running, Recent cards`, `### Home panel widgets`, `### Agent updates`, `### Onboarding`, `### What's New`, `### Docs route`, `### Skills page`, `### Usage page`, `### account_usage surfaces`, `### Playbooks` (rows earlier units left).
- `## Settings`: every section not already owned (U19 Agent profiles, U20 Compaction, U25 Computer use and Code review): Appearance, General, Chat, Files, Notifications, Shortcuts, Appshots, Providers, Tools, Routing, Source control, Lab, Updates, Cloud, Billing, Archived, Playbooks, Account. Voice, Device hub and Devices are U28: leave them.
- `## Window frame ...`: `### App updates`, `### Sounds and haptics`; `## Command palette, shortcuts, menus, dialogs, toasts, popovers, links` (all sections).
Order rows by the Usage column: A first, then B; C and D only if cheap, else left with the reason. Update the verdict cells of the rows you work on.

## Behavior to deliver

A gpui user's daily pages work the same on zgx. Settings first: `apps/zgx/src/settings.rs`'s `ENGINE_METHODS` allowlist gates which engine RPCs a page reaches; open what a row needs. PR and Git: extend the plugins (their slots, `zeron.db`, host actions they are granted) rather than core. Palette: every action and result kind, tabs and scopes, keyboard shortcuts and app menus as gpui. Dialogs, toasts, popovers and links as gpui. Home, Skills, Usage, What's New, intros, onboarding where rows remain. Reference: the gpui file in each row. Memory notes in `.maestro/topic/zgx-port/memory/` as each section needs: `zeron-pr-page`, `zeron-pr-page-chat-style`, `zeron-pr-chat-dock`, `zeron-git-tab-and-pr-chat-design`, `zeron-git-panel-ux`, `zeron-git-commit-panel-virtualized`, `zeron-home-widgets`, `zeron-skills-page`, `zeron-usage-page`, `zeron-whats-new`, `zeron-whats-new-feature-vs-fix`, `zeron-onboarding-since-sheet`, `zeron-palette-drag`, `zeron-in-app-docs`, `zeron-shell-settings-allowlist`, `zeron-add-provider`, `zeron-update-all-auto-resume`, `zeron-engine-outlives-app-update`.

This is the widest unit. Work it in this order, and finish each part (tests green against the baseline) before the next: Settings, palette and shortcuts, PR and Git plugins, pages, dialogs and toasts and links, updates and intros. If a part runs out, leave its rows with the reason rather than leaving several parts half done.

Habits, each proven by a Luau test where one can prove it:
- Every settings change lands at once and survives a reload; carried gpui settings map to zgx keys (`apps/zgx/src/carried_settings.rs`): add any new setting there and give the table in the report.
- Palette: open, type, arrows, Enter, Esc, focus returns; results never jump while typing.
- Click outside closes every popover; Esc first.
- Idle 0 frames on every page at rest.

## Keep

U9 to U26 as landed. zgx's strengths: plugins, templates, themes, members, zh-Hans, the 6-pane tree, Find in chat, private text. Too many doors: name any second way and which you kept. App API on Beta stays off (acceptance list).

## Owned scope

`apps/zgx/ui/screens/settings/**`, `screens/home/**`, `screens/skills/**`, `screens/usage/**`, other `screens/**` pages, `ds/command_palette*.luau`, `ds/dialog*`, `ds/toast*`, `ds/popover*`, `apps/zgx/plugins-builtin/**` for PR and Git, `apps/zgx/src/settings.rs`, `carried_settings.rs` and other `apps/zgx/src/*` as needed (guard each new host action for an old host), v2 copies, fixtures, tests, locales. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau` beyond a one-line need you name.

## Proof

Luau tests per part and habit; Rust tests for host actions, the settings allowlist and carried settings. Falsify one settings round trip and the palette's focus return. Visual parts (each page side by side with gpui `Zeron Dev 72`, both themes, narrow window) and anything needing a real network, sign in or a real update go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u27-report.md`. Working tree only, nothing committed.
