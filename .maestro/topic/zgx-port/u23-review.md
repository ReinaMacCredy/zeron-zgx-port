# U23 review (html_render, html_open, option picks)

Diff reviewed: `git diff ebb810c 51304dc`. Read against gpui `crates/ui/src/transcript/html_card.rs`, `crates/ui/src/html_render.rs` and `html_open.rs` at `ebb810c`, `crates/ui/src/transcript.rs:9884-10300`, `crates/ui/src/browser/inline.rs`, zgx `crates/zgx-desktop/src/native_host/webkit.rs` and `crates/zgx-script/src/{node,rules}.rs` at the pinned rev, DECISIONS "2026-11-06, html_render in U23" and "option picks land in the composer", and `mock/html-pick-src/pick.css`.

Runs (Linux, the seven variables unset, mock only):
- Luau: `pages:` 5/5, `picks:` 5/5, `open in:` 1/1.
- Rust: proto `--lib html_render` 17/17, mcp `--lib html_` 2/2, engine `--test thread_tools page` 2/2, zgx `html_pages` 4/4 and `a_published_page` 1/1 (the delegate's test binary, built after the last src edit).
- I deleted the test binaries I built in `/opt/engmini/target`. I created no `incremental/` dirs.

Reproductions are in the scratchpad, not the repo:
- `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/u23/leak.js`: node, run against `apps/zgx/src/html_pages.rs`.
- `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/u23/zz_u23_review.test.luau`: a Luau test run on a scratch copy of `apps/zgx/ui`, removed afterwards.

No file in the repo was edited.

## Must fix

1. **High. A page's own script can steal the nonce and forge picks without a click.** `apps/zgx/src/html_pages.rs:42` (`function send(m){m.kind="zeron.page";m.nonce=N;post(m);}`), together with zgx's channel (`crates/zgx-desktop/src/native_host/webkit.rs:207`, `postMessage(value){ handler.postMessage(JSON.stringify(value)) }`).
   - What is wrong: removing the `<script>` element hides the literal, but the nonce still passes through code the page can hook. `m.nonce=N` is an assignment on a fresh object, so a setter that the page put on `Object.prototype.nonce` runs. zgx's channel calls the global `JSON.stringify` at call time, so a page that wraps it sees every message. `Object.prototype.toJSON` reaches it too. The bootstrap posts `{ready}` on DOMContentLoaded, and the page's own `window.ipc.postMessage('{"height":1}')` makes it post at will. Either way the page gets the nonce before any click.
   - What the page can then do: `window.zgx.postMessage({kind:"zeron.page", nonce, pick:{group:"A", code:"A1", label:"…", groups:[…]}})` from the main frame passes every check in `ds/html_card.luau:547` (`heard`) and places picks in the composer. The brief rules this out ("A page cannot … forge a click into the app"). It cannot send, but anything the person sends next carries the forged picks.
   - False claims: the code comments say otherwise (`html_pages.rs:11`, `:41`, `ds/html_card.luau:14`), and so does the report ("so the page's scripts never read its nonce").
   - Reproduce: `node …/scratchpad/u23/leak.js apps/zgx/src/html_pages.rs` runs zgx's CHANNEL_SCRIPT, then PICK_SCRIPT, then a page line, then DOMContentLoaded. It prints `setter on Object.prototype: [ 'SECRET-NONCE' ]` and `JSON.stringify wrapped: [ 'SECRET-NONCE' ]`.
   - Why the test misses it: `pages: what a page posts without its nonce…` only covers a missing nonce, another page's nonce and an iframe. None of them is the in-page attack.
   - Fix (proper): a zgx fork change. Run Zeron's bootstrap in an isolated content world (`WKUserScript … inContentWorld:` with a handler added through `addScriptMessageHandler:contentWorld:name:`; on WebKitGTK, `webkit_script_world_new`). The page's world then never sees the channel or the nonce. Name it in the report and leave the row PARTIAL until it lands.
   - Fix (stop-gap in this repo): capture `Object.create` and `Object.defineProperty` when the bootstrap runs, and build each message on a null-prototype object with the captured `defineProperty`. That way no prototype setter or `toJSON` is reached. In the fork, have the channel capture `JSON.stringify` when it is defined. And gate a pick on a native press on that view within about 1 s, as gpui gates new windows with `clicked_recently` (`crates/ui/src/browser/inline.rs:386`).
   - Correct the three comments and the report line.

2. **Medium. The agent-facing wording departs from a locked decision.**
   - Where: `crates/proto/src/html_render.rs:293-294` (`PICKED_IN = "Picked in"`, `NOT_PICKED = "Not picked:"`), `apps/zgx/ui/ds/html_picks.luau:25-26`, the fixture's `picks_echo` (`ui/chat_fixture.luau`, `'^Picked in "(.*)":$'`, `"^Not picked:"`), and the expected strings in `tests/chat_pages.test.luau` and proto `picks_are_sent_…`.
   - What was locked: DECISIONS says the agent receives `Đã chọn trong "<card>":` and `Chưa chọn: C (Rail)`. The delegate changed both to English and listed the change as a default for acceptance. A locked decision is not the delegate's to invert by default.
   - What is not affected: the count is UI text, and the app has only en and zh-Hans locales. So "2/3 sent" and "已发送 2/3" are the localized counterpart of `2/3 đã gửi`. That part is right.
   - Fix: set the two constants to `Đã chọn trong` and `Chưa chọn:` in proto and html_picks, then update the fixture's parser and the expected strings. Keep the count in `ds.html_card.count_*` as it is. If Reina wants English, she can say so at acceptance; until then the decision stands.

3. **Medium. The sheet's page reports into the inline card. After the sheet closes, the card keeps the sheet's height.**
   - Where: `ds/html_card.luau:583` (`sheet_props.heard = heard`) and `:461` (`on_message = props.heard`).
   - What is wrong: the sheet loads the same `e.html`, with the same nonce and the inline size script, in a wider view, and its posts go to the inline card's `heard`. The sheet's `height` overwrites `e.height` and the card's `content`. It can also set `e.capped` for good. After the sheet closes, the inline page never reports again, because SIZE_SCRIPT dedups on its own last value. The card stays at the sheet-width height, which cuts the content or leaves empty space.
   - Other problems with the sheet's page: it never receives the picks state (`push` only runs on `e.web`), so its buttons show no ticks or locks. It is never rethemed (`loaded` at `:293` stays true across opens), so a theme switch while the sheet is closed shows stale colors when it reopens.
   - Reproduce: scratch test `zz review: the sheet's page reporting its height resizes the inline card`. The inline page reports 420. Open the sheet, have `html-sheet-page` post 250, press Escape. The inline frame reads 250 (`expected 250 to be 420`).
   - Fix: give the sheet its own handler. It takes `pick` and drops `height` and `ready`. Push `picks_state` and the retheme script to the sheet's web as well as to `e.web`, or load the sheet's copy fresh each time it opens.

4. **Medium. A link in a stored page navigates the card itself. gpui refuses the navigation and opens the browser.**
   - Where: `ds/html_card.luau:607-618`. The view has no navigation policy. zgx asks only the host's guard (`zgx-script/src/node.rs:175`, `rules.rs:210`), and `apps/zgx/src` sets no guard, so every navigation is allowed.
   - What gpui does: `page_navigation` (`crates/ui/src/browser/inline.rs:163-189`) allows the first load and `about:blank#…`. A clicked link opens in the browser. Every other top-level navigation is refused.
   - What zgx does: a plain `<a href="https://…">` or a form submit in an agent page replaces the card with that site, in the transcript. A page script can do the same with `location.href`.
   - The checklist row "Inline card: … links leave for the browser" mentions only new windows.
   - Fix: a zgx fork change, a per-view navigation decision for `ui.webview` (Luau `allow_navigation(request) -> boolean`, or the page's ids in the host guard), implementing gpui's rule. Interim: on `on_navigate` `committed` to anything but the loaded document, reload `e.html` and `open_url` the URL (http(s) only). Add the row to the report and to the Mac list (U23-M7).

5. **Medium. Pages load with base URL `https://zeron.page/`, a domain the repo never names elsewhere.**
   - Where: `ds/html_card.luau:50`, `:318`, `:491`.
   - Why it is wrong: every relative reference in an agent page resolves there, and subresources are not navigations, so nothing checks them. `<script src="chart.js">`, `<img src="a.png">` and `fetch("data.json")` all request `https://zeron.page/…`. If someone outside Zeron holds that name, they serve script into every such card. That script can then use finding 1, or read what the page shows.
   - What gpui does: it loads the page as `about:blank` (the first navigation `page_navigation` allows), so relative loads fail closed. `path` pages make this more likely, because an agent that wrote `out/page.html` beside `out/a.png` will write relative references.
   - Fix: load with `about:blank` or no base, as gpui does. If relative files beside a `path` page should work, inline them at publish like the absolute ones, or serve them from a custom scheme limited to the chat folder. Do not use a public domain.

## May leave (fix when convenient, or record in the report)

6. **Medium. The 480 ms flight is not built; the slot lights every time.**
   - Where: `screens/chat/pages.luau:135-142`. The page posts `rect` and `covered`, and nothing reads them.
   - Why: DECISIONS locks the flight from the button to its slot. Lighting the slot was meant only for reduced motion or a covered button.
   - The reason given is real: WKWebView is a native view above zgx's scene, so a zgx overlay cannot draw over the page.
   - A route that needs no core change: run the first half inside the page with a CSS `@keyframes` clone (no rAF or `transitionend` needed: drop it on a fixed timer the host owns), then the second half in `ui.overlay` from the card's edge to the slot. Keep it on the report's "Rows left" with Lead acceptance, and on U23-M5.

7. **Low. A card's sent record matches by title only.**
   - Where: `screens/chat/pages.luau:36` (`a.card == title`).
   - What is wrong: picks sent for a later card with the same title (an agent re-showing "Options" with groups A and B) are read into the earlier card too. The earlier card's buttons then tick and lock with the later card's answers.
   - Fix: stop the scan at the next assistant message that shows a card with the same title, or carry the card's message id in the attachment the host reads back.

8. **Low. "Open in" counts code-span targets toward the three before knowing whether they exist.**
   - Where: `ds/html_card.luau:935`.
   - What is wrong: `if #cards >= 3 then break` counts code spans that may then stay hidden because they are not on disk. A reply with three missing `` `x.html` `` spans before one `[d](d.html)` link shows no card.
   - What gpui does: it filters first and truncates after (`transcript.rs:9898-9925`).
   - Fix: count only linked targets and found code spans, for example by resolving all candidates and truncating to 3 inside the shown list.

9. **Low. Pick fields keep newlines and spaces that break the agent's block and its read-back.**
   - Where: `ds/html_card.luau:168-182` (`clean_pick` only trims the ends).
   - What is wrong: a `data-zeron-label` with a newline, or a `data-zeron-group` with a space ("Group A"), gives lines that `extract_picks` (`crates/proto/src/html_render.rs`, the `!group.contains(char::is_whitespace)` check) does not read back. The block then shows as words in the sent bubble, and the group never locks after a reload.
   - Fix: in `clean_pick`, collapse whitespace and drop control characters in the label and name, and refuse a code or group that has whitespace or `" = "`/`" ("`.

10. **Low. A misplaced doc comment and test order in `crates/harness/src/mock.rs`.**
    - `MOCK_PICK_PAGE` was inserted between `/// One tools/call over a fresh zeron mcp stdio server` and `async fn mock_mcp_call` (`:1281-1283`). That line now documents the constant, and `mock_mcp_call` has lost its doc.
    - The new test sits above `use super::*;` in `mod tests` (`:1526`).
    - Fix: move the constant and `mock_page_input` above the doc line, and move the test below the `use`.

11. **Low. rustfmt churn left in `crates/engine/tests/thread_tools.rs:3166`.** The file was rustfmt-clean at `ebb810c` and is not now: `rpc.handle(…, publish(outside)).await,` wants `.await` on its own line. Fix: format that file through stdin. The other crates files match their base state (agent.rs and mcp/src/lib.rs were already unclean by the same amount at base).

12. **Low. Comments beyond a one-line why.**
    - The diff adds about 260 comment lines. Among them:
      - the 30-line call list at the head of `apps/zgx/src/html_pages.rs`;
      - the headers of `ds/html_card.luau` (22 lines), `ds/html_picks.luau` (18), `ds/html_api.luau` (19) and `screens/chat/pages.luau` (13);
      - multi-line prop docs in `ds/transcript.luau` (`pages`, `Block`);
      - multi-line `///` on the new proto items.
    - Cut them to one-line whys. Fix the false ones first (finding 1).

13. **Low. A file outside the owned scope, and a schema gap in the out-of-list mcp edit.**
    - `ds/user_message.luau` (pick chips on a sent message) is not in the brief's owned scope. It is needed, but the report should name it as outside scope.
    - `crates/mcp/src/lib.rs` is outside the brief's file list, but the brief asked the delegate to find where the tool's params and description live. That is this file: without it, `path` is rejected by `additionalProperties: false`, and the skew reply has nowhere to go. The edit is minimal and correct: schema, description with `PICK_GUIDE`, forwarding, `stale_engine_reply` on the error, and the fake-engine test.
    - One gap in it: `path` has no `maxLength`, while `html` and `url` have one. Add one (4096).

14. **Low. While the sheet shows a live page, the inline live view keeps running.** `ds/html_card.luau:704` reads `sheet:peek()` inside a `ui.presence` keyed only on reach and nonce, so opening the sheet does not swap the inline view out. Two views load the dev server at once. Fix: key the presence on `sheet:get()` as well.

15. **Low. Each card re-runs a host call on every change to the transcript.**
    - Where: the `ui.effect` at `ds/html_card.luau` (`picks_state` → `api.picks` → `ui.call_sync("html.picks_state")`). It reads `messages:get()` through `pages.sent`.
    - What it costs: every streamed token reruns `sent_of` over the whole list and a JSON build in Rust, per mounted card. It adds no frames, but it is CPU while a reply streams.
    - Fix: compare the Luau state (chosen, sent and locked, as a string) before calling the host.

16. **Low. Smaller differences from the decision or gpui.** Each of these is a shot or a one-liner.
    - `M.ink()` gives `#c0357a` for `#ec83b7`, not the decided `#c0347a` (rounding in `from_hsl`). The comment at `ds/html_picks.luau:173` claims `#c0347a`.
    - After a partial send with C chosen but unsent, the count still reads "2/3 sent" (`ds/html_card.luau:223` returns before the chosen branch).
    - A free pick's code chip holds the whole label (up to 120 characters), with no truncation (`M.Code`, `ds/html_picks.luau`).
    - The sheet is sized to the window (`ds/html_card.luau:295-305`), not to the pane, in a split.
    - The host's page cache (`PAGES` in `html_pages.rs`) is never evicted (up to 512 KB per page).
    - On a host without `html.live`, a live card renders as nothing.
    - A typed message that starts with `Picked in "x":` and then `- y` lines is shown as chips (`extract_picks`).

## Checked, no finding

- `path` reading (`crates/engine/src/rpc.rs:2639`, `workspace_page`):
  - It canonicalizes the chat root and the joined path and requires `starts_with(root)`. That refuses `../`, absolute paths outside the root, and symlinks leading out.
  - It refuses a root that is the home folder, and it requires `.html`/`.htm`, a regular file and at most 512 KB.
  - The existing engine test `a_workspace_page_never_reads_past_the_chat_folder` covers traversal, absolute paths and symlinks. The new thread_tools test covers the RPC route and binding by path.
  - The agent can already read files itself, so the narrow window between the check and the read crosses no boundary.
- `crates/ui/src/html_render.rs` adapter:
  - It maps the same gpui roles field by field, including `hover = theme.wash(0.08)`, `font_sans`/`font_mono` (SharedString `to_string()`), `code_font_size` (f32), and `MD_TEXT_SIZE`/`MD_LINE_HEIGHT` (f32 consts).
  - Each public function keeps its signature and callers (`html_card.rs:859,897,1283`, `preview_host.rs:71`, `inline.rs:366`).
  - Nothing removed is referenced elsewhere in `crates/ui`.
  - `html_open.rs` re-exports the moved items under their old names. `title_from_html` is imported into the tests, `Path` is still used by `reveal`, and transcript.rs's uses still resolve.
  - It reads as compiling, with output unchanged. `cargo check -p zeron-ui` stays on U23-M9.
- Shared CSS and bootstrap:
  - Proto's `theme_css`, `theme_variables`, `attributes_script`, `retheme_script` and `themed_page(…, "")` are gpui's old code with `Hsla` replaced by `Rgba`.
  - The same rounding, order, fixed colors, type scale and script order (attributes, SIZE, EDGE, ACTIVITY) are kept.
- Skew reply: placing it in the MCP server is right, because the new `zeron mcp` is spawned against the old running engine. The two old error strings it matches are the two that `ebb810c`-era and pre-optional engines give.
- Esc closes the sheet and the chooser (tested). Click outside is the modal's and the menu's own, so it stays on the Mac list.
- With a settled card and a filled tray, the Luau side runs nothing: `ui.after(700)` only follows a placement, and live servers are probed only on mount, Reload, Retry and error.
- Strings: all 29 new keys are in both en.json and zh-Hans.json, and `locale_en.luau` matches.
- No v2 copy of a changed file exists, except `lane_tab.luau` and `composer.luau`, which are untouched.
