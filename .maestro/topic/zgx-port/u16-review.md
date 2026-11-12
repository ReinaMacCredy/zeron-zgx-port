# U16 independent review

```json
{
  "findings": [
    {
      "id": "F1",
      "severity": "high",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/ds/session_stats.luau",
      "line": "144-153, 170-172, 185-218",
      "title": "The card's split bar, legend numbers and hero size stay frozen after the first open",
      "input": "Hover the chip so the card opens (input 100, cache read 2K, output 1K). Finish another turn so the numbers change, then hover again. Also: open the card in chat A, go to chat B with the same labels.",
      "what_happens": "The cost_section presence is keyed only on the joined split labels (\"Input|Cache read|Cache write|Output\"). Its builder reads `s.split[i]`, `part.tokens`, `p.n / s.total_n` and `s.priced` once, as plain values. The tooltip panel is `.lazy()`, which zgx documents as \"built the first time it opens (and keep it)\" (zgx compose_tooltip.rs, compose.rs:1027-1033). So the legend and bar show first-open numbers beside a live hero total, until the labels change or the side flips and rebuilds the chip. In the same mounted composer, chat B shows chat A's split. A turn that first gets a price keeps the 15pt tertiary hero. A part that was 0 at first open stays missing from the bar.",
      "gpui": "StatsCard rebuilds from current SessionStats on every tooltip open (session_stats.rs:131, 137-244).",
      "confidence": "High from reading; not run. session_stats.test.luau changes headline and note on a mounted card but never asserts the legend or bar after a change, and the report's same-turn table reads one open."
    },
    {
      "id": "F2",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat.rs",
      "line": "709-716 (with apps/zgx/ui/screens/chat/lane_tab.luau:692-695, screens/panel/init.luau:726, 1433-1440)",
      "title": "WatchTokenRate stays open for side chat tabs that are off screen",
      "input": "Open a side chat tab in chat A's panel, then close the panel, switch to another tab, or go to chat C.",
      "what_happens": "follow_rates wants every view with `host_watched`, and lanes count as views. A side chat lane is released only when its tab closes (panel/init.luau:726, comment at lane_tab.luau:685-686). A closed panel keeps its content mounted with `hidden = closed`. So one stream per open side chat tab, in any session, stays up until that tab is closed. The report's \"A chat off screen has none\" and the brief's \"none for a chat off screen\" do not hold here. The test drives `show()` by hand and never covers a hidden lane.",
      "gpui": "One watch only, for the selected chat, dropped on selection change (state.rs:1694-1695, 5176-5177).",
      "confidence": "High on the stream staying open, from reading. Not measured."
    },
    {
      "id": "F3",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/panel/init.luau",
      "line": "246-258, 349-358 (read from apps/zgx/ui/ds/composer.luau:664-690)",
      "title": "The terminal toggle's lit state goes stale on a chat switch",
      "input": "Chat A has its panel open on a Terminal tab. Chat B has its panel open on a Files tab. Switch A to B with the main composer mounted, or the reverse.",
      "what_happens": "terminal_shown gets its key through route_key(), which uses `route.session:peek()` and so tracks nothing. It tracks `shell_view.files` (true for both chats, so no change) and `state.sessions` (unchanged by a switch). The button is built once under `ui.show(not new_chat)`, so bg, color and `is_open` do not re-run. B shows the accent wash and Kbd hint with no terminal showing. In the reverse case the button stays unlit with a terminal showing. A press still acts on the right chat, so the look contradicts the action.",
      "gpui": "`terminal_open` is recomputed for the selected chat each render (shell.rs:17486-17490).",
      "confidence": "High from reading; not run."
    },
    {
      "id": "F4",
      "severity": "medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/composer.luau",
      "line": "1133-1136 (lane copy: screens/chat/lane_tab.luau:494-496; source: apps/zgx/src/chat.rs:1109-1114)",
      "title": "The chip's Refreshing state differs from gpui in two cases",
      "input": "(a) A cold or warm chat with a send in flight before the engine row says working, for example a Cloud boot of many seconds. (b) A parent chat with `held_by_subagents`.",
      "what_happens": "`working` here is `s.running`, which is only status working or awaitingInput and not stale. (a) During the send the chip keeps saying `cold` or the countdown, and the card says `Expired ... ago`, where gpui says `1h` and `Refreshing · 1h`. (b) zgx says Refreshing while gpui counts down.",
      "gpui": "`turn_in_flight` is true if `send_pending`, and false when `held_by_subagents` (state.rs:3907-3916; pickers.rs:6414-6419).",
      "confidence": "High on (a). (b) rests on the status being working or awaitingInput while held; the wire value was not traced."
    },
    {
      "id": "F5",
      "severity": "low-medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/ds/session_stats.luau",
      "line": "256-265, 332-334, 354-356",
      "title": "The card's 1 Hz tick follows pointer hover, not whether the card is showing",
      "input": "Open the card once, rest the pointer on the chip, then press any key or click. Typing with the pointer parked on the chip is enough. Or rest the pointer on the chip after a key closed the card.",
      "what_happens": "zgx closes a non-interactive tooltip on any key, pointer down or scroll (compose_tooltip.rs:110-122, 372-378), but `hovered` stays true until pointer leave. The kept CardBody keeps running `ui.every(1000)` and rewriting the TTL with no card on screen, until the pointer moves. The comment on line 255 says the tick must not outlast the pointer, but it should end with the card. The report's \"Idle after the card opened once: 0\" does not appear to have tested a pointer left on the chip.",
      "gpui": "StatsCard owns the tick and it dies with the tooltip (session_stats.rs:252-260).",
      "confidence": "High that the timer runs. Unverified whether a hidden panel's text change costs a frame, so the frame cost needs a measure."
    },
    {
      "id": "F6",
      "severity": "low-medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/link_notice.luau",
      "line": "46-55",
      "title": "A stalled chat says Sending where gpui says Queued",
      "input": "A send in a chat whose room sync is stalled, with this device still connected.",
      "what_happens": "working_says checks only host unreachable, offline and reconnecting. The session's `connection` value has no stalled state (src/sessions.rs:29), so the row reads \"Sending…\" and then the Cloud or flavour path.",
      "gpui": "`send_would_queue` includes `LinkSync::Stalled` (state.rs:784-790).",
      "confidence": "High on the missing branch. How often a stall happens without a reconnecting state was not traced."
    },
    {
      "id": "F7",
      "severity": "low-medium",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/ds/composer.luau",
      "line": "2556-2567 (chip), 2584 (status row)",
      "title": "The chip and PR badge show on chats where gpui's footer is empty",
      "input": "A session whose project has no git, for example a scratch chat with no project.",
      "what_happens": "Once the chat has a turn, zgx shows the chip whenever `not new_chat()`, and the badge slot is always placed.",
      "gpui": "render_footer returns None without `git_detected`, so there is no stats chip and no PR badge on that chat (pickers.rs:6308-6310, 6418-6452). The side chat difference is deliberate and named in the report; the no-git difference is not.",
      "confidence": "High from reading. It is a parity gap, not a crash, and Reina may prefer zgx's behaviour."
    },
    {
      "id": "F8",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/plugins-builtin/github/init.luau",
      "line": "74-85",
      "title": "The PR badge in a side chat footer may open its tab in a panel nobody sees",
      "input": "Click the footer PR badge inside a side chat tab, where `.composer-footer-status` is under `provide = { session = chat }` (lane_tab.luau:906).",
      "what_happens": "panel.open_tab goes out with `session` set to the side chat's id, and this path does not call `zeron.open`, unlike the sidebar path at line 48. The tab is likely filed under the side chat's panel key, while the window shows the parent's panel, so the click would show nothing. gpui has no footer in a side chat (composer.rs:14620).",
      "gpui": "No badge there at all.",
      "confidence": "Medium-low. I did not trace past the `panel_tab` request at ui/screens/plugins/init.luau:211, and the plugin test covers only the main composer."
    },
    {
      "id": "F9",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat.rs",
      "line": "1579-1589",
      "title": "`self.stats.set` runs Luau effects while `self.open` is mutably borrowed",
      "input": "Any frame whose `sessionStats` changed, outside a reactive batch.",
      "what_happens": "`Signal::set` calls `notify`, which calls `flush` synchronously (zgx reactive.rs:1062-1092), so subscribers run inside the `slot` borrow. Every other publish in this function runs after the borrow ends. Current readers (chip, card) make no host call, so nothing panics today. An effect added on `chat.stats`, or a template one, that calls `chat.open_lane` or any path reaching `view.open.borrow()` or `follow_rates` would panic with BorrowMutError. Safety here rests on convention, not structure.",
      "gpui": "Not applicable.",
      "confidence": "High on the hazard. No crash today from the readers I read."
    },
    {
      "id": "F10",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat.rs",
      "line": "1584-1589",
      "title": "A cleared `sessionStats` keeps the old numbers",
      "input": "A frame with `sessionStats` null or missing, after the doc's stats meta is gone.",
      "what_happens": "`from_value(null).ok()` gives None, so `open.stats` and the chip keep the last numbers until the chat is reopened.",
      "gpui": "`self.session_stats = update.session_stats` on each update, including None (state.rs:2354-2356).",
      "confidence": "Medium. I found no engine path that clears stats on a live doc, and rebuild.rs:59-60 copies them. Latent."
    },
    {
      "id": "F11",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/screens/chat/lane_tab.luau",
      "line": "490-496",
      "title": "A split pane's footer has no terminal toggle",
      "input": "A chat in a split pane.",
      "what_happens": "The lane composer passes `stats` and `working` but not `on_terminal`, `terminal_open` or `terminal_keys`, so split panes lose the button the main composer has. The brief says the footer works in each pane; the report's fold row does not name this gap.",
      "gpui": "Main composer and task center pane set it; side chat pickers do not. I did not establish whether gpui's split panes have their own button.",
      "confidence": "High on zgx's absence, low on the parity claim."
    },
    {
      "id": "F12",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/ds/composer.luau",
      "line": "606-630, 664-690",
      "title": "Toggle state is not exposed to assistive technology",
      "input": "VoiceOver on the terminal button or the context ring.",
      "what_happens": "The terminal button sets only `label`, with no pressed or toggled state. The ring is `focusable` with `role = \"button\"` but has no `expanded = open` and no `focus = control.ring`, both of which composer_cargo.luau uses. A keyboard user can land on the ring with no visible focus and no open or closed announcement. The `tooltip = locale.s(...)` on line 668 is also read once, so it does not follow a language switch.",
      "gpui": "`.aria_toggled(...)` on the terminal button (pickers.rs:140-145).",
      "confidence": "High from reading."
    },
    {
      "id": "F13",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/ui/locales/zh-Hans.json",
      "line": "161",
      "title": "The zh-Hans Queued string uses an ASCII comma",
      "input": "zh-Hans locale, a queued send.",
      "what_happens": "It reads `已排队,将自动发送` with a half-width comma; other zh strings in this diff that need a separator use full-width forms. Every new key has a zh-Hans entry in the diff, so no key is missing.",
      "gpui": "gpui has no zh-Hans.",
      "confidence": "High."
    },
    {
      "id": "F14",
      "severity": "low",
      "file": "/Users/reinamaccredy/Code/zeron-fork/apps/zgx/src/chat.rs",
      "line": "1953-1955, 2230-2233",
      "title": "Each cloud send or retry starts its own poll loop",
      "input": "Two sends or a retry on a cloud chat while the machine boots.",
      "what_happens": "follow_machine spawns a loop per call, with nothing tying it to an existing loop, so N loops each call CloudSessions every 3 s until no pending row is sending. Word changes are last-writer-wins but all read the same source, so numbers stay right; only poll load grows.",
      "gpui": "One session poll, kept running by `send_waits_on_cloud` (state.rs:3452-3456).",
      "confidence": "High from reading; the impact is small."
    }
  ],
  "tests_checked": {
    "a_reload_moves_nothing": "Not hiding a defect from what I read. The filter at chat.rs:5920-5930 drops only the `#working-clock` line and its deeper lines, and it resets correctly on the next line at the same depth. It does lose the clock's own box across a reload, which the report says.",
    "hover_cards.rs": "Not weakened. `context_usage.Card` left FRAMED because the symbol is gone, and the ring card is now a Menu.panel popover. `ds/session_stats.luau` was added to ON_FRAME.",
    "composer_place.test.luau": "Weaker in two places: `expect(w).to_be(24)` became `w > 24` with no upper bound, and the framed-once test was removed with nothing asserting that the ring's new Menu.panel is framed once. The first follows from the percent label; the second follows from the mechanism change, so neither hides a known bug.",
    "coverage_gaps": "session_stats tests miss F1. one_rate_stream_for_each_chat_on_screen sets Open by hand, so it misses F2."
  },
  "checked_and_not_bugs": [
    "ui.after and ui.every inside ui.effect are owned by the effect and dropped on re-run (zgx node.rs retain, reactive.rs own), so the chip's timers do not accumulate.",
    "Chip timers match the idle rule: one per minute above 60 s, every 10 s below, none when cold or refreshing.",
    "WatchTokenRate item shape `{ rate: u32 | null }` matches chat.rs, and `%d` loses nothing on a u32.",
    "A closed connection fires on_end before a new one subscribes (engine rpc.rs pump, chat.rs:398-407), so the rate does not stay stale and the stream reopens.",
    "Old engine: an err frame ends the watch and publishes nil. Old host: new shareds read nil and no new host action is called.",
    "The plugin slot rebuilds on a session change (`capturing` in zeron.luau:156-185), so the footer badge does not stick to a previous chat.",
    "The chip and ring are not on the composer's keystroke path from reading; neither reads the draft.",
    "chat_budget, percent rounding, `has_window` hiding, and overflow clamping all match gpui.",
    "Rate digits and clock are tabular at the row's end, so a digit change moves nothing to their right."
  ],
  "report_claims_contradicted": [
    "\"A chat off screen has none\" (u16-report.md, Performance, WatchTokenRate): see F2."
  ],
  "not_run": "Read only: no app launched, no tests run. u16-review.md was not written because this role makes no edits, so these findings are returned here only."
}
```