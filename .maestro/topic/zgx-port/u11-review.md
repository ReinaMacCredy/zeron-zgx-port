# U11 correctness review: tabs, switcher, page slide, swipe (zgx)

Working tree on main, read only, app not run. Framework citations are ~/Code/zgx at the pinned rev 6d20b0de.
Confidence is my own; a refuter should check each one.

## 1. HIGH. Landing from the switcher (or the palette) overwrites the chat's thumbnail with a picture of the overlay
- Where: `apps/zgx/ui/screens/shell/switcher.luau:91`, `:182-186`; `apps/zgx/ui/ds/command_palette.luau:1286-1288`.
- Trigger: hold Ctrl, Tab to chat B, release, on chat A.
- Chain: `M.commit` runs `cards:set(nil)` and then `go(id)`. The route effect then sees `cards:peek() == nil` and calls `picture_of(A)`. `Element:snapshot` crops the frame the window last showed (`crates/zgx/src/widgets.rs:3109-3148`), and that frame has the cards over the page.
- Wrong result: A's good picture, taken at `M.step` (`:238-240`), is replaced by one with the switcher in it. The next Ctrl+Tab shows that. The palette does the same: `open:set(false)` comes before `item.run()`, so the `view.palette` guard is already false.
- Reference: gpui skips the snapshot on commit on purpose (`crates/ui/src/shell/switcher.rs:341-343`).
- Confidence: high. The only unverified step is which frame the host hands back, and the comment at `:90` assumes the same thing.

## 2. HIGH. A pointer at rest under the overlay takes the highlight, so a quick Ctrl+Tab goes to the wrong chat
- Where: `apps/zgx/ui/screens/shell/switcher.luau:324-328`.
- Trigger: pointer resting mid-window, where the centred cards appear. Press Ctrl+Tab and release.
- Chain: `M.step` sets `hi` to 2. `refresh_hover` runs on any layout or geometry revision change, with no pointer motion (`crates/zgx/src/widgets.rs:3917-3947`, `crates/zgx/src/input.rs:1516-1531`), and the modal appearing is such a change. The card under the pointer gets `on_hover(true)` and `hi:set(at)`.
- Wrong result: release commits the card under the cursor, not the previous chat. The existing test does not catch it because its pointer was last on the sidebar.
- Reference: gpui's handler looks the same (`switcher.rs:464-472`), but I believe gpui's `on_hover` fires only on mouse-move (unverified, working from memory).
- Confidence: high for zgx. Medium that this differs from gpui.

## 3. MEDIUM-HIGH. Chats running at launch reopen tabs the person closed, every launch
- Where: `apps/zgx/ui/screens/shell/tab_rules.luau:17`, `:40-53`; `apps/zgx/src/sessions.rs:382`, `:460`.
- Trigger: chat X is working (the engine outlives the app) and its tab was closed. Relaunch.
- Chain: `state == "ready"` means only that the Chats frame arrived. Live states come from a separate watch (`sessions.rs:241-255`). If Chats lands first, X has no status, so `last[X] = ""`. The Live frame then makes X "working", and `new_run` is true, so `add_tabs` reopens it. The same happens to a chat waiting on input.
- Reference: gpui returns nothing until `sessions_synced() && spaces_synced` (`crates/ui/src/shell/tabs.rs:1085-1087`). The zgx host has no such flag.
- Confidence: high on the logic. Frame order is not guaranteed; Chats is subscribed first.

## 4. MEDIUM. The first press skips a chat, or does nothing, when the chat showing is not in the candidates
- Where: `apps/zgx/ui/screens/shell/switcher.luau:106-116`, `:155`, `:229-236`, `:241`.
- Cause: `start` assumes `order[1]` is where you are. `strip(true)` keeps only tabs with a status, and `sidebar.order` leaves out folded rows and rows past "Show N more" (`sidebar.luau:848-850`).
- Trigger A: the current chat is idle and in a folded project, or outside the 1h window. MRU is [cur, x, y]. Order becomes [x, y], `start` is 2, and release goes to y, skipping x.
- Trigger B: the same with only x left. `#order == 1` returns true, so nothing happens and x is unreachable. gpui has the same early return, but its order would still hold the current chat.
- Trigger C: on a plugin page with no chat current, `start` is again 2, so the most recent chat is skipped. gpui goes home first.
- Reference: gpui's strip keeps the focused tab, because `idle_tab_ids` excludes it (`crates/ui/src/shell/tabs.rs:1133-1141`, `switcher.rs:302-308`).
- Confidence: high.

## 5. MEDIUM. Losing window focus with Control held navigates instead of cancelling
- Where: `apps/zgx/ui/screens/shell/switcher.luau:194-199`; `crates/zgx-desktop/src/application.rs:4253-4255`.
- Trigger: cards up, then another app takes focus (Cmd-Tab, a click on another window).
- Chain: the host clears held modifiers on focus loss, the effect sees none held, and `M.commit()` runs. `dismiss_popups` does not close a modal, since only anchored portals register as popups (`crates/zgx/src/compose.rs:4201-4215`), so nothing cancels first.
- Wrong result: the route moves to the highlighted card with nobody having let go on it, and a `refocus` runs. No stuck overlay results, so the "release never arrives" case is covered, by committing.
- Reference: gpui commits only from `on_modifiers_changed` (`crates/ui/src/shell.rs:10120-10129`). Whether gpui gets such an event on deactivation is unverified.
- Confidence: high on the behaviour. Medium that cancel is the intended outcome.

## 6. MEDIUM. A two-finger swipe over an open modal steps the history underneath it
- Where: `apps/zgx/ui/screens/shell/init.luau:512-523`, with the removal of `pane.on_navigate` from `page.luau` and the settings pane.
- Trigger: palette, switcher or add-project dialog open; swipe across it past 110pt.
- Chain: a portal's owner is a child of its parent (`crates/zgx/src/compose.rs:3603-3616`), so the root is the nearest navigator and swipe follower (`crates/zgx/src/input.rs:881-890`). `follow_swipe` has no modal check. `route.back()` runs under the modal.
- Wrong result: the page changes behind the palette. With the switcher up, `here` differs at commit, so a card can no-op or land elsewhere. The step also fires `page.luau`'s `stepped` effect, whose `refocus()` bumps `chat_shared.focus`; whether that pulls focus out of the modal's scope is unconfirmed.
- Confidence: medium. Read from the code, not exercised. I did not trace hit-testing through a modal backdrop to confirm the target.

## 7. MEDIUM. A chat deleted elsewhere is never reconciled, and history can land on it
- Where: `apps/zgx/ui/screens/shell/tab_rules.luau:59-62`; `route.luau:648-658`; `swipe.luau:116-120`; `switcher.luau:181-186`; `split.luau:626`.
- Trigger A: the focused chat is deleted from another device. Only the local delete paths move the route (`sidebar.luau:906`, `:1287`).
- Trigger B: open a, open b, delete a, press Back or swipe. `can_back` stays true, since history is never pruned, and the route lands on `/session/a`.
- Trigger C: a chat deleted while cards are up, then commit. `Card` and the list are built once.
- Wrong result: `in_session()` keeps the session page with `route.session` nil. The focus effect adds an invisible tab (`split.luau:497-507`), and `shown` filters it, so no tab is selected. In a multi-pane tab, the dead chat stays as the focused pane because `:626` exempts it.
- Reference: gpui clears the selection when the chat vanishes (`crates/ui/src/state.rs:1677-1684`).
- Confidence: high on the missing reconcile. I did not confirm what `chat.Session()` draws with a nil session.

## 8. MEDIUM-LOW. A run going quiet and coming back reopens a closed tab
- Where: `apps/zgx/ui/screens/shell/tab_rules.luau:41-52`; `apps/zgx/src/sessions.rs:1078`.
- Trigger: chat working with its tab closed; no live update for 45 s (host asleep, or another device offline). Status becomes idle or done, `last` records that, and the next live row makes `new_run` true.
- Reference: gpui keeps the old baseline for exactly this (`crates/ui/src/shell/tabs.rs:1098-1115`).
- Confidence: high.

## 9. MEDIUM-LOW. A failed snapshot frees a slot number that is still in use, so one chat shows another's picture
- Where: `apps/zgx/ui/screens/shell/switcher.luau:67-68`, `:76`, `:82-84`.
- Trigger: a(1), b(2), c(3) held. Leave a while the page is hidden (panel expanded, so `layout_visible` is false and `snapshot` returns nil). `used` becomes {b, c}. Then leave a new chat d: `slot = #used + 1 = "3"`.
- Wrong result: c and d share `host:...:3`, so c's card shows d's picture. The eviction path also loses a slot on failure.
- Not a bug: retained pictures are bounded at 40 and deleted chats age out through the LRU.
- Related, low: names are per element (`crates/zgx-script/src/element.rs:1465-1469`) and dropped with the node, so a rebuilt page leaves stale `src` values in `pictures`, which draw blank rather than falling back to text. I did not confirm a non-reload path that rebuilds it.

## 10. LOW-MEDIUM. Tabs and a split disagree after a member is deleted
- Where: `apps/zgx/ui/screens/shell/split.luau:569`, `:917`; `session_tabs.luau:272`, `:438`.
- Cause: `drop_lone` reaps only `#panes == 1`.
- Trigger A: a 6-pane tab with one member deleted. `can_join` counts the ghost, so a drop is refused as full, while `can_take` (`:861-872`) uses pruned members and says yes.
- Trigger B: a 2-pane tab with one member deleted. The page shows it alone, but the tab keeps split chrome and "Close idle" never offers it.
- Trigger C: a multi-pane tab with all members deleted stays in `inset_split_trees` forever, invisible. The next `drop` rewrites only the current tab, so it is never cleaned.

## 11. LOW-MEDIUM. Pre-existing, not in this diff: dragging a divider errors when a deleted member changes the tree's shape
- Where: `apps/zgx/ui/screens/shell/split.luau:642-645` against `:660-671`, `:679-694`.
- Cause: dividers come from `M.shown`, which is pruned; `resize` and `shares_at` walk `M.current`, which is not.
- Trigger: `row(a, col(b, c, d))` with a deleted while b is focused. Shown is `col(b, c, d)`. Divider path `{}`, at=2. Root shares has 2 entries, so `shares[2] + shares[3]` is arithmetic on nil.
- With `col(row(a, b), c)` and c deleted, the drag edits the wrong node's shares and the panes do not move.
- Confidence: high from reading. I did not read the page's call site beyond the signature.

## 12. LOW. A new swipe during the pill's spring-back or pop fights the animation and the pill vanishes mid-gesture
- Where: `apps/zgx/ui/screens/shell/swipe.luau:88-91`.
- Cause: the condition settles only when nothing is moving (`way == 0 or not moving`). `moving` is also never cleared on complete.
- Trigger: release short, then swipe again within 180 ms, or a `cancelled` immediately followed by `began`.
- Wrong result: the running tween overwrites `center` each frame and its `onComplete` sets `way = 0`, hiding the pill until the next `moved`. In the 200 ms after a commit, `scale` keeps shrinking under the new gesture.

## 13. LOW. Ctrl+Tab under other overlays opens the cards and moves the route beneath them
- Where: `apps/zgx/ui/screens/shell/switcher.luau:207`.
- Cause: only `view.palette` is checked. gpui goes quiet for its whole `overlay_owns_keyboard` list, including add-project and pickers (`crates/ui/src/shell.rs:10097-10110`).
- Trigger: add-project dialog open, or a composer picker popover; press Ctrl+Tab.
- Also: the route-change snapshot guard at `:91` misses these overlays, so they land in the picture, where gpui excludes add-space (`switcher.rs:201-204`).
- Confidence: medium. Not confirmed that the command fires while a dialog holds focus.

## 14. LOW, unconfirmed trigger. Old-store duplicates leave two tabs with one key
- Where: `apps/zgx/ui/screens/shell/split.luau:445-458`, `:470-495`.
- Trigger: `shell_session_tabs` holding an id twice, or two keyless splits sharing a first chat, which the comment at `:468-469` admits. `taken_out` keeps both because `key == except`.
- Effect: not an infinite loop, since `Signal::set` compares deeply (`crates/zgx/src/reactive.rs:1095-1104`). But `shown` then has one key twice in a keyed `ui.each`, and the second tab is unreachable. The diff removed the effect that collapsed duplicate lone tabs.
- I could not show that such a store exists, or what `ui.each` does with a duplicate key.

## 15. LOW. A plain navigation can play the Forward slide
- Where: `apps/zgx/ui/screens/shell/route.luau:198-200`, `:214-216`; `page.luau` `stepped` effect.
- Cause: this branch does not consult the router's forward state, unlike the back branch at `:195`. The bookkeeping is old; the `sign` it now drives is new.
- Trigger: history `[a, b, a]`, step back to b, then click a in the sidebar. `entries[at + 1] == path` reads it as a forward step.
- Wrong result: `sign = -1`, so the page slides and `refocus()` runs for what was a new navigation.

## Checked, no bug found
- Focus after the switcher closes without navigating (Esc, or landing on the current chat): the modal's focus scope restores what had focus (`crates/zgx/src/input.rs:1869-1883`).
- Closing the last tab or the selected tab: `neighbour` falls back to new chat. The focus effect does not resurrect a closed tab (`split.luau:497-507`).
- A tab's chat deleted mid-drag: the framework keeps removed sources' listeners for `on_drag_end` (`crates/zgx/src/input.rs:739`, comment only, not traced), so `drag` should not stick.
- Agent-created chats auto-opening tabs: `with_parents` removes them from `now.chats` (`sessions.rs:970-975`, `:598`).
- `shell_tabs_seeded` on an old store, `closed` entries, and `os.time` against `created`/`updated`: units match (seconds).
- A swipe left mid-gesture: `watch` expires it at 500 ms stalled or 8 s silent, matching gpui, then stops re-arming.
- Idle frames: no timer, animation or effect here re-arms itself. `watch` ends with the gesture, and `top_bar.sliding` animates only on a goal change.
- `Control` release never arriving: covered by the host clearing modifiers on blur (see 5 for the outcome).
