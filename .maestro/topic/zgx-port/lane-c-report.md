# Lane C report (items 8, 9, 10)

Worktree `.maestro/worktree/lane-c`, branch `lane-c` (base 279cc5610). zgx Dev 84 (port 49884, mock, dead edge, never signed in), launched by a scratch copy of record-arrival.sh pointed at the lane-c build.

## Item 8: Appshots and "quicktab"

Assumption: "quicktab" is Quick capture (the double-Option chord that opens the task capture card; Reina's own words for it elsewhere were "nhấn đúp option để mở quicknote"). No other "quick tab" exists in gpui or zgx.

### Cause
- `/Applications/Zeron.app` (the zgx swap) is ad-hoc signed (`codesign -dv`: `Signature=adhoc`, no TeamIdentifier), same bundle id `sh.zeron.app` as the gpui app, which was signed with `Apple Development ... (37KC5R4999)`. TCC holds Reina's Input Monitoring / Screen Recording / Accessibility grants against the gpui app's signing requirement; an ad-hoc binary does not satisfy it, so macOS reads the grants as missing even though System Settings shows them on (the same trap recorded on 2026-09-22 for ad-hoc Dev bundles).
- Both chords ride one listen-only flagsChanged tap that installs only when `CGPreflightListenEventAccess()` is true (`apps/zgx/src/appshots/macos.rs` `ModifierChordTap::install`). No grant, no tap: neither the Appshot chord nor the Quick capture chord fires. Capture itself would also fail without Screen Recording.
- `apps/zgx/scripts/package-zgx-cutover.sh` signs ad-hoc unless `CODESIGN_IDENTITY` is set; gpui's `scripts/package-macos.sh` finds the Developer ID / Apple Development identity itself. The swap package was built without it.
- Downstream is fine: on Dev 84, setting `appshots.quick` to a new count opens the capture card; with no grants Dev 84 reads `input/capture/text: required`, `shortcut_ready: false` (the same state the installed app is in, by the cause above; the installed app has no inspect socket, so its state was not read directly).

### Fix (commit a75e196aa)
- `apps/zgx/scripts/package-zgx-cutover.sh`: with no `CODESIGN_IDENTITY`, finds the Developer ID Application, else Apple Development identity, as `scripts/package-macos.sh` does (mirrored, not shared: package-macos.sh is upstream's file). Checked: the snippet finds `Apple Development: reina.maccredy@outlook.com (G7APTPBM8W)`; a scratch binary signed with it as `sh.zeron.app` gets the designated requirement `identifier "sh.zeron.app" and anchor apple generic and certificate leaf[subject.CN] = "Apple Development: ... (G7APTPBM8W)" ...`, byte-identical to `/Applications/Zeron gpui 0.2.132.app`'s, so the gpui app's grants apply to it. The installed zgx app's requirement is `cdhash H"5097f6..."`.
- Second, smaller cause on the same path: every app window installs Appshots, and a window closing called `refresh_chords(None, None)`. Setup's window (onboarding) closes right after the main window opens, so after a setup the main window's tap was dropped until Settings > Appshots polled. Now `start_chords` returns an owner token and only the last starter's `stop_chords(token)` stops them.
- Not done (Lead's call): repackage + swap. Until then the installed app keeps the ad-hoc signature and the chords stay dead.

### Checks
- `cargo test --bin zeron-zgx -- appshots`: 17 passed (new `a_window_closing_after_another_started_the_chords_leaves_them`).
- Dev 84: `appshots.quick` bumped -> `tasks_capture_open = true`, the capture card shows (the Luau side of Quick capture works once the chord fires).
- Physical double-Cmd / double-Option on the repackaged app: Reina's (CGEvent input can't reach a Dev from here; posting to the pid delivered nothing).

## Item 9a: drag to split, drag into the composer

Tried on Dev 84 with the inspector's real pointer path (`drag`):
| Drag | Before | After |
|---|---|---|
| sidebar row onto a lone chat's right edge | splits (already ported) | same |
| sidebar row onto the composer | thread chip lands (already ported) | same |
| palette row | ported (palette_habits tests) | same |
| tab from the strip onto a chat's edge | nothing (the landing bands exist only while `split.dragging`, which only sidebar rows, palette rows and pane grips set) | splits: Dev 84 went from 2 panes to 3 (Tidy the tests at the right) |
| tab onto the composer | the composer's drop takes any payload with `session`, a tab's included | same |

Fix (commit deeb64e00): `session_tabs.luau` sets `split.dragging` while a tab is carried (cleared at its end), as gpui's split drop zones take `TabDragPayload`. Bands get ids `split-zone-<chat>-<side>`; zeron-v2's page has no splits, blessed only.
Test: `zgx test ui "a tab carried into the page"` 1/0 (tab dropped on a band lands beside the chat). It sets `split.dragging` itself because a test's drag runs no frame between press and release, so the flag set by the tab is proven by Dev 84 (before/after above), not by the test.
Not ported: a drop on New session's page (no chat to split beside; gpui's own draft split is a separate path).

## Item 10: the files tree's width by drag (commit 6a29e479f)

gpui has no tree resize (its files panel tree is fixed); this follows the sidebar's edge in zgx.
- `ds/files_pane.luau`: `width` may be a state the caller keeps (0 = the theme's `zeron.files.tree`, 288). A 6-point edge (`#files-tree-edge`, label "Resize file tree", `col_resize`) stands on the tree's divider below the band; the divider turns `$border.strong` under the pointer and while dragged (the sidebar's hairline); a drag follows the pointer at once (the slide's easing is skipped while resizing); limits 200 to 480, and never past the pane's width less the file's least (240); `motion.edge_bounce` at a limit; double-click back to the theme's. No edge while the tree is hidden or takes the whole pane.
- `screens/files/init.luau`: `ui.persist("files_tree_width", 0)` beside `files_tree`.
- Locale key `ds.files_pane.resize_tree` via `tools/i18n.py merge` (zh-Hans translated; the merge's reformat of an unrelated `spend` line undone).
- Not mirrored to zeron-v2: v2 has no copy of `ds/files_pane.luau` or `screens/files/`.

Checks:
- `zgx test ui "the file tree's width"` 1/0 (new `ui/tests/files_tree_resize.test.luau`: kept width drives the tree, edge centred on it, 9999 -> 480, 40 -> 200, double-click -> state 0 and theme width). The pointer drag itself is proven on Dev 84, not in the test: a test's `drag` presses at `x + min(w, 12)`, which for a 6-point edge is its far boundary, outside it (a 14-point edge passed the drag in a trial, but would cover the tree's scrollbar).
- Dev 84, real pointer path (`drag 1220,400 -> 1180,400`): tree 288 -> 248, `files_tree_width = 248`.
- `zgx test ui "tree"` 24/0; `zgx lint ui` 0 errors.
- Shots: `shots/lane-c/files-tree-edge-hover-light.png`, `files-tree-edge-hover-dark.png` (edge hovered, strong hairline; Dev's scratch folder is empty).

## Item 9b: the Ctrl+Tab switcher (commit 8ef3dd0b2), a parity change, cause of Reina's report not proven

zgx already had gpui's switcher (`screens/shell/switcher.luau`, from 63efb40da, in the installed app). Reina's words via the Lead: "giữ là preview, nhấn là cycle như win/macOS alt-tab". gpui source: `crates/ui/src/shell/switcher.rs` `switcher_step` / `switcher_commit` / `render_switcher`, `shell/tabs.rs` `cycle_navigation`, `shell.rs` `on_modifiers_changed`.

| Point | gpui | zgx before | zgx after |
|---|---|---|---|
| What Ctrl+Tab runs | `NextSession` -> `cycle_navigation` -> `switcher_step` (panel tabs instead while the right pane has focus) | `step`: panel tabs if the panel has the keyboard, else `switcher.step`, which returned false when `ui.modifiers` read nothing held, and the shell then walked to the next chat in the **sidebar's order** | `switcher.step` always runs the switcher; the sidebar walk stays only as the fallback if the switcher module can't load |
| Tap (press, let go) | cards open at the press, the Control release commits: lands on the MRU previous chat, no panel lingering | lands on MRU previous if Control read as held at the step; if not, sidebar-order next (not MRU) | MRU previous either way: cards opened with nothing held commit at once (the effect now watches the cards too), never painted |
| Hold delay | none: cards at the first press | none | none |
| Order | `session_mru` this launch, then candidates (sidebar rows in the recency window, then non-idle strip tabs), capped by the limit with strip tabs kept; drafts included | `tabs.recent`, then sidebar rows in the window, then live tabs; cap keeps live tabs; New chat's draft card | same |
| First highlight | the one before (index 2) | same | same |
| Further Tab / Shift+Tab | moves, wraps | same | same |
| Release / Esc / click / window loses focus | commit / close / commit / (n/a) | commit / close / commit / close | same |
| Card | picture of the chat column (taken as you leave it), else last message or "No messages yet"; brand mark + title; "folder @ device" + Working/Asking/Failed/Done | picture (`switcher_pictures`, taken as you leave a chat), else last message; mark, title, folder @ device, state word | same (the text fallback shows the message's raw lines where gpui single-lines it: left as is) |
| Go > Next session (menu, nothing held) | cards open and stay until a modifier changes | sidebar-order step, no cards | MRU previous at once, no cards |
| Settings (window, limit, cycle tabs) | Settings > Shortcuts | carried (`switcherWindow`, `switcherLimit`, `switcherCyclesTabs`) | same |

Status: when the window reads Control correctly, 8ef3dd0b2 changes nothing for a physical tap or hold (both already matched gpui). It only changes what happens when nothing reads as held. So this is a gpui-parity change; why Reina saw it "missing" is still not proven (the a/b/c question stays open with the Lead). Candidates: if the window read Control late (with native views, modifiers come through a FlagsChanged monitor posted to the next turn, `native_host/macos.rs` `modifiers_changed`), a Ctrl+Tab became the sidebar-order step with no cards, which is neither gpui's tap nor its hold. Also: her carried settings are window 1 h, limit 4, so with fewer than two chats touched in the last hour (and no live tabs) Ctrl+Tab has nothing to switch to, exactly as gpui with the same settings.

Checks:
- `zgx test ui` for each of the 16 `session_switcher.test.luau` tests: 16/0. Changed test: "the Go menu, with nothing held, goes at once to the chat used before, and shows no cards" (open a3, a1, a2; MRU before is a1, the sidebar walk gives a3): failed before the change (line 118), passes after.
- `session_tabs.test.luau` "each tab opened is in view" walked with Ctrl+Tab and nothing held (the sidebar walk); now holds Control and steps the cards to each chat: 1/0. `sidebar_groups` "⌘1–9 and Ctrl-Tab go by the sessions that show" passes unchanged (MRU and the sidebar agree there).
- A harness `app:key("ctrl+tab")` doesn't reach a menu-key command (the menu bar takes command keys in the app), so a key-level tap test isn't possible; the tap is the command with nothing held.
- Dev 84: held (inspect `hold ctrl` + command): cards up, `shots/lane-c/switcher-held-{dark,light}.png`; release -> landed on the highlighted chat; command with nothing held -> went to the MRU previous chat, cards null. (The Dev window is never the active one when driven from here, so `zgx.window.active` was set true for the shots: an inactive window closes the cards by design.)
- Physical Ctrl tap / hold on the real app: Reina's.

### Item 10 follow-up (commit fcc4886a1)
Found in review: a kept width was bounded by the room only while dragging, so a tree dragged wide in a wide panel, then the panel narrowed with a file open, covered the file and put its edge past the clip. Now a dragged (non-zero) width gives way to the file's least at render (`beside_w`); the theme's width keeps its old behaviour (and the `whole()` threshold). Test extended: kept 480, file open, pane 600 -> tree 360, edge at 360; back to 900 -> 480. Falsified: with the bound removed the test fails `expected 480 to be 360`. Re-run: all 35 `files_in_place` + 34 `panel_in_place` + the resize test by name, 70/0 (the first run caught the theme case, fixed before commit).

Also re-run by name after 9a (tab drags set `split.dragging`, read by page.luau, ds/sidebar.luau peek, palette.luau): every test in `session_tabs`, `palette_habits`, `pane_floor`, `split_jump`: no FAIL.

## Open items and notes for the Lead

- Item 8 needs a repackage + swap (not done, as told). Hardened runtime: the identity branch signs with `--options runtime` (as gpui's package does), which the installed zgx app has never run under. Entitlements are `dist/macos/Zeron.entitlements` (audio-input, apple-events, user-selected and downloads files); zgx's Luau is `mlua` `luau` without the JIT feature, there are no bundled frameworks/dylibs, WebKit is the system's. A hardened launch was NOT exercised: I re-signed a scratch clone of the installed bundle as the script does (`codesign --verify --strict` passes, flags `runtime`, team 37KC5R4999), but its packaged binary ignores the Dev env (it read engine port 27654 and the production edge) and exited at once; it started no engine (Reina's engine pid 5876 from 01:40 untouched, its log empty) and I stopped there. Smoke the hardened package before any swap.
- Physical checks for Reina: double-⌘ Appshot and double-⌥ Quick capture on the repackaged app; Ctrl+Tab tap vs hold on the real keyboard (driver keys go to zgx's dispatcher, not the menu bar that runs command keys in the app).
- `screens/shell/init.luau` `step`'s sidebar walk (`stepping`, `sidebar.walk_key()`) now runs only if the switcher module fails to load; left as that fallback, not removed (init.luau has a zeron-v2 copy). Remove it if the Lead prefers.
- Switcher card text fallback shows the last message's raw lines (`## ...`, `**...**`); gpui single-lines it. Not changed.
- Drop on New session's page (no chat to split beside) is not ported.
- Dev 84 quit (zgx pid 21560, its engine by pid); folder `target/zgx-dev84` in the worktree kept for the Lead.

## Branch

`lane-c` (worktree `.maestro/worktree/lane-c`), on main 279cc5610:
- a75e196aa item 8: cutover package signed with the identity; chords' owner token
- deeb64e00 item 9a: tab dragged into the page splits it
- 6a29e479f item 10: files tree width by drag, remembered
- 8ef3dd0b2 item 9b: Ctrl+Tab always the MRU switcher (gpui parity)
- fcc4886a1 item 10 follow-up: dragged width gives way when the pane narrows
