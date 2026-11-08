# U17 independent review

```json
{
  "findings": [
    {
      "id": "F1",
      "severity": "high",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat.rs",
      "line": 3868,
      "title": "Every spawn in the transcript counts as recent, so old turns' agents stay in the roster and pill",
      "input": "A chat with 20 finished subagents from earlier turns and 1 running now. Any user message in the transcript is enough.",
      "what_happens": "message() always writes (\"answers\", Nil) on a user row. Value::record keeps Nil entries, so m.field(\"answers\").is_none() is false for every user message. prompt is therefore None and prompt.is_none_or(...) is true for every spawn. In Roster with_nested, the check `top and not busy and not sub.recent` never drops anything. The pill reads `1 Working · ✓ 20 Done` and the roster shows `1 of 21 working` and `Previous agents (20)`. Opening it starts one WatchDocMessages per historic agent. The single-title pill form never appears. chat_pills tests seed recent=false by hand, and the Rust test does not assert recent.",
      "gpui": "agent_tree(transcript, turn_start) lists only the latest prompt's turn plus anything still busy.",
      "confidence": "high: traced through value.rs field and record. Not run."
    },
    {
      "id": "F2",
      "severity": "high",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/composer.luau",
      "line": 1063,
      "title": "The shells pill counts non-shell background tasks, including agents, and offers Stop on them",
      "input": "A session whose backgroundTasks include kind \"agent\". sessions.rs:1295 counts that kind, and the report says it exists.",
      "what_happens": "asks.tasks is session.tasks unfiltered (asks.luau:76-81, 371). The chat composer and lane_tab.luau:642 both pass it to Pills.Row. The pill shows `>_ 3 Running` for agents, and the menu opens WatchBackgroundOutput on each. Every row gets a Stop that calls StopBackgroundTask. That is a per-agent Stop on harnesses where the roster correctly offers none, which breaks the 'Stop does not kill sub-agents except where gpui's does' habit. Sidecar filters the same list at sidecar.luau:656; the pill does not.",
      "gpui": "shell_tasks keeps only BackgroundTaskKind::Shell. Stop also needs the BACKGROUND_TASKS_V1 capability.",
      "confidence": "high for the missing filter. Engine output was not exercised."
    },
    {
      "id": "F3",
      "severity": "high",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 555,
      "title": "The roster drill-in is a snapshot: state, Stop, tokens and elapsed time never update",
      "input": "Open the roster with agents A and B running and drill into A. A finishes or fails while B runs.",
      "what_happens": "The presence is keyed on the run id alone, and `run` comes once from runs:peek().listed. Detail reads run.state, run.stoppable, run.tokens and run.reasoning as captured. It keeps dots, a ticking elapsed time and a live Stop on a finished agent, and the tokens chip never appears or moves. If the run leaves the list, the detail stays open. A row that gives way to a live state is never reflected until Back.",
      "gpui": "render_roster re-finds the run on every render, and `stale` clears detail when the run is gone.",
      "confidence": "high"
    },
    {
      "id": "F4",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 1158,
      "title": "Opening or closing a card takes the keyboard off the composer and never gives it back",
      "input": "Focus in the composer, click the agents pill, type. Or press Esc on the roster, shells menu or waiting card, then type or press Enter.",
      "what_happens": "autofocus=false still focuses the panel (overlays.md:34), so keys go to the panel while it is open. Esc returns focus to the anchor pill (overlays.md:59). Nothing in pills.luau or waiting.luau refocuses the field. Keys from the pill bubble through shell-page's on_key (page.luau:193-196), which calls typing.through_control(), so typing.key returns and the characters are lost. Enter or Space re-activates the focused pill and reopens the card.",
      "gpui": "The roster never takes focus, so the editor keeps typing. close_waiting sets focus_pending to give focus back.",
      "confidence": "medium: read from code and zgx docs, not pressed."
    },
    {
      "id": "F5",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 419,
      "title": "A closing card's delayed cleanup clears the watches of the card that just opened",
      "input": "With the tab fan's roster open, click the composer's agents pill. Or with pane A's shells menu open, click pane B's shells pill. An outside click on a popover also performs the click (overlays.md:59).",
      "what_happens": "B mounts and sends roster_watch(docs) or shell_watch(B, ids). 200 ms later P.while_open unmounts A, whose on_cleanup sends roster_watch({}) or shell_watch(nil, {}) (lines 419-421, 828-830). The host holds one wanted set per window, so B's tokens and nested rows or its log vanish. B's docs_seen / shells_seen guard never sends again until it closes. Detail's lanes.watch(\"pill-detail\", nil) at line 211 has the same shape, though it needs a drill-in inside the 200 ms.",
      "gpui": "Each composer owns its own watch maps.",
      "confidence": "high on the sequence, not pressed."
    },
    {
      "id": "F6",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat/pills.rs",
      "line": 60,
      "title": "An engine reconnect leaves an open roster or shell log dead",
      "input": "Roster or shells menu open, then the engine connection drops and returns.",
      "what_happens": "Listeners fire in push order (engine/mod.rs:241). pills::install (chat.rs:390) registers before chats.connected (chat.rs:408), which sets Chats.rpc at line 714. The pills listener ignores its rpc argument and reads CHATS.rpc, which is still the closed one, so follow_docs and follow_shells clear their maps and open nothing. Luau's guards never ask again, so tokens stay empty and the log stays empty until the card is closed and reopened.",
      "gpui": "The watches belong to the composer's own sync, which runs again on render.",
      "confidence": "high for the first window, by registration order."
    },
    {
      "id": "F7",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 632,
      "title": "A fan's roster outlives a chat switch: it reopens by itself, or a Sidecar Stop targets the wrong chat",
      "input": "(a) Open a roster from a tab or sidebar fan, switch chats by keyboard, then switch back. (b) Open a roster from the Sidecar fan, drill into a run, switch chats by keyboard.",
      "what_happens": "(a) `open` lives in the Fan component, which stays mounted while the presence moves to 'other', and nothing resets it. Returning rebuilds RosterFor with open=true and the roster pops up unasked. (b) chat_of() always equals window.id(), so the presence never changes and no effect closes it. M.Row has that `seen` effect at line 1019; Fan does not. The Detail of the old chat's run stays up, and stop_run reads bind.id() at click, sending the new chat's id with the old call id.",
      "gpui": "BackgroundUi resets entirely when the bound chat changes.",
      "confidence": "medium-high"
    },
    {
      "id": "F8",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/waiting.luau",
      "line": 190,
      "title": "Back after a typed answer shows an enabled Submit that does nothing and loses the words",
      "input": "On a two-page question, type `use dev` on page 1, press Next, then Back.",
      "what_happens": "waiting_back returns labels [\"use dev\"], stored as chosen[\"use dev\"]=true. The text field stays empty. Submit is enabled because next(chosen) is non-nil (line 205). submit() builds values only from q.options, so values is empty and text is empty, and it returns silently (line 132). The answer can only be retyped.",
      "gpui": "A deferred question keeps its page, picks and typed text.",
      "confidence": "high"
    },
    {
      "id": "F9",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/waiting.luau",
      "line": 135,
      "title": "A failed answer throws away what was typed and every earlier page",
      "input": "Engine rejects or is unreachable on the last page of a three-page question.",
      "what_happens": "chosen and text are cleared before the call. On failure the host also runs row.answers.clear() (pills.rs:403). A toast shows and the card returns to page 1, empty.",
      "gpui": "BRIEF-COMMON and commit fe01e2b42's habit: a send that fails keeps the draft. I did not read gpui's own failure path for the card.",
      "confidence": "high for zgx behaviour"
    },
    {
      "id": "F10",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/waiting.luau",
      "line": 154,
      "title": "The card's key handler eats a typed first digit, and Enter on Back submits",
      "input": "(a) Autofocused answer field, empty, question with 2 or more options: type `2 weeks`. (b) Tab to the Back button or an option and press Enter.",
      "what_happens": "(a) The column's on_key sees `2` while the field is empty and returns true, which consumes it (events.md:54). Option 2 is picked and the field holds ` weeks`. The check also ignores ctrl and alt. (b) Enter reaches the same on_key and calls submit(), returning true, so the focused button's own activation is consumed and the page submits instead of going Back.",
      "gpui": "Digit keys apply only to WaitKind::Decision cards (waiting.rs:497-525), not typed questions.",
      "confidence": "medium-high from docs, not pressed. The report lists 'Digit picks' as proven, not this case."
    },
    {
      "id": "F11",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat/pills.rs",
      "line": 285,
      "title": "Waiting tab titles and order freeze at the last ask change",
      "input": "An agent asks in a chat's first turn, and the auto-title arrives seconds later.",
      "what_happens": "publish_waiting runs only from waiting changes (pills.rs:327, 375, 386, 405, 416; chat.rs:866), never from chat list updates. The tab stays `New session` and sort order goes stale until some other ask changes. An archived or removed chat also keeps its row with the fallback title while its session still waits.",
      "gpui": "Titles are read from state.chats on render.",
      "confidence": "high"
    },
    {
      "id": "F12",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 112,
      "title": "Selecting a chat makes its fan vanish until the transcript lands, with no fallback to the row's data",
      "input": "Click a sidebar row showing 2 running native subagents, with no kept transcript.",
      "what_happens": "open_chat empties subagents (chat.rs:1476) and fan_of returns nil for the open chat when its tiles are empty, ignoring row_fan. The fan plays exit, then enter when frames arrive, and the tab lead flips with it. If the loaded transcript names no running spawn, the fan stays gone while running_subagents is above 0.",
      "gpui": "Not comparable: gpui has no fan. This is against 'a row's state is never ambiguous'.",
      "confidence": "medium"
    },
    {
      "id": "F13",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/roster.luau",
      "line": 43,
      "title": "A native spawn's tile changes provider when its chat opens",
      "input": "A chat on a multi-model harness, for example mock with gpt-5.5, running a native spawn that names no model of its own.",
      "what_happens": "Closed, fan_tiles uses brand_mark(harness, model), giving openai (sessions.rs:261). Open, spawn_row uses sub.agent or input.agent, and input.agent is glyph(harness) only (sessions.rs:836). The tile swaps with an exit and enter on selection, and the count on the key changes. The report names the opposite direction (spawn's own model) but not this one.",
      "gpui": "Locked rule: model maker first, else harness.",
      "confidence": "medium"
    },
    {
      "id": "F14",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 396,
      "title": "Each open card adds its own unconditional 175 ms clock on top of the row's",
      "input": "Open a roster and drill in: RosterBody:396, Detail:260, Row:968. Or open shells and a shell detail: ShellsBody:813, Row:968.",
      "what_happens": "Three separate 175 ms timers run, plus unconditional 1 s timers at Detail:262, ShellDetail:682 and ShellsBody:873. Detail's clock and timer keep running after its own run ends, while another run holds the card open. Row's frame could be passed down instead. No idle frames result, since a card cannot stay open with nothing running or shell-less.",
      "gpui": "One tick in BackgroundUi, and only while overall state is Working or shells are mounted.",
      "confidence": "high"
    },
    {
      "id": "F15",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat/pills.rs",
      "line": 401,
      "title": "A failed send rolls back whichever request now holds the chat's row",
      "input": "r1's respondInput is in flight, r2 lands for the same chat, then r1's send fails.",
      "what_happens": "The rollback looks up by chat id without checking w.request, so r2's collected answers are cleared and its answered flag reset.",
      "gpui": "Not compared.",
      "confidence": "high on logic, rare timing"
    },
    {
      "id": "F16",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat/pills.rs",
      "line": 370,
      "title": "Card pages and the chat's own question pages are separate, and an inline answer leaves a ghost row",
      "input": "Answer page 1 of 2 in the card, then press Open thread. Or answer inline in chat A and switch to B before A's session status moves.",
      "what_happens": "Waiting.answers and Open.answers (chat.rs:2356-2363) do not share state, so the thread shows page 1 again. An inline final answer leaves A's row answered=false until status changes, so the pill can show it and an answer sends a stale request.",
      "gpui": "One wizard per chat through live_entry(chat_id).wizard, and ask_answered.",
      "confidence": "medium"
    },
    {
      "id": "F17",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 426,
      "title": "Sorting by state breaks the nested tree",
      "input": "A finished parent with a running nested spawn, or a running parent with a finished child.",
      "what_happens": "lines moves each row by its own state, so an indented row sits at the top with its parent under Previous agents, or the reverse. The indent then points at the wrong row.",
      "gpui": "Rows keep agent_tree order with run_depths. Previous is the locked addition.",
      "confidence": "high"
    },
    {
      "id": "F18",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/pills.luau",
      "line": 152,
      "title": "zh-Hans gaps outside the locale files",
      "input": "App language zh-Hans.",
      "what_happens": "These stay English: reasoning words (pills.luau:152), the `New session` fallback (pills.rs:285), the secret's appended sentence (chat.rs:5024, shown beside ds.pills.secret, so it is also said twice), and the {err} of answer_failed (`missing`, `failed`). All 47 ds.pills.* keys are present in both locale files.",
      "gpui": "No zh-Hans; this is zgx's strength to keep.",
      "confidence": "high"
    },
    {
      "id": "F19",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/split_tests.rs",
      "line": 1587,
      "title": "a_chat_at_rest_runs_no_script only catches clocks faster than about 170 ms",
      "input": "A 1 s ui.every left running at rest.",
      "what_happens": "Test timers follow frames, never the wall clock (timers.rs header), so the 400 ms sleep does nothing. frames(10) covers about 166 ms if a frame is 1/60 s, which I did not confirm. A 1 s clock usually lands outside that window. The 175 ms case passes only because 120 prior frames set the phase. No test pins the host's recent flag (F1) or task kind (F2).",
      "gpui": "Not applicable.",
      "confidence": "medium"
    }
  ],
  "report_claims_contradicted": [
    {
      "claim": "Old host: Stop on a delegate row gives the 'couldn't stop' toast.",
      "reading": "ui.call raises synchronously on a missing action (zgx calls.rs:1095). store.cancel_delegate's pcall returns nil, and stop_run's `if p then` skips the toast, so the press does nothing silently."
    },
    {
      "claim": "'focus returns to the composer only after close.'",
      "reading": "No code in pills.luau or waiting.luau refocuses the composer. Focus goes to the anchor pill, and shell-page's through_control then blocks typing (F4)."
    },
    {
      "claim": "Dots: one 175 ms clock; a roster or shells menu adds one 1 s clock.",
      "reading": "Each body and Detail also creates its own 175 ms P.clock, and detail views add further 1 s timers (F14)."
    },
    {
      "claim": "Roster lists those at work, then Previous agents of this turn; the 100 finished case stands for a heavy chat.",
      "reading": "On the real host, recent is always true, so every agent in the transcript is listed and watched (F1). The Luau test sets recent=false by hand."
    },
    {
      "claim": "Watches close when the roster closes, proved by `only while open does it watch`.",
      "reading": "True for one card. The delayed cleanup also clears a newly opened card's watches (F5), and reconnect leaves none (F6)."
    },
    {
      "claim": "'Back returns a page with its pick.'",
      "reading": "True for options, false for a typed answer (F8)."
    },
    {
      "claim": "'gpui's shells pill replaces' the Running tray.",
      "reading": "The tray's unfiltered list moved across as is. gpui's pill and zgx's Sidecar both filter to shells (F2)."
    }
  ],
  "checked_and_fine": [
    "Answer routing: M.answer takes chat and request from the item, and the host requires a matching request and !answered. No route change on answer, only on Open thread.",
    "Pill row is out of flow: mb -28 cancels h 28, and y -34 is visual, so a pill coming or going does not change the composer or dock height.",
    "Stop stays on its row: the innermost on_click takes the press (events.md:267). A spawn uses StopBackgroundTask by call id and a delegate uses TaskCancel with the child id, matching gpui's part_id. There is no chat interrupt path.",
    "Stop all covers agents only, as gpui's roster does. can_stop matches: claude-code or delegated, and working.",
    "P.clock's ui.every inside an effect is owned by that effect (node.rs retain), so the clock stops when inactive. Computed output keeps unchanged values, so it does not restart per session publish.",
    "Reusing node tables (list, agents_pill, pill) across presence is safe: nodes are descriptions (dynamic.md:19).",
    "with_parents fills parentChatId from delegation, side chat and createdBy, so delegates and child threads reach sessions.children.",
    "Closed-chat fan respects staleness: live.subagents goes to 0 past STALE_SECS (sessions.rs:1410), and stale children get no status.",
    "RowWith equality includes fan, so a row rebuilds only on change. Sidebar fans build only with tiles, with no per-row timers.",
    "Esc order: the popover's own Esc when focus is inside, and store.escape calls dismiss_cards first otherwise. No stop reaches the turn on that press.",
    "APPROVAL_ALLOW is `Yes`, so plan and approval answers match gpui's labels. is_plan matches plan_question.",
    "Old host: all five new actions are guarded, and new shareds default empty. lane `subagents` was already published by the host.",
    "lane on_screen gates only rate streams (chat.rs:736), so the pill-detail lane still gets messages.",
    "chat_tasks.test.luau is moved to the pill rather than weakened: it keeps the stop call and the failure message, and adds Stopping.",
    "Not covered: list rows rebuild on item change per scrolling.md, which describes two-parameter rows, while run_row's list uses one. I took it as rebuilding and did not read that code path. Nothing was launched or run."
  ]
}
```