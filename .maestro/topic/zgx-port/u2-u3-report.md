# U2 + U3 handback

```text
Status: DONE, with one finding for the lead to rule on (paint defect, see "Open defect")
Claim: Every system entry and reply part gpui displays now reaches the zgx transcript as a typed
       quiet line. Computer rows are named as gpui names them and carry no typed text, no clipboard
       value and no JS tool output.
Proof: Live on Beta Dev 60 (port 49860), Luau fixture test, Rust unit tests. A mutated redaction fails
       the test. Details below, each with its layer.
Assumptions not verified: The hint tooltip was never seen drawn (see "Not proven").
Residual risks: The paint defect below. An agent-written `computer` title can still name a secret.
Incidental findings: gpui redaction gaps and other items, below.
```

Nothing is committed. Beta Dev 60 is still running with this code.

## Part and entry kinds

Source of the kind list: `MessagePart` in `crates/doc/src/parts.rs:377` (12 kinds) and `rows_for_entry` in
`crates/ui/src/transcript.rs`. No kind was invented.

### System entries (order follows `rows_for_entry`)

| Entry | gpui draws | zgx now (`line`) | Proven |
|---|---|---|---|
| `switch` part | SwitchMarker seam | unchanged seam | existing `seam` test, 1 passed |
| `classifier` part | RowKind::Classifier card | `classifier`, engine's label ("Classifier: same task") | fixture, Rust |
| `compaction` part | RowKind::Compaction divider, or merged into the classifier card | `compaction`, engine's label | **live** |
| `fork` part | see gpui finding 4: blank divider by reading; ForkMarker only on non-system entries | `fork`, "Forked from X", no click | fixture, Rust; mock refuses `ForkChat` |
| `handoff`, same chat | Handoff row | unchanged seam (`handoff_switch`) | existing |
| `handoff`, with `sourceChatId` | "Continued from X" / "Context handoff" | `handoff`, those words | fixture, Rust |
| text, `Claude Code /` + JSON payload | ClaudeCommand card | `claude_command`, the label only | **live** |
| text, `Claude Code settings · ` | ClaudeConfigSummary | `claude_config` | **live** |
| text, computer notice | ComputerNotice card | `computer_notice`; revoked via `revoked_label` | **live** (setup note) |
| text, Disclosure notice | nothing | nothing | Rust |
| any other text | Divider with hint | `divider`, hint as tooltip | **live** (tooltip not proven) |
| no text | empty Divider | nothing, on purpose | Rust |

### Assistant parts (`blocks_of`, `compact_blocks`)

| Part | gpui draws | zgx now | Proven |
|---|---|---|---|
| `text`, `reasoning`, `tool`, `image`, `visual`, `error` | as before | unchanged, except computer tools (below) | existing tests |
| `input`, ordinary | InputChip | line: "Pick → A", or "Pick: awaiting your answer" | fixture, Rust |
| `input`, secret | SecretRequest card | line: "Secret requested: X", never an answer | fixture, Rust |
| `input`, consent / foreground / plan | Consent, Foreground, Plan cards | the same generic line, no buttons | Rust (generic path only) |
| `fork` on a reply | ForkMarker | line | fixture |
| `switch` on a reply | SwitchMarker | line, "Switched from A to B" | fixture |
| `handoff`, `classifier`, `compaction` on a reply | nothing (`transcript.rs:2728`) | stays dropped | Rust |
| denied computer call | ComputerNotice::ControlDenied, once per tool | line, once per tool | Rust |

## U3: what a computer row shows

gpui identifies calls with `zeron_proto::computer::presentation::computer_call`: server `zeron`, any provider
wrapping, and the raw `_toolName` shape. zgx now calls the same function. The single gate is
`tool_details::computer_row`, and `tool_live` returns from it before `call_text` or `tool_fields` can run.

| Thing | zgx |
|---|---|
| Row name | `computer_action_label`, as gpui's `chip_label`, except the three below |
| `computer_type_text`, `computer_browser_type`, `computer_set_value` | "Typed text in Notes", "Set a value in Notes". **Stricter than gpui**, which quotes the text |
| Opened call | `computer_call_rows` only ("Target: Password"), never input JSON |
| Clipboard read, typing, paste, write, `computer_run` with text steps | `computer_output_hidden`: no output, no `output_ref` |
| `computer` JS tool | title as name, action lines as its output. **All raw output and `output_ref` withheld, stricter than gpui** |
| Group | "Used Notes · 3 actions" via `computer_group_segment`; computer tools never share a group with others (`tool_genus`) |

Rows still use the `exec` glyph. `ds/activity` has no computer kind, and it is outside this scope.

Non-vacuous: the live doc holds the secret (`"detail":"hunter2-secret"` read over `WatchDocMessages`). The
transcript tree has 0 matches for it, with the rows opened.

## Files changed

- `apps/zgx/src/chat.rs`: `system_row`, `line_block`, `denied_block`, `genus`, `computer_tool`, group summary, 2 tests
- `apps/zgx/src/tool_details.rs`: `ComputerRow`, `computer_row`, `computer_tool_of`, `withheld_label`, `action_line`, 2 tests
- `apps/zgx/ui/ds/transcript.luau`: `line_words`, `line_row`, the `system` branch in `row()`, a `line` block branch in `blocks_of`, `Message` / `Block` fields. Granted mid-run. **Slightly more than the one branch asked for:** the `line` block branch is what draws reply parts, and `under()` and `on_hover` also skip `system`
- `apps/zgx/ui/tests/transcript_lines.test.luau`: new, granted mid-run; reuses `display_tools_fixture.luau`
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json`: 5 new keys in both
- `apps/zgx/ui/ds/locale_en.luau`: **outside the granted paths.** Generated by `tools/i18n.py merge` from en.json, not hand-edited

Three new comments, each a why. No `rustfmt` was run.

## Commands and results

| Command | Result |
|---|---|
| `cargo check` (apps/zgx) | Finished, no new errors |
| `cargo test --bin zeron-zgx -- chat:: tool_details:: visuals` | 62 passed, 0 failed, 6 ignored |
| Same redaction test with `withheld_label` disabled and the `computer` output gate removed | **FAILED** at `tool_details.rs:448`, then source restored and rerun green above |
| `zgx test ui "host-written"` | 1 passed |
| `zgx test ui` with filters "transcript" / "display" / "find" / "seam" / "side chat" | 6 / 4 / 20 / 1 / 25 passed. "side chat" ran before the tooltip fix in `line_row`, the other four after it |
| `tools/i18n.py check` | no problem naming the transcript; 30 existing problems elsewhere |
| `zgx lint ui`, `zgx check ui` filtered to `ds/transcript` and `transcript_lines` | no matches |
| `zeron app errors --target "Beta Dev 60"` | none of mine; see below |

Errors on Dev 60: my first build threw `tooltip takes a string or a node, not function` at `line_row`. Fixed, and
it no longer appears. What remains is the known `boundary.luau:155` warning and one new layout warning,
`screens/shell/init.luau:586` (presence, zero size). I did not touch that file and did not trace the warning.

`zgx` was not on PATH, so I built it at the app's pinned rev into
`/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli/bin/zgx`.

## Screenshots (viewed)

- `.maestro/topic/zgx-port/shots/u2-compaction-live.png`: compaction row, live
- `.maestro/topic/zgx-port/shots/u2-notes-live.png`: compaction, divider, computer notice, Claude card and config rows, live
- `.maestro/topic/zgx-port/shots/u3-computer-row-live.png`: first capture, taken mid-animation
- `.maestro/topic/zgx-port/shots/u3-typed-row-open-live.png`: settled, "Typed text in App", "Read the clipboard", "Sign in to Notes" opened to "Typed text in Notes / Clicked in Notes ×2"
- `.maestro/topic/zgx-port/shots/u2-ghost-after-scroll.png`, `u2-ghost-with-seam-rows.png`: the open defect

## Live and fixture

**Live on Beta Dev 60:** compaction (scripted `compacted` event through the real engine fold), divider, computer
notice, Claude command, Claude config (real `WriteChatNote` RPC), and computer rows (scripted `toolCall` /
`toolResult` through the fold). Script: `.maestro/topic/zgx-port/u2-u3-mock.json`.

**Fixture or unit test only, not live:** classifier, fork (mock answers "Mock cannot fork or rewind a session"),
continued-from handoff, input lines, secret line, reply fork and switch, denied notice (Rust only).

**Not proven:** the hint tooltip was never seen drawn. I hovered once and no tooltip showed in the shot; I did not
pursue it.

"Typed text in App" shows "App" live because the doc drops a plain computer tool's input, including `app_name`,
as gpui's doc does too. Only the `computer` script keeps a badge (`computer_badge`, `parts.rs:1150`).

## Open defect: ghost paint after scrolling

After scrolling up and back to the end, an earlier long reply paints over the last rows, though the tree places it
off screen (y = -819). It persists across frames and survives leaving and returning to the chat once scrolled again.
See `u2-ghost-after-scroll.png`.

| Chat | Result |
|---|---|
| Long reply + tool turn + compaction row only | clean |
| Same + 4 system notes | **ghost** |
| Same chat with `line_row` swapped for the existing `seam()` | **ghost**, so the row's drawing is not the cause |
| Same content, no system rows | clean |
| Long reply far from the end + 3 or 4 notes | clean |

Reading: it needs a long reply within about a view of a run of short rows. Cause unknown. My untested guess is the
interplay of `ui.list` and windowed Markdown (`ds/markdown.luau:1501`). Consecutive short rows could not occur
before this change, so **U2 makes the defect reachable** even though it did not write the fault. I left it: a fix
is outside the small branch you granted, and a workaround would be a hack. Your call whether it blocks U2 or goes
to U20.

## gpui redaction gaps (reported, not fixed)

By reading the code, except where marked live.

1. `chip_label` (`transcript.rs:14905`) uses `computer_action_label`, which quotes typed text for `computer_type_text`, `computer_browser_type` and `computer_set_value`. `computer_rows_use_codex_label_pairs` pins this as expected. `computer_chips_expand_to_redacted_rows_and_hide_clipboard_reads` only checks `invocation` and `detail`, so it misses the chip name.
2. The JS tool's typed text reaches the doc: `action_summary` (`js_tool/mod.rs:95`, 24 chars) and `stamp_computer_summary` (`parts.rs:1180`). **Seen live in the doc.** `transcript.rs:2131` then draws it as "Typed text “…”". This is also an engine-side issue: the text is persisted and synced to other devices, whatever any client draws.
3. `computer_output_hidden` is false for `computer`, so a script's raw output and `output_ref` stay open, and a script that reads the clipboard would expand.
4. Not redaction: `rows_for_entry` returns early for a system entry without a `switch` part. The engine writes `fork` on a System entry (`rpc.rs:5414`), so gpui appears to draw an empty divider, and the ForkMarker arm is unreachable for it. Mobile draws it (`crates/mobile/src/layout/rows.rs:772`). Not run.

## Noticed and left alone

- The `computer` title is agent-written and shown as gpui shows it; it could name a secret.
- Classifier and compaction are two rows. gpui merges them (`merge_compaction_rows`); left for U20.
- Rows are not clickable: fork does not open its source, cards have no actions. Consent, foreground and plan lines have no buttons, and a resolved foreground with no outcome shows a line where gpui shows nothing.
- Not ported: the "Sidechat of" row (synthesized from chat metadata, not an entry), the user-entry "Resumed" divider (`RESUME_PROMPT`), the handoff packet on a user entry, `group_computer_rows_by_app`, and tool-row variants such as SentMessage, PlanEstimate, NativeRoute and HtmlRender.
- Dev 60's data dir now holds my control chats.
