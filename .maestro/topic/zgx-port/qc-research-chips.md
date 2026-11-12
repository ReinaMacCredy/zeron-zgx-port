# How gpui draws reference chips (`/` command, `$` skill, task, file, thread, chat)

Port spec, written from a read-only pass over `crates/ui` and `crates/proto` at `52d87896d`.
Every claim cites the code. Pixel values are worked out from the constants for the default
interface font (Geist) at the default rem (16 px). Nothing here was observed in a running app.

## 0. The model in one paragraph

The stored text is Markdown with private-scheme links. The UI never keeps a second data
model: a pure projection (`TextProjection::project`, `crates/ui/src/composer.rs:1705-1859`)
turns each canonical link into a display string padded with U+00A0 (NBSP). Pills, wells and
icons are then painted *under* or *over* those NBSPs. Caret, selection, wrapping and
hit-testing run on the projected text, and a byte-range map (`mappings`) translates between
raw and display.

Link forms (all produced only by completion, drag/drop or paste resolution):

| Kind | Raw stored text | Parser |
|---|---|---|
| Command | `[/name](zeron-invoke:<hex>)` | `zeron_proto::invocation::invocation_links`, `crates/proto/src/invocation.rs:121` |
| Skill | `[$name](zeron-invoke:<hex>)` | same. `<hex>` is the hex of the JSON `Invocation` (`{"kind":"skill","name","path","command"?}`), `invocation.rs:90-96` |
| Task | `[title](zeron-task:<id>)` | `task_mention_links`, `crates/proto/src/task_mentions.rs:38` |
| Thread | `[title](zeron-thread:<chatId>)` | `thread_mention_links`, `composer.rs:1406` |
| Chat (sidebar drop) | `[title](zeron-chat:<chatId>)` | `chat_mention_links`, `crates/proto/src/chat_mentions.rs` |
| File / dir | `[basename](zeron-file:<path>)` | `file_mention_links`, `composer.rs:1388` -> `crates/proto/src/file_mentions.rs` |
| Image / attachment / annotation | `zeron-image:`, `zeron-attachment:`, `zeron-annotation:` | `composer.rs:1757-1790` |

A link is accepted only if it re-serializes to exactly the same bytes (`invocation.rs:177-183`).
Links inside image alt text, code spans, fenced code, HTML or after an escape never count
(`invocation.rs:128-140`, test `literal_markdown_examples_never_activate_skills_for_any_harness`).

## 1. In the composer input

### 1a. Two projections: `compact` (editable inputs) and sent (everything else)

`TextProjection::rich` calls `project(.., compact=true, ..)` (`composer.rs:1682-1688`). This is
used by every `ComposerInput` with mentions on (`refresh_projection`, `composer.rs:2923-2939`).
`sent_mention_display` calls `project(.., compact=false, ..)` (`composer.rs:2042-2078`). The two
differ only in the label and prefix:

| Kind | Label source | `compact=true` display (inputs) | `compact=false` display (transcript, queue, `plain_references`) |
|---|---|---|---|
| Skill | `skill_display_name(name)` if compact, else raw `name` (`composer.rs:1730-1734`) | `NBSP + SLOT + Label + TRAIL` (`composer.rs:1824`) | `NBSP + "$" + name + NBSP` (`composer.rs:1822`) |
| Command | raw `name` (`composer.rs:1733`) | `NBSP + "/" + name + NBSP` | same |
| Task | title, cut to 31 graphemes + `…` if over 32 (`task_chip_label`, `composer.rs:1935-1943`) | `NBSP + SLOT + title + NBSP` (`composer.rs:1820`) | same |
| Thread | title, as written (`composer.rs:1962-1964`) | `NBSP + SLOT + title + NBSP` | same |
| Chat, file, dir, image, annotation | basename / title / label | `NBSP + SLOT + label + TRAIL` (`composer.rs:1824`) | same |

Where (`crates/ui/src/composer/chip.rs:63-66`, `composer.rs:1173`):
- `NBSP` = `MENTION_SIDE_PAD` = 1 x U+00A0
- `SLOT` = `CHIP_ICON_SLOT` = 5 x U+00A0
- `TRAIL` = `CHIP_TRAILING_PAD` = 2 x U+00A0
- `CHIP_LINK_SLOT` = 4 x U+00A0 (linked-file attachment chips only, `composer.rs:1813`)

Label post-processing, in order (`composer.rs:1792-1817`):
1. `mention_display_labels` (`composer.rs:1948-2007`): if two references share prefix and
   visible name but point at different paths, a non-`@` reference (skill, command) becomes
   `"{name} · {shortest unique path suffix}"`. A file becomes its shortest unique path suffix.
   Threads, tasks and chats never disambiguate.
2. Compact only: `compact_chip_labels` (`composer.rs:1563-1604`). Over 32 graphemes becomes
   the first 18 + `…` + the last 12, doubling the limit until shortened labels are distinct.
   This also cuts long thread titles in the composer, which the sent bubble shows in full.
3. Every ASCII space in the label becomes NBSP (`composer.rs:1817`), so a label never wraps
   internally.

**Skill label humanizer** (`skill_display_name`, `crates/proto/src/command_catalog.rs:126-139`):
take the part after the last `:`, split on `-`, `_` or whitespace, drop empty parts,
uppercase each word's first char, lowercase the rest, join with one space.
`bug-hunt-swarm` -> `Bug Hunt Swarm`; `plugin:review_pr` -> `Review Pr`; `UI-kit` -> `Ui Kit`.

**Command label**: always `/` + the raw catalog name, never humanized (`composer.rs:1733`, `1822`).

### 1b. Which kinds get a pill

`ChipKind::in_accent_flow` (`chip.rs:92-97`) returns true for Thread, Task, Skill and Command.
`FileMentionLink::in_accent_flow` (`composer.rs:1295-1297`) carves Skill back out *in inputs
only*. So in an input:

| Kind | Pill painted? | Text run |
|---|---|---|
| Command | **No.** Accent text only (`composer.rs:6068`) | `theme.accent`, weight MEDIUM, interface family, across the whole span including pads (`composer.rs:5254-5258`) |
| Task, Thread | **No pill.** Mark icon painted in the 5-NBSP slot (`composer.rs:5986-6008`, `6260-6262`) | `theme.accent`, MEDIUM, whole span |
| Skill | **Yes.** Violet pill + wand icon (`chip.rs:268-298`) | label: `theme.branch_ink()`, MEDIUM, interface family (`composer.rs:5259-5264`); pads: Geist family, regular weight, default color (`composer.rs:5265-5268`) |
| File, Dir, Chat, Image, Annotation | **Yes.** Grey pill + square icon well | label: input text color, regular, interface family; pads: Geist family (`composer.rs:5265-5268`) |

The pad ranges are `[start .. start+NBSP+SLOT]` and `[end-TRAIL .. end]` (`chip_pad_ranges`,
`chip.rs:112-119`). The Geist pin exists because the NBSP counts are tuned to Geist's advance
(`chip.rs:67-71`). Accent-flow chips take the first branch at `composer.rs:5254`, so their pads
stay in the interface font at MEDIUM and the Geist pin does not apply to them.

Font metrics, from `crates/ui/assets/fonts/Geist.ttf` and `Geist-Medium.ttf` (byte-identical
to the `apps/zgx/fonts` copies, checked with `cmp`): unitsPerEm 1000, ascent 1005, descent
-295, cap height 710. NBSP (and space) advance: **250** in Geist Regular, **243** in Geist
Medium. So 1 NBSP = 0.25 em regular, 0.243 em medium.

`Command`'s `chip_icon` entry (`COMMAND` glyph, `chip.rs:243`) and the Thread and Task glyph
entries are never painted for chips, because every surface skips `paint_chip` for accent-flow
kinds. The Command glyph only appears as the slash-menu row icon (`slash.rs:709-713`).

### 1c. Geometry in the main composer

Main composer metrics: `INPUT_TEXT_SIZE` 14, `INPUT_LINE_HEIGHT` 22.75 (`composer.rs:174-175`),
applied via `ui_rems`, which is `px/16` rem (`typography.rs:118-120`). The values scale with the
interface text-size setting. Font family is `theme.font_sans`, default Geist
(`typography.rs:14-15`), at `composer.rs:6515-6522`.

**Pill rect** (`composer.rs:6056-6067`): for each visual row the span covers
(`bounds_for_display_range`, `composer.rs:4680-4731`; a chip split by a wrap gets one rect per
row, and only the first row gets the icon):
- x = the projected text x of the span start on that row (so it includes the leading NBSP);
  width = the advance of the projected span on that row. No horizontal padding is added.
- y = row top + **1.5** + `label_offset`; height = line height - **3** = **19.75 px**.
- `label_offset` (`chip_label_offset`, `chip.rs:133-194`) moves the pill so it centers the
  label's cap height. It is 0 for Geist (1005 - 295 = 710 = cap) and snaps to device pixels.
  It is clamped to +/-1.5 (the inset) in inputs.
- Corner radius **5** (`chip.rs:271`). No border.

Wrapping (`wrap_reference_chips`, `composer.rs:1608-1672`): breaks prefer whitespace or a chip
boundary and never fall inside a chip, unless a single chip is wider than the row.

**Skill pill** (`paint_chip` with `ChipIcon::Skill`, `chip.rs:268-298`):
- Fill `branch_ink().opacity(0.16)`.
- Icon `icons/magic-stick-3.svg` (`MAGIC_STICK_3`, `icons.rs:179`), tinted `branch_ink()`,
  with no well. Side = min(14, pill_h - 6) = **13.75** in the main composer. Origin x =
  pill.x + **4**, vertically centered in the pill.
- Leading pad = 6 NBSP in Geist Regular = 6 x 3.5 = **21 px** at 14 px, so the label starts
  21 px into the pill. Trailing pad = 2 NBSP = **7 px**.

**File / dir / chat / image / annotation pill** (`chip.rs:269-333`):
- Fill `theme.ink(0.09)`.
- Well: a square of side pill_h - 2 = **17.75**, at pill origin + (1, 1), radius **4**, fill
  `file_icons::well_bg(theme)` (`file_icons.rs:47-53`).
- Icon side min(14, well - 4) = **13.75**, centered in the well.
  - File / dir: the polychrome file-theme raster (`ChipIcon::FileTheme`, via
    `file_icons::asset_path(FileIconIdentity::file|directory(..), appearance)`, `chip.rs:248-252`).
  - Chat: `chat-round-line.svg`. Image: `gallery.svg`. Annotation: `cursor.svg`. All tinted
    `theme.text_muted` (`chip.rs:316-326`).
- Lead pad 21 px, trailing 7 px (same as the skill pill).

**Command (no pill)**: the display is `NBSP/nameNBSP` in accent MEDIUM, interface font. At
14 px Geist Medium one NBSP = **3.40 px** on each side. Nothing is painted under it.

**Task / thread (no pill, mark only)**: the display is `NBSP + 5 NBSP + title + NBSP`, all
accent MEDIUM, with the lead = 6 x 3.40 = **20.4 px**. The mark is painted by
`paint_thread_icon` (`composer.rs:1221-1238`) in the slot rect `thread_icon_slot` = bytes
[start+1 NBSP .. +5 NBSP] (`composer.rs:1214-1217`): size **14** (`THREAD_ICON_SIZE`,
`composer.rs:1201`), left-aligned at the slot's left (3.40 px after the span start),
vertically centered on the full line-height row rect.
- Task mark (`tasks::mention_mark`, `tasks.rs:2655-2669`; `column_tone`, `tasks.rs:2671-2681`;
  `chat_status_tone`, `shell.rs:190-219`):

  | Task state | Icon | Color |
  |---|---|---|
  | Unknown or deleted | `lucide-circle-dashed` | fallback `text_muted` |
  | ToDo | `lucide-circle-dashed` | `text_faint` |
  | Working | `lucide-circle-dashed` | `#2b7fff` |
  | NeedsYou | `lucide-message-circle-question` | `#a3b3ff` dark / `#4f39f6` light |
  | Done | `lucide-circle-check` | `#00bc7d` |

- Thread mark (`thread_chip_icon`, `composer.rs:1206-1210`): the chat's current harness brand
  mark via `pickers::harness_brand_icon` (with the brand's color, else `text_muted`). Falls back
  to `chat-round-line` in `text_muted` when the chat is not in this device's list.

### 1d. Colors (built-in Zeron theme; other palettes override)

| Token | Dark | Light | Source |
|---|---|---|---|
| `accent` (command, task, thread text) | accent primary; Zeron default `oklch(0.673 0.182 276.935)` | Zeron default `oklch(0.511 0.262 276.966)` | `theme.rs:92-97`, `1237`. Per accent preset (Orange, Amber, ...) and theme variant |
| `branch_ink()` (skill text + icon) | `#c4b4ff` | `#7f22fe` | `theme.rs:1161-1168`, hard-coded |
| Skill pill fill | `#c4b4ff` @ 0.16 | `#7f22fe` @ 0.16 | `chip.rs:273` |
| Generic pill fill `ink(0.09)` | white @ 0.09 | black @ 0.09 (`INK_FILL_SCALE` 1.0) | `theme.rs:1767-1773`, `369` |
| Icon well `well_bg` | black @ 0.16 (0.32 on frost) | white @ 0.16 (0.32 on frost) | `file_icons.rs:47-53` |
| Glyph icon tint `text_muted` | `#a3a3a3` | `neutral(0.439)` | `theme.rs:1232`, `1327` |

### 1e. Hover and click

- After 420 ms of hover (`MENTION_TOOLTIP_DELAY`, `composer.rs:1168`), every chip except a
  thread chip shows a 24 px tooltip (`composer.rs:1169`, `6029-6043`). The tooltip text is the
  target path: skill = its SKILL.md path, command = `/name` (`Invocation::detail`,
  `invocation.rs:84-89`), file = its full path plus `/` for a directory. It sits flush above the
  chip, or below if there is no room (`composer.rs:6075-6082`).
- Clicking a task chip opens the task (`composer.rs:3385-3390`, `4895-4896`, emitting
  `ComposerEvent::OpenTask`) with a pointing-hand cursor (`composer.rs:6191-6195`, `6232-6234`).
  Skill and command chips are not clickable in the input.

## 2. Editing behavior

The raw text always holds the full link; only the projection differs.

- **Atomic for the caret.** A collapsed caret that falls inside a link snaps to the nearer edge
  by midpoint (`normalize_range`, `composer.rs:1897-1911`). This applies in `move_to`,
  `extend_selection`, the IME `text_for_range` / `selected_text_range`, and
  `replace_text_in_range` (`composer.rs:3905`, `3926`, `5570-5586`, `5629`, `5688`).
- **Arrows.** Left and Right at a chip edge jump the whole chip (`previous_boundary` /
  `next_boundary`, `composer.rs:1922-1932`, `3942-3961`, `4047-4063`). Shift+arrow does the same
  (`4138-4144`). Opt+arrow word moves treat a chip as one word (`3963-3992`).
- **Selection.** Any range that touches a chip expands to cover the whole chip
  (`normalize_range`, `1912-1919`). Double-click on a chip selects exactly the chip
  (`selection_unit`, `composer.rs:4843-4862`). A click maps display to raw by the half-way rule
  (`display_to_raw`, `composer.rs:1875-1895`).
- **Backspace / Delete.** At a chip edge, one press removes the whole link
  (`composer.rs:4025-4045`). So does word delete (`4222-4240`).
- **Typing next to it.** The caret can only sit at the chip's edges, so new text goes outside
  the link. A completion inserts the link plus one trailing space, unless the next char is
  already whitespace, a newline, or closing punctuation `) ] } * _ ~ , . ; : ! ?`; the caret
  lands after it (`reference_suffix`, `composer.rs:1355-1362`; `replace_plain_token`,
  `composer.rs:3197-3223`). Typing directly against a chip (`x[$a](..)` or `[$a](..)x`) keeps it
  a chip, because the Markdown link still parses. Typing `!` right before it turns it into an
  image and the chip reverts to raw text (`invocation.rs:128-140`). A `\` before it does the
  same (test at `invocation.rs` "literal_markdown_examples").
- **Markdown faces.** Bold, italic, strike and code styling are never applied inside a chip
  (`composer.rs:5270-5295`). Hidden-syntax decorations skip chip ranges (`composer.rs:1829-1840`).
- **Copy / cut** (`clipboard_selection`, `composer.rs:4262-4285`; `copy`, `4287-4302`): the
  selection is first expanded to whole chips. The clipboard carries two things.
  - Plain-text flavor: each chip is replaced by its prompt text (`invocation_prompt` over
    `file_mention_prompt`). Command -> `/name`. Skill -> `[$name](<percent-encoded path>)`, or
    bare `name` for a native skill (`Invocation::prompt_text`, `invocation.rs:98-118`). File ->
    its file prompt form.
  - JSON metadata: `{"zeronComposerV1": <raw with links>, "text": <plain>, "zeronAttachmentScope": ..}`.
- **Paste** (`composer.rs:4324-4401`): if the metadata's `text` equals the clipboard text, the
  raw form is pasted, so chips come back as chips. Attachment chips do so only within the same
  draft scope. Otherwise the plain text is pasted and step 3 below may chip it.
- **Undo.** Chip insertions are their own undo step (`record_edit` in `replace_plain_token`).
- **Stored vs shown.** Stored: the raw link. Shown: the projected NBSP-padded label. The draft
  store and `ComposerInput::text()` return raw.
- **Sent to the engine.** The raw text with canonical links, unchanged
  (`composer.rs:10709`, `10972-10977`). Before sending, the composer refuses if the target
  device lacks `COMPOSER_REFERENCES_V1` and the text has invocation or file links
  (`references_require_update`, `composer.rs:7019-7023`; `check_reference_delivery`,
  `10539-10547`). It computes `invocation_prompt(&text)` only to detect `/compact` and the
  config panel locally (`10977-10990`). The engine stores the raw text in the user entry and
  converts per harness at delivery (`crates/engine/src/sessions.rs:2020-2034`, `1903`):
  - `harness_prompt` (`invocation.rs:209-255`) first rewrites chat, file, attachment and
    annotation mentions to plain text.
  - For **Codex** the invocation links stay in the text. The Codex adapter builds native skill
    input blocks plus `invocation_prompt` text (`crates/harness/src/codex/mod.rs:1490-1520`).
  - For other harnesses:
    - A skill with a provider command at the very start of the prompt becomes `/<command>`.
    - A native skill elsewhere in the prompt becomes `Use the skill /<command>`.
    - Any other skill becomes `Use the skill [$name](path)`.
    - A command becomes `/name`.
  - Task links pass through unchanged to every harness (test `crates/proto/src/task_mentions.rs:115`).

## 3. When typed (not picked) `/name` or `$name` becomes a chip

- **Typing alone never chips.** `invocation_token` (`composer.rs:6860-6896`) only opens the
  menu. The token starts after whitespace or `( [ { >`. Its name chars are alphanumeric or
  `- _ : .`. A `$` token cannot start with a digit or an uppercase letter. A following `/`
  rejects it.
- **Accept from the menu.** Enter, Tab or a click while the menu has a highlighted row accepts
  it (`enter_outcome`, `composer.rs:2185-2191`, `4456-4491`; `MentionAccept` ->
  `accept_slash`, `7541-7546`, `9848-9879`). The menu highlights row 0 as soon as it has
  results (`slash.rs:522`). So `/rev` + Enter accepts the first match; it does not send
  `/rev`. Typing a space ends the token and closes the menu, and the text stays plain.
- **What accept inserts** (`SlashMenu::insert`, `slash.rs:575-592`;
  `invocation_insertion`, `command_catalog.rs:204-210`):
  - Zeron-owned commands (`/compact`, `/sidechat`, `/btw`, computer use;
    `command_catalog.rs:115-123`) insert as plain `/name`, never a chip.
  - Workspace commands (Model, New, Resume, Settings, Diff, Files, Terminal, Rename, Stop) run
    immediately (`composer.rs:9856-9859`). The Claude `/config` command alone in the draft opens
    the panel (`9865-9874`).
  - If the device lacks `COMPOSER_REFERENCES_V1`, a command inserts as plain `/name`
    (`invocation_insertion`).
  - Otherwise a command or skill inserts the canonical link, which is a chip.
- **Typed Zeron-owned command look.** A typed leading `/compact`, `/sidechat`, `/btw` or
  computer-use command gets the accent MEDIUM styling in the input while staying plain,
  non-atomic text (`zeron_owned_command_range`, `composer.rs:6930-6934`, `5201-5207`, `5255`).
- **Paste auto-chip (main `Composer` only).** After a paste, `resolve_pasted_references`
  (`composer.rs:9609-9740`, wired at `7578-7580`) scans the pasted range for `@`, `$` and `/`
  tokens (`pasted_reference_tokens`, `6944-7000`, at most 32 attempts, text up to 256 KiB). It
  fetches `LIST_COMMANDS` and `LIST_SKILLS` and replaces a token only when exactly one catalog
  entry has the same prefix and exact name. A `$` token is skipped when `$` completion is off.
  Nothing happens if the draft changed in the meantime (`apply_pasted_references`,
  `4403-4435`).
  - Task inputs (`TaskCompletions`) do not subscribe to `PastedText`, so they never auto-chip a
    paste.
  - Single-line inputs never emit `PastedText` (`composer.rs:4393`).
- **The engine and transcript never chip typed text.** `sent_mention_display` only decodes
  canonical links, so a typed `/review` sent as plain text shows as plain text.

## 4. Every other surface

| Surface | Rendering | Code |
|---|---|---|
| **Sent user bubble** (transcript) | Chips via `sent_mention_display_with` (compact=false) | `transcript.rs:1786-1790` |
| - command, skill, task, thread in the bubble | Accent text MEDIUM, no pill: `NBSP/nameNBSP`, `NBSP$raw-nameNBSP` (skill **not** humanized and **not** violet here), task and thread with mark | `user_bubble_runs` `transcript.rs:13428-13486` (accent run `13445-13456`, branch `13463-13467`); marks `9119-9145` painted at `13552-13558` |
| - file, chat, image, annotation in the bubble | Grey pill like the composer, but rect from `range_rects(.., pad_x 0, inset_y 2)` (`markdown/render.rs:2227-2303`): pill height = line 22 - 4 = **18**, well 16, icon min(14, 12) = **12**. Bubble text 14 px, line 22 (`transcript.rs:207`, `11317-11318`). Label offset clamp +/-2 | `transcript.rs:13492-13560` |
| - click and hover | Task chip opens the task (overlay `open: zeron-task:<id>`, `transcript.rs:8647-8652`, handled `9249-9253`, aria "Open task" `13701`). Image and pasted-text chips open previews; upload progress replaces the well icon (`8629-8680`). No tooltips | as cited |
| - Markdown | A bubble with any chip skips the Markdown renderer and draws plain `StyledText` (`transcript.rs:1810-1817`) | |
| **Queued message rows** | `queue_row_text` -> `sent_mention_display` with newlines flattened to spaces (`queue.rs:248-259`), drawn by `chip_text` (`chip.rs:339-394`). `chip_text` drops accent-flow spans (`chip.rs:344-347`): command, skill, task and thread show as body text `theme.text @ 0.9`, regular weight, with no accent, no pill and no mark. A task or thread therefore shows a blank 5-NBSP gap before its title. File and chat chips get the grey pill. Text 12.5 px (`queue.rs:80`), line height 20 if the row has *any* span, accent-flow included, else 16 (`queue.rs:722`). Pill height 16, well 14, icon min(14, 10) = 10. Truncated to one line. Test: `/compact then $review-pr on queue.rs` (`queue.rs:2468-2490`) | `queue.rs:715-735` |
| **Steer** | No separate row kind in gpui. A message waiting to steer is a queue row (above). Once delivered, the engine writes it as an ordinary user entry, keeping the typed text (`sessions.rs:2013-2017` comment, `message_id: Some(user_id)` at `2036`), and it renders as a normal `RowKind::User` bubble | as cited |
| **Side chat (/btw tabs), split panes, ask pill, background composer, todo panel** | The same `Composer` (`side_chats.rs:327`, `split.rs:351` via `Composer::for_chat` `composer.rs:7905`, `ask_pill.rs:717`/`842`, `background.rs:2468`, `todo_panel.rs:1054`), so identical chips and editing. Their transcripts use the same bubble code | as cited |
| **Task inputs** (Tasks-page add, Inbox add, step title, task card title + notes, quick-capture bar, rail capture) | Editable `ComposerInput` with `.with_mentions` = the compact chips of section 1 (violet skill pill, accent command/task). Completion via `TaskCompletions` (`/`, `$`, `@`) | `tasks.rs:259-264`, `inbox.rs:72-78` (13.5/18), `tasks/center.rs:440-445`, `713-719` (13/`TITLE_LINE` 21), `tasks/card.rs:313-326`, `quick_capture.rs:211-215` (16/22), `shell/quick_capture.rs:477-481` |
| - pill height in those inputs | Line height - 3 with the input's own metrics: 22.75 -> 19.75; 18 -> 15; 21 -> 18; 22 -> 19. Skill icon = min(14, h - 6); well = h - 2 | `with_text_metrics` `composer.rs:2765-2768` |
| **Task rows on the Tasks page, mission strip, spine, triage, center header** | `plain_references` (plain string, no chips, no color) | `tasks.rs:1193`, `1356`, `2156`, `2189`, `2604`, `2648`; `mission_strip.rs:423`; `tasks/center.rs:1940`, `1954`; `center/spine.rs:927`, `1481`, `2098`, `2345`, `2363`; `shell/triage.rs:214`, `227` |
| **Task overview and notes (read mode)** | Generic Markdown renderer (`tasks/center.rs:1617-1630`). References render as ordinary links: label text (`$name`, `/name`, task title) in `theme.text` with an underline, not chips (`markdown/render.rs:1333-1343`, `1375`) | as cited |
| **Inbox rows** | `plain_references(&task.title)`, 13.5 px | `inbox.rs:611-623`; `supervisor/inbox.rs:1603` |
| **Supervisor / Needs-you names** | `plain_references` for step and task titles | `supervisor.rs:394`, `3484-3539` |
| **@ menu task rows** | `single_line(plain_references(title))` | `composer.rs:7147` |
| **Quick-capture split** | Title label via `plain_references` when there is no break | `quick_capture.rs:84` |
| **Sidebar and tab titles** | Raw `chat.display_title()` (`crates/proto/src/entities.rs:684-691`; `inbox.rs:343-345`). No `plain_references` caller in the shell. Titles come from the engine (`crates/engine/src/titles.rs:69-116`): the model title, else the first 7 words / 48 chars of `harness_prompt(prompt)`. Non-Codex: invocations become `/name` or `Use the skill [$name](path)`. Codex keeps raw `[$name](zeron-invoke:<hex>)`. Task links pass through raw for every harness, so a fallback title can hold a raw link (read from code, not observed) | as cited |
| **Toasts** | `Supervisor needs you: {row.title()}`, which is raw `clip(item.title, 120)` or a question header, not `plain_references` (`shell/supervisor_actions.rs:191-197`, `crates/proto/src/supervisor.rs:361-366`). The only chip-related toast is the length-limit refusal "No room for that reference here. Links count toward the length limit." (`composer.rs:2080-2101`) | as cited |

### `plain_references` exact output

`plain_references` (`composer.rs:2103-2116`) = the sent projection with each span trimmed of
NBSP at *both ends* (`trim_matches('\u{a0}')`, which strips every leading and trailing NBSP,
icon slot included). Results:
- Command -> `/review`; skill -> `$bug-hunt-swarm` (raw name, not humanized).
- Task -> the title cut to 32 graphemes with `…`; thread and chat -> the title; file -> the
  basename or disambiguated suffix.
- Duplicate skill names -> `name · suffix`.
- **Inner spaces stay U+00A0**: `Fix login bug` comes out as `Fix\u{a0}login\u{a0}bug`.
- Text without any scheme is returned unchanged (zero-allocation probe `has_mention_scheme`,
  `composer.rs:2026-2035`).

## 5. Shared helpers (one source for every surface)

- `TextProjection::project` (`composer.rs:1705`): the single place where links become padded
  labels. Wrapped as `TextProjection::rich` (inputs, compact) and `sent_mention_display[_with]`
  (sent, `composer.rs:2042-2078`). `plain_references` is built on `sent_mention_display`.
- `ChipKind` + `ChipKind::in_accent_flow` (`chip.rs:77-98`), and the input-only override
  `FileMentionLink::in_accent_flow` (`composer.rs:1295`).
- `chip_pad_ranges`, `chip_link_slot`, `CHIP_*` constants, `CHIP_PAD_FAMILY = "Geist"` (`chip.rs:59-124`).
- `chip_icon` (`chip.rs:234-254`), `paint_chip` (`chip.rs:261-334`),
  `chip_label_offset` / `text_chip_label_offset` / `label_center_offset` (`chip.rs:133-221`).
- `thread_chip_icon`, `thread_icon_slot`, `paint_thread_icon` (`composer.rs:1201-1238`),
  `tasks::mention_mark` (`tasks.rs:2655`).
- `chip_text` (`chip.rs:339`) for one-line rows (the queue); `user_bubble_runs` /
  `user_bubble_text` for the bubble (`transcript.rs:13428`, `13492`).
- Proto: `invocation_links`, `Invocation::link` / `prompt_text` / `detail`,
  `invocation_prompt`, `harness_prompt` (`crates/proto/src/invocation.rs`);
  `skill_display_name` (`command_catalog.rs:126`).
- Already reachable from zgx: `apps/zgx/src/skills.rs:25` imports `skill_display_name`.

## Port pitfalls (what a pixel-for-pixel port must not merge)

1. The skill is a violet pill with a humanized label **only in editable inputs**. Everywhere
   else it is `$raw-name`: accent text in the bubble, body text in the queue, plain in rows.
2. A command is never a pill, on any surface.
3. Task and thread show a status or brand **mark**, never a pill. The queue drops the mark but
   keeps its 5-NBSP gap.
4. Pill height is line height - 3 in inputs (inset 1.5) and line height - 4 in the bubble and
   queue (inset 2). The skill icon is min(14, h - 6) at x + 4; the well is h - 2 at (1, 1).
5. Pad NBSPs are measured in Geist Regular for pills, but in the interface font at MEDIUM for
   accent-flow chips.
6. `plain_references` output contains NBSPs.
