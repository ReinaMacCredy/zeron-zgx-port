# Brief: U24, 2j rest of the transcript

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U23 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, `## Chat header and transcript`: every section not owned by U20 (compaction), U21 (sub-agent, delegate and thread rows), U22 (annotations) or U23 (HTML cards), that is `### Chat header`, `### User message row`, `### Hover strip under a message`, `### Working trailer`, `### Tool group header and tree`, `### Tool rows by kind`, `### Tool row parts`, `### Error and question rows`, `### Secret card`, `### Computer cards in the transcript`, `### Plan cards`, `### Review`, `### Markers and dividers` (rows U20 and U21 left), `### Claude cards`, `### Images and visuals`, `### Markdown`, `### List, scroll, selection, find`. Read each section's MISSING and PARTIAL rows first and order them by the Usage column: A rows first, then B; C and D rows only if cheap, else left with the reason. Update the verdict cells of the rows you work on.

## Behavior to deliver

A person who reads gpui transcripts all day finds the same on zgx: file links that open the file (and line), images that open in the lightbox and match gpui's sizing, tool rows by kind with their parts, the chat header, the user message row and its hover strip, error and question rows, the secret card, plan cards, Claude cards, Markdown (tables, code, math, mermaid as gpui), and list behaviour (scroll anchoring, selection, Find). SPEC's "You will see": file links and images match gpui. Reference: `crates/ui/src/transcript.rs` and `crates/ui/src/transcript/*.rs`, `crates/ui/src/markdown*`, `crates/proto/src/view.rs` (`tool_chip_content` near :759). Memory notes in `.maestro/topic/zgx-port/memory/`: `zeron-markdown-math`, `zeron-worked-for`, `zeron-step-status-lead-marks`, `zeron-steer-scroll-jump`, `zeron-pinned-summary-merged-card`, `zeron-review-outcomes`, `zeron-review-button`, `zeron-task-images`, `zeron-skill-chip-open`, `zeron-tool-toggles`.

Upstream #1157 is named; the cloud cannot read it: put it on the Mac list with what to check. The real-engine day of work moves to the final acceptance (NOTES): do not run a real engine.

Habits, each proven by a Luau test where one can prove it:
- Reading position never jumps: a row growing above, an image loading, a steer, a tool row folding.
- Click a file link opens the file at its line in zgx's file view; Cmd-click as gpui.
- Actions show on hover (the strip under a message), keyboard reachable.
- Find in chat finds words in every new row kind.
- Idle 0 frames on a settled transcript of every row kind.

## Mock

Extend the mock seed so every row kind you build appears in a mock chat (tool kinds, errors, a question, a secret request, a plan, Claude cards, images of several sizes generated or from the repo, file links with lines, long Markdown). Send only on `mock` chats.

## Keep

U2 and U15 to U23 as landed. zgx's strengths: Find in chat, private text, plugins and their transcript slots, templates, themes, zh-Hans, the 6-pane tree. Too many doors: name any second way and which you kept.

## Performance

A 2,000-row mock chat: open time, scroll frame p50 and max, script per frame, against HEAD measured the same way in the Luau harness if it can; the live numbers go on the Mac list.

## Owned scope

`apps/zgx/ui/ds/transcript*.luau`, `ds/activity.luau`, `ds/markdown*.luau`, `ds/lightbox*.luau`, new `ds/*` row files, `screens/chat/**`, `screens/files/**` for opening a link, `apps/zgx/src/chat.rs` and other `apps/zgx/src/*` when Luau cannot reach data, v2 copies, fixtures, tests, locales. Do not split `transcript.rs`. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`.

## Proof

Luau tests per row kind and per habit above; Rust tests for host row shapes. Falsify the scroll anchor and the file link target. Visual parts (each row kind side by side with gpui `Zeron Dev 72` on the same mock chat, both themes, narrow pane, image sizes) go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u24-report.md`. Working tree only, nothing committed.
