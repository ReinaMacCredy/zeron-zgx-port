# Brief: U16, 2b footer, tok/s, statistics

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, under `## Working row, pills, composer, footer`, sections `### Working row (under the turn)`, `### Working trailer` and `### Footer`. Update the verdict cells of the rows you work on. Refer to Reina by name or as they/them.

## Behavior to deliver

On the same mock turn, gpui and zgx show the same numbers, in the same places, with the same words and motion:
- The working row: rolling elapsed digits, live `· N tok/s`, the waiting words (Queued, Cloud machine, Consulting advisor).
- The footer: stats chip with turns, steps, tok/s tail and cache countdown; its popover with cost hero, tokens, split bar, legend, notes, statistics rows, the Cache TTL ticking each second.
- The context ring: percent label, sticky card on click, window overridden by a chat's auto-compact budget.
- Footer terminal toggle, PR badge in the footer (a plugin hook exists: `chat.composer.toolbar.end`), footer fold steps with the new items in gpui's order.

`crates/ui/src/session_stats.rs`, `context_usage.rs`, `transcript.rs` (working trailer), `pickers.rs` (footer), `crates/proto/src/stats_view.rs` are the reference. `stats_view.rs` is shared, so use its words and formatting through the host instead of writing them again in Luau where that is reachable. Read the memory notes in `/Users/reinamaccredy/.claude/projects/-Users-reinamaccredy-Code-zeron-fork/memory/`: `zeron-live-tps`, `zeron-session-stats-chip`, `zeron-session-cost`, `zeron-footer-terminal-button`, `zeron-context-controls`.

Tokens, not dollars, except the cost hero gpui already has. Reina reads this row all day, so it must not jump: no width change of the footer or the row when a digit changes beyond what gpui does.

Rows that need another unit stay with the reason and the unit named: compaction rows and the compact section of the card go to U20 (Compact context button, compact dot, copy chip, compaction wait row, "Idle for X" line), the model and effort chips U18, pills U17. Effort is no reason to leave a row. Where zgx has a second way to do what gpui does in one, say which you kept and why.

## Upstream PRs to read first, read only

No PR is named for this unit. Search the open PRs of `zeronsh/zeron` that touch `apps/zgx/ui/ds/composer*.luau`, `ds/working.luau`, `ds/context_usage.luau` or `apps/zgx/src/chat.rs`, and name each overlap in the report: taken, part, or left and why. Nothing goes back upstream.

## Keep

U15's composer as landed, including its `Outgoing`, `Typing`, `queued` modules. zgx's strengths: private text, plugins and their slots, templates, themes, zh-Hans, the 6-pane tree (the row and the footer work in each pane and in the side chat). Do not break what U11 to U15 landed.

## Performance

These are the rows most likely to burn idle frames. Measure and say:
- Idle 0 frames over 10 s with a settled chat and a warm cache whose Cache TTL row is not on screen. The countdown in the chip follows gpui's rule for when it changes; a popover open may tick once a second, nothing faster.
- Frames during a mock turn at a steady token rate, against base at HEAD: count, p50, max. A rate change repaints the digits only; check that the script total per frame does not grow with the transcript's length, with a long chat of the many-sessions seed.
- Host: one `WatchTokenRate` stream per chat on screen, none for a chat off screen; say what closes it. A rate that stops (agent idle, stream lost) must not leave a stale number.
- U15b's keystroke numbers are in `u15b-report.md`. Do not add to them: measure the keystroke at 1, 500, 5,000 characters on your final tree, naming the load average, and if the chip or the ring reads inside the composer's keystroke path, move it out.
- U15b left room in the footer for the stats chip after the branch and the terminal toggle at the far right. The chip's popover and the ring's card stand in real popups: colours are proven with `popcap`, per BRIEF-COMMON. Send only on a `mock` chat.

## Owned scope

`apps/zgx/ui/ds/working.luau`, `ds/context_usage.luau`, `ds/composer*.luau` for the footer only, new `ds/session_stats*.luau`, `screens/chat/composer*.luau`, `apps/zgx/src/chat.rs` and new host files, their v2 copies, `ui/chat_fixture.luau`, `plugins-builtin` for the PR badge, tests, locales. Other files only when a row needs it; say which. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`, `screens/sidecar.luau`, `screens/shell/**` beyond a one-line need, which you name.

If mock does not produce a row's data (cache TTL, cost, tok/s), extend the mock seed so it does; never a real harness.

A new host action or stream makes every running Dev on an older host raise `no host action named ...` once its UI hot-reloads. Dev 60 and 61 are Reina's. Guard the call so an old host reads as absent, not as an error; name each one in the report.

## Saving into a tree Reina's windows load

Every save hot-reloads into Reina's running Devs. Three earlier incidents broke their windows. So:
- Prove each change on a scratch copy of `apps/zgx/ui` first, then install by temp file and `mv`.
- A change spanning several files goes in by dependency order so that no state between two moves is broken: first the module that adds a thing, then its callers, and only then the removal of the old thing. Moving leaf first when the leaf is what removes a name is the mistake U15 made.
- Before any `git apply`, read the patch's `+++` lines.

## Proof

Base is HEAD at start (read `git log -1`). Your Dev is n 64 (`zeron app launch --zgx --mock --n 64`, label `"Zeron Beta Dev 64"`), gpui reference isolated `Zeron Dev 72` (never queue a prompt on a real harness there). Dev 60, 61, 62, 63, 66, 69 are not yours: never drive them.

Run the same mock turn on both and put the numbers side by side: chip text, each popover row, ring percent, tok/s at a few moments. Shots side by side, both themes, with art and without: chip, popover, ring card, working row in each word state. Sample colours and name the differences. Several window sizes, a narrow split pane included, so each fold step shows. Press each thing on Dev and check each claim against a measure; a real press through the app driver is not a hardware press, so name what only Reina's hand can confirm.

Falsify the behaviours that could regress: break it, see the check fail, restore.

Tests: full `zgx test ui` alone (never beside cargo or a build), then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies, last, after every other edit.

Report: `.maestro/topic/zgx-port/u16-report.md`, shots `.maestro/topic/zgx-port/shots/u16-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind. If a row reaches into a file you do not own, return DEPENDENCY_REQUEST with the exact change as text, not a patch file.
