# Lane D report (items 1, 2, 7, and the tool-row file badge)

Worktree `.maestro/worktree/lane-d`, branch `lane-d`, base 279cc5610. Dev N=85.

## Findings before building

- Item 1: gpui has no streaming edit. The protocol carries no tool-input deltas (Claude's `input_json_delta` becomes an empty ReasoningDelta heartbeat, crates/harness/src/claude/normalize.rs:1343); an edit's diff arrives whole with its ToolResult. gpui file chips default closed; only a streaming thought chip defaults open (crates/ui/src/transcript.rs ~12579). Lead ruling (2026-11-13): build it as new behaviour: while the turn is live, a finished edit/write row in the live tail opens itself to its diff (+N −M, capped height), folds when the turn settles, a click still toggles.
- Item 2: gpui uses the Symbols set (miguelsolorio/vscode-symbols), not Material; zgx already copied it 1:1 (apps/zgx/tools/file_icons.py). Lead ruling: switch zgx file/folder icons to PKief's Material Icon Theme (MIT, v5.40.0), vendor only the icons the mapping uses, keep the generator and the license file.

## Item 1: live edit diff on the transcript row (commit 04f8a6f5c)

- Cause, in two parts:
  - A doc keeps an edit only as its counts, `diffStats`. gpui opens such a chip straight to its diff: it derives the ref `{chat}/{part}.diff`, which `FetchToolBlob` answers from the host's run journal (52c3428fe, `diff_ref_of` / `pending_diff`). zgx never derived that ref, so an opened edit showed only a stat row plus a "Show full diff" click, and a live edit showed nothing.
  - Nothing opened an edit row by itself while the agent worked.
- Fix:
  - Host: `tool_details::diff_counted_only`. `with_host` stamps `chat` on parts kept only as their counts, and `tool_fields` derives `diff_ref = {chat}/{id}.diff`.
  - `ds/tool_detail.luau`: opening a counts-only edit fetches its diff at once, as gpui does. Commands keep their auto-fetched output.
  - `ds/activity.luau`: while the group is the reply's live tail (`live`), a finished edit/write row (one with a diff or counts) opens by itself. Its detail sits in a scroll capped at 240 pt. A click still toggles it, and the reader's choice wins.
  - When it folds: the row folds with its group. The group itself already opens only while it is the live tail and folds when the agent moves on to text or the turn settles (gpui's `auto_open = streaming && last_ix == last_part_ix`, unchanged). So the diff shows while the edit is the newest work, not for the whole turn.
    - I tried keying the row on the message's `streaming` instead. It made no difference, because the group folds first, so I took it back out.
    - Keeping edits open for the whole turn would mean keeping their group open too. That is a group-behaviour change, and the call is the Lead's.
  - Test fixture: `ui/tool_detail_fixture.luau` gains `test_tool_live`.
- Checks:
  - `cargo test --bin zeron-zgx -- a_part_brings_its_summary a_cut_command_output_names`: 2 passed. Both are extended for the derived ref and the stamped `chat`.
  - `zgx test ui`, run with filters "an edit opens", "live tail", "what was fetched is kept", "a read opens", "a command", "running command", "output", "tool", "thought", "work", "edit" and "diff": all passed.
  - The old test "an edit opens to its files' counts, and to its whole diff when asked" now reads "an edit opens to its whole diff, fetched as it opens".
  - The new test "while the work is the reply's live tail, an edit opens by itself…" fails without the change: run against 279cc5610's `ds/activity.luau`, it fails with "expected false to be true" at line 66.
  - It also pins the cap. A 43-line diff opens live in a scroll 240 tall (tree: `scroll 820x240` over 908 of content).
  - Opened by click, the same diff is uncapped: its scroll is taller than 240.
  - The command test now checks that "Show all 30 lines" grows the detail's box by more than 200, so the scroll wrapper keeps growing with its content.
  - `zgx lint ui`: 0 errors.
- Proof: Dev 85, mock with `ZERON_MOCK_WRITE=1` and `ZERON_MOCK_DELAY_MS=1500`:
  - `shots/lane-d/live-edit-1-write-open-light.png`: the Write row open mid-turn.
  - `shots/lane-d/live-edit-2-both-open-light.png`: Write and Edit open by the live rule, with +5 / +2 −2. This light set is the clean proof.
  - `shots/lane-d/live-edit-2-both-open-dark.png`: in this shot the Edit row was open from an earlier click, because the mock reuses the part id `mock-edit` across turns and open state is kept by id. Only the Write row there shows the live rule.
  - `shots/lane-d/live-edit-3-settled-folded-light.png` and `shots/lane-d/live-edit-3-settled-folded-dark.png`: folded to "Edited 2 files" once settled.
  - `shots/lane-d/live-edit-settled-open-light.png`: the settled row opened by click, its diff fetched by the derived ref. App state `tool_blobs` holds `<chat>/mock-edit.diff` ready.
- Checked:
  - A wheel over a detail that does not overflow still scrolls the transcript (Dev, `#transcript`).
  - At 200 ms mock pacing the diffs show briefly. In the mock the edits come last, right before the turn ends.
- Not done: lines do not stream in while the agent is still typing the Edit/Write input. The protocol carries no tool-input deltas (Claude's `input_json_delta` is only a heartbeat). This is the Lead's ruling: no protocol change.

## Item 2: Material file and folder icons (commit ecad26031)

- Finding: gpui does not use Material. Its file icons are Symbols (crates/ui/assets/file-icons, crates/ui/src/file_icons.rs), and zgx already copied that set 1:1, so "as gpui does" did not hold. Following the Lead's ruling, zgx now uses PKief's Material Icon Theme 5.40.0 (MIT). gpui and crates/mobile stay on Symbols.
- Change:
  - `apps/zgx/tools/file_icons.py` now takes an unpacked theme directory: `python3 apps/zgx/tools/file_icons.py ~/.vscode/extensions/pkief.material-icon-theme-5.40.0`. It copies only the icons the mapping uses: 1186 of 1256, about 0.9 MB, flat under `ui/assets/icons/files/`. That includes each folder's `-open` and every `_light` redraw. It keeps `LICENSE.material-icon-theme.txt` beside the icons and writes `ui/ds/file_icons_map.luau` (names, extensions, folders, plus a `light` set). Keys are written unescaped, because Luau rejects `\uXXXX`.
  - `ui/ds/file_icons.luau`:
    - Lookup order is unchanged: exact name, then the longest compound extension, then the generic file.
    - It gains `open`, so an open folder uses its `-open` drawing.
    - New `FileIcon.src(name, dir, dark, open)` gives the path.
    - An icon with a `_light` redraw uses it in light themes. The existing `$zeron.files.light/dark` stack picks which drawing shows.
  - Call sites: `file_tree.luau` passes `open` (follows `wants_open`; sticky rows are open), and `markdown.luau` uses `FileIcon.src`. The token comment is updated in `ds/tokens.luau` and its zeron-v2 copy (blessed: `.base.json`). The `THIRD_PARTY_NOTICES.md` zgx entry now names Material.
- Checks:
  - `zgx test ui "folder"`: 43 passed.
  - `zgx test ui "file"`: 102 passed.
  - `zgx test ui "mention"`: 19 passed.
  - `zgx lint ui`: 0 errors.
  - `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`: ok.
  - `git ls-files apps/zgx/ui/assets/icons/files | wc -l`: 1187 (no icon is gitignored).
  - No other users of the old paths in plugins-builtin, plugins-dev, plugins-sdk, docs, scripts or tests: `rg "icons/files|files/document|folders/folder"` found none. ui/demos/files_snapshot.luau is a demo list of repo paths and was left as is.
- Proof on Dev 85, with a sample project `~/icons-demo` in the Dev's own HOME:
  - `shots/lane-d/icons-tree-dark.png` and `shots/lane-d/icons-tree-light.png`: the file tree with open folders (assets, images, src, components).
  - `shots/lane-d/icons-mention-light.png`: the @ menu.
  - `shots/lane-d/icons-chip-light.png`: a sent message's file chip (app.tsx, the react icon).

## Item 7: Settings > Tools alignment (commits 95d034907, b61d5882c)

- Cause: each group was a stock `ds.Settings.Row`. Its trailing block (count, switch, chevron) changed width with the count text, so each group's words wrapped at a different width (347 / 426 / 353 px in the tree). The linked groups' "Same switch as..." note was a `detail` line with an `Open` ghost button (28 px tall) at its end, which landed under the row, off the column. The chevron sat at the far right after the switch, where gpui puts it at the left. The Turn all on/off row was wrapped in `search.anchor`'s full-width div, so it sat left while the headline and body were centred. The "Loading…" line was not inset to the page's text edge.
- Fix (apps/zgx/ui/screens/settings/tools.luau): gpui's `group_card` grid. The whole header is the toggle (`#tools-open-<group>`, role button, expanded), and it reads chevron 14 | tile 28 | words | count (min width 132, right-aligned) + switch. The count+switch block takes its own click, so it never opens the group. Tool rows and the "group is off" line start at the group's words column (ui.raw 82), with a hairline from there to 16 short of the card edge, the name in mono, and the switch on the same right edge as the group switch. The linked line is itself the link (`ds.Link` quiet, `#tools-link-computer` / `#tools-link-devices` to Settings > Computer use / Device hub). Dropped the `Open` button and its locale key (en, zh-Hans). The Turn all row now fits and centres, and "Loading…" is inset.
- Follow-up b61d5882c:
  - The count column is 168 wide, so a partial group ("8/9 TOOLS · 3 ACTIONS", 187 wide in the Dev against 180 for the others) no longer narrows its words. Test probe: Threads at 1/3 and Workspace both show 312-wide words.
  - The count+switch block is `role = "group"`. Its empty `on_click` had made it read as a button.
- Device hub link: clicking `#tools-link-devices` in Dev 85 sets `shell_route_path = "/settings/device_hub"`.
- Not ported: gpui's hero wire art (`settings/tools/art.rs`) and its footer status line. That is new content, not alignment.
- Check: `zgx test ui "Tools:"` -> 3 passed. `zgx lint ui` -> 0 errors (5 warnings elsewhere).
- Proof: `shots/lane-d/tools-before-light.png` (the loading state; the owner's 1054bc4d shows the misaligned page), `shots/lane-d/tools-after-light.png` (Threads open, tool rows under the words), `shots/lane-d/tools-after-dark.png` (all groups).

## Item 8 (Lead, from Reina's screenshot): the file badge on tool rows (commit b244d03ab)

- gpui: a Read/Write/Edit chip's name sits in a file badge. The badge is 22 high, radius 5, on `ink(0.06)`, with `pl 1`, `pr 6`, `gap 6`. It holds a 20 px well (radius 4, `file_icons::well_bg`) with the file's own icon at 14, then `file_badge_name` (the base name) (crates/ui/src/transcript.rs ~15078).
- zgx before: the row glyph plus the target in mono, with no file-type icon.
- Fix (`ds/activity.luau`, `file_badge`):
  - Read/edit/write rows that carry a `path` show the badge: the Material icon (`FileIcon`) on its well, then the base name, in danger ink when the tool failed.
  - Where the file opens, the badge is its own click target (`.tool-file-badge`). Skill rows keep their violet name.
  - The row glyph (read = document) stays.
- Tokens: `zeron.tool_badge.{bg, hover, well}`, set in the dark-aware block of `ds/tokens.luau` and mirrored to zeron-v2 (re-blessed). `bg` is `alpha(text.primary, 0.06)` and `hover` is 0.1. `well` is black at 16% in dark and white at 16% in light, as `well_bg` (frost's 0.32 is not ported).
- Test: transcript_kinds clicks the badge (`.tool-file-badge >> "parse.rs"` / `"hosts.conf"`).
- Checks:
  - `zgx test ui` with filters "kinds:" (30), "tool" (12), "work" (40), "edit" (47), "file" (101), "an edit opens" (3), "live tail" (1) and "a read opens" (1): all passed.
  - `zgx lint ui`: 0 errors.
  - `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`: ok.
- Proof (Dev 85): three mock turns with `ZERON_MOCK_READ_FILE` = assets/images/hero.png, src/main.rs and README.md.
  - `shots/lane-d/read-badges-light.png` and `shots/lane-d/read-badges-dark.png`: the three Read rows stacked, with the image, Rust and info icons on their wells.

## Branch

`lane-d` (worktree `.maestro/worktree/lane-d`, base 279cc5610), not merged, not pushed:

- 95d034907 item 7, Settings > Tools on one grid
- ecad26031 item 2, Material file and folder icons
- 04f8a6f5c item 1, live edit diff and fetch-on-open
- b61d5882c item 7 follow-up, count width and group role
- b244d03ab item 8, file badge on read/edit/write rows

- No zgx fork change.
- Dev 85 is quit, app and engine. Its data is left under `.maestro/worktree/lane-d/target/zgx-dev85/` and removed with the worktree.
- The Lead's merge gate needs `cargo build --bin zeron-zgx` in apps/zgx, because item 1 changes src/chat.rs and src/tool_details.rs.
- Rust tests I ran: `a_part_brings_its_summary`, `a_cut_command_output_names` and `zeron_v2_is_in_step`. I did not run the full suites.
