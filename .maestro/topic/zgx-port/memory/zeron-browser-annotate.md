---
name: zeron-browser-annotate
description: "T3-parity browser annotate replaces Take over (95e662be); 2026-10-18 fixes: attach-only, previous CSS values untrusted, readable names/sources only, label inside crop, Appshot card scrim deferred; local main, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 1bd79a90-4e7d-44b6-bf05-8786b1fdbb2c
  modified: 2026-10-18T13:55:47.380Z
---

Browser toolbar pencil "Annotate" (T3 PickPreload port + react-grab 0.1.32) replaced "Take over"; merged to local main 95e662be on 2026-10-17, not pushed. "Resume agent" shows only while `control.paused`; annotate pauses the agent and restores only the pause it took (`AnnotationState` in `crates/ui/src/browser/annotate/mod.rs`).

Non-obvious constraints:
- The overlay runs in an isolated WKContentWorld behind a closed shadow root with `isTrusted` checks. A page-world overlay let a hostile page pre-define `__zeronAnnotate` and auto-send a forged turn (proven, fixed in 0ecbe17b). The page-world grab bundle may only fill element context, merged by id.
- React source locations need `evaluateJavaScript`; callAsyncJavaScript frames carry no file location. getElementContext needs the devtools hook installed at document start (2.4 KB on every page).
- JS bundles are committed `*.generated.js`; regenerate with `scripts/build-browser-annotate.sh` (bun). cargo never needs bun.
- Page context goes into the Appshot (untrusted) block; comment and requested style values become user-authored draft text. Previous CSS values are page-controlled, so they ride the untrusted block ("before requested changes:" per element).

2026-10-18 owner said "fix all" (after Reina's GitHub demo):
- Annotate is attach-only: Cmd+Enter no longer sends (a page can execCommand text into the comment). The `send` field, `Submission`, and the `annotate-send` debug dialog are gone.
- grab.ts keeps a component name only if `^[A-Z][\w$]{2,}$` and a source frame only if its functionName passes that and bippy `isSourceFile` accepts the file (drops node_modules, /dist/, hashed chunks, and hashless minified bundles via the minified function name).
- The crop unions the element labels; labels are clamped inside the viewport.
- The Appshot card "dark band" was the bottom scrim painting under the image sprite (shared card, every Appshot). Fixed by wrapping the scrim+provenance in `gpui::deferred` and rounding its bottom; root cause inside zui not found.

Proof recipe: `.maestro/topic/browser-annotate/proof/fix-bundle.sh` + `fix-capture.sh` (Dev 33, ZERON_ANNOTATE_DEMO, `react-demo/prod.html` is a minified production page). Still not driven live: Region/Draw/Erase. Not compiled: Windows/Linux.

Related: [[zeron-native-browser-control]], [[zeron-appshots-synara-clone]].
