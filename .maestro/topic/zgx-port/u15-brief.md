# Brief: U15, 2a composer and controls

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, under `## Working row, pills, composer, footer`, these sections: `### Composer surface and text`, `### Attachments and paste`, `### Predictions`, `### Slash menu: every entry`, `### At menu`, `### Dollar menu and skills`, `### Controls under and beside the draft`, `### Queue and steer rows`, `### Todo panel`, `### Notices above the composer`. Update the verdict cells of the rows you work on. Refer to Reina by name or as they/them.

## Behavior to deliver

A person who types in gpui's composer all day finds the same one on zgx: every row above that lands on data zgx has, with gpui's numbers, order and motion. `crates/ui/src/composer.rs`, `composer/`, `transcript.rs` and `pickers.rs` are the reference. Read the memory notes in `/Users/reinamaccredy/.claude/projects/-Users-reinamaccredy-Code-zeron-fork/memory/` that the rows touch: `zeron-type-to-focus`, `zeron-composer-predictions`, `zeron-slash-dollar-split`, `zeron-steer-scroll-jump`, `zeron-skill-chip-open`, `zeron-sidechat-composer-tab`, `zeron-thread-mention`.

Habits are requirements, and each is pressed on Dev, not read in code:
- Type to focus from anywhere parked, and Cmd+V from parked focus pastes at once.
- The composer does not jump: not when the draft grows, a notice comes, a menu opens, or a turn starts or ends.
- Steer does not interrupt. Stop does not kill sub-agents.
- A long paste becomes an attachment. Images and files survive being queued.
- Click outside closes every menu, Esc closes the menu before anything else, and a menu never covers what is typed.
- `/` holds built-ins, `$` holds skills, `@` holds mentions: gpui's split.

Rows that need something another unit builds are left with the reason and the unit named: footer stats and tok/s U16, pills and tray U17, model and effort pickers U18, profiles U19, compaction words U20, `@thread` and message rows U21, annotations U22, option picks in the tray U23, Computer use U25. A control already in these sections that only needs its menu from one of those units stays where it is, with the door working. Effort is no reason to leave a row.

Too many doors is a complaint of Reina's: where zgx has a second way to do what gpui does in one, say which you kept and why.

## Upstream PRs to read first, read only

Take what fits from these rather than rebuilding it: #1150 (instant queue and steer, Steer all, queued attachments; the unit's named PR). Also check #1191, #1250, #1100, #1094, #780, and any other open PR touching `ds/composer*.luau` or `screens/chat/composer.luau`. `gh pr view N -R zeronsh/zeron` and `gh pr diff N -R zeronsh/zeron`. Nothing goes back upstream. Name each overlap in the report: taken, part, or left and why.

## Keep

zgx's strengths: private text, plugins and their slots, templates, themes, zh-Hans, the 6-pane tree (a composer in each pane). Do not break what U11 to U14 landed: `ui.shared("zeron.page_session")`, the Sidecar's width, the art under the dock.

## Performance

Keystroke to drawn frame on a draft of 1, 500 and 5,000 characters, against base at HEAD, with the many-sessions seed. A paste of 1 MB. Opening `/`, `@` and `$` with a large catalog. Idle stays 0 frames with a draft present, a queued row present, and predictions on. Say the numbers.

## Owned scope

`apps/zgx/ui/screens/chat/composer*.luau`, `screens/chat/queued.luau`, `screens/chat/store.luau`, `ds/composer*.luau`, their v2 copies, `apps/zgx/src/chat.rs` and other host files when Luau cannot reach data, `ui/chat_fixture.luau`, tests, locales. Other files only when a row needs it; say which. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`, `screens/sidecar.luau`, `screens/shell/**` beyond a one-line need, which you name.

A new host action makes every running Dev on an older host raise `no host action named ...` once its UI hot-reloads. Dev 60 and 61 are Reina's. Where you add one, guard the call so an old host reads as absent, not as an error, if that costs little; name each one in the report.

Mock seeds stay mock-only: a real harness run spends Reina's quota and is an incident.

## Proof

Base is HEAD at start, 97f5474f5. Your Dev is n 64 (`zeron app launch --zgx --mock --n 64`, label `"Zeron Beta Dev 64"`), gpui reference isolated `Zeron Dev 72` (never queue a prompt on a real harness there). Dev 60, 61 are Reina's, Dev 62, 63, 69 are not yours: never drive them. Every save hot-reloads into Reina's windows: never leave a file broken; for a large change, write a temp file and move it into place. Before any `git apply`, read the patch's `+++` lines.

Shots side by side with gpui, both themes, with art and without: empty, a long draft, attachments, each menu, a queued row, a steering row, the todo panel, each notice. Sample colours and name the differences. Several window sizes, a narrow split pane included. Long names, many rows, nothing in it. Walk it on Dev and press each thing; check each claim against a measure, since an earlier claim of this kind was false on the real page.

Falsify the behaviours that could regress: break it, see the check fail, restore.

Tests: full `zgx test ui` alone (never beside cargo or a build), then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies, last, after every other edit.

Report: `.maestro/topic/zgx-port/u15-report.md`, shots `.maestro/topic/zgx-port/shots/u15-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind. If a row reaches into a file you do not own, return DEPENDENCY_REQUEST with the exact change as text, not a patch file.
