# gpui Tasks page: task detail panel + List/Kanban switch (port spec)

Source: `crates/ui` at main `52d87896d`, read-only. All sizes are logical px. `ui_rems(n)` = n px at the
16px baseline, scaled with the interface font setting (`crates/ui/src/typography.rs:118`); a bare `px(n)` does not scale.
Every motion duration is multiplied by the dev knob `ZERON_MOTION_SCALE` (`motion.rs:1389`, default 1).
No springs anywhere in these two surfaces. No scale transforms (gpui divs have none, `motion.rs:27-31`).
"translateY" is a relative `top` offset (siblings do not move).

Easing curves used below (`motion.rs:466-483, 602-605, 622, 630`), CSS cubic-bezier:

| name | bezier |
|---|---|
| EASE_DRAWER | (0.32, 0.72, 0, 1) |
| EASE_IN_SHARP | (0.4, 0, 1, 1) |
| EASE_OUT | (0, 0, 0.58, 1) |
| EASE | (0.25, 0.1, 0.25, 1) |
| EASE_BOUNCE | (0.3, 1.25, 0.5, 1) (overshoots) |
| EASE_TAILWIND | (0.4, 0, 0.2, 1) |
| LINEAR | (0, 0, 1, 1) |

`MotionSpec::with_delay(d)`: the timeline is `d + duration`; progress holds 0 for `d`, then the curve runs over `duration` (`motion.rs:540-548`).
`Tween::retarget` restarts from the currently drawn value, so every tween below is interruptible without a jump (`motion.rs:1052-1060`); with reduced motion, `retarget` snaps (`from = to`).

Theme tokens referenced (dark / light, `theme.rs:1205-1380`). Imported/custom themes override these (e.g. `surface_raised` at `theme.rs:1516`), so port them as tokens, not literals.

| token | dark | light |
|---|---|---|
| `surface_raised` (card bg) | `neutral(0.235)` (oklch L .235 gray, about #1d1d1d, approx) | `neutral(0.940)` (about #ebebeb, approx) |
| `border` | hsla(0,0,1,0.08) | hsla(0,0,0,0.10) |
| `border_strong` | hsla(0,0,1,0.14) | hsla(0,0,0,0.17) |
| `bg` (segment thumb fill) | #060606 | #ffffff |
| `text` | neutral(0.922) (~#e5e5e5) | neutral(0.25) |
| `text_muted` | #a3a3a3 | neutral(0.439) (~#525252) |
| `text_faint` | neutral(0.556) | neutral(0.535) |
| `solid` / `on_solid` (Start) | neutral(0.922) / #0e0e0e | neutral(0.205) / neutral(0.985) |
| `element_hover` = `glass_hover()` | hsla(0,0,0.92,0.11) | hsla(0,0,0.10,0.06) |
| `wash(a)` (`theme.rs:1798-1803`) | hsla(0,0,0.92,a) | hsla(0,0,0.10,a) |
| `ink(a)` (`theme.rs:1767-1773`) | hsla(0,0,1,a) | hsla(0,0,0,a) |
| `accent` | per accent preset | per accent preset |

---

## A. Task detail panel (`TaskCard`)

Code: `crates/ui/src/tasks/card.rs` (the card), placement in `crates/ui/src/tasks.rs:3037-3105`.
The Inbox page also uses the `TaskCard` component (it calls `close` at `inbox.rs:985`); its placement there was not read. Placement below is the Tasks page's.

### A1. Placement and size

The Tasks page root is a horizontal flex row (`tasks.rs:3038-3044`):
1. body: `flex_1 min_w_0 h_full overflow_hidden relative` (list or kanban) (`tasks.rs:3067-3085`)
2. card slot (only while the card is shown): `relative flex_none h_full`, width `340 * slot` (`CARD_WIDTH = 340`, `tasks.rs:57, 3086-3091`)
   - inside it, an absolute box: `top 0, bottom 0, right = -shift, width 340`, padding `top 44+12 = 56` (`Theme::TITLEBAR_HEIGHT = 44`, `theme.rs:821`), `right 16`, `bottom 16`, `left 0`, `opacity = panel` (`tasks.rs:3092-3103`). The card is its child.

The page box itself is the main content area to the right of the sidebar (`shell.rs:17416-17418` → `shell/task_actions.rs:616-628`, `flex_1 min_w_0 h_full`). It runs up under the 44px titlebar band (the page pads its own content by `TITLEBAR_HEIGHT`). How far that box sits from the window edges (sidebar width, any inset-card gutter) was not traced: **unverified**. All insets below are from the page box.

So, effective geometry when fully open:
- anchored to the page's right edge, inset 16 right, 56 from the page top (12 below the 44px titlebar band), 16 from the bottom limit;
- visible card width = 340 - 16 = **324**; the layout slot it reserves is **340** (the body loses 340, so the centered list column re-centers in the remaining width);
- no left inset: the card's left edge is the slot's left edge.

Height: the card has no explicit height. It is `w_full max_h_full overflow_y_scroll` (`card.rs:2475-2477`), so it is **sized to its content**, capped at `page height - 56 - 16`, and scrolls vertically beyond that. Height changes are instant (no height animation), including on a task swap.

### A2. Card chrome (`card.rs:2471-2529`)

- radius **24** (`CARD_RADIUS`, `card.rs:29`)
- padding **16** all sides
- background `surface_raised` (opaque token; no frost/blur material on the card itself)
- border **1px** `border`
- **no shadow**
- while an external file is dragged over: border becomes `accent` (`card.rs:2518-2521`); dropping images attaches them.
- key: `Cmd+Enter` or `Ctrl+Enter` anywhere in the card = Start (New chat tab) or Send task (Thread tab) (`card.rs:2483-2493`).
- inner content column: `flex col`, gap **14** between groups (`card.rs:2494-2514`):
  1. group (gap **4**): header row, notes field, image strip (if any)
  2. chip row
  3. body (state-dependent, A9)
  4. done actions (done state only)

### A3. Header (`card.rs:2206-2267`)

Row: `flex items_start gap 4`.
- **Title** (flex_1, min_w 0): `ComposerInput` single-line, editable, placeholder "Task title", max 500 chars (`TASK_TITLE_MAX_CHARS`), mentions enabled (`card.rs:312-319`). Text **15** (`ui_rems(15)`), weight **MEDIUM (500)**. Input line height default `INPUT_LINE_HEIGHT = 22.75` (`composer.rs:174`; unverified that the title does not override it). Text color `text`, placeholder `text_faint` (`composer.rs:6431-6435`). An `@`/mention completion popup opens below the title (`card.rs:2196-2200`). Edits save after a **500 ms** debounce (`SAVE_DEBOUNCE`, `tasks.rs:71`); Enter flushes.
  - Mentions in title/notes (`composer.rs:1295-1297, 5121-5131, 5254-5265, 5985-6007`, `chip.rs:92-97, 261-330`):
    - thread, task and command mentions: inline text in **`accent`, MEDIUM**, no wash. Thread and task mentions get a leading icon slot: a task shows its status mark (`mention_mark`: dashed circle for to-do, else the column tone's icon and color, `tasks.rs:2655-2681`); a thread shows its chat brand icon.
    - skill mentions: a wash chip, radius **5**, fill `branch_ink × 0.16`, `MAGIC_STICK_3` icon (14, inset 4) in `branch_ink`, label MEDIUM in `branch_ink`.
    - file/image/other mentions: a wash chip, radius **5**, fill `ink(0.09)`, inset 1.5px top/bottom inside the line box; icon well = chip height - 2 square, radius 4, at 1px inset, fill `file_icons::well_bg`; icon up to **14** (`text_muted` glyph or the file-theme raster). In the list row the title is shown as plain text with references stripped (`plain_references`).
- **More (⋯) button**: **24x24**, radius **6**, icon `LUCIDE_ELLIPSIS` **14** in `text_muted`, hover bg `glass_hover` (instant). Opens the menu (A3.1).
- **Close (×) button**: **24x24**, radius **6**, icon `LUCIDE_X` **14** in `text_muted` (icon color is set explicitly, so hover does not brighten it), hover bg `glass_hover`. Closes the card.
- Both buttons sit at the top-right of the 16px padding; with `items_start` they align to the top of the title line.

#### A3.1 More menu (`card.rs:2112-2178`)
- card: `popover_card` = border 1 `border`, radius **12**, padding **4**, row gap **2**, bg `surface_bg` (frost: dark `composer_sidebar_tint`, light `glass_overlay`; non-frost `input_glass_bg` + `shadow_lg`), text 13 (`popover.rs:288-322`); width **170**.
- rows (`menu_row`, `popover.rs:906-939`): gap 10, px 8, py 6, radius 7 (12-1-4), text 13; hover fades bg to `card_selected_bg` (dark wash .11, light wash .06) and text 0.9→1.0 over 150 ms EASE_TAILWIND.
  1. circle-check icon 15 muted + "Mark as done" / "Mark as not done"
  2. trash icon 15 + "Delete" in `danger`. Delete closes the card (with the close animation) and deletes the task.
- placement: anchored to the button's bottom-right, menu's top-right corner there, **6px** gap, clamped 8px inside the window (`popover.rs:554-582`).
- motion: in = 140 ms EASE, opacity 0.3→1, top -4→0; out = 100 ms EASE, opacity 1→0, top 0→-2 (`motion.rs:572-577, 774-797`; `MENU_TRAVEL = 4`, `popover.rs:507`). Menu blur rides the exit down to 0.

### A4. Notes field (`card.rs:2268-2287`, `320-326`)
- `ComposerInput` multi-line, placeholder **"Add a note"**, max 10 000 chars, mentions enabled, text **13**, placeholder `text_faint`. The card adds no background, border or padding around it (it sits flush under the title, 4px gap); whether `scrolling_field` adds any is **unverified**.
- Growth: `growing_field(notes, 20, 220)`: height = measured content height clamped to **[20, 220]**, scrolls inside beyond 220 (`composer.rs:5534-5559`). Height follows content instantly (re-measured next frame).
- Enter inserts a newline (unless a completion row is selected) (`card.rs:2273-2285`); Cmd/Ctrl+Enter starts.
- Pasting an image into title or notes attaches it to the task (`card.rs:335-339`).

### A5. Attached images (`card.rs:2288-2313`, `tasks/images.rs:229-325`)
Shown under the notes (inside the 4px-gap group) with an extra **6px** top padding, only when the task has images (max 12).
- wrap row, gap **8**; tile **72x52** (`SPEC_THUMB`), radius **9**, border 1 `border`, bg `wash(0.06)`, image `object-fit: cover` at 70x50, radius 8; hover border → `text_faint` (instant).
- remove button: **17** circle, top/right **3**, bg black 0.78, `CLOSE` icon 10 white; opacity 0, 1 on tile hover (instant).
- click opens the full-screen image gallery at that index. Unloadable image: gallery icon at 40% of tile height in `text_faint` + tooltip "{name} could not be loaded".

### A6. Chip row (`card.rs:1110-1263`)
`flex wrap items_center gap 6`. Order: date, project, image.

**Date chip** and **project chip** are settings `select` triggers (`widgets.rs:1396-1433`) with overrides `h 28` and fully rounded (`card.rs:1192-1194, 1241-1243`). Effective trigger:
- height **28**, radius **full (14)**, padding left **10** right **8**, gap **8**, text **12.5** `text`
- bg `wash(0.06)`; hover fades to `wash(0.10)` over **150 ms EASE_TAILWIND** (`hover_blend`, `motion.rs:625, 1205`); while open: `wash(0.10)`
- border 1 transparent; keyboard focus-visible border `accent`
- leading icon **14** `text_muted`: date = `CALENDAR`, project = `LUCIDE_FOLDER`
- value label truncates; trailing chevron `ALT_ARROW_DOWN` **14**, `text_muted` (→ `text` while open) (`widgets.rs:1440-1445`)
- Date options: "No date", "Today", "Tomorrow", plus the stored date's label when it is another day; each row has the calendar icon. Picking writes `due_on` immediately (`card.rs:1151-1194`). Menu width **180**.
- Project options: "No project" + every space (any device), folder icon on each; writes the task's `space_id`. Menu width **220**.
- Both open **rightward** (menu's left edge on the trigger's left edge), **6px** below the trigger, flipping above if it does not fit, clamped 8px inside `page_pane` (the settings page-pane global if set, else viewport minus a default settings sidebar and the titlebar, `widgets.rs:25-40`; what it resolves to on the Tasks route is **unverified**); max menu height `min(320, (pane_h - 16 - 32)/2 - 6)` (`contained.rs:19-99`, `widgets.rs:88-96`). Rows: `menu_row_nav` (px 8, py 6, radius 7, text 13), list gap 2, selected row shows a 14px `CHECK` in `accent` in an 18px trailing slot; keyboard highlight bg `card_selected_bg`. Menu motion: in 140 ms EASE, opacity 0.3→1, top -2→0; out 100 ms EASE (`popover.rs:485-487`). Keyboard: Up/Down open and move, Home/End, Enter/Space commit, Escape close.

**Image button** (`card.rs:1245-1253`): `pill` = height **28**, min width **28**, px **9**, radius full, bg `wash(0.06)`, hover `wash(0.10)` + text `text` (instant), icon `GALLERY` **14** `text_muted`, tooltip "Add image". Opens the native file picker for images.

### A7. "Hand it to" section (to-do, unlinked task only) (`card.rs:1438-1524`)
Column, gap **8**:
1. label "Hand it to": 12.5, `text_muted`.
2. **Segmented control** (`segmented_fill`, `widgets.rs:709-872`), full width:
   - track: radius **9**, padding **2**, bg `ink(0.04)`
   - two cells "New chat" | "Thread", each `flex_1`, min width 72, px **4**, py **6**, radius 7, border 1 transparent, text **12px** (absolute px), centered. Height ≈ 2 + 1 + 6 + line + 6 + 1 + 2 (line height of 12px text, unverified).
   - selected pill (painted under the labels): bg `bg` (dark #060606, light white), radius **7**, border **1** `border × 0.8`, fills the selected cell's bounds.
   - pill motion: position tween **260 ms EASE_BOUNCE**, sampled **unclamped** so it overshoots past the target cell and settles; between cells it lerps left and width of the two cell rects (`widgets.rs:756-757, 782-802, 874-903`).
   - label color: `mix(text_muted, text, amount)` where `amount = 1 - |pos - ix|`, so labels crossfade with the pill's travel; unselected cell hover → `text`.
   - Reduced motion: pill snaps.
   - default tab: New chat each time the card opens (`card.rs:404`).
3. pane (per tab, below)
4. footer: `pt 6`, `flex justify_end gap 6` → buttons right-aligned.

**New chat pane** (`card.rs:1466-1496`): column gap **8**:
- sub-column gap **2**:
  - **Model row**: the composer's model picker chip (`Pickers::new_for_tasks`, built `detached`; from `pickers.rs:3615` a pick there does not update the remembered composer default, other `detached` effects unread) shifted `ml -6` so its icon lines up with the card text (`card.rs:1411-1413`). Chip (`pickers.rs:5744-5864`): height **32**, radius **8**, px **6**, gap **6**, text **12** MEDIUM; brand icon **16** (`text_muted` tint unless brand-colored); model name `text × 0.9` when a model is set, else `text_muted`; effort suffix (e.g. "Medium") `text_muted × 0.7`, shrinks first; bg transparent → `element_hover` on hover (150 ms) and while open; label changes roll (animated text). Click opens the model/effort picker popover.
  - **Run line** (`card.rs:1265-1385`): `flex items_center gap 2`:
    - "in": 12.5 `text_muted`, pl 2
    - run-in select: settings select trigger at default size: height **32**, radius **8**, pl 10 pr 8, gap 8, 12.5; bg **transparent**, text `text_muted`, hover bg `wash(0.10)` + text `text`; max width **170**; folder icon 14; chevron 14. Options: "No project" + spaces on this device (+ a picked folder's name, or "{space} on {device}" when the saved space is on another device). Menu 220, rightward. Choice is local to this start (does not rewrite the task).
    - "Folder…": px 8, py 4, radius 8, 12.5 `text_muted`, hover bg `glass_hover` + `text`. Opens a native directory picker (prompt "Run here"); a new folder becomes a new space.
- **Plan first row** (`card.rs:1687-1732`): `flex items_start gap 10`:
  - left column (flex_1, gap **2**): "Plan first" 12.5 `text`; description, exactly: **"The lead writes steps before it starts. You can also Add plan later."** 12 `text_muted`, wraps.
  - right: toggle switch (`widgets.rs:691-697, 907-1120`): box **44.8 x 28.8**; track **44.8 x 20.8** rounded full, vertically centered; thumb **24 x 17.6** rounded full, inset 1.6. Thumb x = 1.6 + (44.8 - 24 - 3.2) × p. Travel: **180 ms**, ease-out cubic `1-(1-t)^3`, on its own clock (not a MotionSpec, so `ZERON_MOTION_SCALE` does not apply); reduced motion snaps. Marks under the thumb: on = vertical bar 1.2 x 7.2 white 0.96 (opacity p); off = ring 6.4 circle, 1px white 0.92 border (opacity 1-p). Track off = `flatten(ink(0.22 dark-frost / 0.18 dark / 0.12 light-frost / 0.10 light), surface)`, border `border`; on = dark `flatten(black 0.14, accent_strong)`, light accent lightened 10% at 0.98 over `surface`, border white 0.16 (frost) / 0.12. Thumb white 0.94-1.0 over `surface`, 1px black 0.10/0.08 border; frost adds a top-to-bottom gradient and a rim highlight.
  - default: off, unless the task already has context chats (`card.rs:405`).
- **Plan options** (only when Plan first is on, `card.rs:1734-1850`): column gap 8: rows with a 62px muted 12.5 label column + control, gap 10:
  - "Plan": segmented (non-fill, cells px 12, same pill motion) `plan.md` | `Steps only` (default plan.md)
  - "Reads": chip field (min h 32, px 6, py 4, radius 10, bg `wash(0.06)`, wrap gap 5) of up to 5 context chats + an input "@ chats the lead reads first"; note under it 11.5 `text_muted × 0.75`: "Optional. The lead reads them before it plans. They are not assigned." or "{n} of 5 · read before it plans; nothing is sent to them"; amber warning strip when the lead's tools leave out `read_thread`.
  - "Steps": segmented `Lead picks` | `Same as lead` (default Lead picks)
  - toggle row (justify_between, gap 8, 12.5 `text`): "Let me review the plan before it runs" (plan.md) or "Show me the plan before it runs" (Steps only); default on.
- Footer: **Start button** (`card.rs:1415-1436`, `widgets.rs:1832-1866`): label "Start" / "Starting…" / "Runs on {device}", then the hint **"⌘↩"** at 11px, opacity 0.5. Effective style: bg `solid`, text `on_solid`, MEDIUM, 12.5; min height **30**; radius **full**; px **14**, py 5; gap 6; hover opacity 0.9 (instant); disabled → opacity 0.4 (no row yet, already starting, runs on another device, or Plan first with context chats while the lead lacks `read_thread`). After start: a plain start opens the new chat once it lands; a Plan-first start closes the card and opens the Task Center (`shell/task_actions.rs:487-512`).

**Thread pane** (`card.rs:1526-1685`): column gap 8:
- target: input "@ a chat to give this task to" in a box px 10, py 6, radius 10, bg `wash(0.06)`; matches popover (width 306, rows px 8 py 6 radius 8 12.5, first row pre-highlighted `wash(0.06)`, hint "Enter picks the first match" 11.5) 4px below. Once picked: row px 10, py 8, radius 12, bg `wash(0.06)`, brand icon 14, title, status label in its tone, clear button 20 circle with × 12.
- help text 11.5 `text_muted × 0.75`, "Send task" and "Link only" in MEDIUM: "Send task posts the title and notes to it, steering it if it is working. Link only sends nothing; the task just follows its status."
- footer: "Link only" (Quiet: transparent, `text_muted`, hover `glass_hover`+`text`, border 1 `border`, min h 30, px 14, radius full), then "Send task" (same Solid style as Start, with ⌘↩). Both opacity 0.4 until a chat is picked.

### A8. Vertical rhythm summary (open to-do task, New chat tab, Plan first off)
16 pad → title line → 4 → notes (min 20) → [6 + 52 image strip] → 14 → chip row (28) → 14 → "Hand it to" → 8 → segmented → 8 → model chip (32) → 2 → run line (32) → 8 → Plan first row (two text lines; switch 28.8) → 8 → footer (6 pad + Start 30) → 16 pad.

### A9. Which rows show in which state (`card.rs:2193-2469`)
| state | below the chip row |
|---|---|
| to-do, no linked chat | "Hand it to" section (A7) |
| linked to a chat, not done | linked block: px 12, py 10, radius 14, bg `wash(0.06)`, gap 8, 12.5: brand icon 14, chat title (truncate, `text`), status label in its tone, elapsed timer (12) while Working. Then an amber "Not sent: {error}" strip with a "Retry" filled button if the send failed. Then right-aligned, gap 6: "Unassign" (Quiet) and "Open thread" (Solid). |
| done | no body; actions row right-aligned, gap 6: "Open chat" (Solid, only if linked) and "Mark as not done" (Filled: bg `wash(0.06)`, hover `wash(0.10)`, `text`). All Solid/Filled/Quiet here use the action button base: min h 32, px 10, py 5, radius full, 12.5. |

Header, notes, images and the chip row show in every state. How a state is reached: a row click on any task with a linked chat emits `OpenCenter` instead of opening the card (`tasks.rs:425-437`, `paged = row.linked.is_some()`); so in the Tasks page the linked card view is reached through the row's right-click menu "Edit" (`tasks.rs:480-488`). A done task without a linked chat opens the card on a plain click (Done group rows use the same click path). Cmd+click and Shift+click multi-select rows and never open the card (`tasks.rs:799-806`). Clicking the row of the task already shown only refocuses the title (`card.rs:277-280`); it does not close the card.

Close triggers: × button; Escape (first closes the ⋯ menu or a match popover, then the card) (`tasks.rs:3055-3061`, `card.rs:1081-1101`); Delete; Plan-first start; the task being deleted elsewhere (`card.rs:508-512`). Opening from the list focuses the title; quick-capture opens with focus in notes.

### A10. Open / close / swap animation (`card.rs:30-39, 224-266, 388-442, 2616-2675`)
Three tweens: `presence` (card shell opacity + x offset), `slot` (reserved width), `content` (inner column opacity + y offset).

**Open (card was closed):**
- `slot` 0→1: **320 ms EASE_DRAWER**. Reserved width = 340 × slot, so the list area narrows and its centered column glides left in step.
- `presence` 0→1: **300 ms EASE_DRAWER**. Card shell opacity = presence; x offset = **28 × (1 - presence)** px to the right (slides in from the right).
- `content` 0→1: **200 ms LINEAR after an 80 ms delay** (280 ms total), inner column opacity only (no y offset on first open). Applied only when presence was exactly 0; if a close is still mid-flight, the content stays fully visible and presence reverses from its current value.

**Close:**
- `presence` 1→0: **220 ms EASE_IN_SHARP**; x offset = **20 × (1 - presence)** px to the right (slides out right while fading). The card keeps rendering the closed task's content at full content opacity, inert (an occluding overlay blocks clicks) until presence settles.
- `slot` 1→0: **320 ms EASE_DRAWER** (list area widens back over a longer time than the card fades).

**Swap (card open, another task clicked):** presence and slot stay at 1.
- old content: opacity 1→0 over **90 ms LINEAR**, y offset 0→**-4** (rises), inert.
- after the 90 ms, the old content is dropped and the new content renders: opacity 0→1 over **180 ms EASE_DRAWER after a 90 ms delay** (the delay overlaps the fade-out, so the new content starts appearing right as the old one is gone), y offset **+6 → 0** (`rise = 6 × (1 - shown)`).
- card height snaps to the new content's height at the swap.

**Reduced motion** (`motion::reduced_motion` = gpui `reduce_motion`, driven by OS setting or the user override, `motion.rs:1412-1430`): open/close snap presence, slot and content; close keeps no leaving content; a swap replaces the content with no fade.

### A11. Selected row in the list while the card is open (`tasks.rs:1154-1310`)
- "selected" = the card's open task id. Row: min h **44**, px 12, py 6, gap 12, radius **12**, top border 2 transparent; selected bg **`wash(0.08)`** (dark hsla(0,0,0.92,0.08), light hsla(0,0,0.10,0.08)).
- Hover (unselected, not multi-picked, not dragging): bg `glass_hover` (dark hsla(0,0,0.92,0.11), light hsla(0,0,0.10,0.06)); a selected row gets no hover style.
- Multi-pick (Cmd/Shift-click) is a different state: bg `accent × 0.16`.
- **No motion**: the selected wash appears/disappears instantly. It moves to the new row instantly on a swap, and clears instantly at the start of a close (the card's open id is cleared before the fade).
- Kanban: the selected card's border is `accent` instead of `border` (`tasks.rs:2255`), also instant.

---

## B. List ↔ Kanban switch

### B1. The segmented control (titlebar) (`shell/task_actions.rs:5-7, 1400-1481`, mounted at `shell/tabs.rs:2378-2380, 2545`)
- Lives in the window titlebar's right group (after the flex spacer, before the right-pane controls), only on the Tasks route. Labels "List", "Kanban" (`proto/src/mission.rs:116`).
- container: radius **9**, padding **2**, bg `ink(0.04)`, `relative`.
- cells: fixed width **72** each, py **6**, text **12px**, centered. Color is binary: selected `text`, others `text_muted` (hover → `text`, instant). Clicking an unselected cell writes `tasks_view` to settings (debounced save) and the page reacts.
- thumb: absolute, top 2, bottom 2, width **72**, left = `2 + 72 × p`, radius **7**, bg `bg`, border 1 `border × 0.8`.
- thumb motion: p is a state tween (`state_t`, `motion.rs:1230-1265, 1371`) over **260 ms EASE_DRAWER**, clamped (no overshoot), retargeting from the drawn position on a mid-flight flip; reduced motion snaps.
- This differs from the in-card segmented (A7): that one uses EASE_BOUNCE with overshoot and blended label colors. Keep them separate in the port.
- Env `ZERON_TASKS_VIEW=kanban` forces Kanban (`tasks.rs:2960-2965`).

### B2. Layouts being morphed
- List (`tasks.rs:2035-2143`): centered column, max width **640**, px 28, pt 44+28, pb 64, gap 24; header (gap 16) then rows (gap 2), add row, tree rows, Done group.
- Kanban (`tasks.rs:2322-2447`): pt 44+20, px 20, pb 20, gap 20; header block; then 4 equal columns ("To do", "Working", "Needs you", "Done", `proto/src/mission.rs:100-125`; gap **12**), each p 8, gap 8, radius **14**, bg `block_fill = wash(0.045)`; cards p 12, gap 8, radius **10**, bg `surface_card`, border 1 `border` (`accent` when selected; hover `border_strong`).
- Filter chips are not morphed (the Trees chip only exists in List; switching to Kanban resets a Trees filter to All). Tree rows and the multi-select bar are List-only and appear/disappear without a transition.

### B3. The morph (`tasks/morph.rs`, `tasks.rs:2724-2958, 3016-3035`)
Mechanism (FLIP with ghosts): every element of interest records its painted rect each frame (`morph::record`). On a view change, the previous frame's rects become `from`; the new view lays out with its real task rows/cards, header and column heads at **opacity 0**, records `to` rects, and the clock starts on the next frame. A ghost layer (absolute, inset 0, overflow hidden, over the body) draws everything in between. Only items whose rect intersects the body are animated.

Constants (`morph.rs:10-21`): DURATION 320, STAGGER 22, FADE 176 (0.55×), INCOMING_AT 96 (0.3×), COLUMN_DELAY 40, COLUMN_STAGGER 30, HEAD_DELAY 120, HEAD_DURATION 256 (0.8×), EXTRA_DELAY 128 (0.4×), EXTRA_DURATION 192 (0.6×), COLUMN_RISE 8, HEAD_RISE 6. All ms / px.

**Tasks (both directions)** (`morph.rs:101-108`, `tasks.rs:2725-2744, 2893-2936`): only tasks whose rect intersects the body in `from` or `to` take part; they are indexed in order (open tasks, then done) among those, delay = **22 ms × index**.
- rect: lerp of x, y, width and height from→to (`motion.rs:861-876`), **320 ms EASE_DRAWER** after the delay. The ghost is a box with radius **10**, overflow hidden, containing both looks stacked full-size: the list row visual and the kanban card visual.
- crossfade: outgoing look opacity = 1 - EASE_OUT over **176 ms** from the delay; incoming look opacity = EASE_OUT over **176 ms** starting at delay + **96 ms**. To Kanban: row = outgoing, card = incoming. To List: card = outgoing, row = incoming.
- a task only in `from` (e.g. hidden in the collapsed Done group or scrolled off) fades out in place; only in `to` fades in in place.
- the selected task keeps its selected look in both visuals during the morph.

**Header ("Tasks" + "N to do")**: one ghost whose rect lerps from→to over **320 ms EASE_DRAWER**, no delay (`morph.rs:110-112`). It moves; it does not fade.

**List → Kanban only:**
- add row ("Add a task, or press Tab…") and the Done toggle: ghosts at their list rects fading 1→0 **LINEAR over 192 ms** from 0 (`morph.rs:142-148`, `tasks.rs:2847-2864`).
- columns arrive (real columns): opacity t and y offset **+8 × (1 - t)** (rise from 8px below), t = EASE_DRAWER over **320 ms** after **40 + 30 × column index** ms (`morph.rs:114-126`, `tasks.rs:2346-2370`).
- column heads (dot + title + count): opacity t and y offset **-6 × (1 - t)** (drop from 6px above), t = EASE_DRAWER over **256 ms** after **120 + 30 × column index** ms (`morph.rs:128-140`). Heads are inside their column, so their opacity multiplies with the column's.

**Kanban → List only:**
- column ghosts at the kanban rects (radius 14, bg `block_fill`, empty): opacity 1 - EASE_DRAWER over **320 ms** after **30 × index** ms; no movement.
- column head ghosts: opacity 1 - EASE_DRAWER over **256 ms** after **30 × index** ms; no movement.
- the real add row and Done toggle fade in: LINEAR over **192 ms** after **128 ms** (`tasks.rs:2007-2009, 2110-2115`).

**Duration**: the morph ends at `max(22(n-1)+96+176, 22(n-1)+320, 40+30×3+320 = 450, 120+30×3+256 = 466, 128+192 = 320)` ms for n participating (visible) tasks (`morph.rs:150-158`); with ≤ 7 tasks it is **466 ms**, then the ghosts unmount and the real elements show at full opacity.

**Interruption**: switching back mid-morph restarts a new morph whose `from` rects are the current interpolated task and header rects (positions continue; the crossfade restarts from its endpoints) (`tasks.rs:2788-2807`).

**Reduced motion**: no morph; the view switches in one frame (`tasks.rs:2794`).

---

## Port notes / open points
- The card's size and offsets are relative to the Tasks page box, not the window; port against the page container.
- The switch thumb in the titlebar and the in-card segmented pill use different curves on purpose (or by drift); match each.
- Line heights of the 12/12.5/13/15 text and the segmented control's exact height were not read as literals (they come from gpui's default text line height and `INPUT_LINE_HEIGHT` 22.75 for inputs). Measure in a Dev bundle if exact parity matters.
- The model chip is the composer's picker chip; its popover (model/effort picker) is a separate subsystem not covered here.
