# Brief: U22, 2h annotations

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U21 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, all of `## Text annotations and browser element annotations` (from `### Text annotations: selection and pill` to its `### Coverage notes`, about 89 rows MISSING or PARTIAL). On Linux and Windows gpui uses `browser/annotate.js` with token delivery, and zgx's `annotate_script.luau` ports that model; the macOS overlay (`### Browser annotate: macOS tools (T3 port, overlay.ts)`) is U25's (browser annotate), leave those rows with that reason. Update the verdict cells of the rows you work on.

## Behavior to deliver

Reina selects text in a reply (or in the right pane's rendered Markdown), comments on it, and the comment reaches the agent with the quoted text; the transcript shows a numbered badge on the annotated span, the composer carries a chip and card for each annotation before sending. On zgx, as on gpui:
- Selection shows the pill; the comment input opens under it, Enter adds, Esc cancels, click outside keeps the draft as gpui does.
- The highlight wash shows while the input is open (gpui's code, `crates/ui/src/annotations.rs:416`, not the doc's "stays highlighted"); the numbered badge marks each annotated span after it is added.
- The composer chip and card list annotations, remove one, and on send the agent receives them in gpui's delivery format (`crates/ui/src/annotations.rs`, `crates/proto/src/invocation.rs:211` token expansion).
- Persistence and clearing as gpui: what survives a reload with the draft, what clears on send.
- The older quote flow: say how it relates and which door stays (too many doors is a complaint).
- Browser element annotations on the non-macOS model (marks and chips) as far as the checklist rows go.

Reference: `crates/ui/src/annotations.rs`, `crates/ui/src/transcript.rs` (the `AnnotationEvent` reveal), `crates/ui/src/composer.rs` (strip), `crates/ui/src/browser/annotate.js`, `crates/ui/src/browser/mod.rs`. Memory: `zeron-browser-annotate` in `.maestro/topic/zgx-port/memory/`.

Habits, each proven by a Luau test where one can prove it:
- The comment reaches the agent: a mock send carries the annotation's quote and comment in the message the engine gets (prove at the host or the Luau send boundary).
- The numbered badge shows on the right span and the right number after reload.
- Typing in the comment input never leaks into the composer; Esc closes before anything else.
- Idle 0 frames with annotations present.

## Keep

U15 to U21 as landed. zgx's strengths: private text (an annotation on private text: decide and say), Find in chat, `screens/files/comments.luau` line review comments (a different feature: keep it), plugins, themes, zh-Hans, the 6-pane tree.

## Owned scope

`apps/zgx/ui/ds/selection_menu.luau`, new `ds/annotation*.luau`, `ds/transcript*.luau`, `ds/composer*.luau`, `screens/chat/**`, `screens/panel/**` for the right pane Markdown, `ds/annotate_script.luau` and browser files for the non-macOS model, `apps/zgx/src/*` when Luau cannot reach data, v2 copies, fixtures, tests, locales. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`.

## Proof

Luau tests for selection to pill to comment to chip to send, badge numbering, persistence, clearing; Rust tests for a host change in the send path. Falsify the delivery (break the quote, see the test fail). Visual parts (wash, badge, chip and card, both themes, narrow pane, side by side with gpui `Zeron Dev 72`) and anything needing a real pointer drag go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u22-report.md`. Working tree only, nothing committed.
