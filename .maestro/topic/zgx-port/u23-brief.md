# Brief: U23, 2i html_render, html_open and option picks

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U22 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, `## Chat header and transcript` > `### HTML cards`, and html rows elsewhere (grep `html_render`, `html_preview`, `html_open`). Update the verdict cells of the rows you work on.
SPEC: `.maestro/bundle/zgx-port/SPEC.md` "U23". Locked: `.maestro/topic/zgx-port/DECISIONS.md` sections "2026-11-06, html_render in U23" and "2026-11-06, option picks land in the composer, in U23" (both mockup answers and the Lead's partial-send default). Mockups: `.maestro/topic/zgx-port/mock/html-pick.html`, `mock/html-pick-open.html`, source in `mock/html-pick-src/`.

## Behavior to deliver

1. An `html_render` card runs inline in a zgx transcript, as gpui's `crates/ui/src/transcript/html_card.rs` does: globe, title, expand, the page live above the reply, height following content and capped at the agent's, unavailable note, the live localhost card (label, Reload, open in browser, "X is not responding" with Retry, "Running on X" on another device), the expanded sheet (title, Live and Source, Close, Save .html, Open in browser). zgx's `ui.webview` is WKWebView on macOS and WebKitGTK on Linux (opened at run time; without it pages are placeholders). Memory: `zeron-html-render`, `zeron-html-open-card`, `zeron-html-demo-headless-walk`, `zeron-canvas-right-pane` in `.maestro/topic/zgx-port/memory/`.
2. The host moves out of `crates/ui`, not copied. The theme-to-CSS variables, the bootstrap injected at the start of `<head>`, and the height rules live in `crates/ui/src/html_render.rs` (gpui types: `Hsla`, `Theme`) over `crates/proto/src/html_render.rs`. Move the gpui-free part (CSS variable names and values from plain RGBA, font stacks, bootstrap assembly, clamps) to a shared place both apps use (`crates/proto/src/html_render.rs` or a new small crate under `crates/`, member of the root workspace and a path dependency of `apps/zgx`), and leave `crates/ui/src/html_render.rs` a thin adapter from gpui colours. This unit may edit `crates/proto`, `crates/ui/src/html_render.rs`, `crates/ui/src/html_open.rs`, and a new crate. You cannot compile `crates/ui` here (gpui, no disk): keep its edit minimal and mechanical, and put `cargo check -p zeron-ui` and gpui's html tests on the Mac list.
3. `path` on `html_render`, as `html_preview` has, so the agent shows a page file it wrote without reading it back and resending it (Reina, 2026-11-06). Find where the tool's params and description are defined (`crates/proto/src/html_render.rs`, `crates/proto/src/tools.rs`, the engine's tool handler, the mock in `crates/harness/src/mock.rs`), add `path` (exactly one of `html`, `path`, `url`), read the file on the engine side, and test it with `cargo test -p zeron-proto` and the engine's own test for the tool if building `zeron-engine` tests fits the disk (root workspace, `cargo test -p zeron-engine <filter>`; never build `zeron-ui` or the `zeron` package). The tool's description tells the agent to use `data-zeron-pick` buttons when offering options.
4. The `url` route must work against the engine that serves it: a stale engine answered `bad params: missing field html`, so the client's reply to that error names the skew (engine older than the app, restart it) instead of the raw error.
5. html_open card under a reply naming a `.html` file (`crates/ui/src/transcript.rs:10062`, `crates/ui/src/html_open.rs`): Website, path, page title, Open in split button with app icon and chooser, Reveal and Copy path, disabled states.
6. Option picks, locked: buttons marked `data-zeron-pick`, `data-zeron-group`, `data-zeron-label`; a click places the pick in a tray above the composer's input (the composer's carried tray with a new kind), one fixed slot per group, swap in place, clear by re-click or the slot's x; the flight from button to slot (480 ms; under reduced motion or a covered button, the slot lights up); a page never sends; after send the card keeps the record and the message carries the chips and note; the agent receives the note, then `Đã chọn trong "<card>":` with one `A = A2 (label)` line per group, `Chưa chọn: ...` for unanswered groups, answered groups lock, the count reads `2/3 đã gửi`; no groups means free chips and `- label` lines; six groups wrap to two rows; drafts keep unsent picks over a reload (find out whether drafts can hold the kind); light accent #c0347a, dark #ec83b7. Do not depend on rAF or `transitionend` inside the page.

## Habits

- Idle 0 frames with a settled card; a live card does not tick the app.
- Click outside closes the sheet and the chooser; Esc first.
- A page cannot send, focus the composer, or forge a click into the app: prove it with a test that posts a forged message.

## Keep

U15 to U22 as landed. zgx's strengths: private text, Find in chat, plugins, themes, zh-Hans, the 6-pane tree (narrow pane: options stay in two columns, the tray keeps codes only). The iPhone composer is out of scope.

## Owned scope

`crates/proto/src/html_render.rs`, `crates/proto/src/tools.rs` for the tool, the engine's html_render handler, `crates/harness/src/mock.rs` for a mock page, `crates/ui/src/html_render.rs` and `html_open.rs` as a thin adapter, a new shared crate if you make one, `apps/zgx/src/**`, `apps/zgx/ui/ds/**` new html files, `ds/transcript*.luau`, `ds/composer*.luau`, `screens/chat/**`, v2 copies, fixtures, tests, locales. Excluded: `.maestro/bundle/**`, `ds/sidebar.luau`, the rest of `crates/ui`.

## Proof

Rust tests: the shared CSS and bootstrap (same output as gpui's for a fixed theme: compute gpui's expected strings by reading its code), `path` reading, the skew message, the pick message format. Luau tests: card states, sheet, html_open, tray slots, swap, clear, lock after send, partial send, reload, forged message refused. Falsify the pick format and the lock. Visual and webview parts (page live in a real webview, flight, colours, both themes, narrow pane, side by side with gpui `Zeron Dev 72`, the real WKWebView host by hand) go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u23-report.md`. Working tree only, nothing committed. Name every `crates/**` file changed so the Lead can verify and commit them.
