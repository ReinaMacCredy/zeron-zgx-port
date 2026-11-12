# up138 merge: apps/zgx/ui outside the composer

Worktree `.maestro/worktree/up138`, merge of `origin/main` (`accccc852`, v0.2.138) in progress. Every file below is resolved (no markers) and `git add`ed; nothing committed, aborted, stashed, reset or checked out. The diff3 views I worked from (base/ours/theirs of each file) are in the scratchpad `ui3/`.

## Reina's ruling on the sidebar (coordinator message mid-task)

Our Organize > Inbox mode stays the sidebar's behaviour; upstream's Activity merges in as code but is off and offered nowhere. What I did:

- `screens/settings/init.luau`: no Activity page (upstream's `add(activity_page, ...)` not taken). `screens/settings/activity.luau` stays in the tree, unreferenced.
- `ds/sidebar.luau` (and the v2 copy): upstream's `activity_rows` (the View menu's "Activity" checkbox and "Activity settings…") deleted, and the `on_activity_settings` prop removed. The Activity list code (`if act then ... return finish() end`), its shelves and `act` gating stay as code.
- `screens/shell/sidebar.luau`: `activity = activity.on` is still passed (the view's code stays wired); `on_activity_settings` is not. Sleep entries in the chat's context menu are gated by upstream on `activity.on:peek()`, so with it off they never show. "Move to" is gated on `not activity.on`, so it shows as before. **Stop waiting** (upstream's waits feature, shown on a chat whose status is `waiting`) is not Activity: I left it in the chat menu. Say if it should go too.
- `screens/shell/activity.luau`: `M.on` is `ui.state(...)` instead of `ui.persist(...)`, so a value persisted by any earlier build cannot turn it on, and nothing in the app sets it. (Its doc line says so.)
- Our Inbox page on the rail (`screens/inbox`) untouched.
- Proven with a throwaway probe in a scratch copy (not in the repo): `activity.on` reads false on the shell fixture, the View menu has no "Activity" checkbox or "Activity settings…", Settings lists no "Activity". Falsified: putting the settings page back makes the probe fail.
- Consequence: `tests/sidebar_activity.test.luau` (upstream's, added clean by the merge, not mine) now fails 9 of 11. Two fail because the View menu row is gone (by the ruling). The other seven set the state on and look for upstream's shelf titles ("Working 1"), which our sidebar's title rows (ours won in ds/sidebar) do not label that way; they would need upstream's disclosure labels. With the view unreachable, that suite tests nothing a person can reach: it should be deleted or skipped. I did not delete it (deletion needs your word).

## Per file

| File | How resolved | Both changed, took |
|---|---|---|
| `account/sessions.luau` | Union of the doc lines (`settle`, `sleep`, `stop_waiting`). All three functions exist below (auto-merged). | – |
| `chat_fixture.luau` | Union: our `stub.queue` (queue_answer, publishes the shorter queue) now takes upstream's `failed` and its `steer_fails` command; on a failing send it calls `failed` and returns a rejected promise so our asks path says it too. Our `stub.steer_all` and upstream's `QUEUED_FILES` both kept. | – |
| `ds/dropdown.luau` | Ours: the folding mechanism (`expanded`/`on_expand`) stays removed (U18 model picker, locked). Upstream's `loading` prop and its skeletons added. Upstream's `back_on_chosen()` call in the list's `on_resize` (auto-merged) removed: it belongs to the folding we dropped. A duplicate `Skeleton` require (both sides added it) removed. | Folding: kept ours (locked U18). |
| `ds/init.luau` | Ours (the lazy design-system index). Upstream's one change, `DatePicker`, re-applied in both the type table and `lazy`. | Index shape: ours. |
| `ds/look.luau` | Both: upstream's `material.solid_theme()` first, then our popup-solid and wallpaper tint (which reads `out["zeron.window"]`). | – |
| `ds/sidebar.luau` | Session type: one `shelf: string?` serving both views. Props: ours (`fan_view`) + upstream's `activity`. Drafts section (ours) then upstream's Activity block. Section header: ours (upstream only wrapped the count hint in a padded row ours no longer has). Presence key: `if act_now() then "activity" else by/sort/active_first`. View menu: our submenu layout; upstream's Activity rows removed per the ruling; our Inbox row is disabled while Activity is on, as upstream disables Organize/Sort. Create section: upstream's `Menu.Row` with `disabled = act` on our layout. | Section header: ours. View menu layout: ours. |
| `locales/en.json`, `locales/zh-Hans.json` | Three-way JSON merge (script in scratchpad `ui3tools/jmerge.py`): union, no string where both changed. 25 keys we had deleted and upstream still has are kept (the parent prunes): `ds.composer.work_in`, `ds.transcript.{you,agent,several_messages,two_names,n_messages,mention,attach,mention_hint,attach_hint}`, `ds.composer_dock.{hint_last,queued}`, `ds.model_picker.{star,unstar,reasoning}`, `settings.appearance.{reduce_motion.system_on,reduce_motion.description,glass.description}`, `shell.sidebar.star`, `shell.add_project.{couldnt_add,add_this_folder,folders,clone_section,devices}`, `engine.update.short`. 4119 keys in each, the same set in both. Then `tools/i18n.py merge` (empty fragment) regenerated `ds/locale_en.luau` (also staged: it gains upstream's ds.* keys and the 25 above), and the `"spend": { "title": ... }` one-liners restored by hand. Both files parse. | none |
| `screens/chat/asks.luau` | Requires: both (`queued`, `Dock`, `Carried`). Bind props: ours (`notice`, `saving`) + upstream's `say`. `on_queue_send`: our flow kept. Our `say()` helper falls back to upstream's `b.say(tone, key)` when there is no `notice`: a key alone; with an error only "queue send failed" is said, as upstream's `chat.composer.didnt_send` (the others take `{err}`, which upstream's say cannot fill). Upstream's `queue_edits` (auto-merged) stays. | Queue send: our flow. |
| `screens/chat/find.luau` | Upstream's `bind(name, messages, can_open, bar_id)` factory taken; our `plain` blocks (compaction words, rows' own text) re-applied inside it. Exports unchanged for the chat page. | Module shape: upstream's. |
| `screens/chat/session.luau` | Both transcript props: our `threads`, upstream's `open_sender`. | – |
| `screens/chat/shared.luau` | Ours kept whole (annotations, numbering, paste-as-file, stat'd attachments, refused, `cargo_props`), plus upstream's API the side-chat composer uses, implemented on our helpers: `peek_cargo(key?)`, `push_cargo(key?, item)`, `take_cargo_of`, `restore_cargo_of`; `mention`/`attach_quote(q, key?)` (we had removed them) back. Our `cargo_of`/`set_cargo_of` already matched upstream's. `mention_chat(id, key?)`: our self-mention refusal, now per key through `refuse_in`. Upstream's `dropping_own`/`own_drop_zone`/`jump_width`/`pill_width` auto-merged. No function defined twice. | Comment chip's target: ours. |
| `screens/chat/store.luau` | One `queue(id, op, failed?)`: upstream's failure callback or quiet, and it still returns the call (our callers chain it). `steer_all` kept. | Signature: both. |
| `screens/panel/init.luau` | LaneModule type: union, every lane function optional. `keyboard_back` kept, upstream's `find_in_lane`/`model_in_lane`/`close_active_tab` added (guarded: our `lane_tab` has no `open_find`/`open_model`/`tile`/`state`; upstream's has no `TabIcon`/`running`; the panel works with either). Tab tile: upstream's `make_tile()`; our Working dot wraps it for subagents, and for side chats only when the lane module has no `state` (upstream's shows the state in the tab's end slot instead). | Tab tile: upstream's, our dot kept where theirs has nothing. |
| `screens/settings/init.luau` | Ours (lazy page modules). Activity page not added (ruling). Our Check for Updates command block removed from here (moved to the shell, below), with the two requires only it used. | – |
| `screens/shell/init.luau` | `runs["shell.check_updates"]` in the shell (upstream's place) with OUR body: Zeron's update prompt (`update_prompt.luau` + `engine/update`). ⌘W comment: upstream's plus our rule. Session hover card: upstream's full-window wrapper (so a leaving card isn't offset) with our fields and our 4 pt gap. | Check for Updates: kept ours (see below). |
| `screens/shell/keys.luau` | Upstream's: Check for Updates then a rule then Settings, in the Application menu; `elsewhere` dropped (the shell makes it now). | Menu placement: upstream's. |
| `screens/shell/page.luau` | Tab strip `right`: ours. Upstream's absolute update-button mount, its width term and its require removed: the button now lives in the title bar's actions row (below). | Strip reserve: ours. |
| `screens/shell/session_tabs.luau` | Ours: we replaced `TAB_STATES` with `SessionRow.URGENCY`, which already ranks `waiting`. | Upstream's `waiting` is covered by ours. |
| `screens/shell/sidebar.luau` | Requires: both (`Glass`, `activity`). Shelf/rank: `activity.shelf` first; with Activity on its rank, else with our Inbox on `inbox_place`; one `shelf`/`rank` pair on the row (upstream's duplicate keys dropped). Chat menu: ours (Archive moved up, no working gate). | Archive while working: kept ours (gpui parity, c0013b147); upstream extended the gate to `waiting`. |
| `tests/chat_tasks.test.luau` | Our pill-row assertions kept for the existing three tests; our plan tests and upstream's new "subagents run in the Running tray" test (deck: `Open Subagents`) both kept. | Tray assertions: ours, until the deck lands. |
| `templates/zeron-v2/ds/sidebar.luau` | Same as the base: both props; Activity menu rows and `on_activity_settings` removed. | – |
| `templates/zeron-v2/screens/panel/init.luau` | Same as the base: `keyboard_back` + `close_active_tab`, reset of all five. | – |
| `templates/zeron-v2/screens/shell/init.luau` | Same as the base: `runs["shell.check_updates"]` with our prompt body. | – |
| `screens/shell/title_bar.luau` (not conflicted) | Mounts the update button (below). | – |
| `screens/shell/activity.luau` (upstream's, not conflicted) | `M.on` unpersisted (ruling). | – |

`.base.json` and the v2 `composer.luau`/`lane_tab.luau` untouched; nothing blessed.

## Check for Updates: the one upstream behaviour not taken

Upstream's command routes to Settings > About and checks there. Ours opens Zeron's update prompt (gpui `render_update_prompt`), which the brief says to keep working. Two commands with one id can't both stand, and with `elsewhere` the shell never emits the menu rule, so the shell now owns the command with our body. `tests/update_prompt.test.luau` passes. **`src/shortcut_tests.rs` (~lines 598-623, the src agent's file) asserts the menu order (Check for Updates…, rule, Settings: our keys now give that order; not run here, the host build is the other agents') and then `/settings/about` after running the command, which will fail.** The parent or the src agent decides: keep ours and change that assertion, or take upstream's route and leave `update_prompt.luau` without an entry point.

## Update stack

- Where: `screens/shell/title_bar.luau`, inside our top bar's `#titlebar-actions` row (A2 chrome unchanged), immediately before the right-panel toggle: `ui.show(updates.shown, updates.Button {})`. Probe on the shell fixture: `#updates-button` at x 1113, 51x28, the "Panel" toggle at x 1166. Falsified: without the mount line the probe fails.
- Because it is in the actions row, `art.actions_w` counts it, so the tabs' reserve and Expand (`page.luau`) move over without a term of their own. Order with the panel open: Expand, session details, updates, toggle (upstream: updates, Expand, toggle). Over a wallpaper the actions island's glass takes it in too. The button is 28 tall in a 24 row (centred, not clipped). On a page without the toggle it stands at the bar's right end. v2 uses the same title bar, so it gets the button too.
- What it reads: `ui.shared("updates")` (host `src/updates.rs`: every device's agents and other devices' Zeron, actions `updates.run`, `updates.apply_zeron`) and `ui.shared("about")` for this Mac's Zeron.
- Overlaps, all kept working: `screens/engine/update.luau` (idle-engine restart watch, mounted in shell/init) and `update_prompt.luau` (Check for Updates…) cover this Mac's Zeron, which the button's list also shows from `about`. Settings > Providers' per-agent Update buttons do what the button's agent rows do (same engine harness-update status): two doors to one action. Notifications' "Agent updates" switch (`agentUpdateNotifications`, the same on base, ours and upstream) only governs banners; nothing in the button reads it, and nothing needed wiring.

## Composer / project picker call sites left for the parent

- `screens/shell/init.luau`: preloads `@app/screens/shell/add_project` (module list ~line 63), `runs["shell.new_project"]` loads it (~338), and mounts `AddProject()` in the overlay div (~840). Same in v2 `screens/shell/init.luau` (62, 291, 702).
- `screens/shell/sidebar.luau` ~689: the project filter's "New project" loads `add_project` and calls `open()`.
- `screens/shell/page.luau:33`: `require("@app/screens/chat/lane_tab")` (lane_tab still has markers: every suite that mounts the shell fails to load the page until it is resolved).
- `screens/chat/asks.luau`: requires `@ds/composer_dock` and calls `Dock.steerable`; `on_queue_send`, `on_queue_steer_all` (calls `store.steer_all`), the `notice`/`saving` props (ours) and `say` (upstream's).
- `screens/chat/store.luau`: `queue(id, op, failed?)`, `steer_all`.
- `screens/chat/shared.luau`: both cargo APIs (ours: `take(of)`, `restore`, `cargo_props`, `paste_text`, `open_pasted`, `refuse_in`, annotations; upstream's: `peek_cargo`, `push_cargo`, `take_cargo_of`, `restore_cargo_of`, `attach_quote(q, key)`, `mention`, `own_drop_zone`, `pill_width`, `jump_width`), and `open_model_picker`.
- `screens/panel/init.luau`: lane module functions from `screens/chat/lane_tab` (`TabIcon`/`running` ours; `tile`/`state`/`open_find`/`open_model` upstream's). If upstream's lane_tab lands, side-chat tabs show the state slot instead of our dot and the last step of `tests/lanes_in_place.test.luau` "a lane's tab wears the Working dot..." (side chat) changes.
- `tests/chat_tasks.test.luau`: the three tray tests assert our pill row (`#pills-shells-pill`); upstream's versions assert the deck (`Open Running`, `role:tab "Open Alerts"`), and upstream's new subagents test needs the deck.
- Locales: the 25 keys listed above.

## Tests

All runs from a scratch copy of the worktree's `apps/zgx/ui` (the worktree's `screens/chat/lane_tab.luau` and its v2 copy still hold the parent's conflict markers, so every suite that mounts the shell fails to load the page there; I replaced those two files with `main`'s in the copy). Seven ZERON_* variables unset, mock fixtures only, no model run.

- `zgx lint` on all 24 files I touched: 0 errors (121 token warnings, the usual).
- Probes (throwaway, scratch only): update button in `#titlebar-actions` before "Panel" (pass; fails without the mount line); Activity offered nowhere and off (pass; fails with the settings page put back).
- `zgx test ui "update"`: 13 passed, 1 failed (`About says which Zeron this is`, known red). Includes `updates_button` (all 8) and `update_prompt` via `shell.check_updates`.
- Full suite, three trees:
  - `main` as is (baseline): 1396 passed, 4 failed (the two known About reds, plus `a thousand tasks` and `thousands archived`, timing-sensitive).
  - Merged tree with the parent's composer files as they stand now: 1261 passed, 218 failed. Dominated by the composer being mid-swap (`completions.luau:91: attempt to index nil`, `#field`, `#picker-model-profile`, `Open Queued`, `composer_place_fixture.luau:157`).
  - Merged tree with every "not yours" composer/project-picker file put back to `main`'s, to isolate my files: 1378 passed, 101 failed. By suite: new_project 18, side_chat_parity 14, composer_place 11, sidebar_activity 9, side_chat_queue 9, side_chat_attach 7, queue_attachments 5, lanes_in_place 5, panel_home 3, chat_where 3, solid_text 2, new_project_cloud 2, chat_threads 2, and one each in wallpaper, tasks_page, sidebar_in_place, settings_in_place, settings_archived, model_picker_in_place, link_menus, composer_in_place, chat_tasks, chat_invocations, chat_actions. All but the ones below need upstream's composer, deck, lane_tab or project picker (they look for `Open Queued`, `Open Alerts`, `.side-chat-tab`, `chat_lane_*` state, the new-project palette steps, `#composer-place-*`), or are the known reds and timing tests. Ones touching my half:
    - `sidebar_activity` (9): by the ruling, see above.
    - `sidebar_in_place` "every folded section's count ends on the same line": upstream's test of the section header I kept ours for (no "Projects" title in our layout). Parent/Reina call.
    - `chat_tasks` "a chat's subagents run in the Running tray": upstream's deck test I kept (needs the deck).
    - `solid_text` (2): looks for a "Frosted glass" switch our Appearance page doesn't have (not my file; upstream's test).
  None of them is a load error or crash in a file I resolved.

## Not done, left, noticed

- No Dev launch and no shots (not asked of this half).
- `sidebar_activity.test.luau`: see the ruling section.
- Upstream's `screens/shell/updates.luau:863` hard-codes `#000000` (design lint warning); upstream's, untouched.
- Two Inbox-ish doors exist in code (our Inbox, upstream's Activity) but only ours is reachable now.
