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
| zgx page host | New `src/html_pages.rs`: `html.page` reads the stored page once through the engine (`ReadAttachmentChunk`, from its device when remote) and returns it with `themed_page` plus zgx's script; `html.retheme`, `html.frame` (the shared `frame_height`/`overflows`), `html.live` (`live_url`), `html.reach` (the shipping app's `server_answers`), `html.source` (`source_text`), `html.save`, `html.file_name`, `html.title` (`read_title`), `html.picks_state`. zgx's script bridges the size script to `window.zgx.postMessage` (height only), hears clicks on `[data-zeron-pick]` (`isTrusted` only), posts `{ pick: { group, code, label, groups, rect, covered } }` and `{ ready: groups }`, applies the host's state to the buttons, and removes its own `<script>` as it runs, so the page's scripts never read its nonce | Rust `a_page_is_handed_the_shared_bootstrap_and_its_pick_script` (the shared bootstrap first, the nonce and `isTrusted` in it), `theme_roles_read_from_hex_and_fall_back_to_grey` | Rust |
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

1. **The agent's words are English.** It receives `Picked in "<card>":`, `A = A2 (label)` and `Not picked: C (Rail)`, not the mockup's Vietnamese (`Đã chọn trong`, `Chưa chọn`). This matches the quote block's English (`Selected text…`), whatever the app's language. It is one constant each in zeron_proto and ds/html_picks.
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
- **U23-M7 page safety by hand.** In a page, `document.querySelector('[data-zeron-pick]').click()` from the Web Inspector: nothing lands (`isTrusted`). `window.zgx.postMessage({kind:'zeron.page', pick:{group:'A',code:'A1',label:'x'}})`: nothing lands (no nonce). `document.scripts` and `document.head.innerHTML` don't hold the nonce. A link with `target=_blank` opens the browser.
- **U23-M8 narrow pane.** Split the window to six panes, or a 700-wide window: the tray keeps the codes only, and the card's options stay in two columns (the page's own CSS).
- **U23-M9 gpui builds and its html tests.** `cargo check -p zeron-ui`; `cargo test -p zeron-ui --lib html_render html_open -- --test-threads=1` (the tests in `crates/ui/src/html_render.rs` and `html_open.rs` are unchanged: they now run against the shared code). Then gpui Dev 72 with `ZERON_MOCK_HTML_RENDER=pick`: the card looks as it did before U23 (the same CSS for the same theme).
- **U23-M10 the real WKWebView host by hand** (the decision's "still open"): on zgx Dev 60, scroll the transcript with the page under the pointer, type in a page's field, select text in it, use its context menu, and check that idle stays at 0 frames with a page that animates a little. Compare the feel with gpui Dev 72 (a release build for feel).
- **U23-M11 stale engine.** Keep an engine from before U23 running and the new app installed. Have an agent call html_render with `url` or `path`. The reply names the skew ("older than the app … Restart the engine"), not "missing field html".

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
