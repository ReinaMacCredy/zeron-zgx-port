---
name: zeron-native-browser-control
description: "computer_zeron_browser (agent drives the real WKWebView tab) local main 31cc5419 + 5cb0b31c 2026-09-28, not pushed; callAsyncJavaScript not evaluateJavaScript; native fixture command; 3 open review notes"
metadata:
  node_type: memory
  type: project
  originSessionId: 4e064a8d-2a45-49b7-8b43-9bf72d0d37e5
  modified: 2026-09-28T01:47:13.924Z
---

`computer_zeron_browser` (macOS only) lets an agent drive the task's own Zeron WebKit tab; Developer access (Settings > Computer, default off) gates page JS + partial console/fetch/XHR diagnostics. Fast-forwarded into local main at 31cc5419, follow-up 5cb0b31c (Escape covers open/navigate tabs), 2026-09-28, not pushed. Bundle: `.maestro/bundle/native-browser-control` (resume from its NOTES.md).

**Why:** Reina tests localhost in the built-in browser and wanted agents on the same tab and session; full CDP is impossible on WKWebView, so it is labeled partial.

**How to apply:**
- WKWebView `evaluateJavaScript` cannot return a Promise ("unsupported type"); `automation_eval` uses `callAsyncJavaScript` with `return <script>;`, so every script must be a single expression.
- Native proof without Zeron Dev or foreground input: `ZERON_NATIVE_CONTROL_FIXTURE_ONLY=1 cargo run -p zeron-ui --features browser-fixture --example browser-fixture -- /tmp/out` writes native-control-report.json + PNG.
- Adding a computer tool breaks count/budget tests: tool_permission names count, catalog registered/advertised (cfg macOS), tool_calls catalog count, guidance <= 3800 bytes.
- Open review notes awaiting Reina: navigate allows non-loopback URLs on owned tabs; developer gate lives in the UI host; Escape tap stays armed after browser admission ends.
- Related: [[zeron-computer-use-design]], [[zeron-computer-selftest-harness]].
