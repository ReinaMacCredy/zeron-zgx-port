# Mac proofs, cloud stretch 2, part P4

Range: MAC-PROOFS.md "Baseline: tests red only on Linux", U18, U19, U20, U21, U22 (the first cloud stretch's rows, never run on the Mac until now). zgx Dev 80 (`target/zgx-dev80`, release, mock), gpui reference `Zeron Dev 88` (`target/macos-dev88`, mock, dead edge `http://127.0.0.1:9`, onboarding marked done in its own data). Base `main` at 4b244feeb. Shots in `shots/macproof2-P4-*` (zgx unless the name says gpui or `-g-`). Run 2026-11-09 18:10 to 19:55; load average 150 to 988 the whole time (four other proof lanes and three code lanes beside), so every timing below carries its load.

Totals: 73 rows. PASS 37, FAIL 14, NOT RUN 4, HAND 2, SUPERSEDED 16.

Two things outside the app affected the run:
- zgx inspect answers took 16 to 30 s (several "did not answer within 30 s") after theme switches and at load over 280; the gpui driver answered in 30 ms. Nothing was marked for it; each step was retried.
- From 19:41 both my windows (zgx 80 and gpui 88) were drawn by the window server as 270x152 thumbnails at moving positions (Mission Control style, not started by me), so gpui `snapshot` returned 271x161 images. zgx's own snapshot kept working. The U22 gpui comparisons after 19:41 come from the gpui tree, its code, and its stored messages, not pixels.

## Baseline: tests red only on Linux

Settled from the Lead's Mac logs (`scratchpad/home2-ui.log`, `home2-host.log`; UI 1480 passed / 4 failed, host 726 / 5 summed from the log's `test result` lines; the host log compiled `.maestro/worktree/up138`, the same tree as main). No suite rerun.

| Row | Verdict | Evidence |
|---|---|---|
| UI A chat shows the art only with Chat background on | PASS | ui log 155 `ok` |
| UI About says which Zeron this is | FAIL | ui log 2494, `settings_in_place.test.luau:552` tree mismatch (the "Version info copied" toast is not in the tree). On the Mac known-red list |
| UI Advanced look: shut at first | PASS | ui log 161 |
| UI Appearance: Chat background's tuning | PASS | ui log 159 |
| UI Appearance: the frame's rows come and go | PASS | ui log 157 |
| UI Appshots records a new shortcut | PASS | ui log 190 |
| UI Appshots says what each permission needs | PASS | ui log 188 |
| UI Shortcuts shows the Appshot hotkey | PASS | ui log 2743 |
| UI The art's hero is the window's 72% | PASS | ui log 151 |
| UI a model's name rolls into place | PASS | ui log 419 (also U18-M9) |
| UI a plugin's page is listed under Plugins | PASS | ui log 1934 |
| UI a settings link (About's rows) | FAIL | ui log 1409, `link_menus.test.luau:238`: `role:tab "About & updates"` is outside `#settings-nav`'s clip (240x731). On the Mac known-red list; the nav got four rows longer since (U27 pages) |
| UI editor menu: a secondary click | PASS | ui log 1125 |
| UI the pages are one tab list | PASS | ui log 2741 |
| UI thousands archived | FAIL | ui log 2395, `settings_archived.test.luau:256` expects "2,037 sessions…". Cause: the Mac's zgx CLI (`scratchpad/zgx-cli`, `.crates2.json` `"features":[]`) was installed without zgx-script's `i18n` feature, so numbers are not grouped; the cloud built with `inspect,i18n`. Same cause turns `tasks_page.test.luau:295` ("a thousand tasks", log 3354) red |
| UI with nothing holding the keys a letter goes to the composer | PASS | ui log 2913 |
| Host a_thought_being_written_fades_its_words_in | PASS | host log 1128 |
| Host editor_menu each_item_acts_on_the_selection… | PASS | host log 442 |
| Host editor_scroll a_sideways_swipe… | PASS | host log 372 |
| Host menu_bar two_plugins_with_one_key… | PASS | host log 426 |
| Host shortcut a_rebound_shortcut_takes_effect_at_once | PASS | host log 755 |
| Host shortcut the_shortcuts_reach_their_commands… | PASS | host log 772 |
| Host the_engine_s_subcommands_run_in_the_helper… | PASS | host log 961 |

The host log's 5 reds are all on the known list and none is a baseline row.

## U18 model picker

Catalog `scratchpad/macproof2-P4/catalog-p4.json` (catalog-announce plus the U19 profiles plus a "Devin Fusion" agent with Lead/Sidekick options), passed as `ZERON_ZGX_MOCK_CATALOG`.

| Item | Verdict | Evidence |
|---|---|---|
| U18-M1 looks | FAIL | Shots `u18-compact-dark`, `-list-dark`, `-full-dark`, `-tabs-dark`, `-g-tabs-dark`, `-search-dark`, `-levels-dark/-light`, `-context-dark`, `-switch-provider-{zgx,gpui}`, `-light`. Dark: compact fill 12/12 (zgx/gpui); list selected row 36/41; full fill 12/17; track 25/28; divider 22/17; "Medium" 141,119,172 / 144,131,253 (accent, known). Light: full fill 254/250, selected 239/237, track 240/239. zgx has no Profiles tab (option A); gpui shows ⌘N and a star on every row at rest, zgx only on the selected/hovered row; zgx rows carry brand marks. Search "gpt" lists across agents, "zzz" gives "No models found / Nothing in models matches". Levels: zgx 5 (ascii tint) / gpui 8 stops. Context readouts match ("1M window · compacts at ~567K", "200K window · compacts at ~167K"); zgx context track has no fill left of the thumb. Switch dialogs' words match gpui. 205 rows reach the end (99 frames, p50 1.7 ms, max 16.7 ms, load 537). The FAIL: the Fx tab's failed state, the ascii art runs through the hint "Not signed in to Fx" (see FAILs). Also: in a narrow split (~190 wide panes, side chat open) the picker popup opens at x −38, past the window's left edge |
| U18-M2 slider feel | PASS | Load 245–375. After one slider key ~700 ms of continuous frames, then the 12 fps drift. Open at rest 119 frames/10 s (Linux 115); Fast 59/5 s (Linux 58); reduced motion reopened 0/5 s. A live reduced-motion toggle keeps drifting (60/5 s) until the picker reopens. Light levels readable (`u18-levels-light`) |
| U18-M3 keys, tooltips, hover intent | FAIL | Compact list scrolled to Grok's group: Grok's jump tab lights but the strip stays on Mock..Antigravity (see FAILs). Tooltips fine: tab "Claude Code", "Back · Esc", star "Add Sonnet 5 to favorites ⏎ ⌘⇧F on the highlighted model", row blurb shown 668 ms after the hover call (warm 180 ms). Crossing Sidekick toward Lead's list keeps Lead's list (3 tries). Rest-on-Sidekick switch: HAND (driver hovers don't prove the 300 ms intent timer) |
| U18-M4 stars | PASS | Compact starred star 142,120,172 (accent, as gpui's compact); full 243,206,73 vs gpui 255,218,75; NEW badge in accent; light fine |
| U18-M5 new-model banner | HAND | State `chat_models_announced = {seen 1, "New model available", "Codex · GPT-6 Sol"}`: the post path ran once with gpui's words. The macOS banner itself and desktop-off cannot be seen by the tools |
| U18-M6 performance | PASS; keystroke bench unsettled, needs a low-load repeat | Release Dev 80. Picker closed 10 s: 0 (load 153). Open at rest 119/10 s. After close, draft unfocused: 0/10 s. Reduced motion 0/5 s. 205-row list first frame 50.8 / 41.4 ms, script 16.5 / 15.9 ms (load 209–225; Linux debug 70.7 / 56.7). Filter g p t script 0.8/0.5/1.6 ms (Linux 14.2/8.8/4.3). Keystroke bench script totals 4954 / 7658 / 25558 µs at 1 / 500 / 5000 chars, load 280–295, against the paused baseline 11687 / 4570 / 7051 at load 25.3: the 500 and 5000 figures are over it. Load never fell below 150 this session, so the over-baseline bench could not be repeated low; repeat it on a quiet Mac before reading it as a regression |
| U18-M7 hand checks | HAND | See HAND list. The "press outside the open picker" part was driven in M12 and holds |
| U18-M8 upstream PRs | PASS | #1237 OPEN, taken (`tests/model_picker_keys.test.luau`, ⌘⇧F tooltip seen); #1164 OPEN, part (ring/usage in chip); #1254 CLOSED, left; #1225 MERGED (Windows frosted caption), came with upstream; #1223 OPEN, part via U28; #1185 OPEN, left; #1182 OPEN, part (composer ask); #1150 OPEN, part (Steer all, U15). Newer open PRs on `screens/chat/composer.luau`: #1299, #1293, #1291, #1288, #1233; none touch model_picker or effort_slider |
| U18-M9 Linux-only red | PASS | ui log 419 `ok … a model's name rolls into place` (1761 ms) |
| U18-M10 running Devs | NOT RUN | Dev 60 is Reina's live view and off limits to this lane; Dev 61 was not running |
| U18-M11 switch dialog | PASS | Escape, backdrop press (drag at 100,150) and Tab→No + Enter each return to the picker with nothing landed; RSS 201→204→203 MB over 30 s (load 564). Provider pick Opus 5.5: words match gpui ("No, keep Mock / Keep Mock for this chat."). One early press hit the dialog's middle = Yes and switched a mock chat to Fable 5 (seam "Model changed from Mock 1 to Fable 5."), harmless |
| U18-M12 focus with popups | PASS | 2-pane split: picker from the left pane, press the right draft → popup closes, right draft focused; Escape → left draft; picker open + press side chat draft → side chat draft; picker open + sidebar Search → search focused and "mock" lands |

## U19 agent profiles

| Item | Verdict | Evidence |
|---|---|---|
| U19-M1 split chip | SUPERSEDED | Option A dropped the profile half of the model chip (NOTES "up138 composer … Dropped: … the profile chip half", `up138-report.md:47`); `on_profiles`/`mark_when` are no longer passed to `ds.Composer` |
| U19-M2 drift dot | SUPERSEDED | Lived on the dropped profile half |
| U19-M3 chip cap | SUPERSEDED | Same |
| U19-M4 Profiles tab | SUPERSEDED | CLOUD-SUMMARY-2:51: "option A dropped the profile chip half; the picker's Profiles tab only opened that card"; the full picker shows no Profiles tab (U18-M1) |
| U19-M5 Profiles card rows | SUPERSEDED | The card is gone with the half |
| U19-M6 Edit page in the card | SUPERSEDED | Same |
| U19-M7 Settings → Agent profiles | FAIL | Shots `u19-settings-dark/-light`, `-settings-zh-dark`, `-editor-dark`, `-editor-tools-dark`, `-editor-remove-dark`. Four profiles seeded on both engines: same rows, badge tiles, "by agent", arrows, Edit, New profile, System prompt card as gpui's Agents > Profiles. The FAIL: the editor's paired selects stop short (below). Differences: zgx notes are a plain second line (gpui italics); "Sonnet 5 · 1 tool off" vs gpui "sonnet-5 · 1 tools off"; light card white with hairline vs gpui grey. Editor 560 wide (gpui 460) while its Agent/Model and Mode/Effort pairs stop at x 605 and the full-width fields run to 658 (gpui 598 / 612): the pairs look sized for 460. Tools open with groups and switches, "off in Settings" on Device hub; Remove → "Confirm remove" in 248,113,113 + Cancel. zh-Hans: after a live switch, "New profile", "Edit", "by agent", "System prompt", "Save", "High" stay English until the page reopens; reopened all Chinese |
| U19-M8 frames | SUPERSEDED | Chip and card frames: both dropped |
| U19-M9 focus with real popups | SUPERSEDED | Every path starts from the Profiles tab or the profile half |
| U19-M10 keystroke feel | SUPERSEDED | The card's rows and search are gone |
| U19-M11 Tab on the edit page | SUPERSEDED | The edit page lived in the card (VoiceOver part included) |
| U19-M12 model-null chat profile pick | SUPERSEDED | Profiles tab gone (CLOUD-SUMMARY-2:51) |
| U19-M13 profile half's mark after drift | SUPERSEDED | Profile half gone |
| U19-M14 focus after the Profiles tab | SUPERSEDED | Profiles tab gone (CLOUD-SUMMARY-2:51) |

## U20 compaction and context

Mock `ZERON_MOCK_COMPACT=claude`, `_COMPACT_MS=30000`, `ZERON_MOCK_CONTEXT=212000`.

| Item | Verdict | Evidence |
|---|---|---|
| U20-M1 side by side | FAIL | In a split lane (Mock two, right pane) `/compact` shows the composer chip "Compacting" but no wait row in the transcript (`u20-split-nowait-dark`); gpui shows "— Compacting · 1s —" with its sweep (`u20-g-wait-dark`). On a whole page (Mock three) the `#compaction-wait` row "Compacting · 1s" is there (`u20-wait-dark`), then "Compacted · 212.0k → 69.0k · 30s" with gpui's words. Inks dimmer: wait label 148/163, meta 108/133, rule 23/23; Compacted label 154/175, meta 115/146, check 52,211,153 / 95,186,141, label→meta gap ~20 vs ~8. Light Compacted (`u20-compacted-light`): label 108/88, meta 150/108, hairline not visible at the sample point (gpui 240) |
| U20-M2 rule frames | PASS | zgx per second from send: 79, 76, 76, 74, 52, then 2/s through the 30 s wait, 0 over 10 s after Compacted with the draft unfocused; gpui 11 in 5 s mid-wait. Load 230–300 |
| U20-M3 open panel's look | NOT RUN | Needs a stage2 classifier row: gpui's Settings > Lab plus a real classifier. The mock's Compacted row opens nothing on zgx (no classifier record). Mock only |
| U20-M4 ring and its card | SUPERSEDED | Option A dropped compaction in the ring and the session stats chip (NOTES up138 composer "Dropped"). The resume offer on a real large Claude chat is not reachable on mock |
| U20-M5 `/context` card | NOT RUN | Needs a real Claude Code `/context` run (Reina's permission) or a fed gpui card; no mock produces the note |
| U20-M6 Settings > Compaction | PASS | `u20-settings-dark/-light`: same rows, words and segments as gpui's Agents > Compaction. Differences: gpui's subtitle "When chats are summarized to free their context." is missing; dark segmented selected pill 68 on a 40 track (raised) vs gpui 6 on 26 (sunk); card 22/16. Light: selected 248 on 240, card 253 with hairline; gpui white on 245 |

## U21 threads and sub-agents

| Item | Verdict | Evidence |
|---|---|---|
| U21-M1 spawn cards | PASS | `u21-m1-spawn-{dark,light}-{zgx,gpui}`. Same three cards ("Agent Audit the fold path", "Agent Verify the commit cadence", "Mock Port the parser"), 30 tall and 8 apart on both. Dark: card fill zgx 14 = page (no fill, acceptance) / gpui 20 on 13; edge 31/36; tile 26/39; arrow tile 26/34. Light: zgx fill = bg 251, edge 216, tile 241; gpui 247 on 255, edge 224. zgx shows a robot glyph on every tile, gpui the provider's mark. zgx shows state words ("Done", "Hit usage limit"); gpui only "Running" and folds the cards under "Worked for 17s" once settled. Not done: the failed ink (needs `ZERON_MOCK_ERROR`), the 360 panel |
| U21-M2 delegate chip | FAIL | The delegate chip names the raw model id: "mock-1" (Mock three) and "mock-fable-5" (Mock one) where the catalog label is "Mock 1" / "Fable 5" (`u21-m10-wake`). Route badges and native chip not producible on mock |
| U21-M3 limit card | FAIL | With `ZERON_MOCK_LIMIT_SECS=600` on the delegate: zgx's limit card act button ("Wait now" in the tree) draws as a blank 237,237,239 pill, no label pixels. gpui showed no limit card in the transcript (rail ring "Usage: limit reached"), so no side-by-side of wash, radios or countdown |
| U21-M4 child tab marks, owner line | PASS | `u21-m4-owner-{zgx,gpui}`: "Subagent of … · Open parent" above the composer on both; Open parent with the owner open moves nothing and the owner's draft "keep me" stays. zgx tab mark is the robot glyph; zgx pills truncate in a narrow column |
| U21-M5 `@` threads | SUPERSEDED | Threads were dropped from `@` by the settle (NOTES up138 composer: "our mention menus … upstream's lack threads and tasks in `@`") |
| U21-M6 thread lines | NOT RUN | Started thread, From and Message rows need a real `create_thread` / `send_message_to_thread` landing in another chat; the mock script's calls name a chat that does not exist and both apps render them as generic tool rows (U21-M9). The wake row and auto-continue were seen live in M10 |
| U21-M7 idle and spinner frames | PASS | Running delegate held by its limit: 57 frames / 10 s (gaps ~177 ms), each ~40 µs script from `ds/pills.luau:57` (pill dots) and the spinner, load 359. Idle with settled spawns: 0 (U22-M8 measured the same page with cards present: 0 over 9.7 s) |
| U21-M8 upstream #1171, #1186 | PASS | #1171 OPEN: subagents as one block at the top of a reply with stacked marks, rows without cards, Stop/Open per row, a subagent child kind: differs from our per-spawn cards, not taken. #1186 OPEN: tool result pictures in rows (previewPaths), no thread rows. Neither touches `sanitize_tool_call` or send_message |
| U21-M9 live Message to | PASS | Mock script (`script.json`) with create_thread + send_message_to_thread: gpui "Worked for 1s > Called 2 tools", no "Message to"; zgx "Called 2 tools > Used zeron.create_thread / Used zeron.send_message_to_thread". Neither shows Message to, as the doc drops the input |
| U21-M10 live delegate round trip | PASS | `u21-m10-wake`, `-child`, `g-u21-m10`: chip binds ("Completed in 3s"), wake row "Delegated task "Port the parser" finished · Open subagent", the owner's auto-continue reply; Open subagent → child tab "Subagent of … · Open parent"; Open parent keeps the owner's place and draft. gpui: same wake row and auto-continue |

## U22 annotations

Since U27f the selection pill is upstream's glass pill under the selection's end with Mention, Add to chat, Ask in side chat (NOTES "U27f (cloud) defaults, reversing three of U22's"). Add to chat and Ask in side chat are U22's.

| Item | Verdict | Evidence |
|---|---|---|
| U22-M1 pill | SUPERSEDED | U27f replaced U22's pill (place, scroll riding, size, look). Seen for the record (`u22-m1-pill-dark-{zgx,gpui}`): zgx glass pill 32 high, under the selection's end (7 below the line), border 35, fill 18 on ~17; gpui's old pill 30 high, 8 over the line, border 44, fill 26 on 13. Selection highlight: zgx grey, gpui accent 56,52,91. Pill appearance 22 frames over 180 ms, then still |
| U22-M2 comment input | FAIL | In a split lane (Mock one, left pane of a 2-pane split) Add to chat hides the reply's body and puts the input below the pane (see FAILs; `u22-m2-split-before-zgx`, `u22-m2-split-input-offscreen-zgx`). On a whole page it is right (`u22-m2-input-dark-{zgx,gpui}`): input 296x45 over the line like gpui, check 27, "Add an optional comment...", fade 27 frames over 314 ms (load 527); three lines grow the field to 60 (editor 78); Enter commits; Escape drops the annotation on both apps. Edit card (`u22-m2-edit-dark-zgx`): trash, Cancel bordered, Save solid; its fill 23 lets the code block behind show through faintly (gpui's input is an opaque 26). Editor fill 10 on a 14 page (sunk) vs gpui 26 on 13 (raised) |
| U22-M3 badge, tip, wash | FAIL | Badges (`u22-m3-badges-dark-zgx`): 30, tail bottom-left, white edge, number; two on a line step 32 apart. Fill 146,119,176 (plain accent, the recorded default) vs gpui's deep 94,82,198; light 122,85,196. Wash 76,64,91 over the whole 24-pt line vs gpui 54,47,105 over 16 of 23 (the named difference). Two FAILs: the hover tip is misplaced and clipped (`u22-m3-tip-dark-{zgx,gpui}`), and on the amber preset in dark the badge is 233,166,75 under a white number, 2.1:1 (`u22-m3-amber-dark-zgx`; light amber 180,117,1 is 3.8:1) |
| U22-M4 composer chip and card | FAIL | Chip 130x32 (138 for "3 annotations"), card popup 385 wide (`u22-m4-card-dark-zgx`, popcap), fill 12, edge 29, rows "1. Selected text: / quote / User comment: / comment" with pencil and trash. Pointer chip → card → chip: the card stays. FAIL: after the card's pencil, the card stays open over the edit card; the driver reports `#annotation-cancel is covered at 557,520 by … #composer-annotations-card`. gpui closes its card on the pencil: its `Edit annotation 1` button (e91) is gone from the tree right after the click while the pointer stays where it was. Light card not shot: gpui's window was a thumbnail from 19:41 |
| U22-M5 sent badge | PASS | Sent "Look" with three annotations: bubble badge "3 annotations" 111x24, fill 26 on 14 (about 6% ink); hover card 320 wide, rows "1. Selected text", the quote, "User comment: …" (`u22-m5-sent-dark-zgx`). Cross-app: both engines store the same text block, byte layout identical ("Look\n\nAnnotations (numbered; each quotes the text the user selected, then the user's comment on it):\n1. Selected text:\n> …\nUser comment:\n> …"), read with `WatchDocMessages` from each engine (`macproof2-P4-u22-m5-msgs-zgx.json`). My two Devs run two engines, so the chat was not opened live in the other app |
| U22-M6 Markdown preview | FAIL | `proj/README.md` in the panel's File viewer, rendered. The pill and the comment input open to the left of the preview, over the file tree, not at the selection (`u22-m6-preview-pill-zgx`, `-preview-edit-zgx`; input at x 906 while the text starts at 1218). The badge itself is right: at the text column's right, 26 inside, 28.5 over the line (`-preview-badge-zgx`). Close the file, composer card pencil: the file opens again with the edit card and its comment ("preview note"), again over the tree. Ask in side chat from the preview opens a new side chat with the text staged as a quote chip, as gpui's `ask_in_side_chat` stages `Quote::annotation`; the quote loses its source (side chat card "Selected text:", main card "Selected text from README.md:"; gpui passes the source) |
| U22-M7 side chat | FAIL | In the side chat: the pill shows under the selection, Add to chat stages on the side chat's own composer ("1 annotation", `u22-m7-side-annotation-zgx`), and its composer holds the keys after Enter. FAIL: Ask in side chat from inside the side chat lands nowhere: no new tab, no chip, empty draft on the open side chat, after 3 s (see FAILs) |
| U22-M8 idle frames | PASS | Badges present, nothing focused: 0 frames over the last 9.7 s of 10 s, twice; each window opens with a ~260 ms burst (31–32 frames) from `#transcript-rail`'s binding (`ds/transcript.luau:2107`) right after the driver's call. Pill appearance 22 frames / 180 ms; input fade 27 / 314 ms (42 / 373 ms in the split lane). Load 527–800 |

## FAILs in detail

### Baseline About (`settings_in_place.test.luau:552`) and settings link (`link_menus.test.luau:238`)
Both were on the Mac's known-red list before this run. The link test cannot reach "About & updates" inside the 731-high nav clip; the About test's tree has no "Version info copied" toast. Smallest fix for the link test: scroll the nav to the tab (`app:scroll_into_view` or the test's own scroll) before the click, or run it at a taller window now that U27 added four rows. The About test needs its own look at line 552.

### Baseline thousands archived (`settings_archived.test.luau:256`)
Not a code fault: the Mac's zgx CLI was built without zgx-script's `i18n` feature. Fix: reinstall the CLI at its pinned rev with `--features inspect,i18n` (the cloud's build) and rerun `settings_archived` and `tasks_page`.

### U18-M1 Fx failed state
The empty-state field `bg_shader = ascii.QUIET, shader_params = ascii.quiet("$text.tertiary", 0.15, {100, 20})` sits behind the title, action and hint (`apps/zgx/ui/ds/dropdown.luau:1225-1300`); the hint line falls outside the art's cleared middle, so strokes cross "Not signed in to Fx". Fix: widen the cleared middle to take the hint line, or drop the art behind a failed state's text.

### U18-M3 strip reveal
`apps/zgx/ui/ds/model_picker.luau:723-735`: the strip's reveal effect returns early when `compact()`, so scrolling the compact list into a group lights that group's tab (`group_at()` near line 546) but never scrolls the strip to it. Fix: run the reveal in compact too (the same `scroll_to` on the lit tab).

### U19-M7 editor pairs sized for gpui's dialog
In the Agent profiles editor (zgx dialog `size = "lg"`, 560 wide) the Agent/Model and Mode/Effort pairs end at x 605 while full-width fields run to 658 (`u19-editor-dark`); gpui's 460 dialog ends them together. `apps/zgx/ui/screens/settings/agent_profiles.luau:594` fixes `SELECT_W = 196` for each select inside the half columns of `pair()` (line 596). Fix: let the selects fill their half (`w_full`) instead of `w = SELECT_W`.

### U20-M1 no wait row in a split lane
`apps/zgx/ui/screens/chat/lane_tab.luau` `make_transcript` (about 1478–1560) never passes `compaction_wait` to `T.Transcript`; `screens/chat/session.luau:318` does. Fix: pass the lane chat's `compaction_wait` the same way.

### U21-M2 raw model id on the delegate chip
`apps/zgx/ui/screens/chat/shared.luau:1288` `model_label` matches `m.value == model`; catalog values are "mock/mock-1" while the child reports the bare "mock-1". Fix: also match on the part after the agent prefix (or strip it from both sides) before falling back to the raw id.

### U21-M3 blank limit button
`apps/zgx/ui/ds/transcript_threads.luau:797-816`: the act button sets `bg = "$text.primary", color = "$bg"`, but its `ui.text` child gets no colour, so the label inks in `$text.primary` on a `$text.primary` pill. Fix: give the child `color = "$bg"` (or let the button's colour inherit).

### U22-M2 split lane: reply vanishes, input off the pane
Repro (twice): a 2-pane split with Mock one in the left lane, select the second line of the newest reply, Add to chat. The composer gains "1 annotation" and grows; the reply's article collapses 542 → 146 (only "Ran 2 commands" and its actions stay; heading, list, code and text gone from tree and pixels); `#annotation-editor` lands at 320,953 and badge 1 at 669,977, below the pane's 897 bottom ("#annotation-comment is outside … #lane-split-…'s clip"). Scrolling moves them with the content, 300+ under the reply. Escape restores the reply. The same steps on a whole page work. Not localised: the layer is the transcript's (`ds/transcript.luau:1585`) for both; what differs is the split lane's `T.Transcript` props in `lane_tab.luau:1478-1512` (`measure`, `side`, `fade_lead`, `keep = anchor`, `offset`). Next step: watch the reply's row height and `rows[key].inner` across the composer's growth in a split lane; NOTES already records an undefined `split` in the v2 copy of `lane_tab.luau`'s annotate.

### U22-M3 tip placement and light-accent badge
Tip: for a 50-character comment the tip's left edge sits on the badge's centre and its top 11.5 above the badge's top, covering its own badge and running past the transcript's right edge, clipped ("Fifty charac…"). gpui centres it above the badge. The numbers fit `place()` reading a 0×0 box (`apps/zgx/ui/ds/annotation_layer.luau:815-818`: `box.width or 120`, `box.height or TIP_H`; a measured 0 is not nil, and the `left`/`top` functions do not run again once the box is laid out). Fix: treat 0 as unmeasured (`if (box.width or 0) > 0`), with `TIP_MAX` as the width when `wide`, and re-place after the first layout.
Badge on a light accent: amber in dark draws 233,166,75 under white, 2.1:1. gpui clamps the badge's lightness to 0.56. Fix: derive `$zeron.annotation.badge` from the accent with lightness clamped to 0.56, as gpui.

### U22-M4 card over the edit card
`apps/zgx/ui/ds/composer_cargo.luau`: the pencil sets `editing:set { id = item.id }` (about line 908) but the chip's interactive tooltip (`tooltip = card, tooltip_interactive = true`, about 991) stays open while the pointer is inside it, over the edit card's Cancel/Save. Fix: on the pencil, hide the card until the pointer leaves the chip (a local `suppressed` state making `tooltip` nil, cleared in `on_hover(false)`).

### U22-M6 preview: pill and input over the file tree
The badge, drawn in the holder, is in the right place; the pill, the input and the edit card, drawn in the layer, are shifted left by about the tree's width (input at x 906 against text from 1218). The layer computes positions relative to the preview's scroll view (`offset_in_view`, `annotation_layer.luau:153-161`) but its nodes seem to be placed against a wider ancestor (the File viewer panel) in `ds/file_viewer.luau:1721-1745`. Unverified; fix candidate: make the `ui.overlay` that holds `SelectionMenu` and the scroll the positioned box for the layer's absolute nodes, or add the view's offset inside that overlay.

### U22-M6 side chat quote loses its source
Ask in side chat from the preview stages the quote without its file: the side chat's card says "Selected text:", the main composer's "Selected text from README.md:". `lane_tab.luau:1466` and the file viewer's `side(text)` pass text only, and `screens/chat/lanes.luau:417` `M.ask_side(session, text)` calls `shared.add_annotation(id, { text = text })`. gpui stages `Quote::annotation(pending.text, self.source.clone())` (`crates/ui/src/annotations.rs:247`). Fix: thread the source through `side(text, source)` → `ask_side(session, text, source)` → `add_annotation(id, { text = text, source = source })`.

### U22-M7 Ask in side chat from a side chat
After a side chat's first message, select in its reply and Ask in side chat: nothing visible lands (no tab, no chip, empty draft) within 3 s. `screens/chat/lanes.luau:417-433` `ask_side` adds the annotation to the "newest live side chat" of the parent; the candidate cause, unverified, is that after the first send the side chat's real chat id differs from the entry `M.side()` returns (the pre-send `unsent` id), so the annotation goes to a chat nobody shows. Check: `shared.annotations_of(<that id>)` after the ask.

## NOT RUN

- U18-M10: Dev 60 is Reina's live view and off limits to this lane; Dev 61 was not running. The Lead can run `zeron app errors --target "Zeron Dev 60"` read only.
- U20-M3: needs a stage2 classifier row (gpui Lab + a real classifier); mock rows open nothing.
- U20-M5: needs a real Claude `/context` run, which needs Reina's permission; no mock feed exists.
- U21-M6: Started thread / From / Message rows need a real thread created and messaged; the mock's calls render as generic tool rows on both apps.

## HAND

- U18-M5: with a zgx Dev launched on `catalog-announce.json`, Settings → Notifications desktop on: one macOS banner "New model available / Codex · GPT-6 Sol"; a second window posts none; desktop off: no banner.
- U18-M7: a real drag on the effort slider with the trackpad; watch the chip's glide from Mock 1 to Fable 5 (width over frames, composer box still); after a "Switch provider?" Yes, whether ~350 ms reads as lag and whether the draft takes the keys every time; a mid-chat provider switch from a side chat. Plus U18-M3's hover intent: rest the pointer on Devin Fusion's Sidekick row for about half a second; Sidekick's list should open.

## Folders left behind

- `target/zgx-dev80` (Dev 80 bundle and data: space "proj", chats Mock one/two/three, a side chat, 4 agent profiles, annotations sent).
- `target/macos-dev88` (Dev 88 bundle and data: the same chats on its own engine, 4 profiles, `ui-settings.json` with `onboardingCompleted: true`).
- `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/macproof2-P4/` (scripts, `popcap`, catalogs, the `proj` git repo, captures, notes).
- zgx inspect snapshot PNGs under `/var/folders/…/zgx-inspect-501/`.
- Both Devs quit by label at 19:58 (`zeron app quit` on "Beta Dev 80" and "Zeron Dev 88"); Dev 88's engine outlived its app and was stopped by pid (8113, port 49888). Nothing listens on 49880 or 49888.
