# U23 report: 2i html_render, html_open and option picks

Base: HEAD `ebb810c` (U22 committed). Cloud, Linux, branch as checked out. Working tree only, nothing committed, no push, no zgx fork change. Mock only: no real model ran, no Haiku or Luna, no sign-in.

## What was built

| Area | What changed | Proven by | Layer |
|---|---|---|---|
| Shared page host | The gpui-free part of `crates/ui/src/html_render.rs` moved to `crates/proto/src/html_render.rs`: `Rgba` (with `#rrggbb[aa]`), `PageTheme` (the roles both apps name), `css_color`, the font stacks, `theme_variables`, `theme_css`, `EDGE_SCRIPT`, `ACTIVITY_SCRIPT`, `attributes_script`, `retheme_script` and `themed_page` (the bootstrap at the start of `<head>`, plus an `extra` script). The height rules were already there. `crates/ui/src/html_render.rs` is now a thin adapter: `page_theme(&Theme)` maps gpui's `Hsla` roles to `PageTheme`, and each old function calls the shared one (same signatures, same callers). The html_open target parse (`is_html_path`, `HtmlTarget`, `html_link_targets`, `read_title`, `title_from_html`, `MAX_OPEN_CARDS`) moved too; `crates/ui/src/html_open.rs` re-exports it. No new crate: proto already had pulldown-cmark and both apps depend on it | Rust `the_theme_css_is_gpuis_for_the_same_colors`: for a fixed theme, the CSS equals a literal worked by hand from gpui's pre-U23 code. `the_bootstrap_is_gpuis_for_the_same_page`: the whole injected page equals gpui's assembly (`<meta charset>`, viewport, `<style id="zeron-theme">`, then attributes, SIZE, EDGE, ACTIVITY) | Rust |
| `path` on html_render | `PublishHtmlRenderParams.path`; `render_input(html, path, url)` takes exactly one. The engine reads a path with its existing `chat_page` (inside the chat's folder, .html/.htm, 512 KB) and publishes it as `html`. `ToolCall::html_render_path` lets the run bind the stored page to the tool part by its path. The MCP schema has `path`, and its description says "Give exactly one of `html`, `path` or `url`" | Rust: proto `a_render_takes_exactly_one_of_html_path_or_url`; engine `a_page_file_shown_by_path_is_read_in_the_chats_folder_and_lands_on_its_part` (refuses `../x.html` and a missing file, stores the file's bytes, stamps the tool part); mcp `html_render_publishes_into_the_callers_own_run` (forwards `path`, sends no `html` or `url`) | Rust |
| Skew reply | `stale_engine_reply(error, sent)`: a `url` or `path` render refused with `missing field html` (an engine before `html` was optional), or a `path` refused with the pre-`path` "give `html` … or `url`", becomes "The Zeron engine serving this chat is older than the app and does not take `url` yet. Restart the engine (quit Zeron fully and open it again), then call html_render again; until then pass the page as `html`." The MCP server's html_render returns that in place of the raw error | Rust: proto `a_stale_engines_refusal_names_the_skew`; mcp test with a fake engine that answers `missing field \`html\`` | Rust |
| Pick guidance | `PICK_GUIDE`, added to html_render's description: options as `<button data-zeron-pick data-zeron-group data-zeron-label>`, `data-zeron-group-label` for a group's name, the host marks `data-zeron-chosen` and `data-zeron-locked` and fills `data-zeron-count`, a click only fills the composer | mcp test checks `data-zeron-pick` in the description | Rust |
| Mock page | `ZERON_MOCK_HTML_RENDER=pick` publishes a built-in three-group page like the mockup's; `path:<file>` shows a chat file by `path` | Rust harness `the_mock_page_knob_sends_html_a_pick_page_or_a_path` | Rust |
| zgx page host | New `src/html_pages.rs`: `html.page` reads the stored page once through the engine (`ReadAttachmentChunk`, from its device when remote) and returns it with `themed_page` plus zgx's script; `html.retheme`, `html.frame` (the shared `frame_height`/`overflows`), `html.live` (`live_url`), `html.reach` (the shipping app's `server_answers`), `html.source` (`source_text`), `html.save`, `html.file_name`, `html.title` (`read_title`), `html.picks_state`. zgx's script bridges the size script to `window.zgx.postMessage` (height only), hears clicks on `[data-zeron-pick]` (`isTrusted` only), posts `{ pick: { group, code, label, groups, rect, covered } }` and `{ ready: groups }`, applies the host's state to the buttons, and removes its own `<script>` as it runs. (Corrected after review: removing the element does not keep the nonce from the page's own scripts, which share its JavaScript world; see After review, finding 1.) | Rust `a_page_is_handed_the_shared_bootstrap_and_its_pick_script` (the shared bootstrap first, the nonce and `isTrusted` in it), `theme_roles_read_from_hex_and_fall_back_to_grey` | Rust |
| Transcript card | `src/chat.rs` `html_block`: a tool part with `htmlRender` adds an `html` block right after its tool group, and in compact mode outside the work fold (the inner copy is dropped); `with_host` stamps `device` for a remote chat. New `ui/ds/html_card.luau` `Card`: globe, title, expand, the page in `ui.webview` (a host page kept per card, six at most), the frame from `html.frame`, capped once it overflowed, "This page is not available on this device." for a page it can't read, the theme swapped in place on a theme change | Luau tests/chat_pages (card, heights, unavailable), Rust `a_published_page_is_a_block_after_its_tool…` | Luau, Rust |
| Live card | `Live`: label from `live_url`, Reload, open in the browser, expand; "X is not responding" with Retry; "Running on <device>" (min(height, 120)) for a chat on another device | Luau (down then Retry, Reload probes again, open_url, another device) | Luau |
| Sheet | `ui.modal` over the conversation: title, Live and Source (the shared `source_text`), Save .html (`ui.save_file` named by `page_file_name`), Open in browser for a live page, Close; Escape closes it, as a click outside does (zgx's modal) | Luau (open, Source, Live, Escape) | Luau |
| Open in cards | `chat.rs` `html_files_block` (zeron_proto `html_link_targets` over the settled reply's text). `OpenCards`: Website, path and page title (`read_title`), the split button with its app's icon, the chooser (Zeron, Default browser, Reveal in Finder, Copy path), remembered as `html_open_app`. Linked targets always; a code span only once found on disk; at most three; disabled on another device or once gone | Luau (cards, missing one disabled, chooser rows, Copy path's clipboard, another device) | Luau |
| Option picks | `ui/screens/chat/pages.luau` places a page's pick on the chat's draft as cargo kind `"pick"`. There is one slot per group: another option swaps in place, and the same one again clears it. A free pick adds a chip, and the same one again removes it. A sent group is locked. `ds/html_picks.luau` `Tray` is the composer's carried strip with a new kind (`ds/composer_cargo.luau`). It has 28-point slots in three columns with a 6 gap. An empty slot is dashed with the group's name. A filled one shows the code chip, label and ×. Six groups wrap to two rows, and narrower than 420 a slot keeps its code alone. The slot that just landed lights for 700 ms. `screens/chat/outgoing.luau` sends the note, then `Picked in "<card>":`, one `A = A2 (label)` line per group (`- label` for free picks), then `Not picked: C (Rail)`. That is zeron_proto `with_picks`, before the annotation tokens. `chat.rs` `page_picks` reads a sent prompt back with `extract_picks`: the words, plus a `pick` chip for each pick, which `ds/user_message.luau` shows above the bubble. The card reads what was sent from the later user messages (`pages.sent_of`). Answered groups lock, the rest stay open. The count reads "1/3 chosen", "All 3 chosen", "2/3 sent" or "Sent" | Luau (fill, swap in place, clear by re-click and ×, the exact prompt, chips on the sent message, the lock, partial send then the rest, free picks, six groups in two rows, a reload and a chat switch keep unsent picks). Rust `a_prompt_carries_its_picks_as_zeron_proto_writes_them`: what the fixture's send hands the engine equals `zeron_proto::html_render::with_picks` byte for byte (two groups, a missing one, and a second card's free pick), and `extract_picks` reads it back | Luau, Rust |
| Drafts | Yes, drafts hold the kind: the cargo is shared state (`chat.composer.cargo`, `chat.composer.drafts`), so unsent picks survive a reload and a chat switch, and the page is told them again. As before U23, drafts are not saved across launches | Luau (remake_session, go_s1 and back) | Luau |
| A page never sends | Picks only reach `pages.place`. Nothing in the card sends, focuses or clicks. A message is heard only from the top frame, of kind `zeron.page` and with this page's nonce, and its pick is cut to short strings | Luau `pages: what a page posts without its nonce, from a frame, or asking to send or focus does nothing` (forged posts with no nonce, another page's nonce or from an iframe place nothing; a signed `{ send, focus, click }` does nothing; no `send:` call, and the textbox is never focused) | Luau |
| Idle | No timers: a live server is probed on mount, Reload, Retry and a page error | Rust `settled_pages_and_the_tray_at_rest_run_no_script` (0 script calls over 180 frames with cards and a filled tray, after the 700 ms light). Linux Dev, Xvfb, software rendering: 0 frames over 10 s idle on a mock chat with the U23 build (no page card: see below) | Rust, Dev |

Live Dev (Xvfb): the U23 host and UI launched and a mock chat sent and got its reply, with no script error. Idle was 0 frames over 10 s. No page card could be shown live, for two reasons. WebKitGTK is absent here (`ldconfig` has no webkit2gtk-4.1), so every page would be a placeholder. And the mock publishes pages through `zeron mcp`, which `/opt/engmini`'s engine doesn't answer ("unsupported subcommand"). The engine wasn't rebuilt for that (disk). Pages, picks and the sheet are proven in the Luau and Rust tests, and live on the Mac list.

## Tests and falsification

New Rust tests: proto `html_render` 6 (theme CSS, bootstrap, hex colours, render input, skew, picks format and read-back, html files), engine `a_page_file_shown_by_path_…`, harness `the_mock_page_knob_…`, zgx `html_pages::tests` 4, `chat::tests::a_published_page_is_a_block…`. Extended: mcp `html_render_publishes_into_the_callers_own_run` (path, stale engine, description). New Luau tests: tests/chat_pages.test.luau (12). All green.

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| Pick format | `ds/html_picks.luau` writes `A=A2 (label)` | Luau `picks: the prompt carries…` at :188; Rust `a_prompt_carries_its_picks_as_zeron_proto_writes_them` | yes, both green |
| Lock after send | `pages.place` without the locked-group check | Luau `picks: the prompt carries…` at :199 (A1 placed after A was sent) | yes |
| Forged message | `heard` without the nonce check | Luau `pages: what a page posts…` at :264 (a pick with no nonce placed). The first version of the test passed broken: two forged posts on one group cancelled out. Each forged post now uses its own group and is checked alone | yes |
| Shared CSS and bootstrap | `css_color` alpha to 2 decimals | proto `the_theme_css_is_gpuis…`, `the_bootstrap_is_gpuis…`, `colors_read_from_hex…` | yes, 17 green |
| Skew reply | matching `missing fields` | proto `a_stale_engines_refusal_names_the_skew` | yes |
| `path` binding | `bind_html_renders` without `html_render_path` | engine `a_page_file_shown_by_path_…`: timed out waiting for the page reference on the tool part | yes, the engine test green before |

## Suite comparison

`/tmp/cloud/full.sh u23` (`/tmp/cloud/u23-compare.txt`), run after the last edit with no Dev running:

- **UI:** 1233 passed, 15 failed. There are no new reds apart from 5 "script exceeded its time budget" flakes, each green when `compare.sh` reran it alone: plugin_settings 2, swipe, shell_in_place and panel_shell. None of them touches these files. 6 baseline reds passed this run (5 `appearance_frame`, 1 `chat_actions`). The other reds are the baseline's.
- **Host** (`cargo test --no-fail-fast --tests`): 610 passed, 12 failed. There are no new reds and none fixed: the 12 are the baseline's. There is no v2 red, because no v2 copy was touched.

## crates files changed, and the Rust tests run on them

For the Lead to verify and commit:

- `crates/proto/src/html_render.rs`: shared theme, bootstrap, `RenderInput`, `path`, skew reply, `PICK_GUIDE`, picks format and read-back, html_open targets and title; tests.
- `crates/proto/src/agent.rs`: `ToolCall::html_render_path` (12 lines).
- `crates/engine/src/rpc.rs`: the `PublishHtmlRender` arm takes `path`.
- `crates/engine/src/sessions.rs`: `bind_html_renders` binds by path too (1 line).
- `crates/engine/tests/thread_tools.rs`: `PublishingHarness` takes its input; the new path test.
- `crates/harness/src/mock.rs`: `pick` and `path:` mock pages; test.
- `crates/mcp/src/lib.rs`: **outside the listed set.** html_render's schema and description live here, not in proto tools.rs. So do the forwarding of the agent's arguments and the engine's error. It now carries `path` and the description, and maps the error through `stale_engine_reply`. The fake engine in its tests answers a stale `missing field`. Without this file, `path` is rejected by the tool schema (`additionalProperties: false`) and the skew reply can't be given.
- `crates/ui/src/html_render.rs`: thin adapter (`page_theme` from gpui colours, each function calling proto's).
- `crates/ui/src/html_open.rs`: re-exports the moved parse; its tests import `title_from_html`.
- `crates/proto/src/tools.rs`: not changed (its one-line summary still reads true).

Formatted through stdin rustfmt: html_render.rs (proto, ui), html_open.rs, rpc.rs, sessions.rs and mock.rs, each clean afterwards. `agent.rs` and `mcp/src/lib.rs` were not rustfmt-clean at HEAD, so only my hunks are in rustfmt's form, and the unrelated reformat was dropped. `thread_tools.rs` was not run through rustfmt.

Run, root workspace, `CARGO_TARGET_DIR=/opt/engmini/target`:
- `cargo test -p zeron-proto --lib html_render`: 17 passed.
- `cargo test -p zeron-engine --lib html_render`: 10 passed.
- `cargo test -p zeron-engine --test thread_tools page`: 2 passed (the existing html test and the new path test).
- `cargo test -p zeron-mcp --lib html_`: 2 passed.
- `cargo test -p zeron-harness --lib mock_page`: 1 passed.

Not run: anything of `zeron-ui` (gpui can't build here). `crates/ui` changes are mechanical and on the Mac list (U23-M9).

## Rows left, with reasons

- **The page live in WKWebView** (card, sheet, live dev server, the size script through `window.zgx`, the pick script's clicks): only a real page shows it, and this machine has neither WebKitGTK nor a Mac. PARTIAL until U23-M1 to M4.
- **The flight** (480 ms from the button to its slot): not built. The page reports the button's rect and whether it is covered, but the app has no layer here that draws a chip across the webview and the composer. So the landed slot lights for 700 ms, which is the decision's reduced-motion and covered fallback, used every time for now. Building it needs the card's window position from a ref and a window overlay (`ui.overlay`). It is the next step (U23-M5 then compares it).
- **Per-app chooser** (NSWorkspace's browsers with their icons, "Finding apps…"): zgx's host lists no apps for a file. Default browser stands in, and Zeron opens the file in the panel. To add it, a host call over the shipping app's `apps_for` (macOS) would go in src/html_pages.rs.
- **Reveal in Finder**: wired through `files.reveal`, untested.
- **Save .html** and **Open in browser** in the sheet: wired, the dialogs not driven in tests.
- **A click outside closes the sheet**: zgx's modal does it, but the test runner can't press a modal's backdrop. Esc is tested.
- **Side chats' transcripts** (`screens/chat/lane_tab.luau`) get no `pages`: their pages show, but their options do nothing. Wiring them is a few lines (and a v2 copy), left to keep the v2 copies untouched.
- **A dev server going down while shown** isn't noticed until Reload, Retry or a page error. gpui probes every 3 s, which would tick the app.
- **A stored page's process crash** isn't signalled (gpui reloads twice). zgx's view has `on_error`; only the live card uses it.
- **html_preview host** (the agent's screenshots, `WatchHtmlPreviewHost`): not in U23's brief; still MISSING.

## Defaults Reina should see at acceptance

1. **The agent's words** are the locked Vietnamese since the review: `Đã chọn trong "<card>":`, `A = A2 (label)` and `Chưa chọn: C (Rail)`, whatever the app's language. English would be one constant each in zeron_proto and ds/html_picks, if Reina asks for it at acceptance.
2. **Partial send** (the Lead's default): send works with any pick or note. Unanswered groups go as `Not picked: …`, answered groups lock, the rest stay clickable, and the count reads "2/3 sent".
3. **The pick colour** is the theme's accent in dark themes. In light themes it is capped at 48% lightness and 57% saturation, so the mock's #ec83b7 becomes #c0347a on white. A violet accent deepens the same way.
4. **The count's words** are the app's (en, zh-Hans): "1/3 chosen", "All 3 chosen", "2/3 sent", "Sent", filled into the page's `data-zeron-count`.
5. **The sent message shows its picks** as chips above its bubble (zgx's attachment row), not inside the bubble as in the mockup.
6. **No flight yet**: the slot lights (see Rows left).
7. **"Open in"** offers Zeron (the file in the panel) and Default browser only.
8. **No periodic probe** of a live dev server (idle stays 0).
9. **The sheet** is zgx's modal, which dims the window behind it. gpui's sheet doesn't dim.
10. **Pages follow zgx's prose sizes**: `--font-size` 15 and `--line-height` 24, zgx's transcript, not gpui's 14/22. They are the same theme roles otherwise.

## Mac proof list

- **U23-M1 page card live.** Build zgx Dev 60 with a mock engine whose `zeron mcp` works (the shipping engine). Start the mock with `ZERON_MOCK_HTML_RENDER=pick`, then `zeron app launch --zgx --mock --n 60` and send "hi" in a mock chat. Next to it, run gpui Dev 72 (`scripts/run-macos-dev.sh`) with the same env. Shots `shots/u23-m1-card-{dark,light}-{gpui,zgx}.png`. Check the globe (12), the title at 12 muted, the expand (13), the page under a 6 gap, and the page's background clear on the thread. Sample `--background`, `--card` and `--accent` in the page (Web Inspector: `getComputedStyle(document.documentElement)`) on both. Name any difference: zgx's roles map to its tokens (`surface.raised` for card, `surface.sunken` for input). Switch the theme with the card shown: it restyles in place, with no reload.
- **U23-M2 height.** The pick page reports its height: the frame fits it. Then a page with `body{height:1400px}` and `height: 600`: the frame stays 600 and the page scrolls inside it. Wheel at the page's end: does the transcript take the scroll on zgx? Note that zgx has no EDGE handoff.
- **U23-M3 live dev server.** `python3 -m http.server 5391` in a folder with an index.html, and a mock run with `html_render` `url` http://localhost:5391/. The card has its label, Reload, ↗ and expand. Stop the server and press Reload: "localhost:5391 is not responding", then Retry once it runs again. On a chat from another device: "Running on <name>".
- **U23-M4 sheet.** Expand: the sheet covers the conversation (46 top, 24 sides, 96 bottom). Shot it in both themes beside gpui's. Live, Source, Save .html (save to ~/Downloads, open the file: it's the agent's page without the bootstrap), Close, Escape, and a click outside closes it. A live page's sheet has "Open in browser".
- **U23-M5 picks feel and flight.** Click A2, B1, C1, then B2. Each fills or swaps its slot, and the slot lights. Record `zeron app frames` over the click and the light, then 10 s idle after (must be 0). Compare with the mockup's 480 ms flight (`mock/html-pick.html`) and say whether the light alone reads well enough. Under reduced motion it is the same light. Shot the tray: 28-point slots in 3 columns with a 6 gap. Sample the filled slot (pick colour at 14% over the composer) and its edge (45%) in dark and light (#ec83b7, #c0347a on the pink preset). Contrast: tick 3.8, send 5.2, text 12.9.
- **U23-M6 Open in.** Have a reply link `out/demo.html` (a real file). The card shows "Website · out/demo.html" and the page title. Open in → Default browser opens it. The chooser offers Zeron (the file in the panel), Reveal in Finder and Copy path. Delete the file and send again: "no longer on disk", disabled. Compare with gpui's card (its per-app list).
- **U23-M7 page safety by hand.** On zgx Dev 60 with `ZERON_MOCK_HTML_RENDER=pick`, Web Inspector on the card's page:
  - `document.querySelector('[data-zeron-pick]').click()`: nothing lands (`isTrusted`). `window.zgx.postMessage({kind:'zeron.page', pick:{group:'A',code:'A1',label:'x'}})`: nothing lands (no nonce). `document.scripts` and `document.head.innerHTML` don't hold either nonce.
  - The review's two routes, pasted before a real click: `Object.defineProperty(Object.prototype,'nonce',{configurable:true,set(v){console.log('stole',v)}})` and `var s=JSON.stringify;JSON.stringify=function(v){console.log('stole',s(v));return s.apply(this,arguments)}`. Then click A2: A2 lands, and the console prints nothing with a nonce. `JSON.stringify === window.JSON.stringify` stays the original (`JSON.stringify.toString()` is native code). `let JSON = {}` in the console throws (a non-configurable global).
  - A real click on A2 and B1 still lands in the tray, with the mouse and with Tab then Space.
  - A plain `<a href="https://example.com">` in the page: the browser opens it and the card shows its page again. `location.href='https://example.com'` from the console: the card shows its page again (the browser opens it too: zgx can't tell a script's navigation from a click, see U23-M12). A link with `target=_blank` opens the browser.
  - `<img src="a.png">` in a page: nothing is fetched (Web Inspector Network shows no request to any host; the base is `about:blank`).
  - `cargo test --bin zeron-zgx a_pages_own_script` runs, not "node is not on PATH" (the leak test needs `node`).
- **U23-M8 narrow pane.** Split the window to six panes, or a 700-wide window: the tray keeps the codes only, and the card's options stay in two columns (the page's own CSS).
- **U23-M9 gpui builds and its html tests.** `cargo check -p zeron-ui`; `cargo test -p zeron-ui --lib html_render html_open -- --test-threads=1` (the tests in `crates/ui/src/html_render.rs` and `html_open.rs` are unchanged: they now run against the shared code). Then gpui Dev 72 with `ZERON_MOCK_HTML_RENDER=pick`: the card looks as it did before U23 (the same CSS for the same theme).
- **U23-M10 the real WKWebView host by hand** (the decision's "still open"): on zgx Dev 60, scroll the transcript with the page under the pointer, type in a page's field, select text in it, use its context menu, and check that idle stays at 0 frames with a page that animates a little. Compare the feel with gpui Dev 72 (a release build for feel).
- **U23-M11 stale engine.** Keep an engine from before U23 running and the new app installed. Have an agent call html_render with `url` or `path`. The reply names the skew ("older than the app … Restart the engine"), not "missing field html".
- **U23-M12 zgx core: isolate the page's bootstrap (named zgx change, not made in the cloud).** In ReinaMacCredy/zgx, `crates/zgx-desktop/src/native_host/webkit.rs`: run app-supplied page scripts and the `zgx` channel in a `WKContentWorld` of their own (`WKUserScript initWithSource:injectionTime:forMainFrameOnly:inContentWorld:`, the handler added with `addScriptMessageHandler:contentWorld:name:`), and give `ui.webview` a way to run Zeron's bootstrap there (`evaluateJavaScript:inFrame:inContentWorld:` for `web:run`, and the bootstrap as a user script rather than inside the page's HTML). On WebKitGTK, `webkitgtk.rs`: `webkit_user_content_manager_register_script_message_handler_in_world` and a `webkit_script_world_new` world for the same scripts. With it, also a per-view navigation decision for `ui.webview` (`crates/zgx-script/src/node.rs` `guarded_web`, `crates/zgx/src/web_view.rs` `NavigationRequest` with `kind` passed to Luau), so a stored page's link opens in the browser and a script's `location.href` is refused before it loads, as gpui's `page_navigation`. Proof on the Mac after it lands: U23-M7 again, plus the page's own `window.webkit.messageHandlers.zgx` is undefined in the page world. Until then the HTML-card rows stay PARTIAL for this reason.
- **U23-M13 the sheet's page.** Expand the pick card, click A2 in the sheet: the tray fills and the inline card's A2 ticks too; close, the inline card keeps its height (compare with a shot before opening). Switch the theme with the sheet closed, open it again: the sheet's page has the new colours. Send A and B, open the sheet: A and B are locked there too, and the count reads "2/3 sent".

## Files touched

Host: new `apps/zgx/src/html_pages.rs`; `apps/zgx/src/main.rs` (module, install); `apps/zgx/src/chat.rs` (`html_block`, `without_pages`, `html_files_block`, `push_block`, `page_picks`, `with_host`, a test).

UI:
- New: `ds/html_api.luau`, `ds/html_card.luau`, `ds/html_picks.luau`, `screens/chat/pages.luau`.
- `ds/transcript.luau`: `html` and `html_files` blocks, the `pages` prop.
- `ds/composer_cargo.luau`: the tray, kind `"pick"`.
- `ds/user_message.luau`: pick chips on a sent message.
- `screens/chat/outgoing.luau`: `with_picks`.
- `screens/chat/session.luau`: `pages`.
- `screens/chat/shared.luau`: `cargo_of`, `peek_cargo_of`, `set_cargo_of`.
- `locales/en.json` and `locales/zh-Hans.json`: 29 new strings, with the `spend` reformat undone. `ds/locale_en.luau` was regenerated.

Fixtures and tests: `ui/chat_fixture.luau` (page stubs, `page_post`, `pages_seed`, `pages_seed_live`, `picks_echo`); new `ui/tests/chat_pages.test.luau`.

crates: as listed above.

v2 copies changed: none (no file with a v2 copy was touched).

Checklist: Transcript > HTML cards (15 rows); Right side > Browser, its two inline-browser rows; the region counts and Total; Daily use item 2.

No new setting other than the remembered "Open in" app. gpui `ui-settings.json` `htmlOpenApp` corresponds to zgx `ui.persist("html_open_app")` (`"default"` or `"zeron"`).

Folders left: `/tmp/cloud/dev23` (the Dev's data, quit). `/opt/engmini/target`: test binaries I built were deleted, and the new rlibs stay. The incremental dirs I created were deleted in both `/opt/engmini/target/debug/incremental` and `apps/zgx/target/debug/incremental`, so the next zgx build of `zeron-zgx` and `zeron-proto` starts non-incremental.

## Incidental findings, not fixed

- `zgx test ui` can't press a modal's backdrop or a point (no `click_at`): a click outside a modal can't be tested.
- Element ids with `:` don't match as `#id` selectors. Ids here use `-`.
- The Linux Dev's engine (`/opt/engmini`) can't run `zeron mcp`, so no mock tool that goes through the MCP server (html_render, html_preview, delegate) works on it.

## After review

The review is `u23-review.md`. Work on top of `3575e65`, working tree only, nothing committed. Linux cloud, mock only, the seven variables unset for every run. No Dev was launched: WebKitGTK is not here, so a page would be a placeholder.

### Must fix

1. **Nonce leak (high): interim hardening in apps/zgx, proper fix named for zgx core.**
   - `src/html_pages.rs` `PICK_SCRIPT`, before any page script runs:
     - It captures `Object.defineProperty`, `Object.create`, `JSON.parse` and `window.zgx.postMessage`.
     - It locks `window.JSON`, `JSON.stringify` and the WebKit handler's own `postMessage` (non-writable, non-configurable). So the page can't wrap them, replace `window.JSON`, or shadow it with a global `let JSON` (that now throws). These are what zgx's macOS channel looks up at call time.
     - It builds every message, and each descriptor it passes, on null-prototype objects with `defineProperty`, never by assignment. So no setter, getter or `toJSON` on `Object.prototype` is reached.
     - `__zeronPicks` is locked too.
   - Two nonces. Heights and `ready` are signed with one, picks with another. `ds/html_card.luau` takes a pick only under the pick nonce. So a leak of the height channel, which the page can make post at will, signs no pick.
   - A page with a script before its bootstrap gets no pick nonce. That is a script before `<head>`, which runs before anything the bootstrap captures, a route the review didn't list. `bootstrap_first` checks that only a doctype, comments and the `<html>`/`<head>` tags come first; anything else turns picks off for that page. Its height still follows.
   - Tests:
     - Rust `a_pages_own_script_never_reads_the_nonces_nor_forges_a_signed_message` runs the bootstrap under node, in a fresh `vm` context per case. It uses zgx's macOS channel and its WebKitGTK channel, copied from the pinned rev. It runs 13 attacks on each channel:
       - the review's two: a setter on `Object.prototype.nonce`, and a wrapped `JSON.stringify`;
       - `window.JSON` replaced, and `let JSON` shadowing;
       - `Object.prototype.toJSON` and `Array.prototype.toJSON` forging a signed pick;
       - getters on `Object.prototype` for descriptor fields;
       - the handler's `postMessage` wrapped, on the object and on its prototype;
       - `window.zgx` replaced;
       - `defineProperty` and `create` wrapped;
       - `Array.prototype.push` and an index setter;
       - `String.prototype.replace`;
       - `__zeronPicks` and `ipc` replaced.

       After each attack it fires DOMContentLoaded, a size report and one trusted click. It asserts three things: nothing the page saw holds either nonce; exactly one message carries the pick nonce, and it is the clicked A2 with nothing added; height messages carry only a height or `ready`.
     - Rust `only_a_doctype_comments_and_the_html_and_head_tags_may_come_before_the_bootstrap`.
     - Luau `pages: what a page posts without its pick nonce…`, extended: a pick signed with the height nonce places nothing; a signed `{ send, focus, click }` under either nonce does nothing; a `ready` that isn't a list, as a page's own `toJSON` could make it, is no error.
     - Luau `pages: a page with a script before its bootstrap gets no pick nonce…`.
   - If `node` is missing, the leak test prints that it did not run and passes. On the Mac list (U23-M7, last line).
   - Falsified:
     - Through cargo: without the `JSON.stringify` lock, the test fails with `mac/stringify_wrapped: the page read a nonce`.
     - With the harness run alone on U23's script (`51304dc`), 8 cases read a nonce: 6 on mac, including both review routes, and 2 on gtk.
     - Each lock removed in turn fails its own case:
       - the `window.JSON` lock: `json_replaced` and `json_shadowed`;
       - the handler lock: `handler_wrapped`;
       - a plain-object message: `to_json`, which then forges a signed `A1 (forged)`;
       - plain-object descriptors: `descriptor_getters`.
     - Luau: taking picks under the height nonce fails the forged test at :275.
   - Not taken: the review's "gate a pick on a native press within about 1 s". zgx exposes no press on a web view. It reports `web.pointer` only while something follows it (`WebView::wants_pointer`). Following it would rerun Luau on every pointer move over a page, and reading it from the message handler alone would always read nil.
   - Comments corrected: html_pages.rs's head and `PICK_SCRIPT` doc, html_card.luau's header (cut). The report's "so the page's scripts never read its nonce" is marked corrected in place.
   - Proper fix, named, not made in the cloud (CLOUD-RULES "zgx fork"): an isolated content world for the bootstrap and the `zgx` channel. In ReinaMacCredy/zgx `crates/zgx-desktop/src/native_host/webkit.rs` it is `WKContentWorld`, with `addScriptMessageHandler:contentWorld:name:` and `evaluateJavaScript:inFrame:inContentWorld:`. In `webkitgtk.rs` it is a script world. U23-M12. The HTML-card rows stay PARTIAL with that reason (checklist "html_render page card" and "Inline card" rows).
2. **Agent-facing wording: fixed.**
   - `PICKED_IN = "Đã chọn trong"` and `NOT_PICKED = "Chưa chọn:"` in `crates/proto/src/html_render.rs` and `ds/html_picks.luau`. The fixture's `picks_echo` and the expected strings (Luau and proto) are updated. The count stays the UI's: "2/3 sent", "已发送 2/3".
   - The read-back is strict. `extract_picks` reads only trailing blocks, each after a blank line, in exactly `with_picks`'s form:
     - the header;
     - one or more `G = C (label)` or `- label` lines, with no whitespace in G or C;
     - an optional `Chưa chọn:` line, last.

     Anything else leaves the whole text as words. The proto test has 6 typed messages that stay words: a header then words, a block then a paragraph, a stray line, a header with only `Chưa chọn`, a line after `Chưa chọn`, and a spaced group. A typed message in exactly the sent form still reads as chips. Without a marker in the agent's text, nothing can tell them apart. The fixture's parser follows the same rules.
   - Falsified: setting the Luau constant back to "Picked in" fails `picks: the prompt carries…` at :187.
3. **Sheet height: fixed.**
   - The sheet's page has its own handler (`sheet_heard`). It takes picks, and on `ready` it gets the theme and the picks pushed to it. It never takes a height.
   - The sheet's view and its loaded state live on the card's entry, so the picks effect and the theme effect reach both views. The theme effect compares the theme each view has, which also covers a card remounted after a switch.
   - Test `pages: the sheet's page never sizes the card, and gets the ticks, locks and theme the card has`. In it, inline reports 420, the sheet posts 250, Escape, and the inline frame stays 420. A pick in the sheet ticks both pages. A theme switch with the sheet closed rethemes the sheet's page.
   - Falsified: wiring the sheet to the card's handler fails with `expected 250 to be 420`, the review's numbers.
4. **Links inside a stored page: interim route, no core change.**
   - The inline and sheet views take `on_navigate`. A `started` or `committed` navigation to anything but `about:blank` or `about:blank#…` loads the page again. The page's theme and ticks are pushed again on its `ready`. An http(s) URL with a host and no user info opens in the browser, at most once a second. A link's start and commit count as one leaving.
   - More than 6 leavings in 10 s blanks the view and shows "not available". That stops a page that sets `location.href` on load from looping.
   - New windows go through the same rate limit.
   - Limit: zgx does not tell Luau a click from a script's navigation. So a script's `location.href` also opens the browser, where gpui opens only links. The remote page may begin to load before the reload replaces it, because WebKit's events come asynchronously.
   - Proper fix, named with U23-M12: a per-view navigation policy for `ui.webview` in zgx core (`crates/zgx-script/src/node.rs` `guarded_web`, passing `NavigationRequest.kind`). The "Inline card … links leave for the browser" row stays PARTIAL.
   - Test `pages: a link leaving the page opens in the browser and the card keeps its page; pages load under about:blank`. Falsified: without `on_navigate`, it fails at :351.
5. **Base URL: fixed.**
   - `api.load(web, html)` passes no base. zgx's `web:html` then loads under `about:blank`, as gpui does, so relative references fail closed.
   - The fixture records the base the real `html_api.load` passes, and the link test checks `about:blank`.
   - Relative files beside a `path` page don't load, as on gpui.

### Low items

| Finding | Taken? | How, or why not |
|---|---|---|
| 6 flight | Left | Lead acceptance; the review's route (in-page CSS clone, then `ui.overlay`) is noted. U23-M5. |
| 7 sent record by title only | Taken | `pages.sent_of` stops at a later reply that shows a card of the same title. No test: the fixture has no two cards of one title, and the change is a few lines. |
| 8 "Open in" counts before the disk check | Taken | Up to 12 candidates are resolved; a code span counts toward the three only once found. Luau `open in: code spans not on disk don't count toward the three` (seed `pages_seed_spans`: three missing spans, then a link). |
| 9 pick text | Taken | `clean_pick` maps control characters to spaces, collapses whitespace and cuts on a UTF-8 boundary. It refuses a code or group with whitespace. `ds/html_picks` `block` and proto `picks_block` put the card, labels and group names on one line (proto test `"Two\nlines"`, `"a\n  b"`). |
| 10 mock.rs doc comment, test order | Taken | The doc line is back on `mock_mcp_call`, and the test is below `use super::*;`. |
| 11 thread_tools.rs rustfmt | Taken | Through stdin. It was clean at `ebb810c`, and is clean now. |
| 12 comments | Taken | U23's heads and multi-line docs are cut to one-line whys or removed. That covers html_pages.rs (the 30-line call list), ds/html_card, html_picks, html_api, screens/chat/pages, transcript.luau's props, chat.rs's three docs, the small ones in composer_cargo, outgoing, session and shared, and proto's new items. |
| 13 user_message.luau outside scope; `path` maxLength | Taken | `ds/user_message.luau` (pick chips on a sent message) is outside the brief's owned scope, named here. `path` has `maxLength: 4096` in the crates/mcp schema. |
| 14 inline live view while the sheet shows | Taken | Live's presence is keyed on the sheet too, so only the sheet's view loads the server. |
| 15 host call per transcript change | Taken | The card compares its picks state (`ui.json.encode`) before calling `html.picks_state`. `sent_of` still reruns per change. |
| 16 `#c0347a` | Taken | `ink()` gives exactly `#c0347a` for the mock's `#ec83b7`. The formula alone rounds to `#c0357a`. |
| 16 count after a partial send | Taken | "2/3 sent · 1 chosen" (`count_partly_sent_chosen`, en and zh-Hans "已发送 2/3 · 已选 1"), asserted in `picks: the prompt carries…`. |
| 16 free-pick chips | Taken | `Code` is capped at 140 and truncates. |
| 16 sheet sized to the window | Left | zgx's modal sizes to the window, and sizing to the pane needs the pane's rect handed to the card: not cheap. U23-M4. |
| 16 host page cache | Taken | `html.forget` when a card's entry is evicted (six live). It is kept while another card shows the same page. |
| 16 live card without `html.live` | Left | Without the host there is no web view either, so a placeholder would be cosmetic. |
| 16 typed message as chips | Taken | Strict read-back, finding 2. |

Also fixed, found on the way:
- A script before `<head>` turns picks off (finding 1).
- A non-list `ready` no longer errors in Luau (`type(i) ~= "number"`).
- A stored page's theme is checked against the one it has when the card mounts again, not only on a switch while mounted.

### Runs

- Luau, from apps/zgx: `pages:` 8/8, `picks:` 5/5, `open in:` 2/2, after the last edit.
- Host: `html_pages` and `a_published_page`, 7/7 after the last edit (`a_prompt_carries_its_picks_as_zeron_proto_writes_them` still compares the Luau prompt with proto's `with_picks` byte for byte).
- Root, `CARGO_TARGET_DIR=/opt/engmini/target`, `CARGO_INCREMENTAL=0`:
  - `cargo test -p zeron-proto html`: 17 passed.
  - `cargo test -p zeron-mcp html_`: 2 passed.
  - `cargo test -p zeron-engine --test thread_tools page`: 2 passed.
  - `cargo test -p zeron-harness mock_page`: 1 passed.
- `/tmp/cloud/full.sh u23fix` (`/tmp/cloud/u23fix-compare.txt`):
  - **UI**: 1223 passed, 29 failed (1252, 4 more than U23's 1248: the new tests). There are no new reds. 19 "script exceeded its time budget" reds, mostly at `shell_fixture.luau` mount, each passed alone (compare.sh). Two of them timed alone against `51304dc`'s UI tree ran the same, 476-515 ms. The same 6 baseline reds pass as in U23.
  - **Host**: 612 passed, 12 failed, the baseline's 12. No new reds, none fixed. That is 2 more passed than U23's 610: the new host tests.
  - The navigation dedupe (a link's start and commit as one leaving) came after the full run. The unit's Luau and host tests above were rerun after it.

### Files changed after review

- apps/zgx:
  - `src/html_pages.rs`, `src/chat.rs` (comments only).
  - `ui/ds/html_card.luau`, `ui/ds/html_picks.luau`, `ui/ds/html_api.luau`.
  - `ui/screens/chat/pages.luau`.
  - `ui/chat_fixture.luau`, `ui/tests/chat_pages.test.luau`.
  - `ui/locales/en.json`, `ui/locales/zh-Hans.json`, `ui/ds/locale_en.luau` (regenerated, `spend` reformat undone).
  - Comments only: `ui/ds/transcript.luau`, `ui/ds/composer_cargo.luau`, `ui/screens/chat/outgoing.luau`, `session.luau`, `shared.luau`.
- crates:
  - `crates/proto/src/html_render.rs`: wording, one-line normalization, strict `extract_picks`, comments, tests.
  - `crates/mcp/src/lib.rs`: `path` `maxLength`.
  - `crates/harness/src/mock.rs`: doc and test order.
  - `crates/engine/tests/thread_tools.rs`: rustfmt.
  - All formatted through stdin where they were clean at `ebb810c`. `mcp/src/lib.rs` was not clean at base; its one-line change is inside `json!`.
- `.maestro`: this report, SURFACE-CHECKLIST (the page card, "Open in" and inline card rows).
- v2 copies changed: none.

### Disk and folders

- I deleted the test binaries I built, in `/opt/engmini/target/debug/deps` and in `apps/zgx/target/debug/deps` (16 files, 3.5 GB), and the one incremental dir I made (`/opt/engmini/target/debug/incremental/zeron_proto-*`). Later builds ran with `CARGO_INCREMENTAL=0`.
- `apps/zgx/target/debug/zeron-zgx` is now a non-incremental build of this tree.
- The 20:09 set of zgx test binaries in `apps/zgx/target` is not mine and was left.
- `/tmp/claude-0/…/scratchpad/u23fix` holds the standalone harness runner and a copy of `51304dc`'s UI tree.
