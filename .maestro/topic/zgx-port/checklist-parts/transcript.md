## Chat header and transcript

Reading key for this region: `apps/zgx/src/chat.rs` `message()` keeps a user entry's text and image parts, an assistant entry's text, reasoning, tool, image, visual and error parts, and a system entry only if it has a `switch` part or a same-chat `handoff`. Everything else is dropped silently: `chat.rs:2565` `.or_else(|| handoff_switch(entry))?` and `chat.rs:2758` `_ => continue`. Many MISSING rows below cite these two lines.

### Chat header

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chat title in the bar | crates/ui/src/shell/tabs.rs:2528 | PARTIAL | apps/zgx/ui/screens/shell/page.luau:503 `id = "page-title"` shows agent mark and title; gpui shows them as session tabs (tab strip itself is frame-nav's row) | template? | A |
| Hand off thread button (arrows glyph) | crates/ui/src/shell/handoff.rs:57 | MISSING | Searched `handoff`, `Hand off`, `hand_off` in ui/screens, ui/account, src: only the seam reader chat.rs:2618 | core? | O |
| Hand off button dimmed while busy or no targets | crates/ui/src/shell/handoff.rs:86 | MISSING | Same search; no button to dim | core? | O |
| Hand off menu: Continue in this thread (agent and model rows, in-place switch) | crates/ui/src/shell/handoff.rs:164 | MISSING | Same search. Composer model picker may switch agents (composer-pills or model-picker region); this menu does not exist | core? | O |
| Hand off menu: Continue in a new thread | crates/ui/src/shell/handoff.rs:172 | MISSING | Searched `ContinueInNewThread`, `continue_in`: empty | core? | O |
| Hand off menu: Hand off to project (folder rows for a project-less chat) | crates/ui/src/shell/handoff.rs:180 | MISSING | Same search; empty | core? | O |
| Right pane toggle with animated sidebar glyph and shortcut tooltip | crates/ui/src/shell/tabs.rs:2481 | HAVE | apps/zgx/ui/screens/shell/title_bar.luau:154 `ds.SidebarIcon { open = props.files, side = "right", size = 16 }`; toggles via fit.toggle_panel, tooltip names cmd+r | - | - |
| +N and -N change counts on the pane toggle | crates/ui/src/shell/tabs.rs:2499 | MISSING | title_bar.luau:145 button holds the icon only. Searched `#titlebar-actions` in plugins-builtin excluding SDK docs: empty | core? | C |

### User message row (RowKind::User)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Right-aligned user bubble with markdown | crates/ui/src/transcript.rs:11301 | HAVE | apps/zgx/ui/ds/transcript.luau:1522 `UserMessage {` draws the bubble; user_message.luau passes `breaks = true` to Markdown | - | A |
| Show more and Show less on a long message (fade, chevron, a11y labels) | crates/ui/src/transcript.rs:9465 | HAVE | apps/zgx/ui/ds/user_message.luau:352 `ds.user_message.show_less`; height eases, fades at foot, Collapse and Expand labels at :331 | - | A |
| Collapsing near the end keeps the bubble in view (scroll follows the tween) | crates/ui/src/transcript.rs:4128 | UNSURE | transcript.luau holds the reading place on width change; a collapse near the end needs running to see. Settle: fold a long last prompt at the end of a chat | - | - |
| Image attachment thumbnails above the bubble, opening the lightbox | crates/ui/src/transcript.rs:10428 | HAVE | apps/zgx/ui/ds/user_message.luau:279 `thumb(a, from, group, images, shown, pictures)`; set opens via Lightbox | - | A |
| Non-image attachment chip | crates/ui/src/transcript.rs:13781 | HAVE | apps/zgx/ui/ds/user_message.luau:282 `chip(a)`: glyph tile, name, kind | - | A |
| Appshot thumbnail with its app caption | crates/ui/src/transcript.rs:10503 | HAVE | apps/zgx/ui/ds/user_message.luau:273 `ds.user_message.appshot_label`; chat.rs:2484 `split_appshots` | - | A |
| Upload progress on a sent attachment (Uploading N%, Uploading Appshot, Appshot unavailable) | crates/ui/src/transcript.rs:10608 | MISSING | Searched `Uploading`, `upload`, `progress` in user_message.luau: only a comment at :40 | core? | A |
| File mention chip inside the bubble | crates/ui/src/transcript.rs:9135 | HAVE | apps/zgx/ui/ds/markdown.luau:422 `mention_chip(span, r.a, r.x)`: file icon pill, opens in panel via session.luau:94 | - | A |
| Thread mention chip with the thread's brand mark, opens it | crates/ui/src/transcript.rs:9126 | PARTIAL | apps/zgx/ui/ds/markdown.luau:255 `assets/icons/ui/chat-round-line.svg` and session.luau:95 opens it; generic glyph, no brand mark | template? | A |
| Task mention chip with status mark, Open task | crates/ui/src/transcript.rs:13702 | MISSING | Searched `zeron-task`, `zeron_task`, `TASK_MENTION` in apps/zgx: empty | core? | C |
| Attachment chip standing in for an upload (link glyph, click previews) | crates/ui/src/transcript.rs:13747 | MISSING | Searched `attachment_mentions`, `linked` in chat.rs, markdown.luau, user_message.luau: no such handling | core? | A |
| Sent pasted-text pill with Preview | crates/ui/src/transcript.rs:8487 | PARTIAL | apps/zgx/ui/screens/chat/composer.luau:694 `its words go in the text`: the words show in the bubble; no pill or preview in the sent row | core? | A |
| Selection badge above the bubble, hover card with the passages | crates/ui/src/badges.rs:37 | PARTIAL | apps/zgx/src/chat.rs:2147 `fn quote_chip` shows a passage as a chip with a 72 char excerpt; ds/user_message.luau chip has no hover card (gpui badges.rs:63 tooltip) and no click | core? | A |
| Comments badge above the bubble, hover card with the comments | crates/ui/src/badges.rs:21 | PARTIAL | apps/zgx/src/chat.rs:2094 `fn comments_chip` parts them from the prompt as one chip; no hover card with each comment | - | C |
| Terminal badge above the bubble | crates/ui/src/badges.rs:22 | MISSING | Searched `Terminal selection`, `terminal_selection` in chat.rs: empty, block stays in the words | core? | C |
| Pull request badge above the bubble | crates/ui/src/badges.rs:20 | MISSING | Searched `PullRequest`, `Pull request` in chat.rs: empty | core? | C |
| Message from [logo] Chat caption over an agent-sent message | crates/ui/src/transcript.rs:9397 | MISSING | Searched `Message from`, `sender`, `agent_messages` in chat.rs, user_message.luau: empty | core? | A |
| From [mark] thread, clock, hairline rule; peer message as left prose, not a bubble; several senders named | crates/ui/src/transcript.rs:11169 | MISSING | Searched `fromChatId`, `from_chat` in chat.rs: empty. Such a message draws as the user's own bubble | core? | A |
| Auto-continue caption over a self-sent turn | crates/ui/src/transcript.rs:11256 | MISSING | Searched `Auto-continue` under the scope: empty | core? | A |
| Delegate wake row with Open subagent instead of a bubble | crates/ui/src/transcript.rs:5368 | PARTIAL | apps/zgx/src/chat.rs:2591 `fn handback_quotes` shows the text as a quoted user bubble; no summary row, no Open subagent | core? | A |
| Step handback reply set as a quote | crates/ui/src/transcript.rs:1814 | HAVE | apps/zgx/src/chat.rs:2480 `handback_quotes(&text).unwrap_or(text)` turns `<agent-response>` into a markdown quote | - | C |
| Supervisor wake row (Wake, N events, clock) | crates/ui/src/transcript.rs:5458 | MISSING | Searched `Wake`, `wake`, `supervisor_wake` in chat.rs, transcript.luau: only the handback comment at chat.rs:2589 | core? | C |
| Resume prompt shown as a Resumed divider with the prompt as hint | crates/ui/src/transcript.rs:1760 | MISSING | Searched `RESUME_PROMPT`, `Resumed`: empty. It draws as a user bubble with the raw prompt | core? | - |
| Handoff packet row under a re-sent first turn | crates/ui/src/transcript.rs:1847 | MISSING | chat.rs:2476 user arm filters `Some("text")` only; packet part is dropped | core? | O |
| Optimistic echo dimmed to 65% | crates/ui/src/transcript.rs:11320 | MISSING | Searched `opacity`, `waiting` in user_message.luau: empty; the bubble is full ink, the line under it says Sending | template? | - |
| A steer's user row landing mid-turn | crates/ui/src/transcript.rs:1742 | HAVE | apps/zgx/src/chat.rs:2471 `"user" =>` draws any user entry in doc order; a steer has no card of its own in gpui either | - | A |
| A steer in a long chat doesn't jump the view (Steered plus segment Complete in one commit) | crates/ui/src/transcript.rs:6634 | UNSURE | Different list engine. Settle: steer in a long chat in zgx and watch the offset | - | A |

### Hover strip under a message

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Reserved 32 lane so hover moves nothing | crates/ui/src/transcript.rs:11785 | HAVE | apps/zgx/ui/ds/transcript.luau:226 `local LANE = 32`; strip keeps height through the change | - | - |
| Timestamp on hover, user at the end, reply at the start | crates/ui/src/transcript.rs:11729 | HAVE | apps/zgx/ui/ds/transcript.luau:276 `row:get().at`, justify from `mine`; none while streaming | - | - |
| Copy message with check for 1.2 s, words only | crates/ui/src/transcript.rs:12030 | HAVE | apps/zgx/ui/ds/transcript.luau:255 `stop = ui.after(1200`; chat.rs:2656 `reply_copy_text` text parts only | - | - |
| Fork chat from here (reply hover) | crates/ui/src/transcript.rs:11984 | MISSING | transcript.luau:313 is a plugin hook, nothing built in. Searched `"ForkChat"`: empty. `sessions.fork` copies to the last reply only, behind lanes | core? | - |
| Rewind to here (user hover) | crates/ui/src/transcript.rs:11985 | MISSING | Searched `Rewind`, `RewindChat` under the scope: empty | core? | - |
| Blocked fork or rewind stays dimmed; a click explains why | crates/ui/src/transcript.rs:4760 | MISSING | Same searches, empty | core? | - |
| Rewind confirm modal (prompt returns to the composer) | crates/ui/src/shell.rs:17203 | MISSING | Same searches, empty | core? | - |

### Working trailer (renders in transcript.rs, under the last row)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Spinner, rolling flavour word (Composing, Noodling...), ticking timer | crates/ui/src/transcript.rs:10959 | HAVE | apps/zgx/ui/ds/working.luau:74 `RollText`, 21 words, rotates each 7 s; used at transcript.luau:659 | - | A |
| Sending with no timer before the turn starts | crates/ui/src/transcript.rs:10936 | HAVE | apps/zgx/ui/ds/working.luau:77 `locale.s("ds.working.sending")`; transcript.luau:409 | - | A |
| Not delivered, click to retry | crates/ui/src/transcript.rs:10833 | HAVE | apps/zgx/ui/ds/transcript.luau:381 `ds.transcript.not_delivered`; session.luau:265 `store.retry`. Wording differs: send again | - | - |
| Queued, will send automatically, warning tint | crates/ui/src/transcript.rs:10927 | MISSING | Searched `Queued`, `will send automatically` in transcript.luau, working.luau: empty. link_notice.luau says offline in the composer, not here | core? | - |
| Starting or Waking a Cloud machine | crates/ui/src/transcript.rs:10931 | MISSING | Searched `Waking the Cloud`, `Starting a Cloud`: empty | core? | - |
| Consulting advisor | crates/ui/src/transcript.rs:10938 | MISSING | Searched `Consulting`, `is_advisor`, `advisor` in chat.rs and ds: empty | core? | - |
| Live tok/s beside the timer | crates/ui/src/transcript.rs:11001 | MISSING | Searched `tok/s`, `tokenRate`, `token_rate` under the scope: empty | core? | A |

### Tool group header and tree (RowKind::ToolGroup)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Summary line (Ran 3 commands, edited 2 files, N failed) | crates/ui/src/transcript.rs:3172 | HAVE | apps/zgx/src/chat.rs:3034 `fn group_summary`; ds/activity.luau:681 `FadeText { title, roll = true` | - | - |
| Summary rolls as the group grows | crates/ui/src/transcript.rs:12727 | HAVE | apps/zgx/ui/ds/activity.luau:681 `roll = true` | - | - |
| Shimmer on the title while active | crates/ui/src/transcript.rs:3227 | PARTIAL | activity.luau:680 `status.StatusIcon { kind = "working"` before the summary; no shimmer | template? | - |
| Disclosure chevron that rotates | crates/ui/src/transcript.rs:12719 | MISSING | activity.luau:651 header button has no chevron, comment at :100 says deliberate | template? | - |
| Open while streaming, folds on settle, reader's choice kept | crates/ui/src/transcript.rs:12403 | HAVE | apps/zgx/ui/ds/activity.luau:570 `open()`, GROUPS_CHOSEN keeps it by key | - | - |
| Rows arrive one by one, connector grows | crates/ui/src/transcript.rs:12667 | HAVE | apps/zgx/ui/ds/activity.luau:719 `enter = { opacity = { 0, 1 }, y = { -6, 0 }`; trunk via tree_line | - | - |
| Rounded elbow tree off a trunk | crates/ui/src/transcript.rs:15361 | HAVE | apps/zgx/ui/ds/activity.luau:412 `tree_line.branch` with `$zeron.tree` | - | - |
| Compact mode: one work fold per turn | crates/ui/src/transcript.rs:2737 | HAVE | apps/zgx/src/chat.rs:2783 `fn compact_blocks`; session.luau:261 `prefs.compact_transcript` | - | - |
| Worked for 42s on a settled compact turn | crates/ui/src/transcript.rs:3560 | HAVE | apps/zgx/src/chat.rs:2821 `format!("Worked for {}", elapsed(secs))` | - | - |
| Worked-for hairline running out right of the label, fading in from the summary | crates/ui/src/transcript.rs:12771 | PARTIAL | Label rolls in activity.luau:681; no trailing rule, no crossfade | template? | - |
| Note rows (Wrote: narration folded into compact work) | crates/ui/src/transcript.rs:846 | PARTIAL | chat.rs:2805 narration goes into the work body as text; no Wrote row wrapping it | template? | - |
| Genus split: agent, thread, computer and device groups never mix with tools | crates/ui/src/transcript.rs:476 | PARTIAL | chat.rs:2730 `is_agent(head) != is_agent(part)` splits agents only | core? | - |

### Tool rows by kind (tool_chip_content, crates/proto/src/view.rs:759)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Run: command | crates/proto/src/view.rs:762 | HAVE | apps/zgx/src/chat.rs:3147 `"exec" => ("exec", "Ran".into(), s("command"))`; terminal glyph | - | - |
| Read: path | crates/proto/src/view.rs:763 | HAVE | apps/zgx/src/chat.rs:3148 `("read", "Read".into()`; base name, document glyph | - | - |
| Write: path | crates/proto/src/view.rs:764 | HAVE | apps/zgx/src/chat.rs:3149 `("write", "Wrote".into()` | - | - |
| Edit: path | crates/proto/src/view.rs:765 | HAVE | apps/zgx/src/chat.rs:3150 `("edit", "Edited".into()` | - | - |
| Patch: path or workspace | crates/proto/src/view.rs:767 | PARTIAL | chat.rs:3150 shares Edited; no Patch label, no workspace fallback (a patch with no path has no target) | template? | - |
| Search: pattern in path | crates/proto/src/view.rs:770 | HAVE | apps/zgx/src/chat.rs:3151 `("search", "Searched".into(), s("pattern"))`; chat.rs:3241 full text with path on open | - | - |
| Glob: pattern | crates/proto/src/view.rs:776 | HAVE | apps/zgx/src/chat.rs:3152 `("glob", "Listed".into()` | - | - |
| Fetch: url | crates/proto/src/view.rs:777 | HAVE | apps/zgx/src/chat.rs:3153 `("web", "Fetched".into(), s("url"))` | - | - |
| Web: query | crates/proto/src/view.rs:778 | HAVE | apps/zgx/src/chat.rs:3154 `("web", "Searched the web".into()` | - | - |
| Todo: N/M done | crates/proto/src/view.rs:781 | PARTIAL | chat.rs:3155 `"Updated the plan".into(), None`: items on open at :3250; no count on the row | template? | - |
| MCP: server and tool, widget glyph | crates/proto/src/view.rs:792 | PARTIAL | chat.rs:3161 `"Used".into(), Some(format!("{}.{tool}"` with the terminal glyph (kind exec) | template? | - |
| MCP zeron tool's action label (tools::action_label) | crates/proto/src/view.rs:791 | MISSING | chat.rs:3161 prints `zeron.<tool>`; searched `action_label`: empty | core? | A |
| Advisor row: chat glyph, no expand | crates/ui/src/transcript.rs:1043 | MISSING | Searched `advisor` in chat.rs, activity.luau: empty. Reads Used and opens its input | core? | - |
| Cloud setup rows and summary (Set up or Woke the Cloud machine) | crates/proto/src/view.rs:801 | MISSING | Searched `cloud`, `Cloud` in chat.rs: empty; rows read as Used | core? | - |
| Skill row: name instead of the word skill | crates/proto/src/view.rs:806 | MISSING | chat.rs:3169 `("exec", "Used".into(), Some(name))` shows Used Skill. Searched `skill_name`, `skillName`: empty | core? | B |
| Skill name in violet, click opens SKILL.md | crates/ui/src/transcript.rs:15152 | MISSING | Searched `skillPath`, `skill_path`, `SKILL.md` outside tests: empty | core? | B |
| Unknown tool: Tool, name | crates/proto/src/view.rs:807 | HAVE | apps/zgx/src/chat.rs:3169 `("exec", "Used".into(), Some(name))`; input on open at :3264 | - | - |
| Wait for agents: bot glyph | crates/ui/src/transcript.rs:14597 | MISSING | Searched `Wait for agents`: empty | template? | A |
| Computer rows: action label, app icon, grouped by app | crates/ui/src/transcript.rs:14909 | MISSING | Searched `computer` in chat.rs: one unrelated path comment at :1309. Reads Used zeron.computer | core? | B |
| Computer call: named arguments, never raw input | crates/ui/src/transcript.rs:1118 | MISSING | chat.rs:3263 `input(format!(...))` prints the MCP input as JSON, typed text included. gpui's comment says this can be a credential | core? | B |
| Computer JS action rows, hidden output | crates/ui/src/transcript.rs:2125 | MISSING | Same search; output shown as any tool's | core? | B |
| Device rows: label, detail, smartphone glyph | crates/ui/src/transcript.rs:14889 | MISSING | Searched `device_call`, `smartphone` in chat.rs, activity.luau GLYPH: empty | core? | D |
| Thought process row | crates/ui/src/transcript.rs:817 | HAVE | apps/zgx/src/chat.rs:3136 `"Thought process"`; activity.luau:220 `thought_row` renders the words as markdown. Differs by owner's choice (comment at :206): one fold, faded at the foot | - | - |
| Thought fold: Show all N lines, Show fewer lines | crates/ui/src/transcript.rs:12589 | HAVE | apps/zgx/ui/ds/activity.luau:282 `ds.activity.show_all_lines`; gpui keeps the tail open while streaming, zgx doesn't, per same comment | - | - |

### Tool row parts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Failed row in danger tint | crates/ui/src/transcript.rs:15033 | HAVE | apps/zgx/ui/ds/activity.luau:373 `if now().failed then "$danger"` | - | - |
| Running row's glyph is the loader | crates/ui/src/transcript.rs:15233 | HAVE | apps/zgx/ui/ds/activity.luau:459 `ui.show(running, status.StatusIcon { kind = "working"` | - | - |
| File badge: file-type icon well and base name | crates/ui/src/transcript.rs:15079 | PARTIAL | activity.luau:485 `FadeText` prints base name in mono; no icon, no pill | template? | - |
| Click file badge opens the file, without toggling | crates/ui/src/transcript.rs:15133 | MISSING | activity.luau:442 whole row toggles only; searched `open_file` in activity.luau: empty | core? | - |
| +N and -N on the row | crates/ui/src/transcript.rs:15185 | HAVE | apps/zgx/ui/ds/activity.luau:503 `+{now().added or 0}`, :519 removed; from diffStats at chat.rs:3213 | - | - |
| Trailing chevron shown on row hover | crates/ui/src/transcript.rs:15265 | MISSING | activity.luau:415 button has no trailing glyph | template? | - |
| Open: whole call block | crates/ui/src/transcript.rs:13043 | HAVE | apps/zgx/ui/ds/activity.luau:158 `call_block`, chat.rs:3228 `fn call_text` writes it as gpui's call_block | - | - |
| Open: output code block with counted tail | crates/ui/src/transcript.rs:14618 | HAVE | apps/zgx/ui/ds/tool_detail.luau:451 `ds.tool_detail.more_lines`, fold at 10 lines | - | - |
| Show full output (size), Loading, Couldn't load, retry | crates/ui/src/transcript.rs:12544 | HAVE | apps/zgx/ui/ds/tool_detail.luau:679 `ds.tool_detail.show_full`, locale :529 show_full_size, :530 loading_full; src/tool_details.rs:74 `chat.tool_blob` calls `FetchToolBlob` | - | - |
| Show full diff | crates/ui/src/transcript.rs:12534 | HAVE | apps/zgx/ui/ds/tool_detail.luau:679 `what = c.what`; tool_details.rs:118 `.diff` ref | - | - |
| Stats rows; opening an edit fetches its diff at once | crates/ui/src/transcript.rs:13019 | PARTIAL | tool_detail.luau:30 `a diff, from a line under the detail`: stats show, then a second click. Output does fetch on open | template? | - |
| Inline diff: hunks, dual numbers, signs, washes | crates/ui/src/transcript.rs:14618 | HAVE | apps/zgx/ui/ds/tool_detail.luau:37 lines drawn from ds/git, :86 two numbers and sign, 600 line cap at tool_details.rs:38 | - | - |
| Syntax colour in inline diffs | crates/ui/src/transcript.rs:12147 | MISSING | Searched `Syntax`, `syntax`, `tokens` in tool_detail.luau: empty | template? | - |
| Image previews in an open tool row (Loading image, Image unavailable, click opens lightbox, menu) | crates/ui/src/transcript.rs:8803 | MISSING | Searched `image`, `picture` in tool_detail.luau, tool_details.rs: empty. Backing logic crates/ui/src/tool_images.rs:120 | core? | A |
| Lines selectable and copyable | crates/ui/src/transcript.rs:14618 | HAVE | apps/zgx/ui/ds/transcript.luau:1558 `SelectionMenu {` holds the list; activity.luau:166 call text has no `selectable = false`, only the row button at :429 does | - | - |

### Sub-agent, delegate and thread rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Spawn row opens the subagent's transcript | crates/ui/src/transcript.rs:12923 | HAVE | apps/zgx/ui/ds/activity.luau:444 `open_subagent(sub)`; session.luau:276 `lanes.open_subagent` | - | A |
| Spawn card: bordered, brand or model mark tile | crates/ui/src/transcript.rs:15887 | MISSING | activity.luau:93 `agent = "bot"` plain tree row. Searched `subagent_model`, `agent_brand` in chat.rs: empty | core? | A |
| Spawn card: model or agent-type tag on the right | crates/ui/src/transcript.rs:15209 | MISSING | Searched `spawnTag`, `subagentModel`: empty | core? | A |
| Spawn card: running mini spinner, failed danger tint | crates/ui/src/transcript.rs:15233 | PARTIAL | chat.rs:3203 carries `subagentStatus`; activity.luau:459 shows a loader only for the group's last row, status unused | template? | A |
| Spawn card: accent border while its tab is open; open arrow tile | crates/ui/src/transcript.rs:15279 | MISSING | activity.luau:415 row has no such state | template? | A |
| Agent spawn groups stay always open, no fold | crates/ui/src/transcript.rs:518 | PARTIAL | chat.rs:2730 keeps agents in their own group, but activity.luau folds it under a header on settle | template? | A |
| Delegate chip: harness mark, title, role and model, state and elapsed, spinner, open arrow | crates/ui/src/transcript.rs:15697 | MISSING | Searched `delegate_task`, `delegateTask` under the scope: empty; `is_agent` at chat.rs:3028 matches Agent only, so it reads Used zeron.delegate_task | core? | A |
| Route badge on delegate and thread rows | crates/ui/src/transcript.rs:12839 | MISSING | Searched `delegateRoute`, `delegate_route`, `route_badge`: empty | core? | A |
| Native route row with Open subagent | crates/ui/src/transcript.rs:4866 | MISSING | Same searches, empty | core? | A |
| Started thread line, title, Open, hairline | crates/ui/src/transcript.rs:15632 | MISSING | Searched `create_thread`, `Started thread`: empty | core? | A |
| Message to [logo] Chat or Couldn't message (RowKind::SentMessage), dim while pending | crates/ui/src/transcript.rs:11329 | MISSING | Searched `send_message`, `agent_messages` in chat.rs: empty; reads Used zeron.send_message | core? | A |
| Limit card under a delegate: Switch to X or Wait, countdown bar, Cancel, act button | crates/ui/src/limit_card.rs:96 | MISSING | Searched `limitResume`, `LimitOffer`, `resolve_offer`, `auto.resume` under the scope: empty. Wiring crates/ui/src/transcript.rs:5239 | core? | B |
| Limit notice in a chat's own composer | crates/ui/src/composer/limit_notice.rs:1 | MISSING | Same search; composer-pills owns the row, repeated for the limit card's other half | core? | B |

### Error and question rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Error chip with label Error | crates/ui/src/transcript.rs:14171 | PARTIAL | apps/zgx/src/chat.rs:2757 `format!("> {}", part["message"]`: a blockquote in the reply; no chip, no label | core? | - |
| Signed out or Limit reached label, Log in button | crates/ui/src/transcript.rs:14179 | MISSING | Searched `Log in`, `Limit reached`, `Signed out`, `SignIn` in transcript.luau, screens/chat, chat.rs: empty | core? | B |
| Answered or closed question record: header, answer lines | crates/ui/src/transcript.rs:14433 | MISSING | chat.rs:2758 `_ => continue` drops `input` parts from replies; the composer shows only the pending ask | core? | A |
| Awaiting your answer row | crates/ui/src/transcript.rs:14491 | MISSING | Same drop. The pending panel is composer-pills, chat.rs:3335 | core? | A |

### Secret card (RowKind::SecretRequest)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Card: label, reason with links, masked field, placeholder | crates/ui/src/transcript/secret_card.rs:111 | PARTIAL | apps/zgx/src/chat.rs:3363 `The Zeron app's own card takes this secret: it isn't typed here.` as a composer question; no field | core? | B |
| Save securely | crates/ui/src/transcript/secret_card.rs:229 | MISSING | chat.rs:1529 `if decision != "deny" { return Err("failed")`; no way to answer | core? | B |
| Decline | crates/ui/src/transcript/secret_card.rs:288 | PARTIAL | chat.rs:1533 `AnswerSecret` works for deny, reached from the composer ask, not a card | template? | B |
| Kept out of chat note, 24 hours | crates/ui/src/transcript/secret_card.rs:7 | MISSING | Searched `Kept out of chat`, `private file`: empty | core? | B |
| Settled status row: Secret saved, Declined, Timed out, Cancelled | crates/ui/src/transcript/secret_card.rs:135 | MISSING | chat.rs:2758 drops the part once settled; searched `Secret saved`: empty | core? | B |

### Computer cards in the transcript

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Consent card (scope, app, Allow, Decline, Always) | crates/ui/src/transcript.rs:13863 | MISSING | Part dropped from the transcript at chat.rs:2758. Searched `Consent`, `consent` in chat.rs, screens/chat, transcript.luau, composer_ask.luau: empty; native-hosts owns the feature | core? | B |
| Bring to foreground card | crates/ui/src/transcript.rs:13979 | MISSING | Searched `Foreground`, `foreground` in the same files: empty | core? | B |
| Notices: Paused, Revoked, Left open with Show, Unavailable | crates/ui/src/transcript.rs:14037 | MISSING | System entries dropped at chat.rs:2565 | core? | B |
| Control denied notice with action | crates/ui/src/transcript.rs:14095 | MISSING | Same; searched `is_control_denied` equivalent: empty | core? | B |
| Setup required: Computer control needs X, Set up; Computer control is ready | crates/ui/src/transcript.rs:14121 | MISSING | Same drop; searched `Computer control`: empty | core? | B |

### Plan cards

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Plan proposal card with its steps | crates/ui/src/plan_proposal.rs:244 | PARTIAL | chat.rs:3343 `_ => "Allow this?"`: header Approve plan with Yes and No passes `is_approval` (chat.rs:3313), so it is the composer's approval, with the question's words. Steps come only as a tool row reading Used. Searched `proposal`, `ExitPlanMode`: empty | core? | - |
| Approve | crates/ui/src/plan_proposal.rs:267 | PARTIAL | Reachable as Allow once in that approval, chat.rs:1541 `"once" or "always"` answers Yes; a denial answers No. No card button | core? | - |
| Approve as Task (with disabled tooltip) | crates/ui/src/plan_proposal.rs:286 | MISSING | Searched `Approve as`: empty | core? | C |
| Edit plan | crates/ui/src/plan_proposal.rs:314 | MISSING | Searched `Edit plan`, `EditPlan`: empty | core? | - |
| Status pills: Waiting for your approval, Approving, Running here, Not approved | crates/ui/src/plan_proposal.rs:334 | MISSING | Same search, empty | core? | - |
| Task line, Step N of M pill, Open in Tasks | crates/ui/src/plan_proposal.rs:407 | MISSING | Searched `Open in Tasks`: empty | core? | C |
| Plan estimate card: Plan ready or approved, child count, model, agent picks | crates/ui/src/plan_estimate.rs:133 | MISSING | Searched `estimate`, `Relative`, `PlanPreview` under the scope: only scroll estimates in transcript.luau and markdown.luau | core? | C |
| Relative cost line, fallback explanation | crates/ui/src/plan_estimate.rs:340 | MISSING | Same search, empty | core? | C |
| Edit routing; Approve or Start with fallback | crates/ui/src/plan_estimate.rs:392 | MISSING | Same search, empty | core? | C |

### Review

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Review findings with per-finding Fixed, Skipped, Open | crates/ui/src/composer/review_chip.rs:104 | MISSING | Searched `StartReview`, `ResolveReviewFindings`, `FindingState`: empty. Renders in the composer area, not transcript.rs; severity colours from crates/ui/src/review.rs:56 | core? | B |

### Compaction (RowKind::Classifier, RowKind::Compaction, trailer wait)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Compaction queued, starts when the turn settles | crates/ui/src/transcript/compaction_card.rs:612 | MISSING | Searched `Compacted`, `compaction`, `classifier`, `CompactChat`, `RequestCompact` under the scope: empty. System entries dropped at chat.rs:2565 | core? | A |
| Checking whether to compact, with harness chip and timer | crates/ui/src/transcript/compaction_card.rs:171 | MISSING | Same search | core? | A |
| Checking the agent's note | crates/ui/src/transcript/compaction_card.rs:169 | MISSING | Same search | core? | A |
| Compacting with Carry over or New task tag, tokens, elapsed against the usual time | crates/ui/src/transcript/compaction_card.rs:638 | MISSING | Same search | core? | A |
| Compacted card: pre to post tokens, duration, verdict tag, chevron | crates/ui/src/transcript/compaction_card.rs:800 | MISSING | Same search | core? | A |
| Compacted in the background, Swapped in tag, N turns as text | crates/ui/src/transcript/compaction_card.rs:798 | MISSING | Same search | core? | A |
| Not compacted, context kept | crates/ui/src/transcript/compaction_card.rs:813 | MISSING | Same search | core? | A |
| Not compacted, the classifier gave no answer | crates/ui/src/transcript/compaction_card.rs:818 | MISSING | Same search | core? | A |
| Classifier decision row | crates/ui/src/transcript/compaction_card.rs:823 | MISSING | Same search | core? | A |
| Open panel: WHAT THE AGENT KEPT, Summary, Carried over, nothing carried | crates/ui/src/transcript/compaction_card.rs:951 | MISSING | Same search | core? | A |
| Open panel: CLASSIFIER, Decision, Reason, Decided by, Context, Tokens | crates/ui/src/transcript/compaction_card.rs:1065 | MISSING | Same search | core? | A |
| Open panel: what the classifier saw, First look, Second look, Reply | crates/ui/src/transcript/compaction_card.rs:1061 | MISSING | Same search | core? | A |
| Plain compaction divider (idle, agent), expanding what was kept | crates/ui/src/transcript/compaction_card.rs:1170 | MISSING | Same search | core? | A |
| Rule animation: fill and fade as phases morph, icon crossfade | crates/ui/src/transcript/compaction_card.rs:340 | MISSING | Same search | template? | A |
| Resume compaction card on an idle large Claude chat | crates/ui/src/composer.rs:6908 | MISSING | Searched `resume_compaction`, `RESUME_COMPACTION`: empty. Composer-pills owns it, listed since the brief names it | core? | A |

### Markers and dividers

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| System divider: centred label, hairlines, info glyph with hint tooltip | crates/ui/src/transcript.rs:14225 | MISSING | System entries other than a switch dropped at chat.rs:2565 | core? | - |
| Forked from X divider, opens the source | crates/ui/src/transcript.rs:14295 | MISSING | chat.rs:2758 drops a `fork` part. Searched `Forked from`: empty | core? | - |
| Sidechat of X divider | crates/ui/src/transcript.rs:11692 | MISSING | Same; searched `Sidechat of`: empty | core? | B |
| Switch seam [logo] From to [logo] To | crates/ui/src/transcript.rs:14396 | HAVE | apps/zgx/ui/ds/transcript.luau:331 `seam(m)`; chat.rs:2563 reads the `switch` part, marks from harness | - | O |
| Handoff divider naming both sides, view or hide | crates/ui/src/transcript.rs:12184 | PARTIAL | chat.rs:2618 `handoff_switch` draws same-chat handoff as the seam; no toggle | core? | O |
| Continued from X, Context handoff | crates/ui/src/transcript.rs:12206 | MISSING | chat.rs:2622 `if !route["sourceChatId"].is_null() { return None;` drops it | core? | O |
| Open handoff: From, To, Context fields, Transferred context, footnote | crates/ui/src/transcript.rs:12294 | MISSING | Searched `Transferred context`: empty | core? | O |

### Claude cards (RowKind::ClaudeCommand, ClaudeConfigSummary)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| /context card: bar, legend, Autocompact buffer, Free | crates/ui/src/transcript/claude_cards.rs:448 | MISSING | Searched `claude_config`, `Compact now`, `Manage tools`, `Copy as Markdown` under the scope (the last only in ui/demos): empty. Dropped at chat.rs:2565 | core? | A |
| /context actions: Compact now, Manage tools, Context settings | crates/ui/src/transcript/claude_cards.rs:635 | MISSING | Same search | core? | A |
| /usage card: Last 24h and 7d, What uses your limits, Open Usage page | crates/ui/src/transcript/claude_cards.rs:713 | MISSING | Same search | core? | B |
| /model card | crates/ui/src/transcript/claude_cards.rs:898 | MISSING | Same search | core? | A |
| /mcp card, Manage in Settings | crates/ui/src/transcript/claude_cards.rs:976 | MISSING | Same search | core? | - |
| Pending card with timer; generic command output card, Retry | crates/ui/src/transcript/claude_cards.rs:359 | MISSING | Same search | core? | A |
| Card chrome: fold toggle, Copy as Markdown with Copied, Raw | crates/ui/src/transcript/claude_cards.rs:92 | MISSING | Same search | core? | A |
| Only runs in Claude Code's terminal notice | crates/ui/src/transcript/claude_cards.rs:1068 | MISSING | Same search | core? | A |
| Claude config summary row, opens the config | crates/ui/src/composer/claude_config.rs:1296 | MISSING | Same search. Wiring at crates/ui/src/transcript.rs:11643 | core? | A |

### HTML cards

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| html_render page card: globe, title, expand, page live above the reply | crates/ui/src/transcript/html_card.rs:480 | MISSING | Searched `html_render`, `HtmlRender`, `html_preview`, `HtmlPreview`, `WatchHtml`, `PublishHtml` under the scope: empty. Reads Used zeron.html_render. Sanitised page build crates/ui/src/html_render.rs:1 | engine? | A |
| Page height follows content, capped at the agent's | crates/ui/src/transcript/html_card.rs:497 | MISSING | Same search | engine? | A |
| Page unavailable: not available on this device; macOS-only note | crates/ui/src/transcript/html_card.rs:568 | MISSING | Same search | core? | A |
| Live localhost card: label, webview in the thread | crates/ui/src/transcript/html_card.rs:583 | MISSING | Same search. src/previews.rs lists ports for the panel only, no transcript card | engine? | A |
| Live card: Reload | crates/ui/src/transcript/html_card.rs:679 | MISSING | Same search | engine? | A |
| Live card: open in browser arrow | crates/ui/src/transcript/html_card.rs:687 | MISSING | Same search | core? | A |
| Live card: X is not responding, Retry | crates/ui/src/transcript/html_card.rs:728 | MISSING | Same search | core? | A |
| Live card on another device: Running on X | crates/ui/src/transcript/html_card.rs:605 | MISSING | Same search | core? | A |
| Expanded sheet: title, Live and Source, Close | crates/ui/src/transcript/html_card.rs:1171 | MISSING | Same search | engine? | A |
| Sheet: Save .html | crates/ui/src/transcript/html_card.rs:1175 | MISSING | Same search | core? | A |
| Sheet: Open in browser (live page) | crates/ui/src/transcript/html_card.rs:1181 | MISSING | Same search | core? | A |
| html_open card under a reply naming .html: Website, path, page title | crates/ui/src/transcript.rs:10062 | MISSING | Searched `html_open`, `Website ·`: empty (`Open in` hits only browser and files words). Target parse crates/ui/src/html_open.rs:28 | core? | A |
| html_open: Open in split button with app icon, app chooser, Finding apps, Zeron | crates/ui/src/transcript.rs:10116 | MISSING | Same search | core? | A |
| html_open menu: Reveal in Finder, Copy path | crates/ui/src/transcript.rs:10275 | MISSING | Same search | core? | A |
| html_open disabled: on another device, no longer on disk | crates/ui/src/transcript.rs:10089 | MISSING | Same search | core? | A |

### Images and visuals

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Generated or shown image in a reply, keeping its shape | crates/ui/src/transcript.rs:9836 | HAVE | apps/zgx/ui/ds/transcript.luau:518 `ReplyPicture.Single`; chat.rs:2710 `kind == Some("image")`; sized per reply_picture.luau header | - | - |
| Several images in a row on a tray | crates/ui/src/reply_images.rs:180 | HAVE | apps/zgx/ui/ds/transcript.luau:515 `ReplyPicture.Run` | - | - |
| Markdown image from the chat's folder; refuses URLs | crates/ui/src/reply_images.rs:1 | HAVE | apps/zgx/ui/screens/chat/reply_images.luau:73 `has_scheme(src) then return nil`, :77 refuses network paths; session.luau:27 wires it | - | - |
| Loading image, Image unavailable states | crates/ui/src/transcript.rs:9876 | HAVE | apps/zgx/ui/ds/reply_picture.luau:707 `ds.reply_picture.not_shown`; frame holds its place while loading | - | - |
| Image right-click: Copy path, Copy image | crates/ui/src/transcript.rs:9060 | HAVE | apps/zgx/ui/ds/reply_picture.luau:602 `ds.reply_picture.copy_image_menu`, :607 copy_path, :612 show_in_finder; host src/images.rs:21 | - | - |
| Lightbox: fitted, scrim, click or Esc closes, focus returns | crates/ui/src/image_viewer.rs:1 | HAVE | apps/zgx/ui/ds/transcript.luau:1551 `Lightbox.Host()` mounts ds/lightbox.luau, whose header documents scrim, Escape, focus return | - | A |
| Lightbox: pinch, cmd-scroll zoom about the pointer, drag pans, bounded | crates/ui/src/image_viewer.rs:81 | HAVE | apps/zgx/ui/ds/lightbox.luau:1084 `if e.cmd or e.ctrl then` zoom_to at the pointer; drag press at :1032, keys at :784 | - | A |
| Downscaled huge image preview (MAX_RASTER_SIDE, decode bounds, too large message) | crates/ui/src/image_media.rs:287 | UNSURE | zgx decodes in the host's `ui.image`; files.rs:422 has a too large message for Files, reply_picture has none. Settle: show a 10000 px image in a reply and watch memory | - | - |
| show_visual inline; nodes stack, grid, text, rule, space, stat, table, chart, canvas, scene, shader, button, tabs, toggle, slider, link | crates/ui/src/visuals.rs:623 | HAVE | apps/zgx/ui/ds/transcript.luau:496 `Visual { id = b.id`; ds/visual.luau header draws the same node set, host src/visuals.rs | - | - |
| Loading visual; failed visual line; Copy error | crates/ui/src/visuals.rs:513 | HAVE | apps/zgx/ui/ds/visual.luau:1082 `ds.visual.loading`, :353 `ds.visual.copy_error`; transcript.luau:523 display_failed | - | - |
| Mermaid: fence drawn as a diagram | crates/ui/src/markdown/render.rs:2543 | MISSING | ds/markdown.luau:864 comment names only a plugin slot `.md-code.lang-mermaid`; searched `mermaid` elsewhere: docs and emoji only. Logic crates/ui/src/markdown/mermaid.rs:78, mermaid_cache.rs:93 | plugin?/core? | - |
| Mermaid: Show source or Show diagram toggle | crates/ui/src/markdown/render.rs:2571 | MISSING | Same search | plugin?/core? | - |
| Mermaid: failure notice with reason, source kept | crates/ui/src/markdown/render.rs:2552 | MISSING | Same search | plugin?/core? | - |
| Mermaid: click enlarges in the lightbox | crates/ui/src/transcript.rs:9780 | MISSING | Same search | plugin?/core? | - |

### Markdown

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Headings, paragraphs, lists, quotes, rule | crates/ui/src/markdown/render.rs:590 | HAVE | apps/zgx/ui/ds/markdown.luau:929 `b.t == "quote"`, :937 `b.t == "hr"`; rhythm in its header | - | - |
| Task list markers in a reply | crates/ui/src/markdown/render.rs:662 | HAVE | apps/zgx/ui/ds/markdown.luau:162 `task_of`; without `task` shows its marks, as gpui's transcript passes tasks None | - | - |
| Code block with syntax colour | crates/ui/src/markdown/render.rs:2794 | HAVE | apps/zgx/ui/ds/markdown.luau:525 `Syntax.lines(text, lang)` | - | - |
| Code block language label | crates/ui/src/markdown/render.rs:2733 | HAVE | apps/zgx/ui/ds/markdown.luau:580 `Syntax.name(props.lang)` | - | - |
| Code block Copy, Copied for 1.2 s | crates/ui/src/markdown/render.rs:2659 | HAVE | apps/zgx/ui/ds/markdown.luau:616 `ds.markdown.copied`, on_click at :608 | - | - |
| Code block Fit content toggle, kept across launches | crates/ui/src/markdown/render.rs:2853 | HAVE | apps/zgx/ui/ds/markdown.luau:472 `ui.persist("markdown_code_fit", false)`, button at :589 | - | - |
| Code block sideways scrolling with its own hover scrollbar | crates/ui/src/markdown/render.rs:252 | PARTIAL | apps/zgx/ui/ds/markdown.luau:628 `fade_x = { 16, 32 }`: scrolls and fades; no custom bar | template? | - |
| Table: frame, quiet header, columns by widest, sideways scroll | crates/ui/src/markdown/render.rs:949 | HAVE | apps/zgx/ui/ds/markdown.luau:939 `b.t == "table"`, :974 `fade_x`; rule in header | - | - |
| Math, inline and display, zatex | crates/ui/src/markdown/render.rs:808 | HAVE | apps/zgx/ui/ds/markdown.luau:858 `Math.Display(b.text`; host apps/zgx/src/math.rs; logic crates/ui/src/markdown/math.rs:66 | - | - |
| Math settings honoured: off shows source, font, size | crates/ui/src/markdown/math.rs:61 | HAVE | apps/zgx/ui/ds/math.luau:20 `M.render = ui.persist("math_render", true)`; settings at screens/settings/appearance.luau:388 | - | - |
| Math copies its TeX in a selection | crates/ui/src/markdown/render.rs:808 | UNSURE | ds/math.luau says screen readers hear TeX; canvas selection not visible in code. Settle: select across a formula and paste | - | - |
| Inline code chip | crates/ui/src/markdown/render.rs:1205 | HAVE | apps/zgx/ui/ds/markdown.luau:410 `span.bg = "$zeron.code.wash"`, radius 4.5 | - | - |
| Inline code naming a real file becomes a link (disk probe) | crates/ui/src/markdown/inline_code_links.rs:68 | MISSING | markdown.luau:408 code runs carry no link unless `r.a`; searched `code span`, `inline code` for a linker: none | core? | A |
| Web link: click opens in Zeron or browser per setting | crates/ui/src/markdown/render.rs:208 | HAVE | apps/zgx/ui/ds/markdown.luau:433 `span.href = target`, :435 `Links.take(target)`; ds/links.luau:91 `M.open` falls back to `open_url` | - | - |
| Bare URLs autolinked | crates/markdown/src/parser.rs:677 | HAVE | apps/zgx/ui/ds/markdown.luau:277 `autolinked` | - | - |
| Hover destination card with the URL | crates/ui/src/markdown/link_destination.rs:26 | MISSING | markdown.luau:416 link span has hover style only; searched `destination` in markdown.luau, links.luau: empty | template? | - |
| Long link text truncated with ellipsis to fit | crates/ui/src/markdown/link_presentation.rs:108 | MISSING | Searched `truncate`, `ellipsis` in markdown.luau spans: empty | template? | - |
| Resolved file link gets a trailing file glyph | crates/ui/src/markdown/link_presentation.rs:286 | MISSING | markdown.luau:257 icon only for `zeron-file:` and `zeron-chat:` mentions, not plain path links | template? | A |
| Paragraph that is one file link renders as a file row with icon tile | crates/ui/src/markdown/render.rs:2528 | MISSING | Same read, no sole-file case | template? | A |
| File link click opens in the panel, with line | crates/ui/src/markdown/render.rs:174 | HAVE | apps/zgx/ui/screens/chat/session.luau:106 `panel.open_file` with line, column, end_line; resolver file_links.luau | - | A |
| Web link menu: Open in Zeron, Open in external browser, Copy link address | crates/ui/src/markdown/link_interaction.rs:431 | HAVE | apps/zgx/ui/ds/links.luau:119 `M.web_items`: Open, the other place, Copy link | - | - |
| Web link menu: Open links in Zeron checkbox | crates/ui/src/markdown/link_interaction.rs:511 | MISSING | ds/links.luau web_items has no setting row; `app_first()` reads it only | template? | - |
| File link menu: Open in Zeron, Open with default app, Show in folder, Copy file path | crates/ui/src/markdown/link_interaction.rs:448 | PARTIAL | apps/zgx/ui/screens/chat/link_menu.luau:53 `Links.file { open, reveal, path }`; lacks Open with default app | template? | - |
| Keyboard in link menu: Tab, arrows, Esc | crates/ui/src/markdown/link_interaction.rs:336 | HAVE | apps/zgx/ui/ds/context_menu.luau:445 `k == "ArrowDown"`, :466 Escape; ds/menu_at.luau opens these menus. Tab key not confirmed | - | - |
| Streaming: only new blocks rebuilt | crates/ui/src/transcript.rs:1288 | HAVE | apps/zgx/ui/ds/transcript.luau:550 `key = if m.streaming then` incremental parse, block ids stable | - | - |
| Open markers mended while streaming | crates/ui/src/transcript.rs:2312 | UNSURE | Only markdown.luau:7 header says so; the work is inside zgx's `ui.markdown`, not found in this checkout. Settle: stream `**bold` split across chunks | - | - |
| Veil: each new chunk fades in; reduced motion none; existing text doesn't replay | crates/ui/src/markdown/veil.rs:18 | MISSING | Searched `veil`, `Veil` under the scope: only unrelated wall tokens in ds/tokens.luau:525. Markdown commits instantly | template?/core? | - |
| Private text | none | HAVE | zgx-only, no gpui surface: searched `private`, `blur`, `hide_email`, `PrivateText` in crates/ui/src. apps/zgx/ui/ds/private_text.luau:29 `M.hidden = ui.persist("private_text_hidden", true)` blurs emails in Settings; not used in the transcript | - | - |

### List, scroll, selection, find

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Virtualized transcript, thousands of rows | crates/ui/src/transcript.rs:16269 | HAVE | apps/zgx/ui/ds/transcript.luau:1563 `ui.list {` with measured rows, overscan 3 | - | - |
| Stick to the end as a reply grows; scrolled up stays | crates/ui/src/transcript.rs:6221 | HAVE | apps/zgx/ui/ds/transcript.luau:1706 `follow = true`, `at_end`. Spring versus list engine feel not compared | - | - |
| Send glide: prompt rises to the top, runway under it | crates/ui/src/transcript.rs:4144 | HAVE | apps/zgx/ui/ds/transcript.luau:875 `glide_from`, runway `need()` at :1395, sent-here rule at :692 | - | A |
| Per-chat scroll place restored | crates/ui/src/transcript.rs:4276 | HAVE | apps/zgx/ui/screens/chat/session.luau:138 `places[left] = shared.anchor:peek()`; transcript.luau `put_back` | - | A |
| Reading place holds as the width changes | crates/ui/src/transcript.rs:4224 | HAVE | apps/zgx/ui/ds/transcript.luau:1077 `reading`, keep_reading at :1158 | - | - |
| Jump to latest pill above the composer (gpui words: Scroll to bottom) | crates/ui/src/shell.rs:18115 | HAVE | apps/zgx/ui/ds/transcript.luau:1777 `ds.transcript.jump_to_latest`; New reply with status dot while writing at :1796 | - | - |
| Edge fades under title bar and composer | crates/ui/src/transcript.rs:16285 | HAVE | apps/zgx/ui/ds/transcript.luau:1716 `fade = function()` | - | - |
| Transcript opening states: Opening, Syncing, Reconnecting, ring spinner | crates/ui/src/transcript.rs:5943 | PARTIAL | apps/zgx/ui/screens/chat/session.luau:67 `loading()` skeleton rows; no words | template? | - |
| Offline: this chat loads when you're back online | crates/ui/src/transcript.rs:5954 | HAVE | apps/zgx/ui/screens/chat/session.luau:209 `k == "offline"` EmptyState with Retry | - | - |
| Selection across messages, drag and copy | crates/ui/src/markdown/selection.rs:21 | HAVE | apps/zgx/ui/ds/transcript.luau:1558 `SelectionMenu {`, :1572 `row_text` copies rows scrolled away | - | - |
| Selection action: gpui Add to chat, Ask in side chat | crates/ui/src/annotations.rs:479 | PARTIAL | apps/zgx/ui/ds/transcript.luau:1362 `ds.transcript.mention`, :1363 attach; session.luau:264 wires both to the composer. Same add-to-chat job; no Ask in side chat, comment or highlight (annotations region) | core? | A |
| Find in chat (cmd-F bar, tally, next, previous) | none | HAVE | zgx-only: apps/zgx/ui/screens/chat/find.luau:172 `function M.Bar()`, shell/keys.luau:60 cmd+f. Searched gpui `Find in`, `FindBar`, `find_query`, `ToggleFind`: empty, gpui has no such surface | - | - |

### Coverage notes

- No user-visible surface of its own: crates/ui/src/markdown/mod.rs (module list); crates/ui/src/markdown/mermaid_cache.rs (diagram raster cache, cited under Mermaid rows); crates/ui/src/image_media.rs beyond the rows above (decode helpers, Enlarge image a11y at :154); crates/ui/src/html_render.rs (page assembly for the cards, cited there); crates/ui/src/review.rs (reviewer options, severity colours, card height, the UI lives in composer/review_chip.rs).
- Backing logic for rows above, no surface of their own: crates/ui/src/html_open.rs (html_open rows); crates/ui/src/tool_images.rs (image previews in a tool row); crates/ui/src/markdown/mermaid.rs (Mermaid rows).
- Not fully checked: a row's feel under running motion, since the brief forbids running the app. Rows marked UNSURE need it. The working line inside a subagent tab (gpui transcript.rs:10797, doc_override path) was not compared: zgx lanes draw it through ds/lane_tab, and `chat_lanes_enabled` is false for the card, so its reachability needs a run.
- Inventory coverage net (integrate-v02136/zgx-inventory.md): lines 50, 51, 52, 54, 55, 57, 58, 240, 241, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 186 (card half), 200 (findings half), 216, 234 all map to rows here. Line 243 and 242 belong to composer-pills. Line 190 belongs to annotations. Line 398 (unknown parts generic or lost) is answered: tool parts show as Used, other parts vanish, see the reading key at the top. Inventory verdict corrected: line 216 said secret not at all; since 2b543aa53 zgx reads and declines a secret but still cannot answer one.
- The brief's list items that turned out not to be transcript surfaces: Steered Complete is a doc commit with no row of its own (row kept for the scroll behaviour); Private text and Find in chat have no gpui surface, both are zgx-only; no chat-header rename, chat menu, or device chip exists in gpui's session title bar (rename is on the sidebar row at shell.rs:9707; the tab's right-click menu is at shell/tabs.rs:2571, the frame-nav region's).
- Security note worth carrying into the plan: chat.rs:3263 prints a computer tool's raw input JSON in an opened tool row, where gpui's transcript.rs:1117 withholds it because typed text can be a credential. The doc itself already holds that input; the difference is only in what is drawn on screen.
- Belongs to other regions, seen in passing:
  - Session tab strip and its right-click menu: crates/ui/src/shell/tabs.rs:2528, 2571 (frame-nav).
  - Triage pill in the title bar: crates/ui/src/shell/tabs.rs:2530 (composer-pills).
  - Tasks and Task Center view switch in the title bar: crates/ui/src/shell/tabs.rs:2379 (tasks-supervisor).
  - Right tab strip, pane terminal button, Expand panel: crates/ui/src/shell/tabs.rs:2438, 2441, 2451 (right-side).
  - Transcript scrollbar rail with hover ticks and preview card: crates/ui/src/rail.rs:706 (frame-nav). zgx's ds/rail.luau at transcript.luau:1736 is a plain scrollbar, no ticks.
  - Computer preview card inside the transcript: crates/ui/src/transcript.rs:6442 (native-hosts).
  - Text annotation layer: crates/ui/src/transcript.rs:16318 `self.annotations` (annotations).
  - Composer's Compacting chip: crates/ui/src/transcript/compaction_card.rs:153 (composer-pills).
  - Pasted text preview dialog: crates/ui/src/transcript.rs:4694 (composer-pills, crates/ui/src/pasted_text.rs).
  - zgx's session details toggle in the title bar, behind `chat_lanes_enabled` false: apps/zgx/ui/screens/shell/title_bar.luau:85 (right-side Sidecar row).
