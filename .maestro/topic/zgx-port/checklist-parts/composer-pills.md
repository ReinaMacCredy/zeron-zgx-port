## Working row, pills, composer, footer

### Working row (under the turn)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Working spinner | crates/ui/src/transcript.rs:10791 | HAVE | apps/zgx/ui/ds/working.luau:73 `status.StatusIcon { kind = "working", size = 16 }`; used at ds/transcript.luau:405 | - | A |
| Rolling flavour word, 21 words including Composing, turns every 7 s | crates/ui/src/transcript.rs:3481 | HAVE | apps/zgx/ui/ds/working.luau:29 `"ds.working.words.composing"`, :43 `ROTATE = 7`, RollText at :74; same 21 words | - | A |
| Elapsed timer, digits roll | crates/ui/src/transcript.rs:10985 | PARTIAL | apps/zgx/ui/ds/working.luau:87 `status.elapsed(seconds())` ticks whole seconds in plain text; digits do not roll | template? | A |
| Live `· N tok/s` on the row | crates/ui/src/transcript.rs:11006 | MISSING | Searched `tok/s`, `tps`, `WatchTokenRate`, `token_rate` in apps/zgx/src and ui/ds, ui/screens: empty. RPC `WatchTokenRate` exists | core? | A |
| "Sending…" bridge before the turn begins | crates/ui/src/transcript.rs:10936 | HAVE | apps/zgx/ui/ds/working.luau:77 `locale.s("ds.working.sending")`; set by screens/chat/composer.luau:773 `waiting = "sending"` | - | A |
| "Queued, will send automatically" word in warning ink while offline | crates/ui/src/transcript.rs:10927 | MISSING | Searched `Queued`, `automatic` in ds/transcript.luau, ds/working.luau, chat.rs waiting states: empty | core? | A |
| "Starting a Cloud machine" and "Waking the Cloud machine" words | crates/ui/src/transcript.rs:10931 | MISSING | Searched `Starting a Cloud`, `Waking`, `cloud` in ds/transcript.luau, ds/working.luau, screens/chat/session.luau: empty. Composer has only own_notice `chat.composer.starting_cloud` before the chat exists | core? | O |
| "Consulting advisor" word | crates/ui/src/transcript.rs:10938 | MISSING | Searched `Consulting`, `consulting` in same files: empty | template? | A |
| Compaction wait row replaces the trailer | crates/ui/src/transcript.rs:10838 | MISSING | Searched `compacting`, `compaction`, `compactPlan` in src/chat.rs, ds/transcript.luau, screens/chat: empty | core? | A |
| "Not delivered, click to retry" row | crates/ui/src/transcript.rs:10833 | HAVE | apps/zgx/ui/ds/transcript.luau:381 `locale.t("ds.transcript.not_delivered")` with on_retry at :394; wired session.luau:265 to `chat.retry` src/chat.rs:335 | - | A |

### Pill row above the composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Pill row itself, stays put, slots left, side chat tab right | crates/ui/src/composer/background.rs:335 | MISSING | Searched `waiting-pill`, `background-agents`, `pill row`, `roster` in ui/ds, ui/screens: empty. zgx has trays behind the pill instead (ds/composer_dock.luau) | template? | A |
| Sub-agent pill, one run: title plus `· state` (title truncates to a floor) | crates/ui/src/composer/background.rs:521 | MISSING | No pill. Subagents appear only as spawn chips and in panel home (screens/panel/home.luau:1050, screens/chat/lanes.luau:87) | core? | A |
| Working pill, many runs: glyph plus `N Working`, plus `· N done` in green | crates/proto/src/background.rs:188 | MISSING | Searched `Working` pill and `agents_label` in ds, screens: only ds/working.luau, the row. No count pill | core? | A |
| Agents glyph: spinning dots while working, fades to settled state | crates/ui/src/composer/background.rs:2157 | MISSING | Nothing draws it; no agents pill | core? | A |
| Reviewer run shown in the agents pill with its suffix | crates/ui/src/composer/background.rs:515 | MISSING | Searched `review_pill`, `StartReview`: empty | core? | B |
| Running pill: `>_` plus `N Running` for shells | crates/ui/src/composer/background.rs:920 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:1048 tray header `ds.composer_dock.running` behind the pill does the job; no pill form, folds in the tray stack | template? | C |
| Sidebar and header running count `● N`, caps at `99+`, pulses | crates/ui/src/running_pill.rs:47 | PARTIAL | apps/zgx/ui/ds/session_row.luau:316 `M.subagents`, `if c > 99 then "99+"`; wired screens/shell/sidebar.luau:463. Pulse not confirmed; Subagents header placement absent | template? | A |
| Pills slide in, ghost slides out on leaving | crates/ui/src/composer/background.rs:308 | MISSING | No pills to animate | template? | A |
| Card floats above the pill row out of flow, open pill shows active | crates/ui/src/composer.rs:13805 | MISSING | ds/composer_dock.luau trays grow the stack in flow; no popover anchored to a pill | template? | A |
| Popover dismiss: outside click, Esc, re-click | crates/ui/src/composer/ask_pill.rs:289 | MISSING | No such popover | template? | A |

### Roster and drill-in

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Roster header `N of M working` or Subagents | crates/proto/src/background.rs:214 | MISSING | Searched `roster`, `of .* working`: empty | core? | A |
| Roster Stop all | crates/ui/src/composer/background.rs:729 | MISSING | ds/composer_dock.luau:1006 Stop all is for shells and its prop is unwired; nothing stops subagent runs | core? | A |
| Roster close button | crates/ui/src/composer/background.rs:739 | MISSING | No roster | template? | A |
| Roster row: glyph, title, indent by depth | crates/ui/src/composer/background.rs:786 | MISSING | Nearest is screens/panel/home.luau:1050 side list; a different surface, no depth | core? | A |
| Roster row: model tag with brand mark | crates/ui/src/composer/background.rs:1985 | MISSING | No roster | core? | A |
| Roster row: thinking chip | crates/ui/src/composer/background.rs:817 | MISSING | No roster; `thinking` chip not found | core? | A |
| Roster row: tokens chip, compact count | crates/ui/src/composer/background.rs:824 | MISSING | Searched `agent_tokens`, tokens in lanes.luau, home.luau: empty | core? | A |
| Roster row: state text (elapsed, Done, Stopped, Failed) | crates/ui/src/composer/background.rs:1976 | MISSING | lanes.luau:94 carries a status field, no roster row shows this | core? | A |
| Roster row: per-run Stop, disabled by harness | crates/ui/src/composer/background.rs:778 | MISSING | Searched `stop_agent`, `interrupt` per subagent in screens: only whole-chat `store.interrupt` | core? | A |
| Roster child thread rows with kind tag Agent, Fork, Side chat | crates/ui/src/composer/background.rs:848 | MISSING | Kinds shown nowhere in the composer; panel home lists side chats only | core? | A |
| Drill-in: head with glyph, title, state, Stop | crates/ui/src/composer/background.rs:1357 | MISSING | Clicking a subagent opens a read-only panel tab (screens/chat/lanes.luau:169), not a tray drill-in | core? | A |
| Drill-in chips: model, thinking, tokens, tools count | crates/ui/src/composer/background.rs:1367 | MISSING | Searched `tool_count`, `tools` chip: empty | core? | A |
| Drill-in live feed with grouped tools | crates/ui/src/composer/background.rs:1465 | PARTIAL | screens/chat/lane_tab.luau:9 `kind = "side_chat" or "subagent"` shows the transcript in a panel tab; same data, other place | template? | A |
| Drill-in Show or Hide thinking | crates/ui/src/composer/background.rs:1419 | MISSING | Searched `Hide thinking`: empty | template? | A |
| Drill-in Copy | crates/ui/src/composer/background.rs:1435 | MISSING | No drill-in | template? | A |
| Drill-in Open in pane | crates/ui/src/composer/background.rs:1451 | PARTIAL | lanes.open_subagent (screens/chat/lanes.luau:169) always opens the tab, there is no tray to leave from | template? | A |
| Drill-in Jump to latest and "No output yet" | crates/ui/src/composer/background.rs:1810 | MISSING | No drill-in log | template? | A |
| Shells menu heading "Background shells" and `N running` | crates/ui/src/composer/background.rs:1071 | PARTIAL | apps/zgx/ui/ds/composer_dock.luau:994 header summary name, elapsed, `more_running`; different words | template? | C |
| Shell row: command, description | crates/ui/src/composer/background.rs:1020 | HAVE | src/chat.rs:3491 `background_tasks` sends description as name, command as detail; ds/composer_dock.luau:691 draws them | - | C |
| Shell row: elapsed | crates/ui/src/composer/background.rs:964 | HAVE | apps/zgx/ui/ds/composer_dock.luau:710 `status.elapsed(now:get() - since)` per row, ticks each second | - | C |
| Shell row: Stop | crates/ui/src/composer/background.rs:966 | HAVE | apps/zgx/ui/ds/composer_dock.luau:723 `stop_named`; screens/chat/composer.luau:1056 `store.stop_task` to chat.stop_task | - | C |
| Shell row: latest output line | crates/ui/src/composer/background.rs:983 | MISSING | Searched `WatchBackgroundOutput`, `latest_line`, output in chat.rs and dock: empty | core? | C |
| Shell drill-in log, Copy, Jump to latest | crates/ui/src/composer/background.rs:1702 | MISSING | Same search; no log view of a background task | core? | C |
| Stop all for shells | crates/ui/src/composer/background.rs:653 | PARTIAL | ds/composer_dock.luau:1006 draws it behind `props.on_stop_all`; no screen passes on_stop_all (rg in screens: empty). ds only, not wired | template? | C |

### Answer pill and waiting card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Answer pill `? N Waiting` across threads | crates/ui/src/composer/waiting.rs:233 | MISSING | Searched `Waiting`, `waiting-pill`, `Waiting for you` in screens, ds: empty. Only own chat's question in the pill | core? | A |
| Waiting card tab strip: glyph plus title per item, tablist | crates/ui/src/composer/waiting.rs:301 | MISSING | No card | core? | A |
| Waiting card close | crates/ui/src/composer/waiting.rs:364 | MISSING | No card | template? | A |
| Who line: Question, Plan, or decision label plus `· from` | crates/ui/src/composer/waiting.rs:385 | MISSING | No card | core? | A |
| Question from another thread answered in place | crates/ui/src/composer/ask_pill.rs:419 | MISSING | screens/chat/asks.luau:29 binds a single chat by id; nothing fetches other chats' asks for this composer. Host has `chat.asks` shared (src/chat.rs:226), so data may exist | core? | A |
| Secret question note "Open the thread to enter it" | crates/ui/src/composer/ask_pill.rs:491 | PARTIAL | src/chat.rs:3363 words a secret as a plain question pointing to the Zeron app; own thread only, no card | core? | A |
| Plan body: steps, "Nothing runs until you approve." | crates/ui/src/composer/waiting.rs:654 | MISSING | Searched `Approve`, `Plan ready`, `plan_proposal` in ds, screens: only the Allow approval. No plan body | core? | A |
| Plan Approve | crates/ui/src/composer/waiting.rs:662 | MISSING | Same search | core? | A |
| Plan Approve as Task, with blocked tooltip | crates/ui/src/composer/waiting.rs:690 | MISSING | Same search; no Tasks | engine? | C |
| Decision body: title, detail, numbered options, keys 1 to 9 | crates/ui/src/composer/waiting.rs:706 | MISSING | zgx supervisor is engine connection code; no decisions | core? | C |
| Footer "Esc to answer later" and keeps typed text | crates/ui/src/composer/waiting.rs:475 | MISSING | No card | template? | A |
| Footer Open thread or Open Supervisor | crates/ui/src/composer/waiting.rs:478 | MISSING | No card | core? | A |
| Footer Dismiss for decisions | crates/ui/src/composer/waiting.rs:450 | MISSING | No card | core? | C |
| Card lines up with the pill, 520 wide, slides on switch | crates/ui/src/composer/waiting.rs:550 | MISSING | No card | template? | A |
| Own-thread question in the composer: header, page, text | crates/ui/src/composer.rs:12223 | HAVE | apps/zgx/ui/ds/composer_ask.luau:64 `head(kind, page, on_close, close_hint)`; screens/chat/composer.luau:1065 `question = asks.question` | - | A |
| Own-thread question options with numbers, keys 1 to 9 | crates/ui/src/composer.rs:12425 | HAVE | apps/zgx/ui/ds/composer.luau:1843 `string.match(e.key, "^(%d)$")`, picks `q.options` at :1845 | - | A |
| Multi-select with "Select one or more options." | crates/ui/src/composer.rs:12425 | HAVE | apps/zgx/ui/ds/locale_en.luau:613 `"Select one or more options."`; screens/chat/asks.luau:80 toggles when `q.multi` | - | A |
| Back, Next, Submit | crates/ui/src/composer.rs:12511 | HAVE | apps/zgx/ui/ds/composer.luau:1424 Back, :1432 next or submit; asks.luau:95 chat.question_back | - | A |
| Close without answering · Esc | crates/ui/src/composer.rs:12481 | HAVE | apps/zgx/ui/ds/locale_en.luau:612 `"Close without answering · Esc"`; composer.luau `closes_on_escape` | - | A |
| Placeholder "Type your own answer, or pick an option above" and the picked variant | crates/ui/src/composer/ask_pill.rs:14 | HAVE | apps/zgx/ui/ds/composer.luau:1673 `ds.composer.placeholder.answer_picked` else `.answer` | - | A |

### Cmd+I tray and Needs you (triage)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Title bar triage pill: stacked marks, `+N` | crates/ui/src/shell/triage.rs:1886 | MISSING | Searched `triage`, `needs_you`, `Needs you`, `Working now` in ui/screens, ui/account, src: empty; ds/session_row.luau:633 ranks status for sidebar badges only | core? | C |
| Pill words `N need you · N Working` | crates/ui/src/shell/triage.rs:1862 | MISSING | Same search | core? | C |
| Pill tooltip with Cmd+I shortcut | crates/ui/src/shell/triage.rs:681 | MISSING | Searched `ToggleTray`, keys.luau list has no tray entry | template? | C |
| Cmd+I keyboard path, ToggleTray | crates/ui/src/shell.rs:20444 | MISSING | ui/screens/shell/keys.luau has no such id | template? | C |
| Tray summary "N need you, N running" variants, "Nothing needs you" | crates/ui/src/shell/triage.rs:1879 | MISSING | Same search | core? | C |
| Ask Supervisor button in the tray header | crates/ui/src/shell/triage.rs:810 | MISSING | zgx supervisor is engine connection only; `Ask Supervisor` not found | engine? | C |
| Needs you section with row exit animation | crates/ui/src/shell/triage.rs:773 | MISSING | Same search | core? | C |
| Need row words: Plan ready, Asks:, Supervisor · reason, Task · reason, Failed | crates/ui/src/shell/triage.rs:1553 | MISSING | Same search | core? | C |
| Need row Open button | crates/ui/src/shell/triage.rs:978 | MISSING | Same search | core? | C |
| Running section, "Nothing running." | crates/ui/src/shell/triage.rs:922 | MISSING | Same search | core? | C |
| Running row: brand tile, status dot, title, project · ring label, elapsed | crates/ui/src/shell/triage.rs:1004 | MISSING | Same search | core? | C |
| Working-now tree: agent lines under a run with guide lines, click opens agent | crates/ui/src/shell/triage.rs:1016 | MISSING | Same search; home widget version is in crates/ui/src/home.rs (other region) | core? | C |
| `N more agents` overflow | crates/ui/src/shell/triage.rs:1146 | MISSING | Same search | core? | C |
| Tray footer History (opens Inbox) | crates/ui/src/shell/triage.rs:867 | MISSING | No Inbox in zgx routes | core? | C |
| Tray footer Tasks | crates/ui/src/shell/triage.rs:876 | MISSING | zgx `tasks` are background shells, no Tasks route | engine? | C |
| Esc and outside click close the tray | crates/ui/src/shell/triage.rs:897 | MISSING | No tray | template? | C |
| New work card Needs you with Answer, Review, Open and Mark read | crates/ui/src/shell/triage.rs:1374 | MISSING | Searched `Mark read`, `new-work-cards`: empty | core? | C |
| New work card Running, `N more` | crates/ui/src/shell/triage.rs:1391 | MISSING | Same | core? | C |
| New work card Recent, "Done {ago}" | crates/ui/src/shell/triage.rs:1404 | MISSING | Same | core? | C |
| "N more waiting" or "in the tray" lines | crates/ui/src/shell/triage.rs:1321 | MISSING | Same | core? | C |
| Mark read tooltip: clear unread dot, decisions stay | crates/ui/src/shell/triage.rs:1729 | MISSING | Same | core? | C |
| Empty card line "Nothing" | crates/ui/src/shell/triage.rs:1711 | MISSING | Same | core? | C |

### Composer surface and text

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Text input, wrap, caret, undo, word and doc motion | crates/ui/src/composer.rs:6395 | HAVE | apps/zgx/ui/ds/composer.luau:1789 `label = locale.t("ds.composer.message")` on the field, caret tokens at :1806 | - | A |
| Placeholder "Do anything…" | crates/ui/src/composer.rs:7493 | HAVE | apps/zgx/ui/ds/composer.luau:1680 `ds.composer.placeholder.default`; screens/chat/composer.luau:935 | - | A |
| Placeholder "What's on your mind?" with no project | crates/ui/src/composer.rs:7971 | MISSING | Searched `on your mind` in screens, ds: empty | template? | A |
| Plan placeholders, cross-fade on flip | crates/ui/src/composer.rs:116 | MISSING | ds/composer.luau:1670 placeholder function has no plan branch | template? | A |
| Enter sends, Shift+Enter newline, send-with setting | crates/ui/src/composer.rs:2196 | HAVE | apps/zgx/ui/ds/composer.luau:1876 `enter_breaks`; screens/chat/composer.luau:1018 `prefs.send_with` | - | A |
| Cmd+Enter sends the newest queued row with an empty draft | crates/ui/src/queue.rs:138 | HAVE | apps/zgx/ui/ds/composer.luau:1878 `e.cmd and not has_text()` then `props.on_queue_send` | - | A |
| Esc: dismiss card, then stop agent per setting, then blur | crates/ui/src/composer/ask_pill.rs:289 | HAVE | apps/zgx/ui/ds/composer.luau:1865 `props.on_escape`, then `el:blur()` at :1870; no card step because no cards exist | - | A |
| Markdown in input: markers greyed, faces, code wash | crates/ui/src/composer_markdown.rs:13 | HAVE | apps/zgx/ui/ds/markdown_edit.luau:7 highlight; ds/composer.luau:1810 `highlight = mentions.highlight` calls `markdown.highlight` | - | A |
| Fenced code highlighted with its grammar in the draft | crates/ui/src/composer_markdown.rs:38 | MISSING | apps/zgx/ui/ds/markdown_edit.luau searched `syntax`, `grammar`: empty; only code wash | core? | A |
| List continuation and undo on Shift+Enter | crates/ui/src/composer_markdown.rs:13 | HAVE | apps/zgx/ui/ds/composer.luau:1898 `markdown.newline(value:peek(), a, b)` | - | A |
| Grow: one line, then opened out, cap and scroll | crates/ui/src/composer.rs:13304 | HAVE | apps/zgx/ui/ds/composer.luau:17 geometry comment and `TEXT_MIN, TEXT_MAX = 76, 260` | - | A |
| Dock glide between new chat and session | crates/ui/src/composer_dock.rs:544 | HAVE | apps/zgx/ui/screens/chat/composer.luau:1177 `anime.animate(place, ...)`, snap at :1195 | - | A |
| Panel handoff fade when the composer changes column | crates/ui/src/composer_dock/panel_handoff.rs:34 | UNSURE | zgx composer snaps via `snap` on chat change; whether a panel's open or close fades it needs a run | template? | A |
| Terminal dock reserve shifts the composer | crates/ui/src/composer_dock.rs:563 | MISSING | zgx has no terminal dock (panel tab only, screens/panel/terminal.luau) | core? | C |
| Disabled state for gone chat | crates/ui/src/composer.rs:13404 | PARTIAL | apps/zgx/ui/screens/chat/composer.luau:1079 disabled for missing or offline; the expired-sidechat line below is not there | template? | A |
| Sidechat expired line, "Expired after 24 hours" | crates/ui/src/composer.rs:13404 | MISSING | Searched `expired`, `24 hours` in lane_tab.luau, lanes.luau: empty | template? | B |

### Attachments and paste

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Image tile 120 px over the draft | crates/ui/src/composer.rs:368 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:236 `n("zeron.composer.chip.h", 40)`, thumb 56: a 40-high chip, not a 120 preview | template? | A |
| File chip | crates/ui/src/composer.rs:9156 | HAVE | screens/chat/shared.luau:183 `kind = if picture then "image" else "file"`; ds/composer_cargo.luau icon and name; no size meta given | - | A |
| Paste image | crates/ui/src/composer.rs:4324 | HAVE | screens/chat/composer.luau:1000 `store.paste_image()`, host chat.paste_image | - | A |
| Paste files copied in Finder | crates/ui/src/composer.rs:2392 | HAVE | apps/zgx/ui/ds/composer.luau:1815 `e.files and #e.files > 0 and props.on_files` | - | A |
| Drop files, whole-chat "Drop to attach" scrim | crates/ui/src/shell.rs:18028 | HAVE | screens/chat/composer.luau:1309 `DropOverlay { shown = shared.carrying }`, zone at :1122 | - | A |
| Pick with the + button, "Attach images" tooltip | crates/ui/src/composer.rs:9489 | HAVE | screens/chat/composer.luau:986 `ui.open_files`; ds/composer.luau:1215 attach label | - | A |
| Remove × on hover with tooltip | crates/ui/src/composer.rs:9068 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:174 `ds.composer_cargo.remove`, wired composer.luau:984 | - | A |
| Image lightbox, previous and next | crates/ui/src/attachments.rs:1323 | HAVE | apps/zgx/ui/ds/composer.luau:1644 `Lightbox.open(images, at, group)` | - | A |
| Upload progress ring on a chip | crates/ui/src/loaders.rs:339 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:518 draws `progress`; no screen sets it (rg `progress =` in screens/chat: empty). ds only | core? | A |
| Failed upload chip with Retry | crates/ui/src/composer.rs:11482 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:651 Retry behind `on_retry_cargo`; no screen passes it. ds only; a failed send becomes the "didn't send" notice | core? | A |
| Size and type errors ("too large (24 MB max)", "not a valid image") | crates/ui/src/attachments.rs:373 | PARTIAL | apps/zgx/src/chat.rs:1832 reads metadata and returns generic `failed`; no per-file words | core? | A |
| Image-only send label "Attached image", "N attached images" | crates/ui/src/attachments.rs:220 | UNSURE | zgx sends text with attachments (screens/chat/composer.luau:717); whether an empty prompt gets this label needs a run | core? | A |
| Inline attachment token "Image 1", mention by `@` | crates/ui/src/composer.rs:8637 | MISSING | screens/chat/composer.luau:592 `@` lists only `files.search` results; no attachment rows, no numbering | core? | A |
| "Attached image" and "Attached file" rows in `@` | crates/ui/src/composer/mentions.rs:706 | MISSING | Same | core? | A |
| Linked file chip, tooltip "Linked, not copied: path" | crates/ui/src/composer.rs:3404 | PARTIAL | screens/chat/shared.luau:204 add_to_chat keeps `on_host` files by path; tooltip does not say linked | template? | A |
| Long paste becomes an attachment chip | crates/ui/src/composer.rs:7577 | PARTIAL | ds/composer.luau:1819 `props.on_paste_text` and cargo kind "text" exist; no screen passes on_paste_text (rg: empty), so long paste lands as plain text. ds only | template? | A |
| Pasted chip preview, "Click to show in text field" | crates/ui/src/pasted_text.rs:71 | MISSING | Depends on row above; searched `Click to show`: empty | template? | A |
| Pasted text overlay viewer with line numbers, Close | crates/ui/src/pasted_text.rs:188 | MISSING | Searched `pasted`, overlay in screens/chat: empty | core? | A |
| Appshot tile strip 208 by 128 with hover preview and remove | crates/ui/src/composer.rs:9220 | PARTIAL | apps/zgx/ui/ds/composer_cargo.luau:90 `APPSHOT_W, APPSHOT_H = 36, 26` in a chip; wired composer.luau:717 `Appshots.of_cargo`. Sent right, not the big tile | template? | B |
| Appshot limit message, 96 MB | crates/ui/src/composer.rs:8137 | HAVE | apps/zgx/ui/screens/chat/appshots.luau:112 `ui.t("chat.appshots.limit")` toast | - | B |
| Quote chips, staged passages | crates/ui/src/composer.rs:8957 | HAVE | screens/chat/shared.luau:131 attach_quote; ds/composer_cargo.luau:42 annotation kind for a quote; composer.luau:689 sends with_quotes | - | A |
| Staged review comments: one count badge | crates/ui/src/composer/staged_comments.rs:9 | PARTIAL | ds/composer_cargo.luau:42 `"comment"`, one chip per comment (shared.luau:434), not one badge with a count | template? | C |
| Staged comments menu: list, per-row remove | crates/ui/src/composer/staged_comments.rs:89 | PARTIAL | ds/composer_cargo.luau:408 card per comment on hover, remove via ×; no list menu | template? | C |
| Clear all comments | crates/ui/src/composer/staged_comments.rs:163 | MISSING | Searched `Clear all` in cargo and composer: empty | template? | C |
| Chips fold past eight: "+N more", "Show less" | crates/ui/src/composer.rs:9059 | HAVE | apps/zgx/ui/ds/composer_cargo.luau:755 `ds.composer_cargo.more`, `show_less` (zgx adds this; gpui scrolls the strip) | - | A |
| Inline mention chip painting and pads in the draft | crates/ui/src/composer/chip.rs:261 | PARTIAL | apps/zgx/ui/ds/composer_mentions.luau:11 "styled in type alone (zgx's text has no inline chips...)" | core? | A |
| Mention path tooltip after a delay | crates/ui/src/composer.rs:5859 | MISSING | Searched `tooltip` in ds/mention_tokens.luau, composer_mentions.luau: empty | core? | A |

### Predictions

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Whole prediction as placeholder on an empty draft | crates/ui/src/composer.rs:642 | MISSING | Searched `predict`, `WatchComposerPrediction` in src, ui: empty. RPC exists | core? | B |
| Ghost text after typed prefix | crates/ui/src/composer.rs:7977 | MISSING | Same | core? | B |
| Tab accepts prediction | crates/ui/src/composer.rs:13843 | MISSING | Same | core? | B |
| Sending consumes the prediction | crates/ui/src/composer.rs:10833 | MISSING | Same | core? | B |

### Slash menu: every entry

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `/model`, opens model picker | crates/proto/src/command_catalog.rs:239 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:19 `name = "model"`, run at :77 `open_model_picker()` | - | A |
| `/new` | crates/proto/src/command_catalog.rs:244 | HAVE | zeron_commands.luau:20 `name = "new"`, :79 `route.new_chat()` | - | A |
| `/resume`, command palette | crates/proto/src/command_catalog.rs:246 | HAVE | zeron_commands.luau:21, :81 `view.palette:set(true)` | - | A |
| `/settings` | crates/proto/src/command_catalog.rs:251 | HAVE | zeron_commands.luau:22, :83 `route.settings()` | - | A |
| `/diff`, open changes | crates/proto/src/command_catalog.rs:252 | MISSING | zeron_commands.luau:10 "`/diff` is left out until the panel has a changes tab" | plugin? | C |
| `/files` | crates/proto/src/command_catalog.rs:253 | HAVE | zeron_commands.luau:23, :85 `show_files()` | - | A |
| `/terminal` | crates/proto/src/command_catalog.rs:254 | HAVE | zeron_commands.luau:24, :87 `show_terminal()` | - | C |
| `/rename` | crates/proto/src/command_catalog.rs:256 | HAVE | zeron_commands.luau:25, :89 `sidebar.rename(session)` | - | A |
| `/stop` | crates/proto/src/command_catalog.rs:261 | HAVE | zeron_commands.luau:26, :91 `store.interrupt(session)` | - | A |
| `zeron:name` when the agent owns the name | crates/proto/src/command_catalog.rs:279 | HAVE | zeron_commands.luau:41 ``name = `zeron:{name}` `` | - | A |
| `/compact [focus]`, every harness | crates/proto/src/command_catalog.rs:10 | MISSING | zgx host calls raw ListCommands (src/completion.rs:72), not `with_zeron_commands`; CATALOG has no compact; composer send has no intercept | core? | A |
| `/compact` blocked row with reason, dimmed | crates/ui/src/composer/slash.rs:687 | MISSING | Same | core? | A |
| `/btw [prompt]` | crates/proto/src/command_catalog.rs:62 | MISSING | Searched `btw` in ui/screens, src: empty | core? | B |
| `/sidechat` typed, not listed | crates/proto/src/command_catalog.rs:115 | MISSING | Searched `sidechat` as a command in composer.luau, zeron_commands.luau: empty | core? | B |
| `/computer-use [request]` | crates/proto/src/command_catalog.rs:39 | MISSING | Searched `computer.use` in completion.rs, screens/chat: empty | engine? | B |
| Claude terminal-only rows with "Terminal" tag, dimmed | crates/ui/src/composer/slash.rs:721 | MISSING | Searched `terminal_only`, `Runs only`: empty | core? | B |
| Agent built-in commands | crates/ui/src/composer/slash.rs:129 | HAVE | apps/zgx/src/completion.rs:72 `ListCommands`; screens/chat/invocations.luau:95 rows, canonical link at :153 | - | A |
| Keeps only built-ins under `/` when skills are separate | crates/proto/src/command_catalog.rs:78 | HAVE | screens/chat/composer.luau:539 `if not prefs.completion(agent()).separate` appends skills, else `/` lists commands only | - | A |
| Loading skeleton rows | crates/ui/src/composer/slash.rs:645 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:304 `Skeleton.Row`, `loading()` | - | A |
| Empty messages by mode | crates/ui/src/composer/slash.rs:660 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:272 none_available or none_matching; screens/chat/composer.luau:1109 commands_or_skills | - | A |
| Error line in danger ink, "requires a connection" | crates/ui/src/composer/slash.rs:635 | PARTIAL | screens/chat/invocations.luau:66 stores `error` and `warning`; screens/chat/composer.luau never reads them, so they show as empty | template? | A |
| Warm prefetch so first `/` opens on rows | crates/ui/src/composer/slash.rs:402 | MISSING | composer.luau:555 loads on token open only; rg `prefetch`: empty | template? | A |
| Row icon, name, description, `<hint>` suffix | crates/ui/src/composer/slash.rs:707 | PARTIAL | composer_mentions.luau:243 icon, label, detail. Hint via host label not confirmed; `invocation_detail` not used in completion.rs row | core? | A |
| Scrollbar rail on overflow | crates/ui/src/composer/slash.rs:745 | PARTIAL | composer_mentions.luau:313 `ui.scroll` capped 7 rows; rail not confirmed | template? | A |
| Picked command becomes a chip and canonical link | crates/ui/src/composer.rs:1291 | PARTIAL | invocations.luau:128 `encode` writes the link at send; draft shows styled text | core? | A |

### At menu

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| File rows, search as typed | crates/ui/src/composer/mentions.rs:693 | HAVE | screens/chat/composer.luau:592 `files.search(target, t.query)`, rows at :600 with `file = not f.dir` | - | A |
| Folder rows | crates/ui/src/composer/mentions.rs:745 | HAVE | screens/chat/composer.luau:605 `dir = f.dir`; composer_mentions.luau:211 `FileIcon { dir = item.dir }` | - | A |
| Thread rows in `@`: harness mark, title, status badge, project, "Threads" heading | crates/ui/src/composer/mentions.rs:430 | MISSING | composer.luau:610 sets only `["@"] = items` from files. Dropping a sidebar row makes a chat chip (screens/chat/shared.luau:352), no search | core? | A |
| Mention self refused "This is the open thread" | crates/ui/src/composer.rs:8546 | MISSING | shared.luau:352 mention_chat has no self check | template? | A |
| Task rows in `@`: status icon, column word, project, "Tasks" heading | crates/ui/src/composer/mentions.rs:551 | MISSING | No Tasks in zgx | engine? | C |
| `task ` scope, "Tasks only" line, 'Delete "task " to search everything' | crates/ui/src/composer/mentions.rs:782 | MISSING | Searched `Tasks only`, `task ` scope: empty | engine? | C |
| Empty lines "No files available", "No matching files, threads or tasks" | crates/ui/src/composer/mentions.rs:684 | PARTIAL | composer_mentions.luau:272 file wording only | template? | A |
| Search failure lines "File search failed", "older zeron" | crates/ui/src/composer.rs:7160 | PARTIAL | composer.luau:611 sets an empty list on failure, reading as no match | template? | A |
| Arrow keys, Enter or Tab take, Esc dismiss | crates/ui/src/composer/mentions.rs:275 | HAVE | apps/zgx/ui/ds/composer_mentions.luau:177 Arrow keys, :184 Enter or Tab, :190 Escape | - | A |
| Drag a sidebar thread to mention, "Drop to mention" scrim | crates/ui/src/composer.rs:8546 | HAVE | screens/chat/composer.luau:1311 `carrying_session`, `chat.composer.drop_to_mention` | - | A |

### Dollar menu and skills

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `$` skills list, gated by Use $ setting | crates/ui/src/composer/slash.rs:285 | HAVE | screens/chat/composer.luau:1101 `prefs.completion(agent()).dollar`; invocations.luau:99 `icon = "magic-stick"` | - | B |
| Display name "Code Review" from `code-review` | crates/proto/src/command_catalog.rs:126 | UNSURE | `label` comes from src/completion.rs row; needs confirming it runs `skill_display_name` | core? | B |
| Skill pill in the draft, violet | crates/ui/src/composer/chip.rs:242 | PARTIAL | composer_mentions.luau:14 "a command's or a skill's in the accent": accent words, no chip | core? | B |

### Controls under and beside the draft

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Plan chip beside +, labelled when wide | crates/ui/src/composer.rs:13026 | PARTIAL | apps/zgx/ui/ds/composer.luau:365 plan_row inside the access panel; :1368 short "Plan" on access chip. Same switch, other place | template? | A |
| Plan tooltips with Shift+Tab | crates/ui/src/composer.rs:13076 | MISSING | Searched `shift+tab`, `"Tab"` in ds/composer.luau, screens/chat: empty | template? | A |
| Shift+Tab toggles plan | crates/ui/src/composer.rs:13847 | MISSING | Same | template? | A |
| Start plan send button with morph | crates/ui/src/composer.rs:13090 | MISSING | Searched `Start plan` in ds: empty | template? | A |
| Profile chip, model half | crates/ui/src/pickers.rs:5869 | MISSING | Searched `profile` in ds/model_picker.luau, composer: empty; only src/chat.rs:1920 removes a stale profileId | core? | A |
| Profile chip, profile half, opens profiles-only card | crates/ui/src/pickers.rs:5890 | MISSING | Same; `AgentProfile`, `ListAgentProfiles` in apps/zgx: empty | core? | A |
| Profile drift dot | crates/ui/src/pickers/profiles.rs:450 | MISSING | Same | core? | A |
| Access chip, tooltip when folded | crates/ui/src/pickers.rs:6933 | HAVE | apps/zgx/ui/ds/composer.luau:1363 `ds.composer.access.label`, fold to icon per the footer rules at :9 | - | A |
| Access: Supervised | crates/proto/src/agent.rs:605 | HAVE | apps/zgx/ui/ds/composer.luau:347 `value = "supervised", icon = "access-supervised"`, hint; composer.luau:136 session binding | - | A |
| Access: Auto-accept edits | crates/proto/src/agent.rs:606 | HAVE | apps/zgx/ui/ds/composer.luau:351 `value = "edits"` | - | A |
| Access: Full access, danger tint | crates/ui/src/pickers.rs:7033 | PARTIAL | apps/zgx/ui/ds/composer.luau:355 `value = "full"`; tint not confirmed | template? | A |
| Access list filtered by what the harness offers | crates/ui/src/pickers.rs:328 | MISSING | apps/zgx/ui/ds/composer.luau:345 ACCESS is a fixed three; `offered` not found | core? | A |
| Worktree badge ahead N, tooltip "N commits not in base" | crates/ui/src/work_tree_badge.rs:7 | MISSING | Searched `work_tree`, `workTree`, `commits not in` in ds, screens, chat.rs: empty | core? | A |
| Worktree badge merged, "In base, N uncommitted" | crates/ui/src/work_tree_badge.rs:10 | MISSING | Same | core? | A |
| Session footer label: Worktree · folder, Local checkout, Cloud | crates/ui/src/pickers.rs:6324 | PARTIAL | apps/zgx/ui/ds/composer.luau:2100 glyph `worktree` or none; project plus branch name. No folder name, no Cloud in this chip | template? | A |
| "· removed" suffix | crates/ui/src/pickers.rs:6340 | MISSING | Same search | core? | A |
| Live branch name, Detached, No ref | crates/ui/src/pickers.rs:6349 | PARTIAL | screens/chat/composer.luau:873 live_branch via chat.refs; ds/composer.luau:2096 `branch.no_ref`. No Detached | template? | A |
| Session branch chip opens worktree and branch popover | crates/ui/src/pickers.rs:6740 | MISSING | apps/zgx/ui/ds/composer.luau:2067 "An existing chat's: where it works, said, opening nothing" | core? | A |
| Worktree move: pick a worktree, setChatWorkTree | crates/ui/src/pickers.rs:3412 | MISSING | Searched `setChatWorkTree` in src, ui: empty | core? | A |
| "No worktree for name" note | crates/ui/src/pickers.rs:3397 | MISSING | Same | core? | A |
| New chat checkout picker: Current checkout, New worktree | crates/ui/src/pickers.rs:7092 | HAVE | apps/zgx/ui/ds/composer.luau:404 CHECKOUTS local and worktree; screens/chat/where.luau plan | - | A |
| New chat branch list with search | crates/ui/src/pickers.rs:6184 | HAVE | apps/zgx/ui/ds/composer.luau:2030 `search = ...branch.search`; composer.luau:980 `where.branches` | - | A |
| Branch list sections Worktrees and Branches, per-row badge | crates/ui/src/pickers.rs:6795 | MISSING | where.luau searched `Worktrees`, `sections`: empty | template? | A |
| "Showing N of M refs", "No refs found." | crates/ui/src/pickers.rs:6922 | PARTIAL | composer.luau:981 `branches_empty` has empty text; no cap line | template? | A |
| Device chip, new chat | crates/ui/src/pickers.rs:6127 | HAVE | apps/zgx/ui/ds/composer.luau:638 `ds.composer.device.label` submenu in the Work in panel, wired composer.luau:977 `where.devices` | - | O |
| Project chip, new chat | crates/ui/src/pickers.rs:6048 | HAVE | apps/zgx/ui/ds/composer.luau:603 project submenu, New project at :610 | - | A |
| Side chat tab on the composer's top edge | crates/ui/src/composer.rs:10150 | MISSING | Searched `sidechat-tab`, `btw`, top-edge tab in ds/composer.luau: empty | template? | B |
| Tab tooltip "Side chat (/btw): ask on the side" with shortcut | crates/ui/src/composer.rs:10189 | MISSING | Same; `ToggleBtw` no equivalent in keys.luau | template? | B |
| Dictation button | crates/ui/src/composer.rs:12643 | PARTIAL | apps/zgx/ui/ds/composer.luau:1388 `ds.composer.dictate` behind props.on_dictate; no screen passes it. ds only, not wired | engine? | D |
| Dictation track, voice bars, clock | crates/ui/src/composer.rs:12943 | PARTIAL | apps/zgx/ui/ds/composer.luau:1557 `ds.composer.listening`, shader bars, clock; props unwired. ds only | engine? | D |
| Dictation status card: Getting ready, No speech, Hold to dictate, Dictation unavailable, Dictation stopped | crates/ui/src/composer.rs:12832 | MISSING | ds has no phase status; searched `No speech`, `Hold to dictate`: empty | engine? | D |
| Hold to talk shortcut Cmd+D | crates/ui/src/composer.rs:3730 | MISSING | Not in ui/screens/shell/keys.luau | engine? | D |
| Send button | crates/ui/src/composer.rs:13237 | HAVE | apps/zgx/ui/ds/composer.luau:1398 `ds.composer.send_message`, disabled until text or cargo | - | A |
| Queue button while running | crates/ui/src/composer.rs:13235 | HAVE | apps/zgx/ui/ds/composer.luau:1398 `ds.composer.queue_message` when `running` | - | A |
| Stop button, red square | crates/ui/src/composer.rs:13184 | HAVE | apps/zgx/ui/ds/composer.luau:1410 `ds.composer.stop`, on_stop to chat.interrupt | - | A |
| Resume button on a stopped turn | crates/ui/src/composer.rs:13201 | MISSING | Searched `Resume`, `resume` in ds/composer.luau: empty | core? | A |
| Out of Cloud credits tooltip and block | crates/ui/src/composer.rs:13233 | MISSING | Searched `credits` in ds/composer.luau, screens/chat: empty; Cloud notice only | core? | O |
| Queued edit: "Save to queue" state on the button | crates/ui/src/composer.rs:13860 | HAVE | screens/chat/composer.luau:658 Send saves when editing; composer.luau:1044 on_queue_save | - | A |

### Queue and steer rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Queue tray, overlapping under the pill | crates/ui/src/queue.rs:362 | HAVE | apps/zgx/ui/ds/composer_dock.luau:1070 `ds.composer_dock.queued_messages`; composer.luau:1022 `queue = queue` | - | A |
| Primary action Steer | crates/ui/src/queue.rs:1289 | HAVE | ds/composer_dock.luau:400 `if steer() then "steer"`; src/chat.rs:1761 `"SteerQueuedMessageNow"` | - | A |
| Primary action Send next | crates/ui/src/queue.rs:1290 | PARTIAL | ds/composer_dock.luau:400 `"send_next"` shows only when not running: screens/chat/composer.luau:1023 `can_steer` is `running`, so a non-steering agent mid-turn reads Steer while src/chat.rs:1763 sends at next turn | core? | A |
| Primary action Send now | crates/ui/src/queue.rs:1291 | PARTIAL | ds/composer_dock.luau:398 `"send_now"` needs row cargo; src/chat.rs:3440 publishes only id, text, editing, locked, so it never shows. ds only | core? | A |
| Action tooltips with key | crates/ui/src/queue.rs:112 | HAVE | ds/composer_dock.luau:405 `_hint`, `hint_last` with cmd+enter | - | A |
| Disabled "Waiting for provider capabilities" | crates/ui/src/queue.rs:1230 | MISSING | screens/chat/composer.luau:1023 `can_steer = running`; no unknown state | core? | A |
| Grip drag to reorder, lifted row, ghost | crates/ui/src/queue.rs:663 | HAVE | ds/composer_dock.luau:1101 `reorder = props.on_queue_reorder`; asks.luau:126 op move | - | A |
| Keyboard reorder | crates/ui/src/queue.rs:1343 | HAVE | ds/composer_dock.luau:21 "Rows drag into a new order (or Alt+↑/↓)" with item_label at :1102 | - | A |
| Thumbnails on a row, image preview | crates/ui/src/queue.rs:1042 | PARTIAL | ds/composer_dock.luau:349 draws them from row cargo; src/chat.rs:3440 sends no cargo. ds only, not wired | core? | A |
| "+N" more attachments with tooltip | crates/ui/src/queue.rs:775 | PARTIAL | ds/composer_dock.luau:377 `ds.composer_dock.rest`; same gap, src/chat.rs:3440 sends no cargo. ds only, not wired | core? | A |
| Edit | crates/ui/src/queue.rs:556 | HAVE | ds/composer_dock.luau:487; composer.luau:1027 chat.queue_edit | - | A |
| Remove, "Removing…" | crates/ui/src/queue.rs:571 | PARTIAL | ds/composer_dock.luau:500; no in-flight word | template? | A |
| Save to queue, Cancel while editing | crates/ui/src/queue.rs:606 | HAVE | ds/composer_dock.luau:432, :443; composer.luau:1044 and :1047 | - | A |
| "Editing in composer" and "Saving…" | crates/ui/src/queue.rs:816 | PARTIAL | ds/composer_dock.luau:565 `ds.composer_dock.editing`; no Saving | template? | A |
| "Editing on {device}" lock | crates/ui/src/queue.rs:543 | HAVE | src/chat.rs:3449 `"Being edited on another device"`, ds/composer_dock.luau:49 `locked` disables actions; generic words | - | A |
| "Needs review" row | crates/ui/src/queue.rs:547 | MISSING | Searched `Needs review`, `needs_review` in ds, screens: empty | core? | A |
| "Sends after compaction" row | crates/ui/src/queue.rs:652 | MISSING | Searched `after_compaction`, `Sends after`: empty | core? | A |
| Steer notice "This agent can't be steered mid-turn..." | crates/proto/src/agent.rs:695 | MISSING | Searched `steered`, `steer_queues`: empty | template? | A |
| Queued-message link notice "messages will send when you're back" | crates/ui/src/composer.rs:792 | HAVE | screens/chat/link_notice.luau, composer.luau:423 `LinkNotice.of { intent = ...#queue:get() > 0 }` | - | A |
| Removal failures "already left the queue", no safe removal | crates/ui/src/queue.rs:1397 | PARTIAL | screens/chat/store.luau:225 `quietly(...)`, asks removal swallows errors; edit errors are worded at composer.luau:1039 | template? | A |

### Todo panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Header Todo done/total | crates/ui/src/todo_panel.rs:454 | HAVE | ds/composer_dock.luau:947 `title = "ds.composer_dock.todo"`, ``count `{done}/{total}` ``; wired composer.luau:1052 | - | A |
| Header current item or "All done" | crates/ui/src/todo_panel.rs:395 | HAVE | ds/composer_dock.luau:888 `ds.composer_dock.all_done` | - | A |
| Expand and collapse | crates/ui/src/todo_panel.rs:390 | HAVE | ds/composer_dock.luau:277 fold or open label | - | A |
| Dismiss when finished | crates/ui/src/todo_panel.rs:498 | PARTIAL | ds/composer_dock.luau:896 needs `on_dismiss_todos`; no screen passes it. ds only | template? | A |
| Fold "N earlier" and "N later", hide and show | crates/ui/src/todo_panel.rs:530 | HAVE | ds/composer_dock.luau:642 `show_steps`, shows once `show_all`; no re-hide | - | A |
| Row glyphs done, active spin, pending | crates/ui/src/todo_panel.rs:645 | HAVE | ds/composer_dock.luau:104 step_ring and working ring under `live` | - | A |
| Tidies itself once done and settled | crates/ui/src/todo_panel.rs:198 | HAVE | ds/composer_dock.luau:12 "a tray whose work is done folds itself" | - | A |

### Notices above the composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Failure chip Warning or Error, click to clear | crates/ui/src/composer.rs:13584 | HAVE | ds/composer.luau:903 Dismiss with tone ink; screens/chat/composer.luau:742 `chat.composer.didnt_send` | - | A |
| Link notice, spinner or dot: Offline, Reconnecting, Syncing, Can't reach | crates/ui/src/composer.rs:792 | HAVE | screens/chat/link_notice.luau; composer.luau:423 | - | A |
| Compaction running chip with rolling words | crates/ui/src/composer.rs:13607 | MISSING | Searched `compact` in screens/chat excluding compact transcript mode: empty | core? | A |
| Resume compaction card: Compact, Keep full history | crates/ui/src/composer.rs:13648 | MISSING | Same | core? | A |
| "Compaction failed: ..." | crates/ui/src/composer.rs:10082 | MISSING | Same | core? | A |
| Computer effort tip: Use Medium, Dismiss tip | crates/ui/src/composer.rs:13689 | MISSING | Searched `Use Medium`: empty | engine? | B |
| Limit notice words: limit reached, Resets at | crates/ui/src/composer/limit_notice.rs:113 | MISSING | Searched `limit`, `ResolveLimit`, `LimitResume` in src/chat.rs, screens/chat; src/chat.rs has no `notice` field even though composer.luau:410 reads `s.notice` | core? | B |
| Limit: Waiting for the reset | crates/ui/src/composer/limit_notice.rs:40 | MISSING | Same | core? | B |
| Limit: Switch to model | crates/ui/src/composer/limit_notice.rs:147 | MISSING | Same | core? | B |
| Limit: Wait for reset | crates/ui/src/composer/limit_notice.rs:173 | MISSING | Same; RPC `SetLimitResume` exists | core? | B |
| Limit: Cancel | crates/ui/src/composer/limit_notice.rs:191 | MISSING | Same | core? | B |
| Cannot send reasons: no agent, older engine, reference limit, Cloud credits | crates/ui/src/composer.rs:11050 | PARTIAL | screens/chat/composer.luau:405 `where.blocked` notice, generic `didnt_send`; specific words absent | template? | A |
| Draft and staged files restored on failed send | crates/ui/src/composer.rs:11935 | PARTIAL | screens/chat/composer.luau:744 `shared.text:set(text_out)` restores words only; gpui also puts staged files back, zgx's `shared.take` already cleared the chips | - | A |

### Review chip

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Review chip with +add and −del | crates/ui/src/composer/review_chip.rs:547 | MISSING | Searched `StartReview`, `ReviewFindings`, `review_changes` in src, ui/screens, plugins-builtin: empty (ui/review_fixture.luau is gallery) | core? | B |
| Chip states Busy tip, Refresh, Done, Stop | crates/ui/src/composer/review_chip.rs:596 | MISSING | Same | core? | B |
| Scope rows Uncommitted, Branch, Latest turn | crates/ui/src/composer/review_chip.rs:876 | MISSING | Same | core? | B |
| Scope Commit with submenu and "Filter commits…" | crates/ui/src/composer/review_chip.rs:1451 | MISSING | Same | core? | B |
| Reviewer list, Auto and agents | crates/ui/src/composer/review_chip.rs:943 | MISSING | Same | core? | B |
| Reviewer model submenu, Default | crates/ui/src/composer/review_chip.rs:1190 | MISSING | Same | core? | B |
| Reviewer thinking row | crates/ui/src/composer/review_chip.rs:1324 | MISSING | Same | core? | B |
| Review now row | crates/ui/src/composer/review_chip.rs:1021 | MISSING | Same | core? | B |
| Findings card: Bug, Risk, Nit, state labels | crates/ui/src/composer/review_chip.rs:1653 | MISSING | Same | core? | B |
| Finding dismiss | crates/ui/src/composer/review_chip.rs:1757 | MISSING | Same | core? | B |
| Fix remaining | crates/ui/src/composer/review_chip.rs:1781 | MISSING | Same | core? | B |

### Claude cards and settings panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| `/context` card on Claude Code | crates/ui/src/composer/claude_cards.rs:93 | MISSING | Searched `claude_card`, `ClaudeCard`, `/context`, `ReadClaudeConfig` in src, ui: empty. Goes to the agent as text | core? | A |
| `/usage` and `/cost` card | crates/proto/src/app_commands.rs:79 | MISSING | Same | core? | B |
| `/model [name]` card | crates/ui/src/composer/claude_cards.rs:279 | MISSING | Same; zgx `/model` opens the picker only | core? | A |
| `/mcp` card | crates/proto/src/app_commands.rs:83 | MISSING | Same | core? | B |
| Terminal-only command card | crates/proto/src/app_commands.rs:85 | MISSING | Same | core? | B |
| Card retry and start from a new chat | crates/ui/src/composer/claude_cards.rs:184 | MISSING | Same | core? | B |
| Settings panel "Claude Code settings", tabs Status, Config, Stats | crates/ui/src/composer/claude_config.rs:560 | MISSING | Same | core? | B |
| Config filter, counts, `N shown`, row editing, Save | crates/ui/src/composer/claude_config.rs:811 | MISSING | Same | core? | B |
| Status pane "Asking Claude Code…" | crates/ui/src/composer/claude_config.rs:1150 | MISSING | Same | core? | B |
| Stats pane: Favorite model, Sessions, Active days, Current streak, Longest session, Tokens | crates/ui/src/composer/claude_config.rs:1218 | MISSING | Same | core? | B |
| Key hints Enter or Space change, Tab tab, Esc close | crates/ui/src/composer/claude_config.rs:735 | MISSING | Same | core? | B |
| Summary row with Reopen | crates/ui/src/composer/claude_config.rs:1377 | MISSING | Same | core? | B |

### Task completions and focus

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Task text `/` and `$` and `@` completions | crates/ui/src/composer/task_completions.rs:52 | MISSING | No Tasks in zgx; `tasks` there are shells | engine? | C |
| Type to focus: any printable key from parked focus types into the composer | crates/ui/src/shell.rs:16642 | PARTIAL | apps/zgx/ui/screens/shell/init.luau:440 only bare `i` focuses and drops the letter; other letters go to panel home | core? | A |
| Cmd+V from parked focus pastes into the composer | crates/ui/src/shell.rs:16729 | MISSING | Searched `paste` in ui/screens/shell: empty (init.luau handles no paste) | core? | A |
| Focus returns after pick or attach | crates/ui/src/composer.rs:13348 | HAVE | screens/chat/shared.luau:195 `M.focus:add(1)` in attach_files | - | A |

### Drafts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Per-chat draft swap on navigation | crates/ui/src/draft_store.rs:212 | HAVE | screens/chat/shared.luau:82 `M.show`, composer.luau:653 | - | A |
| Draft saved to disk across launches | crates/ui/src/draft_store.rs:308 | MISSING | shared.luau:4 "kept for the run, not saved across launches"; searched `composer-drafts`, `draft_store`: empty | core? | A |
| Unsent model and effort pick kept with the draft | crates/ui/src/draft_store.rs:33 | PARTIAL | shared.luau:31 M.picks per session, in memory | core? | A |
| Draft sessions for not-yet-created chats | crates/ui/src/draft_store.rs:53 | PARTIAL | composer new-chat key "" holds one new chat draft; Drafts section is sidebar region | core? | A |
| Prune drafts for deleted chats | crates/ui/src/draft_store.rs:277 | MISSING | screens/chat/shared.luau `kept` table has no prune (searched `prune`); memory only, so it ends with the run. Matters once drafts persist | core? | A |

### Footer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Stats chip: speedometer, `N turns M steps` | crates/ui/src/session_stats.rs:83 | MISSING | Searched `session_stats`, `GetSessionStats`, `Stats` in src/chat.rs, ds/composer.luau, screens/chat: empty. RPC exists | core? | A |
| Stats chip tail `· N tok/s` | crates/proto/src/stats_view.rs:73 | MISSING | Same | core? | A |
| Stats chip cache: clock, `3m`, `30s`, `cold`, warning low | crates/ui/src/session_stats.rs:128 | MISSING | Same; `cache_ttl` not found | core? | A |
| Popover "Session cost" heading | crates/ui/src/session_stats.rs:223 | MISSING | Same; Settings > Usage (src/usage.rs) is a page, not this | core? | A |
| Popover cost hero, exact, ≈ estimated, ≥ partial, "No known price" | crates/proto/src/stats_view.rs:130 | MISSING | Same | core? | A |
| Popover total `N tokens` | crates/ui/src/session_stats.rs:173 | MISSING | Same | core? | A |
| Popover split bar | crates/ui/src/session_stats.rs:175 | MISSING | Same | core? | A |
| Popover legend Input | crates/proto/src/stats_view.rs:158 | MISSING | Same | core? | A |
| Popover legend Cache read | crates/proto/src/stats_view.rs:160 | MISSING | Same | core? | A |
| Popover legend Cache write | crates/proto/src/stats_view.rs:161 | MISSING | Same | core? | A |
| Popover legend Output | crates/proto/src/stats_view.rs:163 | MISSING | Same | core? | A |
| Popover note "Excludes N turns...", "Estimated from public API prices" | crates/proto/src/stats_view.rs:149 | MISSING | Same | core? | A |
| Popover "Session statistics" heading | crates/ui/src/session_stats.rs:272 | MISSING | Same | core? | A |
| Row LLM time | crates/proto/src/stats_view.rs:107 | MISSING | Same | core? | A |
| Row Tool time | crates/proto/src/stats_view.rs:108 | MISSING | Same | core? | A |
| Row Avg time to first token (TTFT) | crates/proto/src/stats_view.rs:110 | MISSING | Same | core? | A |
| Row Tokens per second (TPS) | crates/proto/src/stats_view.rs:114 | MISSING | Same | core? | A |
| Row Cache TTL, ticking every second | crates/proto/src/stats_view.rs:122 | MISSING | Same | core? | A |
| Row Cache hit rate | crates/proto/src/stats_view.rs:125 | MISSING | Same | core? | A |
| Context ring | crates/ui/src/context_usage.rs:253 | HAVE | apps/zgx/ui/ds/composer.luau:686 ring canvas; screens/chat/composer.luau:955 `tokens = s.context_tokens` | - | A |
| Ring percent label `42%` beside it | crates/ui/src/context_usage.rs:198 | MISSING | apps/zgx ring has no text, percent only in its card | template? | A |
| Ring colour steps amber 75, red 90 | crates/ui/src/context_usage.rs:193 | HAVE | apps/zgx/ui/ds/context_usage.luau:53 `f >= 0.9`, `f >= 0.75` | - | A |
| Ring hidden until a window is reported | crates/ui/src/context_usage.rs:335 | HAVE | apps/zgx/ui/ds/composer.luau:2159 `u.window ~= nil and u.window > 0` | - | A |
| Ring opens card on click | crates/ui/src/context_usage.rs:161 | PARTIAL | apps/zgx/ui/ds/composer.luau:681 hover tooltip after 150 ms, click does nothing; no sticky card | template? | A |
| Card "Context window" head, percent, bar, lines | crates/ui/src/context_usage.rs:373 | HAVE | apps/zgx/ui/ds/context_usage.luau:84 `ds.composer.context.heading`, ProgressBar :107, `M.lines` :38 | - | A |
| Card "not reported", "no limit", "waiting" lines | crates/ui/src/context_usage.rs:358 | HAVE | apps/zgx/ui/ds/context_usage.luau:45 `no_limit`, :47 `waiting`, :49 `unreported` | - | A |
| Ring source: replicated chat usage | crates/ui/src/context_usage.rs:1 | HAVE | apps/zgx/src/chat.rs:1107 `frame.get("contextUsage")`, :3472 published | - | A |
| Ring window overridden by a chat's auto-compact budget | crates/ui/src/context_usage.rs:308 | MISSING | Searched `chat_budget` in src: empty; window is whatever the agent reports | core? | A |
| Card Compact context button, disabled reasons | crates/ui/src/context_usage.rs:129 | MISSING | Searched `Compact context`, CompactChat, RequestCompact in src, ui: empty | core? | A |
| Card "Idle for X; the prompt cache has expired." | crates/ui/src/context_usage.rs:100 | MISSING | Same | core? | A |
| Card compact section: Compacting, Agent, Background, Idle with rows Prompt cache, Compacts at, Copy started, Swaps in | crates/proto/src/stats_view.rs:185 | MISSING | Same | core? | A |
| Ring compact dot and busy colour | crates/ui/src/context_usage.rs:213 | MISSING | Same | core? | A |
| Copy chip "Compacting a copy · m:ss", "Copy ready ..." | crates/ui/src/pickers.rs:6420 | MISSING | Same | core? | A |
| Footer terminal toggle | crates/ui/src/pickers.rs:6265 | MISSING | Searched `Terminal` in ds/composer.luau, screens/chat/composer.luau: empty; /terminal and panel tab only | template? | C |
| PR badge in composer footer | crates/ui/src/pickers.rs:6443 | MISSING | Searched `chat.composer.toolbar` in plugins-builtin: empty. Hook exists (ds/composer.luau hook `chat.composer.toolbar.end`) | plugin? | C |
| Footer fold steps as width shrinks | crates/ui/src/composer.rs:14187 | HAVE | apps/zgx/ui/ds/composer.luau:10 fold levels; `fold:get() >= 3` :2024 | - | A |

### Side chats and child threads

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| New side chat, not saved until first send | crates/ui/src/shell/side_chats.rs:310 | HAVE | screens/chat/lanes.luau:187 new_side_chat, :197 "A side chat's first message: the chat made"; panel/home.luau:1128 | - | B |
| Fork chat into side tab | crates/ui/src/shell/side_chats.rs:69 | HAVE | screens/chat/lanes.luau:271 `M.fork`; panel/home.luau:1131 | - | B |
| Forking state, "Couldn't fork on host", Retry | crates/ui/src/shell/side_chats.rs:600 | HAVE | screens/chat/lanes.luau:269 "Forking…" and :281 retry_fork | - | B |
| "Start a conversation before creating a side chat." | crates/ui/src/shell/side_chats.rs:71 | HAVE | screens/chat/lanes.luau:273 `chat.lanes.need_conversation` toast | - | B |
| Side chat tab in the right pane | crates/ui/src/shell/side_chats.rs:491 | HAVE | screens/panel/init.luau:1642 `tab.kind == "side_chat"`, screens/chat/lane_tab.luau:347 own ds.Composer | - | B |
| Side chat list | crates/ui/src/shell/side_chats.rs:249 | HAVE | screens/panel/home.luau:1050 `panel-home-side`; lanes.luau:20 | - | B |
| Session lanes card from title bar | crates/ui/src/shell/side_chats.rs:249 | PARTIAL | screens/chat/lanes.luau:45 `chat_lanes_enabled` false; card built, off by flag | template? | B |
| Side chat's own context ring | crates/ui/src/shell/side_chats.rs:491 | HAVE | screens/chat/lane_tab.luau:372 `usage` | - | B |
| Deleted side chat removes its tab, closes empty pane | crates/ui/src/shell/side_chats.rs:410 | UNSURE | rg `remove`, `deleted`, `gone` in screens/panel/init.luau found no side-chat path; delete one with its tab open to settle | template? | B |
| Delegated thread line "Subagent of parent", Open parent | crates/ui/src/shell/side_chats.rs:445 | MISSING | Searched `Open parent`, `delegate` in lanes, lane_tab, home: empty | core? | A |
| Open a child by kind, pending 10 s while it arrives | crates/ui/src/shell/children.rs:5 | MISSING | Searched `pending_child`, kinds in lanes.luau: only the open-tab path | core? | A |
| Child kind marks Agent, Fork, Side chat with brand | crates/ui/src/shell/children.rs:19 | PARTIAL | screens/chat/lane_tab.luau:58 labels side_chat and subagent only; no fork or agent-thread kind | template? | A |
| Open agent of a thread by label | crates/ui/src/shell/children.rs:203 | PARTIAL | screens/chat/session.luau:276 on_open_subagent from a spawn chip only | core? | A |

### Coverage notes

- `crates/ui/src/links.rs`: no surface; link builders for workspace locators and harness conversation links.
- `crates/ui/src/workspace_links.rs`: no surface here; resolves agent-authored file links for the transcript (zgx counterpart is `screens/chat/file_links.luau`, checked by the transcript region).
- `crates/ui/src/loaders.rs`: shared spinners, cited above where they matter (upload ring). `splash_overlay` at :444 is a startup surface for the frame-nav region. `zeron_mark_loader`, `gradient_spinner`, `activity_grid` are helpers of rows above.
- `crates/ui/src/composer_dock.rs`: geometry and glide only; rows "Dock glide" and "Terminal dock reserve".
- `crates/ui/src/composer/chip.rs`: paint helpers; row "Inline mention chip painting".
- `crates/ui/src/composer/slash.rs`: holds the menu's rendering and fetching; the command names themselves live in `crates/proto/src/command_catalog.rs`, so that file is what the slash rows cite.
- `crates/ui/src/composer/background.rs` is not in my file list but the task assigns its pills to this region; another region's list has it, expect overlap and take these rows as the fine grain.
- Keep awake: no indicator exists in gpui. The engine holds `caffeinate` (`crates/engine/src/keep_awake.rs`) and the only surface is a Settings > General switch (`crates/ui/src/settings/shortcuts.rs:1423`), so no row here; the switch belongs to settings. Searched zgx for `keep.?awake`, `caffeinate`: empty.
- Not fully checked: pulse on zgx's subagent count, access row tint, whether skill labels go through `skill_display_name`. Each is marked in its row. I read code only, nothing was run. Line numbers were re-checked against the tree after the first draft.
- `crates/ui/src/transcript.rs` working trailer was read at :10791 to :11010; `compaction_wait` body not walked since its zgx verdict is MISSING whatever its words are.
- zgx-only, no gpui counterpart in these files: the footer's wallpaper tray (`apps/zgx/ui/ds/composer.luau:2211`, `class = "composer-tray"`).
- Agent kind in `@`: gpui's `crates/ui/src/composer/mentions.rs` has Threads, Tasks, attachments and Files, no separate agent rows (thread rows carry the harness mark). Agent `@` belongs to task cards, tasks-supervisor region.
- Approval in the pill (zgx `ds/composer_ask.luau` Approval with Deny and Allow, `can_always = false` at `screens/chat/asks.luau:105`) has no counterpart in my gpui files; gpui approvals are for the transcript region to compare.

Other regions' surfaces found here:
- `crates/ui/src/composer.rs:8858` PR chat chips and `pr-chat-card` mini composer: pr-git region.
- `crates/ui/src/composer.rs:14571` "What should we work on?" headline and new chat subtitle: newchat-pages region.
- `crates/ui/src/composer/annotation_chip.rs` and `crates/ui/src/annotations.rs`: annotations region, excluded per brief.
- `crates/ui/src/transcript/claude_cards.rs:337` renders the Claude cards with Retry inside the transcript: transcript region (the composer side is above).
- `crates/ui/src/home.rs` `running_agents`, Working now widget tree and `crates/ui/src/shell/intros/release.rs:889`: newchat-pages region.
- `crates/ui/src/shell.rs:13283` Subagents header with running pill: right-side or sidecar region.
- `crates/ui/src/shell/pane_tools.rs:226` is where the Review chip and findings mount: frame-nav or split region should note the slot.
- `crates/ui/src/app_rail.rs` and `crates/ui/src/account_usage.rs` usage ring on the rail: frame-nav region (the footer ring here is context only).
- `crates/ui/src/limit_card.rs` buttons shared with the limit notice: transcript or settings region.
- `crates/ui/src/quick_capture.rs` reuses task completions: tasks-supervisor or native-hosts region.
