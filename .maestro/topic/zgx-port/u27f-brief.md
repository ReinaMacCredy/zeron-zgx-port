# Brief: U27f, transcript selection: upstream's glass pill with Mention, Add to chat, Ask in side chat

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
Spec: `DECISIONS.md` "2026-11-08" (Transcript selection; Reina: "lấy menu của họ lúc chọn + thêm mention của họ") and mockup `mock/selection-merge.html` (open it, read its three steps and both columns). Upstream's glass pill and motion (`ui/ds/transcript.luau`'s selection Action: it stands just under the selection's end, appears with a fade and a small rise over 160 ms, scroll dismisses it, and it fades where it stood). Three words: **Mention** (theirs: puts the quote into the draft, as upstream does), **Add to chat** (ours, U22: the comment input opens at the line with the passage washed, Enter gives the line a numbered badge and the composer an annotation chip "1 · passage · note", sent as the "Annotations (numbered…)" block Reina uses today), **Ask in side chat** (ours). Their **Attach** goes. The logic stays in `ui/ds/annotation_layer.luau`.
Background: U22 (`u22-report.md`, NOTES "U22 (cloud) defaults": one door, the pill over the first line, Mention and Attach removed then); the merge (`up138-report.md`: `side_chat_parity` "a passage mentioned in a side chat's draft", `chat_lane_quotes_*`, upstream's quote-into-draft kept as our annotations) and `up138-settle-report.md` for what it ruled.
Rows: `SURFACE-CHECKLIST.md` `### Text annotations: selection and pill`, `### Text annotations: comment input`, `### Text annotations: composer chip and card`, `### Text annotations: delivery to the agent`. Update verdict cells.

## Behavior to deliver

- Selecting text in a reply shows upstream's glass pill under the selection's end with exactly three buttons in this order: Mention, Add to chat, Ask in side chat. No Attach.
- Motion as upstream's (fade and rise in 160 ms; scroll dismisses; fades out in place). Reduced motion: no rise.
- Mention: upstream's behaviour, the quoted passage into the composer's draft at the caret (side chat: its own draft).
- Add to chat and Ask in side chat: exactly U22's behaviour, from `annotation_layer.luau` (badge, chip, delivery text byte for byte as gpui's `zeron_proto::quotes::with_quotes`).
- Keyboard: Escape closes the pill and keeps the selection (as upstream); the pill's buttons are reachable by Tab.
- Side chats, splits and the right-pane Markdown (where U22's selection works) get the same pill. v2 copies where they apply (note the v2 `lane_tab.luau` undefined `split` in `annotate`, NOTES U22: fix it if you touch that path).

- Restore upstream's test of Mention in a side chat ("a passage mentioned in a side chat's draft goes in full, and comes back with it if it doesn't go") from `git show accccc852:apps/zgx/ui/tests/side_chat_parity.test.luau`, adapted to our draft, as the settle report says.

## Keep

U22's annotations, the prompt format, persistence and clearing. Idle 0 frames once the pill has gone.

## Owned scope

`ui/ds/transcript.luau` (selection Action), `ui/ds/annotation_layer.luau`, `screens/chat/lane_tab.luau` and `composer.luau` as needed, fixtures, tests, locales, v2 copies. Excluded: `crates/**`, `.maestro/bundle/**`.

## Proof

Luau tests: three buttons in order, no Attach; Mention puts the quote in the draft; Add to chat opens the input and Enter gives badge and chip; Ask in side chat fills the side chat's draft; scroll dismisses; Escape closes and keeps the selection. Falsify two. Mock Dev: select in a mock reply, run each word. Motion feel and shots to the Mac list.

Report: `.maestro/topic/zgx-port/u27f-report.md`, `## Mac proof list` U27f-M1... Working tree only, nothing committed.
