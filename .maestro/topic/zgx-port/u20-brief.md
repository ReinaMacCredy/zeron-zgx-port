# Brief: U20, 2f compaction and context

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U19 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`: `## Chat header and transcript` > `### Compaction (RowKind::Classifier, RowKind::Compaction, trailer wait)`, the compaction and context rows of `### Claude cards` (`/context` card and its actions), `### Markers and dividers` rows about compaction; `## Working row, pills, composer, footer` > `### Working row` "Compaction wait row replaces the trailer" (left to U20 by U17), the Compacting chip and the resume compaction card in `### Notices above the composer`; `## Settings` > `### Compaction`; and the context-window rows U18 left in `### Context row` of the picker, if any. Grep the checklist for `compact` and `U20` to find rows assigned here. Update the verdict cells of the rows you work on.

## Behavior to deliver

Reina's chats are long and compact often, by the agent itself, by idle compaction before the cache expires, or by `/compact`. On zgx the transcript tells, as gpui's does, what is happening and what came of it: queued, checking (with harness chip and timer), compacting (Carry over or New task, tokens, elapsed against the usual time), compacted (pre to post tokens, duration, verdict, chevron to the open panel with what the agent kept and the classifier's view), not compacted (kept, or no answer), in the background (Swapped in). The trailer gives way to the compaction wait row. An idle large Claude chat shows the resume compaction card above the composer. Settings > Compaction holds the idle threshold, agent self-compaction, tasks, the remind or check thresholds, with load and save errors. Reference: `crates/ui/src/transcript/compaction_card.rs`, `crates/ui/src/transcript/claude_cards.rs`, `crates/ui/src/composer.rs` (resume compaction near :6908), `crates/ui/src/settings/compaction.rs`, `crates/engine/src/auto_compact.rs`, `compact_boundary.rs`. Read the memory notes in `.maestro/topic/zgx-port/memory/`: `zeron-idle-compaction`, `zeron-resume-compaction`, `zeron-agent-compact-slot-race`, `zeron-jev-classifier`, `zeron-context-controls`, `zeron-inherited-autocompact-env`, `codex-paste-attachment-compaction`, `zeron-fork-orphans-and-compacting`.

U2 already passes compaction, classifier and divider entries through `apps/zgx/src/chat.rs` as typed rows drawn minimally (`ds/transcript.luau`); start from what it sends, and add what the rows need (phase, tag, tokens, durations, classifier fields).

Habits, each proven by a Luau test where one can prove it:
- A compaction never moves the reading position or jumps the composer; the divider stays whole while queued (the "Compaction queued no longer stalls" fix).
- The open panel opens and closes on click and Enter, click outside does not collapse what the person opened.
- Idle stays 0 frames when no compaction runs; the rule animation (fill and fade as phases morph, icon crossfade) runs only while a phase changes or a timer shows, and says how often it ticks.
- Tokens, not dollars.

## Mock

Extend the mock (engine mock harness events through `ZERON_ZGX_MOCK`, or host fixtures) so each phase and outcome can be produced: queued, checking, compacting both tags, compacted, background swapped in, not compacted twice, plain idle and agent dividers, and an idle large chat for the resume card. If the engine's mock harness cannot emit a phase, feed it through a Luau fixture and say which.

## Keep

U15 to U19 as landed. zgx's strengths: Find in chat (compaction rows are found by their words), private text, plugins, themes, zh-Hans, the 6-pane tree. A refused `/compact` keeps U15's row.

## Owned scope

`apps/zgx/ui/ds/transcript*.luau`, new `ds/compaction*.luau`, `screens/chat/**`, `screens/settings/**` for Compaction, `apps/zgx/src/chat.rs` and `apps/zgx/src/settings.rs` (its `ENGINE_METHODS` allowlist gates the compaction settings RPCs), v2 copies, fixtures, tests, locales. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`.

## Proof

Luau tests for each phase's row and words, the open panel, the wait row, the resume card, the settings page; Rust tests for any host change (the row shape from engine entries). Falsify the queued divider and the resume card's condition. Everything visual (rule animation frame by frame, colours, both themes, narrow pane, side by side with gpui `Zeron Dev 72` on the same mock compaction) goes to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u20-report.md`. Working tree only, nothing committed.
