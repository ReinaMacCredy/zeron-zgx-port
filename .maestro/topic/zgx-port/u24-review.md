# U24 review (independent)

Scope: `git diff 939e4a4 9efa0e3`, read against crates/ui (transcript.rs, transcript/secret_card.rs, transcript/claude_cards.rs, markdown/inline_code_links.rs, markdown/render.rs, markdown/link_interaction.rs, workspace_links.rs, tool_images.rs, shell.rs) and crates/proto (view.rs, claude_cards.rs, agent.rs).

What I ran:
- `zgx test ui "kinds:"`: 17 passed.
- `zgx test ui "Tab and ⇧Tab through a long chat"`: passed.
- Probes on a copy of `apps/zgx/ui` in the scratchpad (`r24/ui`, with probe commands added to its fixture and `tests/zz_review_probe.test.luau`). No source file in the repo was edited.
- Host tests were not rebuilt. The disk had 3.8 GB free, and a `zeron-zgx` test link costs about 0.6 GB plus incremental data. Neither existing test binary has U24's tests.

Findings by severity: 1 high, 8 medium, 21 low (30 in all).

## Must fix

1. **high**: `apps/zgx/ui/screens/chat/lane_tab.luau:1104` (also its v2 copy `templates/zeron-v2/screens/chat/lane_tab.luau`, and `screens/chat/pills.luau:490`), with `apps/zgx/ui/ds/transcript_rows.luau:338`.
   - **What is wrong:** U24 passes `on_secret`, `file_link`, `on_sign_in`, `current_model` and `on_model` only from `screens/chat/session.luau`. `lane_tab` draws every split pane, the 6-pane tree included, and every lane, and it passes none of them. So in a split pane:
     - the secret card's Save securely and Decline do nothing, silently: `answer` returns at `not props.on_answer`, and both buttons look enabled;
     - a signed-out error has no Log in;
     - file links have no trailing glyph and no sole-file row;
     - the `/model` chips do nothing.
   - **Repro:** open a chat that asks for a secret in a split pane, type the secret and press Save securely. Nothing is sent, the card stays, and the agent keeps waiting.
   - **Fix:**
     - Pass the same five props from lane_tab, and from its v2 copy, with the pane's chat id.
     - In `Secret`, when `on_answer` is nil, show the card without the field and the buttons, or show the failure line, rather than a dead button.

2. **medium**: `apps/zgx/ui/ds/transcript_rows.luau:341-343`, `apps/zgx/ui/screens/chat/store.luau:220`.
   - **What is wrong:** the action is not guarded for an old host. On a host without `chat.answer_secret`, `ui.call` raises synchronously ("no host action named `chat.answer_secret`", zgx-script calls.rs). `busy:set(true)` has already run, so the click is a script error, and the card stays busy for good, with Save securely and Decline both disabled.
   - **Repro:** probe `zzprobe: old host secret`. The fixture's `store.answer_secret` is replaced by the real `ui.call`. The test prints the runtime error, then `Save securely ... disabled` and `Decline ... disabled`.
   - **Fix:** wrap the call in `pcall` and route its error to `failure`. Set `busy` only once a promise came back. A host without the action could also fall back to the composer pill's decline-only `AnswerSecret`.

3. **medium**: `apps/zgx/ui/ds/activity.luau:589-601`, `apps/zgx/ui/ds/transcript.luau:1774` (`open_file = props.open_link`).
   - **What is wrong:** a tool row's name takes the click whenever the tool has a `path`, whether or not the panel can open that file. Clicks on these names are swallowed, with no file opened and no fold:
     - a read of a file outside the folder;
     - a skill whose SKILL.md is under `~/.claude`, the usual case;
     - an absolute path with no `.` in its name, which `FileLinks.resolve` rejects.

     gpui offers the click only when `opener.opens(path)` (transcript.rs:14969-14973).
   - **Repro:** probe `zzprobe: tool name outside the folder`. A read row with `path = "/etc/hosts.conf"` and an output: a click on `.tool-target >> "hosts.conf"` leaves `calls` without `open_file` and the output unshown. A click on the row's verb opens it.
   - **Fix:** pass `file_link` to Activity, and set `on_click` and `cursor` only when `file_link(path)` is true. Otherwise leave the click to the row.

4. **medium**: `apps/zgx/src/chat/code_links.rs:179-181` against `apps/zgx/ui/screens/chat/file_links.luau:260-262`.
   - **What is wrong:** the host rewrites any existing file named in a code span into `[name](relative)`. The Luau resolver refuses a relative path whose file name has no `.`. So `Makefile`, `Dockerfile`, `LICENSE` and `bin/zeron` lose their code look and become dead links: no glyph, and a click opens nothing. gpui links these as absolute `file://` targets, which open.
   - **Repro:** probe `zzprobe: extensionless file link`. `[Makefile](Makefile)`, which is what `linked_in` emits for a `` `Makefile` `` span at the root, shows `role:link "Makefile"`, and a click records no `open_file`.
   - **Fix:** emit a target the resolver accepts, such as the absolute path inside the root as `file://…`, which `resolve` maps back to relative. Or make code_links leave such names as code. Then move the checklist row "Inline code naming a real file becomes a link" from HAVE to PARTIAL.

5. **medium**: `apps/zgx/ui/ds/markdown.luau:406`.
   - **What is wrong:** the line is `local src, mono = if mark then Mark.glyph(mark) else nil, false`. A Luau if-expression yields one value, so `mono` is always `false`. One-ink marks (OpenAI, Grok, Cursor, Devin, Hermes) are drawn untinted, black, on the thread chip, and vanish on dark. ds/mark says so itself: "or they vanish on dark".
   - **Repro:** probe `zzprobe: if-expression truncation` prints `x false` for the same construct. On the Mac (U24-M9), the Codex chat chip in the dark theme.
   - **Fix:** `local src, mono = nil, false; if mark then src, mono = Mark.glyph(mark) end`.

6. **medium**: `apps/zgx/ui/ds/transcript.luau:1687-1692` with `:317-320`.
   - **What is wrong:** the hover strip is keyboard-reachable only for a message that has a focusable child. The strip mounts only while hovered, and `on_focus` fires only when focus enters a descendant. A prompt or reply of plain text, the common case, has no stop at all, so its Copy can't be reached by keys. The focus walk's +2 (25→27) shows that only two messages in that chat gained a stop.
   - **Repro:** probe `zzprobe: plain replies keyboard strip`. In `kinds_long`, Shift+Tab 12 times from the composer: no transcript node is ever focused (`FOCUSED_IN_TRANSCRIPT 0`), and Copy never shows.
   - **Fix:** keep the strip's Copy in the tab order always, drawn transparent until hover or focus. Or make the message column itself a focus stop that shows the strip. Then extend `kinds: focus coming into a reply…` to a plain prompt.

7. **medium**: `apps/zgx/ui/ds/markdown.luau:707-712`.
   - **What is wrong:** the U+2060 that copying across a file link picks up should be stripped. A selection across a linked name carries an invisible U+2060 (the test counts three per glyph in the node's text, `transcript_kinds.test.luau:52-53`). It reaches:
     - Cmd-C;
     - annotations (the host's `read_selection`);
     - a path pasted into a terminal, where `parse.rs⁠` is not `parse.rs`.

     gpui maps the glyph's slot back to nothing.
   - **Fix:**
     - Strip U+2060 in the host's selection read, the path that annotations and Ask in side chat take.
     - For Cmd-C, name the zgx core change, to be made on the zgx fork: an icon-only span with no text, or a span flag that keeps it out of the copied text (`crates/zgx-script/src/node.rs` span, `crates/zgx/src/selection.rs`).
     - Leave the row PARTIAL until then.

8. **medium**: `apps/zgx/ui/ds/transcript_rows.luau:422` (TextField `password = true`). The underlying cause is in zgx core: `crates/zgx-script/src/driver.rs` `tree_lines`.
   - **What is wrong:** the field is not masked end to end, only where it is painted:
     - The driver tree shows the typed secret twice: as the textbox's value (`textbox "Secret" ="tskey-SECRETVALUE"`) and as a child text node. That tree is the one `zgx inspect`, `zeron app tree` and the `app_inspect` tools read, so an agent driving the Dev puts the secret into its transcript.
     - ds/text_field adds a reveal (eye) button that gpui's card does not have. gpui's input is `with_masked()` only. Revealed, the field is a plain input that can be copied.
   - **Repro:** probe `zzprobe: secret in tree` prints `MASKED_HAS_VALUE true` and the textbox line above.
   - **Fix:**
     - On the zgx fork, mask a secure editor's semantics value and its text node in the tree dump and in accessibility.
     - Give TextField an option to drop the reveal, and use it here.
     - Add a Mac check that the macOS accessibility value of the field is masked.

9. **medium**: `apps/zgx/ui/tests/transcript_kinds.test.luau:165-208`.
   - **What is wrong:** reading place is proven for a row growing above, a question answered above, and a steer. The brief names four cases, and two have no test: an image loading above the view, and a tool row folding above it. The steer test checks only that Prompts 1 and 2 are not on screen, so a jump short of the top passes.
   - **The scroll-anchor test itself:** it does prove something:
     - The row it grows is reply n−1, mounted by the overscan, and the test checks that reply n's y holds.
     - A list that does not anchor moves reply n down by the growth. That is the mirror of the +Δ double compensation that the delegate saw fail.
     - The anchor itself lives in zgx's measured list. It was never removed for a falsification, only over-corrected.
   - **Fix:**
     - Add an image-size-arrives-above test (the fixture's picture stub resolving late) and a fold-above test (a row above the view toggled).
     - In the steer test, assert that the last visible line keeps its y.

10. **low**: `apps/zgx/ui/ds/markdown.luau` (link `on_click`).
    - **What is wrong:** "Cmd-click as gpui" was deferred to the Mac (U24-M3), but gpui's code already answers it. A Cmd-click is `LinkAction::External` (markdown/link_interaction.rs:191), and `activate_session_link` rejects External for a file link (shell.rs:5944-5961). So in gpui a Cmd-click on a file link does nothing, and on a web link it goes to the default browser. zgx opens the file on any click.
    - **Fix:** if zgx's click event carries modifiers, ignore Cmd on file targets and send web targets out. Otherwise name the core change and record the difference in the report.

11. **low**: `apps/zgx/ui/ds/transcript_rows.luau:548-600` with `M.texts` at `:50-85`.
    - **What is wrong:** Find counts hits it cannot mark or reveal:
      - the pending card's command (drawn with `ui.text`, not `found`);
      - the terminal-only notice (its `find` argument is unused);
      - a stale card, whose body is the stale words while `texts` gives the card's text;
      - a `/context` card, which ContextCard draws while `texts` indexes its raw output.

      The tally says "1 of 1", but nothing is highlighted and Next doesn't scroll to it. `kinds: find in chat…` checks the tally only (its `/doctor` case passes unmarked), so it cannot fail on this.
    - **Fix:**
      - Draw the command and notice words through `found`.
      - Make `texts` return what is drawn.
      - In the test, assert a `match` wash on each hit's node.

12. **low**: `apps/zgx/ui/ds/transcript_rows.luau:328-331`.
    - **What is wrong:** the typed secret and `sent` are per mount:
      - If the card settles from elsewhere (timed out, cancelled, declined from the composer pill), `value` keeps the typed secret in Luau state while the row stays mounted. gpui drops the input (`secrets.inputs.remove`).
      - A row that scrolls out and back loses both the typed text and the fact that it was sent, so a sent card asks again until the doc catches up.
    - **Fix:** clear `value` when `shown()` leaves pending. Keep `sent` and `busy` keyed by request id at module level, as gpui's `SecretCards` does.

13. **low**: `apps/zgx/ui/ds/transcript_rows.luau:359-361`, `apps/zgx/ui/screens/chat/session.luau:339-342`.
    - **What is wrong:** when `on_answer` returns nil (session's `which()` is nil), `done(true)` runs, and the card says "Secret saved" although nothing was sent.
    - **Fix:** treat a nil return as a failure. gpui returns early, before busy, when there is no chat or engine.

## May leave

14. **low**: `transcript_rows.luau:357`.
    - **What is wrong:** a failure reads "The secret wasn't saved. Try again.", except offline. gpui shows the engine's own error (`engine_error`, secret_card.rs:315).
    - **Fix:** show `e.message`, with gpui's prefix stripped.

15. **low**: `apps/zgx/src/chat/code_links.rs:28-34,174,179`.
    - **What is wrong:** `std::fs::metadata` follows symlinks. A span through a link out of the folder (`out/passwd`, with `out -> /etc`) becomes a link, and files.rs `inside()` (:1208) then refuses it: "That's outside this project". No content leaks, but it makes a dead link and a stat outside the folder.
    - **Fix:** canonicalize the joined path and require it to start with the canonical root, as `inside()` does.

16. **low**: `code_links.rs:56,107`.
    - **What is wrong:** two cases go wrong:
      - A code span inside a link's text with other words (`` [see `a.rs`](url) ``) is rewritten into a nested link, which displays garbled. gpui works on the parsed tree.
      - A span in a list item indented 4 or more is taken as indented code and not linked.
    - **Fix:** skip spans inside open link text, and track list context. Or run on ds/markdown's parse.

17. **low**: `apps/zgx/src/chat.rs:4955` (`reply_words`) and `apps/zgx/src/transcript_kinds_tests.rs:82`.
    - **What is wrong:** on performance:
      - Links are decided once, at settle, and cached with the built row. A file made or deleted later keeps its old verdict, where gpui resets on the roots' revision.
      - When a chat opens, every settled reply's spans are stat'ed on the UI thread with no probe memo. gpui memoizes its probes per revision.
      - The 2,000-row measure sets prebuilt rows on the Luau side, so none of this host work (stats, `tool_images`, row building) is in the numbers.
      - The numbers themselves (open +1.5 ms, about 10%; scroll p50 unchanged) are plausible for the Luau side only.
    - **Fix:** memoize probes per chat. Add a host measure that builds a 2,000-entry doc through `built_entry`.

18. **low**: `chat.rs:5449` (`group_summary`), `chat.rs:5593` (`tool_row` `parsed`), `chat.rs:5693` (`image_paths`).
    - **What is wrong:** every rebuild of a streaming entry (each change) clones and deserializes every tool call twice, and scans every tool's input JSON for images. Outputs are 160-character summaries, so this is cheap, but inputs can be large.
    - **Fix:** parse each part once per build and reuse the result.

19. **low**: `apps/zgx/ui/ds/activity.luau:120`, `chat.rs:5615`.
    - **What is wrong:** gpui draws a zeron device call with SMARTPHONE (transcript.rs:14595) and its MCP detail as `server · action` (view.rs:792). zgx shows the widget glyph and `zeron.device_screenshot`. The mock seed shows exactly this row.
    - **Fix:** a `device` kind with the smartphone glyph, and " · " as the separator. Or name both in the report's defaults.

20. **low**: `activity.luau:129-132`.
    - **What is wrong:** the skill ink is a hard-coded hex (`#7f22fe` / `#c4b4ff`) through `ui.raw`. Custom and high-contrast themes don't follow it.
    - **Fix:** a token.

21. **low**: `activity.luau:589`.
    - **What is wrong:** the clickable `.tool-target` is a bare row with `on_click` and no role or label, so the file can't be opened by keys.
    - **Fix:** give it the link role and a focus stop, or leave it as gpui's badge does.

22. **low**: `transcript.luau:1687`.
    - **What is wrong:** `on_focus` sets the hover, but nothing clears it when focus leaves. Tab out to the composer, and the last message's strip stays until the pointer crosses a row.
    - **Fix:** clear it on blur unless the pointer is over the row.

23. **low**: `apps/zgx/ui/ds/markdown.luau:500`.
    - **What is wrong:** `^%a[%w+.-]*:` takes a root-level `parse.rs:12` for a URL scheme. A paragraph of only that link gets the trailing glyph but not the file row.
    - **Fix:** test for a scheme only before any `.`, or after `FileLinks.resolve` has failed.

24. **low**: `ds/markdown.luau`.
    - **What is wrong:** gpui's `plain_file_reference_lines` (render.rs:2500), a hard-break list of file names each with its icon, is not ported.
    - **Fix:** add it beside `sole_file`, or list it as left.

25. **low**: `apps/zgx/src/chat.rs` `tool_row`.
    - **What is wrong:** the new verbs ("Waited for agents", "Patched", "Advisor", "Cloud", "Used") are host English, so zh-Hans shows English. This is the existing pattern for every tool verb.
    - **Fix:** localize verbs by kind in ds/activity, as a separate unit.

26. **low**: files outside the owned scope.
    - **What is wrong:** `apps/zgx/ui/ds/mark.luau` changed its export from a function to a callable table. `apps/zgx/ui/ds/user_message.luau` changed too. Neither is in the brief's owned list (`ds/transcript*`, `activity`, `markdown*`, `lightbox*`, new row files).
    - **Fix:** say so in the report.

27. **low**: comments.
    - **What is wrong:**
      - `chat_fixture.luau:1636-1637`, `:1691-1692` and `:1710-1711` are two-line comments that name the unit ("U24").
      - `transcript_kinds.test.luau:49-50` says "three a glyph" where the code puts one U+2060 per glyph.
    - **Fix:** one line each, without unit names.

28. **low**: SURFACE-CHECKLIST.
    - **What is wrong:** two verdicts claim more than the code does:
      - "Inline code naming a real file becomes a link: HAVE" (see 4);
      - "Copy message … HAVE", whose keyboard claim holds only for messages with a focusable child (see 6).
    - **Fix:** PARTIAL with the reason.

29. **low**: `transcript_rows.luau` `model_card` `on_model`.
    - **What is wrong:** gpui applies a `/model` pick only when the composer is bound to that chat (shell.rs:6652 `_ if !bound`). zgx configures it always.
    - **Fix:** check that the card's chat is the page's.

30. **low**: no change asked.
    - **What it is:** Escape typed in the secret field stops the running turn when "Escape stops the agent" is on (probe `zzprobe: escape in secret field`: `interrupt:s2`). gpui's `resolve_shell_escape` (shell.rs:3122) also interrupts while AwaitingInput, so this matches gpui.
    - **Fix:** none. Note it for the Mac check.

## Answers to the brief's checks, in short

- **Secret leaks:**
  - None in the host: `answer_secret` logs nothing, and errors carry no arguments.
  - Two leaks in the UI: the inspect tree (8), and Luau state held after the card settles (12).
  - There is a reveal button gpui lacks (8).
  - It is not guarded for an old host (2), and it is broken in split panes (1).
- **File links:**
  - Folder escapes are refused: `..`, `~`, an absolute path outside the root, and a URL scheme.
  - Symlinks are the only gap, and the file view refuses them (15).
  - The line arrives right.
  - Cmd-click differs from gpui (10).
  - Links come only after a reply settles. That costs nothing per frame and nothing per update while streaming, but it adds stats on open (17).
- **Tool rows:**
  - Click targets are wrong for files the panel can't open (3).
  - The device glyph and the separator differ from gpui (19).
  - The order and the verbs are as reported.
- **Habits:**
  - Reading place: partial (9).
  - Idle 0: proven by script calls, and live at 0 frames.
  - Find: partial (11).
  - Strip reachable by keyboard: partial (6).

The probe files are in `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/r24/ui` (`tests/zz_review_probe.test.luau`, plus probe commands added before `return ui.overlay` in its `chat_fixture.luau`).
