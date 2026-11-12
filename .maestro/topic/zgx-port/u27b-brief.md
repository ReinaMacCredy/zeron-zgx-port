# Brief: U27b, Review as a built-in plugin

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
Spec: `DECISIONS.md` "2026-11-08" (Review leaves the composer and becomes a built-in plugin) and after-merge item 2; mockup `mock/after-merge.html` section 2 (header button "◎ Review", findings block in the transcript: count and reviewer line, "Fix all open", per finding severity, title, `path:line`, and its state: ✓ Fixed, a Fix button while Open, Skipped). Memory: `memory/zeron-review-button.md`, `memory/zeron-review-outcomes.md`. gpui reference: `crates/ui` (grep `review`), `zeron_proto` `ChatReview`.
Background: U25 part 1 built the review chip over `zeron_proto` `ChatReview` (`u25-report.md`); the merge removed the chip (`up138-report.md` "Review chip": kept `screens/chat/review.luau` with its `Chip`/`Findings` components, `M.open`, the stage-findings path, `src/chat/review.rs` and its host actions, the engine side, the review stub in `chat_fixture.luau`). Settings > Code review (U25) chooses the default reviewer.
Rows: `SURFACE-CHECKLIST.md` `### Review`, `### Review chip` (now the plugin), `### Code review`. Update their verdict cells.

## Behavior to deliver

- A **Review** button in the chat header (where the mockup puts it, beside the header's other actions), shown only when the chat has something reviewable (as the chip's rule was) and while the Review built-in plugin is on. It runs Settings > Code review's default reviewer over the chat's changes (the U25 host action and engine side).
- While it runs, the button says so (as gpui: running state, and it can't be pressed twice).
- Findings arrive as a **block in the transcript** at the point the review was asked (not a card over the composer): header "N findings · <reviewer>", "Fix all open" (stages every open finding as composer comments, as U25's Fix did), and a row per finding with severity, title, `path:line` (a file link, as U24/U27 file links), and its outcome: **Fixed**, **Skipped** or **Open** (Open shows a Fix button; Fix stages that one). Outcomes come from the engine where it reports them (`ChatReview` outcomes, memory note); say which outcome changes come from where.
- The block survives a reload and a chat switch (it is part of the chat's record, or rebuilt from the engine's review record; say which).
- **Built-in plugin**: Review is listed as a built-in in Settings > Plugins (U27c builds the list; here, make Review a built-in plugin the way the repo's built-ins are: `apps/zgx/plugins-builtin/` packages registered through `SetBuiltinPlugins`, with the host actions it needs granted, or, if a header button and transcript block cannot be reached from a plugin's slots today, a built-in entry whose on/off gates core code; read `src/plugins/` and the git/github built-ins and say which and why). Off hides the button and the block's actions (an already shown block stays readable).
- v2 copies get the change where they apply.

## Keep

U25's host action and engine side; Settings > Code review. Too many doors: the header button is the one door (no composer chip, no palette entry unless gpui has one; name it if you add any).

## Owned scope

`ui/screens/chat/review.luau`, the chat header file, the transcript block (`ui/ds/transcript.luau` or a new `screens/chat/review_block.luau`), `src/chat/review.rs`, `apps/zgx/plugins-builtin/review/` if you take that route, `src/plugins/*` only as needed, fixtures, tests, locales, v2 copies. Excluded: `crates/**` (name any engine change you need and leave the row PARTIAL), `.maestro/bundle/**`.

## Proof

Luau tests: button hidden with nothing reviewable and with the plugin off; press runs the review (mock: `ZERON_ZGX_MOCK=1` review stub in `src/chat/review.rs`, `review_fixture.luau`), the block lands in the transcript with three findings and their outcomes; Fix stages one composer comment, Fix all open stages the open ones only; a reload keeps the block. Rust test for any new host action and its old-host guard. Falsify two. Mock Dev: run Review in a mock chat and see the block. Shots to the Mac list.

Report: `.maestro/topic/zgx-port/u27b-report.md`, `## Mac proof list` U27b-M1... Working tree only, nothing committed.
