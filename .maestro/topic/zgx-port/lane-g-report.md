# Lane G report: 15A, move the whole draft to a new thread

Branch `lane-g`, worktree `.maestro/worktree/lane-g` (off local main 279cc5610), Dev 88 (port 49888, launcher `scratchpad/lane-g/dev88.sh`).

## Findings

- Shortcuts: ⌘⇧N is taken in zgx (`screens/shell/keys.luau`, `shell.new_project`, reserved). Picked **⌘⇧M** for "Move draft to new thread" (free: not in keys.LIST, no ui.command, no gpui binding). ⌘⇧⏎ is free in the table and kept for "Send in new thread". Both are rows in keys.LIST (`elsewhere = true`, group Sessions, menu File), so Settings → Shortcuts lists and rebinds them; the commands are made by `screens/chat/composer.luau` like `chat.side_chat`.
- The "new thread" in zgx is the new-chat slot: one draft tab (`session_tabs` DRAFT), draft key `""` in `screens/chat/shared`, `route.new_chat(project)`. A session is only made when that draft is sent. So "Move" = the draft moved from the session's key to `""` and the route to the new chat with the source's picks; "Send in new thread" = the same, then the composer's own new-chat send.
- A session has no checkout field: worktree vs local comes from cwd vs the project's path (`branch_fixed().worktree`); the branch from `branch_fixed().name` (live branch, else the chat's); the profile from `session.profile.id`.

## Design

- `screens/chat/shared.luau`: `whole_of(key)`, `put_whole(key, whole)`, `move_draft(from, to)`. Moves words, chips (attachments, pasted-text chips, appshots, quotes, picks, comments: all cargo), folded quote passages and the picks' count; skill/command chips are re-keyed (encoded under the source's refs key, decoded under the new one). Returns both drafts as they were, for Undo. If the new-chat slot already held a draft, the moved one is appended after it (never clobbered), and Undo restores both.
- `ds/composer.luau` (send group only): optional prop `draft_moves { shown, move, send_new, keys }`. A ghost 18x28 chevron (`#composer-send-menu`, "Send options") left of Send, 2 px from it, shown while `shown()` and the draft has words or chips; its menu (268 wide, above, align end, ds/menu rows, ui.menu keyboard): Send ⏎ (⌘⏎ under mod_enter), rule, Move draft to new thread ⌘⇧M, Send in new thread ⌘⇧⏎. Shortcut labels follow rebinding.
- `screens/chat/composer.luau`: `move_draft(send_now)`; only from a session (not on a new chat, not while a queued message is edited). Carries model/effort/fast/options/access/plan (the composer's locals, which are the session's), device, project (NO_PROJECT for none), checkout, branch (set a tick after arrival, past Where's own reset), agent profile. Pill fades and lifts 12 px out (320 ms out(3)), route to the new chat, then it arrives from 16 px below with a fade (320 ms); reduced motion: 120 ms fades only. Toast at the top of the chat area (glass popup, 5 s): "Draft moved to a new thread" + Undo, or "Sent in a new thread" without Undo. Undo restores both drafts exactly, the new-chat defaults and draft profile as they were, and opens the source chat; the new chat's draft tab goes with its emptied draft. A send from the new chat ends the Undo offer.
- Side chat composer: not carried (lane_tab builds its own ds.Composer without `draft_moves`): main chat composer only.

## Progress

- Tests: `ui/tests/draft_move.test.luau` (2 tests), fixture command `stage_two_files_and_quote` and a `fresh:` note (model|effort|access of a fresh run) in `ui/chat_fixture.luau`.
- Checks run (CLI `scratchpad/zgx-cli-kf/bin/zgx` from the worktree's apps/zgx):
  - `zgx lint ui`: 0 errors, 5 warnings (pre-existing fixtures).
  - `zgx test ui "the send menu moves"`: 1 passed. `zgx test ui "Send in new thread sends once"`: 1 passed.
  - Neighbours, each passed: "each chat keeps its own draft", the 4 keys tests, "composer place" (9), "composer footer" (3), "a new chat's composer keeps its top", "a draft that would run off", "the new chat's page is a tab", "a send in a new worktree", "a local checkout of a ref", "a new chat with nowhere to start", "/btw and /compact", "with Steer as the setting".
- Note: `app:key` in the UI test host does not dispatch `ui.command` keys (⌘⇧M and ⌘⇧⏎ both reached the field instead), so the test drives the command by id (`app:command("chat.send_new")`); the real keys are proven in Dev 88.
- Found in Dev 88 and fixed (second commit): with the new-chat slot already holding a draft, "Send in new thread" would have sent that draft too. Now the held draft is set aside, only the moved draft is sent, and the held one goes back into the new-chat slot once the new chat opens (or at once if the send didn't go). The send test seeds a held draft and asserts it is not in the sent text and is back on the new chat; falsified by disabling the set-aside (test fails at the send count).
- v2 template: `screens/chat/composer.luau` edits mirrored into `templates/zeron-v2/screens/chat/composer.luau`; `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` blessed `.base.json`, then the same test without BLESS: 1 passed. `keys.luau` and `ds/composer.luau` have no template copies.
- Neighbours rerun after the second commit: "each chat keeps its own draft", "a new chat with nowhere to start", "the new chat's page is a tab", "a shortcut another screen makes": all passed. Lint: 0 errors.

## Dev 88 proofs

Dev 88 (worktree build, mock engine, dead edge, port 49888, `ZGX_POPUP_WINDOWS=0` so the menu draws in the window: layout proof, not popup colour; the real-popup capture helper `n` is no longer in the scratchpad). Shots in `.maestro/topic/zgx-port/shots/lane-g/`:
- `15A-1-menu-open.png`, `15A-1-menu-open-crop.png`: chevron left of Send, menu above (268 wide, end-aligned): Send ↩, rule, Move draft to new thread ⇧⌘M, Send in new thread ⇧⌘↩. Esc closed it.
- `15A-2-after-move.png`: after the real ⌘⇧M key: a "New session" tab active beside the source, the draft there unsent with the caret at its end, the source chat's composer empty, toast "Draft moved to a new thread / Undo" at the top of the chat area, Drafts section in the sidebar.
- `15A-3-move-onto-held-draft.png`: moving onto a new chat that already held a draft: appended after it, caret at the end (shot mid-arrival).
- `15A-4-after-undo.png` (fresh Dev, empty new-chat slot): one ⌘⇧M, Undo at once: back on the source chat with its draft exactly as it was, caret at its end; the draft tab and the sidebar's Drafts section are gone (one tab left).
- `15A-4b-undo-with-held-draft.png`: Undo when the new-chat slot already held a draft: the source's draft back, the new chat keeps only what it held before.
- `15A-5a-send-new-fly-out.png`, `15A-5-after-send-in-new-thread.png`: the real ⌘⇧⏎ key (the command wins over the field's shift+Enter newline): the pill fades and lifts out, then a new session "Third: keep the details card" with only that message sent (mock reply), the held new-chat draft still in Drafts.
- Dev 88 quit by pid (app and its engine).

## Third commit: the place carried, checked

- Cause: a source chat with no project moved to the route's previously chosen project. `route.new_chat(nil)` leaves the route's project as it was, and the composer's route-follow effect set it on arrival over the carried `NO_PROJECT`.
- Fix: the carried project is set again a tick after arrival, the branch a tick after that (Where clears the branch on a project change), then the arrival motion and, for Send in new thread, the send.
- Test `the new chat starts where the chat works: no project, its folder, its worktree and branch`: three Send-in-new-thread runs: no project -> `made:-|mac|-|-`; a chat in the project folder -> `run:/tmp/atlas|local|main` (the default checkout is worktree, so local is carried); a chat in a worktree on `fix/render-loop` (not the current branch) -> `run:/tmp/atlas|worktree|fix/render-loop`. Reproduced red before the fix (`made:atlas|...`); falsified after it by disabling the branch set (fails at the worktree line) and by forcing checkout to worktree (fails at the folder line).
- The move test now also drives the menu by keys: Escape closes it (rows hidden), reopened it opens with Send highlighted, ↓ then Enter runs Move draft to new thread.
- Checks: `zgx test ui` "the send menu moves", "Send in new thread sends once", "the new chat starts where the chat works": 3 passed; v2 bless then in-step without BLESS: passed; lint 0 errors.

## Left / notes for the Lead

- The toast is the composer page's own (top of the chat area, as the mockup), not ds.toast's bottom stack; 5 s is short when driven through app tools (the first Undo try in Dev missed it), fine by hand.
- The draft tab is the single new-chat tab zgx has; a second "new thread" while one is held merges into it (Undo separates them again).
- ds/composer.luau edits are only the Props line (`draft_moves`) and the send group (chevron + menu block after `stop_button`, one `send_menu` line in the trailing row). Locale strings appended to en.json / zh-Hans.json / ds/locale_en.luau may touch the same `ds.composer` block as lane A's: a trivial merge.
- Side chat composer not carried (main chat composer only).
- Reading of "same checkout/worktree choice": a source in a worktree gets a new worktree off its branch (not the same folder); a source in the project folder gets a local checkout on its live branch. Reina may want "the same folder" for the worktree case: one line (`checkout`) to change.
- A move without Undo leaves the source's picks as the new-chat defaults (`chat_new_defaults`), as any new chat's picks do; Undo puts the defaults and the draft profile back.
- Unverified: the agent profile carry (`session.profile.id` -> the new chat's draft profile; chat_fixture has no profiles), the re-keying of skill/command chips in the moved words (no test), outside-click close and reduced motion (code path: 120 ms fades, not driven).
- The `fresh:` note in chat_fixture lands after every fresh run's `run:` note; no test reads the calls' order or tail positionally (checked by grep; the fixture's own `picks_echo` scans by pattern).
- Not run: full UI suite and host suites (Lead runs them after merging).

## Branch

`lane-g` (worktree `.maestro/worktree/lane-g`), off main 279cc5610:
- `28b193c50` zgx: a chevron left of Send opens Send, Move draft to new thread (⌘⇧M) and Send in new thread (⌘⇧⏎) ...
- `99bcd938c` zgx: Send in new thread leaves the new chat's own draft out of the message and puts it back once the chat opens
- `3ba2631ed` zgx: a draft moved from a chat with no project stays without one ..., and the branch is set after it; the menu's keys and the place carried are tested
