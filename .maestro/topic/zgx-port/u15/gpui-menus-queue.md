# gpui Zeron: composer menus, queue, todo, notices (read at 97f5474f5)

Paths are under `crates/`. `(derived)` = computed from constants or read from flow, not a constant in the code.

## Differences from the brief's assumptions

- At-menu heading order in code is Threads, Tasks, Files (ui/src/composer/mentions.rs:430, 551, 693), not Threads, Files, Tasks.
- Keyboard reorder of queue rows does not exist. `move_queued` has one caller, the drop handler (ui/src/queue.rs:501). No binding in shell.rs, shortcuts.rs, composer.rs. The comment at queue.rs:2077-2080 speaks of "arrow tap", which has no caller now.
- Todo dismiss is offered whenever the turn is idle, finished or not (ui/src/todo_panel.rs:307-308, 493), not only when finished.
- The RPC is `ResolveLimitOffer` (rpc/src/lib.rs:94), there is no `ResolveLimit`.
- `/sidechat` is not listed in the menu; it runs when typed as a silent alias of `/btw` (proto/src/command_catalog.rs:59-61, proto/src/app_commands.rs:111-113).
- RPC param structs live in engine/src/rpc.rs, reply notes in rpc/src/lib.rs, outcome enums in engine/src/doc_host.rs. crates/proto holds only shared types (SlashCommand, Skill, FileSearchMatch, LimitResume, LimitOffer, RouteTarget). QueuedMessage and QueueDeliveryGate are in crates/doc.

## 1. Slash menu

### Surface and placement
- Mount: `full_width_menu_above("slash-popup", ...)` (ui/src/composer.rs:10235-10243), child of `composer-surface` (composer.rs:14502, 14535).
- Geometry: absolute, `bottom_full`, left 0, right 0; 6px bottom pad between card and pill; `deferred` priority 1; occludes (ui/src/popover.rs:764-776).
- Width: full pill width (composer.rs:10236; `w_full` popover.rs:355).
- Card: border 1 `theme.border`, radius 12, `shadow_lg` when not frost, bg `surface_bg`, padding 4, gap 2, overflow hidden, text 13 rem `theme.text` (popover.rs:288-322). `max_h` 320 (popover.rs:355). Theme is `Theme::of(cx).for_popup()` (slash.rs:616).
- `surface_bg`: frost+dark `composer_sidebar_tint`; frost+light `glass_overlay`; else `input_glass_bg` (popover.rs:298-308).
- Blur: frosted, radius 12, MENU_BLUR 16 (popover.rs:466-467; ui/src/frost.rs:20).
- Open motion: MENU_IN 140ms EASE, opacity 0.3 to 1, top -2 to 0 (popover.rs:485-487; ui/src/motion.rs:572, 774-782).
- Close motion: none, `closing` is always `None` at this call site, card unmounts at once (composer.rs:10241).

### List and rows
- List: `max_h` 310, flex col, gap 2 (MENU_GAP), px 4; host bleeds `mx -4` so rail reaches the card edge (popover.rs:337-339, 344-350, 358-372).
- Edge fade: 12px top and bottom, only when overflowing (popover.rs:374-380).
- Row height: no constant. `menu_row`: flex row, gap 10, px 8, py 6, radius 7 (12-1-4), text 13 rem (popover.rs:295, 906-916).
- Rows visible: no row cap; derived from the 310px list budget. All filtered rows are built (slash.rs:670-734).
- Selected row: bg `card_selected_bg` (dark `wash(0.11)`, light `wash(0.06)`), text `theme.text` (popover.rs:917-919; ui/src/theme.rs:1884-1887).
- Other rows: hover blend HOVER_FADE 150ms, text `text` .9 to 1, bg wash 0 to selected (popover.rs:921-936; motion.rs:625).
- Anatomy (`completion_row_content`, popover.rs:384-423): 16px icon slot, gap 8, label `flex_none` max 55% truncate 13 rem MEDIUM `theme.text`, detail flex 1 truncate 12.5 rem `text_muted`. Empty detail: label takes the rest.
- Icon: `COMMAND` for `/`, `MAGIC_STICK_3` for `$`, 16px, `text_muted` (slash.rs:709-716).
- Name: `/{name}` for commands, `skill_display_name` for skills (slash.rs:678-683).
- Detail: `invocation_detail`: `{description} · <{hint}>`, `<{hint}>` when description empty, else description (proto/src/command_catalog.rs:145-151).

### Scrollbar rail (slash.rs:737-745; popover.rs:1465-1477, 1833-1870, 1948-2001)
- Sibling of the scroller, absolute, right 0, top 0, bottom 0, hit strip 10 wide.
- Thumb right 2, width 3 at rest, 5 hovered or dragged, min height 24, track inset 4, radius width/2.
- Color `text_faint` .5, .68 active, .85 thumb hover.
- Stays 1400ms after the last scroll, then fades 260ms.
- `None` while hidden or the content fits. Press and drag scroll.

### States
- Loading: only when `loading && no cached rows`: `skeleton_rows` count 3 (slash.rs:645-652). Each 28 high, radius 6, gap 6, py 4, `ink(0.04)`, opacity `0.35 + 0.4*pulse_wave`, stagger .08, period ZERON_PULSE 2400ms (popover.rs:1375-1397; motion.rs:634).
- Empty: when nothing filtered and no error: px 12, py 10, 12 rem, `text_muted` (slash.rs:653-668). `catalog_empty_message` (command_catalog.rs:415-430):
  - catalog empty, `$`, supported: "No skills available for this project"
  - catalog empty, `$`, unsupported: "This agent does not advertise skills"
  - catalog empty, `/`, skills in slash: "No commands or skills available"
  - catalog empty, `/`, separate: "No slash commands available in this integration"
  - no match, `$`: "No matching skills"
  - no match, `/`, skills in slash: "No matching commands or skills"
  - no match, `/`, separate: "No matching commands"
- Error line: top of the card, above rows, px 12, py 10, 12 rem `danger_muted` (slash.rs:635-644). Rows still render for a partial failure (command_catalog.rs:380-389). Strings (command_catalog.rs:401-413; slash.rs:167-176):
  - unknown method, `$`: "Skills require an updated engine on the selected device. Restart that device’s Zeron after updating."
  - unknown method, `/`: "Commands require an updated engine on the selected device. Restart that device’s Zeron after updating."
  - transport or closed: "The session's device is unreachable"
  - other, `$`: "Couldn't load this agent's skills"
  - other, `/`: "Couldn't load this agent's commands"
  - no engine: "Agent command discovery requires a connection" (slash.rs:346)
- A closed menu with an error drops that cached catalog so reopening retries (slash.rs:555-558).

### Trigger token (composer.rs:6856-6896, 7003-7017)
- Starts after whitespace or `( [ { >`, or at text start.
- Query graphemes: alphanumeric or `- _ : .`. A following `/` cancels it (path).
- `$`: only when `preferences.dollar`; query may not start with a digit or uppercase.
- `include_skills = skill || !separate_from_slash`; `commands_allowed = token && !skill`.
- `/` menu with separate skills: `rows.retain(prefix == '/')` (slash.rs:144-146).
- `$` menu: `ListCommands` skipped (slash.rs:121-123); `ListSkills` still called from `/` to exclude skill aliases (slash.rs:133-141; command_catalog.rs:320-329).

### Fetch and prefetch
- `ListCommands` and `ListSkills` params: `{ harness, chatId | spaceId, targetDeviceId, cwd?, path? }` (composer.rs:9527-9593; engine/src/rpc.rs:1838-1854; rpc/src/lib.rs:125-126).
- Replies: `Vec<SlashCommand>` and `Option<Vec<Skill>>` (slash.rs:128, 139).
- `SlashCommand { name, description, inputHint?, kind: "builtIn"|"skill" }` (proto/src/agent.rs:1409-1428).
- `Skill { name, path, description, enabled, command?: { name, harness } }` (proto/src/invocation.rs:41-56).
- Each open refetches; cached rows stay shown meanwhile (slash.rs:308, 336-355).
- Filter is local per keystroke: prefix matches first, then substring, stable, case-insensitive (proto/src/view.rs:1446-1471).
- Disabled skill paths are removed (slash.rs:504-516). First row is active on every refilter, scroll resets to top (slash.rs:522-524).
- Warm prefetch: while no token is open and the catalog identity changed, waits PREFETCH_DELAY 400ms, then fetches both `/` and `$`, stores per context; failures ignored; so the first trigger opens on rows (slash.rs:22, 402-487). Called on every composer render and on picker change (composer.rs:7510, 10263).

### Catalog, in order (empty query)
- `with_zeron_commands` (command_catalog.rs:78-93): keep only `kind == builtIn`; insert `computer-use` at 0; `compact` at 0 unless advertised; `btw` at 0 unless advertised; Claude Code appends terminal-only rows.
- Result: btw, compact, computer-use, the harness's built-ins in its order, Claude terminal-only rows (derived; test command_catalog.rs:644-656).
- `with_workspace_commands` appends Zeron's own (command_catalog.rs:266-290). On Claude Code, terminal-only rows then sort after everything (slash.rs:517-521).

| Row | Description | Hint | Condition |
|---|---|---|---|
| /btw | Side chat: ask about this chat without touching it | `<prompt>` | unless advertised (:62-73) |
| /compact | Free up context by summarizing the conversation | `<focus>` | unless advertised (:10-23) |
| /computer-use | Use Zeron Computer for this request only | `<request>` | ClaudeCode, Codex, Devin, Grok, Hermes; replaces a native one (:27-57) |
| /model | Zeron: choose agent, model, and reasoning | none | always (:238-243) |
| /new | Zeron: start a new conversation | none | always (:244) |
| /resume | Zeron: search and open conversations | none | always (:245-250) |
| /settings | Zeron: open settings | none | always (:251) |
| /diff | Zeron: open changes | none | in a chat (:252) |
| /files | Zeron: open project files | none | in a chat (:253) |
| /terminal | Zeron: open a terminal | none | in a chat (:254) |
| /rename | Zeron: rename this conversation | none | in a chat (:255-260) |
| /stop | Zeron: stop the active run | none | in a chat (:261) |

- `zeron:name` rule: a workspace name already taken by a provider row becomes `zeron:{name}`, repeated while taken (`zeron:zeron:model`) (command_catalog.rs:277-280; test :740-743).
- Task composer scope: only entries that insert text; no workspace, Zeron-owned, terminal-only or SESSION_COMMANDS rows (slash.rs:181-184; command_catalog.rs:155-202).

### What a pick or send does
- Workspace commands run on pick: remove only the token, keep draft and attachments, clear the failure, emit `WorkspaceCommand` (composer.rs:9856-9858, 10623-10638). Also on submit when the whole text is exactly that command with no argument (composer.rs:10710-10720; command_catalog.rs:292-301).
- Handlers (ui/src/shell.rs:19968-19987):
  - /model `open_model_menu`
  - /new `open_new_session(None)`
  - /resume `toggle_command_palette`
  - /settings `open_last_settings`
  - /diff `focus_changes`
  - /files `add_files_surface`
  - /terminal `terminal_on_chat_route(false)`
  - /rename `open_rename_chat`
  - /stop `interrupt_selected` (see 8)
- /compact, /btw, /sidechat, /computer-use insert plain `/name` text, no chip; send intercepts them (slash.rs:582-583; command_catalog.rs:115-123).
- /compact on send: clears input, `request_compaction` calls `CompactChat { chatId, targetDeviceId, focus? }` (composer.rs:10978-10982, 10028-10050, 10066; rpc/src/lib.rs:135). Refused with a failure chip:
  - "Compaction in progress"
  - "Wait for the current turn to finish"
  - "{Harness} does not support compaction"
  - "Start a chat before compacting its context."
  (composer.rs:9980-9988, 10041; proto/src/app_commands.rs:115)
- /btw and /sidechat on send: clears input, `request_sidechat(prompt, true)`, no turn on this chat (composer.rs:11000-11005). Draft refusal: "Start a chat before opening a sidechat." (app_commands.rs:116).
- /computer-use on send: empty request gives "Add a request after /computer-use." Local macOS host calls `GET_COMPUTER_SETTINGS` with a 5s deadline; missing grants emit `OpenComputerSetup` and keep the draft (composer.rs:10835-10852, 10890-10933).
- `/config` picked alone on Claude Code: clears input, opens the config panel (composer.rs:9861-9874).
- `/compact` blocked row: stays listed, description replaced by "{Harness} does not support compaction" (proto/src/command_catalog.rs:141-143), opacity .45; pick is a no-op (slash.rs:684-701; composer.rs:9853-9855). Reason source: `compaction_cache[harness] == None` (composer.rs:9960-9964).
- Terminal-only rows: Claude Code only, opacity .55, tag "Terminal": px 6, radius 4, bg `ink(0.06)`, 10.5 rem `text_muted`, trailing (slash.rs:696, 702, 720-731). Description "Runs only in Claude Code's terminal"; names in app_commands.rs:30-60 (29 names), minus any Zeron-owned name such as `resume` (command_catalog.rs:95-112). Sending one goes to `run_claude_card` as `ClaudeCardCommand::TerminalOnly` (composer.rs:10992-10996; app_commands.rs:84-86).
- Other picks become a chip:
  - Insertion: `[/name](zeron-invoke:<hex of JSON Invocation>)` (proto/src/invocation.rs:6, 90-95). When the device lacks `composer-references-v1`, commands insert plain `/name`, skills stay links (command_catalog.rs:204-210; composer.rs:10530-10536).
  - Chip kinds: `/` is `ChipKind::Command`, `$` is `ChipKind::Skill` (composer.rs:1737-1740), `is_invocation` true (composer.rs:1290-1292).
  - Display: NBSP + prefix + name with NBSP for spaces + NBSP, except a compact skill (composer.rs:1817-1825).
  - Delivered text: `invocation_prompt` turns the link back into `/name`, or `[$name](path)` / bare name for skills (invocation.rs:98-118, 257-270).
  - Over a length limit: refused with toast "No room for that reference here. Links count toward the length limit." (composer.rs:2081-2100).

## 2. At menu

### Token and search
- Same surface and rail as slash ("file-mention-popup", composer.rs:14528-14534).
- Token: `@` after whitespace, `( [ { >` or text start, no second `@` (composer.rs:6775-6819). `@task ` prefix scopes to tasks and may contain spaces (composer.rs:6821-6852).
- Search: `SearchFiles` debounced 80ms, one retry after 250ms on transport or closed (mentions.rs:212-227).
- Params: `{ query, chatId | spaceId, path? }` plus `targetDeviceId`, `cwd` (engine/src/rpc.rs:662-672; composer.rs:9527-9556). Query max 256 chars; 6s timeout (rpc.rs:104, 7007).
- Reply: `Vec<FileSearchMatch { path, isDir }>` (proto/src/entities.rs:1646-1651). Unsafe paths dropped (mentions.rs:238).
- Stale rows stay until the new reply when refining (mentions.rs:130-140).

### Order and limits
- Threads, up to 6, heading "Threads" when any (mentions.rs:429; proto/src/chat_mentions.rs:142). Same device, excludes the open chat and drafts, same project first (chat_mentions.rs:170-188).
- Tasks, heading "Tasks" when any (mentions.rs:550): idle query 5, typed or scoped 8; open first, then done (composer.rs:7114-7115, 7134-7143).
- Files, heading "Files" only when threads or tasks exist (mentions.rs:692). Staged attachments pinned first (:696), then results, 8 max in total; an empty query in a chat lists the chat's featured paths first, inside that 8 (engine/src/repos.rs:43, 2329-2370; engine/src/rpc.rs:7014-7019).
- Heading: px 8, pb 4, pt 6, 10 rem MEDIUM `text_muted`, uppercase with hair spaces (popover.rs:964-989).

### Rows
- Thread (mentions.rs:507-548): gap 8. Harness marks 14; title flex 1 truncate 13px `text`; badge; project `max_w` 160, 12.5px `text_muted`.
- Thread badge: gap 4, 10 rem MEDIUM status color. Labels Working, Input, Failed, Done, none when idle (chat_mentions.rs:192-200). Glyph: ring mark, or spinner (2.0), or check 11, or dot 6 (mentions.rs:459-505).
- Task (:588-643): status icon 14 column color; title 13px, muted when already added; meta `max_w` 180, 12.5px: "added", or project ("No project") + "· {status}" colored (status omitted for ToDo). Accepting an already added task does nothing (:355-357).
- Attachment (:699-733): 16px image radius 3 or file icon; detail "Attached image" / "Attached file". Match ignores case and spaces (:319-331).
- File (:736-766): file icon 16, name, directory as detail.
- Scoped header (`@task `) (:769-791): px 8, pt 4, pb 6, gap 8, 12 rem `text_muted`: pill `@task`, "Tasks only", right 11 rem `text_faint`: `Delete "task " to search everything`.
- Pill: px 6, py 1, radius 5, accent .16 bg, accent text, mono 11.5 rem (composer.rs:7048-7059).
- Footer when not scoped and tasks exist (:807-825): `border_t`, mt 4, px 8, pt 6, pb 2, gap 6, 11 rem `text_faint`: pill + "searches only tasks".

### States (below the list) (mentions.rs:646-691, 806)
- Skeleton while searching with no file or attachment rows: 1 row if threads or tasks exist, else 3.
- Error (12 rem `danger_muted`), hidden when attachments match (composer.rs:7157-7167):
  - unknown method: "The session's device runs an older zeron — update it to search its files"
  - transport or closed: "The session's device is unreachable"
  - other: "File search failed"
- Empty (only if no thread or task, 12 rem `text_muted`):
  - scoped: "No matching tasks"
  - empty query: "No files available"
  - otherwise: "No matching files, threads or tasks"

### Keys (shared by slash, at, dollar)
- Up/Down step with wrap (mentions.rs:275-287; slash.rs:528-536; popover.rs:229-245), scrolling the active row into view; only when a row is active (composer.rs:4065-4087). With no active row they go to prompt history or caret.
- Enter, Cmd/Ctrl+Enter, Tab accept when a row is active (composer.rs:4456-4491, 2185-2191). With no row, Enter submits, Tab indents or propagates.
- Esc dismisses, stops propagation (composer.rs:4580-4583, 7548-7554).
- Shift+Tab does not toggle plan or outdent while a menu is open (composer.rs:4493-4497, 13847-13853).
- Click accepts (mentions.rs:511; slash.rs:703-706).

### Self mention
- `@` list excludes the open thread (chat_mentions.rs:173).
- Drop of a sidebar row or tab on the composer: failure chip "This is the open thread; it can't mention itself." (composer.rs:8536-8550).

## 3. Dollar menu
- Same component as slash (`SlashMenu`), `skill = true` (composer.rs:7008-7016; slash.rs:285-286).
- Gating: `crate::settings::current(cx).skill_completion(harness or Codex)`: `dollar` enables the trigger, `separate_from_slash` decides whether `/` also lists skills (slash.rs:283-286; composer.rs:7008-7013). Disabled means `$` stays plain text.
- Rows: enabled, valid skills only (command_catalog.rs:309-319, 340-342). Detail is description, or `{description} — {path}` when not a native identity (:346-350).
- Display name (`skill_display_name`, :126-139): text after the last `:`, split on `-`, `_`, whitespace, drop empties, first letter upper and rest lower, joined by a space. `maestro:code-review` gives `Code Review` (derived).

## 4. Click outside, Esc, placement
- Press outside the card: `on_mouse_down_out` dismisses (slash.rs:634; mentions.rs:419).
- That press does not reach content behind: a bubble-phase guard stops it; the following click reaches it normally (popover.rs:451-465).
- Press inside the card keeps focus on the input (slash.rs:628-633; mentions.rs:413-418).
- Dismiss stores token range and text; moving the caret inside stays closed, any edit reopens (slash.rs:296-304, 538-547; mentions.rs:109-122; composer.rs:7043-7045).
- A non-empty selection or IME marking closes both menus without memory (composer.rs:9764-9771).
- Esc with an open menu outranks cancelling a queue edit (composer.rs:13857-13870).
- Placement: anchored to the pill's top edge and grows upward only, so it cannot cover typed text in the pill. It covers the trays, the corner row and Side chat tab (composer.rs:13812-13827), notices and transcript above. No flip and no window clamp in the code; only `max_h` 320 (popover.rs:757-778, 355).

## 5. Queue tray (ui/src/queue.rs)

### Geometry
- Wrapper: `mx` 16 (QUEUE_SIDE_INSET), `mb -(8+18) = -26`, tucked under the pill by 18 (QUEUE_COMPOSER_OVERLAP) (composer.rs:101, 104, 13834-13839).
- Surface (queue.rs:288-310): top corners radius 16, border 1 `theme.border`, px 4, pt 4, pb 22 (18+4), `shadow_lg` when not frost; bg frost+dark `composer_sidebar_tint`, else `input_glass_bg`; frosted blur 16 (:509). Stops occluding during a drag so drops reach the conversation.
- List: `max_h` 30% of viewport height, scrolls, gap 4, edge fade 24 (Theme::TRANSCRIPT_FADE_BAND) (:318-337, 450; theme.rs:830).
- Row: height 32, slot 36, px 4, radius 11, gap 8 (4 when composer width < 520) (:79-98, 683-694; composer.rs:8055-8061).
- Row states: editing bg `ink(0.06)`; hover `ink(0.04)`; removing opacity .55 (:695-699).
- Marker: 14x22, radius 4, `QUEUE_DRAG_HANDLE` 13 `text_muted` .5; opacity .35 when blocked; blank 14 slot while editing (:662-679, 716-719).
- Text: 12.5px, `text` .9, line 16 (20 with chips), truncate; chips as in the transcript (:722-736, 248-259).
- Trailing order: Remove, Edit, primary, gap 3 (:834-845). Icon buttons 24, radius 7, opacity .72, hover 1 with `ink(0.07)`, disabled .45, icon 13 (:96-101, 1163-1215).
- Primary: width 72, or 24 when compact; 11.5px `text_muted`; hover `ink(0.07)`, `text`; disabled .45. Compact shows `QUEUE_SEND` icon instead of a word (:1218-1295).
- Tooltip: delay 350ms; px 8, py 5, radius 6, border, `surface_bg`, 10.5px `text_muted`, frosted (:54-73, 1207, 1268).

### Primary action (queue.rs:123-136, 580-586)
- Available only if no delivery gate, not being removed, and host supports `message-queue-actions-v1` (proto/src/workspace.rs:12).
- Attachments present: Send now.
- Else `supports_steering && steering_mode == StepBoundary`: Steer (ui/src/pickers.rs:2453-2457).
- Else: Send next.
- Unavailable: label "Send now" disabled, tooltip "Waiting for provider capabilities" (:586, 1227-1231).
- Labels (:1288-1292): "Steer", "Send next", "Send now".
- Tooltips (:112-118): "Steer (keep current work running)", "Send at the next turn (this agent cannot steer mid-turn)", "Send now (interrupt)".
- Calls (:1486-1494): Steer and Send next call `SteerQueuedMessageNow`; Send now calls `SendQueuedMessageNow`.
- Params `{ id, chatId, targetDeviceId }`, reply `{ sent }` (:1487-1493, 2071-2076; rpc/src/lib.rs:258-261; engine/src/rpc.rs:417-426).

### Cmd/Ctrl+Enter
- Empty composer: activates `items.last()`, the most recently queued, with the same rule (queue.rs:147-149, 1500-1532; composer.rs:10802-10809). No-op while editing, or if blocked.
- With content it is an ordinary submit that inverts the follow-up setting under Enter-send (composer.rs:10803-10808, 745-753).
- Key hint: on the last row, primary label becomes "⌘ Enter" / "Ctrl Enter", compact "⌘↵" / "⌃↵" (queue.rs:138-145, 1269-1280; ui/src/settings/shortcuts.rs:844-846). Shown while the primary modifier alone is held on the Chat route, no overlay, not editing, pickers closed, composer empty, action available (shell.rs:10145-10147; ui/src/settings.rs:2692-2694; composer.rs:13779-13786).

### Drag reorder
- Whole row is the drag handle; disabled while editing, blocked or removing (:704-715).
- Ghost: invisible `QueueGhost` (empty) (:200-208, 712).
- Lifted copy: absolute, follows pointer, top clamped to `0..(count-1)*36`, frosted radius 11 blur 16, `surface_bg`, `shadow_md`, `wash(0.06)` (:196-198, 404-447). Origin slot opacity 0 (:851-854).
- Others: slide by ±36 over TAB_SLIDE 150ms EASE_OUT; reduced motion jumps (:160-172, 855-870; motion.rs:593).
- Drop target: the whole panel including padding (:469-503). Release outside cancels (:504-507, 373-377).
- `move_queued`: optimistic local remove and insert, then `MoveQueuedMessage { id, toIndex, chatId }`, reply `{ changed }`, sent to the local engine (no `targetDeviceId`) (:29-39, 1343-1370). Error chip "Couldn't reorder the queue: {err}"; not acknowledged refreshes the queue silently (:2096-2133).
- Keyboard reorder: none (see top).

### Thumbnails (queue.rs:757-796, 1042-1159; composer.rs:8055-8061)
- Limit 2, 1 when composer width < 520. Attachments shown as chips get no tile.
- Frame 40x28, radius 5, border `hairline(0.1)`, bg `ink(0.035)`; image 38x26, radius 4, cover; hover and focus border accent.
- Non-image: file icon 16. Loading or failed: `QUEUE_PAPERCLIP` 14.
- Click opens full preview; failure text "Could not load the image. Try opening it again." (:1032-1035).
- Tooltip is the file name or "{app} Appshot" (:263-276).
- `pending://` retried after 3s (:75, 965-972).
- "+N": 24x24, radius 7, bg `ink(0.06)`, 11px `text_muted`, text `+{n}`; tooltip `{n} more: a · b` (:279-282); aria `{tooltip}; edit message to view all` (:786).
- Attachment-only rows read "See the attached image(s)." / "See the attached file(s)." (proto/src/attachment_mentions.rs:129-131; queue.rs:220-243).

### Edit
- Button label "Edit" (`PEN`) (:553-563). Refused while another edit, sending, or wizard is active (:1536-1542; composer.rs:8021-8023).
- `BeginQueuedMessageEdit { chatId, id, editorDeviceId, editorInstanceId, targetDeviceId }` (:1573-1579; engine/src/rpc.rs:430-435).
- Reply, tag `outcome`, camelCase: `acquired { leaseId, text, attachments, baseTextHash, expiresAtMs }`, `locked { ownerDeviceId, expiresAtMs }`, `missing` (engine/src/doc_host.rs:568-587).
- Acquired: draft set aside, composer holds the message, focus input (:1730-1751). Row shows "Editing in composer", 12.5px `text_muted`, buttons "Save to queue" (`QUEUE_CHECK`) and "Cancel" (`QUEUE_CLOSE`), gap 3 (:603-624, 808-833). Enter saves, Esc cancels (:1765-1795; composer.rs:10695, 13860-13870).
- Renew every 20s: `RenewQueuedMessageEdit { chatId, id, leaseId, targetDeviceId }`, reply `renewed { expiresAtMs } | lost | missing`; lease is 60s (:1957-1993; doc_host.rs:595-599).
- Save or Cancel: `FinishQueuedMessageEdit { chatId, id, leaseId, action: commit|cancel|discard|releaseUnchanged, text?, expectedTextHash?, attachments?, targetDeviceId }`, 30s timeout (:1860-1868, 1901-1904; rpc.rs:447-467). Empty composer sends `discard` (:1779-1780).
- Reply: `committed | cancelled | discarded | released | conflict { currentText } | lost | missing` (doc_host.rs:615-623).
- While finishing: row text "Saving…" (:815-819), buttons disabled, input read-only (:1869-1874).
- Failure chips:
  - "The chat host does not support safe queue removal" (:1397, remove path)
  - "Update the chat host to edit queued messages safely" (:1561)
  - "Couldn't load the queued attachments or Appshot context. Check the connection and update the chat host." (:1633)
  - "The chat host returned an invalid edit lease" (:1647, 1655)
  - "That queued message is being edited on another device" (:1708)
  - "That queued message is no longer available" (:1712)
  - "Connect to the chat host to edit this message" (:1717)
  - "The edit lease was lost; your text is still in the editor" (:1844)
  - "This message changed on another device; your edit was kept locally" (:1917)
  - "The queued message was removed; your edit was kept locally" (:1922)
  - "The edit lease changed; your text is still in the editor" (:1927)
  - "Couldn't reach the chat host; your edit is still in the editor" (:1934)
  - "Edit protection expired; review this message before sending" (:1978)
  - `linked_elsewhere_message`: "{name} is too large to send to another device ({n} MB max)." (:1852; ui/src/attachments.rs:436-441)

### Gated rows (queue.rs:539-549; crates/doc/src/queue.rs:78-93)
- `Editing` by another client: text "Editing on {owner_device_id}" (the id, literal).
- `ReviewRequired`: text "Needs review".
- Gated rows: primary disabled, drag off. Edit stays enabled, since it depends only on `being_removed` (:558).

### Row sublabels
- Thread sender: "from {titles} · held for turn end", 11px accent, line 13, `CHAT_ROUND_LINE` 11 (:628-640, 737-755; proto/src/transcript.rs:141-162).
- Compaction: "Sends after compaction · {m}:{ss} left", else "Sends after compaction", 11px `text_muted`, trailing the text (:642-659, 798-806). Countdown = median past compaction duration minus elapsed since the classifier entry (:2142-2170). Shown while `chat_compacting` (ui/src/state.rs:3876-3879).

### Remove
- Label "Remove", `TRASH_BIN_MINIMALISTIC`; while pending "Removing…", disabled (:565-579). Not optimistic: row stays inert at .55 until the host answers (:1372-1461).
- `RemoveQueuedMessage { chatId, id, targetDeviceId }`, reply `{ removed }` (:1408-1416; engine/src/rpc.rs:5647-5654).
- Failures:
  - unsupported host: "The chat host does not support safe queue removal" (:1397)
  - `removed: false`: "That message had already left the queue" (:1440)
  - error: "Couldn't remove the message" (:1449)
- Removal during edit releases the edit first (:1401-1403).

### Steer notice
- Caption, `mx` 8, `mt` 6, 11px, line 14, `text_faint`: "This agent can't be steered mid-turn. Your message will be queued and sent when the current turn finishes." (proto/src/agent.rs:689-696; composer.rs:13747-13763).
- Shown when send button mode is Queue, follow-up setting is Steer, and `resolved_steering_mode == TurnBoundary`.

### Optimism and data
- Adding: not optimistic. `QueueMessage` is awaited, no echo, no local insert (composer.rs:757-759, 11320, 11718-11749). Row arrives via `WatchQueue { chatId }`, stream `{ items: QueuedMessage[] }` (rpc/src/lib.rs:240-242; state.rs:2944, 5778). Input is cleared at send start (composer.rs:11368).
- `QueueMessage { chatId, text, attachments, holdForTurnEnd: true, steerNow }`, reply `{ id }` (composer.rs:11732-11738; engine/src/rpc.rs:400-413). Errors: "Send failed: {e}", "Send failed: queue did not return an id" (composer.rs:11743, 11748).
- Steer and Send now: row not removed locally; `begin_pending_send` until reply; the row leaves by watch (queue.rs:1463-1465, 2053-2069, 2083-2095). Error chip "Couldn't send that message: {err}", row scoped, auto-clears when the row leaves (:2124-2129; composer.rs:8356-8387).
- Unsupported host for any host-routed action: "The chat host does not support queue actions" (:2048-2051).
- Non-acknowledged reply: silent refresh (:2096-2113).
- `UpdateQueuedMessage { chatId, id, text }`, reply `{ changed }`, empty deletes (rpc/src/lib.rs:245-247).
- `QueuedMessage`: id, text, attachments, holdForTurnEnd, issuedBy, issuedAt, editedAt?, deliveryGate?, fromChatId?, ... (crates/doc/src/queue.rs:26-56).

### Motion on add and remove
- Panel mount: `fade_quick("composer-queue")`, FADE_QUICK 150ms opacity (composer.rs:13831-13833; motion.rs:567, 751-756).
- Individual rows: no add or remove animation; rows appear and vanish with the watch frame (queue.rs:448-467).

## 6. Todo panel (ui/src/todo_panel.rs)

### Source and placement
- Latest `ToolCall::Todo` in assistant parts of the bound chat; empty list clears it (:41-55). Cached by chat, revision, length (:239-258).
- Surface: `queue_panel_surface`; wrapper `mx` 16, or 32 above a queue, `mb -26`; stacks above the queue (:310-311, 355-366; composer.rs:13793, 13828-13830).
- Mount fades FADE_QUICK 150ms ("composer-todo").

### Header (:378-484)
- Toggle: flex 1, height 32, px 8, radius 11, gap 8, hover `element_hover`, tooltip and aria "Collapse todo list" / "Expand todo list", delay 350ms.
- Icon 14: `CHECKLIST` `text_muted`, or `CHECK` `success` when finished.
- "Todo" 12.5px MEDIUM `text`, then `{done}/{total}` `text_faint`, gap 6.
- Collapsed only: headline truncate; finished "All done" `text_faint`, else the in-progress item, else the first unfinished, `text_muted` (:394-400, 462-474; :91-98).
- Chevron 13 `text_muted` .7: `ALT_ARROW_DOWN` when expanded, `ALT_ARROW_UP` when collapsed.

### Expand and collapse (:194-214)
- Default: open while work remains, collapsed once finished, even during a later turn.
- Toggle stores an explicit choice and bumps `epoch`.
- Rows fade FADE_QUICK 150ms replayed by epoch; no height animation (:338-350).
- Rows area: `mt` 2, `pb` 6, `max_h` 30% viewport, scrolls, edge fade 24 (:325-344).

### Self tidy (:198-203)
- `settled = finished && !live`. On the transition into settled, the explicit choice is dropped once; a later manual expand holds.

### Dismiss
- Button: 24x24, radius 5, hover `element_hover`, `CLOSE` 11 `text_muted` .8, tooltip "Dismiss", aria "Dismiss todo list", gap 2 from toggle (:488-524). Shown when `!live`, finished or not (:308).
- Persistence: in memory only, per chat map, app run only (:177-192).
- Key: hash of each item's text and status (`signature`, :168-175). Hidden while `dismissed == signature(items)`; any different list brings it back (:223-232, 299-301).

### Fold (:32-33, 105-114, 137-164, 530-592)
- Lists longer than 6 fold to 3 around the headline item (one before, one after, clamped); no headline means the end of the list.
- Fold rows: "{n} earlier" at the top, "{n} later" at the bottom; revealed items appear in place, click again hides.
- Fold row: height 24, px 8, radius 6, gap 8, hover `element_hover`, glyph 12 `text_faint` in a 14 slot, text 11.5px `text_faint`.
- Arrow: up for hidden earlier or revealed later, else down.
- Aria `{Show|Hide} {n} {earlier|later} items`.

### Row and glyphs (:597-683)
- Row: `min_h` 26, px 8, py 4, gap 8, glyph slot 14x17, text 12.5px line 17, wraps.
- Completed: `text_faint`, normal weight; `CHECK` 12 `success`.
- In progress: `text`, MEDIUM. Live: `mini_glyph_spinner` 2.5 `theme.glyph`. Idle: still ring 10, border accent, 4px accent dot.
- Pending: `text_muted`; ring 10, border `text_faint` .7.

## 7. Notices

### Order, top to bottom (composer.rs:13574-13841)
1. Failure chip (:13583)
2. Compaction label (:13607), `mx` 8, `mt` 6, 12 rem `text_muted`, spinner + rolling text "Compacting" or a checking title (ui/src/transcript/compaction_card.rs:153-165)
3. Resume compaction card "Resume with less context", body "{tokens} tokens from {idle} ago · cache expired", buttons "Compact", "Keep full history" (:13634-13674; proto/src/compaction.rs:9, 31-37)
4. Effort hint "Desktop actions are faster at Medium effort", "Use Medium", "Dismiss tip" (:13675-13718)
5. Link caption, fades in, `mx` 8, `mt` 6, 11px line 14 `text_faint`, glyph (:13719-13742). Strings (:791-813):
   - "Offline — messages will send when you're back online."
   - "Reconnecting — messages will send once the connection recovers."
   - "Can't reach {host} — messages will send when it's reachable."
   - "Offline"
   - "Reconnecting…"
   - "Syncing…"
6. Steer-queues caption (:13753-13763)
7. Corner row and Side chat tab (:13812-13827)
8. Todo tray, queue tray (:13828-13841)
9. Pill. The limit notice is inside the pill, first child, above PR chips, comment chips, Appshot strip, attachment strip, input (expanded :14322-14326, compact :14401-14405).

Container: gap 8, px 16, pb 16 unless PR chat (:13574-13582). While a wizard is active, render returns after item 6 (:13765-13774).

### Failure chip (composer.rs:13583-13606; ui/src/notice.rs:32-154)
- One slot, last writer wins. Scoped by `failure_key` to a chat, or global when `None` (composer.rs:8341-8347).
- Amber "Warning" only when message is exactly "Engine not connected"; otherwise red "Error".
- `mx` 4, `mt` 6, radius 12, px 12, py 8, gap 6, border accent .16, bg accent .05, text 12 rem line 16 in muted accent .9, wraps.
- Header: `DANGER_TRIANGLE` 14, gap 8, label MEDIUM, copy button 20 radius 6 pinned right, `COPY` 12, tooltip "Copy message", hover accent .12. Copy does not dismiss.
- Click anywhere else dismisses.

### Limit notice (ui/src/composer/limit_notice.rs)
- Data: `state.limit_resume(chat)` finds the row across `limit_resumes[device]` (ui/src/state.rs:2199-2207), fed by `WatchLimitResumes { targetDeviceId }`, a stream of `LimitResumes` (ui/src/shell/harness_updates.rs:1072-1090; rpc/src/lib.rs:589).
- Types (proto/src/agent.rs:381-436):
  - `LimitResumes { autoResume, chats: LimitResume[] }`
  - `LimitResume { chatId, resetsAt?, auto, offer? }`
  - `LimitOffer { to?: RouteTarget, preselect: "switch"|"wait", actAt? }`
  - `RouteTarget { harness, model?, reasoning? }` (proto/src/entities.rs:419-425)
- Absent for side chats (:97-99).
- Box: height 38; wrapper pt 8, px 8; adds 46 to the pill (:10-11, 105-111, 257-263). pl 10, pr 6, gap 8, radius 10, 12.5 rem `text`, role Status (:202-223).
- Name: harness display name, else "The agent" (:124).
- Window: first usage window with `usedFraction >= 1.0`, Session "5-hour", Week "weekly", Day "daily", else omitted (:78-93; proto/src/account_usage.rs:208-215).
- Reset format (ui/src/route_badge.rs:67-71; ui/src/settings/accounts.rs:113-124): under 22h `%-I:%M %p` ("4:10 PM"), under 7 days `%a` ("Mon"), else `%b %-d`. A value with `:` is prefixed "at " (:29-35).
- Waiting state (auto armed and reset upcoming): `CLOCK_CIRCLE` 14 `text_muted`, bg `ink(0.05)`, text "Waiting for the {name} reset {at}." (:36-43, 197-201, 217-229).
- Limited state: `DANGER_TRIANGLE` 14 `danger`, bg `danger` .1. Lead "{name} {window} limit reached." or "{name} usage limit reached." in `danger` SEMIBOLD, then "Resets {at}." or "Reset time unknown." A past reset counts as unknown (:28, 44-57, 241-250). Truncates to one line.
- Buttons: height 26, px 12, radius 13, MEDIUM; primary bg `text`, `on_solid`, hover .9; secondary `text` .85, hover `ink(0.06)` (ui/src/limit_card.rs:63-94).
- Switch (shown when not waiting, or an offer target exists; primary only when not waiting): label "Switch to {model}" (model label, or harness name) or "Switch model". Target present: `ResolveLimitOffer { chatId, choice: "switch", targetDeviceId }`. Otherwise `open_model_menu` (:134-167).
- Wait for reset (limited state, reset known and upcoming): if offer, `ResolveLimitOffer` with `"wait"`; if not auto, `SetLimitResume { chatId, auto: true, targetDeviceId }` (:168-189).
- Cancel (waiting state): `SetLimitResume { chatId, auto: false, targetDeviceId }` (:190-196).
- Replies: `{ changed }` for both (engine/src/rpc.rs:212-215, 350-353, 4619-4636, 6003-6011). `choice` also accepts `hold` (engine/src/resume_schedule.rs:50-54). Failures only log, no UI (:66-74; limit_card.rs:23-31).
- Separate: `SetAutoResumeLimits { enabled }` returns `LimitResumes` (rpc/src/lib.rs:593). The transcript's own `limit_card` is another surface (limit_card.rs:96-312).

### Cannot-send reasons
Failure chip:
- "Engine not connected" (composer.rs:11007), global
- "Pick an agent before sending." (:11050), PR chat without a harness
- "Update the chat's engine to queue messages during a response." (:11119)
- "Sidechat expired after 24 hours. Create a new sidechat to continue." (:10967)
- "Update the selected device’s Zeron to send file, command, or skill references. Your draft is preserved." (:10541)
- "Add a request after /computer-use." (:10837)
- `linked_elsewhere_message` (:11130)
- "Couldn't stage the attachment locally." (:11440)
- "Couldn't upload the attachment — the device may be offline." (:11482)
- "Couldn't create the side chat." (:11707)
- "Send failed: {e}" (:11743, 11782, 11797)
- Refused attachment batch: messages joined by a space (:8428)

Toast with action: "You're out of Cloud credits. Add credits to send." (:10736-10739; ui/src/cloud.rs:470).

Silent (`send_blocked`, button dimmed, no message) (composer.rs:10579-10595):
- queue edit finishing
- compacting
- out of credits (the send button click still explains; tooltip "Out of Cloud credits", :13225-13238)
- review comment flush pending
- new chat with no runnable agent

Send button tooltips: "Queue message", "Send message" (:13233-13237).

## 8. Steering and Stop

### Steering
- Busy submit: `QueueMessage { ..., steerNow: follow_up_steers(setting, inverted) }` (composer.rs:745-747, 10744-10750, 11732-11738). Host then runs `steer_queued_on_submit`; every refusal leaves the row queued (engine/src/rpc.rs:5566-5568; engine/src/doc_host.rs:4961-4974).
- Row action: `SteerQueuedMessageNow { chatId, id, targetDeviceId }`, reply `{ sent }`. Comment: "Promote one held row without ever interrupting a turn" (doc_host.rs:4976-4982). Behaviour:
  - Turn-boundary agent (`defers_to_turn_end`): row moves ahead of ordinary rows behind earlier steered rows, delivered when the turn ends (:5004-5019, 914-924).
  - Mid-turn steerable: `sessions.steer_with(chat, prompt, attachments, messageId, computerControl)` (:5380-5388). Attachments ride.
  - In flight but not steerable: error "the selected agent cannot accept mid-turn steering" (:5020-5026).
  - Gated row: error "queued message is blocked for editing or review" (:4999-5003).
  - No turn: starts as the next turn (:5032-5035).
- Steering does not stop the turn; sub-agents are untouched (no stop call on this path, :5380-5412).
- Doc command shape: `{ kind: "steer", prompt, messageId? }` (crates/doc/src/commands.rs:38-50).

### Send now
- `SendQueuedMessageNow { chatId, id, targetDeviceId }`, reply `{ sent }`. Takes the row, interrupts; on failure re-inserts at the head (doc_host.rs:4911-4959).
- Stop step is `stop_turn`: "The message replaces the turn, not the agent: its background work keeps running." (:5417-5421).

### Stop
- `QueueCommand { chatId, command: { kind: "interrupt" } }`, `teardown` omitted, so false (composer.rs:843-848, 11989-12012; crates/doc/src/commands.rs:51-54; engine/src/rpc.rs:370-380).
- Failure chip "Stop failed: {err}" (composer.rs:12004). Idempotent per chat (composer.rs:817-819).
- Triggers: Stop button, `/stop`, Esc when `escape_stops_active_agent` on Chat route and the chat is Working or AwaitingInput (shell.rs:3126-3145). Enter never stops (composer.rs:10727-10732).
- Host: `interrupt_and_pause_queue`. Comment: "A plain Stop ends only the turn: background subagents and shells keep running and report back." (doc_host.rs:5225-5226). It sets `queue_paused = true`, so queued rows do not auto-release, cancels held sends and agent compaction (:5240-5243).
- `stop_turn`: driver with `stops_turn_in_place` ends only the turn, runtime parks with subagents and shells running; other drivers, unstarted runs and stops that do not settle in 15s fall back to `terminate` (engine/src/sessions.rs:2663-2669). In that fallback the background work ends too (derived).
- `teardown: true` (Supervisor pause, `task_cancel`) calls `sessions.interrupt`, which is `terminate` (doc_host.rs:5227-5229, 5244-5248; sessions.rs:2629-2632; doc_host_supervisor.rs:1493).
