# Lane F, sub-agent F-A: annotations and lanes

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. Luau tests ran with `scratchpad/zgx-cli-z` (5ccb0e95) first, then all touched filters again with `scratchpad/zgx-cli-F` (2750660e, i18n): `side chat` 74/0, `threads:` 13/0, `preview annotations` 1/0, `annotations` 18/0, `split` 21/0, `compaction` 15/0, `pages` 18/0, `pick` 87/0. Nothing recorded in NOTES or CLOUD-SUMMARY-2 and no lane E/V/Z commit had already settled any of these eight; all eight are fixed. No Dev was driven.

| FAIL | Result | Commit | Test (falsified) | Dev 77 beside gpui Dev 85 |
|---|---|---|---|---|
| U20-M1 split lane has no compaction wait row | Fixed: `lane_tab` `make_transcript` passes `compaction_wait` from the lane's own session, as `session.luau` does (main and v2 copies) | `83668dceb` | `side_chat_parity`: "a side chat compacting says so in its transcript, as the chat page does" (fixture command `side_compacts`). Prop renamed: fails at :361; restored | Mock with `ZERON_MOCK_COMPACT=claude`, `_COMPACT_MS=30000`, split two mock chats, `/compact` in the right pane: "Compacting · Ns" row in that pane, as gpui's |
| U21-M2 delegate chip shows raw model id | Fixed: `shared.luau` `model_label` also matches the catalog's `<harness>/<id>` value (`src/chat.rs:1777`) against a child's bare id. The fixture catalog's GPT-6.1 now uses the real `codex/gpt-6.1` shape | `cbd8d178e` | `chat_threads`: "threads: a delegate says its harness, role and model…" ("builder · GPT-6.1"). Old match: fails at :33; restored | A mock delegate: the chip reads "Mock 1" / "Fable 5", not "mock-1" |
| U22-M7 Ask in side chat from inside a side chat lands nowhere | Fixed. Cause: after its first send, a side chat is no longer in `lanes.unsent` and its tab has no `data.parent`, so `ask_side` got the side chat's own id and staged on a new chat that nothing shows. Now the parent comes from the side chat's row (`lanes.child_row(chat).parent`); split panes are unchanged (main and v2) | `6ea421936` | `side_chat_parity`: "Ask in side chat from a side chat's reply stages the passage on its parent's newest side chat, the one shown" (`1 annotation` on that side chat). Row lookup removed: fails at :372; restored | In a sent side chat, select in its reply, Ask in side chat: a chip on the shown side chat's composer |
| U27f-M4 Markdown preview pill 40 pt too high | Fixed. Cause: the preview's `ui.overlay`, which holds `SelectionMenu` and `layer.Overlay()`, was not `relative`, so the layer's absolute pill and input were placed against the File viewer panel (header and tree included) while `place_of` counts from the scroll view. It is now `relative = true` | `16512691d` | `files_annotations` "preview annotations…": pill y = selection bottom + 6 and its right edge = the selection's end; comment input over the line. Without `relative`: `"106,580" to be "146,868"` (40 high, 288 left); restored | Files, a rendered `.md`, tree shown: pill under the selection, input over the line |
| U22-M6 preview: pill, input and edit card over the file tree; side chat quote loses its source | Fixed. Placement: same commit and cause as U27f-M4. Source: `files/init.luau` passes the file's relative path to `lanes.ask_side(chat, text, rel)`, which stages `{ text, source }` (gpui's `Quote::annotation(text, source)`) | `16512691d` | Same test: Ask in side chat from the preview stages `source = "docs/guide.md"`. Path dropped: fails at :91; restored | Preview, Ask in side chat: the side chat's card says "Selected text from README.md:" |
| U22-M3 tip on a 0x0 box; amber badge 2.1:1 | Fixed, in two parts. (1) Tip: it is placed from its laid-out size, an `on_resize` state. The ref's `width`/`height` were untracked and 0 at first layout, so the tip sat on the badge's centre and 11.5 over its top. (2) Badge fill: gpui's `deep_accent` (`crates/ui/src/annotations.rs:120`), the accent capped at lightness 0.56 and saturation 0.55, through a new `html_picks.capped` that `M.ink` now shares; the unused `zeron.annotation.badge` token is gone | `7d813d5a1` | `chat_annotations`: "a badge's tip stands above it, centred on it, inside the transcript…" (50-character comment). Size never set: fails at :534; restored. The badge colour has no test (pixel); prove it on the Dev | Dark, Appearance accent Amber: badge about #cc9851 under the white number (was 233,166,75). Default purple barely moves (l .578 → .56). Hover a badge with a 50-character comment: tip centred above it, inside the transcript |
| U22-M4 composer card stays over the edit card after its pencil | Fixed: once `editing` is set, the chip is rebuilt without its tooltip card (zgx `tooltip` takes no function and nothing closes it from script); the pointer coming back to the chip brings the card again | `612d28ff4` | `chat_annotations` "the card's pencil opens the comment again…" now asserts `#composer-annotations-card` is gone after the pencil. Effect off: fails at :211; restored | Hover "1 annotation", click the pencil: the card goes, Cancel and Save are free; hover the chip again: the card is back |
| U22-M2 split lane: Add to chat collapses the reply, input below the pane | Fixed. Reproduced in `shell_fixture` with a block reply (tools + text) in a split pane: `ds/markdown.luau:1589` raised `attempt to index nil with 'reveal'`. A washed block (the open input's wash) took the find path with `find = nil`, because a split pane passes no find, so the chunk's text was dropped (384 → 134 tall) and the anchor moved with it. Now `local reveal = if find then find.reveal else nil` | `fa1bc41ba` | `split_jump`: "Add to chat on a reply's text in a split's pane washes the line and keeps the reply whole, its input in the pane" (no app error, same reply height, editor in the pane). Old line: the runtime error at :219; restored | Split, a mock reply with tools and text, Add to chat on its second line: the reply stays whole, the input over the line inside the pane |

## Locale keys added

None.

## v2 files changed (for the Lead's bless)

`ui/templates/zeron-v2/screens/chat/lane_tab.luau` (U20-M1 `compaction_wait`; U22-M7 parent from the row).

## Files touched

`ui/screens/chat/lane_tab.luau`, `ui/templates/zeron-v2/screens/chat/lane_tab.luau`, `ui/lanes_fixture.luau`, `ui/tests/side_chat_parity.test.luau`, `ui/screens/chat/shared.luau`, `ui/chat_fixture.luau`, `ui/ds/file_viewer.luau`, `ui/screens/chat/lanes.luau`, `ui/screens/files/init.luau`, `ui/tests/files_annotations.test.luau`, `ui/ds/annotation_layer.luau`, `ui/ds/html_picks.luau`, `ui/tests/chat_annotations.test.luau`, `ui/ds/composer_cargo.luau`, `ui/ds/markdown.luau`, `ui/tests/split_jump.test.luau` (all under `apps/zgx`).

Outside the owned list:
- `screens/files/init.luau`: one argument added.
- `ds/html_picks.luau`: `capped` exported for the badge.
- `ds/markdown.luau`: the U22-M2 root cause (one line).

## Notes

- With `zgx-cli-z` (5ccb0e95), two `pages:` tests fail at HEAD with or without these changes. They pass with `zgx-cli-F`.
- A `find` filter run shows one red, `settings_in_place.test.luau:48` ("About & updates" outside the nav's clip): the known settings nav class, not from this work.
- The probe I wrote (`zz_fa_probe`) was moved out of `tests/` into scratch `laneFA/` before any commit. `tests/zz_fc_probe.test.luau` is another sub-agent's.
