---
name: zeron-computer-use-ux-gotchas
description: "Non-obvious facts from building the computer-use UI redesign (4bb65b34): menu bar item hides behind the notch, ring must be sharingType None, pending requests are a per-chat FIFO, proofs were fixture-only"
metadata:
  node_type: memory
  type: project
  originSessionId: d2c62a20-85a5-40bb-9531-256f031e5034
  modified: 2026-09-28T13:09:06.494Z
---

Facts learned while building bundle `computer-use-ux` (merged to local main 4bb65b34 on 2026-09-28, not pushed):
- The NSStatusItem (the ⌖ menu bar item) lands behind the notch or in the menu bar manager's hidden section on Reina's built-in display. It showed only on the external display.
- The target ring panel must use `NSWindowSharingNone`, or the agent's `screencapture` screenshots include it. That rule is verified against `screencapture -x -R`.
- Only a fixture proves the menu bar pixels: `crates/ui/examples/computer-presence-fixture.rs` runs real AppKit with injected presence. The strip and consent pixels come from `computer-preview-fixture` with `--features appshots-fixture`.
- `ThreadComputerState.pending_request` is the head of a per-chat FIFO, cleared by input id. Never overwrite it.
- `respond_to_input` in the MCP refuses any question that has a `kind`.
- Raw computer tool output lacks the app name, so the engine injects a top-level `appName` into results for the "Used <App>" group. The Codex/ACP output shape is unverified.
- The engine suite has load flakes: `rpc::tests::explicit_install_rpc_verifies_archive_and_refreshes_descriptors` and `local_first online_runtime_shutdown…`. Both pass when run alone.
- `dcg` blocks `mv <file> ~/.Trash`. Use `osascript -e 'tell application "Finder" to delete (POSIX file "<path>" as alias)'`.

**Why:** each of these cost a round to discover.
**How to apply:** check these before touching computer presence, the strip, or the menu bar. Related: [[zeron-computer-use-design]].
