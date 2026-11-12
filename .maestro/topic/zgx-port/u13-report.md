# U13 report: New project picker

Base: HEAD `6c3f96d16` at the end (`c0013b147` when the UI baseline was taken). Working tree only, nothing committed. No zgx fork change was needed.

Status: every row of `### New project picker` has a result. 46 HAVE, 1 PARTIAL (no optimistic row). Checklist cells updated, and rows 42 and 61 that point to the section.

## What Reina should try by hand

These cannot be driven:
- A real Finder drag over the card. The events are proven in a Rust test; the drag itself is not.
- Double click feel on a trackpad. The driver's double click is proven; the click-count window is zgx's.

## What the running Dev found that a green suite hid

Same class as U12's defect. All three passed tests until a row was looked at on Dev 62.

1. **Every real failure read "Something went wrong".** `says()` handled strings and tables, but a host failure reaches Luau as `UiError` userdata. The fixture rejected with plain text, so tests saw the engine's words and the Dev did not. It was already this way at HEAD. Fixed in `says()`, and the fixture's New project stubs now fail as a host does (`failure()`, userdata), so the old `says` fails 3 tests.
2. **After Esc on the crumb "..." menu, the picker went deaf.** Focus stayed off the search, so arrows, ⌘L and typing did nothing. Fixed; the test presses ← after the Esc.
3. **The caret did not reach the composer after adding.** The row was UNSURE. Dev 62 read the Message box unfocused; it now reads `focused: yes` for a new project and a known one. This one is proven on the Dev only: in `shell_fixture` `keyboard_back` takes the key first, so `chat_focus` stays 0 and I removed the assertion rather than keep a test that cannot see it.

Also found by looking: the footer's `⌘↩` drew as a blue emoji square (now `⌘Enter`, as gpui), and the Create row dropped the new row at once because focus returned to the search before the row existed.

## Per feature

Layers: **Dev** is Dev 62 driven and read, **Luau** is `new_project*.test.luau`, **Rust** is a host test.

| Feature | What changed | Proof | Layer |
|---|---|---|---|
| 720 two-pane card | `Page.width`, `Page.rail` in the palette, opt-in | `dialog 396,88 720x493`, before Reina's look; the top is now 235 | Dev |
| Rail | Pinned, Recent, Locations, current selected, tooltip path | shots, rail buttons go to their folder | Dev, Luau |
| Row hover buttons | New folder inside, Pin/Unpin, Add, Open | `u13-zgx-hover-*` | Dev, Luau |
| Added tag | `Item.tag` from the projects list | `u13-zgx-added-*` | Dev, Luau |
| New folder | Inline row, animated, error under it, git init, ⌘⇧N, button | disk, below | Dev, Luau |
| Create folder X in Y | `page.tail`, starts the row with the name | `u13-zgx-create-*` | Dev, Luau |
| Older host | "Update Zeron..." on `unknown method` | wire text, below | Luau, wire |
| Show hidden | ⌘⇧. and button, `includeHidden` | Dev by key: `.cache`, `.claude` listed, then gone | Dev, Luau |
| Finder drop | `Page.file_hover`, `file_drop`, overlay | `apps/zgx/tests/project_drop.rs`, 3 tests with the platform's events; overlay drawn on Dev by setting its state | Rust, Dev for the look |
| Single device | Straight to Home, Back reaches devices | Dev, Luau | Dev, Luau |
| Open and close motion | Fade and 2 pt rise, 180 ms | frames below | Dev |
| Index status | `Indexing…` beside In Home | Luau only, Dev's index answered too fast to see it | Luau |
| Click and double click | Click chooses, double click goes in, hover only tints | `focusable = false` on these rows: a focus change ended the click count. Search stays focused after a row click (`focused: yes`) | Dev, Luau |
| Trail | Crumbs, fold into "...", pen, ⌘L, empty end | `u13-zgx-fold`, `u13-zgx-fold-menu` | Dev, Luau |
| Path field | Ghost, Tab, red border, reason under it | `No folder at ~/nope`; Tab finished `not` to `notes/` | Dev, Luau |
| Retry | On a load error | `chmod 000` folder on Dev: note and Retry, asks again | Dev, Luau |
| Footer | Hints per step, Cancel, primary with its label | shots; `Cloning X…` test | Dev, Luau |
| Keep | ⌘⇧N, page of ⌘K with Back, clone, search under Home, warm and release, sidebar entry | old tests kept, those asserting old behaviour updated | Luau |
| Strings | 51 new keys in both locales; 5 keys I orphaned removed | `tools/i18n.py check`: no `add_project` problem; `u13-zgx-zh-hans*` | Dev |

Verdicts that were wrong: "Error friendly words" said HAVE, but no friendly word could reach a person on a real host (defect 1 above); it is HAVE now. "Return to composer" was UNSURE and was missing the caret. "A single device skips" and the rest moved as the table says.

Behaviour changed against U12's tests, to match gpui: Esc closes from any step (it used to clear, then go back). ← goes back, Enter opens, Tab only completes a name.

### SPEC check, on disk

Inside `target/zgx-dev62/home/notes`, driven through the picker:

| Action | On disk | Shown |
|---|---|---|
| `made-no-git`, toggle off | directory, empty | opens it |
| `made-with-git`, toggle on | directory with `.git` | opens it |
| `made-no-git` again | unchanged | “made-no-git” already exists here. |
| `bad/name` | nothing made | Folder name can't contain / or \. |

Older host: `rpc_probe CreateFolderz` on Dev 62's engine answers `unknown method: CreateFolderz`, the text the row matches. Through the relay to a remote device was not driven.

## Side by side

`u13-{gpui,zgx}-<state>-{dark,light}-{none,art}.png`, states: `folders locations devices hover pins newfolder newfolder-error hidden added create`, zgx also `drop`. gpui's drop overlay cannot be shot without a real drag; its numbers come from `spaces.rs:11921-11934` (surface .88, 2 px dashed accent, 15 pt title, 12 pt hint). ⌘K itself: `u13-{gpui,zgx}-cmdk-{dark,light}`.

Artifacts of the setup, not differences: Dev 62's Home is `target/zgx-dev62/home`, so its crumbs read Macintosh HD where gpui's read Home and its paths are absolute where gpui's use `~`. Its `proj` is a project already, so "This folder" says Added and the button Open.

### Sampled, gpui / zgx

| Point | Dark, no art | Light, no art | Dark, art | Light, art |
|---|---|---|---|---|
| Search band | 8,8,8 / 8,8,9 | 229,229,229 / 229,229,230 | 11,10,13 / 10,10,12 | 222,221,224 / 217,217,221 |
| Rail | 8,8,8 / 8,8,9 | 229 / 228,228,229 | 9,9,10 / 10,9,11 | 228,227,229 / 226,226,228 |
| List | 8,8,8 / 8,8,9 | 229 / 228,228,229 | 9,9,10 / 8,8,9 | 228 / 227,227,228 |
| Footer | 8,8,8 / 8,8,9 | 229 / 228,228,229 | 8,8,8 / 8,8,9 | 229 / 228,228,229 |
| Chosen row | 33 / 34,34,35 | 217 / 209,209,210 | 35,35,36 / 36,35,39 | 212,212,214 / 201,200,205 |
| Hover row | 23 / 20,20,21 | 222 / 220,220,221 | 23,23,25 / 20,20,23 | 216,216,218 / 211,211,214 |

The card was 24,24,27 dark and 245 light before, 16 levels off gpui: the "milky" case from U10. Fixed for this picker with a new token, `zeron.palette.browse` (`ds/tokens.luau`, v2 copy, `zeron-dark.json`, `zeron-light.json`).

| Color | gpui / zgx dark | gpui / zgx light |
|---|---|---|
| Focused new folder border | 90,82,151 / 146,119,176 | 139,128,220 / 122,85,196 |
| Error text and border | 231,121,117 / 248,113,113 | 202,58,49 / 217,45,32 |

### Differences, by name

Left alone, each for Reina to rule on:
1. Closed after Reina's look: the card's top is gpui's `palette_top`, on ⌘K too. See "After Reina's look".
2. **⌘K's own card stays 25,25,27 dark and 247 light against gpui's 8 and 229.** The fix above is the picker's only, so going from ⌘K into its New project page changes tone at the page change. Measured on Dev after finding 5's fix: root 25,25,27, its New project page 8,8,9, Back to root 25,25,27. Point `zeron.palette.tint` at the same values to fix ⌘K too.
3. Card 640 on Devices and Locations against gpui's 560 (⌘K's width kept). 720 on Folders on both.
4. Search row 52 tall against gpui's lower one, with ⌘K's top line.
5. Shortcut caps: three caps against gpui's one `⇧⌘N`. zgx's `Kbd`.
6. Accent and danger colors in the table above. Theme tokens, app-wide, not this unit's.
7. Chosen row in light 8 levels darker (209 against 217). `zeron.menu.selected`, shared with menus.
8. Error and empty notes use the palette's ASCII wash and a mono capital title; gpui's is plain. `u13-zgx-retry`.
9. Close is the modal's exit, about 18 frames against gpui's 100 ms.
10. Light with art: the search band is 5 levels darker, since the card sits higher, over more of the art.
11. Search uses the palette's fuzzy matcher, gpui's a prefix filter. The highlight slides between rows, gpui's jumps.
12. No optimistic sidebar row while a project is being added. The row waits for the engine; the inline error is there. Landing it needs `ds/sidebar` state, which is excluded.
13. Windows extended paths in the path field not ported.

Several window sizes, at zoom 110, 133, 175 and 200 % (`u13-zgx-zoom-*`): the card holds, list clamps from 360 to 302 and 235, rail scrolls. No bright line in the card. `app set size` does not exist on zgx, so zoom stands in for sizes.

## Frames

Dev 62, folder `big` (5000 entries; the engine lists 500, see below). `zeron app frames`. Base is HEAD's UI on the same Dev.

| Stage | Base | After |
|---|---|---|
| Closed, 10 s | 0 frames | 0 frames, before and after use |
| Load the folder | 20 frames, p50 9.92, max 20.71, script p95 2.91 | 4 frames, p50 10.26, max 17.48, script p95 3.67 |
| Open, caret parked, 10 s | 20 frames, p50 4.90, script about 0 | 20 frames, p50 7.43, script max 0.07 |
| Scroll, 24 wheel events | 28 frames, p50 6.41, p95 11.87, max 13.27, script p95 0.78 | 156 frames, p50 10.06, p95 15.74, max 22.01, script p95 1.54 |
| Typing 11 keys | 40 frames, p50 9.73, p95 14.19, max 56.44, script sum 32.7 | 13 frames, p50 10.74, max 43.21, script sum 27.9 |
| Clearing 11 keys | not valid (driver bug in the base run) | 42 frames, p50 9.88, max 15.75 |

With the picker open and the caret parked it reads 20 frames in 10 s, the caret's 2 per second, no script.

Scroll is worse than base and I would not call it free. More frames come from the row tint fading under a resting pointer as rows pass (frames with 0 script runs). Of 156 frames, 2 pass 16.7 ms and none pass 33 ms; script and layout stay under 5 ms and the rest is `present`. Typing's one long frame (paint) is shorter than base's.

| Animation | Frames | p50 | Max |
|---|---|---|---|
| Open | count not read to the end | later frames 5 to 17 | first frame 22.83; one early read of 87.93 right after a hot reload |
| New folder in | 18 | 9.9 | 16.13 |
| New folder out | 19 | 9.44 | 15.47 |
| Row hover | 18 | 11.22 | 17.24 |
| Close | 18 | 1.51 | 10.54 |
| 10 s after close | 0 | | |

No work while closed: the first Luau test asserts no `folders:`, `search_home:` or `drives:` call after mount, and another that the index is released on close.

**Thousands of entries:** the engine caps a listing at 500 (`FOLDER_LIST_MAX_ENTRIES`, `crates/engine/src/repos.rs:38`), for gpui too, and `crates/**` is excluded. So 5000 entries show as 500 rows, and what I measured is 500 rows.

## Falsifiers

Each broken on a scratch copy of the UI, seen to fail, then restored. Rust's carried-key mutation was on the tree and restored with a passing rerun.

| Broken | Check | Result |
|---|---|---|
| Host failure read as text | new folder that can't be made | failed :566 |
| Row takes focus on a press | a click chooses | failed :436 |
| A click goes in | a click chooses | failed :428 |
| Search not given keys after the fold menu | a deep folder | failed :649 |
| Focus back to search over a new row | a name no folder has | failed :586 |
| git init dropped | New folder names one | failed :550 |
| Older host word gone | new folder that can't be made | failed :570 |
| Hidden not toggled | ⌘⇧. shows hidden | failed :596 |
| Pin not kept | the rail lists Pinned | failed :471 |
| Added never said | says Added | failed :524 |
| Row buttons always showing | a row's buttons show | failed :496 |
| Index word gone | Home's matches say | passed at first: the test did not look. Extended, then failed :614 |
| One device not skipped | one device alone | failed :619 |
| Cloning word gone | the footer's button says | failed :426 |
| Retry gone | a folder that can't be read | failed :641 |
| Drop on any step | `another_devices...` | failed |
| Drop adds nothing | `a_folder_over...` | failed |
| Pins read from a snake_case key | `new_projects_pinned_folders_come_across` | failed |

Not falsified with a test: the caret in the composer (Dev only, above), layout and color (shots).

## Suites, on the final tree

Rerun after the review fixes, no edits to tracked files after them: `git diff | shasum` read `94dfaccf1f61f941` before the UI suite and after the host suite.

| Suite | Result | Against the known red list |
|---|---|---|
| `zgx test ui`, alone | 972 passed, 2 failed | `a settings link (About's rows)`, `About says which Zeron this is`: both known |
| `cargo test --no-fail-fast --tests` | 569 passed, 5 failed, 20 ignored | all 5 known |
| `ZERON_V2_BLESS=1 ... zeron_v2_is_in_step` | passed | |

A flake seen once: `chat::tests::a_reload_moves_nothing` failed in one full run before the review on a streaming row's clock (`2s` to `4s`), passed 3 of 3 alone and in the later full runs. It is not on the known list and nothing here touches it.

zgx commits: none.

## Settings table

| gpui `ui-settings.json` | zgx store key |
|---|---|
| `projectFolderPins` (`project_folder_pins`, camelCase by `UiSettings`'s serde) | `screens/shell/add_project.luau::shell_add_project_pins` |

Proof is in two halves, since `carry` runs only with the `beta` feature and a Dev is not built with it. A Rust test proves the carry writes the file. On Dev 62 I wrote that file by hand and restarted: the rail listed Pinned code and zephyr, and zephyr opened (`u13-zgx-carried-pins`). The whole path in a Beta build was not run.

## Upstream

Open PR #1234 "zgx palette: dark or light in one step, the palette staying open" touches `ds/command_palette.luau` and both locale files: overlap, a merge will need care. #1119, #1080 and #964 touch only `crates/ui/src/shell/command_palette.rs`. None touch `add_project.luau`.

## Outside the owned list, and why

- `screens/shell/init.luau` and its v2 copy: the menu command hears ⌘⇧N first, so `shell.new_project` asks the picker to name a folder before it toggles.
- `ds/tokens.luau`, its v2 copy and the two theme files: the card's tone. No other way to keep ⌘K unchanged.
- `src/plugins/preview.rs`: `projects.create_folder` blocked in preview, as its siblings.
- `ui/shell_fixture.luau`, `ds/icon.luau`, `ds/icon_svgs.luau`, 6 new svgs copied from `crates/ui/assets/icons`.
- `tests/project_drop.rs`: new, because the Lua kit cannot send file events.
- `ui/templates/zeron-v2/.base.json`: written by `ZERON_V2_BLESS=1`, not by hand.

Excluded paths untouched: `frame`, `art`, `page`, `folder_tab`, `rail`, `ds/sidebar`, `crates/**`, `.maestro/bundle/**`.

## Not run

- Real Finder drag, trackpad double click (Reina's hand).
- A remote device: New folder, older host and hidden through the relay.
- A real clone on Dev: only `https`, `ssh`, `git` addresses are offered and I did not reach out to a network. Luau test covers the flow.
- Carry in a Beta build.
- Base for clearing and the second closed idle: that base run had a driver bug.
- Dev 60 and 61 not driven. They hot-reload this UI on an older host, with no `projects.create_folder` until restarted: New folder there should show a host error until then, and Show hidden does nothing since that host ignores `hidden` (read from the code, not driven).
- Reduce Transparency: the card returns `zeron.palette.solid` (28 dark) before it reads `browse`, so the card match holds only with glass on. Not sampled.

## Assumptions not verified

- Reina wants the picker's card to match gpui even though ⌘K does not yet. If not, it is one token.
- Esc closing from every step, including ⌘K's page, is right. It is what gpui does; U12's test asserted the opposite and I changed it.

## Folders left behind

The dcg guard blocks moving folders to the Trash, so these stay for Reina:
- `target/zgx-dev62`, with fixtures `home`, `proj`, folders made by the proofs under `home/notes`, `home/locked`, and `data/ui-settings.json`, which the pins proof wrote and the guard would not let me delete. A Dev is not a beta build, so it reads nothing there.
- `target/macos-dev72`, with `proj`, `data`, `data.u12`, `data.incident`, `data.seeded`.

Both Devs are quit, and only their own engines stopped.

## Incidental, not fixed

1. **The same failure-reading defect elsewhere.** `screens/shell/project_editor.luau:640,654`, `themes/state.luau:142`, `templates/page.luau:133`, `plugins/page.luau:120`, `plugins/settings.luau:398`, `chat/lane_tab.luau:441` and its v2 copy read `type(err) == "table"`, so on a real host they should show a generic line or none. Read from the code; only `project_editor` was seen in a test, when my first fixture change turned `edit project: an upload that fails says why` red. Off this unit's paths, so the fixture's failure stays on New project's stubs. Other callers fall back to `tostring(err)` and are fine.
2. **A bright line across the page at zoom 110 %**, at the art's foot, picker closed: `u13-incidental-art-line-zoom110.png`. `art` and `frame` are excluded. It is the fractional-height line from BRIEF-COMMON.
3. `layout: screens/shell/boundary.luau:155: zero width (0 x 907)` in `zeron app errors`, always present.
4. `ds/command_palette.luau` logs an overflow of 0.9 pt (491 in 493) while the card opens; it is gone when settled.
5. The crumb menu's button says "Show hidden folders", copied from gpui's tooltip. It is gpui's wrong word and I kept it for parity.

## After review

Review: `u13-review.md`. Each finding was read against the code first; none measured wrong. Falsifiers were run on a scratch copy of the UI, each seen to fail, then restored.

| # | Result | Layer and falsifier |
|---|---|---|
| 1 | Fixed. A folder's answer moves `at`, and names a row, only if `on_page(page)`. | Luau, out of order with `fixture.release_last`, in both the listing and the failing case: restored bug fails (`"/slow"` and `false` for `"/work"`). Left to Locations and close-and-reopen: fails `"folders"` for `"locations"`. |
| 2 | Fixed. `leave_path()` voids the attempt, on Esc, search focus, typing, a new page and close. | Luau: Esc and Esc-then-close with ⌘↵ pending. Bug restored: fails. |
| 3 | Fixed. `dismiss_name` voids the row's ticket; the folder may still be made. | Luau: create-and-add then Esc, Esc then a second row, a failure after Esc, and closed. Bug restored: fails. |
| 4 | Fixed. An inline row counts as shown. | Luau, empty location root. Bug restored: fails. Not on Dev: no empty drive here. |
| 5 | Fixed, my claim was wrong. Dev before: ⌘K's New project page read 25,25,27 (`tint`), not the picker's tone. After: 8,8,9, and Back 25,25,27. Report corrected. | Dev, `u13-tone-{before,after}-*`. Before and after are the falsifier. |
| 6 | Fixed. Every page shown drops the row and the field and gives the search its keys, as gpui's `load_space_folders`. The keys were a second defect the fix would have left: ← did nothing afterwards. | Luau: double click with a row and with a path field. Both bugs restored: fail. |
| 7 | Fixed. | Luau, `#project-add` disabled on a failed folder. Bug restored: fails. |
| 8 | Part fixed. Traced gpui (`shell.rs:20466`): offer a new folder, else close if open, else open. So closing while loading or adding **is** gpui's: the review's guess is wrong there and that stays. Hosted in ⌘K it did differ, running `M.open()`; now it closes. On ⌘K's root ⌘⇧N still opens the picker, as gpui. | Luau. Hosted check restored: fails. |
| 9 | Left. `SpacesSync` corrects it: `reconcile` kicks a recheck when a row is first observed (`crates/engine/src/spaces.rs:144`). Dev 62: `gitseed`, a `git init` folder added by typed path, created 10:10:46.900, engine log `space git presence updated git=true` at 10:10:47.733. gpui seeds the same way (`spaces.rs:3141`). Caveat: Dev's folders sit inside this repo, so that row reads true through the parent; the log line is the proof the correction ran, not of `.git` alone. | Dev, code |
| 10 | Fixed. A UNC root is `\\server\share\`, and crumbs follow it. | Luau. Bug restored: fails (`\\s\erver...`). Not on a real share. |

The mechanism is one thing in `add_project.luau`: `ticket(what, page)` gives an answer a check that fails once its asker has gone, and closing clears them all. `on_page(page)` is the page half. Also put behind it, beyond the review's list, since they had the same shape: `M.add` and clone after closing (gpui drops `submit_task`; a test covers `M.add`, clone by reading only), a dropped folder after closing, the typed-path row's Add, and Home search retries, which now stop on a left page. `drives_of` and `homes` may still be written late: they are caches about the device, not the picker's place.

The fixture gained `fixture.hold`, `fixture.release`, `fixture.release_last` and `fixture.empty_drive`, so the races are shown in Luau and no slow listing was needed on Dev.

Dev 62 smoke after the change: folder made on disk and opened, existing-name error, typed path, path error, Esc leaves the field, ⌘⇧N names, 0 frames in 10 s closed. New in `target/zgx-dev62/home`: `notes/gitseed`, `notes/after-review`, `carried`. Both Devs are quit.

Suites: `zgx test ui` 972 passed, 2 failed; `cargo test --no-fail-fast --tests` 569 passed, 5 failed, 20 ignored. All failures are on the known red list.

## After Reina's look

Three faults from Reina's shot `lead-made.png`, on top of `7b995695f`, working tree only.

**1. Card position.** `palette_top`'s numbers in `ds/command_palette.luau` `card_top(h)`: tallest = clamp(h - 180, 100, 360) + 120, top = max((h - tallest) / 2, 60), rounded to a whole point. New project, ⌘K's root, typed results and ⌘K's pages all use it.

- **Placement does not follow the window.** `compose_modal.rs` fixes a modal's placement when it is lowered, so an inset cannot be reactive. A zgx change was not needed: the placement is plain `y = "start"` and a bare `#palette-above` spacer stands over the card, `h` reactive on the window, `shrink = 0`. It follows zoom while open: open at reset 234, zoom 175% 59, reset 234. That run predates rounding and `shrink = 0` and was not repeated on the final tree; opening at each zoom was. The panel now starts at the window's top, so a press above the card lands on the spacer, which closes as the scrim did.
- **⌘K's height, what I chose.** ⌘K keeps `VIEW_MAX` 440, taller than gpui's 360, so its card runs 575 where gpui's tallest is 480. Its top stays on the shared line and the foot is guarded by `view_max`, which now counts from `card_top(h)`. A modal's panel may not exceed the window less 32 (`compose.rs:3915`), and the spacer counts, so `BOTTOM_CLEAR` went from 24 to 32. With 24 the panel limit squeezed the spacer and tops read 114, 59, 58 against 117, 60, 60, which also split ⌘K from the picker by 2 at 133%. Result: at 133% ⌘K's list shrinks to fit (card 565, clear 32); the top does not move.
- The top against gpui: the brief's 232 was my earlier estimate. gpui's own Dialog reads `@396,235` at this height, and zgx reads 235.

| Window (zoom) | New project | ⌘K root | ⌘K's New project page | gpui formula | Clear under the tallest |
|---|---|---|---|---|---|
| 1512x949 (reset) | 235 | 235 | 235 | 234.5 | 139 (⌘K) |
| 1375x863 (110) | 191 | 191 | 191 | 191.5 | 97 (⌘K) |
| 1137x714 (133) | 117 | 117 | 117 | 117 | 32 (⌘K) |
| 864x542 (175) | 60 | 60 | 60 | 60 | 32 |
| 756x474 (200) | 60 | 60 | 60 | 60 | 31 |

Left and right margins agree within 1 at every size. ⌘K typed down to a short result keeps the top and only the foot moves (235, h 249). "New chat in…" reads the same line. Shots: `u13-final-center-{dark,light}`, `u13-look-zgx-zoom-*`, `u13-look-zgx-zoomk-*`, `u13-final-newchatin*`.

**2. Footer.** gpui with a long name: the footer `flex_wrap`s (`palette_footer`), Cancel keeps its width on the first row, right, and Add drops to its own row, `max_w` 280, name truncated, `⌘Enter` whole, opacity .7. zgx now does the same.

- Cancel never shrinks. The label is plain `truncate` instead of `FadeText`, so it ends in an ellipsis and the keys stay whole.
- `lead-proof-1793960562`, the name in Reina's shot: one row, Cancel 54 and Add 212, both whole.
- The 58-character name: Cancel 54 on row one, Add 280 on row two, card 527 tall (one-row 493). gpui: 509 (one-row 479).
- A two-row foot would have pushed the rail over the foot at 200%, which the first attempt showed. `view_max` now takes the foot's measured height, so the list and rail give up the difference: 250 to 216 at 200%, 317 to 283 at 175%. The card stays inside the window. Back on ⌘K's root the list returns to its fresh height, 315 at 175%.
- Where it wraps differs slightly: zgx's three key caps (difference 5) are wider than gpui's one `⇧⌘N`, so by arithmetic a name somewhat shorter than gpui's limit wraps here first; that threshold was not measured. The name's cut point also differs by a few characters.

Shots: `u13-final-long-{dark,light}`, `u13-final-zoomlong-{175,200}`, gpui `u13-look-gpui-longer-{dark,light}`.

**3. Crumb fade.** The crumbs' own mask, a static `fade_x = {18, 18}`, nothing shared. It now fades by what is really scrolled off that side, as `session_tabs` does. At offset 0: "New project" whole (`u13-final-crumb0-dark`). Scrolled to the end, 16 points: left fades "w project", as gpui's does in the same folder, and no right fade.

**Tests.** Two, both seen failing against the restored bug in a scratch copy: the card's top at window heights 949, 714, 474 reads 235, 117, 60 (`expected 195 to be 235` with gpui's 360 swapped for 440); a press above the card closes it (`expected true to be false` with the spacer's `on_press` removed). No pixel layout pinned.

**Suites, on the final tree** (hash unchanged across both): `zgx test ui` 974 passed, 2 failed. `cargo test --no-fail-fast --tests`: 569 passed, 5 failed, 20 ignored. Failures all on the known red list.

**Not checked.** Dragging a real window to a new size: zgx has no driver for it, so window height was varied by zoom and by `app:resize` in the test. Reina's real store and a real project list, by rule. Dev 62's and 72's folders left: `target/zgx-dev62/home/{lead-proof-1793960562, a-folder-with-a-really-long-name-for-the-footer-1793960562}`, `target/macos-dev72/proj/` the same two.
