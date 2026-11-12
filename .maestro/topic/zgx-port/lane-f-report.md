# Lane F report: inline HTML page traps the transcript's scroll

Worktree `.maestro/worktree/lane-f`, branch `lane-f` off local main 279cc5610. Dev bundle N=87 (port 49887).

## Cause

- The inline page (`html_card.luau` -> `ui.webview`) is a native WKWebView over zgx's view. AppKit hit-tests a scroll to the WKWebView under the pointer, and WebKit keeps every scroll it gets (it rubber-bands a page that fits), so zgx's transcript never hears the wheel while the pointer is over the page.
- gpui avoided this (crates/ui/src/browser/inline.rs `input_monitor`). A local NSEvent monitor disarmed the page's input view on a wheel unless the page scrolls inside (`set_scrolls`) and is not at the edge it scrolls toward. EDGE_SCRIPT posts `{edges}`: bit 1 top, 2 bottom.
- zgx had no way to send a page's scroll to the app, so this needed a fork change. zgx also never heard the edges: the app's-world boot had no EDGE_SCRIPT, and the pick script's `window.ipc` shim forwarded only `height`.

## Fork change (zgx)

Both commits are pushed to `origin/zeron-fork` (94ed19e54 -> 734835b6f -> 9542cc621), on the lane rules' authorization (rule 7). Fork worktree: `~/Code/zgx/.maestro/worktree/lane-f`, branch `lane-f-scroll-chain`.

- `734835b6f` A page hands on the scrolls it can't use
  - `zgx::web_view::ScrollChain { up, down, left, right }`, plus `WebView::set_scroll_chain` and `scroll_chain`.
  - Luau `web:scroll_chain { up, down, left, right }`. nil means none, which is the default: a page keeps every scroll, so the browser panel and the html sheet are unchanged.
  - Types, docs/reference/native.md, a changelog.d entry, and a validation.md section.
  - macOS: `ZgxWebView` (the WKWebView subclass) overrides `scrollWheel:`. A scroll the chain lets through goes to `nextResponder`, up to winit's view, so zgx dispatches it at the pointer.
  - Latch per gesture:
    - A gesture that began over the page stays with it until the page reaches an edge it chains past. Then the rest of the gesture, momentum included, goes on and never comes back.
    - A gesture that began elsewhere (the page slid under a still pointer) goes on.
    - A page that chains every way hands the gesture on from its Began.
    - A mouse notch is decided per event.
- `9542cc621` A scroll's vertical part decides whether a page hands it on.
  - The first cut picked the dominant axis. One sideways-drifting event over a page at its top (which chains left, right and up) would have handed the whole gesture to the transcript.
  - Now the vertical part decides whenever there is one, as gpui did.
  - The probe also scrolls a page back up after a gesture left it mid-way.

Checks (fork, `CARGO_TARGET_DIR=~/Code/zgx/target`):
- `cargo test -p zgx --lib web_view::`: 3 passed.
- `cargo test -p zgx-desktop --lib native_host::webkit`: 5 passed (4 latch tests, including `a_scrolling_page_keeps_a_gesture_that_drifts_sideways`).
- `cargo test -p zgx-script --test state app_api::a_script_names_the_scrolls_its_page_hands_on`: 1 passed.
- `python3 scripts/macos_scroll_chain_probe.py` sends real AppKit scroll events (CGEvent -> `NSWindow sendEvent:`) over a WKWebView inside a zgx scroll view. All ok:

  | Step | View offset | Page scrollTop | What it shows |
  |---|---|---|---|
  | kept | 0 | — | the bug, with no chain |
  | fits | 224 | — | |
  | inside | 0 | 182 | |
  | edge | 669 | 720 (bottom) | |
  | back | 0 (reset) | 538 | WebKit still scrolls the page after a gesture left it mid-way |

- `cargo clippy -D warnings` on zgx and zgx-desktop (lib, tests, example) and zgx-script (lib, tests): clean.
- Pre-existing failures, not from this lane:
  - `types::engine_objects_methods_and_fields_are_typed` fails on `ElementUd caret_rect`.
  - zgx's `scene_jump_damage` test has clippy unused-mut errors.

## Zeron side

- `apps/zgx/Cargo.toml` and `Cargo.lock`: every zgx rev moved 94ed19e54 -> 9542cc621 (13 + 22 occurrences).
- `crates/proto/src/html_render.rs`: EDGE_SCRIPT also reports horizontal edges (bit 4 left, 8 right). gpui masks to top|bottom and is unaffected.
- `apps/zgx/src/html_pages.rs`:
  - The app's-world boot (`isolated_script`) now carries EDGE_SCRIPT.
  - The pick script's ipc shim forwards `{edges}` signed with the height nonce.
- `apps/zgx/ui/ds/html_api.luau`: `chain(web, edges)` calls `web:scroll_chain{...}`, wrapped in pcall because an older zgx or the fixture's fake web lacks it.
- `apps/zgx/ui/ds/html_card.luau`: a stored page's signed `edges` message sets its chain. The sheet's page keeps the default.
- Result:
  - A page that fits reports 15 (all edges), so every gesture over it goes to the transcript from its start, including the two-finger back/forward swipe.
  - A capped page taller than its frame scrolls itself and hands on at its edges.

Checks:
- `zgx test ui "pages:"` (lane CLI): 11 passed, including the new `pages: a page hands the transcript the scrolls it can't use, as its edges say`.
  - It covers the bit mapping and ignores unsigned or sub-frame messages.
  - Falsified: with `down` mapped to bit 1 it fails at chat_pages.test.luau:397.
- `zgx lint ui`: 0 errors, 5 warnings, all in pre-existing fixtures.
- `cargo test --bin zeron-zgx html_pages::` (apps/zgx, own target, rev 9542cc621): 6 passed.
  - The node leak harness now also runs a no-attack case that requires a signed `height` and `edges` (checked 28 on both channels).
  - node ran: no "not on PATH" line.
- `cargo test -p zeron-proto --lib html_render`: 17 passed.
- `cargo build --bin zeron-zgx` at 9542cc621: ok.
- Dev 87 (mock engine, `ZERON_MOCK_HTML_RENDER` + `ZERON_MOCK_HTML_HEIGHT=300`, launcher `scratchpad/dev87/run.sh`):
  - I placed a temporary named-state recorder inside `html_api.chain`'s pcall, after `web:scroll_chain` returned. It was reverted before the commit.
  - The real page in the real app called `scroll_chain` without error with `13` (top, left, right): a 1400 px page capped at 300, which can scroll down.
  - After I swapped in a short page, it called it with `15` (all: the page fits).
  - Dev 87 was quit (app and engine pids killed).
- Not checked in Dev 87: a real trackpad gesture over the page.
  - `app_drive scroll` dispatches inside zgx (`driver::scroll_across`) and never reaches AppKit's hit test.
  - `screencapture -l` was refused (no capture permission), so there is no shot of the native page.
  - From the memory note, not tried this session: CGEvent scrolls posted to another process never reach its window.
  - The real-AppKit-event path is proven by the fork probe instead.
  - Hand check for Reina, in the zgx app:
    - Two-finger scroll with the pointer over an inline page that fits: the transcript should scroll.
    - Over a capped tall page: the page should scroll to its bottom, then the transcript should continue.

## Left / notes

- **Dev server (live, `url`) pages still trap the scroll.**
  - A first cut (an isolated-world edge boot, an unkeyed `ui.web`, `on_message`) is in `f82b783f1` and reverted in `b6773da47`. It never ran in a real app: the mock harness's `ZERON_MOCK_HTML_RENDER` takes no URL.
  - The unkeyed web's lifetime after unmount was also unproven.
  - Doing it needs a `url:` mock input, then a Dev check that the web closes when its node goes.
- A gesture handed on mid-way reaches zgx as Moved without a Began, so there is no elastic overscroll for that gesture.
- Only the document's scroll is tracked. An inner `overflow:auto` box in a page that otherwise fits does not get the wheel. gpui's EDGE_SCRIPT had the same limit.
- The fork worktree `~/Code/zgx/.maestro/worktree/lane-f` matches origin/zeron-fork 9542cc621 and can be removed.
- The shared lane CLI was not rebuilt: the UI tests use the fixture's fake web, and the zeron code calls `scroll_chain` through `any`.

## Branch

`lane-f` (worktree `.maestro/worktree/lane-f`) on 279cc5610. Not merged.
- `f82b783f1` zgx: an agent's inline page no longer traps the transcript's scroll (zgx 734835b6f scroll_chain). Its subject still says "dev server pages too"; the next commit reverts that part.
- `b6773da47` zgx: a page's scroll that drifts sideways stays the page's (zgx 9542cc621), and dev server pages are left as they were.

The Lead may squash them when merging.
