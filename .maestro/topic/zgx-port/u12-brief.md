# Brief: U12, Phase 1 sidebar

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, section `## Sidebar` from `### Sidebar header row` through `### Project icon`, `### Project actions` and `### Message badges and route badge`. `### New project picker` is U13, not this unit. Update the verdict cells of the sections you work on.

## Behavior to deliver

A person who uses the gpui sidebar daily finds the same one on zgx:
- T3 grouping and ordering, custom sections, Drafts, project filter, view options menu.
- Session rows, regular and compact: content, status, badges, time, as gpui draws them.
- Hover actions and the hover card, right-click menu item by item, inline rename, drag and drop, keyboard and jump hints.
- Collapsed sidebar, hover peek ("Reveal sidebar on hover", MISSING since U10), resize.
- List behavior, notices, empty and loading states.

Carried into this unit from earlier ones:
1. `.maestro/topic/zgx-port/u11/dep-sidebar-seam.patch`: sidebar seam bounce and double-click, the two seam rows left PARTIAL in `u11-report.md`. Apply or adapt it; the panel's seam in `page.luau` is the model, and its bounce moves by a transform, not layout.
2. A Drafts row for a held draft, which is what makes "Close an empty draft discards it" whole: `close_draft` keeps a held draft for the next new chat and today nothing shows it (`u11-report.md`). Keep the draft tab's position fix from `355ca1a66`.
3. The Off sidebar tone. `u10-report.md` names it: light Off is 245 grey on zgx and white on gpui, and dark sidebar foot is 12 against 16. `u11-report.md` has the sampled table. The Off rail tone already moved to the shell chrome unit, so match the sidebar beside it; read that unit's result before choosing, and do not reopen the rail. Fix what is ours and name what stays.

## Keep

- The toggle and Settings: `c0983f61e` (Settings' list is pinned, the toggle muted there). Tests `the sidebar's toggle and the window's fit never reach Settings' list` and `the bar stands still going into Settings and out of it, frame by frame` stay green.
- Shell chrome A2 + B2 + C1 (`.maestro/topic/zgx-port/DECISIONS.md`): rail, sidebar and window stay one tone around the page card.
- `carried_settings.rs` covers the sidebar: nothing Reina set should be lost.
- Two-finger swipe and Ctrl+Tab from U11, and `the_sidebars_view_options_ride_its_end`.
- zgx's strengths: private text, plugins, templates, themes, members, zh-Hans.

## Performance

"You will see" in the SPEC: a 1,000-session list stays smooth. Measure scroll and hover with `zeron app frames` on a mock store of at least 1,000 sessions, against the previous commit, and report p50, p95 and script time. Idle stays 0 frames. Reina complains about CPU and SSD use: check the hover card and peek do no work while nothing is hovered, and that a row's hover does not re-layout the list.

## Upstream PRs to read first, read only

`gh pr view <n> --repo zeronsh/zeron` for any open PR the checklist's sidebar rows name; also look for open PRs touching `ds/sidebar.luau` or `screens/shell/sidebar.luau`. Name overlaps in the report.

## Owned scope

`apps/zgx/ui/ds/sidebar.luau`, `apps/zgx/ui/screens/shell/sidebar.luau` and sidebar pieces it requires, `ui/locales/*`, the `ui/templates/zeron-v2/` copies where a change applies, tests that assert the old behavior, and a host action in `apps/zgx/src` only when Luau cannot reach it. A zgx fork change under the common rules if needed.
Excluded: `screens/shell/{frame,art,page,folder_tab,rail}.luau` unless a row cannot land without it (then say why in the report), `crates/**`, `.maestro/bundle/**`.

## Proof

Base is HEAD at start. Your Dev is n 62 (`zeron app launch --zgx --mock --n 62`, label `"Zeron Beta Dev 62"`). Reina may be using Dev 60 and Dev 61: never drive them, and take baselines before your first edit rather than swapping files back to HEAD, since each save hot-reloads them. gpui reference shots from an isolated `Zeron Dev 72`.

Apply Reina's real look from `~/.zeron/ui-settings.json` (read only, mapping table in `u10-report.md`) and sidebar settings, folded and open, width 242.

Set zgx beside gpui for: regular row, compact row, each status, hover state and card, menu, rename, drag, Drafts, peek, seam bounce, empty, loading, long titles, both themes, Inset on and off, frame Off and Dark. List each difference by name, with sampled colors.
Needs Reina's hand: real trackpad feel of peek and drag, anything synthetic input cannot reach. Name them.
Falsify the behaviors that could regress: break it, see the check fail, restore.
Tests: full `zgx test ui` alone, then `cargo test --no-fail-fast --tests`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies.

Report: `.maestro/topic/zgx-port/u12-report.md`, shots `.maestro/topic/zgx-port/shots/u12-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind. Refer to Reina by name or they/them.
