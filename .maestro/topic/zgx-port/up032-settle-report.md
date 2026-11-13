# up032 settle lane report

Repo /home/user/zeron-zgx-port, branch zgx-port-cloud-032, on HEAD 1c32b76b, working tree only (nothing staged or committed). Linux cloud container, 4 cores, 15 GB. Luau runner /opt/zgxcli/bin/zgx (merged zgx cd9e7b754, i18n and inspect features). Logs in /tmp/cloud/logs (s1-* before, s3-* and s4-* after).

## Suite numbers

| Suite | Mac baseline (suite-fix, before the merge) | Before this lane (s1) | After (UI s4, host s3) |
|---|---|---|---|
| UI (`zgx test ui`) | 1576 passed, 0 failed | 1850 passed, 99 failed | 1897 passed, 3 failed |
| Host (`--tests`) | 760 passed, 2 failed (bin) | 896 passed, 27 failed, 33 ignored | 910 passed, 12 failed, 33 ignored |

- The UI suite holds 1949 tests before and 1900 after: 49 deleted (listed below).
- Host before: the full `cargo test --no-fail-fast --tests -j3` killed the unit-test binary for memory twice (13.6 GB RSS, kernel OOM; also with `--test-threads=2`). The binary's memory grows across its 900 tests in one process; no single test is heavy (the three transcript_paint tests suspected peak at about 0.5 GB alone). The counts above run the unit tests in three chunks of about 300 (`--exact` lists, `--test-threads=2`, each process under 6.2 GB) and every `tests/*.rs` binary on its own. Worth knowing for the Mac too: one process for all 900 grows past 13 GB here.
- Host total is all binaries: unit tests 900 (one deleted, one renamed), integration 55.

### Final UI run (s4, /tmp/cloud/logs/s4-ui.log, 17 min)

1897 passed, 3 failed: chat_in_place "a steered prompt glides into its runway" (open), composer_deck_1b "Jump to latest beside a folded pill held short of the side chat's tab" (Linux key words), shell_keyboard Cmd+V (Linux runner, pre-existing). No time-budget flake this run.

## Reds, class and what was done

Classes: (a) a test of a feature upstream removed or a Lead ruling dropped: deleted; (b) a test expecting the other side's shape: adapted, or upstream's deleted when the feature is not ours; (c) a real regression: code fixed.

### UI

| Test(s) | Class | What |
|---|---|---|
| split_pills "focused pane's Jump to latest beside the window composer's pill" | c | lane_tab.luau set `aside` and `on_pill_width` twice in one Composer table (the later, ours by slot, won), and its transcript reported "Jump to latest" to a slot state the window composer never reads. Now upstream's keyed pairing only (Shared.pill_width_of/pill_teller by `lane.<slot>`, the focused pane reading the window's pill). Was red, passes. |
| split_pills "three panes: only the one scrolled up" | b | At 1800 wide the window composer (420) holds our side chat tab (gpui's), so the pair does not fit and our deck stands Jump to latest over the pill by design (composer_deck_1b covers that). Test window widened to 2400 so the side-by-side check stays meaningful. |
| chat_catalog_device "names is named, not a placeholder" | c | model_picker.luau set `say` twice (review item 3): upstream's `say = named` was dead. One `say` now: the host's name first, else ours (U18's "what stands in"). No conflict with U18 found. |
| chat_catalog_device "agent's default row, and sends no pick", "row its agent marks default" | c | shared.resolve_model now takes the row the catalog marks default, else the first (was the first); composer.luau sends the chip's model for a chat with no model only when it differs from that default (upstream: the default is never a pick; ours: a changed choice still goes). |
| shell_route_history "Back goes more than 100 places back" | c | route.luau (ours, `router.last_move`) stepped `at` to 0 past its 100 kept entries, then parsed nil. Back past the oldest kept puts that place first; Forward past the newest appends. |
| attached_chat_card, chat_actions "a chat mentioned goes as production's chat link" | c | outgoing.luau (our send) put an attached chat's link in the words; the host (src/chat.rs `split_chats`, upstream's) reads a "Chats attached:" block. Outgoing.parts now writes the block (Carried.with_chats, now exported) and the sent message's chat card. |
| side_chat_attach x3, attachment_mentions "files with odd names", "two files of one name" | c | Carried.settle (added to our send by the merge) demoted every attachment link not numbered by upstream's `mention`; our chips are numbered by `number`. It counts both now. |
| mention_launcher x5, menu_list_inset, attachment_mentions (2 deleted, below) | b | Our drop puts every file in the words as a chip (gpui's, RFA), a picture named by its number ("Image 3.png"), not held aside. Carried.mention and completions take our `number`, so the @ launcher's Attachments section lists our chips. Tests adapted: picture rows "Image 3.png", `@Image`, the draft compared after the chips, the second send checked alone, the photo chip hovered by its label, menu_list_inset types after End. Fixture: upstream's `attach_passage` command added to chat_fixture.luau (lost in the union). |
| mentions x2 (ours) | b | Upstream's launcher dismissal replaced ours (merge ruling): typed further at it stays away; a press away hides it with the draft's keys and it shows again as the draft takes them; a press on the draft leaves it. Assertions adapted; the second test renamed to "a press outside closes it and still acts; back in the draft it shows again". composer_mentions.luau's header said the old rule; corrected. |
| mention_sessions "the lit row follows" | b | A picked command is our padded chip: the helper strips no-break spaces. |
| composer_habits "no project chosen / and @" (ours) | b | The @ launcher says no files by its Files tab's 0, not "No files available". |
| project_icon "sidebar's project groups wear .project-icon" | c | Our monogram and glyph project tiles bypassed ds/tile's `.project-icon`; ds/sidebar.luau group_tile wraps an own tile in it, and the glyph branch passes the project. |
| project_icon "a chat's panel shows its project's icon" | b, deleted | Our Sidecar holds a session's place while it shows it, with no project tile. |
| shell_in_place "New chat, and cmd+n…", "New chat starts where…" (upstream's) | b | Our sidebar has no New chat button (A2 chrome): `shell.new_chat`. |
| queue_attachments "a message that doesn't go while a turn runs" (upstream's) | b + fixture | Said on our notice line, picture "Image 3.png". chat_fixture's `send_fails` now also refuses a send during a turn (our queued path returned first). |
| chat_pages "pages: … does nothing" (ours) | b | Upstream's composer takes the keys as a chat arrives: the test moves the keys to the transcript first. |
| palette_habits "Escape gives the keys back" (ours) | b | Same arrival focus: the row pressed again has the keys. |
| files_tree_resize (ours) | c | files_pane.luau `narrow()` measured the kept width (480), so a narrowed pane went to upstream's narrow layout instead of our dragged width giving way to its least (200). Narrow now counts the least a dragged width gives way to. |
| appearance_frame x2 (ours) | b | Window 2400 tall: with upstream's Accent colour row the page's middle, where `app:scroll` wheels, falls below an 800 window. |
| wallpaper "a new chat's picture…" (upstream's) | b | Our frame (A2 chrome) lets the new chat's art go under a session and shows it through several layers (frame.luau `Layer`). Kept: the art back at the first frames. Renamed "a new chat's picture is back at once after a session". |
| panel_home "the home stands a little over the panel's middle" (upstream's) | b | Whose: upstream's test of the panel's home (screens/panel/home.luau), not lane H's Home panel (screens/chat/home_panel.luau). Our side never changed the panel home's placement (ours at base: "near the top"); upstream moved it level with a new chat's composer (2bc19cd5), so its placement stands and our panel_shell test of the same rule passes. The fixture's home is taller (our parts), so the lift was cut to the room left at 900; the test runs at 1400. No placement code changed. |
| composer_deck_1b "a queued message that fails keeps its row" (ours) | c | The merge's steer glide (T.steer) hands the send over a frame later, so the hidden row left the queue empty for a moment and our deck closed its tray. The deck now keeps it open while the engine still holds rows (`queue_held`, from asks.engine_queue, through ds/composer, screens/chat/composer and lane_tab, v2 copies too). An earlier 400 ms timer version broke "Steer all, ✕, Edit and Steer"; replaced. |
| composer_deck_1b "the folded pill and the pill row stand over the notice line" | c | Same fix. |
| composer_deck "a held row waits" (upstream's) | b | Our deck's capsule is "Queue", not "Queued". |
| composer_deck "an alert alone has one glyph", "a quiet alert raises no pill", "the pill's capsules sit the same inset" | a/b, deleted | Upstream's alert glyphs, quiet alerts and pill paint, not ported to our deck (ruling 3, deck work; our pill's paint stands). Unused helpers removed. |
| chat_in_place "a steer keeps the runway a send made" | b | Our deck's "Open Queue". |
| chat_tasks "child chats … in the Subagents tray" x2 | a, deleted | Upstream's lanes.tasks in its deck: off (ruling 3; notes item 7). |
| cloud_machine: 41 of 48 | a, deleted | Each opens or asserts the deck's Alerts (Cloud machine alerts live on upstream's deck, ruling 3, open for Reina). Names in "Tests deleted". |
| cloud_machine: Settings → Cloud x5 | b | Window 1400 tall: our Settings list puts Cloud under the fold at 900. |
| cloud_machine "an engine that can't take a send back shows the outbox without Remove" | c | composer_dock.luau hid Remove with `hidden` (the node stayed in the tree); now `ui.show`, as upstream's leaves it out. |
| cloud_machine held-send helper | b | `open_queue` uses "Open Queue". |
| sidebar_shelves "a double click on the seam" (ours) | c + b | ds/sidebar.luau kept our `on_double_click` (256) beside upstream's `clicks == 2` reset (272, fit_policy), both firing: ours removed (as phase B did for the panel edge). Test expects 272, renamed "…back to its default". |
| shell_keyboard "Cmd+V goes to the composer" | runner/Linux | Red in the Linux baseline before the merge (cloud/base-ui.reds) and at 0b613e62; Mac baseline passes. Left. |
| composer_deck_1b "Jump to latest beside a folded pill held short of the side chat's tab" | runner/Linux | At 400 the side tab reads "Side chat Ctrl+;" (139 wide) under the merged platform-neutral key words; with the Mac's "⌘;" the pill fits (336 composer, 192 pill). Mac proof below. |
| chat_in_place "a steered prompt glides into its runway" | open | The steered prompt shows at the view's top from its first frame (y 54 throughout), no glide from the foot. Not the view leaving its end (scrolled to the end first: same). Possibly real; not found. Left red. |
| cloud_billing "without GitHub", sidebar_shelves "Working and Settled shelves" | flake | "script exceeded its time budget" at mount in the full run; pass alone. |

### Host

| Test | Class | What |
|---|---|---|
| sessions `deleted_with` (review item 4) | c | `deleted_with` counted children on computers recursively, which this engine's `deleteChat` keeps (crates/engine rpc.rs `delete_chat`: a Cloud chat's direct Cloud children only). Now counts only those, so the dialog never promises more; no strings changed. `a_delete_counts_what_goes_with_it` follows. |
| activity_cost_tests x2 (upstream's) | c | A streaming reply patched through `LiveRow` missed `with_host`, so an edit kept as its counts lost `diff_ref` (its diff unreachable from the row). built_entry hands the hosted entry to `live_row_patched`. |
| chat_drop x2 | b (harness) | The merged zgx `find` returns none when several nodes match; our chip's name is also in the field's words. Exact match. |
| sidebar_row_ink | b (harness) | Same: "Tidy the tests" is also a Recent row in a new chat's Home panel; scoped to `#shell-sidebar`. |
| reload "history behind and ahead" | b (harness) | The window's tree passes the 200 lines a tree shows before the title bar: the arrows are read from `#titlebar-nav`'s own tree (zgx_script::driver::tree_lines). |
| reload "project editor open", "main window moves and fetches nothing" | c | Our Home panel's widgets kept their fetch times in module locals: a script reload asked GetSystemStats, ListListeningServices and GetGitActivity again. home_widgets.luau keeps them (and the projects and ports they were for) in a named state. |
| about::update_tests "a release is offered" (ours) | b | v0.3.2's crates/update `offer` lets a beta leave for an older Stable only with Stable chosen on record in the data dir: machine-dependent, so the two beta assertions are dropped (that crate's own tests cover it). |
| fit_tests "double_clicking_a_seam", "a_dragged_panel_width_holds" (upstream's) | c + b | The sidebar seam fix above; upstream's panel share left out our rail (46): `share_of(… - RAIL, …)`, as our own fit tests size windows `w + RAIL`. |
| label_fade "the foot's words share one edge" (upstream's) | a, deleted | Upstream's "Star on GitHub" banner (`#star-banner`) is not in our sidebar foot. Unused helper removed. |
| shell_tests `a_tab_carried_near_an_end_of_its_strip_scrolls_it` | b | Upstream's TabStrip edge scroll is not taken (ruling 2). Its second half (a tab held off the strip takes no room) passes on ours: kept as `a_tab_carried_off_its_strip_takes_no_room`. |
| design_lint `nothing_hard_codes_a_style` | c | ui/demos/syntax.luau's textarea size read the token as a number: marked `ui.raw` with its why. |
| zeron_v2_is_in_step | done | Blessed last, passes un-blessed. |
| fit_tests `the_sidebar_toggled_splits_the_chat_and_the_panel_again_easing` (upstream's) | open | Folding at 1340: the chat overshoots by 1.7 pt (625.7, back to 624): our 260 ms sidebar curve (ours, locked) against upstream's panel easing. Mac proof. |
| drop_tests `the_columns_move_as_zerons_do` | open | The sidebar fold lags its 260 ms curve by 2.5 to 3.8 pt in frames 4 to 6. Mac proof. |
| route_motion_tests x2 (upstream's) | open | Opening the panel leaves a layout warning "column: zero width (0 x 14) with a child"; folding the sidebar moves its rows 54.8 to 59 over 7 frames (upstream's rule: they stand still and fade). Our A2 sidebar card; not traced. |
| html_pages `settled_pages_and_the_picks_pill_at_rest_run_no_script` (ours) | open | 60 script calls in 180 idle frames. Not the pills clock, live_pill, annotation_layer (disabled one at a time). Possibly real idle cost. Mac proof. |
| migration `a_setting_or_drafts_file_that_fails…` | root only | The container runs as root; 0o555 does not refuse the write. Left. |
| cli `the_engine_s_subcommands…`, full_screen_titlebar, leftovers x2, reload `…sidebar and settings where they were scrolled`, thought_streaming | pre-existing | All in the Linux baseline (cloud/base-host.reds) before the merge. Left. (leftovers lists composer_mentions/transcript/sidebar prints and activity_cost DEBUG markers, unchanged.) |
| fit_tests `a_window_resize_moves_everything_one_way`, panel_rest flake (Mac pre-existing) | gone | The first no longer exists in this tree; panel_rest_tests pass here. |

## Review items (Lead's message)

1. ui/screens/panel/init.luau: `let_go(tab, k)` takes the panel's key; close_now passes `k`, the leaving tab its `l.key`, so `Device.close(tab, k)` records the dismissal. device_tab's "one closed isn't opened again" passes (it passed before too, its close path reaching Device elsewhere). v2's panel/init.luau has no let_go (Device.close inside close_now with `k` in scope): nothing to do.
2. lane_tab double `aside`/`on_pill_width`: fixed at the root (above); v2's lane_tab has only ours (no split panes in v2, the window composer's `at_foot` stays "page"), consistent, unchanged.
3. model_picker double `say`: fixed (above).
4. Delete dialog: `deleted_with` counts only Cloud direct children (above); the dialog's line shows only for a count above 0, words unchanged in both locales.

## Code fixes (file, why)

- ui/screens/chat/lane_tab.luau: one pill pairing, upstream's keyed one (split focused pane overlap).
- ui/ds/model_picker.luau: one `say` (the host's model name showed nowhere).
- ui/screens/chat/shared.luau: resolve_model takes the agent's marked default.
- ui/screens/chat/composer.luau: no model pick sent when the chip shows the agent's default; `queue_held` to the deck.
- ui/screens/shell/route.luau: history past its 100 kept places.
- ui/screens/chat/outgoing.luau, ui/screens/chat/carried.luau: attached chats as their block and card; settle keeps our numbered chips; `Carried.number`; `with_chats` exported.
- ui/screens/chat/completions.luau: the @ launcher's attachments by our number too.
- ui/ds/sidebar.luau: `.project-icon` on own project tiles; the second seam double-click reset removed.
- ui/ds/files_pane.luau: narrow measured by the least a dragged tree gives way to.
- ui/ds/composer_deck.luau, ui/ds/composer.luau: `queue_held` keeps the queue tray open while rows are only hidden.
- ui/ds/composer_dock.luau: Remove left out, not hidden, for a row the engine can't take back.
- ui/ds/composer_mentions.luau: header comment to the launcher's real press rule.
- ui/screens/panel/init.luau: `let_go(tab, k)`.
- ui/screens/chat/home_widgets.luau: fetch times kept across a reload.
- ui/demos/syntax.luau: `ui.raw` on the textarea's numeric size.
- src/sessions.rs: `deleted_with` as this engine deletes.
- src/chat.rs: the patched live row built from the hosted entry.
- ui/chat_fixture.luau (fixture): `attach_passage`; `send_fails` refuses during a turn.
- lane_tab.luau, composer.luau also: `queue_held` passed to ds.Composer.

## Tests deleted, with reasons

- ui/tests/attachment_mentions.test.luau: "a picture with a screenshot's name, mentioned, goes as Image N…" and "one taken off before it goes is its plain label…": both assert attachments held outside the words and @-mentioned; our drop puts each in the words as its chip (gpui's). What they prove stands elsewhere: Image N naming and upload name (side_chat_attach "a picture's chip goes as [Image N]…", mention_launcher round trip), taken off goes as its name (mention_launcher "what's attached, picked…", side_chat_attach "a file's chip deleted from the words drops its file").
- ui/tests/project_icon.test.luau: "a chat's panel shows its project's icon": our Sidecar holds the session's place, no project tile.
- ui/tests/composer_deck.test.luau: "an alert alone has one glyph…", "a quiet alert raises no pill…", "the pill's capsules sit the same inset…": upstream's deck alert glyphs, quiet alerts and pill paint, not ported (ruling 3).
- ui/tests/chat_tasks.test.luau: both "child chats a Zeron chat started…": upstream's lanes.tasks in its deck, off (ruling 3).
- ui/tests/cloud_machine.test.luau, 41 tests, each needing the deck's Alerts (ruling 3; Cloud alerts open for Reina): nothing opens itself; each Cloud alert shows one glyph; with its notice beside it, each says its own tone; the alerts are the composer's own; asleep raises no pill of its own; a sleeping chat on Cloud says so; the notice's Wake wakes it; each of its states reads in the deck; a machine that's up says nothing; a chat with no session row keeps the old notice; failed shows the real reason; wake-blocked opens to what it needs; the sizes are a grid; short of room the columns go in order; the trailing slot holds why; picking a size that fits wakes the chat; a pick the edge refuses as too small; nothing big enough offers a new chat; the disk warning is put away until it worsens; the disk warning opens to the same sizes; a machine that won't go to sleep; files going soon is one quiet word; files going, put away; files gone explains itself; an old edge shows state; a slow wake is said on the deck; the restored note sits in the deck; while its machine updates; a send to a machine that can't wake is held; a held message whose send is refused; a refused held message's Edit; a held message can be let go; a send to a machine whose files are gone; a held message goes as soon as a size is picked; a message held ten days; a message queued long ago; a message sent long ago, not yet taken; a message the store refused; a send while it starts a new machine; a wake that fails still says why; with nothing sent, a machine waking. Helpers left unused removed (glyphs_in, grid_rows, sends_of, wake_refused, send_to). 68 Cloud machine tests remain and pass. The file's header says why.
- src/label_fade_tests.rs: `the_foot_s_words_share_one_edge`: upstream's Star on GitHub banner is not in our sidebar.
- src/shell_tests.rs: the edge-scroll half of `a_tab_carried_near_an_end_of_its_strip_scrolls_it` (upstream's TabStrip, ruling 2); its other half kept as `a_tab_carried_off_its_strip_takes_no_room`.
- src/about.rs: two beta assertions in `a_release_is_offered_as_the_checker_decides` (machine-dependent record, v0.3.2's update rule).

## v2

Reviewed ui/templates/zeron-v2/screens/chat/composer.luau, lane_tab.luau, ds/tokens.luau, ds/sidebar.luau, screens/panel/init.luau. Changed:
- ui/templates/zeron-v2/screens/chat/lane_tab.luau: the dictation bind's undefined `focused` dropped (v2's composer() takes none; v2 has no split panes); `queue_held` to ds.Composer.
- ui/templates/zeron-v2/screens/chat/composer.luau: no model pick for the agent's default; `queue_held`.
- ui/templates/zeron-v2/ds/sidebar.luau: the glyph project tile passes its project (`.project-icon`). (v2 has no monogram branch and no second seam reset.)
- ui/templates/zeron-v2/.base.json: blessed.
`ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` then without the variable: passes (after the last v2 change).

## Dev smoke (Linux, Xvfb :99, software rendering; layout only)

- App built with `cargo build --bin zeron-zgx -j3`; engine /opt/engmini/bin/zeron-engine. /opt/engmini/launch.sh runs the app under `env -i`, so it has no LD_LIBRARY_PATH for onnxruntime: launched from a scratch copy adding `LD_LIBRARY_PATH=/tmp/cloud/ort` to the app's env (the only change). Quit with /opt/engmini/quit.sh.
- Recipe as DRIVE.md, unchanged: `#rail-new-chat`, "Add a project", Enter (vm), path, Ctrl+Enter, `textbox "Message"`, "hello mock", Enter. The mock reply ("Every turn flows through the same path:") arrived in 258 ms. Model chip "Mock 1".
- Settings > Voice: the Voice switch, Voice conversation (Codex voice device, style), Dictation (switch, Microphone, Shortcut Ctrl+D) show.
- Home panel on a new chat: Needs you, Running, Recent ("hello mock"), widgets opened (Pull requests, Git activity, Running services, CI failures, This Mac "Unavailable on this system").
- Shots: /tmp/cloud/logs/smoke-1-launch.png, smoke-2-mock-reply.png, smoke-3-settings-voice.png, smoke-4-home-panel.png. app.log: no errors.
- Seen: the sidebar row says branch zeron/hello-mock while the Sidecar's Live state says zeron/clever-aspen for the same chat (Mac check below).

## Reds left, with reasons

UI: chat_in_place "a steered prompt glides into its runway" (open, possibly real); shell_keyboard Cmd+V (Linux runner, pre-existing); composer_deck_1b "Jump to latest beside a folded pill held short of the side chat's tab" (Linux key words width). Time-budget flakes pass alone.
Host: fit_tests sidebar-toggled easing, drop_tests columns curve, route_motion x2, html_pages rest (open, motion and idle cost); migration (root); cli, full_screen_titlebar, leftovers x2, reload sidebar/settings scroll, thought_streaming (Linux baseline).

## Mac proof items (for the Lead to number)

- Split of three panes at a window where the focused pane's composer is about 420 wide, a plan waiting and the side chat tab shown: scroll a pane up, focus it; Jump to latest stands over the "What's waiting" pill, never on it. And at a wider window, side by side.
- composer_deck_1b at a 400-wide window on the Mac (⌘; key words): the folded pill stops short of the side chat tab (`zgx test ui "Jump to latest beside a folded pill held short"`, expect pass).
- A steer from the queue while a turn runs, in a short conversation: the steered prompt glides from the foot to the top (chat_in_place's test is red here).
- Sidebar fold and return (⌘B or the toggle) with the panel open at 1340: the chat moves one way, no 1.7 pt step back; the fold follows the 260 ms curve (drop_tests, fit_tests reds).
- Panel opening: no layout warning in the log ("column: zero width"); sidebar rows stand still while folding (route_motion reds).
- An html page card with a picks pill at rest: idle frames run no script (html_pages red: 60 calls in 3 s here).
- Drop files with non-ASCII names (an NNBSP, an emoji) on the composer: the caret lands after the last chip, typing goes at the end (here it landed after the fourth of six; menu_list_inset types after End).
- Queue rows of a message carrying chips show the raw `[name](zeron-attachment:N)` links (our chips are links in the words; pre-existing shape): check how a queued message with a dropped file reads.
- The sidebar row's branch and the Sidecar's Live state branch for a new mock chat (zeron/hello-mock against zeron/clever-aspen on Linux).
- Delete a computer's chat with side chats: the dialog promises nothing about them, and they remain after (engine keeps them); delete a Cloud chat with a Cloud side chat: the dialog says it and it goes.
- Settings > Voice and the Home panel widgets in both themes (layout seen on Linux only).

## Files touched

apps/zgx: src/about.rs, src/chat.rs, src/fit_tests.rs, src/label_fade_tests.rs, src/sessions.rs, src/shell_tests.rs, tests/chat_drop.rs, tests/reload.rs, tests/sidebar_row_ink.rs, ui/chat_fixture.luau, ui/demos/syntax.luau, ui/ds/composer.luau, ui/ds/composer_deck.luau, ui/ds/composer_dock.luau, ui/ds/composer_mentions.luau, ui/ds/files_pane.luau, ui/ds/model_picker.luau, ui/ds/sidebar.luau, ui/screens/chat/carried.luau, ui/screens/chat/completions.luau, ui/screens/chat/composer.luau, ui/screens/chat/home_widgets.luau, ui/screens/chat/lane_tab.luau, ui/screens/chat/outgoing.luau, ui/screens/chat/shared.luau, ui/screens/panel/init.luau, ui/screens/shell/route.luau, the four v2 files above, and tests: appearance_frame, attachment_mentions, chat_in_place, chat_pages, chat_tasks, cloud_machine, composer_deck, composer_habits, mention_launcher, mention_sessions, mentions, menu_list_inset, palette_habits, panel_home, project_icon, queue_attachments, shell_in_place, sidebar_shelves, split_pills, wallpaper. No crates/ change. No new strings (locales untouched). `zgx lint ui`: 0 errors, 56 warnings (as before). apps/zgx not rustfmt'd.
