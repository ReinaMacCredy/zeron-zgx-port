# Mac proofs, cloud stretch 2, part P5 (U23 to U27)

Proof agent P5, base `main` 4b244feeb, nothing edited or committed in the repo.

- zgx: Dev 81 (`target/zgx-dev81`, label `Zeron Beta Dev 81`, release zgx build from `scripts/run-zgx-dev.sh`).
- gpui reference: `Zeron Dev 89` (`target/macos-dev89`), launched with a dead edge (`ZERON_EDGE_URL=http://127.0.0.1:9`) and `onboardingCompleted: true` in its own `ui-settings.json`. Its first launch opened onboarding on the real edge. I quit it before touching anything and nothing was signed in.
- Mock harness only. No real model ran and nothing was signed in.
- Shots: `.maestro/topic/zgx-port/shots/macproof2-P5-*` from the first session; the resume's shots use the spec's names (listed under Folders and files left behind).
- Scratch folder: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/macproof2-P5/`. It holds the git project `proj` (with `src/parse.rs`, `notes.md`, `shots/shell.png`, `skills/zgx-port/SKILL.md`, `Makefile`, `Cargo.toml`, `out/demo.html` and one modified file), the mock script `script.json` (u24-kinds plus demo/hosts/spawn/ask/hold/slow turns), and these tools:
  - `popcap` (popcap equivalent: CGWindowListCreateImage per window of a pid, built for macOS 14);
  - `cgin` (real CGEvent click, drag and keys on my own window only, guarded by `topat`/`front.sh`);
  - `px.py` (pixel sampling);
  - `cap.sh` (pins my window at 5,40 1200x900 before a capture).

Launch configurations used (each a fresh engine on the same data):

1. `ZERON_MOCK_HTML_RENDER=pick`
2. `ZERON_MOCK_HTML_RENDER=<tall.html> ZERON_MOCK_HTML_HEIGHT=600`
3. `ZERON_MOCK_SCRIPT=script.json ZERON_ZGX_MOCK_TASKS=40`
4. Resume Pass 2: fresh data (Pass-1 data moved aside) with a seeded engine `ui-settings.json` and `ZERON_ZGX_MOCK_TASKS=1000`, once with the zgx persist store moved aside and once with `ZERON_ZGX_MIGRATE=1`; then the Pass-1 data restored with a picture seeded into the persist store.
5. Resume Pass 3: `ZERON_ZGX_ENGINE_BIN=target/zgx-dev61/zeron-engine` (did not take, see U23-M11).

This report was updated in place after two resumes at lower load (about 10 to 60, one spike past 260). Every result, in full, is in the scratch folder's `notes.md`.

Conditions that shaped the run (say plainly):

- **Machine load 130 to 710** (load average) for the whole session, from code agents' rustc builds. Every number below carries its load.
- **Dev 81 stopped answering the driver** for 30 s to more than 3 min several times while in the background (`did not answer within 30 s`). A `sample` showed its main thread runnable at `__CFRunLoopDoTimer` with 0 % CPU, and the inspect thread spent 810 of 1505 samples in `pthread_create`. It answered again at once when brought to the front. gpui Dev 89 kept answering in about 0.1 s throughout. I could not tell App Nap from scheduler starvation.
- **Something outside my scripts kept moving and resizing my zgx window**, for example to 610,74 897x903, 701,74 806x903 and 404,74 806x714, every few seconds. I never found the source: no osascript of mine was running and Loop.app is installed. Every capture and real click therefore re-pins the window first and checks the frame. 806 is also zgx's minimum width, so a 700-wide window was not reachable.
- **Synthetic CGEvent wheel events never reached Dev 81** in the first session, whether over a page or over the transcript. Clicks, drags and keys did. On the resume, at low load, the wheel did reach it (U26-M4, U26-M7); U23-M2 and U23-M10 stay HAND for feel, not for injectability.
- **`zeron app tree` lists only 200 nodes by default.** Some early "not found" readings came from that limit. I re-checked them with `budget` and corrected them; U26-M3 is the case that flipped.
- The driver's Cmd-C and Copy items wrote to the real clipboard (pasteboard).
- The Lead reported the disk nearly full (699 MB) for a while. No launch, build, test or shot of mine failed for space; every NOT RUN below has another reason.

## U23 html_render, html_open, option picks

| Item | Verdict | Evidence |
|---|---|---|
| U23-M1 | FAIL (colour) | Layout matches: globe 12, title 12 muted, expand 22 with a 14 glyph, page 6 under the header. Shots `u23m1-card-{dark,light}-{zgx,gpui}.png`. The page background is clear on the thread in both apps (dark zgx 14,14,16 = transcript, gpui 13 = 13; light zgx 251,251,252 = transcript, gpui 255). Switching the theme with the card shown restyles it in place and keeps the picks. **`--card` in dark: zgx 28,28,30 against gpui 17,17,17 (+11, past U10's 8-level "milky" line).** Light: 254 against 255. |
| U23-M2 | PASS (wheel HAND) | The pick page reports its height: frame 147. A page of `body{height:1400px}` with `height: 600`: frame 600. Wheel handoff is HAND (synthetic wheel never reached the Dev). |
| U23-M3 | NOT RUN | The mock cannot make a `url` card. The knob takes html, `path:` or `pick` only. Script mode never calls `zeron mcp`, and the engine binds `htmlRender` only to a live run's own tool call (`crates/engine/src/sessions.rs` `bind_html_renders`), so a scripted toolCall gets no page. |
| U23-M4 | FAIL | Shots `u23m4-sheet-dark-{zgx,gpui}.png`, `u23m13-sheet-light-zgx.png`, `u23m13-sheet-sent.png`. **The sheet is see-through:** transcript text reads crisply through the sheet and through its Source text. gpui's sheet is frosted (blurred) and sits inside the conversation pane. **Placement** at 1200x900: sides 24 (correct), top 71 and bottom 71 (centred) against the spec's 46 and 96. Live, Source, Close, Escape and a real click outside all work. Save .html opens an NSSavePanel on `~/Documents`; the saved file is 1489 bytes, the agent's page with no script or nonce. Minor: after Source, then Close and reopen, the Live tab reads focused but the body still shows Source until Live is pressed again. "Open in browser" applies to url pages only (see M3). |
| U23-M5 | PASS | Tray of 3 slots, 204x28, gap 6. A2 fills; B1 then B2 swaps; a second click on a picked option unpicks it. Fill light 232,227,243, edge 181,166,216. Low-load rerun: a real click on B2 drew 57 frames over 2.5 s, p50 4.7 ms, max 12.4 ms (load 11); 10 s idle after: 0. No flight (decided default). Reduced motion not run. |
| U23-M6 | PASS | Card reads "Demo page · Website · out/demo.html". The chooser offers Zeron, Default browser, Reveal in Finder and Copy path. Copy path puts the absolute path on the clipboard. Zeron opens a `demo.html` panel tab. With the file moved away, the card reads "Website · no longer on disk" and Open in is disabled. Default browser cannot be checked on a Dev (`ZERON_ZGX_NO_BROWSER=1`). gpui's per-app list was not compared. Shot `u23m6-chooser-zgx.png`. |
| U23-M7 | HAND | The console steps need Web Inspector on the zgx page; I had no way to reach it. Real-input parts pass: a real click on A2 lands; Tab then Space inside the page lands A1. `cargo test --bin zeron-zgx a_pages_own_script`: 1 passed (node present). |
| U23-M8 | PASS | At the narrowest window (806, zgx's minimum), tray slots are 112 wide with codes only, and the inline options stay in two columns. |
| U23-M9 | PASS | `zeron-ui` builds (the Dev 89 launch compiled it). `cargo test -p zeron-ui --lib html_ -- --test-threads=1`: 23 passed. gpui's card shown in `u23m1-card-*-gpui.png`. |
| U23-M10 | HAND | Scroll feel and context menu are HAND (wheel not injectable). Measured: 10 s idle with an animating page shown, 0 frames (load 291). Typing into the page's field goes to the page and the composer stays empty (my injector garbled the first letters, a tooling artefact). |
| U23-M11 | NOT RUN | Relaunching Dev 81 with `ZERON_ZGX_ENGINE_BIN=target/zgx-dev61/zeron-engine` still ran `target/zgx-dev81/zeron-engine` (engine.lock pid's command): the Dev launcher starts its own engine copy. A mock agent cannot really call html_render either (script tool calls are display only). Needs a stale engine under the bundle and a real or MCP-driven html_render call. |
| U23-M12 | NOT RUN (code lane) | Zgx core change; a code lane owns it. Main today: a page's script cannot forge picks (M7 test passes, and synthetic clicks are refused). |
| U23-M13 | PASS | A1 picked in the sheet: the tray and the inline A1 tick; the inline card is 147 tall before and after. Theme switched to Light with the sheet closed: the sheet reopens light. A and B sent: sheet and inline read "2/3 sent", with A and B locked. |

## U24 rest of the transcript

| Item | Verdict | Evidence |
|---|---|---|
| U24-M1 | PASS | `gh pr view 1157` is OPEN ("wide tables and visuals use the page's room"). It touches `ds/markdown` (tables as a grid, code blocks through `ds/wide`), `ds/visual`, `ds/reply_picture` (pictures follow the conversation measure), `ds/transcript` (`wide` provide on replies), `ds/activity` (`wide = false`), `ds/rail`, `ds/tokens` and a new `ds/wide`. Effect on U24's areas: file links, tool-row labels and glyphs, question, error and secret chips, Claude cards and scroll anchoring need nothing. The one overlap: tool pictures size as reply pictures, so `ds/reply_picture`'s new measure changes them (`src/chat/tool_images.rs` needs nothing). |
| U24-M2 | FAIL (colour) | Shots `u24m2-{question,secret,error}-dark-{zgx,gpui}.png`. **Error tile:** zgx is neutral 28,28,30 with a red edge; gpui is a red wash 35,24,23 with no edge and red body text. **Question chip:** zgx fill 28,28,30 with edge 23,23,25, so the edge is darker than the fill and reads as no outline; gpui fill 24 (ink 0.045), hairline 42. **Secret card fill:** zgx 28 against gpui 24. **Save securely (disabled):** zgx grey 122 against gpui's dimmed accent 81,74,131. Enabled not sampled. **Secret placeholder:** zgx shows bullets where gpui shows "tskey-auth-…", and zgx's URL in the question text is not a link. Light theme not shot. |
| U24-M3 | PASS | Code spans `src/parse.rs:3` and `notes.md` become links (with the arrow) once the reply settles; `src/missing.rs` stays code. A click opens Files at Ln 3. Not run: Cmd-click, sampling the arrow ink and the well, Makefile (not in the script). |
| U24-M4 | PASS (differences named) | Shots `u24m4-tools-dark-{zgx,gpui}.png`. Skill ink 193,181,250 in both. Clicking zgx-port opens SKILL.md in the panel, shell.png opens the picture, the group stays open. Same glyph family. Differences: gpui shows the file name as a chip with a file-type glyph and chevron, zgx as plain mono text; verbs differ (gpui "MCP zeron · device / Tool Wait for agents / Skill zgx-port / Todo 1/3 done", zgx "Used zeron.device / Waited for agents / Used zgx-port / Updated the plan 1/3 done"); neither names the device action. |
| U24-M5 | PASS (behaviour) | "2 questions" with two lines; a long typed answer truncates first ("Scope → “Only the…" at 806 + panel), header and "Reviewer → Claude" stay whole. 700 wide and 6 panes are below zgx's 806 minimum. Light shots `u24m5-*-light-{zgx,gpui}.png`: the light tones repeat M2's split (error zgx white + red edge vs gpui red wash; secret card zgx 254 on 251 vs gpui 244 on 255). |
| U24-M6 | PASS | `tskey-test` then Save securely writes `data/secrets/<id>` (mode 0600, 10 bytes) and the row reads "Secret saved". A second secret, Declined, reads "Declined". Engine killed mid-ask: the Dev respawned its engine within seconds, the ask came back "Cancelled" (blue), and the turn went on ("Got it."). The "failure in warning" state cannot be reached on a Dev that respawns its engine. |
| U24-M7 | NOT RUN | Needs a Claude Code chat signed in: Reina's call (kept NOT RUN by the Lead). |
| U24-M8 | PARTIAL | 10 s idle on the settled M2 chat: 0 (load 23). Found: after a panel toggle (Cmd+E or toggle_files) the transcript scrollbar binding (`ds/transcript.luau:2107`) redraws for 10 to 15 s: 32 frames in one pane, 53 to 81 in a split, then 0. The pending-card frames (mock has no Claude Code pending card) and the 2,000-row scroll against HEAD's build were not run. |
| U24-M9 | SUPERSEDED | `@` no longer offers threads (up138 settle: upstream completions lack them). |
| U24-M10 | PASS (difference named) | 6,000 characters pasted with Cmd+V become a "lorem…" chip in the draft. Sent, the chip is `Pasted text 1`, 155x56, against gpui's 28 pt pill. Pressing it opens the viewer, opaque, "1 line". Shot `u24m10-pasted-zgx.png`. |
| U24-M11 | FAIL | Tool picture drawn 534x345 at full width; gpui caps at 220 tall, 560 wide (shell.png 1728x1117 -> about 340x218). Missing file: zgx one line "gone.png couldn't be shown" against gpui's 293x220 "Image unavailable" tile. Lightbox opens in zgx. Shots `u24m11-{picture,missing}-dark-{zgx,gpui}.png`. See FAILs. |
| U24-M12 | PASS (judgment HAND) | Shift+Tab from the composer goes to Side chat, then the last reply's "Message actions" lane, then its link, then its tool row, then the prompt's lane. Whether two stops per message is too many doors is Reina's to judge. |
| U24-M13 | HAND | Reading-place feel; the wheel cannot be injected. |
| U24-M14 | PASS | A real drag from "The parser" past "parse.rs", then Cmd-C, puts "The parser is parse.rs and the n" on the clipboard. `pbpaste \| xxd \| grep -c 'e2 81 a0'` = 0. |
| U24-M15 | NOT RUN (code lane) | Zgx core change; a code lane owns it. Main today: `zeron app tree` prints `textbox "Secret" ="tskey-test"` in clear. |
| U24-M16 | FAIL | Split made by a real drag (two 440 panes). Right pane: secret saved (0600, "Secret saved"), Log in -> Settings > Providers, parse.rs glyph and Files at Ln 2. Side-chat lane: questions, links and Log in work, but a secret ask shows a plain "Question" chip and the lane composer's free-text field with "The Zeron app's own card takes this secret: it isn't typed here." so it cannot be saved (gpui's side chat shows Save securely). Also the narrow pane's pill row overlaps itself and the error tile. Shots `u24m16-lane-secret-light-{zgx,gpui}.png`, `u24m16-split-lane-light-zgx.png`. See FAILs. |

## U25 Phase 3 tools

| Item | Verdict | Evidence |
|---|---|---|
| U25-M1 | PASS | `cargo test --bin zeron-zgx zeron_v2_is_in_step` passes without bless (blessed at d189ddc). |
| U25-M2 | FAIL (colour) | Subagent tab "Explore the parser" shows a 7x7 Working dot while it runs and drops it when it ends. Dot ink zgx dark 167,167,169 / light 97,97,99 (grey) vs gpui 68,125,247 (blue). zgx draws a tile and bot glyph on every tab; gpui a brand mark. Shots `u25m2-tabs-{dark,light}-zgx.png`, `u25m2-tabs-dark-gpui.png`. See FAILs. |
| U25-M3 | FAIL | Picture seeded as wallpaper with Chat background on: it shows on a new chat, but on a chat (Hero, then Full) with a side chat open there is no artwork anywhere (transcript and side chat 14,14,16, `shell_art_showing` false, no blur bake asked). gpui not set up with the same picture. See FAILs. |
| U25-M4 | PASS (reflow shift named) | Cmd+E on a mid-scrolled chat: the read line moved 24 pt (one wrapped line above) on open and back on close; 98 frames over open and close, p50 5.7 ms, max 29.8 ms (load 27 to 82). Terminal tab takes keys with no click; vim --clean leaves insert on Esc and keeps the keys; Cmd+K and Cmd+J go to the app; shell history kept across a chat switch. 10 s idle with panel, Files tab and idle terminal: 0. After a panel toggle the rail binding draws for about 10 s (U24-M8). |
| U25-M5 | SUPERSEDED | U27b made Review a header button ("Review", no counts) with a findings block in the transcript and no Dismiss. The chip and card flow is gone. Settings > Code review shows "A pick in the Review button's menu…" (shot `u27-settings-code-review-dark-zgx.png`). |
| U25-M6 | NOT RUN (plan, code lane) | Plan item. |
| U25-M7 | PASS | The move landed: `crates/computer-host` exists on main and `cargo test -p zeron-computer-host` passed 169 twice. |
| U25-M8 | PASS | No upstream PR named. |
| U25-M20 | NOT RUN | zgx registers no desktop host (M22), so the engine never asks consent from it; the fixture fallback needs a snapshot hook added in code (proof only). |
| U25-M21 | FAIL | Code review page matches gpui's rows; reviewer set to Claude Code / Opus 5.5 / High writes `harness-prefs.json` review, set back to Mock; no review run. Computer use page shows only "Couldn't read Computer use's settings / failed / Try again" in both themes, so Computer control cannot be flipped or carried across a relaunch. See FAILs. |
| U25-M22 | NOT RUN (plan, code lane) | Plan item. |
| U25-M23 | NOT RUN (plan, code lane) | Plan item. |
| U25-M24 | PASS | `zeron-ui` compiles (Dev 89 build). `zeron-computer-host` tests: 169 passed on both runs. `apps/zgx` release build OK. Aligning the 12 lock versions is Reina's decision. |
| U25-M25 | PASS | Nothing to bless; the in-step test passes. |

## U26 Inbox and trimmed Tasks

| Item | Verdict | Evidence |
|---|---|---|
| U26-M1 | FAIL | zgx dark shots `u26m1-{tasks,board,card,inbox,capture}-dark-zgx.png` (40 mock tasks). **The quick capture card is see-through:** transcript text reads through it, the same frosted-overlay class as U23-M4. Mockup comparison and light theme not run. |
| U26-M2 | FAIL (colour) | gpui seeded with three tasks through its add row. Dark 1200x900 only (1400 refused, light and 1100x800 not shot). Working dot zgx grey 153 vs gpui blue 68,125,247 (same cause as U25-M2); Needs you yellow 243,206,73 vs lavender 166,179,249; hover wash 26 on 14 vs 40 on 13; ring 108 vs 133; board card lighter than its column with no edge (39 on 26) vs gpui darker and edged (17 on 23, edge 36). Inbox rows one line without tiles or times. Shots `u26-{tasks,board,inbox}-{zgx,gpui}-dark.png`. |
| U26-M3 | PASS | In a chat with "my draft", Cmd+Option+N opens the capture with `#quick-capture-input` focused; Escape returns the keys to the composer. Low-load timing with a real key: the capture is drawn in the frame holding the key, 20.0 ms first open, 5.0 and 6.6 ms repeats (load 11 to 58). |
| U26-M4 | PASS (zgx side) | Fresh data with 1000 mock tasks. Once seeding stopped: 10 s idle on Tasks 0, board 0, Inbox 0. Wheel scroll to task 999 and back: 158 frames, p50 4.12 ms, p95 7.47, max 9.38 (load about 7). Step 3, gpui at 1000 tasks, not run (no seeding in gpui). |
| U26-M5 | HAND | Feel of the card slide and backdrop press. The task card itself looked opaque. |
| U26-M6 | FAIL | NSOpenPanel picks two PNGs and a JPG (notes.txt greyed); thumbs on card and row; lightbox "1 of 3" with Next/Previous; Remove × drops one. A broken picture uploads, its thumb is a blank tile with no glyph, and the lightbox says "couldn't be shown / Its file has gone." though the file is there. Board thumbs and the failed-upload toast not reached. See FAILs. |
| U26-M7 | FAIL | On the card with the agent set to Mock 1: Start makes a mock chat, the card shows "Ready for you", Open thread and Unassign, the window stays on Tasks; Thread + `@Mock one` + Send task delivers "Port the sidebar fold 2"; Link only links Kinds without sending; Unassign unlinks. Fails: the card's agent defaulted to GPT-6.1-Sol (Codex) with no picker, and the List and board stopped following the engine mid-session (adds and a Mark as done changed only the count until a relaunch). See FAILs. |
| U26-M8 | SUPERSEDED | `@` no longer offers tasks (up138 settle). |
| U26-M9 | PASS | In-step test passes. |
| U26-M10 | PASS (difference named) | A real press in the title bar's empty area right of the tabs closes the card; a press in the sidebar's title-bar part does not. Due (Today), Project (proj) and the ⋯ menu (Mark as done), each a real popup, keep the card open. A sidebar row press closes it and opens the chat. |
| U26-M11 | PARTIAL | 13 PNGs onto a task holding 3: it keeps 12 and shows the warning toast "A task or step holds up to 12 images." for 7 s (`u26-toast-images-zgx-dark.png`). Light shot not taken. The engine-refusal toast needs a project on a second device; the Dev has none. |

## U27 remaining pages

| Item | Verdict | Evidence |
|---|---|---|
| U27-M1 | PASS (differences named) | 1200 only (760 is below zgx's 806). Chat: same sections and summary; Follow-up is a select (gpui Queue|Steer segmented), "Stop agent with Escape" vs "Stop active agent with Escape". General: zgx rows Language, Close the panel with its last tab, Session switcher, Predictions, Privacy, Git; gpui adds Model picker and Power rows. Card fill dark zgx 22 on 14 vs gpui 16 on 6; light zgx card lighter than the page, gpui darker. Shots `u27-{general,chat}-{dark,light}-{zgx,gpui}.png`. |
| U27-M2 | PASS (sound HAND) | Capture on shows "Listening: press ⌃⌥Space to snap"; Destination to Last session shows the reset glyph and enables Restore defaults, which returns every default and disables itself. Differences: default key ⌃⌥Space vs gpui ⌘+⌘, Destination select vs segmented, gpui's Quick capture to Tasks section missing, zgx adds Permissions. Preview's sound is HAND. |
| U27-M3 | PASS (differences named) | No hero art (gpui has the isometric wires); "50 of 51 tools on PARTIAL" vs gpui "49 of 51 tools on". delegate_task off makes task_status and task_cancel read "Off while delegate_task is off", on clears it; their switches stay drawn checked meanwhile. Restored. |
| U27-M4 | FAIL | Classifier Jev Paste key with a clipboard key: "Something went wrong."; the engine returns "Keychain write timed out" because the Dev engine's sandbox HOME has no login keychain, and macOS raised five "Keychain Not Found" dialogs offering Reset To Defaults (all cancelled). Nothing saved. See FAILs. |
| U27-M5 | PARTIAL | zgx: Show predictions on gives Predict with Agent|Custom API and "Agent model: Session agent"; Custom API gives Base URL and Model, "No key. Local servers like Ollama need none."; turned off again (`u27m5-predictions-{agent,custom}-dark-zgx.png`). gpui's predictions rows not shot. |
| U27-M6 | HAND | Needs focus moved to another app. |
| U27-M7 | PARTIAL | Fresh data with the spec's ui-settings.json and an empty zgx persist store: every page showed defaults, also with `ZERON_ZGX_MIGRATE=1` (no migration log line, no marker). Both are by design on this Dev: `scripts/run-zgx-dev.sh:23` builds zgx `--release` without the `beta` feature (`Build::Development`), `apps/zgx/src/main.rs:515` runs carried_settings only on `Build::Beta`, and `ZERON_ZGX_MIGRATE` is read only in debug builds (`src/dev.rs:35`). Needs a Beta-feature Dev (or a debug one for the migrate switch). |
| U27-M8 | PASS (observation) | Suites are the Lead's (M138-M12). The Settings tab list is 1132 tall in a 731 view, so Archived and About need a scroll. |
| U27-M9 | PASS (differences named) | Themes > Dracula Use: "In use · Built in · Dark only", Appearance shows Dracula and its thumb (40,42,53). Restored Zeron. Differences: scheme cards small inside a Mode card vs gpui's big tiles; one Theme select vs Light/Dark theme selects; round accent dots vs rounded squares; ring dark 142,120,172 vs gpui 136,125,238. |
| U27-M10 | FAIL | Import theme > Browse… picks `~/Downloads/Harbor Night.json`, but Analyze theme does nothing: the Dev's log has `screens/themes/page.luau:172: attempt to modify a readonly table`. Import, Reload, last known good, Reveal, Review mapping and Duplicate are unreachable. See FAILs. |
| U27-M11 | PASS (differences named) | Worker to Codex adds Model and Reasoning and "No quota data…" lines matching the engine's PreviewRoutes; reset to Off. gpui lays roles out as a table, zgx stacks rows; the out-of-quota select truncates at 1200 ("Native sub-agent (Recommende…"). |
| U27-M12 | PASS | Providers > "Auto-resume after usage limits" was on; off writes `resume-schedule.json` autoResume false; quit and relaunch: still off; set back on (true). |
| U27-M13 | NOT RUN | Reina only. |
| U27-M14 | HAND | Reina's call. |
| U27-M15 | PASS (differences named) | Real keys. Cmd+K, "tidy", Esc, then a letter lands in the composer. Cmd+K then Cmd+2: Sessions scope, window stays; closed, Cmd+2 jumps to the second session. Cmd+, twice: Settings and back. Ctrl+Tab: switcher, Ctrl release commits. Rebinds: New chat ⇧⌘Y shows in the palette row, Search ⇧⌘O moves the field cap; both reset. Differences: Cmd+U with no folder gives a sticky danger toast (gpui opens a folder chooser); Cmd+W closes panel tab then session tabs (gpui closes panes only). Not observable: the sidebar row getting the keys after Esc. HAND: Cmd+; (the synthetic key did nothing in either app; the command works). |
| U27-M16 | HAND | Needs a real drag. |
| U27-M17 | NOT RUN (code lane) | App menu items are a code lane's. Main today: the zgx `ui.command` list puts only Find under Edit. Undo to Select All are not Zeron commands. |
| U27-M18 | PASS (differences named) | "follow" gives In Settings > "Follow-up behavior" with "Chat · Composer"; Enter opens Settings > Chat with the row lit (235 on 253 at 0.25 s, gone by 3 s). Shots `shots/u27c-palette-{zgx,gpui}-{dark,light}.png`. Samples: zgx cap fill 44 (light 233), hint ink 125 (light 139); gpui has no Settings scope ("No results") and a bare "⌘K" cap, ink 83 on 13 (light 163 on 229). |
| U27-M19 | NOT RUN | Optional in Pass 2; not reached. |
| U27-M20 | PASS (differences named) | Line and range (real drag of the +) comments each make a card; the composer shows one "2 comments" pill (gpui the same), list popover with previews; Edit and Remove work. zgx card: no wash, hairlines, accent bar on the lines, location chip on a fill, actions 24 pt on a chip fill; gpui: wash band (242 / 25), chip without fill, bare 16 pt actions. Shots `shots/u27e-card-{zgx,gpui}-{light,dark}.png`. Side-pane shot and gpui range/Edit not run. |
| U27-M21 | NOT RUN | Needs gh signed in as Reina and Wi-Fi turned off by hand (kept NOT RUN by the Lead). |
| U27-M22 | NOT RUN | GitHub writes: Reina only. |
| U27-M23 | PASS (differences named) | Scratch proj: Cmd+Enter commit -> toast "Committed 05bfcc0 to main"; New branch -> "Created zgx-proof and checked it out."; branch menu -> "Checked out main."; untracked Discard -> "Delete notes-tmp.txt? / It is untracked, so this can't be undone." and Delete. gpui shows "Committed cead414 to main" as an inline line under its commit box, not a toast. |
| U27-M24 | NOT RUN | Needs a pull request in the Code tab (GitHub plugin with real or mock gh); not set up here. |
| U27-M25 | PASS (differences named) | Headline glyphs 351 x 22 cap (30 px) in both, zgx 3.5 pt lower and right of gpui; ink zgx 237 dark / 27 light vs gpui 232 / 48. Line foot to composer 46. A long draft grows the composer and the headline stays; sending removes it. Idle 10 s: 20 frames of caret blink while the composer is focused, 0 after focus moves. Shots `shots/u27f-headline-{zgx,gpui}-{dark,light}.png`. Wallpaper and zh-Hans not run. |
| U27-M26 | SUPERSEDED | Project chip and list dropped for upstream's place line (up138 option A). |
| U27-M27 | FAIL | (d) With Chat background on, sending from a new chat removes the hero but no chat layer comes (same defect as U25-M3); 125 frames, p50 2.38 ms, max 34.47 ms. (c) inset band at x 600 sampled (98,79,57 / 170,135,95 / 179,142,102). (e) the first drawn frame after a cold launch carries the art writes and the first shot shows the picture. (a) ASCII and (b) Frost not run; gpui not set up with the picture. |
| U27-M28 | FAIL | Tile glyph drawn in the text colour instead of #7f22fe / #c4b4ff; the dialog's "Try now" label is invisible (label colour = fill in both themes); switching agents draws 1 to 2 frames, no 150 ms fade. Passing: badges, path, rendered SKILL.md, Copy Markdown (19201 bytes, toast), Reveal in Finder, Uninstall of a scratch skill in the sandbox HOME (to its .Trash, 8 -> 7), Try now (Codex draft `$imagegen`, not sent), Escape order. Counts cannot match gpui (sandbox HOME). See FAILs. |
| U27-M29 | FAIL (axis) | Dev 81 reads the sandbox HOME's logs, so zgx shows $0 / 0 sessions and gpui real data; rows, dots and steps cannot be compared here. Found: Tokens retitles the chart but the axis keeps "$0". zgx has no Plan limits section. See FAILs. |
| U27-M30 | NOT RUN | Real usage probe: Reina only. |
| U27-M31 | FAIL (copy) | `shell.check_updates` sits in the Application menu (code lane for app menu items). On the dead-edge Dev the dialog opens straight to **"Couldn't update / Something went wrong. Try again in a moment."** with Close and Try again. A failed check is worded as a failed update, and no "Checking for updates…" state was seen. Shot `u27m31-check-updates-zgx.png`. |
| U27-M32 | FAIL | Up to date and Checking states shown; a check against the dead edge ends "Couldn't update / Something went wrong. Try again in a moment." instead of a Couldn't check state, the cause of U27-M31. gpui: "Up to date." folded into its Version row. Available state not reachable (no dev feed). Shots `shots/u27g-update-{checking,result}-{zgx,gpui}-dark.png`. |
| U27-M33 | NOT RUN | Needs a two-device account. |
| U27-M34 | PASS | "Copy error" is 20 pt at the header's end, tooltip "Copy message", and copies the exact message. gpui's copy glyph sits at the tile's top right; gpui's Log in sits under the body, zgx's in the header. Shots `u24m2-error-dark-{zgx,gpui}.png`. |
| U27-M35 | NOT RUN | `open zeron://` would go to Reina's installed app, not Dev 81. |
| U27-M36 | PASS | `[hosts](file:///etc/hosts)` opens a panel tab "hosts" with "Read-only: outside this chat's folder." (shot `u27m36-hosts-readonly-zgx.png`). A bare `/etc/hosts` is not a link in either app (the no-dot rule, same as gpui `workspace_links.rs:381`). Typing and Cmd+S not checked. |
| U27-M37 | HAND | Needs another app in front. |
| U27-M38 | PARTIAL | `zgx check ui` exits 3: luau-lsp is not installed on this Mac. Cold sweep on the release Dev: panel, every Settings page, Skills, model picker right after launch, no time-budget line in launch.log. 10 s idle from 3 s after launch: 19 frames (17 small binding frames at display rate, then model catalogs arriving), not 0; to repeat with the idle window started after the catalogs settle. |
| U27-M40 | NOT RUN | Needs the GitHub plugin on a project with pull requests (mock gh); not set up here. |
| U27-M41 | NOT RUN | Needs this tree's ui/ on an old host app built before part 1b; an old engine binary is not an old host, and Dev 60/61 are Reina's. |
| U27-M42 | NOT RUN | `zeron://` goes to Reina's app. |

Totals (95 items): PASS 38, FAIL 19, PARTIAL 5, NOT RUN 21, HAND 8, SUPERSEDED 4.

## FAILs in detail

1. **U23-M4: html sheet is see-through and centred.**
   - Seen: transcript text crisp through the sheet in both themes, Source text drawn over transcript text.
   - Likely cause: `apps/zgx/ui/ds/html_card.luau:302` gives the `ui.modal` `bg = "$surface.overlay"`, which on the frosted surface (`material.frosted` true by default) is a tint meant to sit over a blur. The sheet has no frosted wrapper (memory: "surface_bg alone is see-through on frost; wrap"). gpui blurs.
   - The missing blur is not a capture artefact: the same popcap method shows gpui's sheet blurred.
   - Smallest fix: wrap the sheet in the design system's frosted material, as the menus do, or use a solid token (`zeron.menu.solid`) when frosted is on.
   - Placement: `ui.modal` centres (71/71); offset it to 46 top / 96 bottom, or keep the centring and record it as a default.
   - Also: reset the Live/Source view on reopen.
2. **U26-M1: quick capture card is see-through**, the same class as U23-M4 (`screens/tasks/capture.luau`'s card on `surface.overlay` without a frosted wrapper). Same fix.
3. **U23-M1: page `--card` 28,28,30 against gpui 17 in dark** (+11). `ds/html_card.luau:74` maps `surface_card = hex("surface.raised")`. Map the page's `--card` to a token near gpui's ink 0.015 on the background (for example `surface.sunken` or the transcript background plus a small step), or record it.
4. **U24-M2: transcript chips' tones differ from gpui.**
   - Error tile: neutral fill with red edge against gpui's red wash, no edge, red body. Fix: the tile fill to the danger wash token at gpui's alpha, drop the edge.
   - Question chip: its edge is darker than its fill (23 on 28), so it vanishes. Fix: use `$border` (as gpui's hairline 0.08), and bring the fill down to ink 0.045 (24).
   - Secret field placeholder renders as bullets: `apps/zgx/ui/ds/transcript_rows.luau:505-511` gives the `TextField` `password = true` with `placeholder = … or s("secret.placeholder")`, and the password field masks its placeholder too (zgx `TextField`). Fix: draw the placeholder unmasked when the value is empty (in the design system's password field, or a placeholder text node beside it).
   - Disabled Save securely: tie it to `$zeron.primary.bg` dimmed, not grey.
5. **U27-M31 and U27-M32: a failed check reads "Couldn't update / Something went wrong".** Cause: `apps/zgx/ui/screens/settings/about.luau:199-200` and `:231-232` map `doing == "failed"` to `couldnt_update` + `failed_line` whatever failed. A check that fails against an unreachable feed (dead edge, not offline) lands there; M32 saw it on the Settings page too (Checking, then within 1.5 s "Couldn't update"). Fix: keep the operation that failed and, for a check, show `couldnt_check` with `unreachable_line` (both already in `ui/locales/en.json` 2482 and nearby).
6. **U24-M11: tool pictures drawn at reply size.** zgx draws shell.png 534x345 at full width; gpui caps tool images at 220 tall and 560 wide (`crates/ui/src/transcript.rs:3360-3361`, `TOOL_IMAGE_HEIGHT`, `MAX_WIDTH`). Cause: `apps/zgx/ui/ds/activity.luau:433-458` `tool_pictures` uses `ReplyPicture.Single`, the reply's measure. Fix: a tool-picture size (220 tall, 560 wide) for that call. Also the missing-file case is one line in zgx, a 293x220 "Image unavailable" tile in gpui.
7. **U24-M16: a secret asked in a side-chat lane cannot be saved.** The lane shows a plain "Question" chip and its composer reads "The Zeron app's own card takes this secret: it isn't typed here." (`apps/zgx/ui/ds/composer_ask.luau:227`, `secret_elsewhere`), but no secret card is drawn in the lane (`ds/transcript.luau:815` Rows.Secret is not reached for the lane's reply, though `lane_tab.luau:1479` passes `on_secret`). gpui's side chat shows Save securely. Cause not pinned past that. Also: in a 440-wide split pane the pill row overlaps itself and the error tile.
8. **U25-M2 and U26-M2: the Working colour is grey.** Tab dot (dark 167, light 97) and the board's Working column dot (153) against gpui's blue 68,125,247. Cause: `screens/panel/init.luau:1057` and the board use `$zeron.status.working`, and `ds/tokens.luau:396` sets `working = "{info}"`, which the default theme draws grey. Fix: point `working` at the theme's blue. U26-M2 also names Needs you yellow 243,206,73 against gpui's lavender 166,179,249 and a lighter, edgeless board card (39 on 26) against gpui's darker edged card (17 on 23, edge 36).
9. **U25-M21: Computer use page is only "failed".** zgx Settings > Computer use shows "Couldn't read Computer use's settings / failed / Try again" in both themes. Cause: the Dev engine has no ComputerRuntime (`crates/engine/src/rpc.rs:1670` `computer()` returns "computer use unavailable", since zgx registers no desktop host, U25-M22), and `apps/zgx/src/settings.rs:441` `engine::outcome` reduces it to "failed". Fix: say what is missing ("needs this Mac's desktop host, not in this build yet"), or read and write the engine's settings without the runtime.
10. **U27-M4: Paste key on a Dev with a sandbox HOME raises keychain dialogs.** `screens/settings/lab.luau:156-167` paste_key, then `SetCompactionSettings {jevApiKey}` returns "Keychain write timed out"; macOS showed five "Keychain Not Found" dialogs with a highlighted "Reset To Defaults" (cancelled each). The UI says only "Something went wrong.". Fix: the engine's keychain account for a Dev should use the real login keychain path or a file store, and the UI should say "Couldn't save the key: no keychain". Warning for later proofs: never press Paste key on such a Dev.
11. **U27-M10: Analyze theme throws.** `apps/zgx/ui/screens/themes/page.luau:170-178` sets `f.path = add_path:peek()` on the state-owned analyze result: "attempt to modify a readonly table" (line 172). Fix: `local found = table.clone(f); found.path = add_path:peek()` and use `found`.
12. **U25-M3 and U27-M27(d): the chat background never draws on a chat.** With a picture as wallpaper and Chat background on (Hero or Full), a new chat shows the art, but an open chat, its side chat, and a chat just sent from the new chat show none: transcript 14,14,16, `screens/shell/art.luau::shell_art_showing` false, `shell_art_baked` never asked. `screens/shell/frame.luau` handles "full" in `layer_height` and `faded`, so the gate is upstream of it (not pinned). gpui not set up with the same picture.
13. **U26-M6: a broken picture is called gone.** A 16-byte file named bad.png uploads; its thumb is a blank tile with no gallery glyph, and the lightbox reads "14b49fd0-bad.png couldn't be shown / Its file has gone." although the file is there. The spec's line is "This image could not be loaded". Fix: tell an undecodable file from a missing one and draw the glyph on the thumb.
14. **U26-M7: task card defaults and a stale list.**
    - The card's "Hand it to" agent is plain text showing the new-chat model, which Skills' Try now had left at GPT-6.1-Sol (Codex). Start would have run a real model; the engine had no child process, and I set Mock 1 first. Fix: a picker on the card, or at least show the harness.
    - Mid-session the List and board stopped following the engine: two adds and a ⋯ > Mark as done changed only the subtitle count (36 -> 38 -> 37) while rows and columns stayed; a relaunch showed them, and a fresh launch updates rows at once. Cause not pinned (first seen after a Try now and an engine-side Start).
15. **U27-M28: Skills page tile ink and Try now label.**
    - Tile glyph in the text colour (light 27, dark 237) instead of #7f22fe / #c4b4ff. Cause: `apps/zgx/ui/screens/skills/init.luau:44` passes `color = ink` to `ds.Icon`, whose Props (`ds/icon.luau`: name, size, glyph_stroke) have no color; the svg tints `currentColor`. Fix: set `color = ink` on the Tile's `ui.div`, as `init.luau:318` does.
    - "Try now" label invisible in both themes (label = fill). Cause: `init.luau:443-445` `bg = "$text.primary"`, `color = "$bg"`; "$bg" does not give the page colour. The only other use, `ds/transcript_threads.luau:806`, likely has the same defect. Fix: use the theme's page/surface token for the label.
    - No fade on an agent switch (1 to 2 frames): `init.luau:283` `enter` on `#skills-grid` runs only on mount and the grid keeps its id.
16. **U27-M29: Tokens axis keeps the dollar.** Show > Tokens retitles the chart "Daily processed tokens" and the headline to "0", but the axis still reads "$0". Cause: `apps/zgx/ui/screens/settings/usage.luau:352` builds each tick label with `metric:peek()` inside `ui.each` keyed by the tick value only. Fix: key by value and metric, or read `metric:get()` in a computed label.

## Named differences that are not FAILs

- `--card` light 254 against 255.
- Sent pasted chip 155x56 against gpui's 28 pt pill.
- zgx links code spans only after the reply settles; gpui links them while streaming (decided default).
- gpui's question options are filled rows; zgx's are plain (decided default).
- U27-M15: Cmd+U with no folder gives a sticky danger toast (duration 0) where gpui opens a folder chooser; Cmd+W closes the panel tab and then session tabs, gpui closes panes only.
- U27-M18: gpui's palette has no Settings scope and a bare "⌘K" cap.
- U27-M20: zgx comment card has no wash and 24 pt actions on a chip fill; gpui has a wash band and bare 16 pt actions.
- U27-M23: zgx Git notices are corner toasts titled "Git"; gpui writes one inline line under the commit box.
- U27-M25: headline 3.5 pt lower and right of gpui's, ink darker in light (27 against 48).
- U26-M10: a press in the sidebar's part of the title bar does not close the task card; the main part does.
- U25-M4: the read line moves 24 pt (one wrapped line) when the panel opens, back on close.
- Panel toggle: the transcript scrollbar binding redraws for 10 to 15 s afterwards (U24-M8).

## PARTIAL list (what is missing)

- **U24-M8:** pending-card frames (mock has no Claude Code pending card) and a 2,000-row scroll against HEAD's build.
- **U26-M11:** the Light toast shot and the engine-refusal toast (needs a project on a second device).
- **U27-M5:** gpui's predictions rows.
- **U27-M7:** a Beta-feature Dev: carried settings run only on `Build::Beta` (`apps/zgx/src/main.rs:515`), and `ZERON_ZGX_MIGRATE` is read only by debug builds; Dev 81 is a release `Build::Development`.
- **U27-M38:** luau-lsp for `zgx check ui`, and a repeat of the idle window once the model catalogs settle (19 frames in the first 10 s from 3 s after launch).

## NOT RUN list (reason)

- **Kept NOT RUN by the Lead, with reasons:**
  - U25-M20: zgx registers no desktop host (M22); the fixture fallback needs a code hook.
  - U27-M24: needs a pull request in the Code tab (GitHub plugin, real or mock gh).
  - U27-M40: needs the GitHub plugin on a project with pull requests.
  - U27-M21: gh signed in as Reina and Wi-Fi off by hand.
  - U27-M22: GitHub writes, Reina only.
  - U27-M30: real usage probe, Reina only.
  - U27-M33: needs a two-device account.
  - U27-M35, U27-M42: `zeron://` goes to Reina's installed app.
  - U24-M7: needs a Claude Code chat signed in.
  - U24-M15, U23-M12: zgx core changes a code lane owns.
- **Pass 3, not runnable here:**
  - U27-M41: needs this tree's ui/ on an old host app (before part 1b); an old engine binary is not an old host, and Dev 60/61 are Reina's.
  - U23-M11: `ZERON_ZGX_ENGINE_BIN=target/zgx-dev61/zeron-engine` did not take (the Dev launcher started `target/zgx-dev81/zeron-engine`), and a mock agent cannot really call html_render.
- **Optional, not reached:** U27-M19.
- **Mock cannot produce it:** U23-M3.
- **Code lane owns it:** U25-M6, M22, M23, U27-M17.
- **Reina only:** U27-M13.

## HAND list (what to try)

- **U23-M2 wheel:** over a 1400-tall page in a 600 frame, wheel to its end and keep going. Does the transcript take the scroll?
- **U23-M7:** Web Inspector on Dev 81's page: the forged click, `postMessage`, the two nonce-stealing routes, `let JSON = {}`.
- **U23-M10:** scroll, select, use the context menu and type in a page, compared with gpui.
- **U24-M12:** judge whether two Tab stops per message is too many.
- **U24-M13:** reading place while an ask and an image land above.
- **U26-M5:** open and close the task card ten times by click, Escape and backdrop.
- **U27-M2:** Appshots Preview's sound.
- **U27-M6:** pause animations with another app focused.
- **U27-M14:** whether zgx should have the automatic update switch.
- **U27-M15:** Cmd+; on a browser tab with a real keyboard (the synthetic key did nothing in either app; the command opens the side chat).
- **U27-M16:** a palette drag onto a composer, a split edge and empty space.
- **U27-M37:** a toast while another app is in front for 6 s.

## Other findings

- Dev 81 stalls in the background under load (above). Worth a look before the cutover: an app that stops answering for minutes while not frontmost.
- Expanding the html sheet was the first action that hung Dev 81 for minutes. It came back once brought to the front.
- Resume conditions: load fell to about 10 and the wheel reached Dev 81 this time; at one point load rose past 260 (another process) and two batches ran under it (noted in their rows). Twice `loginwindow` was the frontmost process, and the outside window mover kept resizing the zgx window to 806x903; keys were sent only after a verified frontmost check.
- Popups (menus, pickers) are separate windows: `winsize.sh` pins "window 1", which can be the popup, and moved some popups to 5,40. `cap.sh` now captures the layer-0 window.
- A Codex new-chat default can leak from Skills' Try now into the task card's Start (U26-M7); any later proof should set the new-chat model to Mock first.

## Folders and files left behind

- `target/zgx-dev81`:
  - `data`: the Pass-1 data, restored in place after Pass 2.
  - `data.p5pass2`: the Pass-2 fresh data (1000 mock tasks, seeded `ui-settings.json`).
  - `home/Library/Application Support/zeron-zgx/script-state.p5pass2`: the zgx persist store made by the Pass-2 launches; the original store is back at `script-state`.
  - `p5-seeded-wallpaper/`: the four wallpaper persist files I seeded, taken back out of the store.
  - `home/.Trash/zgx-scratch`: the scratch skill uninstalled in U27-M28 (made in the sandbox HOME, not Reina's `~/.claude`).
- `target/macos-dev89` (gpui Dev 89 bundle and data): three seeded tasks, theme set back to Dark.
- Both apps and both engines are quit.
- The scratch folder above: `proj` (now with commits 05bfcc0 and cead414, branch zgx-proof, and 4 more lines in `src/parse.rs`), `notes.md` (every result in full), test images `im3`, `im13`, `imbad`, `wp/harbor.png`, captures and helpers.
- **`~/Documents/Khung app.html`**: U23-M4's Save .html went to the real `~/Documents`. The guard blocked moving it; delete it by hand.
- **`~/Downloads/Harbor Night.json`**: U27-M10's theme copy.
- Shots added this resume: `shots/u27c-palette-*`, `u27e-card-*`, `u27f-{headline,skills,skills-dialog,usage}-*`, `u27g-update-*`, `u26-{tasks,board,inbox}-*`, `u26-toast-images-zgx-dark.png`. `u27f-usage-gpui-dark.png` shows Reina's account emails and spend.
- The clipboard holds SKILL.md of imagegen (U27-M28's Copy Markdown).
