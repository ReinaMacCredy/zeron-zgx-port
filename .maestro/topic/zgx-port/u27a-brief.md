# Brief: U27a, deck 1B (Queue and Plan only) beside the U17 pill row

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
Spec: `DECISIONS.md` "2026-11-08, upstream v0.2.138" (the Deck versus U17 pill row item, and the after-merge item 1), mockup `.maestro/topic/zgx-port/mock/after-merge.html` section 1 (Reina: "ok duyệt 5 mục đó", as drawn) and `mock/q3-simple.html` (1B). Background: `up138-report.md` "Pill row versus deck (1B)" and its composer table rows "Notice line", "Queue and todo trays".
Rows: `SURFACE-CHECKLIST.md` `### Queue and steer rows`, `### Notices above the composer`, `### Pill row above the composer` (only what the deck changes). Update their verdict cells.

## Behavior to deliver

- Upstream's deck (`ui/ds/composer_deck.luau`, today off by `M.on = ui.state("composer_deck", false)`) comes on, carrying **only Queue and Plan**. Its Running, Subagents, Processes and alert parts stay off: never built, never counted, never a tab. It shows **only** while there are queued messages or a plan; with neither, nothing of it stands and the composer is exactly as today.
- Folded, it is the one line drawn in the mockup ("≡ 2 queued · Plan 3/5"); open, two tabs "Queue N" and "Plan k/n" with the chevron, the queue's rows with Steer and ✕ (and upstream's Edit, drag and Alt+arrows as they are).
- The U17 pill row stays above the composer, unchanged: Agents with brand tiles, ? Waiting with the answer card, Shells. Whatever the deck would have shown of running agents, shells and questions is the pill row's, so nothing shows twice.
- Settle the queue's one home: today `ds/composer_dock.luau`'s queue and todo trays stand behind the pill while the deck is off. With the deck on, the deck carries the queue and the plan; the trays' queue and todo views no longer show anywhere (keep the module for its gallery and tests where they test something still used; delete tests of a view no longer shown, with the reason). **Before** turning the trays off, list what our queue rows do that the deck's rows lack (headless queue rows, Steer all from #1150 and its skip of rows with files, row pictures, the failed row with Retry and its words "Couldn't send that message", a row being edited elsewhere, the caption that the agent can't be steered) and carry each into the deck's rows or say why it is not needed. Tests that prove those (`queue*.test.luau`, `side_chat_queue.test.luau`, `queue_attachments.test.luau`, `chat_actions.test.luau`, `lanes_in_place.test.luau`) move to the deck's controls and keep proving the same thing.
- Notice line above the composer: upstream shows notices as the deck's first alert, but alerts stay off in 1B, so our notice line stays as it is. Say so in the report.
- Side chats (lane_tab) and splits get the same deck as the chat page. v2 copies get the change where they apply (`ui/templates/zeron-v2/`).

- Note from `up138-settle-report.md` (regression 5, ruling 7): `screens/chat/composer.luau` and `lane_tab.luau` now pass running `tasks` to the composer only when `Deck.on:peek()`; with the deck on in 1B, the deck must still get **no** running tasks or subagents (the pill row carries them), so change that gate, not just the flag, and keep `chat_pills.test.luau` green (a Running tray under the pill row was the settle's regression).

## Keep

Everything `up138-settle-report.md` settled. U17 pill row, waiting card, shells pill. Habits: the composer does not jump when the deck appears or folds (the pill's top stays where it stood, the deck grows upward), Steer doesn't interrupt, idle 0 frames with the deck open and at rest.

## Owned scope

`ui/ds/composer_deck.luau`, `ui/ds/composer_dock.luau`, `ui/ds/composer.luau` (the deck and tray gating only), `ui/screens/chat/composer.luau`, `screens/chat/lane_tab.luau`, `screens/chat/queued.luau`, `screens/chat/asks.luau` as needed, their v2 copies, fixtures, tests, locales. Excluded: `crates/**`, `.maestro/bundle/**`, the Review plugin, tok/s, the model chip (later units).

## Proof

Luau tests: deck absent with an empty queue and no plan; appears with one queued message; tabs are exactly Queue and Plan with running tasks and subagents present (and those stay on the pill row); Steer, ✕, Edit and Steer all from the deck; a failed queued message keeps its row and Retry; the pill's top does not move when the deck appears. Falsify two: break the gate (show the Running tab), see the test fail, restore. Running mock Dev (`/opt/engmini/DRIVE.md`): queue two messages during a mock turn, open the deck, Steer one; idle frames 10 s with the deck folded and open (Linux numbers, say so). Shots for the Mac list (both themes, folded and open, beside gpui's deck where gpui has one).

Report: `.maestro/topic/zgx-port/u27a-report.md` (shape of `u27-report.md`, `## Mac proof list` numbered U27a-M1...). Working tree only, nothing committed.
