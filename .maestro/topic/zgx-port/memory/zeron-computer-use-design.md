---
name: zeron-computer-use-design
description: "Computer use for Zeron (clone of Synara's Cua-based Computer) - where the design lives (bundle computer-use, w88, d33-d41), the owner's non-negotiables, and the facts a new session must not re-derive"
metadata: 
  node_type: memory
  type: project
  originSessionId: 270db930-99b2-4043-9a6e-673d67e6bd22
  modified: 2026-09-28T13:08:59.570Z
---

Design locked 2026-09-22 with Reina; source at `tmp/synara/`. BUILT and MERGED to local main as 29ed6e96 on 2026-09-23 (not pushed); owner-only live checks (grants, Codex after its usage limit, iPhone) are listed in the bundle NOTES. The contract is the maestro bundle `.maestro/bundle/computer-use/` (SPEC rev 6, NOTES, VERIFY, review-1..7 reports) on work item w88 with decisions d33-d48; resume from `maestro bundle show computer-use` and NOTES.md, never from this note.

Owner non-negotiables (her words):
- "port full nghĩa là clone all ! never mvp" (d35). Never present a slice or MVP cut. Phases P0-P5 are build order only.
- Driver owner "như synara" (d33): Zeron.app UI spawns cua-driver, holds TCC; engine never touches the driver.
- Consent "cách 2 ... bypass/yolo hoặc auto thì auto chấp nhận" (d34): one card per turn in Ask only; engine-owned state, not the Claude handler.
- Driver vendored as source (d36) and built with the exact pinned 1.97.1 (d40); Settings page with Cursor colors + Preview included (d37); flip of computer_control defers to turn boundary (d38); remote viewers get still preview (d39); first registered UI is the host, second refused, proofs on a Dev bundle with its own engine (d41).

Facts settled by two review rounds that a fresh session would otherwise get wrong:
- Synara's catalog is 43 tools (28 advertised + 15 hidden, callable by exact `tools/call` name), not 26.
- Synara's 3,159-line Swift helper (`apps/desktop/native/appsnap/`) holds the SCStream tap, physical-Escape classifier and `ReleaseHeldInput`; it must be rewritten in Rust in-process, with precedents in `crates/ui/src/browser/macos.rs` and gpui's `screen_capture.rs`.
- cua-driver is its own Cargo workspace; only `-p cua-driver` builds from the subtree; patch applies at `-p4` on `7fe7c33`; Homebrew cargo shadows rustup here.
- `zeron_rpc` has no server->client request primitive; the engine<->host wire is new (host stream + reply + HostRegistration guard).
- Zeron's MCP server is text-only, drops notifications and serves sequentially; P3 changes it.
- Codex answers MCP elicitation with -32601 today; likely a pre-existing thread-tools defect on Codex Ask/Auto, confirm with one live turn before P3.
- Settings toggle is read LIVE at every send (Synara ed18cda91, 2026-09-20); `/computer-use` activates one user-authored turn only; no per-chat control. Round 2 got this wrong from a stale comment; check Synara's send path, never comments.
- Reina's real use (from ~/.codex/sessions): computer use asked in natural language, usually as a deferred last step, often delegated to a separate verifier peer, with typos ("computer ué"). Hence d45 Settings-on Codex-style, d46 one engine-side Settings value on the Mac, d47 agent-created threads get the catalog when Settings is on.
- d48 is SUPERSEDED by d61 (2026-09-28): the typed-words gate still works, but a user click on the composer strip or menu bar also grants foreground, including in delegated threads.
- UI redesign 2026-09-28 (bundle `computer-use-ux`, w113, d56-d66): Zeron-native surfaces over the unchanged engine. Four presence signals, Stop/Esc revokes the desktop and the agent continues, a quiet-input requery then resume, two preview placements switched in Settings (no pane), transcript group without the ON card, consent on the strip. d66 makes the foreground grant per app. BUILT and merged to local main as 4bb65b34 (not pushed). Resume from that bundle's NOTES for UI work; see [[zeron-computer-use-ux-gotchas]].
- The device relay serves the FULL RPC surface to the user's other devices (start_host_relay); `forwardable` is outbound only, so it protects nothing inbound.
- Synara is pinned at f04341a67 for this clone; consent gates only COMPUTER_APPROVAL_REQUIRED_TOOLS (mutations + clipboard read); d44: clipboard read auto-accepted in Auto and Full.

**Why:** the design cost a full session of forks and two review rounds; re-deriving any of it wastes another.
**How to apply:** read the bundle first; do not re-ask d33-d47 or d56-d64 (UI: bundle computer-use-ux); coordinate with live peers before touching `crates/harness`, `crates/proto/src/agent.rs`, `crates/ui/src/composer.rs`. See [[zeron-fork-worktree-and-dev-bundle]] for the proof surface.
