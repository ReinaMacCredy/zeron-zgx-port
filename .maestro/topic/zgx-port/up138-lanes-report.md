# up138 lanes report: side chat composer (lane_tab, v2 lane_tab) and v2 composer

Worktree `.maestro/worktree/up138`, merge of origin/main (v0.2.138) in progress. Three owned paths resolved and staged (`git add` on these three only, nothing else touched in the worktree):

- `apps/zgx/ui/screens/chat/lane_tab.luau`, 20 hunks
- `apps/zgx/ui/templates/zeron-v2/screens/chat/lane_tab.luau`, 16 hunks
- `apps/zgx/ui/templates/zeron-v2/screens/chat/composer.luau`, see section 3

No commit, abort, stash, reset or checkout. `.base.json` not touched, nothing blessed.

## 1. Default `screens/chat/lane_tab.luau`

The rule I followed: upstream's side chat parity is the base wherever it changed behaviour. Ours stays wherever upstream did not touch it. The composer decisions from the brief go onto the `ds.Composer { ... }` call.

| Hunk group | Resolution |
|---|---|
| requires | Union. Kept Find, look, DropOverlay (upstream's) and AppCommands, Outgoing, PanelState, Pills (ours). Dropped Carried, Invocations, Appshots, Quote because nothing uses them after the send resolution below. |
| `composer(...)` signature and its caller in the Dock | Both changed. Union: `composer(chat, view, name, focus, open_model, split, focused, panel_key, tab_id)`. The Dock keeps our `ui.column { owners(chat, split), composer(...) }` wrapper (the delegate owner line). |
| field / take_keys (ours) vs upstream's chips comment | Kept ours: `field`, `take_keys`, `PanelState.focuser`. Also pass upstream's `focus` state (`focus = if split then nil else focus`). |
| draft and chosen sync | Both changed. Took ours: the side chat draft lives in `Shared` drafts, which `Shared.take(chat)` and `Outgoing.parts` need. Upstream binds asks for every side chat now, not only splits, so the chosen to `Shared.set_draft_of(chat,"chosen")` write-back moved out of `if split`. A question's picks now persist for non-split side chats too. Kept upstream's `carried:set(Shared.cargo_of(chat))` effect and removed our duplicate `carried:set(d.cargo)`. Dropped upstream's `chat_lane_quotes_*` and `chat_lane_chosen_*` states. |
| asks / notice / edits | Both changed. Upstream's structure: `Asks.bind` for every side chat, `Asks.queue_edits`, and the "tab closed mid-edit" effect. Kept our `notice` callback and our `shown_notice` (the `refused` send ack) next to upstream's `say`. `edits.focus = take_keys`. The edits' cargo comes from `Shared.draft_peek(chat).cargo` and is written through a new local `set_cargo`, which writes the words to the chat's draft before the chips. Without that, our draft read-back effect put the old words back over a queued message being edited. This was caught by `a queued message's file shows as a chip ... saving keeps it` with the deck on: it failed before the fix (`commit::files=...` with empty text) and passed after. |
| duplicate `fast`/`options` states | Git kept both sides' declarations without a conflict. Kept ours (`options` defaults to `{}`, as the chat page's `chat_options` does) and upstream's `plan`. |
| seeding effect | Both changed. Kept ours: `Shared.resolve_model` effort, and Fast/options from the running chat. Added upstream's loop for `plan` always, and for Fast/options only before the chat runs (taken from the parent's open chat). Each pick is compared with `Shared.same_pick`, where none and off count as the same, so our `{}` options default still takes the parent's options when they arrive later. The whole set is compared with `same(now, was)`. |
| pick landing effect (ours) | Added `plan` to the picks that land on a running chat at once, as the chat page's FIELDS do. A queued send carries no picks (upstream), so without this a plan toggle would wait. |
| `picks()` | Took upstream's (adds `plan`). |
| accounts / completions / take_keys on mount | Accounts are now unconditional (upstream). Took upstream's `Completions.bind { key, text, agent, target, files, in_chat, run }` with `run_command` (`/model` opens its picker), nil for a split pane. Dropped our old-API bind (`attachments`, `mention_failed`, `mention_token`). Kept upstream's `lanes.take_keys` focus on mount, our `queue_pictures`, our `expired` line. |
| model picker | One `open_model` state: the Tab's (upstream's, registered in `pickers` for `M.open_model`). It feeds `ds.Composer.open_model`, `run_command("model")` and model_switch's `back`. Removed our `chat_lane_model_open_*` state. Kept all our `model_*` props and `context_tokens`. |
| profiles | Did what the resolved default composer does: the `composer_profiles` binding, its dialog and `req.profile` stay; the `profiles` and `open_profiles` props are gone. |
| cargo / attachments | Both changed. Took upstream's `on_attach` and `on_paste_image` (nil for split, focus after) and added our `clipboard = true` image flag. Took upstream's `drop_overlay = false` and no `on_files` (the tab's `own_drop_zone` takes drops). Kept our `on_paste_text` and `on_open_pasted` via `Shared.cargo_props(chat)`: long paste becomes an attachment, which upstream did not touch. |
| other props | Upstream's `send_with`, `on_escape`, `disabled`, `models_loading`, `on_new_project` (`add.open()`). Ours: `footer_git`, `footer_status = split == true`, `harnesses` from `c.tabs or c.harnesses`. Dropped `stats`, `working`, `mention_failed`, `mention_token`. |
| `on_send` | Both changed. Our body: AppCommands `/btw` side and compact, `linked_elsewhere`, `Shared.set_draft_of` + `Shared.take(chat)` + `Outgoing.parts`, `Shared.restore` on failure, `req.restores`. Upstream's additions: `editing` goes to `edits.finish("commit")` first; `command_of` goes through `run_command`; a send while running is queued (`req = {}`, direct `store.send`, no transcript row). Dropped upstream's Carried/Invocations pack lines, since `Outgoing.parts` already encodes invocations. It no longer returns `false`, because `Props.on_send` is `(text) -> ()`. |
| trays and pills | Took upstream's: every asks prop unconditional, `on_queue_edit/save/cancel` (not on a split), `on_stop_task`, `tray = tray`. Kept ours: `can_steer = asks.can_steer`, `on_queue_steer_all`, `queue_pictures`, `on_dismiss_todos`. `tasks = asks.tasks` (deck off). **Both changed, took a union:** our `pills` row was split-only (`if asks`), and side chats now get it too because they now have asks. With the deck off, the queue and tasks show through it. |
| transcript props | Both changed. Kept our `annotate = Shared.notes(...)`, since the chat page (`session.luau`) and merged `ds/transcript` use annotations and have no `on_mention`/`on_attach`. Dropped upstream's `quote`, `attach_quote` and `quotes`. Added upstream's `find = find.marks()` (not on a split) and `open_sender`, next to our `threads`. |
| layout | Our `sidechat-context` line, then upstream's transcript column with `find.Bar()`. |

## 2. v2 `templates/zeron-v2/screens/chat/lane_tab.luau`

Same resolution as the default, minus every split branch. Upstream's v2 copy lacks `M.tile`, `M.state`, `M.open_find`/`M.open_model`, Find and the body Escape handler, so I followed v2's shape and did not add them. `open_model` is a local `use_state` in `composer`, as in upstream's v2. Seeding uses `Shared.same_pick`, because v2 has no `same` helper. Requires: added Pills, Asks and DropOverlay; nothing else.

## 3. v2 `templates/zeron-v2/screens/chat/composer.luau`

It arrived resolved: no markers, mtime 23:41:25, after the merge and before I started. Someone else wrote it. I checked it against the brief's rule. `diff screens/chat/composer.luau templates/zeron-v2/screens/chat/composer.luau` gives exactly the differences v2 had on purpose on main (main default against main v2):
- where Asks is required
- no `route.new_chat_project` effect
- `queue_pictures` order
- no split and sidebar snap effects
- no `size.h >= 1` guards

Every other line equals the resolved default. I made no edits and staged it. Note that this stages a file I did not write: the brief says "git add only paths you resolved", and my justification is that it is an owned path and I checked it line for line against the brief's rule.

## 4. Tests

The real worktree cannot run any side chat test yet because of a merge defect outside my paths (first item in section 5). I checked in scratch copies of `apps/zgx/ui`: `scratchpad/lanes/check2`, cloned after the UI agent staged `shared.luau`. The copies carry two shims for files outside my scope:
- (a) our function hook renamed from `lanes.take_keys` to `typing_takes`, in `lanes.luau`, `typing.luau` and `panel/init.luau`;
- (b) `context_usage.Card = context_usage.Body`.

The CLI was the pinned scratch `zgx`, with all seven env vars unset. Mock fixtures only; no model ran.

| Filter | Deck off (shipping) | Deck on |
|---|---|---|
| `side chat` | 57 passed, 9 failed | 62 passed, 4 failed |
| `lane` | 15 passed, 1 failed | not run |
| `split` | 19 passed, 0 failed | not run |
| `side chat` with the v2 lane_tab overlaid | 53 passed, 13 failed | 58 passed, 8 failed |

What fails, and why none of it is the lane wiring:
- **Deck off only:**
  - `message that didn't go` waits for "Open Alerts".
  - The four `side_chat_queue` tests click "Open Queued".
  - These are upstream tests written for the deck. With the deck off, a probe showed the notice "Your message didn't send" above the side chat composer, no toast, words kept, and the queue in our pill row's "Queued messages" list. All of them pass with the deck on.
- **Both deck states:**
  - `new side chat's footer` line 308, `by > ay`: our test expects the place chip under the pill, but upstream's footer is one row.
  - `profile chip changes that chat`: the profile chip was dropped by decision.
  - `⌘/ opens its own model picker` line 193: it expects upstream's picker `Search` textbox. A probe showed our U18 compact picker opens, `listbox "Model"` focused, `model:true`.
  - `passage mentioned ... chat_lane_quotes`: upstream's quote-into-draft path, dropped for our annotations (see section 1).
- **`lane`:** `Working dot on its badge` fails on the side chat dot. `panel/init.luau` (the UI agent's file) shows upstream's `Lanes.state` end-of-tab mark instead of our dot for side chats.
- **v2 extras:** Find, `/model`, tile and tab state fail because upstream's v2 copy has none of them (section 2).

Behaviours I changed, checked with temporary probes in check2 (deck on; the probe file was removed afterwards):
- **Chosen write-back for non-split side chats.** After picking "A new branch" in a side chat question, `chat.composer.drafts["side-a"].chosen.fix == true`. With the write-back put back under `if split`, the same probe fails at that assertion. Restored after.
- **Enter (not Save) while editing a queued message.** The call `queue_finish:side-a:q1:commit:Queued words` is made, and the box afterwards reads "My own draft", so the set-aside draft survives ds.Composer's clear after `on_send`. The shipped test covers only the Save button.

Not run:
- `zgx check`: luau-lsp is not installed, so there was no type check. `zgx lint` on both lane_tabs: 0 errors, 0 warnings.
- Rust `zeron_v2_is_in_step` and the v2 shell_fixture tests: not run, and not blessed.
- No Dev launch.

## 5. For the parent (outside my paths, not edited)

1. **`screens/chat/lanes.luau` name collision, which blocks every side chat test in the real tree.** It merged cleanly but defines `M.take_keys` twice: ours as a function hook (line 219, set by `panel/init.luau:666`, called by `typing.luau:19`) and upstream's as a state (line 349, set in `new_side_chat`, read by lane_tab). The panel's assignment replaces the state, so `lanes.take_keys:peek()` fails ("attempt to index function with 'peek'", lane_tab.luau:765). Suggested fix: rename our hook (e.g. `typing_takes`) in `lanes.luau`, `typing.luau` and `panel/init.luau`. That is what the scratch copies did.
2. **`ds/composer.luau:736` calls `context_usage.Card`, which does not exist** (ours has `Body`). Every composer that shows the context ring crashes in tests.
3. **`ds/composer.luau` `send()` calls `props.on_send(text)` and then always `value:set("")`.** The default composer's "`false`, so ds.Composer leaves it as it stands" contract is gone. The `where.blocked`, `too_large` and credits paths, and lane_tab's early returns, now clear the draft. Lane_tab's words still come back on a failed send through `Shared.restore`.
4. Tests to update for the decisions: `lanes_in_place` footer `by > ay` (line 306) and the profile chip test; upstream's deck tests (`Open Alerts`, `Open Queued`) need `Deck.on`; `side_chat_parity` `Search` textbox (line 193) and `chat_lane_quotes` (line 233).
5. Folders left behind (session scratch only, APFS clones, nothing in the repo): `scratchpad/lanes/check`, `scratchpad/lanes/check2`, and the base/ours/theirs extracts in `scratchpad/lanes/`.
6. Incidental, not fixed:
   - v2 lane_tab's `on_jump = if split ...` reads an undeclared `split` (nil). It was there on main and at base.
   - The resolved default composer keeps an unused `profiles` local; lane_tab mirrors that.

## 6. Single-side names the two lane_tabs now rely on

All of these resolve in the current tree.
- `Shared` (ours): `cargo_props`, `linked_elsewhere`, `notes`, `refuse_in`, `restore`, `take`, `draft_of`, `draft_peek`, `set_draft_of`, `threads_for`, `resolve_model`, `same_pick`.
- `Shared` (upstream): `own_drop_zone`.
- `asks` (ours): `can_steer`, `on_queue_steer_all`, `on_dismiss_todos`.
- `lanes` (upstream): `take_keys` (state), `open`.
- The panel (upstream): `Find.bind`, plus `finders`/`pickers` for `M.open_find`/`M.open_model`.
