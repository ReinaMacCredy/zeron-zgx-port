## Text annotations and browser element annotations

### Text annotations: selection and pill

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Selection pill appears when a drag settles | crates/ui/src/annotations.rs:195 | PARTIAL | apps/zgx/ui/ds/transcript.luau:1362 `word(locale.t("ds.transcript.mention")` a two-word pill appears on release, but its words are Mention and Attach, not Add to chat and Ask in side chat | template? | A |
| Pill position: centered over the first selected line, below it when no room, clamped to the pane | crates/ui/src/annotations.rs:904 | PARTIAL | apps/zgx/ui/ds/transcript.luau:1227 `local function place(s: any): any` stands under the last line, ending with it; over the first only if no room; else at the view's foot | template? | A |
| Pill stays on its text while scrolling | crates/ui/src/annotations.rs:1004 | PARTIAL | apps/zgx/ui/ds/transcript.luau:1305 `if at and math.abs(offset:get() - at.offset) > 1 then` a scroll removes the pill instead of following | template? | A |
| Pill look: 30 px, radius 14, border, opaque frosted fill, 1 px divider, segment hover | crates/ui/src/annotations.rs:465 | PARTIAL | apps/zgx/ui/ds/transcript.luau:1365 `control.contain(glass.style(bar, "menu")` full-radius glass menu with two pill buttons; no divider and no gpui `surface_fill` tone | template? | A |
| Add to chat button: stages an annotation and opens the comment input | crates/ui/src/annotations.rs:228 | PARTIAL | apps/zgx/ui/screens/chat/session.luau:271 `on_attach = shared.attach_quote` Attach stages one chip at once; no comment input, no badge, no anchor | template? | A |
| Ask in side chat button | crates/ui/src/annotations.rs:242 | MISSING | Searched `Ask in side`, `side_chat`, `sidechat` in apps/zgx/ui/ds/transcript.luau and screens/chat/session.luau: no such entry. The bar has only two words | core? | B |
| Ask in side chat opens a side chat seeded with that text (parent resolved if already in a side chat; staged as a quote; card row has no Edit, transcript has no badge) | crates/ui/src/shell.rs:7157 | PARTIAL | apps/zgx/ui/screens/chat/lanes.luau:187 `function M.new_side_chat(session: string?)` opens an empty side chat (panel home S row); nothing seeds it with a passage. `chat_lanes_enabled` false gates only the card | core? | B |
| Selection clears when a pill action runs | crates/ui/src/annotations.rs:222 | HAVE | apps/zgx/ui/ds/transcript.luau:1270 `SelectionMenu.clear()` called by `take`, confirmed before the action runs | - | A |
| Pill leaves when the selection changes | crates/ui/src/annotations.rs:363 | HAVE | apps/zgx/ui/ds/transcript.luau:1314 `if read() == nil then` a watcher clears the spot when the selection goes | - | A |
| Blank selection gives no pill | crates/ui/src/annotations.rs:215 | HAVE | apps/zgx/ui/ds/selection_menu.luau:36 `string.find(s.text, "%S")` a whitespace-only read returns nil | - | A |
| No pill where the transcript has no chat to quote into | crates/ui/src/annotations.rs:198 | HAVE | apps/zgx/ui/ds/transcript.luau:1558 `on_release = if props.on_mention or props.on_attach` without either prop nothing is offered | - | A |

### Text annotations: comment input

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Input opens at once after Add to chat, focused, 296 px pill | crates/ui/src/annotations.rs:255 | MISSING | Searched `Add an optional comment`, `comment`, `annotation-check` in apps/zgx/ui/ds/transcript.luau and screens/chat: no input over a selection. `shared.note_cargo` has no caller | template? | A |
| Placeholder "Add an optional comment..." | crates/ui/src/annotations.rs:42 | MISSING | Searched `optional comment` in apps/zgx/ui/ds/locale_en.luau and apps/zgx/ui: no match | template? | A |
| Fade-in, 125 ms | crates/ui/src/motion.rs:576 | MISSING | Depends on the input above; no equivalent animation found | template? | A |
| Submit with Enter or the check button (trims, then focuses the composer) | crates/ui/src/annotations.rs:296 | MISSING | Searched as above. The composer focus half exists alone: apps/zgx/ui/screens/chat/shared.luau:141 `M.focus:add(1)` | template? | A |
| Comment is optional: empty still stages an annotation, sent as `(none)` | crates/ui/src/annotations.rs:300 | MISSING | zgx passages have no comment field: apps/zgx/ui/ds/quote.luau:15 `export type Quote = { text: string, who: string, from: string? }` | template? | A |
| Click outside commits the comment, composer not focused | crates/ui/src/annotations.rs:692 | MISSING | No input to commit | template? | A |
| Escape on a new annotation removes it | crates/ui/src/annotations.rs:311 | MISSING | No input to cancel | template? | A |
| Input opens above the first line, below it when no room | crates/ui/src/annotations.rs:908 | MISSING | No input. `place` in ds/transcript could host it | template? | A |
| Edit card: 3-part row with trash, Cancel, Save (17 px radius, multi-line) | crates/ui/src/annotations.rs:572 | MISSING | Searched `Delete annotation`, `annotation-save`: none. Only the file comment editor has edit and remove, a different job (apps/zgx/ui/screens/files/comments.luau:64 `function M.edit(id: string, body: string)`) | template? | A |
| Edit Cancel keeps the comment and pins its tip until a key or a click | crates/ui/src/annotations.rs:315 | MISSING | Depends on badge and tip, both absent | template? | A |
| Edit trash deletes the annotation | crates/ui/src/annotations.rs:326 | MISSING | Chip cross removes a passage from the strip only: apps/zgx/ui/ds/composer_cargo.luau:171 `local function cross(item: Item` | template? | A |
| Mic in the input when dictation is on | crates/ui/src/annotations.rs:523 | MISSING | No input, and Voice and dictation are not in zgx's selection flow | core? | D |
| Switching chat commits an open input | crates/ui/src/annotations.rs:181 | MISSING | No input | template? | A |
| Edit of an off-screen annotation scrolls its line into view | crates/ui/src/annotations.rs:1006 | MISSING | No edit, no anchor. Scroll by row exists only for find | core? | A |

### Text annotations: highlight and badge

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Highlight on annotated text. Code paints the wash only for the annotation whose input is open; closed annotations show no wash, only a badge (crates/ui/docs/conversation.md:97 says it stays highlighted) | crates/ui/src/annotations.rs:416 | MISSING | Searched `annotation`, `wash`, `mark` in ds/markdown: apps/zgx/ui/ds/markdown.luau:350 `MarkdownFind.occurrences` marks find matches only, by query, not a stored range | core? | A |
| Wash color and inset: deep accent 0.5 dark or 0.28 light, 17 of a 23 px line | crates/ui/src/annotations.rs:132 | MISSING | No annotation wash; depends on the row above. Inset at crates/ui/src/markdown/render.rs:1669 | core? | A |
| Anchor by text span and range, so the mark follows layout | crates/ui/src/markdown/render.rs:1833 | MISSING | apps/zgx/src/main.rs:662 `fn selected(ui: &Ui) -> Value` the host gives text and on-screen line rects, no node key or range to store | core? | A |
| Numbered badge: 30 px, three round corners and a tail, white border, deep accent, semibold number, over the line at the column's right edge | crates/ui/src/annotations.rs:703 | MISSING | Searched `badge`, `annotation-badge` in apps/zgx/ui/ds/transcript.luau: nothing draws on the transcript's text for a passage | core? | A |
| Number counts this chat's annotations in order, closes up after a removal | crates/ui/src/annotations.rs:394 | MISSING | Passage chips carry no number; `index` is only picks: apps/zgx/ui/screens/chat/shared.luau:152 `if item.kind == "annotation" and item.index then` | template? | A |
| Badges on one line step left by 32 px | crates/ui/src/annotations.rs:1029 | MISSING | No badge | core? | A |
| Badge hover tip shows the comment, 280 px wide past 36 characters; no tip with no comment | crates/ui/src/annotations.rs:749 | MISSING | No badge | core? | A |
| Badge stays on its text as the transcript scrolls; hidden while its row is not laid out | crates/ui/src/annotations.rs:1005 | MISSING | No badge | core? | A |

### Text annotations: composer chip and card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| One chip "1 annotation" or "N annotations", 130 x 32, chat-round-line icon | crates/ui/src/composer/annotation_chip.rs:35 | PARTIAL | apps/zgx/ui/ds/quote.luau:101 `return { id = id, kind = "annotation", name = q.who, meta = M.flat(q.text)` one 40 px chip per passage: speaker over excerpt; no grouped count | template? | A |
| Chip × removes all annotations, shown on hover | crates/ui/src/composer/annotation_chip.rs:67 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:171 `local function cross(item: Item` each chip has its own cross; no remove-all | template? | A |
| Hover opens a card (385 wide, max 420, scrolls); crossing chip to card keeps it open | crates/ui/src/composer/annotation_chip.rs:100 | MISSING | apps/zgx/ui/ds/composer_cargo.luau:530 `(A passage from the conversation has no card` the chip has no card by design | template? | A |
| Card row head: "1." then "Selected text from path:" or "Selected text:" | crates/ui/src/composer/annotation_chip.rs:146 | MISSING | No card for a passage | template? | A |
| Card row body: full quote, then "User comment:" and the comment when there is one | crates/ui/src/composer/annotation_chip.rs:219 | MISSING | No card, no comment field | template? | A |
| Card row pencil edits; shown only when the annotation has an anchor (not for a side chat seed) | crates/ui/src/composer/annotation_chip.rs:153 | MISSING | Searched `annotation-edit`, `edit` in apps/zgx/ui/ds/composer_cargo.luau: passages have no edit | template? | A |
| Card row trash removes one | crates/ui/src/composer/annotation_chip.rs:171 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:171 `local function cross(item: Item` the chip's cross does this job, without a card | template? | A |
| Editing an annotation from a file reopens that file; only the surface that drew it takes the edit | crates/ui/src/state.rs:1562 | MISSING | No edit, no source on a quote | core? | A |
| Composer chip row sits in the attachment strip beside comments and selections | crates/ui/src/composer.rs:8959 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:42 `export type Kind = "image"` passage, comment and pick chips share one strip (fragment cut before its first pipe) | - | A |

### Text annotations: delivery to the agent

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Wire: after the prompt, "Annotations (numbered; each quotes the text the user selected, then the user's comment on it):", then `N. Selected text:`, `> quote`, `User comment:`, `> comment` | crates/proto/src/quotes.rs:81 | MISSING | apps/zgx/ui/ds/quote.luau:109 `M.HEADER = "Selected from this conversation:"` zgx writes its own block, no number and no comment. Headers never match | template? | A |
| Wire: `from path` in the entry head names the source file | crates/proto/src/quotes.rs:82 | MISSING | apps/zgx/ui/ds/quote.luau:122 `- {M.where(q)}: {body}` gives who and when, never a file | template? | A |
| Wire: no comment reads `User comment: (none)` | crates/proto/src/quotes.rs:89 | MISSING | No comment field in the zgx block | template? | A |
| Wire: comment and quote stay `>`-quoted, so typed text cannot fake an entry | crates/proto/src/quotes.rs:91 | MISSING | apps/zgx/ui/ds/quote.luau:121 `string.gsub(string.gsub(q.text, "%s+$", ""), "\n", "\n  ")` indents only, and its parser reads `- ` lines | template? | A |
| Wire: plain selections, "Selected text from this conversation (quoted):" then `> text` | crates/proto/src/quotes.rs:121 | PARTIAL | apps/zgx/ui/ds/quote.luau:109 `M.HEADER = "Selected from this conversation:"` another header and a `- who, when: words` line, not quoted | template? | A |
| Text-less send: "Refer to the selected text below." | crates/proto/src/quotes.rs:65 | PARTIAL | apps/zgx/ui/ds/quote.luau:125 `return if string.find(text, "%S") then` sends the block alone, no lead sentence | template? | A |
| Order in the prompt: words, annotations, selections, terminal, then comments | crates/ui/src/composer.rs:11175 | PARTIAL | apps/zgx/ui/screens/chat/composer.luau:705 `Comments.with_comments(Annotation.with_annotations(Quote.with_quotes(words, quotes), picks), comments)` same shape with zgx's own blocks and tokens | template? | A |
| Sent message: "N annotations" pill with a card (`N. Selected text` or `N. path`, quote, comment) | crates/proto/src/badges.rs:241 | MISSING | apps/zgx/src/chat.rs:2043 `fn split_quotes(words: &str)` parses only zgx's header. Rendered at crates/ui/src/transcript.rs:1775 | core? | A |
| Sent message: "N selections" pill for plain quotes | crates/proto/src/badges.rs:151 | PARTIAL | apps/zgx/src/chat.rs:2038 `const QUOTES_HEADER: &str = "Selected from this conversation:";` one chip per passage, and only for zgx's own block | core? | A |
| Same chat across apps: neither app parses the other's block, so a gpui annotation reads as raw prompt text in zgx and a zgx passage as raw text in gpui | crates/proto/src/badges.rs:39 | MISSING | apps/zgx/Cargo.toml:97 `zeron-proto = { path = "../../crates/proto" }` is linked, but searched `zeron_proto::(quotes or badges)` in apps/zgx/src: no caller | core? | A |

### Text annotations: rendered Markdown in the right pane

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Selection in the rendered file shows the same pill | crates/ui/src/files/markdown_preview.rs:1429 | MISSING | apps/zgx/ui/ds/file_viewer.luau:1705 `return SelectionMenu { w_full = true, h_full = true, ui.scroll {` no `more`: only Look Up, Copy, Select All. No pill, Mention or Attach | core? | A |
| Annotation names the file path | crates/ui/src/files/markdown_preview.rs:300 | MISSING | No flow there. Line comments do carry a path, a different job: apps/zgx/ui/screens/files/comments.luau:45 `function M.add(c: { path: string, line: number, body: string, root: string? }): string?` lives on editor lines, not rendered text | core? | A |
| Badge and input drawn over the preview (column 24 px pads, preview width) | crates/ui/src/files/markdown_preview.rs:1471 | MISSING | Searched `annot`, `badge` in apps/zgx/ui/ds/file_viewer.luau and apps/zgx/ui/screens/files: none | core? | A |
| Annotation goes to the chat that owns the file surface | crates/ui/src/files/preview.rs:2692 | MISSING | Add path exists only for files: apps/zgx/ui/screens/chat/shared.luau:204 `function M.add_to_chat(paths: { string }, root: string?)` attaches a whole file, not text | core? | A |
| Edit from the chip reopens the file and scrolls to the row | crates/ui/src/files/markdown_preview.rs:327 | MISSING | No flow there | core? | A |
| Ask in side chat from the preview | crates/ui/src/annotations.rs:242 | MISSING | No pill there | core? | B |

### Text annotations: persistence and clearing

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Staged per chat, in memory, kept across chat switches; gone after restart | crates/ui/src/state.rs:1081 | HAVE | apps/zgx/ui/screens/chat/shared.luau:46 `local kept = ui.shared("chat.composer.drafts"` per-session draft holding cargo and quotes; not `ui.persist`, so also gone after restart | - | A |
| Send takes them off the composer | crates/ui/src/composer.rs:11162 | HAVE | apps/zgx/ui/screens/chat/shared.luau:112 `M.cargo:set({})` in `M.take`, read before send | - | A |
| Failed send returns chips, comments and anchors to the composer | crates/ui/src/composer.rs:11928 | PARTIAL | apps/zgx/src/chat.rs:1430 `Not delivered: the prompt stays, failed, to send again.` retry from the failed row; chips do not come back | core? | A |
| Discarding a chat's draft purges quotes and anchors | crates/ui/src/composer.rs:8837 | MISSING | Searched `discard`, `purge` in apps/zgx/ui/screens/chat/shared.luau: none. `kept` entry for a gone chat lingers until restart | template? | A |
| Chat switch drops the pending pill and tip | crates/ui/src/annotations.rs:180 | HAVE | apps/zgx/ui/ds/transcript.luau:1314 `if read() == nil then` the bar goes with the selection, which ends with the view | - | A |

### Older quote flow, and how it relates

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Single "Add to chat" pill staging a plain quote. Removed from gpui by merge dc72aff07 (`render_add_to_chat`, `add_selection_to_chat`); `Quote::new` remains for other callers | crates/ui/src/quotes.rs:1 | PARTIAL | apps/zgx/ui/screens/chat/shared.luau:131 `function M.attach_quote(q: Quote.Quote)` Attach is the closest match to this retired behaviour, so zgx ports the old flow, not the new one | template? | A |
| Mention: passage as one draft line `> who: excerpt`, expanded whole on send. zgx only: gpui never had it (searched `Mention` as a selection action in crates/ui/src/transcript.rs) | - | HAVE | apps/zgx/ui/screens/chat/shared.luau:120 `function M.mention(q: Quote.Quote)` wired at screens/chat/session.luau:264. No gpui counterpart; decide keep or drop | - | A |
| Attach: chip carried, sent as a block. zgx only under this name | - | HAVE | apps/zgx/ui/screens/chat/session.luau:271 `on_attach = shared.attach_quote` wired; duplicates collapse to one chip (shared.luau:135), gpui does not dedupe | - | A |
| Quote says who said it and when. zgx only | crates/proto/src/quotes.rs:13 | HAVE | apps/zgx/ui/ds/quote.luau:111 `function M.where(q: Quote): string` gpui's `Quote` has no speaker or time; this context is lost if zgx moves to the gpui format | - | A |
| Drag begun inside a word still quotes the whole word. zgx only | - | HAVE | apps/zgx/ui/ds/quote.luau:42 `function M.lead(selected: string, source: string): string` called from `quote_of` | - | A |
| Selection context menu with Look Up, Copy, Select All, Mention, Attach. zgx only (searched `Look Up`, `Select All` in crates/ui/src/transcript.rs and markdown: none) | - | HAVE | apps/zgx/ui/ds/transcript.luau:1282 `label = locale.s("ds.transcript.mention"),` entries added through `more` | - | A |
| Quoting inside a side chat pane: gpui runs the same annotation layer per Transcript | crates/ui/src/transcript.rs:5675 | PARTIAL | apps/zgx/ui/screens/chat/lane_tab.luau:644 `draft:set(Quote.add(draft:peek(), Quote.line(q)))` both actions write only the 72-character excerpt line, whole passage dropped | template? | B |
| Plain quote badge "N selections", hover card lists each | crates/ui/src/composer.rs:8963 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:530 `(A passage from the conversation has no card` per-passage chips, no count, no card | template? | A |
| Hover × on the plain badge removes all plain quotes | crates/ui/src/composer.rs:9005 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:171 `local function cross(item: Item` per chip only | template? | A |
| Terminal selection as a quote: "Selected text from this chat's terminal (quoted):", live while selected | crates/ui/src/state.rs:1522 | MISSING | Searched `terminal selection`, `set_terminal_quote`, `attach_terminal` in apps/zgx/ui/screens and apps/zgx/ui/ds: none | core? | C |

### Browser annotate: entry and shortcut (all platforms)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Entry button on macOS: pencil, "Annotate elements, regions, and drawings" | crates/ui/src/browser/view.rs:714 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:1059 `icon = "cursor",` a cursor toggle starts the picker, not the pencil; label says element picking, not regions and drawings | template? | C |
| Entry button on Linux and Windows: cursor square, "Annotate an element" or "Stop annotating" | crates/ui/src/browser/view.rs:676 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1056 `ds.ToggleButton {` same job in the bar; zgx's model is this path on every platform | - | C |
| Button dimmed when no loaded page, or on a page error | crates/ui/src/browser/view.rs:715 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1067 `return not can_leave() or web.error ~= nil` confirmed on the toggle | - | C |
| Active state: accent tint, tooltip "Cancel annotation (Esc)" | crates/ui/src/browser/view.rs:709 | PARTIAL | apps/zgx/ui/screens/panel/browser.luau:1064 `tooltip = ui.t("panel.browser.annotate_tooltip"` toggle lights when on; tooltip stays the same text, shows the key | template? | C |
| Cmd+Shift+I. zgx only: gpui has no binding (searched `shift-i`, `cmd-shift`, `KeyBinding::new`, `-i"` in crates/ui/src: only `mod-i` ToggleTray and page key `cmd-shift-r`), despite the zgx comment saying the shipping app has it | - | HAVE | apps/zgx/ui/screens/panel/browser.luau:154 `command("panel.annotate", ui.t("panel.browser.command.annotate"):get(), "View", "cmd+shift+i", function(s)` also listed at apps/zgx/ui/screens/shell/keys.luau:45 | - | C |
| Crosshair cursor over the page | crates/ui/src/browser/annotate/overlay.ts:402 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:261 `cursor.textContent = '*{cursor:crosshair!important}';` confirmed, removed on stop | - | C |
| Overlay colors and font from the app theme | crates/ui/src/browser/annotate/mod.rs:368 | HAVE | apps/zgx/ui/screens/panel/browser.luau:349 `local function annotate_theme(): { [string]: any }` passed to `start`; plain CSS vars, not gpui's T3 Tailwind sheet | - | C |
| Annotation ends on another tab, hide or close | crates/ui/src/browser/mod.rs:382 | HAVE | apps/zgx/ui/screens/panel/browser.luau:622 `if s.active ~= id and annotating:peek()[id] then` plus cleanup at :614 | - | C |
| Annotation ends on navigation or reload | crates/ui/src/browser/mod.rs:899 | HAVE | apps/zgx/ui/screens/panel/browser.luau:1539 `if type(e) == "table" and e.kind == "committed" and annotating:peek()[id] then` confirmed | - | C |
| Escape cancels, from the page or the browser chrome | crates/ui/src/browser/view.rs:105 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:458 `const onKey = (e) => { if (e.isTrusted && e.key === 'Escape')` page side, with keyboard given to the page at browser.luau:573 | - | C |
| Keyboard moves to the composer when done | crates/ui/src/shell.rs:6104 | HAVE | apps/zgx/ui/screens/panel/browser.luau:671 `shared.focus:add(1)` only when the session picked something | - | C |
| Only real input picks; page scripts cannot | crates/ui/src/browser/annotate/overlay.ts:1035 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:413 `if (!e.isTrusted` guards each handler; nonce also checked at browser.luau:1527 | - | C |

### Browser annotate: macOS tools (T3 port, overlay.ts)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Floating toolbar on the page: Select, Region, Draw, Erase | crates/ui/src/browser/annotate/overlay.ts:800 | MISSING | Read whole annotate_script.luau: no toolbar; one mode with click and drag | template? | C |
| Tool keys V, R, D, E | crates/ui/src/browser/annotate/overlay.ts:1198 | MISSING | apps/zgx/ui/screens/panel/annotate_script.luau:458 `const onKey = (e) =>` handles Escape only | template? | C |
| Select: hover outline, click toggles an element, Shift adds; mode stays until Attach | crates/ui/src/browser/annotate/overlay.ts:542 | PARTIAL | apps/zgx/ui/screens/panel/annotate_script.luau:408 `if (!more) stop('done');` a click without Shift picks and ends the mode; a second click does not unpick | template? | C |
| Selected label: tag, id, classes above the outline | crates/ui/src/browser/annotate/overlay.ts:260 | PARTIAL | apps/zgx/ui/screens/panel/annotate_script.luau:265 `const label = (el, r) => {` same words on hover, plus size; picked marks keep only a number | template? | C |
| Region tool: drag selects up to 20 leaf elements, or a region if none | crates/ui/src/browser/annotate/overlay.ts:995 | PARTIAL | apps/zgx/ui/screens/panel/annotate_script.luau:389 `const holder = (r) => {` drag makes one region pick; smallest containing element stands for it; never multi-selects | template? | C |
| Draw tool: freehand strokes | crates/ui/src/browser/annotate/overlay.ts:1082 | MISSING | Searched `stroke`, `svg`, `Draw` in annotate_script.luau: only an svg skip in markup render | template? | C |
| Erase tool: click removes a target | crates/ui/src/browser/annotate/overlay.ts:958 | MISSING | Searched `erase` in annotate_script.luau: none. Chip cross removes a pick instead | template? | C |
| Attach card by the selection, placed on the first free side | crates/ui/src/browser/annotate/overlay.ts:853 | MISSING | Picks land at once, no card on the page | template? | C |
| Comment bubble: none on purpose. Card says "Attach, then describe the change in the chat"; the comment is typed in the composer | crates/ui/src/browser/annotate/overlay.ts:445 | PARTIAL | apps/zgx/ui/screens/panel/annotate_script.luau:403 `word('hint', 'Point at an element, or drag a region')` a hint with other words; composer takes the keyboard after, same principle | template? | C |
| Attach button or Enter ends the session, "Capturing…" state | crates/ui/src/browser/annotate/overlay.ts:1208 | MISSING | apps/zgx/ui/screens/panel/annotate_script.luau:405 `const deliver = (pick, more) => {` each pick posts immediately, no attach step | template? | C |
| Expand button opens the style panel; drag handle moves the card | crates/ui/src/browser/annotate/overlay.ts:891 | MISSING | Searched `style panel`, `adjust`, `drag handle`: none | template? | C |
| Style panel, text: Font, Font size, Font weight, Line height | crates/ui/src/browser/annotate/overlay.ts:591 | MISSING | Searched in annotate_script.luau: styles are read for capture only, never set | template? | C |
| Style panel, color: Text color, Background, Opacity | crates/ui/src/browser/annotate/overlay.ts:658 | MISSING | As above | template? | C |
| Style panel, border: Radius, Border color, Border width | crates/ui/src/browser/annotate/overlay.ts:677 | MISSING | As above | template? | C |
| Style panel, sizing: Width, Height, aspect lock, Padding, Margin, Gap | crates/ui/src/browser/annotate/overlay.ts:700 | MISSING | As above | template? | C |
| Style changes apply live and are undone on the page when the session ends | crates/ui/src/browser/annotate/overlay.ts:1147 | MISSING | As above | template? | C |
| Style changes appear in the draft as "Requested visual changes:" (only plain CSS values) | crates/ui/src/browser/annotate/mod.rs:217 | MISSING | Searched `Requested visual` in apps/zgx: none | core? | C |
| Agent loses the tab while annotating, gets it back after; "Resume agent" when paused | crates/ui/src/browser/annotate/mod.rs:451 | MISSING | Searched `take_over`, `paused`, `Resume agent`, `agent control` in browser.luau and locale_en.luau: none | core? | C |

### Browser annotate: what is captured and delivered

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| macOS delivery: cropped screenshot as an Appshot chip titled by the page, favicon as its icon | crates/ui/src/browser/annotate/mod.rs:546 | MISSING | Searched `takeSnapshot`, `snapshot`, `screenshot`, `capture` in browser.luau and apps/zgx/src: no page capture. Appshot chip exists for other sources: apps/zgx/ui/ds/composer_cargo.luau:464 `elseif item.kind == "appshot" then` | engine? | C |
| Screenshot failure: "Couldn't capture the annotated area." | crates/ui/src/composer.rs:8185 | MISSING | No capture to fail | core? | C |
| macOS page context, untrusted: Page, URL, Targets, `<element_context>` with html, selector, source, styles, requested changes | crates/ui/src/browser/annotate/mod.rs:233 | PARTIAL | apps/zgx/ui/ds/annotation.luau:203 `function M.token(a: { [string]: any }): string` agent still gets page, selector, html, styles via the engine block; no source and no `before requested changes` | core? | C |
| React component name and source file:line via grab.ts (react-grab) | crates/ui/src/browser/annotate/grab.ts:37 | MISSING | Read whole annotate_script.luau; searched `react`, `grab`, `source`: none | core? | C |
| React devtools hook loaded before the page via init script (hook.ts) | crates/ui/src/browser/macos.rs:498 | MISSING | Searched `init_script`, `initialization_script`, `user_script`, `inject` in browser.luau, browser_api.luau, apps/zgx/src: none; runs only after load through `web:run` | engine? | C |
| Linux and Windows delivery: `[Annotation N](zeron-annotation:hex JSON)` token | crates/proto/src/annotation.rs:94 | HAVE | apps/zgx/ui/ds/annotation.luau:208 `[{M.label(b.index)}]({M.SCHEME}{hex})` same bytes, hand-written JSON at :158 in struct field order | - | C |
| Token limits match: html 2400, text 240, short 240, url 2048, path 8, styles 24 | crates/proto/src/annotation.rs:18 | HAVE | apps/zgx/ui/ds/annotation.luau:46 `local MAX_HTML, MAX_TEXT, MAX_SHORT, MAX_URL, MAX_PATH, MAX_STYLES = 2400, 240, 240, 2048, 8, 24` compared value by value | - | C |
| Agent receives `[Annotation N]` in place plus `<browser_annotations>`, one `<annotation>` per element, labeled untrusted | crates/proto/src/annotation.rs:250 | HAVE | apps/zgx/ui/screens/chat/composer.luau:705 `Annotation.with_annotations(` token rides the prompt; engine expands it at crates/proto/src/invocation.rs:211 for every sender. Text from the token, unchecked live | - | C |
| Captured fields: url, title, element, selector, path, role, name, text, html, rect, viewport, styles | crates/ui/src/browser/annotate.js:145 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:168 `url: scrubUrl(location.href), title: document.title, element: describe(el), selector: selector(el),` same fields, read in full | - | C |
| Secrets scrubbed from URLs and attributes before leaving the page; macOS overlay sends a raw 500-character outerHTML instead | crates/ui/src/browser/annotate.js:13 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:28 `const SECRET = /pass` and `scrubUrl`, ported from annotate.js (fragment shortened at the pipe) | - | C |
| Region pick described in words: `region W × H in element` | - | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:439 `region ${Math.round(r.width)}` zgx only in this form; gpui macOS sends regions as a screenshot and a count | - | C |

### Browser annotate: marks and chips (Linux and Windows model, what zgx ports)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Hint pill at page foot, moves to top if it would cover the target | crates/ui/src/browser/annotate.js:229 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:241 `.hint{position:fixed;left:50%;bottom:16px;` words differ: localized `Point at an element, or drag a region` | - | C |
| Hint count "N selected" | crates/ui/src/browser/annotate.js:363 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:403 `word('selected', '{n} selected')` confirmed | - | C |
| Hover ring and flag: tag, classes, W × H | crates/ui/src/browser/annotate.js:251 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:272 `${Math.round(r.width)} × ${Math.round(r.height)}` confirmed, same geometry constants | - | C |
| Numbered marks stay on picked elements, as a corner tab or a small flag | crates/ui/src/browser/annotate.js:283 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:314 `const paintMarks = () => {` drawn with flag only; adds dashed region marks. macOS gpui shows outlines only inside the session | - | C |
| New mark settle flash, 320 ms | crates/ui/src/browser/annotate.js:319 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:350 `.mark.new{animation:settle 320ms ease-out}` confirmed | - | C |
| Mark number set to match its chip | crates/ui/src/shell.rs:6123 | HAVE | apps/zgx/ui/screens/panel/browser.luau:643 `window.__zeronAnnotator.label({marker}, {shared.next_annotation()})` before the chip lands | - | C |
| Mark leaves when its chip does | crates/ui/src/composer.rs:8504 | HAVE | apps/zgx/ui/screens/panel/browser.luau:699 `window.__zeronAnnotator.sync([{now}])` zgx also renumbers the rest; gpui keeps the old numbers | - | C |
| Hovering the chip firms its mark | crates/ui/src/shell.rs:4156 | HAVE | apps/zgx/ui/screens/panel/browser.luau:730 `window.__zeronAnnotator.focus({n or 0})` zgx also scrolls an off-screen mark into view | - | C |
| Marks come back after reload or return. zgx only | - | HAVE | apps/zgx/ui/screens/panel/browser.luau:767 `local function restore_marks()` by selector, same page only | - | C |
| Session cap: 24 picks | crates/ui/src/browser/mod.rs:130 | HAVE | apps/zgx/ui/screens/panel/browser.luau:92 `local MOST_PICKS = 24` confirmed with `on_state("done")` at the cap | - | C |
| Click without Shift ends the session | crates/ui/src/browser/annotate.js:362 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:408 `if (!more) stop('done');` confirmed | - | C |
| Region drag. Not in annotate.js; macOS has its own tool | crates/ui/src/browser/annotate/overlay.ts:1107 | HAVE | apps/zgx/ui/screens/panel/annotate_script.luau:433 `if (drag) {` over 8 px each way, Shift keeps the mode | - | C |
| Chip inline in the draft at the caret, referable mid-sentence, one undo step | crates/ui/src/composer.rs:3143 | PARTIAL | apps/zgx/ui/ds/annotation.luau:261 `function M.with_annotations(text: string, items: { { [string]: any } }): string` strip chip; tokens always follow the words; not in text undo | core? | C |
| Chip number and icon | crates/ui/src/composer.rs:1786 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:461 `glyph = Icon { name = "cursor", size = glyph_size - 2 }` number at :586 in accent, page address over the element's words | - | C |
| Chip hover card: tag, id and classes, W × H, first 4 lines of markup | crates/ui/src/composer.rs:5776 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:326 `local function pick_card(a: any): Node?` used as the chip tooltip at :565, `CARD_LINES = 4` | - | C |
| Remove a pick: delete its chip | crates/ui/src/composer.rs:8504 | HAVE | apps/zgx/ui/screens/chat/composer.luau:984 `on_remove_cargo = shared.remove_cargo,` chip cross, renumbered by `shared.renumber` | - | C |
| Per-pick note. zgx only: drawn and sent, never set | - | PARTIAL | apps/zgx/ui/screens/chat/shared.luau:170 `function M.note_cargo(id: string, note: string)` no caller in ui/screens, ui/ds or plugins-builtin; read at composer_cargo.luau:512, sent at annotation.luau:269 | template? | C |
| Sent message shows the pick: inline chip in the bubble | crates/ui/src/composer.rs:2060 | PARTIAL | apps/zgx/src/chat.rs:2260 `fn annotation_chip(pick: &Pick) -> Value {` a trailing file-style chip under the message, not inline | core? | C |

### Coverage notes

- gpui has two browser annotators selected by `#[cfg(target_os = "macos")]` at crates/ui/src/browser/view.rs:671 and :705. macOS uses overlay.ts plus annotate/mod.rs (Appshot delivery); Linux and Windows use browser/annotate.js plus browser/mod.rs (token delivery). zgx (`annotate_script.luau`) ports annotate.js on every platform, so on macOS, Reina's platform, zgx behaves like gpui's other path.
- Files with no user-visible surface of their own: crates/ui/src/browser/annotate/bun.lock (lockfile), package.json (build deps), tsconfig.json (build config), styles.generated.ts (Tailwind sheet for overlay.ts), annotate.generated.js, grab.generated.js and hook.generated.js (build output of overlay.ts, grab.ts, hook.ts), well-formed.ts (JSON helper for lone surrogates), hook.ts (one import; covered by the devtools hook row with crates/ui/src/browser/macos.rs:498). crates/ui/src/quotes.rs is a re-export plus one test; its row is the retired pill. `run_annotate_demo` (crates/ui/src/browser/annotate/mod.rs:576, `ZERON_ANNOTATE_DEMO`) is a debug harness.
- Internals behind rows rather than rows: `AnnotationEvent` reveal plumbing in crates/ui/src/transcript.rs:6483, strip measuring in crates/ui/src/composer.rs:8918, poll loop in crates/ui/src/browser/mod.rs:676 (zgx replaces it with `window.zgx.postMessage`, annotate_script.luau:44).
- Inventory `.maestro/topic/integrate-v02136/zgx-inventory.md` lines mapped: 40 to chip rows, 57 and 254 to the older flow rows (its "HAVE, different look" for quotes is now PARTIAL), 70 and 191 to browser rows (its HAVE holds only for the non-macOS model), 151 to the Cmd+Shift+I row, 190 to all text annotation rows (now merged to main).
- apps/zgx/ui/screens/files/comments.luau is line review comments (gpui comments.rs), staged as cargo kind "comment", on editor lines, not selected text. It is not annotations; the Markdown rows name the difference. apps/zgx/ui/ds/selection_menu.luau is the shared context menu; its only quoting caller is ds/transcript.
- Could not fully check, because the brief forbids running the app: the failed-send path in zgx (read at chat.rs:1430 only), whether Escape reaches the picker when zgx's address bar has focus, and engine token expansion beyond reading crates/proto/src/invocation.rs:211.
- Docs vs code: crates/ui/docs/conversation.md:97 says annotated text "stays highlighted"; crates/ui/src/annotations.rs:416 lights the wash only while the input is open. The checklist follows the code.
- Other regions: browser "Resume agent" chip at crates/ui/src/browser/view.rs:731 and the rest of view.rs (address bar, back, forward, external open) belong to right-side. Files tree "Add to chat" at crates/ui/src/files/context_menu.rs:211 belongs to right-side (zgx `shared.add_to_chat`). Supervisor Discuss staging a plain quote at crates/ui/src/shell/supervisor_actions.rs:153 belongs to tasks-supervisor. Terminal selection source at crates/ui/src/terminal/panel.rs:1693 belongs to right-side. Message rail annotation display at crates/ui/src/rail.rs:65 and engine title display at crates/engine/src/workspace_host.rs:955 belong to transcript. Mention chips in sent bubbles at crates/ui/src/transcript.rs:13495 belong to transcript. Side chat composer tab at crates/ui/src/composer.rs:10143 belongs to composer-pills.
