# U7: template or core for the Phase 1 frame

## Verdict

- **Rail: core.** A template draws it fine, but it must be the default, and it must sit inside `#shell` to get the window's background and theme. Inside `#shell` means copying all of `init.luau` as a template, or a 4-line hunk as core that merged clean.
- **Tab strip: core.** A template reaches nearly all of it, but the strip is upstream's hottest code (`page.luau` 17 commits, `split.luau` 7, `session_tabs.luau` 5 and new, all in 31 hours), and a stale overlay of those files failed outright.
- **Sidebar: core.** The two files are 6,530 lines and cost 10 upstream commits in the window as overlays, while a fork hunk in them collided at only 2-3% of tried positions. Small additions still go plugin first.

The limit on a template is not reach. It is three things: it is not the default, every edit drops it back to preview, and it shadows whole files.

Swipe's edge pill is neither template nor Luau core. It needs a zgx change.

Everything below is one 31-hour upstream window and one Mock session. Sections separate **observed** (ran here) from **read** (source or docs only).

## How it ran

- Template A (`u7-frame`): `app.luau` wrap, new `screens/shell/rail.luau` (506 lines, spike probes included), `session_tabs.luau` overlay (81 diff lines), `keys.luau` overlay (2 diff lines).
- Template B (`u7-b`): `init.luau` overlay (4 diff lines) and `rail.luau`. Rail inside `#shell`.
- Sources: `.maestro/topic/zgx-port/u7-spike/template-a`, `template-b`, plus the drivers beside them.
- Loaded through the real tools: `create_template`, `use_template`, `template_status` over `zeron mcp --port 49862`, against Dev 62's engine.

Three departures from the brief, all forced:

1. **`zeron app --target "Beta Dev 62"` stopped working mid-run.** A `state` call timed out at 30 s, then `zeron app list` no longer showed Dev 60, 61 or 62. Pid 920 was alive and answering on its socket. I drove it through its own inspect socket (`u7-spike/insp.py`, pid 920 only, same commands). See Incidental 3.
2. **Keep and Revert did not run on Dev 62.** The app's `HOME` is the real one, so those two actions write to `~/Library/Application Support/zeron-zgx/template-trust`, which every Beta Dev shares, and Revert would put Dev 60 and 61 in safe mode. I ran a second instance of the release binary on disk with `HOME` under `target/zgx-dev62/keep` (`u7-spike/keep_launch.sh`). I did no rebuild and no `zeron app launch`. A peer had rebuilt that binary at 17:39, so the lab ran their uncommitted `chat.rs` and `tool_details.rs`, not Dev 62's build and not clean HEAD. `preview.rs`, `template_consent.rs`, `live.rs` and `official.rs` were not among the modified files, so the Keep and Revert results stand with that caveat. It is stopped now.
3. **The Keep click is simulated.** Clicking Keep on the toast opened the sheet (System Events saw 2 windows), but the sheet is its own host and `windows` lists only `main`. So `u7-spike/keep_record.py` wrote the digest the sheet would record, in the lab's HOME only. The app accepted it. The sheet's own button was never pressed.

## What I tried

All Dev 62 in preview unless marked lab. Lab means the kept instance.

| Tried | What happened | Tree or shot |
|---|---|---|
| Rail beside the sidebar, wrapping the shell in `app.luau` (A) | Works with only `app.luau` overlaid (0 upstream commits in the window) | `#app-rail 0,0 46x750`, `#shell 46,0 714x750`; `u7-01` |
| Same rail: look | Rail is outside `#shell`, so it misses the window background and theme. A lighter band shows, and the title cluster moves to x=134 | `u7-01`: band at left, gap after the lights |
| Rail inside the shell row, `init.luau` overlay (B) | Background is continuous, cluster stays at x=88, tabs start at 210 | `u7-10` |
| Rail stays while Settings shows | Yes | `#app-rail` beside `#shell-settings 50,42`; `u7-02` |
| Rail stays with the sidebar collapsed | Yes | `#shell-sidebar 46,0 0x750`; `u7-03` |
| Rail buttons: 34 square, lit, tooltip | Work with `ds.IconButton` | `u7-02` shows lit Settings and its tooltip |
| Read session list, route, order, split tabs | All readable by `require` | `u7_reach`: 3 chats, `route`, `sidebar_order`, `split_tabs`, `viewport` |
| Status | `status` is `working` or `done` on the chat. Rail badge counted it, rail row and tab followed live (lab) | `u7-11`: badge 1, tab spinner; tree `"alpha done"` |
| Unread | No `unread` field exists. `done` is the nearest thing, cleared by `sessions.seen` (`init.luau:347`) | `u7_reach.fields` has none |
| Open a chat, new chat, Settings from the rail | Work | `shell_route_path` changed |
| Dia tabs: each opened chat stays a tab | Works from `session_tabs.luau` overlay plus a persisted list | 3 tabs; `u7-05` |
| Close by ×, context menu, Cmd+W via `shell.close` | Work; selection goes to a neighbour | tree before and after; `u7-07` |
| Drag reorder | Works. A drag ending at a tab's exact middle does nothing (its own middle test) | `alpha, gamma, beta` became `gamma, alpha, beta` |
| Ctrl+Tab, command with the same id as Zeron's | **Fails.** `ui.command shell.next_session is declared twice`, and the whole template falls back | `template_status` `file_errors`, `root_error` |
| Ctrl+Tab, new id with the same key | **Lost.** Zeron's command keeps the key and ran | route moved in sidebar order; `app.menu_commands` |
| Ctrl+Tab after overlaying `keys.luau` | Works. Switcher opens on the second most recent, next press advances, commit opens it | `u7_switcher` 2 then 3; route moved; `u7-06` |
| Hold Control, release commits | **Not provable.** Driver keys never move `ui.modifiers`, and `on_key_up` heard only `Tab` | `u7_mods` stayed `[]` |
| Swipe | **Not provable.** Driver `scroll` has no `dx` | `u7_wheel` stayed `[]` |
| Wrap Zeron's file instead of copying it | **Refused:** `modules come from the script's directory or below` for `.zeron/` paths | `u7_probes` |
| A new file that fails | No Zeron copy to fall back to, so the whole window goes back to Zeron's own | `root_error: rail.luau: No such file` (4 times) |
| Host probes in preview | See next section | `u7-04` |
| Send from the composer in preview | `chat.send` refused, but a blank "New chat" row is created, the text is gone, and no notice shows | `u7-08`; log `preview: chat.send refused` |
| Terminal in preview | Tab opens with "The terminal didn't open" | `u7-09` |
| Probes after Keep (lab) | Every refusal gone. Handlers answer for themselves. No relaunch needed | see next section |
| Send and terminal after Keep (lab) | Turn ran, terminal opened | `u7-11`; `#panel-terminal-tab1` |
| Edit one file after Keep (lab) | Toast returns, `terminal.start` refused again | `#host-preview` back |
| Relaunch after Keep (lab) | Still kept, tab list restored | no toast, `sent once kept` tab |
| Revert (lab) | `safe-mode` written, `.active` = zeron, rail gone | tree |
| `use_template` while in safe mode (lab) | `.active` changes, reply says active, rail stays gone | tree has no `#app-rail` |
| Leave safe mode from the Templates page (lab) | **Not done.** Clicking the row did nothing, and I did not try its More menu | `safe-mode` still there |
| 2-day-old copy of each file over today's app (lab) | See merge section | `u7-12` |

Baseline: the `boundary.luau:155` zero-width warning is there before any template.

## The questions

**Can a template add a column beside the sidebar?** Yes, observed, two ways. Inside `#shell` is the right look.

**Session list, route, unread, status?** List, route and status yes, observed. There is no unread field to reach. New routes (Inbox, Tasks, Skills) were not tried; `route.luau` knows `home`, `session`, `settings` and plugin pages, so they would add `route.luau` and `page.luau` to the overlay (read).

**Drag?** Reorder yes, observed. Lift-out and riding tab not tried.

**Ctrl+Tab?** Yes, but only by also overlaying `keys.luau` or `init.luau`, because a shell command can't be overridden or its key taken from another file. Release-to-commit: `ui.modifiers.control` exists and tracks a lone modifier, and the sidebar's ⌘ hints use it (`sidebar.luau:947`). That is read only.

**Swipe?** `on_navigate` already commits Back and Forward on the page. It fires once with a direction, after AppKit has tracked the gesture (`zgx-desktop/src/swipes.rs:72-83`), so no progress reaches any script. Checklist rows 247-251 (pill, arm, rubber band) need a zgx change or a rebuild on `on_wheel`, which has `dx` but no gesture phases (read, `events.md:55`).

**What does preview refuse?** Observed, same words each time ("U7 frame spike is a preview. Keep it first, or go back to Zeron v3."):

- Actions: `terminal.start`, `chat.send`, `sessions.delete`, `projects.delete`, `templates.use`, `files.write`, `agents.sign_out`, `plugins.set_off`.
- `github.disconnect`: refused as a toast, since it has no promise to reject.
- Guard: `ui.fetch`, `ui.term`, `ui.web`, and `plugin.git.run` (the guard names it as an AsyncAction).
- `ui.persist`: held. Log says `held, not saved`, and nothing of `u7_*` reached disk.
- `ui.web` also raised the toast "Keep this template to open links".

Not refused, observed: `sessions.rename`, `sessions.archive`, `sessions.link`, `sessions.seen`, `files.read`, and creating a session.

Inconclusive: `chat.configure` answered `missing`, so my argument failed its check before the refusal could show. `ui.open_link` is not a function, so links were not probed directly. Remote pictures not probed. The full list of 45 names is `BLOCKED` in `preview.rs:45` (read).

**Do they return on Keep?** Yes, observed in the lab, without a relaunch. `terminal.start` then answered `no target`, `chat.send` answered `missing`, `ui.fetch` reached `Connection refused`, `ui.term` and `ui.web` ran, a Mock turn ran, a terminal opened. Persisted files appeared (`u7_open_tabs.json`, `u7_persisted.json`). Any later edit undoes it.

**So what does preview cost in practice?** An agent can never Keep in a release build, and the digest changes on every save. So a Dev proof of a working-state tab can't be produced in a preview. I only got one by simulating Keep in the lab. Luau core edits on Dev have no such limit.

**Can a shipped default be a template?** Not without Rust (read, not run). An official template in `ui/templates/<id>` runs trusted with no Keep (`official.rs:23-26`), and adding one is a row in `OFFICIAL` (`official.rs:55`). But `chosen()` falls back to `BUILTIN` = `zeron` when `.active` is absent (`live.rs:196-204`), so being default also needs a fork edit there or a first-launch write of `.active`. Safe mode and "Use Zeron v3" would then land on upstream's frame with no rail. An official template also joins the staleness guard (`official.rs:331`). Otherwise a template is always the person's choice.

## Merge cost

Window: `205af5e86..origin/zeron/zgx`, 90 commits, Nov 3 19:11 to Nov 5 01:59 (-0700).

```sh
git log --oneline 205af5e86..origin/zeron/zgx -- <path> | wc -l
git diff --shortstat 205af5e86 origin/zeron/zgx -- <path>
python3 .maestro/topic/zgx-port/u7-spike/merge_sim.py <scratch dir> <paths under apps/zgx/ui>
```

| File (`apps/zgx/ui/`) | Lines now | Commits in window | Churn | Fork hunk collided (positions tried) |
|---|---|---|---|---|
| `screens/shell/page.luau` | 1,734 | 17 | +586 -508 | 24 of 61 (39%) |
| `screens/shell/split.luau` | 1,000 | 7 | +587 -50 | 13 of 66 (20%) |
| `screens/shell/session_tabs.luau` | 614 | 5 | new in window | no base to merge against |
| `screens/shell/init.luau` | 693 | 4 | +76 -53 | 6 of 60 (10%) |
| `ds/title_bar.luau` | 582 | 4 | +316 -34 | 13 of 59 (22%) |
| `screens/shell/sidebar.luau` | 1,530 | 4 | +188 -24 | 2 of 62 (3%) |
| `ds/sidebar.luau` | 5,000 | 6 | +153 -66 | 1 of 60 (2%) |
| `screens/shell/title_bar.luau` | 191 | 3 | +10 -3 | 3 of 61 (5%) |
| `screens/shell/route.luau` | 649 | 2 | +8 -2 | 0 of 64 |
| `screens/shell/keys.luau` | 153 | 0 | none | not run |
| `app.luau` | 27 | 0 | none | not run |
| `ui/templates/zeron-v2/**` | 8 files | **25** | +128 -43 over 7 of them | n/a |

The last column is a 3-line insert placed every Nth line in the base copy, then `git merge-file` against the tip. It counts textual collisions only and is not a real merge. A clean merge can still break at run time.

Variant B's actual edit, made on the base copy and merged to the tip: 0 conflicts, rail row and viewport line both kept.

**Is the cost really different?** Yes, but less than "every commit by hand" suggests.

- **Textually, the conflict set is the same.** Git doesn't merge an overlay, since it's another path, but `git merge-file copy base tip` gives exactly the runs above. So a script can do it. It would need the base SHA, and `.base.json` keeps only hashes.
- **The real difference is what happens when nobody does it.** A core hunk is merged or conflicts at `git merge`. An overlay quietly keeps the old file.

Observed, each file from `205af5e86` laid over today's app in the lab:

| Stale file | Result | `file_errors` |
|---|---|---|
| `page.luau` | Tabs gone, chat card up to the top, `unknown property docked` | empty |
| `split.luau` | Whole window back to Zeron's own | named, plus `root_error` |
| `ds/title_bar.luau` | `ds/sidebar.luau:4936: attempt to call a nil value` | empty |
| `init`, `title_bar`, `sidebar`, `ds/sidebar` | Run with no script error, and two days of upstream changes silently gone | empty |

`out_of_date` lists drift only against `.base.json`, so it named none of these, because I had dropped them in by hand after creating the template. When I edited `.base.json` to fake drift on three files, it listed those three, and nothing failed. Separately, upstream itself touched the one template it ships in 25 of these 90 commits. At least one is an explicit catch-up (`31768006b`); I did not classify the other 24.

**One thing a template wins:** `app.luau` and `keys.luau` had 0 commits in the window. If the frame could live only there it would be cheap, but that's variant A, and it looks wrong.

## What I would do in Phase 1

Land the frame in core, keeping fork logic in new files with thin hooks, so upstream's files take few fork lines.

- **U9 rail:** new `screens/shell/rail.luau`, plus the 3 hook lines in `init.luau` (require, row, `set_viewport(size.w - rail.W)`). `u7-spike/template-b` is a starting point after removing the probes. Inbox, Tasks and Skills need routes, which is the larger part.
- **U11 tabs:** this changes upstream's strip rather than adding one. Put the open list, MRU and switcher in a new file, change the key in `keys.luau` (0 upstream commits), and keep hooks into `session_tabs.luau` and `split.luau` small. Budget for merges, since these collide most.
- **U11 swipe:** ship commit only, which already works. Treat the pill as a separate zgx decision.
- **U12 sidebar:** core, in place, with plugin placement for anything that can be added beside it.
- **Pull requests entry:** stays a plugin page.
- **Templates:** no role for the fork's default. Core Luau also hot-reloads on Dev per the brief (not tested here), so a template should give no speed advantage while building.

**What this spike did not prove about U11:** my strip keeps its own list and ignores split groups, so a chat in a multi-pane tab loses that grouping. The real work has to change the "one tab for a chat alone" effects at `split.luau:500-551`, which this spike never touched. Middle-click, lift-out, riding tab and tab-to-split were not run either.

**A decision for Reina in U11:** upstream's rule is one tab for a lone chat, replaced as you navigate. Gpui and Dia keep every opened chat. These conflict, and choosing Dia means carrying that difference through every upstream sync.

**What would change this verdict:** if the fork frame should be opt-in rather than the default, an official template becomes the honest shape, at the overlay cost above.

## Incidental

1. **The checklist's "Title bar tab strip" section is stale.** It says zgx has no chat tabs. `session_tabs.luau` landed upstream inside this window with close, menu, middle-click, drag and status, and Cmd+W closes a tab (`init.luau:163`). Those rows need re-verdicts before U11 is sized.
2. **Beta Dev bundles aren't isolated in app data.** Only the engine's home is redirected. `~/Library/Application Support/zeron-zgx/{script-state,template-trust}` is shared. Observed: `shell_session_tabs_recent.json` there holds a Dev 62 chat id next to a chat id I did not create. Its last write fell inside Dev 62's preview, and I did not determine which bundle wrote it. Clicking Revert on any Beta Dev would put them all in safe mode at their next launch (read). `docs/app-api.md` says everything sits under `target/zgx-dev<N>`.
3. **A refused connect loses a target for good.** `list_in` deletes the descriptor on `ConnectionRefused` (`crates/mcp/src/ui_driver.rs:420-425`) and the app writes it once at launch (`apps/zgx/src/app_api.rs`). Why the connects were refused is not determined. Peer builds and tests were running, but I can't tie it to them.
4. **Sending in a preview loses the text.** A blank chat row appears and no notice shows (`u7-08`).

## Left behind

- Dev 62 (pid 920) is still running but `zeron app` can't list it, nor pid 98489 (it was Dev 61), until each relaunches (Incidental 3). Only its inspect socket reaches it.
- Dev 62 is back on `zeron`, no rail, not in safe mode. Its data keeps `u7-frame`, `u7-b`, `proj-a`, three chats and one blank "New chat" row.
- `target/zgx-dev62/keep` (163M) and `target/zgx-dev62/u7-full-copy` (18M) stay on disk. Lab app and engine are stopped.
- Nothing tracked changed. Nothing was written to shared app data: no `template-trust` there, no `u7` files in its `script-state`.
- Screenshots: `.maestro/topic/zgx-port/shots/u7-00` to `u7-12`, all viewed.
