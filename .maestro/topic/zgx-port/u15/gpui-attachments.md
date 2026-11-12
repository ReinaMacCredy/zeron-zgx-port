# gpui attachments: what a person sees

Read at 97f5474f5. Paths are relative to `crates/`; `composer` = `ui/src/composer.rs`, `att` = `ui/src/attachments.rs`, `proto` = `proto/src/attachment_mentions.rs`.

## Where the brief's premise differs from the code

- No line threshold; 5,000 chars only (`proto:94,98`).
- The overlay has no line-number gutter. Only a subtitle "N lines" (`ui/src/pasted_text.rs:201-205`).
- The overlay's Close is icon-only; "Close" is the aria label (`pasted_text.rs:244-260`).
- There is no Retry on a failed upload, and no failed chip. It is the dismissable "Error" notice (`composer:13583-13605`); `composer` has no "Retry" string. Retry means press send again on the restored draft.
- The "file chip" at `composer:9156` is a 56 px square tile, with no height-based chip and no size meta (`composer:367,9153-9191`).
- The composer strip wraps; it does not scroll. Only the Appshot strip scrolls (`composer:9124-9141`, `9237`).
- Appshot tiles have no hover image preview: border lift, tooltip, remove disc opacity. Click opens the lightbox (`composer:9271-9272,9287,9314,9418`).
- Pasting an image inserts no inline token. It gets a tile and a number; a chip appears only via `@` (`composer:8656-8662`, `ui/src/composer/mentions.rs:362-366`).
- `att:373` "too large" does not fire for composer stages: `stage_file` links files over 24 MiB first (`att:340-345`).
- The upload ring never appears in the composer. It sits on the sent bubble's thumbnail (`ui/src/transcript.rs:10683`).

## 1. Long paste becomes a chip

- Threshold: `pasted.chars().count() >= 5_000`, Unicode scalars (`proto:94,98`). 4,999 stays inline (`ui/src/composer/attachment_chip_tests.rs:806-812`).
- Stays inline regardless of length when any of these hold:
  - pasted text contains a canonical attachment chip (`proto:99`)
  - draft leads with a valid skill command, e.g. `/review ` (`proto:100-101`, `attachment_chip_tests.rs:815-821`)
  - clipboard metadata has `zeronComposerV1`, i.e. copied from a composer (`composer:4360,4383`, `attachment_chip_tests.rs:834-856`)
  - `single_line`, mentions disabled, or `long_paste_as_file` false (`composer:4380-4383,2908`)
- Flow: `paste` emits `PastedLongText` (`composer:4386`), handled at `composer:7577`, then `stage_pasted_text` (`composer:8445`), `att:467`, `adopt_staged_attachments` (`composer:8641`). Then focus returns to the draft and the draft is saved (`composer:8453-8454`).
- File name: `Pasted text {N}.txt`, N = next per-draft number, never reused (`proto:76-78`, `composer:8616-8634,8664-8666`).
- The draft holds `[Pasted text 1.txt](zeron-attachment:1) ` with a trailing space (`attachment_chip_tests.rs:780,792`; link format `proto:55-58`).
- Chip label: first non-blank line, control chars to spaces, trimmed; at most 20 graphemes, else cut + `…`, from the first 4 KiB only (`pasted_text.rs:71-85`). Example "# Spec: Uploader ser…"; "Pasted text" does not show (`attachment_chip_tests.rs:799-800`). If no visible line: falls back to the link label (`composer:1810-1816`).
- Spaces in the label become NBSP so the chip wraps atomically (`composer:1817`).
- A pasted chip in the draft gets no tile (`composer:8038-8053`).
- Send: bytes upload as a file like any attachment (`composer:11425-11446`, `11463-11478`). The provider prompt reduces the chip to its plain label (`proto/src/invocation.rs:212,259`, `proto:263-265`) and a trailer lists refs:
  `{body}\n\nAttached images (local files — open them to view):\n- {path}` (`att:91-105`, `engine/src/doc_host.rs:478,547`). The header says "images" for all file types.
- Text > 24 MiB (bytes): notice "The pasted text is too large (24 MB max)." and nothing staged (`att:468-470`, `composer:8456-8459`).

### 1 MB paste

- No code branch specific to 1 MB; it follows the path above. Never laid out in the editor; the chip reads 4 KiB (`pasted_text.rs:74`).
- Upload: 680,000 base64 chars per chunk (`att:39`), so 2-3 chunks, 3 in flight (`att:540`). Timeouts: first window 90 s, then 30 s, commit 150 s (`att:514-516`). 2 retries per chunk, backoff `50ms*attempt*(seq+1)` (`att:626-637`). Whole-file deadline `min(120+15*chunks, 900)` s (`att:547-549`).
- Viewer: decoded into blocks of up to 50 lines or 8 KiB; over-long lines cut (`pasted_text.rs:14-15,26-66`), one virtualized list row per block (`pasted_text.rs:215-235`).
- Decoded text cache: LRU 32 MiB keyed by (device, path) (`pasted_text.rs:16,94-116`).
- Clicking the chip inserts the entire text into the draft with no cap (`composer:8072-8075`).

### Surviving send and queue

- Sent while idle, new engines: ref is `pending://{uploadId}/{name}` (`composer:11243`). Text seeded under path and under alias `upload-alias://{id8}` (`composer:11261-11278`, `att:1283-1288`, `pasted_text.rs:123-126,164-166`). The host's rewritten `{uploads}/{id8}-{name}` resolves through the alias (`pasted_text.rs:128-150`).
- Sent while busy (`queue`): not the pending flow (`composer:11213`). Bytes upload to host first (`composer:11463-11478`), seeded (`composer:11492-11497`), then `QUEUE_MESSAGE {chatId,text,attachments,holdForTurnEnd:true,steerNow}` with text free of the trailer (`composer:11722-11741`). Host rebuilds trailer on promotion (`engine/src/doc_host.rs:540-555`).
- Queued row: chip spans painted in one line (`ui/src/queue.rs:248-259`), plus a 40x28 thumb cell with a 16 px file icon, tooltip delay 350 ms (`queue.rs:1068-1069,1085-1099`). Overflow label "N more: a · b" (`queue.rs:279-282`).
- Editing a queued row: files read back with `ReadAttachmentChunk` (`att:775-787`), renumbered from the chips that name them (`att:62-70`), re-uploaded on commit (`queue.rs:1880-1890`). Empty text + attachments shows empty draft (`queue.rs:1666-1668`).
- Drafts persist across launches: file on disk with `isFile` and `mention` (`ui/src/draft_store.rs:100-108,402-430`).
- Transcript after send: pill "Pasted text 2 · 312 lines", or "Pasted text 2" when lines are not cached (`proto:113-118`, `transcript.rs:8495-8505`).

## 2. Pasted chip tooltip and overlay

- Tooltip on draft chip: "Click to show in text field" (`composer:3402`), after 420 ms (see 10).
- Click (down and up on the same chip, movement <= 4 px; `composer:4891-4899`): the chip's text replaces every chip of that index, first gets the text, others removed (`composer:3061-3090`, `8071-8076`). Undo restores the chip; attachment goes to an undo stash meanwhile (`attachment_chip_tests.rs:882-894`, `composer:8708-8738`).
- Overlay opens only from the transcript: the pill or a sent chip (`transcript.rs:8515-8517,9256`), never from the draft chip.
- Pill: h 28, max w 260, radius 7, `ink(0.06)`, pl 2, pr 10, gap 6, 13 px, `text` at 0.85; well 24 radius 5 `well_bg`, file icon 16; truncates (`transcript.rs:13781-13815`). Hover `ink(0.1)`, focus 2 px accent border, aria "Preview Pasted text N" (`transcript.rs:8509-8514`).
- Overlay (`pasted_text.rs:188-342`):
  - Scrim: full viewport, `scrim_alpha(0.7)`, occludes (`:305-311`).
  - Card: `min(80% viewport w, 960)` x `80% viewport h`, centered (`:291-292,312-314`). `popover_card_flush`: radius 12, 1 px `border`, `shadow_lg` when not frost, 13 rem text (`ui/src/popover.rs:288,310-328`). Frosted blur 16 (`pasted_text.rs:333-337`, `ui/src/frost.rs:20`).
  - Header: px 16, py 10, gap 8, bottom border `border` (`:265-273`). Title medium, truncate. Subtitle flex-1, `text_muted`, truncate.
  - Title text: "Pasted text N" (`transcript.rs:8497`).
  - Subtitle: "1 line" / "N lines" / "Loading…" / "Couldn't load the pasted text" (`pasted_text.rs:201-205`, `proto:120-126`).
  - Close: 24 px, radius 6, `LUCIDE_X` 14 `text_muted`; hover `glass_hover` + `text` (`:243-264`).
  - Body: `theme.font_mono`, `theme.text`, selection wash `theme.selection`, each block px 16, list py 8 (`:212-238`). Selectable across blocks.
- Closes: Escape (`:317-319`), scrim click (`:328-331`), X (`:261-264`). Card click is swallowed (`:295`). Wheel stopped at the scrim (`:332`).
- Cmd/Ctrl+C copies the selection (`:320-325`).
- Focus returns to what held it on open (`transcript.rs:8531,16363-16366`); selection cleared (`transcript.rs:8590`).
- Load: cache, else per-device `read_attachment_bytes`, decoded off the UI thread; failure sets "Couldn't load..." (`transcript.rs:8540-8585`).
- No enter or exit animation in the overlay code.

## 3. Staged strip (`composer:9059-9218`)

- Constants: image tile 120, file tile 56, gap 8, pad top 12, pad x 16 (`composer:367-371`).
- Image tile: 120x120, radius 12, 1 px `hairline(0.10)` border, image 118x118 radius 11, Cover. Click opens lightbox (`composer:9153-9165,9194-9216`). No hover state on the tile itself.
- File tile: 56x56, radius 8, same border, column centered, gap 3, px 4; file theme icon 24; name 10 px `text_muted` centered, truncated, no size. No click (`composer:9166-9191`).
- Remove button (both): 18 px circle, top/right -6, `theme.bg`, `shadow_sm`, `CLOSE_CIRCLE` 14 `text_muted`; opacity 0, 1 on tile group hover (no fade); own frost layer so it draws over the image (`composer:9078-9110`). Click does not open the preview (`composer:9098`).
- Remove tooltip: "Remove {name}", e.g. "Remove Image 1.png" (`composer:9068`). Style: px 8, py 6, radius 6, `border_strong`, `surface_raised`, `shadow_md`, 11 px `text` (`composer:683-697`).
- Remove effect: removed; if numbered, its chips go too and undo restages it (`composer:8761-8790`).
- Who gets a tile: images always; others only when no chip in the draft shows them (`composer:8038-8053`). Removing a non-image's chip unstages it; removing an image's chip keeps it (`composer:8721-8726`).
- Layout: rows computed by `strip_rows` from composer width minus padding; wrap to new row when over; rows `items_end`, gap 8; column gap 8; px 16, pt 12 (`composer:377-400,9121-9141`). Mixed tiles share a row, bottom-aligned.
- Staged chips (annotation, comments, quotes) join as the last cell, width estimated 100 per badge (`composer:373,8917-8941,9115-9120`). With no tiles they get their own row, px 16 pt 12 (`composer:9040-9053`).
- Composer stack order: limit notice, PR chips, staged chips, Appshot strip, tile strip, text (`composer:14322-14327`).
- Strip contributes to pill height: `12 + rows + (n-1)*8` (`composer:403-417`).
- Lightbox (image click): scrim 0.7, content 90% w x 85% h, gap 12, caption below; Escape or click closes; drag and zoom in the viewer; focus returns to input (`att:1371-1373,1468-1503`, `composer:14708-14725`).

## 4. Progress ring and errors

- Ring `upload_progress_ring(percent, diameter)` (`ui/src/loaders.rs:339-361`): track white 0.22, arc white 0.95, clockwise from 12 o'clock; stroke 2.5, 64 segments, radius `d/2 - 2.5` (`loaders.rs:328,330,419`). Center text `{n}%`, 9 px semibold, white 0.95. Fixed palette in both themes.
- Used at 34 px on a sent thumbnail (`transcript.rs:10683`). Thumbnail 112x80, radius 8 (`transcript.rs:225-226,10618-10620`). Overlay inset 0, radius 7, black at `0.38 + 0.05*pulse` (`transcript.rs:10693-10701`).
- No percent known: `mini_glyph_spinner` instead (`transcript.rs:10684`).
- Chip variant: arc alone, 14 px, track `text_muted` 0.35, arc `text`, replaces the chip's icon; spinner when no percent (`transcript.rs:8659-8674,13605`). Unreadable image chip: `DANGER_TRIANGLE` 12 `text_muted` (`transcript.rs:8681-8688`).
- Sending = ref starts `pending://` or `pending/` (`transcript.rs:8609`). Percent: this upload's `WatchTransfers` percent, else send-wide (`transcript.rs:8614-8620`). Send-wide clamps to 99 (`ui/src/state.rs:2821-2830`).
- Error display: `notice_chip` plain, label "Error" (amber "Warning" only for "Engine not connected"), mx 4, mt 6; click anywhere dismisses (`composer:13583-13605`).
- Chip style: radius 12, px 12, py 8, gap 6, 1 px accent 0.16, wash accent 0.05; 12 rem on 16 line height, `danger_muted` 0.9; 14 px `DANGER_TRIANGLE`, medium label, gap 8; message wraps. Copy button 20 px radius 6, `COPY` 12, tooltip "Copy message", hover accent 0.12; copy does not dismiss (`ui/src/notice.rs:52-156`).
- Scoped: shows only under its own draft key; no key means everywhere (`composer:8341-8347`).

Literal strings:

| When | String | Where |
| --- | --- | --- |
| Upload to host fails | Couldn't upload the attachment — the device may be offline. | `composer:11481-11484` |
| Local stage fails (pending flow) | Couldn't stage the attachment locally. | `composer:11440` |
| Linked file + remote host at send, or queue edit commit | {name} is too large to send to another device (24 MB max). | `att:436-441`, `composer:11128-11133`, `queue.rs:1850-1854` |
| Over 24 MiB, only callers bypassing `stage_file`'s link check | {name} is too large (24 MB max). | `att:372-373` |
| Metadata or read fails | {name} could not be read. | `att:368,375,408-409,414` |
| Folder or non-file | {name} is not a file. | `att:370,411` |
| BMP won't convert | {name} is not a valid image. | `att:355` |
| Unknown image type, verbatim stage only (wallpapers) | {name} is not a supported image. | `att:390`, `ui/src/settings.rs:1052` |
| Pasted text over 24 MiB | The pasted text is too large (24 MB max). | `att:469` |
| Appshot over limit | Remove an Appshot before adding another (96 MB staged Appshot limit). | `composer:8136-8138` |

- Several files refused at once: messages joined by a space into one notice (`composer:8427-8429`).
- Raw causes ("{method} timed out", "attachment upload exceeded {n}s", "upload commit returned no path", `att:533,675-677,670`) go to the log in send; the friendly strings replace them (`composer:11439-11440,11480-11484`). Queue edit commit keeps the raw error as its `Err` value (`queue.rs:1888`); its display was not traced.

## 5. Image-only label

- `user_message_rail_text`: visible prompt if any; otherwise "Attached image" / "{n} attached images", or "Attached file" / "{n} attached files" if any attachment is not an image (`att:204-223`). Image extensions png jpg jpeg gif webp svg bmp tif tiff (`proto:150-157`).
- Shown in the rail, and as a chat's first prompt from `first_prompt_of` (`ui/src/rail.rs:64`, `ui/src/state.rs:4089,4103`).
- Agent gets, for empty text: "See the attached image(s)." or "See the attached file(s)." if mixed (`proto:129-145`) + trailer with refs (`att:91-105`). Host fallback "See the attached image(s)." (`engine/src/doc_host.rs:477,550`).
- Transcript: placeholder body stripped, bubble text empty, only attachments show (`att:193-197`).
- Queue row shows the placeholder sentence (`queue.rs:222-224,238-239`). Editing empties it (`queue.rs:1666-1668`).

## 6. Image tokens and `@` rows

- Staged image name: `Image {N}.{ext}`, e.g. "Image 1.png"; clipboard images start as `image.png` (`composer:8657-8660`, `proto:47-49`, `att:464`).
- Chip source: `[Image 2](zeron-image:2)`; other files `[name](zeron-attachment:3)`, label-escaped (`proto:52-60`). Label shows "Image 2". Provider sees "Image 2" (`proto:263-265`).
- Non-image files insert a chip at the caret on stage; several joined by a space, one edit (`composer:8667-8679`). If the input refuses, files stay plain attachments with original names (`composer:8673-8687`).
- `@` rows: staged attachments with a number, pinned above file results, sorted by number; match ignores case and whitespace against label, so `@im`, `@image2`, `@2`, `@note` (`mentions.rs:307-334,695-696`, `composer:9795-9812`).
- Row: `menu_row` (px 8, py 6, 13 rem) + `completion_row_content(icon, label, detail)`. Image icon: thumb 16 radius 3 Cover, detail "Attached image". File: theme icon 16, detail "Attached file" (`mentions.rs:699-731`, `popover.rs:906-916`).
- Accept: link replaces the `@` token (`mentions.rs:362-380`). Image chip click opens lightbox (`composer:8071-8083`). Plain file chip click does nothing (`ui/src/composer/chip.rs:40-42`).
- Send: chip for an attachment no longer staged leaves as plain text (`composer:11170-11174`, `proto:269-271`).

## 7. Linked file

- Trigger: `stage_file` on a regular file over 24 MiB (`att:340-345`). Picker, drop or pasted paths.
- Not read into memory; holds canonical path and size (`att:406-423`, `att:258`).
- Chip label: `{name} · {size}` + 4 NBSP link slot (`ui/src/composer/chip.rs:30-38,66`, `composer:1812-1814`). Size: "{n} MB" no decimals, "{x.x} GB" from 1 GiB (`att:443-451`).
- Link glyph: `LUCIDE_LINK` in the slot, after the label (`composer:6010-6025`, `chip.rs:121-124`).
- Tooltip: "Linked, not copied: {path}" after 420 ms (`composer:3403-3405`).
- Cursor: pointing hand (`chip.rs:40-42`), but click no-ops because `open_attachment` only takes image or pasted text (`composer:8066-8070`).
- Send: path goes as the ref, no upload (`composer:11241-11242,11426-11428,11464-11467`). Remote host: refused before anything clears; draft kept (`composer:11124-11134`).
- Draft restore re-links; if the file is gone, dropped with a log (`draft_store.rs:403-415`).

## 8. Appshot strip (`composer:9220-9480`)

- Row: gap 8, px 16, pt 12, `overflow_x_scroll` (`composer:9230-9238`). Height `12 + 128` (`composer:726-732`).
- Tile: 208x128, radius 12, 1 px border, `surface_raised`, pointer (`composer:677-678,9273-9285`). Border `border` 0.55 to full over 150 ms hover (`composer:9271-9272`, `ui/src/motion.rs:625`). Focus: 2 px accent.
- Image: contained in 200x120 box (inset 4), radius 6, no crop (`composer:702-710,9320-9342`).
- Bottom scrim: h 68, black 0 to 0.55 to 0.9, bottom radius 11 (`composer:9346-9390`).
- Source: icon 20 radius 5, or white 0.15 tile with `MONITOR` 12 white 0.85 (`composer:9353-9374`). Text: 12 rem medium white, truncate, px 10, pb 8, gap 8 (`composer:9397-9412`).
- Text: "{title} / {app}", or app alone if the title echoes it; app fallback "Captured app" (`composer:714-724`).
- Tooltip on tile: same provenance (`composer:9287-9290`). aria "Preview Appshot from {app}".
- Click, Enter or Space: lightbox (`composer:9295-9319`).
- Remove: 14 px circle, top/right 4, `text` 0.8, hover `text`, `shadow_sm`, `CLOSE` 10 in `bg`; opacity 0.7 to 1 with the tile's hover fade (`composer:9418-9465`). Tooltip "Remove Appshot from {app}". Enter, Space or click (`composer:9443-9459`).
- Entrance: opacity 0 to 1 and top 8 to 0, 240 ms ease-out expo, skipped on reduced motion, not replayed on remount (`composer:9466-9476`).

## 9. Staged review comments (`ui/src/composer/staged_comments.rs`)

- Badge: h 24, radius 8, px 8, gap 6, `ink(0.06)`, 12 px medium `text_muted`, icon 12 at `text_muted` 0.7 (`ui/src/badges.rs:28-58`). Hover `ink(0.10)`, aria "{label}, show list" (`staged_comments.rs:24-30`).
- Label: "1 comment" / "{n} comments" (`proto/src/badges.rs:110-116`).
- Click toggles menu; a press while open closes (`staged_comments.rs:31-43`).
- Menu: `popover_card` w 340, p 4, gap 2; opens above, bottom-left, 8 window margin, pb 6, travel 4; exit 100 ms (`staged_comments.rs:167-183`, `popover.rs:715-735,507`, `motion.rs:577`). Mouse down outside closes.
- Row: `menu_row`, gap 8 (`staged_comments.rs:104-106`).
  - Dot 6 px circle, severity color; none if no severity (`:108-115`).
  - Text flex-1 truncate, first line of the finding's title or detail; `text_muted` when no severity (`:117-122`, `proto/src/review.rs:1285-1293`).
  - Location mono 10.5 rem `text_faint`, "{file}:{line}" (`:124-131`).
  - Remove 18 px radius 4, `CLOSE_CIRCLE` 12 `text_muted`, hover `glass_hover`, aria "Remove comment {text}" (`:133-157`). Removing the last closes the menu (`:68-77`).
- Separator: 1 px full-bleed `hairline(0.07)` (`popover.rs:993-1000`).
- "Clear all": row, `text_muted`, aria "Clear all comments"; purges all and closes (`staged_comments.rs:160-166,80-87`, `proto/src/review.rs:34`).
- Send: taken with attachments and folded into the prompt (`composer:11154-11176`).

## 10. Chip painting in the draft

- Display text: `{pad}{icon slot}{label}{trailing}`. Side pad 1 NBSP, icon slot 5, trailing 2; link slot 4. Padding shaped in Geist whatever the UI font (`composer:1173,1818-1825`, `chip.rs:63-71,112-119`).
- Variants: marked chips (thread, task) end in 1 pad; skill and command in `{pad}{prefix}{label}{pad}`, compact skill uses the icon form (`composer:1819-1825`).
- Pill bounds: the text run's rect per wrapped row; top + 1.5, height row - 3; shifted to center the label's caps, within +-1.5 (`composer:6057-6067`, `chip.rs:167-194`).
- Paint (`chip.rs:261-334`), under the text:
  - Pill radius 5, fill `ink(0.09)`; skill `branch_ink` at 0.16.
  - Normal: well h-2 square, inset 1, radius 4, `well_bg`; icon `min(14, well-4)` centered.
  - Skill: no well; `MAGIC_STICK_3`, `min(14, h-6)`, left 4, tinted `branch_ink`.
- Icon only on the first row of a wrapped chip (`composer:6026,6071`).
- Icons: Image `GALLERY`, Skill `MAGIC_STICK_3`, Command `COMMAND`, Thread and Chat `CHAT_ROUND_LINE`, Annotation `CURSOR`, Task `LUCIDE_CIRCLE_DASHED`, File and Directory file theme art; glyphs tinted `text_muted` (`chip.rs:234-254,317-326`).
- Skill label: medium, `branch_ink`, excluding pads (`composer:5259-5264,5121-5131`). `branch_ink`: dark `#c4b4ff`, light `#7f22fe` (`ui/src/theme.rs:1161-1168`).
- Thread, Task, Command in the draft: no pill, accent text flow (`composer:1295-1297,6068`, `chip.rs:92-97`). In sent text a skill also goes accent (`composer:1294`, `chip.rs:346`).
- `chip_text` (queue rows): pads shaped in Geist, chips with rect pad 2, shift within +-2 (`chip.rs:339-394`).
- Path tooltip: delay 420 ms, h 24, max w 480, px 8, mono 11 px `text_muted`, truncate, `popover_card`, frosted 12/16, fade 150 ms (`composer:1168-1169,3352,5859-5885`, `motion.rs:567`).
- Placement: left-aligned with the chip and flush above it (anchor `top - 24 - 1`, gpui adds 1); flush below if no room; pointer can enter it (`composer:6044-6055,6075-6082,6093-6096`).
- No tooltip on image and task chips (`composer:3434-3440`), or thread chips (`composer:6027-6029`). Attachment text: the basename (`composer:6031-6032`).
- Dragging a selection cancels the tooltip (`composer:3426-3429`).

## 11. Failed send (`composer:11899-11962`)

- At send: draft attachments, Appshots, comments and quotes clear immediately (`composer:11135-11167`). Message echo shows.
- On failure, in order:
  1. Notice message set (`:11905`).
  2. Echo and cloud-setup echo removed; pending send ended (`:11907-11912`).
  3. New chat: back to canvas via `select_chat(None)`, restores into `ensure_draft`; else same chat (`:11913-11923`).
  4. Comments and quotes re-added (`:11924-11929`).
  5. Failure scoped to the restore key (`:11933`).
  6. Text restored only if the draft is on screen, from `typed`, user's words without folded comments (`:11934-11936`, `:11150-11152,11168`).
  7. Attachments merged by id, originals first, then anything staged during the send, draining both keys (`:11937-11953`).
  8. Appshots merged likewise (`:11954`, `:8792-8810`).
  9. Draft store written; `UnsentChanged` emitted if changed (`:11955-11961`).
- Always on finish: `sending=false`, progress cleared (`:11889-11892`).
- Pre-send refusals (linked to remote, engine too old) clear nothing (`composer:11115-11134`).

## 12. Cmd+V order (`composer:4324-4401`)

- Binding: `cmd-v` and `ctrl-v` (`composer:2268,2272`).
- Read-only or empty clipboard: nothing (`:4325-4330`).
- Scan all entries, then, first match wins and text is ignored:
  1. Any image: `PastedImages` (`:4345-4347`). Staged off the UI thread; BMP to PNG (`:7563-7575`, `att:456-465`).
  2. Any file paths: `PastedPaths` to `add_paths` (`:4349-4351,7576`). Per file: over 24 MiB linked; unknown extension opaque; image with thumb, BMP to PNG (`att:339-363`). Refusals aggregate into one notice (`composer:8421-8430`).
  3. Text (`:4353`).
- Text: composer metadata restores raw chip source only if `text` matches, and chips only from the same draft scope; otherwise plain labels (`:4355-4378`).
- Long text: chip path (section 1).
- Otherwise inserted at the selection as its own undo step (`:4390-4392`). `PastedText` then resolves `@`, `$` and `/` tokens against the catalogs asynchronously and turns matches into chips; dropped if the draft changed (`:4393-4399,4411-4420,7578-7580`, `:6950-6951`). A draft over 256 KiB is not scanned (`:6945`).
- Staging lands in the draft that was current at paste (`composer:8415,8647-8650`); focus returns to the input (`composer:8433`).
