# Quick capture, chips, task card and List/Kanban (report)

Worktree `.maestro/worktree/quick-capture`, branch `quick-capture` off `main` 448d4c046. Root `target/debug` seeded (73 s); `apps/zgx/target/debug` cloned the same way (APFS `cp -c`, fingerprints first).

## What I found before building

- The brief's premise is half right. gpui's captures do have `/`, `$` and `@`: both the rail capture (`shell/quick_capture.rs`, `TaskCompletions::in_selected_space`) and the native bar (`quick_capture.rs`, `TaskCompletions::new`) run `composer/task_completions.rs`, which opens the slash menu in `SlashScope::Task` (proto `inserts_message_text`: skills, and agent commands that are not Zeron's own, terminal-only or session commands) on a detached default agent (`Pickers::new_for_tasks`), with no project falling back to the device (the engine's `catalog_root` then lists for the home folder). `@` lists tasks (and threads, files). The native bar also takes pasted and picked images (uploaded, shown as a count chip); only the rail capture sends `images: Vec::new()`.
- zgx already has every engine-side piece for images: `tasks.create` sends `images` (`src/tasks.rs` `create_params`), `tasks.upload_image` uploads a file, `chat.paste_image` writes the clipboard's picture to a PNG. No engine change needed.
- `@` task rows existed in zgx (U26, `completions.luau` `task_items`, `chat_task_mentions.test.luau`) and were deleted in up138 settle (Ruling 1: tasks and threads dropped from the chat composer's `@`). `ds/mention_tokens.luau` still carries the `task_link` pick for them, unused since.
- zgx's host refuses a `/`/`$` list with no chat, project or path (`src/completion.rs` "no session or project"), so a projectless capture could list nothing without a host change.

## What changed

| Piece | Change | Layer proven |
|---|---|---|
| `src/completion.rs` | `chat.invocations` takes `target = { home = true }` (no chat or project: the engine's `catalog_root` lists for the home folder, as gpui's task scope does), and each row carries `task` = proto `inserts_message_text` (skills, and agent commands that are not Zeron's own, terminal-only or session commands). | Rust test `each_zeron_row_says_how_it_behaves` extended; falsified (`task = true ||`: fails at the btw/compact/terminal assert), restored. Dev 78: a projectless `/` read `mock|here|~` |
| `screens/chat/invocations.luau` | `Target.home`; `key` places it at `~`; `items` keep `task`. | Luau test |
| `screens/chat/completions.luau` | `Completions.bind { task = true }`: `/` and `$` keep only `task` rows, Zeron's own (`ZeronCommands.rows`) left out. The chat composer's binding is unchanged. | Luau test |
| `screens/chat/store.luau` | `new_chat_model(want?)`: the catalog model a new chat starts on, moved out of `tasks/card.luau` (the card now calls it) so the capture uses the same agent the card would start the task on. | card tests in the full run |
| `screens/tasks/card.luau` | The image thumb tile lifted to `card.thumbs(list, prefix, group, on_remove)`, used by the card and the capture; each thumb gets `#<prefix>-image-<i>`. | full run, Dev |
| `screens/tasks/store.luau` | `seed_image(path, src)`: an upload is drawn from its local file, not read back (gpui `seed_staged`). | Dev (saved task's card shows it at once) |
| `screens/tasks/capture.luau` | The field is wired to `ds/composer_mentions` (the composer's popover, keys, token highlight) over `Completions.bind { task = true }` plus `@` task rows; Enter/Tab take a lit row, Esc puts the menu away before closing the card; Cmd+V of a picture (`chat.paste_image`), a pasted file, or a drop uploads it (`tasks.upload_image`) and shows a removable thumb; save encodes the picks (`Invocations.encode`), derives `depends` from the `zeron-task:` links (cap 20), sends `images`, and waits for an upload still in flight. The field now wraps. | Luau tests, Dev 78 |
| locales | `tasks.capture.tasks`, `what_tasks`, `not_image` in en and zh-Hans. | |
| fixtures | `tasks_fixture`: `/`/`$` rows stubbed with `task` flags, create records `images=` and `depends=`, `fixture.capture_image(_slow)`. `shell_fixture`: its blanket chat-store stub leaves `new_chat_model` (a catalog read, not a host call). | |

No engine or proto change: task create already carries `images` and `dependsOn`.

## What differs from the chat composer

- `/` and `$` list only what can ride a task's words (gpui's `SlashScope::Task`): no `/btw`, `/compact`, Zeron's own UI commands, session commands (`/clear`, `/model`...), or Claude's terminal-only ones.
- The agent whose lists show is the new chat composer's model (`chat_new_defaults`), the one the task card starts it on; there is no model chip in the capture. With no project, lists are for the home folder.
- `@` lists tasks only (open first; done ones once something is typed or `@task …` scoped; 5 idle, 8 with a query), not files (the capture has no project, so no folder) and not threads (dropped in zgx by up138 Ruling 1). Since slice 2 a picked task is a chip (its status mark and title, as gpui's), saved as `[Port the sidebar fold](zeron-task:<id>)`, and the task depends on it. (Slice 1 used a one-word `@Port-the-sidebar-fold` token; replaced.)
- `/` and `$` picks are chips, as in the composer (slice 2); save encodes them through `ds/references` (slice 1's `Invocations.encode` path is now only for `@` files in the chat composer).
- Images show as the task card's 56-point thumbs with an × on hover, not the composer's 120-point cargo tiles; no progress ring (uploads are local and quick; Enter during one waits for it).
- No send button, model, access or place chips, dictation, queue.

## Proof on Dev 78

Dev 76 was taken: chrome-parity's gpui `Zeron Dev 76` engine listens on 49876 (`lsof`). I used **zgx Dev 78**: the worktree's debug `zeron-zgx` (built with the host change), the worktree's `ui` (hot reload), main's `target/debug/zeron-engine` copied in, port 49878, `ZERON_ZGX_MOCK=1`, dead edge, never signed in, root `target/zgx-dev78` in the worktree. Launcher: scratchpad `qc/zgx78.sh`. Like every zgx Dev it writes its `ui-<pid>.json` into `~/.zeron/run` for `zeron app` to find it.

- The mock harness lists no commands or skills of its own (`skills()` returns none for Mock; its only rows are Zeron's `/btw` and `/compact`, which the task scope correctly drops: the real menu said "No commands available"). Real harness discovery spawns the real CLI, so I did not use it. For the menu shots I set `chat_invocations["mock|here|~"]` after the menu opened, with rows of the host's shape (`/review`, `/security-review` with `task`, `/btw`, `/compact`, `/clear` without, two skills). The menu dropped `/btw`, `/compact` and `/clear` live.
- Shots (`shots/quick-capture/`, the popover is a real popup window, captured with popcap and composited at its screen place): `slash-{dark,light}`, `dollar-{dark,light}`, `at-{dark,light}`, `at-five-light` (five rows: the menu flips below the caret), `image-{dark,light}` and `image-card-{dark,light}` (pasted picture, × on hover, tokens styled), `saved-task-{dark,light}` (Tasks page: the row reads "/review the auth branch, then $code-review after Port the sidebar fold", "Blocked by Port the sidebar fold", the image thumb; the card shows the image).
- Engine record of the dark save: title `[/review](zeron-invoke:…) the auth branch, then [$code-review](zeron-invoke:…) after [Port the sidebar fold](zeron-task:78a39e6f…)`, `images` = the upload under the Dev's `data/profiles/local/uploads/`, `depends` = `[78a39e6f…]`.
- Paste: through the real pasteboard with the driver's `cmd+v`. The pasteboard was archived (all types) before each paste and restored after; the type list matched afterwards (`public.file-url`, `public.png`, `public.tiff`, `org.nspasteboard.source`). The second archive's sizes differed from the first, so the clipboard changed between my two pastes (someone copied something); each restore put back the archive taken just before it.
- Esc with the `@` menu open put the menu away and left the card open.
- Frames: 10 s idle with the capture open: "nothing ran"; 10 s with it closed: "nothing ran".
- Seen once on the Dev: " demo" appeared in the draft after a pick, which no command of mine typed (the Dev window was frontmost after the paste). A repeat pick gave `x @review-the-auth-branch-then-code ` exactly. I take it as typed by hand on the Dev window.

## Checks (slice 1, commit d328a660c)

- `zgx test ui` (worktree): **1546 passed, 0 failed** (main 1540/0; +6 new in `quick_capture.test.luau`: `/` task-scope list and pick saved as reference, `$` likewise, `@` task token saved as link + depends, Esc menu-then-card, pasted picture shown/removed/sent + non-image refused, Enter during an upload waits).
- Host `cargo test --no-fail-fast --tests` (apps/zgx): 796 passed, 6 failed: the five known reds, plus `plugins::examples_tests::the_design_system_s_icons_are_its_assets_inlined` ("tasks.svg isn't inlined as it is: run tools/icon_svgs.py"). That one is at HEAD 448d4c046 (the rail Tasks icon commit) and not mine; main's dirty `ui/ds/icon_svgs.luau` (another thread) is likely its fix.
- `zgx lint ui`: 0 errors, 10 warnings, the same count as the main checkout; none in a file I touched.
- `cargo test --bin zeron-zgx -- completion::` 6/6; falsified as above.

## Log

- Slice 1 committed as d328a660c on `quick-capture`.
- Lead added (mid-task): (a) gpui's `/`/`$` chip render in every composer and every place an invocation is shown, one shared ds piece; (b) the task detail panel ported fully (chips in title/notes, shape, contents, motion); (c) List/Kanban switch motion; (d) find the source of the "zgx lint: 5 findings material.luau:74:24" toast.

## Lint toast "zgx lint: 5 findings material.luau:74:24"

Not from this branch. `ui/ds/material.luau:74-77` read `$zeron.solid.card/edge/secondary/tertiary`, added by 76cb0bffa on main (2026-11-06, "opaque light has panes you can see"). Those tokens are declared in the theme JSON (`zeron-light.json` / `zeron-dark.json` "solid"), which the linter does not read, so the four `unknown-token` findings are false positives; the fifth is `mention_tokens.luau:261` (`$zeron.composer.token.skill`, pre-existing). Same 10 warnings on main and on this branch.

## Slice 2: chips (fork 8d12a657e, zeron 0b613e62e)

- Fork (`~/Code/zgx`, branch `zeron-fork`, pushed per the Lead's answer (a), nothing else pushed): the text editor takes `chips = fn -> { {from, to, bg, radius, inset, icon, icon_size, icon_color, icon_x} }`, drawn as quads and an svg on a layer under the selection (`widgets.rs` EditorChip, `compose.rs .chips()`, `zgx-script` node/lower, typed in `zgx.d.luau.in`, test `a_text_area_draws_its_chips_behind_the_text_and_follows_them`, falsified by dropping icon_x). The fork commit's subject and body ran together (missing blank line); left as is, no force push. Pre-existing fork reds at its base: tooling `every_test_file_is_listed`, `types::engine_objects_methods_and_fields_are_typed`, `monitor_example::sampling_many_processes_holds_steady_memory`. apps/zgx `Cargo.toml`/`Cargo.lock` rev bumped.
- `ds/references.luau` (new, one piece for every field): the field holds gpui's compact projection (label padded with no-break spaces: 6 before, 2 after; a task 6 before, 1 after), a per-field map (`ui.shared("ds.references")`, keyed per field) from label to link drives the highlight, the chips and `encode` on send/save; `decode` turns stored links back into labels (a text that does not round-trip is shown raw). `unit` makes a chip one unit: the caret snaps to an edge, a selection touching it covers it, arrows step over it, Backspace/Delete (and Opt-) take it whole.
- Look: skill = gpui `branch_ink` (#c4b4ff dark / #7f22fe light) pill at 0.16, radius 5, inset 1.5, magic-stick icon, humanized name ("Code Review"). Command = accent pill at 0.16 with the command glyph and `/name` (the Lead's rule; gpui draws accent text with no pill). Task = its status mark (dashed / question / check, gpui `mention_mark` tones), accent label, no pill.
- What makes a chip: a menu pick, a paste that is exactly one listed `/x` or `$x`, or a paste carrying canonical links. Typed `/review` stays words (and is sent as words).
- Fields wired: chat composer (and its v2 template copy), side and split composers (`lane_tab`, v2 copy), the skills page's Try (puts the skill chip at the draft's head), Quick capture, task title and notes (slice 3). Sending encodes in `shared.take`; Quick capture and the card encode on save.
- Fix found on the way: the invocation row's boolean `task` collided with the `@` row's task id (`item.task`), so a `/` pick took the task label shape. The row flag is now `in_task`.
- Shots: `chips-composer-dark.png`, `chips-composer-light.png` (gpui Dev 79 above, zgx Dev 78 below, same draft "/review the diff, then Code Review the login page"), `qc-chips-dark/light.png`, `qc-paste-light.png` (pasted `/review` and a pasted skill link became chips, pasted ` /clear` stayed words).
- gpui Dev 79: a bundle assembled from the main checkout's built `target/debug/zeron` + engine (no cargo build), root `target/macos-dev79` in the worktree, port 49879, mock harness, dead edge (`127.0.0.1:9`, checked with `ps -E`), `onboardingCompleted` preset so no sign-in path. Launcher scratchpad `qc/gpui79.sh`.
- Seen, not mine (I think): after a live theme switch, an unfocused zgx text area keeps the old theme's plain-text colour until it is edited (seen with chip-free text too, so not the chip layer). Not fixed.
- The UI test harness cannot paste text (its `cmd+v`/`ctrl+v` never reach `on_paste`; only the desktop and inspect paths call `paste_into`), so paste is proven on the Dev only.

## Slice 3: task card (234f55ff9)

- Content and order as gpui: title (one line, scrolls, chips) with ⋯ and × on its row; notes (grows 20 to 220, chips); pictures under the notes (72x52, radius 9); chip row date / project (pill triggers, calendar and folder icons, check on the chosen row) / image button; "Hand it to" (12.5 muted) and the full-width New chat | Thread control; model row; "in <project> Folder…" (the run-in choice is local to this start; Folder… opens zgx's New project palette, as zgx has no folder picker in Luau); Plan first with "The lead writes steps before it starts. You can also Add plan later." and a switch; Start right-aligned with ⌘↩. Thread pane footer right-aligned (Link only, Send task). Done state right-aligned (Open chat solid, Mark as not done filled).
- Card: floating (Lead's answer (c): zgx keeps click-outside close, ×, Esc), width 324, top/right 16, sized to its content (measured; scrolls past the page height), gpui's surface (#343438 dark / #ededf0 light, sampled from gpui Dev 79), 1px edge, radius 24, padding 16, no frost.
- Plan first: the engine already takes `orchestrate`, `approvePlan`, `sameAgents`, `planDoc` on `startTask` (gpui sends them). Host `tasks.start` now carries `orchestrate` (approvePlan true, sameAgents false, planDoc true, gpui's defaults). No engine change. Per the Lead's (b) the Task Center is not opened: every start (plain or Plan first) opens the new chat once it lands, as gpui's plain start does. gpui's extra Plan options (plan.md / Steps only, Reads, Steps, review toggle) are not built.
- Motion: the card enters 300 ms (opacity, x 28 to 0, ease drawer) and leaves 220 ms (x to 20, ease-in sharp); a swap fades the old content 90 ms (y -4) then the new 180 ms (y +6 to 0). With motion reduced, none (snap), as gpui. Found: zgx's `enter`/`exit` are `ui.presence` options; on a node they do nothing, so HEAD's card never animated. The first content plays the swap's enter (gpui: an 80 ms delay then a 200 ms fade, no rise).
- Selected row: the open task's row takes gpui's wash (0.08), its board card the accent edge. Differs: zgx keeps the hover wash over the selected row (hover takes no function here).
- Tests added (`tasks_page.test.luau`): a stored link shows as its chip and saves back as the link, never the no-break spaces (falsified by dropping the encode); Plan first reaches the host as `:plan` with the run-in project (falsified by sending false).
- Shots: `card-chips-{dark,light}.png` and `card-plain-{dark,light}.png` (gpui left, zgx right, same window size), `card-open-{gpui,zgx}-dark.png` and `card-close-{gpui,zgx}-dark.png` (frames with every duration x10: gpui by `ZERON_MOTION_SCALE=10`, zgx by a temporary edit restored before commit; "ms real" labels are the unscaled time).
- Links other than commands, skills and tasks (`zeron-chat:`, `zeron-file:`) in a task's title or notes still show as their raw markdown in the field: the Lead's "never raw links" is met for `/`, `$` and `@` tasks only.
- The run-in choice always goes with a start: the chosen project, or `spaceId: null` for "No project" (gpui's `Some(None)`); before, an empty choice was dropped and the engine fell back to the task's own project.
- Opening and closing the card writes nothing; a field saves only when its text differs from the last saved (test added).
- Differs from gpui: no 340 slot reserved (the list does not narrow; the card floats over it, per (c)); segmented control and switch are zgx's ds ones (thumb grey, not gpui's black/white; switch 40x24); Start/Thread buttons are zgx's.

## Slice 4: display surfaces

| Surface | gpui | zgx now | Call |
|---|---|---|---|
| Chat composer, side/split composers, Quick capture, task title and notes, skills Try | chips (skill pill; command accent text) | chips (slice 2/3) | Lead's rule: `/` a chip too |
| Sent user bubble | accent MEDIUM text, no pill, skill not humanized (`$code-review`) | the same chips as the fields (`ds/markdown` `invocation_chip`, only where `ds/user_message` asks for it) | Lead's rule |
| Assistant replies | plain links | unchanged (an invoke link in a reply stays a link) | not asked |
| Queue rows | body text, no accent, no pill (`chip_text` drops accent spans) | plain (unchanged) | Lead: plain |
| Task rows (list and board) | references stripped (`plain_references`) | plain (`store.title_of`) | Lead: plain |
| Inbox, sidebar rows, tab titles | plain | plain | Lead: plain |
| Toasts ("Added to To do: …") | plain | plain (`store.plain`, shows `$code-review`) | plain, as gpui |

Shots: `bubble-{dark,light}.png` (gpui above, zgx below). On the gpui Dev the no-project chat's folder reads `~/.zeron/scratch/…`; it is the Dev's own data dir (`target/macos-dev79/data/scratch/2026-11-12-b9ad65ab`), checked: nothing new under the real `~/.zeron/scratch`.

## Slice 5: List / Kanban switch

- zgx has a shared-element transition: a node with a `layout_id` mounting while another with the same id leaves moves and scales from that one's box. Each list row and board card now carries `layout_id = task-morph-<id>` (320 ms, ease drawer), the old view fades out over 176 ms (ease out) while the new one mounts, so each task flies from its row to its card and back.
- To Kanban: columns rise 8 px and fade in (320 ms, 40 + 30 x i ms), their heads drop 6 px (256 ms, 120 + 30 x i ms), as gpui's. To List: the add row fades in (192 ms linear after 128 ms); the columns fade out with the board. The header glides with `layout = "position"`.
- These arrivals only play within 600 ms of a view switch (not when the page opens). Motion reduced: no `layout_id`, no presence: the view switches in one frame, as gpui.
- Differs: no 22 ms per-task stagger (layout transitions take no delay); the tasks scale between the two looks instead of crossfading both looks inside one ghost; Kanban to List rows start from where the shared transition measures the leaving cards, which lags the cards a little; the view control is zgx's ds segmented in the page header, not gpui's titlebar one (260 ms, its own curve).
- Frames, every duration x10 (gpui `ZERON_MOTION_SCALE=10`, zgx a temporary edit restored before commit): `morph-to-kanban-{gpui,zgx}-{dark,light}.png`, `morph-to-list-{gpui,zgx}-{dark,light}.png`.

## Checks (final, HEAD 09fc93d99)

- `zgx test ui` with a CLI built from the fork at 8d12a657e (the old CLI does not know `chips`): **1551 passed, 0 failed** on the final tree (09fc93d99). The two new tests: opening and closing the card saves nothing; with motion reduced the card and the view switch take one frame (failed on the build-time `reduced` before the fix).
- Host `cargo test --no-fail-fast --tests` (apps/zgx): 795 passed, 7 failed = the five known reds, HEAD's `the_design_system_s_icons_are_its_assets_inlined`, and `panel_rest_tests::the_panel_at_rest_with_a_terminal_and_a_file_open_runs_no_script`, which passed twice alone (load flake). This run caught a real regression from 5b24dc769 (plugin examples: `ui.shared ds.references` at load in a plugin), fixed in 1b9c1e823 and gone from the rerun.
- `zeron_v2_is_in_step_with_the_default` blessed (`ZERON_V2_BLESS=1`) after the v2 copies of composer, lane_tab and tokens took the same change.
- `zgx lint ui`: 0 errors, 10 warnings, the same findings as main.
- `cargo check` (apps/zgx) clean apart from pre-existing warnings; `src/tasks.rs` not rustfmt'd (apps/zgx is excluded by the brief).
- New tests: `quick_capture.test.luau` "a chip is one unit…"; `tasks_page.test.luau` stored link round trip (falsified by dropping the encode) and Plan first reaching the host (falsified by sending false). Existing tests updated for the chip labels (`mentions`, `chat_invocations`, `skills_page`, `quick_capture`); the completions fixture now wires the field as the composer does.
- Devs: zgx Dev 78 (pid 62167) and gpui Dev 79 (pid 84481) quit by pid; no engine left for either data dir. Disk fell to 9.4 GB mid-run; `cargo clean --profile dev` on my fork worktree's own target (`~/Code/zgx/.maestro/worktree/qc-chips/target`, explicit `--target-dir`) freed 39 GB (24 GB free after).

## Commits on `quick-capture` (not merged, not pushed)

d328a660c Quick capture `/ $ @` and pictures; 0b613e62e chips (fork rev bump); 234f55ff9 task card; 5b24dc769 sent bubble chips; c955ae1d6 List/Kanban morph; 1b9c1e823 plugin fix; 09fc93d99 card writes nothing on open, run-in null, reduced motion followed live (from a review pass). Host `tasks::` 4/4 after the `spaceId` change. Reduced motion is proven by the UI test; no Dev frames were taken with it on. Fork `zeron-fork` 8d12a657e pushed (the only push).
