---
name: zeron-html-render
description: "t3-style html_render/html_preview (agent HTML pages live inline in the thread), first merged bf480c84 2026-10-07; w225 split model (native where uncovered, snapshots under chrome) merged local main 1575e216 2026-10-16, not pushed; gotchas and the Dev proof recipe"
metadata:
  node_type: memory
  type: project
  originSessionId: 14dbd311-cc1a-4a33-989e-8bdf2b8a0568
  modified: 2026-11-05T22:51:13.216Z
---

Agent HTML pages inline in the transcript (t3code #15968 port, Reina picked a LIVE WKWebView, decision d95, bundle html-render, w176). Merged to local main at bf480c84 on 2026-10-07, not pushed.

- Doc never carries the HTML: the engine stores `uploads/html/<chat>/<sha>.html` and stamps `html_render {path,title,height}` on the Tool part (like `bind_delegates`). Forks/side chats get their own copies (`adopt_pages`); chat delete removes the folder.
- `render_row` runs while the list's RefCell is borrowed: never call `list.viewport_bounds()` there (panic); capture it in `Transcript::render`.
- Windowless WKWebView renders and snapshots fine, but `requestAnimationFrame` never fires there (use setTimeout); give it a real https base URL or uncaught errors read "Script error.".
- Links open only within 1.5s of a mouse-up in the card. Reina chose (2026-10-07) that a clicked card KEEPS keyboard focus until a click elsewhere; do not "fix" the click-card-then-type flow. cua `pressKey` reaches Dev bundles (typeText does not).
- 2026-10-16 w225, merged local main (e53aa85c, then hotfixes 864ab11b + 1575e216, not pushed): opt-in --font-size-*/--hover/--surface-treatment vars, and a split render. The WKWebView shows natively (alpha 1, layer mask = input region) where no transcript chrome covers the card; the card paints WebKit snapshots only in `covered_parts` (under titlebar, composer, pills). Snapshots run only while covered, never while the transcript wheel-scrolls (WHEEL_SETTLE), hide while the page scrolls inside (else rows tear at the seam), plus one after didFinishNavigation. At the page's inner scroll edge (EDGE_SCRIPT) the wheel goes to the transcript; inline pages get overscroll-behavior:none.
- Why not full compositing (upstream research branch, first w225 cut): every frame notified the Transcript (full re-layout, 30 Hz), and hover/typing/inner scroll showed 2-3 frames late. Reina called it "rất lag" in Dev 41, but Dev 41 was a DEBUG build with ZERON_VISUAL_DEBUG: always hand her a release Dev bundle for feel checks.
- Dev proof: `ZERON_MOCK_HTML_RENDER=<page.html>` (re-read each mock run) + `ZERON_MOCK_HTML_HEIGHT`; `ZERON_FRAME_STATS=1` logs draw p50/p95; `ZERON_VISUAL_DEBUG=1` logs placement, arm/disarm, snapshots. Synthetic wheel (CGEvent postToPid, cua scroll) never reaches GPUI and cua clicks never arm a page, so scroll and pointer proofs need Reina's hand. Tools in `.maestro/topic/html-visuals-compare/tools` (mkdev.sh N/PORT/BIN, chat.sh, run.sh, winid, scrollpid).

- 2026-11-06 Reina asked to fix the read-back: `html_render` has no `path` (only `html_preview` does), so showing a written page means reading it and resending it, and `url` answered `bad params: missing field html` from an engine older than the installed app ([[zeron-engine-outlives-app-update]]). Planned in zgx port U23. Until then: `html` inline, and a local server only helps once the engine is current.

**Why:** these traps cost two Dev rebuild cycles each.
**How to apply:** reuse the inline host for any future native view inside the transcript; see [[zeron-fork-worktree-and-dev-bundle]].
