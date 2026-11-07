# NOTES — zgx-port

Overwritten handoff, never appended; history lives in trace and decisions.

Base: 263a9bb18 (main)

## Cloud baseline (2026-11-07, Linux, HEAD 627d3da, U18 UI not applied)

Toolchain: Zig 0.16 from PyPI `ziglang==0.16.0` at `/opt/zig016/ziglang/zig` (ziglang.org is blocked); `zgx` CLI built at rev 50ef4515 with `inspect,i18n` at `/opt/zgxcli/bin/zgx`; host needed `libdbus-1-dev`. Lists in `.maestro/topic/zgx-port/cloud/base-*.reds`, compare with `cloud/compare.sh`, both suites with `cloud/full.sh <tag>`.

- UI `zgx test ui`: 1124 passed, 16 failed (9 min 50 s):
  - `A chat shows the art only with Chat background on, by its placement (ui/tests/appearance_frame.test.luau)` (Linux only: Mac list)
  - `About says which Zeron this is, and that this app isn't what updates (ui/tests/settings_in_place.test.luau)` (Linux only: Mac list)
  - `Advanced look: shut at first, and a search landing past it opens it (ui/tests/appearance_frame.test.luau)` (Linux only: Mac list)
  - `Appearance: Chat background's tuning shows with it on, its preview among it (ui/tests/appearance_frame.test.luau)` (Linux only: Mac list)
  - `Appearance: the frame's rows come and go as Zeron's (ui/tests/appearance_frame.test.luau)` (Linux only: Mac list)
  - `Settings → Appshots records a new shortcut, and Escape keeps the old one (ui/tests/appshots.test.luau)` (Linux only: Mac list)
  - `Settings → Appshots says what each permission needs, and nothing once granted (ui/tests/appshots.test.luau)` (Linux only: Mac list)
  - `Shortcuts shows the Appshot hotkey while Appshots are on, as set, and sends you to change it (ui/tests/settings_in_place.test.luau)` (Linux only: Mac list)
  - `The art's hero is the window's 72%, 760 at most, from the window's top; a plugin's stays in its place (ui/tests/appearance_frame.test.luau)` (Linux only: Mac list)
  - `a model's name rolls into place: the chip eases once, and nothing moves as the roll lets go (ui/tests/chat_actions.test.luau)` (Linux only: Mac list)
  - `a plugin's page is listed under Plugins while it's on, and goes when it's off (ui/tests/plugin_settings.test.luau)` (Linux only: Mac list)
  - `a settings link (About's rows): Open, as its click, and Copy link (ui/tests/link_menus.test.luau)` (Linux only: Mac list)
  - `editor menu: a secondary click in an editor opens the design system's menu (ui/tests/editor_menu.test.luau)` (Linux only: Mac list)
  - `the pages are one tab list: the open one selected, the arrows between them; the search's hint reads as one (ui/tests/settings_in_place.test.luau)` (Linux only: Mac list)
  - `thousands archived: only the rows the page shows are built, to the very last (ui/tests/settings_archived.test.luau)` (Linux only: Mac list)
  - `with nothing holding the keys a letter or Cmd+V goes to the composer; an arrow or another chord doesn't (ui/tests/shell_keyboard.test.luau)` (Linux only: Mac list)
- Host `cargo test --no-fail-fast --tests`: 589 passed, 12 failed, 20 ignored (3 min 11 s):
  - `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`
  - `a_thought_being_written_fades_its_words_in` (Linux only: Mac list)
  - `editor_menu::tests::each_item_acts_on_the_selection_the_menu_opened_on_the_first_time` (Linux only: Mac list)
  - `editor_scroll_tests::a_sideways_swipe_brings_back_what_the_caret_scrolled_away` (Linux only: Mac list)
  - `fit_tests::a_window_resize_moves_everything_one_way`
  - `menu_bar_tests::two_plugins_with_one_key_the_first_keeps_it` (Linux only: Mac list)
  - `no_debugging_left_in_src`
  - `no_debugging_left_in_ui`
  - `shortcut_tests::a_rebound_shortcut_takes_effect_at_once` (Linux only: Mac list)
  - `shortcut_tests::the_shortcuts_reach_their_commands_from_any_focus` (Linux only: Mac list)
  - `the_controls_slide_to_the_lights_place_in_full_screen_and_back`
  - `the_engine_s_subcommands_run_in_the_helper_beside_the_app` (Linux only: Mac list)

Each unit is held to this list: no new red. Linux flakes seen since: `appearance_frame` tests and `a model's name rolls into place` (pass on some runs), and "script exceeded its time budget" while mounting `shell_fixture.luau` under the full suite's parallel load (5 sidebar tests in the U19 Lead run, `new_project` and `sidebar_tree` in delegate runs); each passed alone, and the 47 sidebar tests take 25.7 s at U19 against 25.2 s at the baseline, so it is load, not a slower mount. A time-budget red is rerun alone before it counts. Linux-only reds go on the Mac list (MAC-PROOFS.md) to confirm green there.

## Cloud: Dev launch

Works. `zeron-zgx` (debug) runs under Xvfb `:99` after installing `libxkbcommon-x11-0` and `mesa-vulkan-drivers`. The root `zeron-engine` bin cannot be built here (its package links gpui), so a standalone crate at `/opt/engmini` (outside the repo, path deps on `crates/engine` and `crates/cli`) answers `--build-id`, `--version`, `--noop-browser` and runs the engine from env. A mock chat sends and gets its reply; `zgx inspect --app <pid>` drives it (`/opt/engmini/DRIVE.md`). `snapshot` gives no picture on X11; numbers are software-rendered Linux, behaviour only.

## Current State

Cloud units (2026-11-07, Linux, see "Cloud baseline"): U18 model picker and locked effort slider committed at b67bf28, review `u18-review.md` (2 critical/high hangs and key paths, all answered in `u18-report.md` "After review") fixed at d3a531a; suites UI 1148/10, host 590/12, no new red. Mac proofs U18-M1 to M12 in `.maestro/topic/zgx-port/MAC-PROOFS.md`.
U19 agent profiles committed at aca9ed1 (WIP snapshot d906c49 before it), review `u19-review.md` (9 findings, 6 fixed, 3 low left) fixed at 919d4b9. Host `src/agent_profiles.rs` uses zeron-proto's own apply and drift. Mac proofs U19-M1 to M14.

U1-U11 committed (U11 at 63efb40da), then Reina's shell fixes: X close at 355ca1a66 (an empty `ui.each` takes 16 pt; why was not traced, other empty `ui.each` sites not audited), Settings sidebar at c0983f61e, shell chrome A2 + B2 + C1 committed after an independent review (`.maestro/topic/zgx-port/shell-chrome-review.md`, 14 findings all closed in `shell-chrome-report.md`). U12 sidebar committed at c0013b147 after an independent review (`u12-review.md`, 21 findings answered in `u12-report.md` "After review"; 14 measured and rejected, 20 partly). Tab with Inset off equals Inset on at 6c3f96d16. U13 picker committed at 7b995695f after an independent review (`u13-review.md`, answered in `u13-report.md` "After review"); Reina then asked for the card to be centred, done at b9a51e824 on gpui's line, ⌘K included. U14 Sidecar and split committed at 97f5474f5 after an independent review (`u14-review.md`, answered in `u14-report.md` "After review"). Zoom fix merged at e8f1fbd3f; its worktree `.maestro/worktree/zoom-stretch` and branch stay until Reina is done with Dev 69, then `git worktree remove --force` and `git branch -d zoom-stretch`. zgx pinned to our fork. Reina accepts once after U29 (`okay rồi tiếp tục tới khi xong đi toi nghiệm thu 1 lần`, repeated 2026-11-06: `xong hết thì cứ tiếp tục đến khi end nhá`).

## Acceptance list (recorded defaults for Reina's one acceptance)

- Run journal keeps typed text (question answered, nothing decided).
- Conversation width default 660; Reina's 736 arrives by carrying settings.
- PR #1127: revisit after Phase 2, gradually.
- App API on Beta stays off (8.1% CPU instructions, 9 MB); revisit in Phase 7.
- Which zgx base animations to fix after the port.
- Real-engine day of work needs Reina's word to use the real engine.
- Tasks mockup (Phase 4) built as a clickable page beside the build; Device and Voice defaults recorded in U28.
- U11: Rust tests rewritten for the Dia model (four rulings in `u11-report.md`).
- U11: every upstream merge touching `session_tabs.luau` or `split.luau` conflicts by hand.
- U11: thumbnail capture about 7 ms of script per chat switch, measured on Dev 60; gpui also captures on switch.
- Colors named, not fixed: chat art about +5 R over gpui in Dark, window 14,14,16 vs gpui 13,13,13.
- Shell chrome: four additions made while locking A2 + B2 + C1 and seven decided while building, all in `.maestro/topic/zgx-port/DECISIONS.md`, among them 260 ms for the sidebar toggle.
- The running engine (pid 1603) predates the installed app, which is why `html_render` `url` fails today; restarting it is Reina's call since it hosts live chats.
- INCIDENT, say plainly: during U12 a seed on gpui Dev 72 queued a prompt on a `claude-code` chat, and on an engine restart one real Claude CLI turn on Opus 5.5 ran around 2026-11-06 03:14 UTC, on Reina's quota, read-only in Dev 72's scratch folder per the delegate. Data kept in `target/macos-dev72/data.incident`. Mock-only seed rule added to BRIEF-COMMON.
- CORRECTION, say plainly: the 32/232 rail in 2caaed6aa was measured with Inset on. c0013b147 removes the fill, so the rail is one tone with the sidebar (8,8,10 and 245,245,246).
- Rail with Inset off, sidebar hidden: no art, a step at x 46 beside the page (14,14,16 and 253), gpui's reading there not taken; split with art, a near-black rail beside art (U14 rechecks).
- U12: Sidebar Organize Inbox built (Reina's real setting); Off sidebar tone 245 and 8 against gpui's 255 and 17; forked chats stay top-level; hover card's time line and "Move to" stay zgx's own; Working and Settled fold on each launch as gpui.
- U12 rows left: Step threads and Mission Control rows (U26), Triage word, Computer use glyph, Diff counts, Send-truth states, Asking 1/2 PARTIAL.
- U12: v2 has no peek, so its setting is hidden there; Tab leaving a peek is not seen (zgx gives no focus-within), the hold ends at the next press or Escape; new token `zeron.list.sidebar_gap`; compact scroll p50 1 to 2.6 ms over HEAD on 18 to 21 frames, cause not found; one unexplained first-click miss on a section's "...", not reproduced in 3 fresh launches.
- Tab with Inset off now equals Inset on (Reina's word, B2 changed in DECISIONS). Named, unchanged: with art in light the selected tab's dark text sits on the art's shade, in both modes; with no art and Inset off a 1 pt `title-seam` stands at the sidebar's edge on the bar. Seen once, not reproduced on a rerun: Dev 63's selected tab moved to New session during a proof, cause unknown.
- U12: upstream PRs #1235, #1233, #1225, #1182 will conflict in `ds/sidebar.luau`.
- U13: card and ⌘K top is gpui's `palette_top` (235 at height 949), and ⌘K moved with it because they share the line (Reina's word was about the picker; say so). ⌘K's list stays 440, so its card reaches 575 against gpui's 480. Add wraps to a second row as gpui does, but sooner: a 21-letter name already does, because zgx's three key caps are wider than gpui's one, and the foot grows the card by 34 pt. Card tone: ⌘K root 25,25,27 against the picker's 8,8,9, gpui 8. Scroll 156 frames against 28 at the base, cause not found. Hand checks: a real Finder drag, trackpad double click, dragging a real window's height. Failure text defect left in `project_editor.luau`, `themes/state.luau`, `templates/page.luau`, `plugins/page.luau`, `plugins/settings.luau`, `chat/lane_tab.luau` and its v2 copy. Bright line at zoom 110 % at the art's foot. PR #1234 overlaps `ds/command_palette.luau`.
- Zoom stretch: `set_maximized` is asynchronous on macOS now, so `is_maximized()` in the same tick reads the old value (no caller in `apps/zgx/src`). The double click has no automated test, only the Dev 68 proof; `zoom_steps` covers `zoom:` and exits 1 on a machine that draws nothing. Reina's hand checks a hardware double click on real text and the full screen transition. Linux and Windows not compiled, stopped on third-party crates. Leftovers: `~/Code/zgx/.maestro/` (empty, untracked), `target/zgx-dev68`, scratchpad `zoomprobe`, `zoomvid`.
- Agent fan (U17): a tab shows at most 2 providers beside the project, a split tab shows none; the fan opens the roster only on a selected tab or row. Lead's defaults in DECISIONS.
- U14 column and rail replace panel home's Where it runs, Actions, Side chats, Subagents in a lone chat. Dropped there, kept in a split's home and the expanded panel: Working first, Mark all read, group `+`, archive corner, project row. New door: right click on a Sidecar child row opens the session menu (gpui has none).
- U14 looks: rail in a split follows C1 (gpui near-black). Light panes share one tone, so focus no longer shows as tone. Change counts stand beside the panel toggle and open Changes at Branch scope (gpui's are inside it).
- U14 behaviour: a lost bridge shows Running, a lost engine no status word. Idle "ago" values refresh when the pointer enters the column, not by timer. Chat at its floor stays 40 under what it would have without the rail, as gpui's read from code. Carried settings are sets; not `accent`, `frost`, `surface`, `uiFontSize`, fonts. Carried picture is copied.
- U14 left in zgx core: keyboard focus shows Expand's tooltip; Panel's tooltip returns after press; `Panel ⌘R` tooltip covers the fold control while the pointer is on Panel; second `mask_gradient` scrim in a split draws opaque (routed around). `boundary.luau:155` zero width twice per launch, not proven to be the column's slot.
- U14 hide report: pointer jump not reproduced, no code moves the pointer, likely the delegate's driver. Reina's answers still open. Fold's tooltip and Expand's focus fixed.
- U14 not checked: Stop on a real shell, Stop all, `No workspace`, `Expired`, real harness marks, gpui rail and popover in light, popover exit in a real popup window, carried settings from a real Beta launch, `api.command` failing, row menu from the keyboard. Idle read 50 and 7 frames in two early windows on the many-rows chat, then 0; unproven. Each run tab holds a second stream (`seq 1 300000`: 88 frames, max 19.2 ms, no base).
- Dev 60 and 61 run old hosts on hot-reloaded UI: an action row raises `no host action named terminal.run_report` and the tab stays opening, the branch row reads No branch, until rebuilt.
- Incidents, say plainly: lead's `git apply` deleted `title_bar.luau` for minutes, reaching Dev 60 and 61 (2 load failures each in their logs); U14 delegate broke `frame.luau` twice briefly and pressed Space on New chat on Dev 62 twice while Reina was on it, opening a mock chat.
- U15 committed at fe01e2b42 after an independent review (`u15-review.md`, 26 findings, all fixed, `u15-report.md` "After review"). Acceptance items: Plan chip the one door, access panel's plan row gone; Follow-up setting on General; composer 660 against gpui 737; Steer all from #1150 skips rows with files; Esc blurs at end of order; inline chip painting and mono fences need fork polish, not done; refused `/compact` and `/btw` clear their words as gpui; a new chat whose first send fails keeps a Retry row (gpui deletes the chat); Steer all takes rows off before queuing, an engine drop in that gap leaves the words on a failed row with Retry; Resume can take up to 10 s after a send whose turn never starts; Enter during a pending `@` search takes nothing; panel box focused by ⌃Tab keeps letters from the side chat; keystroke script total 4581, 6783, 12575 µs against base 3228, 4546, 8798 at 1, 500, 5,000 characters, measured at load 33, base at another load, cause named by the delegate (menu trigger read, token pass, send morph); 1 MB set directly in the field 500 ms per key, paste no longer takes that path.
- U15 not run: Stop keeping sub-agents on a real harness, real harness rows, `chat.limit` and `chat.set_work_tree` against real offers, a remote chat (Steer all's retry), a harness without plan, Cloud credits, Cmd+C in the viewer. Reina's hand: type to focus and Cmd+V by a real press, driver strokes only so far.
- U15 incidents, say plainly: delegate's live save of `ds/composer.luau` broke Reina's windows about 10 minutes; install order removed `focus_wanted` before its reader for a moment; lead's walk sent one message to a seeded Codex chat on Dev 63, the real Codex CLI answered that its credentials were rejected, so no quota was spent (isolated home, no login). `ds/sidebar.luau` trips the script time budget at 1,000 chats during a reload.
- U15 lead's walk found what proofs had hidden: menus in real popups draw 35 against gpui 12 (`ZGX_POPUP_WINDOWS=0` shots read 14). U15b fixes it, and overrules the delegate's decisions to keep chips in the footer and `+` for attach. BRIEF-COMMON now says how to capture a real popup. U15b committed at 7e8b33e47, lead's capture on Dev 63 reads 12 fill and 36 row as gpui. U15b acceptance items: context menus fixed at 12 and 254 where gpui's take on what is behind them; accent 146,119,176 against gpui 136,125,238 in the Plan wash, app-wide token not moved; a new side chat keeps project chip and place pickers for start-elsewhere; `ds/sidebar.luau` three words changed though excluded, popup tone; gpui's 720 label threshold scaled to 645 for the 660 pill; access menu has no `PERMISSIONS` heading or check, tooltip above the chip; v2 not launched, overlay tests only; `access-*` icons now unused, left. Keystroke p50/max µs at load 8 to 12: 2696/4620, 3674/14629, 4177/12702 at 1, 500, 5,000 characters.
- U16 footer and stats committed after an independent review (`u16-review.md`, 14 findings, 12 fixed, F3 and F11 rejected with reasons, `u16-report.md` "After review"). Acceptance: a no-git chat keeps `Local checkout` and `No ref` where gpui shows nothing on that side; the chip stays in a side chat though gpui has no footer there; a chat already stalled says Queued at once where gpui first waits 35 s; a global Reconnecting says Queued where gpui's `delivery_live` says Sending; under a minute gpui repaints read the live second and zgx steps. `a_reload_moves_nothing` skips `#working-clock`. Not run: real Cloud boot, real stall, a live held chat, chip hover under a real pointer, ring click and keyboard focus, terminal press, PR badge on a real PR: Reina's hand.
- U17 pills, roster, waiting card and agent fan committed at ccb1b90ee after an independent review (`u17-review.md`, 19 findings, `u17-report.md` "After review"; F10 (a) rejected, lead read gpui's `composer.rs:12183`). Acceptance: pill words `N Working · ✓ N Done · K Asking` from gpui over the mockup's; dot grid stays beside the fan; "nothing running: no pill" drops gpui's settled pill, finished runs reachable only from the Sidecar; Sidecar heading short `3 running` with fan; roster's model tag uses the model's maker, gpui the harness mark; card's question body as zgx's own-chat question, not gpui's filled rows; composer's Running tray replaced by the shells pill, its code stays for gallery and test; last reply sits under the floating pill row at a chat's end; bare digit in an empty question card picks an option as gpui, so an answer starting with a number loses its digit; roster and shells menu are in-window cards (a zgx popover refuses focus to the composer), a fan's roster stays a real popup and a typed key closes it, that key probably not typed; at minimum window height the drill-in starts near the title strip.
- U17 needs Reina's call: an unopened chat's native spawns show the parent's provider, only a count, so a spawn naming its own model swaps its tile when the chat opens. Real fix is an engine `Session` field in `crates/**` (recommended, not built), or one tail read per running chat on each count change.
- U17 left: #1171 part (U21), #1182, #1160, #1185. Numbers: roster at 100 finished peaks 53 ms frame, 72 to 88 ms script, still opens 101 `WatchDocMessages` when all finished in the current turn. Not run: real harness per-row Stop, real nesting, real agent-kind background task, fan feel by hand. Incidental: built-in plugins cost about 8 ms script per scrolled sidebar frame at base too; Sidecar's Stop all calls unfiltered `all_tasks()` with no capability gate (U16's row, gpui takes stoppable agents and shells: U21 to settle); `ds/composer_dock.luau` tasks tray has no screen caller; Dev 60 has an unguarded `sessions.warm` on its older host; interrupted mock chats keep `runningSubagents` 3. No real model turn in U17 per the delegate's store check; engine's model discovery may start the CLI, not proven either way.
- Reina's rule 2026-11-07: tests use mock, else Haiku or Luna only. In BRIEF-COMMON and memory.
- Option picks (U23): sending only some groups is allowed; answered groups lock, the rest stay clickable, and the agent is told which are unanswered. Lead's default, not in the mockup.
- Leftover folders for Reina: `target/zgx-dev61, 62, 63, 64, 65, 67, 68, 71, 73`, `target/macos-dev72` (with `data.incident`, `data.seeded`), `macos-dev78`, `u8-lab`, `u8-base` as applicable. Scratchpad `zgx-cli-target`, `zgx-cli-new`, `zgx-base-target.old`, `base-tree`, `sc`, `mockwalk`, `u12`, `u14`, `u14lead`, `tabfix`, `slider`, `stageshow`, `pickopen`, `zoomprobe`, `zoomvid`, `agentfan`; `~/Code/zgx/.maestro/`.
- Final report must say: Dev 60 and Dev 61 must be quit when Reina is done; the running app carries old code until Reina rebuilds; nothing pushed in the zeron repo; only `zeron-fork` pushed on the zgx fork.

- U18 (cloud): the picker closes while the switch dialog asks and No (2, Escape, backdrop) reopens it, where gpui keeps its card under the dialog; Yes gives the keys to the draft after 350 ms (U18-M7); page swap fades over 200 ms where gpui resizes; light slider tint .3 and ring .45, deeper than locked .14 and .3, for contrast (U18-M4); one layout door (the panel's button), no Shortcuts row; new-model notice is the banner only, gated on notifications as gpui; divider notes stay English as gpui writes them into the synced doc. Left: provider instances (needs `ListProviderInstances` and `instanceId` through catalog and send), Fusion's full-layout hover config card, previous-harness mark stack (`ds/sidebar.luau`), branch list "No project selected", session branch chip switching in place.

- U19 (cloud), Lead's and delegate's defaults: two doors kept as gpui (picker's edit page and Settings editor, joined by More…); the full picker's Profiles tab opens a second card at the same spot rather than switching inside one card; Settings page "Agent profiles" under Devices after Providers, icon `bot`; `profileId` stays on an agent change as gpui; a new chat on a profile with no model on another agent takes that agent's first catalog model; effort words are zgx's ("Extra high") not gpui's "X-High"; "Saving…" text as gpui; profiles from this device's engine only; Settings notes as a second line, selects without brand marks; tints on existing tokens (.14 and .12 against gpui .16). Left low: a profile setting a model keeps the previous effort on a new chat; a failed reload hides a loaded list (gpui keeps it with an error strip); an unsent side chat's chip says no profile though it starts from its parent's config. Unreproduced: keys left on the Model chip after applying from the Profiles tab (U19-M14).

## Next Action

Next: U20 (compaction and context), brief `.maestro/topic/zgx-port/u20-brief.md`, then U21 to U27 in SPEC order with their briefs; after U27 write `CLOUD-SUMMARY.md`. U28, U29 and the pill fix wait for the Mac.

After U29, before the final report (Reina's word 2026-11-06: "fix sau, ở gpui và cả zgx luôn sau khi xong"): fix the missing pill for a settled Claude sub-agent resumed with SendMessage by name. Cause and fix idea in memory `zeron-resumed-subagent-no-pill`. The fix is in shared `crates/harness` and `crates/engine`; prove the pill on a gpui Dev and a zgx Dev. Until then resume delegates by raw agentId.

## Authority

Transferred:

Retained:

## Failed approaches

## Do not repeat
