# up032 app lane: apps/zgx conflicts of upstream v0.3.2 (phase A)

Repo /home/user/zeron-zgx-port, branch zgx-port-cloud-032, merge of origin/upstream-v032 (703500ee1) in progress, base 82a81968e. Phase A: resolved by reading, nothing built or run (no Luau runner, no merged zgx library yet). All 86 files in up032-unmerged-app.txt are resolved and staged with `git add -- <path>`; no conflict markers remain under apps/zgx. Nothing committed.

Method: each file was re-conflicted with zdiff3 (base shown) from the index stages and resolved hunk by hand. Where upstream rewrote a structure we had changed, the file starts from upstream's and ours is carried onto it (sessions.rs, activity.luau, wallpaper.luau, effects.luau, composer_mentions.luau, fit.luau, page.luau). Where our structure is a locked fork design (A2 chrome tabs, U18 picker, our trays, our sidebar rows), ours stays and upstream's small changes are carried onto it. Syntax: every touched Rust file parses (`rustfmt --check` on stdin, nothing written); Luau files were checked for block and bracket balance with a heuristic script against both sides' versions.

Auto-merged files I also changed (staged): ui/ds/mark_stack.luau, ui/screens/chat/outgoing.luau, ui/screens/settings/shortcuts.luau, ui/tests/sidebar_defaults.test.luau, src/skills.rs.

## Rulings, file by file

- Cargo.toml: the fork's zgx source kept on every zgx crate and patch (`https://github.com/ReinaMacCredy/zgx`, rev eac1fcf2a07ebf68cfdf968e42eded518d7b028e), including upstream's new Windows `webview2` zgx-desktop line; upstream's other changes taken (lz4_flex, zeron-voice as an all-platform dependency, embed-resource build dependency, Windows dev windows-sys); ours kept (cutover feature, zeron-docs, computer-host, the macOS objc2/VideoToolbox crates, block2); our macOS-only duplicate of zeron-voice removed (upstream's covers it). Version stays 0.0.0 on both sides.
- Cargo.lock: textual union, not resolved by cargo: every package of ours, plus upstream's that aren't zeronsh/zgx git crates, path members' dependency lists unioned. To be regenerated in phase B.
- build.rs: union (our macOS Info-unbundled.plist section for the microphone purpose string, upstream's Windows icon resource).
- ui/screens/shell/activity.luau: ours (Activity stays off, ui.state false; upstream defaults it on).
- ui/ds/rail.luau: upstream's poll-based effect + our `placing` guard.
- ui/ds/icon.luau: upstream's Props (absolute/left/top/color; superset of ours).
- ui/screens/shell/keys.luau: union (our quick_capture, random_wallpaper; upstream's shell.dictate).
- ui/screens/files/init.luau: union (our file tree `width` from lane C resize; upstream's `over` narrow state).
- ui/screens/settings/prefs.luau: union (our follow_up; upstream's dictation prefs).
- ui/screens/shell/title_bar.luau: ours (island from frame.island(), which already covers the collapsed-over-art case for A2 chrome; our can_toggle/nav_left/wordmark/new_tab).
- ui/screens/shell/fit.luau: upstream's give-way logic (side asked longest ago hides, `panel_at`) with our Settings-list rule before it.
- ui/screens/settings/init.luau: ours (lazy `add(id, title, module, ...)`, our pages, Activity page not listed); upstream's new Projects page added under Devices after Devices; Voice stays where ours had it.
- ui/screens/shell/updates.luau: ours (stack in ds/mark_stack); upstream's centring of the glyph behind (no MARK_NUDGE, `-glyph` id) applied to ui/ds/mark_stack.luau.
- ui/ds/look.luau: union: our wallpaper_theme + flush_theme and upstream's `accented` (Accent colour throughout); window_theme wears all of them.
- ui/ds/title_bar.luau: ours (muted toggle, wordmark, nav follow, new tab) with upstream's `$zeron.bar.ink` toggle ink and ARROW glyph_stroke arrows.
- src/menu_bar.rs: union: `Menus::new` holds our Edit menu keys and upstream's DEFAULT_INTERFACE_KEY.
- src/menu_bar_tests.rs: union (our Edit menu test, upstream's default-interface-key test).
- src/plugins/elements.rs: upstream's `.project-icon` element, our `#sidebar-actions` wording.
- src/plugins/grants.rs: union of OWN_ACTIONS (our commit_message, uncompose_comment; upstream's agents).
- src/plugins/preview.rs: union (our review.start/fix, upstream's chat.remove_held).
- src/popups_tests.rs: ours (our `showing(app, sel)` helper and the branch list check; upstream only renamed the Device row to a menuitem).
- src/settings.rs: upstream's sounds (src/system_sound.rs, PlaySound on Windows); our separate macOS AudioServices `play_file` dropped (both fixed zeron #1333; upstream's is the stable one). The temp file is still removed after playing.
- src/appshots/mod.rs: upstream's `play_sound` through settings::play(SOUND), kept `pub(crate)` for our Settings preview caller (src/settings.rs:329).
- src/shell_tests.rs: union (our snapshot test, upstream's tab strip scroll test).
- src/terminal.rs: union (our RunExit test, upstream's quote_posix/quote_windows imports).
- src/window_buttons_tests.rs: comment merged (upstream's 20 pt line, our New tab); the body auto-merged with MAC_LINE 20.
- src/fit_tests.rs: union of constants (our RAIL, upstream's SIDEBAR_DEFAULT 272).
- src/completion.rs: ours (command catalog rows) on upstream's `Invocation::link()` links (the engine reads only its own byte order; the fix behind "a picked skill reaches Claude Code as its slash command"); our `link(prefix, name, json)` helper dropped, and src/skills.rs (auto-merged, ours) builds its links with `Invocation::Skill{..}.link()` too.
- src/engine/manager.rs: ours (doc of our cutover engine ownership) + union of tests (ours released-app ownership, upstream's data-dir lock).
- src/main.rs: union (our playbooks, skills, agent_profiles, tasks; upstream's system_sound, dictation).
- src/sessions.rs: upstream's incremental chat lists (lists::Frame, Layout, child_row/top_row, chat_lists) with our row fields ported onto them: side chat rows (errored, kind, model, reasoning, mark, delegation*, route, created_by, last_message, expires; upstream's child_kind kept beside our kind), top rows (workTree branch, work_path, head, live_branch, errored, stale, mark, tree, preview, started, tasks, marks, created_by, settle, last_message, unsettled, fan). Fan tiles: each side chat's FanRun is kept on its Row and gathered by Kids::sort. Openers: a side chat whose parent is not listed (our `Openers::hides`) also stands among the top rows (built and kept by top_at); SUPERVISOR chats are hidden by place_of; a chat's title change rebuilds the rows of chats it opened (`Layout.opened`). Incremental frames also run our with_parents (per chat) and agents::heard_sessions; Live carries our stale/started/tasks (upstream's live_of). Our follow_sync_clocks kept beside upstream's heard_list.
- src/chat.rs (33 hunks): union throughout. Notable: Chats fields (our rates/turn_bases/machine_polls; upstream's listening/held_watch/made_here/creating/after_create); Pending carries our `alias`/`command` and upstream's `held`/`row`/`transfers` (every constructor given all); a sent prompt splits upstream's chats, our quote badges, then comments (carried_value takes both badges and chats); `chat.send` keeps our restore-on-failure and queued-id answer and upstream's after_create flush (its early return for a chat still being made answers Ok(None)); WatchChats is upstream's incremental listen with our with_parents per chat; LocalDevice through upstream's engine::local_device with our remote fix and EngineInfo capabilities; keep_let_go is upstream's memory-budget version carrying our `stats` (we dropped `context`); ListModels retries (upstream) with our `announce: false` and listed_models; label_of takes Option<&str> (our call sites adapted); markChatSeen only when marks_seen (upstream) after our publish_stats/turn tokens/follow_rates; watches add upstream's WatchWaitingMessages beside our host/prediction watches; heard_frame keeps our command rejections and stats block, then upstream's labelled 'applied block (opening tail while a whole copy is on its way); send_run/queue_command carry upstream's transfers; our steerNow beside upstream's transfers on QueueMessage; upload stays pub(crate) on upstream's store/staging helpers; compact blocks only while shown (upstream) with our file block; group_summary is upstream's GroupTally with a Computer tally added for our computer use segment (our zeron_proto cloud summary replaced by upstream's Cloud tally); tool rows: our todo count, thread link and delegate arms plus upstream's Cloud setup arm; session_value keeps our `sending` arg (tests adapted) beside upstream's chat_offline; queue rows carry our cargo and upstream's issuedAt; tests unioned.
- ui/account/sessions.luau: union of Child fields (our kind/expires, upstream's child_kind).
- ui/screens/chat/appshots.luau: ours (the chip goes into the destination chat's own draft via push_cargo(session, ...)).
- ui/screens/chat/asks.luau: ours (queue send through send_row with then_send/locks) with upstream's runway glide: send_row hands the send to T.steer unless it waits for the next turn.
- ui/screens/chat/completions.luau: union of props (our task; upstream's cargo/chat for the @ launcher).
- ui/screens/chat/lanes.luau: upstream's M.tasks(session)/M.open_task with child chats (we had removed both; they are read only by the deck path, which stays off per 1B).
- ui/screens/chat/session.luau: union of requires (our RowProps, upstream's LinkChips).
- ui/screens/panel/home.luau: ours (Actions, panel state; no home_api) plus upstream's Dock require (used by its hero offset).
- ui/screens/settings/appearance.luau: ours (our Appearance layout: match colours, Glass select, Motion elsewhere) plus upstream's "Accent colour throughout" row after Match colours.
- ui/screens/shell/settings.luau: union of page titles (our device_hub, upstream's projects).
- ui/ds/files_pane.luau: upstream's narrow/over structure (tree over the file when narrow) on our draggable tree width (lane C): `tree_w()` is ours (a function of the dragged width), the docked width is our `beside_w()`.
- ui/ds/dropdown.luau: union (our Empty with action/skeleton and the trigger `tip`; upstream's Action `shown` and `submenu`).
- ui/ds/effects.luau: upstream's (rewritten effects on the picture's grid with light paper built in: `effects.shader(name)`, `effects.params{...}`); our light-paper ascii variant is subsumed and dropped. Callers moved to upstream's API in ui/ds/wallpaper.luau.
- ui/ds/motion.luau: ours (260 ms sidebar move per the locked shell chrome) plus upstream's `content` fade and seam `bounce`; upstream's re-definition of M.sidebar dropped (ours stands earlier in the file).
- ui/ds/wallpaper.luau: upstream's Wallpaper (art held still in the window via `width`/`beside`, effect params followed in place, layer freed while away, picture by origin/scale) with ours re-applied: `mask` (ART_MASK on the outer box, fed by the cutout effect; the effect's own fade off under a mask), `fill`, `id`, sync decode of a picture, our 180 ms FADE and motion.transition enter/exit (reduced motion).
- ui/ds/user_message.luau: union: attachment kinds image/file/badge/chat; a chip opens pasted text (ours, item 3) or an attached chat (upstream); Markdown gets our chat marks/attachment icons/invocations and upstream's `attached`.
- ui/ds/markdown.luau: union of Props/Ctx (ours file_link, chat_mark, attachment_icon, invocations; upstream's link_chip, attached). Chips take upstream's paint (CHIP_PADDING/RADIUS, icon well `chip_icon`), keeping our chat marks and our Material file icons (FileIcon.src, lane D) on mention and attachment chips; an attachment mention (`zeron-image:N`/`zeron-attachment:N`, upstream's canonical attachment mentions, the same links our RFA writes) shows our 16 px thumbnail when the message has one. Invocation chips: upstream's (overlap with our lane A item 6 alignment fix and our humanized skill names: upstream wins, it paints the shipping app's chip with its icon well). Windowed runs: upstream's on_visible judge (ours only refactored the old judge).
- ui/ds/activity.luau: rebuilt on upstream's (virtualized ui.list of rows, Opened made only when opened, target_line, settled rows, Cloud setup kinds `cloud`/`git`) with ours re-applied: kinds delegate/thread/mcp/skill/wait/advisor and their glyphs (delegate follows upstream's side-chat glyph for agents), Tool path/images/delegate/thread/tag, Props open_file/file_opens/pictures/threads/agent, the file badge (lane D item 19) and a name that opens its file, skill ink, live edit rows that show their lines while written (lane D item 1, `live_change`, held to 240 pt scrolling inside Opened), tool pictures, and the all-cards group (delegate/thread/agent cards with LimitCards). Our `cloud_git` kind became upstream's `git` (src/chat.rs's parsed-setup arm now writes upstream's kind and verb).
- ui/ds/transcript.luau: union: the waiting line takes our working stats and trailing compaction wait and upstream's turn_state (what the turn says, a Cloud machine's first setup step as a tool row); tool groups get our open_file/file_opens/pictures/threads/agent and upstream's `window` (long groups virtualized); hover is upstream's on_hover with zgx re-hovering (our pointer-tracking `under()` dropped; our system-row exclusion already in the auto-merged on_hover); our press releasing a pinned annotation tip kept; the reply view carries upstream's link_chip beside our props.
- ui/ds/sidebar.luau (14 hunks): ours for the rows (density slim/compact/card, rail, created-by line, fan, monogram tiles, section header in sm) with upstream's small changes carried onto them: project tiles name their project (`.project-icon` for plugins), agent/session glyphs take the row (`cur`), a long section title fades (FadeText). The sidebar's edge is upstream's seam (seam.drag bounce on the width, seam.lit, double click resets); our ad-hoc edge bounce on the lit gap (motion.edge_bounce, `bump`) dropped there. The card's fill is upstream's frosted/solid pick unless our caller gives `card_bg` or the sidebar peeks (transparent); width: our peek room, else upstream's card_w.
- ui/ds/tokens.luau: upstream's menu glass that follows `material.menus_see_through()`, in our popup window tones (`zeron.popup.tint`/`solid`, U15b) rather than upstream's menu tint/solid.
- ui/ds/themes/zeron-dark.json, zeron-light.json: upstream's window frost (`glass.tint` from Zeron's theme.rs), menu tint, composer tint/tray, island, palette tint and settings tints; ours kept: popover.bg in the menus' tone, palette `browse`, popup tones, browser_overlay, composer plan_knob. The two `palette` objects are one (browse + tint). Upstream's menu and composer tints are much more transparent (dark menu #08080826, composer #08080826): Mac proof needed against Reina's "no hard-to-read transparency".
- ui/ds/composer_mentions.luau: upstream's rewrite (the `@` launcher with sections, a list put away per draft and token, shown only while the field has the keys, click away via the popover's on_close, rows that never take focus) with ours kept: `docked` (over the pill, its full width), `refs` (command/skill/task reference tokens, paste decoding). Ours dropped where upstream's model covers it: dismissal reset on edit, put away on blur, the press-in-panel refocus (callers now give `on_focus`, not `on_blur`/`on_press`).
- ui/ds/composer.luau (12 hunks): ours (upstream's box from up138 plus our ports: pill row, trays, notice line, side tab, U18 picker props, prediction ghost, limit card, field/composer_surface, collapse 14A, footer chips) with upstream's new pieces: dictation through `props.dictation` (screens/chat/dictation's bind: editor, before_send, the mic, live waveform VoiceWave, on_change/on_focus/on_blur/on_key_up), `draft_key`/`mention_sections` for the @ launcher, model_label/default_model to the picker, `to_draft` (a press on blank room gives the draft the keys), footer `relative`, textarea `placeholder` (hidden during IME composition, #1313) in place of our overlay placeholder (our ghost prediction and collapse fade kept). Mentions wired by on_focus (upstream's), no longer on_blur/on_press. Our own dictation session (ds/dictation) only runs in a composer given no `dictation` (none of the app's screens now); the deck path stays off (notice alert from upstream not taken).
- ui/ds/model_picker.luau (9 hunks): ours (U18 picker and effort slider, Reina locked) with upstream's: Model `default`, Props `loading`/`model_label`/`default_model`; the chip shows the model a chat runs when none is chosen (`shown_model`) or the name the catalog can't give (`say = named`); a pick sets `model` itself (on_choose); the tabs scroll with a plain wheel (`wheel_across`). Our slider, step_with, remembered levels and compact panel stay.
- ui/ds/model_picker.luau (9 hunks): ours (U18 picker and effort slider, Reina locked) with upstream's: Model `default`, Props `loading`/`model_label`/`default_model`; the chip shows the model a chat runs when none is chosen (`shown_model`) or the name the catalog can't give (`say = named`); a pick sets `model` itself (on_choose); the tabs scroll with a plain wheel (`wheel_across`). Our slider, step_with, remembered levels and compact panel stay.
- ui/ds/composer_dock.luau (21 hunks): ours (our trays: queue rows as queue.rs with thumbs, Steer all, sending/removing/saving, after-compaction note, the plan's fold) with upstream's held-send rows ported onto ours: Queued `waiting`/`age`/`removable` (a send held in this device's outbox says why in its action's place, can't be sent or edited, shows its age, no Remove when `removable == false`); agent task glyph `side-chat`. Upstream's deck changes in this file (alert grid/more/quiet, alert rows, loud tabs, pill) are not ported: our deck (ds/composer_deck.luau, a copy of the older dock) stays off per 1B. Open: upstream's Cloud machine alerts (screens/chat/cloud_machine.luau, sizes to move to) reach the composer only as deck alerts, so they don't show with the deck off.
- ui/screens/chat/shared.luau: union: our refused/numbered/paste limits/ask beside upstream's saved new-chat draft (kept across launches); push_cargo numbers a file for upstream's canonical attachment mentions, with our routing to the destination draft (`key == nil` only is the shown one); composer_shown is a count with upstream's composer_mounted/gone helpers and our want_agent.
- ui/screens/chat/composer.luau (22 hunks): ours (side chat command, 15A move draft/send in new thread, want_agent, our send through Outgoing.parts with restore on failure, model switch dialog, agent profiles card, pill row lift, resume/compaction, credits) with upstream's: Cloud tray, held sends and Cloud machine rows in the queue (`shown_queue`, held rows' Send/Edit wrappers around our asks/edits), dictation bind, a new chat's own settings (NONE, WHERE, plugin defaults), the composer taking the keys on arrival, a send in a split pane gliding in its lane and pushed to every list showing the chat, composer counted mounts (composer_mounted/gone), the hero position through Dock.hero_offset (with our Home panel `raised_by`). Ours kept over upstream: LinkNotice.host_of (upstream reads sessions.here/devices apart for speed), the deck's `tasks` stays out (callers pass asks.tasks; upstream's lanes.tasks unused while the deck is off). ui/screens/chat/outgoing.luau (auto-merged, ours) now settles attachment mentions (Carried.settle) as upstream's send does.
- ui/screens/chat/lane_tab.luau (9 hunks): ours (tab icons and brand marks, running state, our notice/refused line, set_cargo, queue pictures, expired side chat line, switch/profile dialogs, our send path, our jump/deck pairing) with upstream's: Cloud tray per chat (its Cloud link after our own notice), dictation bind (our `field` handed to it), the @ launcher sections, a steer gliding in its own transcript (`name`). A tab's fallback glyph is upstream's side-chat (was bot) where no brand mark shows.
- ui/ds/composer.luau also: a caller's `field` becomes the dictation editor, so lane_tab's field and dictation are the same textarea.
- ui/templates/zeron-v2/screens/chat/composer.luau (v2): rebuilt as `merge-file(ours v2, ours default, resolved default)`, so the merge's resolution of the default lands on the v2 copy with v2's own differences kept (diff default vs v2 stays the same 58 lines); one hunk by hand (queue = shown_queue beside v2's queue_pictures).
- ui/templates/zeron-v2/screens/chat/lane_tab.luau (v2): same method; by hand: CloudTray/LinkNotice requires, the Cloud machine bind, completions' cargo/chat for the @ launcher, dictation bind and prop, mention_sections, upstream's accounts by the chat's host, turn_state (TurnGlue) and link_chip on the transcript, the duplicate LinkNotice require removed.
- ui/templates/zeron-v2/ds/tokens.luau (v2): as the default's (menus' see-through glass in our popup tones).
- ui/templates/zeron-v2/.base.json (v2): ours; the Lead re-blesses (`ZERON_V2_BLESS=1 ... zeron_v2_is_in_step`), red until then.
- ui/screens/panel/init.luau: union: our device tab close and tooltip, our focus back to the composer as a tab closes (Zeron's restore_right_focus_after_close), then upstream's early return and its "the panel shuts on the tab it showed" (shell files state), upstream's chips_mounted count.
- ui/screens/shell/page.luau (8 hunks): upstream's panel motion (goal/holding, content laid at its width and only fading, the page held under an expanded panel, the edge's seam bounce and lighting, most_w) with ours kept: the panel width shared with the A2 chrome (`art.panel_w`), the pointer followed on the page's art only while a plugin's wallpaper reads it (ours tracks it window-sized for the A2 card), no swipe history (both sides dropped on_navigate), the new chat's wallpaper stays in our frame (screens/shell/frame.luau), the page padding of our Inset card on/off. Dropped: our panel edge bounce (`panel_bump`, `at_limit`) for upstream's seam; our `panel_most` (same as upstream's most_w); our `revealing` state.
- ui/screens/shell/session_tabs.luau (11 hunks): ours (the A2 chrome's Dia folder tabs, lane C/E: leads with brand marks, agent fans, stack tiles, corner dots, tree badge, our drag band, draft tab). Upstream's ds/tab_strip rebuild of the top bar's strip (a tab carried off its strip with split landings, scroll near an end while carried, stiff-spring slides, glide of the chosen wash) is not taken: the auto-merged TabStrip pieces were removed. Kept from upstream: project tiles name their project, projects read apart (`sessions.projects`). Open question for the Lead.
- ui/screens/shell/sidebar.luau: ours (our view options: compact off by default, Inbox, active first; Organize Inbox shelves; sidebar peek and its gap) with upstream's: new chats start in the project the sidebar filter narrows to (`route.narrowed_project`), project rows name their project, "Delete session?" says what it takes with it (subagents, side chats) after our Cloud wording.
- ui/chat_fixture.luau: union (our held queue answers and running-chat queued sends with steer_now/queued/profile notes; upstream's send_fails and the stamped-send check).
- ui/shell_fixture.luau: union (our tab_rules seeding, palette lift hooks, fake selection; upstream's test sidebar baseline: Activity off, by project, empty projects listed; Cloud projects fixture; theme commands; the store's new_id kept real).
- ui/tests/appshots.test.luau: ours (our destination tests; the Settings → Appshots page tests were removed on our side and upstream only made them platform-neutral).
- ui/tests/chat_invocations.test.luau, ui/tests/composer_place.test.luau, ui/tests/panel_shell.test.luau, ui/tests/side_chat_parity.test.luau: union of tests (ours and upstream's new ones: Work in submenus on hover, the panel shutting on the tab it showed, panel home level with the composer, Files narrow, a sent side chat's accounts by its host).
- ui/tests/link_menus.test.luau, ui/tests/shell_keyboard.test.luau: ours (same fix as upstream's for the tree's 200-line budget, written our way).
- ui/tests/plugin_settings.test.luau: ours (our taller window and scroll; upstream scrolled 400 for the same reason).
- ui/tests/settings_in_place.test.luau: ours (our Appshots hotkey row, `⌘ + ⌘`; upstream's platform-neutral shortcut words belong to its shortcut field we don't have).
- ui/tests/sidebar_panel_parity.test.luau: ours (window 1400 + the rail's 46).
- ui/tests/session_tabs.test.luau: ours; upstream's TabStrip tests (a tab carried onto a split pane's edge, let go off the strip, the chosen wash gliding, arrows from tab to tab) dropped with the TabStrip they test (see session_tabs.luau).
- ui/screens/settings/voice.luau (added on both sides): upstream's page (dictation switch with first-run download, microphone, hold shortcut `shell.dictate`, model remove), see "Dictation" below.
- ui/screens/settings/shortcuts.luau (auto-merged, ours): our separate "Hold to dictate" section, search row and refusal removed; upstream's `shell.dictate` command row is the one shortcut now.
- ui/locales/en.json, ui/locales/zh-Hans.json: three-way merge by key (ours order, upstream's new keys after their neighbours); the only clashing leaves, settings.voice.terms and settings.voice.dictation.downloading, take upstream's words (its Voice page). Our U28 voice keys stay (unused now, see open questions). `tools/i18n.py check` finds no missing key outside ui/demos/files_snapshot.luau.
- ui/ds/locale_en.luau: ours, then regenerated with `python3 -I tools/i18n.py merge` (an empty fragment): upstream's ds.mention_launcher.* keys added; en.json unchanged by the tool (no `spend` reformat this time).
- ui/tests/sidebar_defaults.test.luau (upstream's new test): adapted to our rulings: Activity off and rows not compact by default; organize by project then device and no empty projects are upstream's defaults and stand.

## Overlaps: which wins and why

- Dictation: upstream's wins in the composer, side chats and Settings → Voice (src/dictation.rs, screens/chat/dictation.luau, voice_wave, `shell.dictate` ⌘D, prefs.dictation). Why: it is v0.3.x stable's feature with host tests (tests/dictation.rs), live waveform from the microphone, IME and selection safety, send coordination and a plugin slot, and both were ports of gpui's page; two recorders on ⌘D can't coexist. Our U28 stack is left in place but dormant (ui/ds/dictation.luau, ui/voice_stub.luau, src/voice.rs dictation.* actions, our composer's own session path that only runs when a composer gets no `dictation`). Lost for now: our Codex voice rows (device, style; "kept, not used"), the Voice built-in's gate on the mic, our status card wording and the 60 s clock warning. ui/tests/voice.test.luau tests our page and will fail.
- Session tab strip: ours wins (A2 chrome's Dia folder tabs, brand marks, agent fans, our drag band). Upstream rebuilt the strip on ds/tab_strip (carry a tab off the strip onto split landings, scroll near an end, glide of the chosen wash, arrow keys between tabs); not taken, its four tests dropped.
- Composer deck: stays off (1B). Upstream's dock work (alert grid/more/quiet, held rows) is ported only where our trays show it: held sends in the queue (waiting/age/removable). Upstream's Cloud machine alerts (move to a bigger machine) only reach the deck, so they don't show.
- Chips in messages: upstream's paint (shipping app's chip with an icon well) over ours, keeping our chat brand marks, Material file icons and RFA image thumbnails; invocation chips are upstream's (our lane A alignment fix and humanized skill names superseded).
- Attachment mentions: upstream's canonical `[Image N](zeron-image:N)` mentions (ds/attachment_mentions, numbering in push_cargo, Carried.settle on send) and our RFA chips use the same links; both kept, our thumbnail shown in the sent chip.
- Sounds: upstream's system_sound.rs replaces our AudioServices `play_file` (both fixed zeron #1333).
- Activity tool rows: upstream's virtualized list wins, ours (file badge, live edit rows, pictures, agent cards, extra kinds) re-applied on it; our `cloud_git` kind is upstream's `git`.
- Sidebar and panel edges: upstream's seam (bounce on the width, lit edge, double click resets) over our ad-hoc edge bounce for the sidebar and the panel; the file tree's own edge bounce (lane C) stays ours.
- @ mentions: upstream's launcher and per-draft dismissal over our dismissal-on-edit and put-away-on-blur; our docked popover and reference tokens stay.
- Effects: upstream's rewrite (light paper built in) over our light-paper ascii.

## Fork features and where they live now

- Composer pill row and roster (U17, lane E): ui/ds/composer.luau `pills`, ui/screens/chat/pills.luau, ui/screens/chat/roster.luau; deck off.
- Sidecar "Beside this thread" BTB tabs: ui/screens/sidecar.luau (auto-merged, not conflicted).
- html_render picks RPB/RQB: ui/ds/html_picks.luau and ui/ds/references.luau tokens (composer_mentions `refs`, paste decoding kept), ui/screens/chat/outgoing.luau (picks block).
- Image chips RFA: composer references chips (ds/composer.luau `chips`), sent chips via markdown `attachment_icon` thumbnails on upstream's attachment chip.
- Home panel (lane H): ui/screens/chat/home_panel.luau, composer `raised_by` kept in the hero position (now on Dock.hero_offset).
- Footer chips 11 + 13A (context chip with cache countdown, 5h chip at >= 80%): ds/composer.luau footer (ours), untouched by upstream's hunks.
- 14A draft collapse: ds/composer.luau (fade and collapse kept; placeholder now the textarea's own).
- 15A move draft / send in new thread: ui/screens/chat/composer.luau `chat.move_draft`, `chat.send_new` commands and draft_mover (ours).
- Inline html page scroll chain (lane F, `set_scroll_chain`): untouched (src/html_pages.rs, ds/html_card.luau auto-merged).
- Worktree move-draft: ours in screens/chat/composer.luau (`carry_next` branch in the new chat effect).
- Tasks List/Kanban morph (lane B), Ctrl+Tab switcher (lane C), Material file icons (lane D): untouched by conflicts; file tree resize lives in ds/files_pane.luau on upstream's narrow/over structure.
- Live edit rows (lane D item 1) and tool file badge (item 19): ds/activity.luau (re-applied on upstream's list).
- Pasted-text chip: ds/user_message.luau (chip opens the viewer), composer `on_open_pasted`.
- U18 model picker and effort slider: ds/model_picker.luau (ours) with upstream's default model and model label.
- Predictions: ds/composer.luau ghost and placeholder function (shown through the textarea's placeholder now).
- Usage limit card: ds/composer.luau `limit` (ours), src/chat.rs WatchLimitResumes (ours).
- Check for Updates prompt, project palette, composer box: unchanged from up138 (shell/updates.luau ours over ds/mark_stack).
- Activity off: ui/screens/shell/activity.luau `ui.state(false)`; upstream's sidebar_defaults test adapted.

## What upstream brought that a user would notice (for What's New)

- Dictation: hold ⌘D to talk into the composer, a live waveform from the microphone; Settings → Voice downloads the speech model on first use.
- The `@` list is a launcher: files, other chats and what the draft carries, in sections with counts; chats can be attached to a message as cards, and file and side-chat tabs dragged into a composer.
- Replies show files and skills as chips; "Accent colour throughout" (Settings → Appearance, on by default) puts the accent on links, the working dot, find matches and inline code.
- Settings → Projects (new), Settings → Devices can remove a device; Cloud: held sends in the queue with Remove, a chat's Cloud machine and moving to a bigger one, GitHub accounts in Settings → Cloud.
- A new chat keeps its own settings and its draft across launches, and starts in the project the sidebar is filtered to.
- Deleting a chat says what it takes with it (subagents, side chats).
- The panel opens and closes without its content squeezing (it fades a little); edges bounce at their limits and double-click back to their default; the window narrowing hides the side asked for longest ago instead of closing it.
- Files: a narrow pane shows the tree over the file, never both squeezed.
- Mouse back and forward buttons step history; a trackpad swipe over the page only scrolls.
- Long chats open faster, keep their reading place and stream with less work; tables fit the reply's width; "how long ago" updates live.
- Chimes play through the System Sound server on macOS (no more afplay).
- The sidebar groups by project then device by default, without empty projects.

## Open questions for the Lead

1. Dictation: confirm upstream's wins. Then either remove our dormant U28 stack (ds/dictation.luau, voice_stub.luau, src/voice.rs dictation.*, src/migration.rs's dictation keys) and delete or adapt ui/tests/voice.test.luau, or port our Codex voice rows and the Voice built-in gate onto upstream's page.
2. Session tabs: ours kept; take upstream's TabStrip behaviours (carry off to a split, arrows between tabs) in a later unit?
3. Cloud machine alerts need the deck; surface them on our notice line, or leave Cloud alerts out?
4. Upstream's dark menu tint (#08080826) and composer tint (#08080826) are far more transparent than ours; Reina's "no hard-to-read transparency" needs a Mac look (our menus use the popup tones, so mostly the palette and composer).
5. Invocation chips: upstream's look replaced lane A's item 6 alignment and our humanized skill names ("Frontend Design" now "frontend-design").
6. Subagent glyph: upstream shows side-chat instead of bot (activity rows, side chat tab fallback, task rows); taken.
7. lanes.tasks (upstream's, with child chats) is unused while the deck is off.

## v2 files changed (Lead re-blesses)

- ui/templates/zeron-v2/screens/chat/composer.luau (merge-file of ours v2 with the default's resolution; v2's 58-line difference kept)
- ui/templates/zeron-v2/screens/chat/lane_tab.luau (same method, several hunks by hand)
- ui/templates/zeron-v2/ds/tokens.luau
- ui/templates/zeron-v2/.base.json (ours; stale until blessed)
- Auto-merged by git, not edited: v2 ds/sidebar.luau, screens/panel/init.luau, screens/shell/init.luau, page.luau, view.luau.

## Phase B: check first

1. Build against the merged zgx library (the eac1fcf2a pin lacks APIs upstream's Luau and Rust now use). Expected from upstream's zgx: `ui.list` with `virtualize = "ancestor"`, `heights`, `row`; `on_visible` and `visible_margin`; `layer_on`, function `layer_params`, `effects` layer shaders on the picture's grid; `ui.image` `origin`/`scale`; `wheel_across`; `focus_on_press`; textarea `placeholder`/`placeholder_color`, `on_change`, `on_focus`; seam/tab_strip helpers; `engine::lists` (Rust) frames; WindowContext APIs in src/dictation.rs.
2. textarea `on_key_up` signature: ours takes `(name, code)`, upstream's dictation passes `spoken.on_key_up(e)` with `e.key`; ds/composer.luau hands it over when no own session runs. Check which the merged zgx calls, and adapt one side.
3. Compile src/chat.rs first: Pending constructors (all six now carry command/alias/held/row/transfers), send_run/queue_command with transfers, label_of(Option<&str>), GroupTally's Computer tally, keep_let_go's LetGo with `stats`, session_value's 4 args in tests, `waiting` watch in subscribe, `return Ok(None)` in send.
4. Compile src/sessions.rs: Row.run, Kids.fan, top_row's two new arguments, Layout.opened, openers in Layout::build, heard_list's with_parent/heard_sessions, Live's stale/started/tasks in live_of; then `cargo test --bin zeron-zgx sessions` (orphan side chats now also stand at the top).
5. src/completion.rs and src/skills.rs: links through `Invocation::link()`; unused-import warnings possible.
6. src/settings.rs: one `play`/`play_file` (upstream's); appshots' `play_sound` pub(crate).
7. crates/voice now builds on Linux for zeron-zgx (zeron-voice moved to all platforms by upstream): our CLOUD-SUMMARY-2 says its ONNX runtime did not fit this machine.
8. Regenerate Cargo.lock (cargo will re-resolve; if it refuses the textual union, regenerate from upstream's lock plus our crates).
9. UI suites: `zgx test ui` full; expected reds: voice.test.luau (our page gone), upstream tests of the deck or TabStrip if any (split_pills, cloud_machine), our tests touching the old mention dismissal (mentions), composer placeholder overlay (`composer-ghost` stays; placeholder text now the textarea's). Check `chat_invocations`, `composer_place`, `panel_shell`, `side_chat_parity` (unioned), `session_tabs`, `sidebar_defaults` (adapted).
10. `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last.
11. Mac proofs: menu/composer tints in both themes, chips' look, sidebar and panel edges, tab strip, dictation end to end (microphone permission via build.rs's Info plist section and upstream's src/dictation.rs).

## Phase B (after the zgx library merge)

Unstaged working-tree changes on top of 0079e2e3; nothing committed or staged by this lane.

### Pin, lock, toolchain

- apps/zgx/Cargo.toml: every ReinaMacCredy/zgx rev is cd9e7b754cc9ccca22815abf7ec6d77c51359192 (14). No [patch] override.
- apps/zgx/Cargo.lock: re-resolved by cargo from the union (29 packages locked: the zgx crates at cd9e7b75, the zeron path crates at 0.3.2). No upstream (name, version) pair dropped; no `cargo update -p` needed.
- macOS `block2 = "0.6"` removed from Cargo.toml: only our old src/voice.rs used it.
- crates/voice on Linux (ruling 4): upstream's own Linux path is CI's apt list (`libasound2-dev` for cpal; .github/workflows/zgx-build.yml) plus ort-sys downloading its prebuilt ONNX Runtime from cdn.pyke.io. Here the proxy refuses that host (403), so the build links ort-sys's documented system route instead, from the environment only: `ORT_LIB_LOCATION=/tmp/cloud/ort ORT_PREFER_DYNAMIC_LINK=1`, with /tmp/cloud/ort symlinking the onnxruntime 1.29.0 that pip has under /usr/local/lib/python3.13/dist-packages/onnxruntime/capi (`libonnxruntime.so`, `.so.1`, providers_shared), and `LD_LIBRARY_PATH=/tmp/cloud/ort` to run. Nothing of it is in the repository; the dependency stays. libasound2-dev installed with apt.

### Build fixes (`cargo build --bin zeron-zgx -j3`: green, 29 warnings, all dead code or unused imports present on one side already, mostly macOS-only paths)

- src/windows_install.rs: `windows::complete_install(directory, APP_VERSION)`: zeron_update dropped `edge_url`.
- src/chat.rs: upstream's `let compact = host.shared("chat.compact")` signal shadowed our `compact(args)` fn for the `chat.compact` action; the signal is `compact_on`.
- Test build: upstream's five `View { .. }` test initializers (chat.rs four, chat_stream_tests.rs one) take our fields (stats, token_rate, turn_tokens, on_screen, predicts); upstream's `session_value` test call takes our fourth argument.

### Ruling 1: dictation, implemented

Upstream's dictation (src/dictation.rs, screens/chat/dictation.luau, voice_wave) is the one path. Ported onto upstream's Settings > Voice (screens/settings/voice.luau):
- our Codex voice conversation rows: the Voice built-in's switch at the top (`Builtins.Row("voice")`), then "Voice conversation" with the device and style Selects (`codex_voice`, `codex_voice_device`, `voice.remote`), then upstream's dictation section; search entries feature_voice, device, style.
- the Voice built-in plugin switch gates: the composer microphone (screens/chat/dictation.luau `mic`: hidden while off unless a take runs), `start()` (nothing while off), the `shell.dictate` command (screens/plugins/builtins.luau `COMMANDS["shell.dictate"] = "voice"`, which also drops the Shortcuts row while off), and the page's sections.
- ds/composer.luau: its own dictation session path is gone (the `@self/dictation` and `@self/shortcut_recorder` requires, held-key handling in on_key/on_key_up/on_blur, its status line); it shows `spoken.status()`, `spoken.on_key_up` and `spoken.mic()` when a chat hands them over, else the plain mic behind the Voice switch.
- textarea `on_key_up` in the merged zgx passes `(key_name, code)`: dictation.luau accepts a string or an event table.

Deleted, each with its reason:
- ui/ds/dictation.luau (our U28 module): unreachable once upstream's dictation owns the composer and the shortcut.
- old ui/voice_stub.luau (a fake microphone for ds/dictation): nothing left to fake. A new ui/voice_stub.luau stays (untracked, needs adding): ui/settings_stub.luau line 847 requires it; it stubs `voice.remote` and adds `voice_stub.builtin_on/off` for voice.test.luau.
- src/voice.rs: voice.model/download/cancel/remove/inputs, dictation.start/finish/cancel, the model download, its mock and tests. Kept: `voice.remote` (the Codex voice device list), all the Voice page still calls.
- ui/tests/builtins.test.luau: the `voice_stub.dictation_on` lines.
- Locales: 46 keys only the old path used, from both en.json and zh-Hans.json (ds.composer.dictation.*, settings.shortcuts.dictation.*, settings.voice.subtitle, dictation.terms/download/no_recorder, mic.*, shortcut.hint/terms/reserved, model.section/terms/name/size/remove_label, errors.*); ui/ds/locale_en.luau regenerated. settings.voice.device.* kept (used).
- src/migration.rs: `dictationEnabled` lands in prefs.luau `settings_dictation`, `dictationInput` in `settings_dictation_input`, `toggleDictation` in shell_keymap as `shell.dictate`; defaults and the test follow.
- ui/tests/voice.test.luau rewritten (4 tests): the page's rows and a style kept; Voice off removes the mic and on brings it back; Voice off `shell.dictate` does nothing, on with Dictation off goes to /settings/voice; Shortcuts lists Hold to dictate only while Voice is on.

Also: ui/completions_fixture.luau and ui/screens/tasks/field.luau call upstream's mentions `on_focus(true/false)` (our on_blur/on_press pair is gone).

### Fixes found by the targeted tests

- ui/screens/chat/composer.luau (and v2's copy): a send from the window composer with a split showing crashed (`lanes.view`: our module is required as `Lanes`); upstream's split send glide now runs (split_pills' two send tests pass).
- ui/screens/shell/page.luau: the panel's edge kept our `on_double_click` beside upstream's `clicks == 2` resplit, so a double click ran both and landed 9 points off the equal split; ours removed (upstream's supersedes it).
- src/sessions.rs: a side chat stands at the top too (ours), so its child row and its top row shared one `rows` entry; upstream's kept build then re-sorted a parent's kids from the top row. Side rows now keep their own entry (`side_key`), dropped with the chat's on a touched frame and on a whole frame. Upstream's bench `kept_a_change_at_a_time_it_reads_as_built_whole` caught it.
- ui/panel_home_fixture.luau: stubs `sessions.warm` (the fixture's sidebar now runs its effects, and one warms the shown chat).
- ui/panel_home_fixture.luau: compact sidebar rows. Its sidebar now publishes `sidebar.view` (at 0b613e62 it never did here), so the home's rows took our full-row default and every measuring test was off by the taller rows; the app itself was always going to show them full.
- plugins-dev/{account-pin,account-rotate,composer-cat,keep-going}/zeron.luau re-copied from plugins-sdk/zeron.luau (sdk_copies_match_canonical).

Tests adapted to rulings or to a cause that isn't the product:
- sidebar_defaults: archived chats shown by default (ours, `shell_sidebar_show_archived` true).
- panel_shell "closing a panel tab with the keyboard": sets close-panel-with-last-tab off; upstream turned that default on.
- panel_shell "the panel opening and closing leaves the transcript": upstream's transcript tells a scroll's rest with `ui.debounced`, whose timer runs on real time in `zgx test` (frames don't advance it); the test waits 300 ms after its scroll.
- shell_keyboard: `focused()` also reads the panel edge's own tree: the whole tree's 200-node budget no longer reaches it.
- settings_in_place "a new chat's picture": window 2400 tall (the Appearance page has 77 points more above New chat).
- chat_invocations "narrowing the list" (upstream's): a picked command is our chip, its name padded with no-break spaces; the helper strips them.
- transcript_kinds "a tool group above the view opens and folds": upstream's groups render a window of rows in view, none above it; the opening is read from the reply above moving by the group's height.
- transcript_kinds "a resolved file link has its trailing glyph": 10 joiners, not 6 (and 4, not 2, in "a split's pane saves a secret"): a file link in the folder is now upstream's link chip, two joiners more around it (ruling 6).
- transcript_kinds "a file named with no `.`": 6 joiners, not 4 (Makefile is a link chip).
- transcript_kinds "a tool row without a file still opens from a click on its words": clicks `#transcript >> "1/3 done"`; the words are upstream's target line, which has no `.tool-target`.
- transcript_kinds "a split's pane saves a secret": presses the field and lets it settle before the fill. Filled at once, the press that gives the other pane the keys lands after the text, the field loses focus and commits what it holds. Typing after a press keeps it (checked); see the Mac list.
- src/migration.rs: sidebar width default 272 (upstream's fit_policy SIDEBAR_DEFAULT); the default check skips names such as `fit.SIDEBAR_DEFAULT`.
- src/sessions.rs `a_clock_put_back_still_shows_a_live_change` (upstream's): our rows mark a stale run, so that change publishes once; upstream's bench helper and that test set `live_heard` (our first live frame always publishes, `live` flips).
- src/split_tests.rs `v2_s_title_bar_island...` (upstream's): our v3 folds onto a new chat's art too (screens/shell/frame.luau `island`), so v3 shows its island.

### Targeted results

Host (`target/debug/deps/zeron_zgx-* <filter>`, TMPDIR=/tmp/cloud/tmp, ZERON_* unset): chat 132 ok; sessions 33 ok; settings 36; dictation 12; completion 7; skills 4; shortcut_tests 15; menu_bar_tests 10; engine 14; cloud 7; carried_settings 8; agents 9; split_tests 30; plugins 240 ok, 1 red; migration 17 ok, 1 red; shell_tests 15 ok, 1 red.

Luau (`zgx test ui <name>` per test): chat_invocations, link_menus, panel_shell, plugin_settings, session_tabs, settings_in_place, shell_keyboard, side_chat_parity, sidebar_panel_parity, sidebar_defaults, builtins, voice, voice_wave, appshots, composer_place, transcript_kinds, panel_home, panel_widths, split_pills, plus "reading place holds" and "scrolled up" across files: all pass but the reds below. `zgx lint ui`: 0 errors, 56 warnings (as before).

### Reds left

- plugins::official `zeron_v2_is_in_step_with_the_default`: v2's copies await the Lead's look and `ZERON_V2_BLESS=1` (see "v2 files changed").
- shell_tests `a_tab_carried_near_an_end_of_its_strip_scrolls_it` (upstream's TabStrip edge-scroll while carrying): our tab strip stands (ruling 2) and has no edge-scroll.
- split_pills "the focused pane's Jump to latest stands beside the window composer's pill" and "three panes: only the one scrolled up offers the way back" (upstream's): the pair is placed by the deck's pill reporting its width (`on_pill_width`); with the deck off (ruling 3) our "What's waiting" pill reports none, so in a split the focused pane's Jump to latest overlaps it (x 619 against 639 here). A visible overlap: worth porting `on_pill_width` to our pill.
- migration `a_setting_or_drafts_file_that_fails_leaves_no_marker_and_runs_again`: the container runs as root, so a 0o555 folder doesn't refuse the write; passes as a normal user.
- shell_keyboard "with nothing holding the keys a letter or Cmd+V goes to the composer": red at 0b613e62 too (same runner); not from the merge.
- panel_home "the home stands a little over the panel's middle" (upstream's): our home stands level with a new chat's composer (panel_shell's test of it passes); in the fixture, with no composer, it stands in the middle, not lifted by upstream's 40+.

- v2 (ui/templates/zeron-v2/screens/chat/lane_tab.luau, auto-merged): upstream's dictation bind reads a `focused` its composer() doesn't take; nil there, so harmless, but the Lead's v2 look should drop or wire it.

### Open for Reina

- Cloud machine alerts lived on the deck (ruling 3: deck off); with it off they show nowhere. Surface them on our notice line, or leave them out?

### Mac proof list (additions)

- Menu and composer tints (upstream's) in both themes; invocation chips' look (ruling 6).
- Settings > Voice: the Voice switch, Voice conversation rows, upstream's dictation section; the mic hidden with Voice off.
- Cmd+Shift+D (shell.dictate) from the keyboard: the test runner's key didn't reach the command, so it's proven with `app:command` only.
- Dictation end to end with the microphone permission (build.rs's Info.plist section, src/dictation.rs).
- Panel edge double-click: back to the equal split.
- A secret card in a split pane that isn't focused: press its field and type at once; the secret must not save itself as the pane takes the keys.
