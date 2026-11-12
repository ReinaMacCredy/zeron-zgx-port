---
name: zeron-computer-use-codex
description: "Codex-parity computer use (w182, bundle computer-use-codex, d96-d101) merged to local main e17efe97 2026-10-07, not pushed; one `computer` JS tool on QuickJS, Esc no longer stops, Codex cursor, ring/strip removed; three owner live checks open; key gotchas"
metadata:
  node_type: memory
  type: project
  originSessionId: 8e78bfe6-b300-4e3e-8d96-0a2b7486901a
  modified: 2026-10-07T10:16:15.343Z
---

Merged to local main as e17efe97 on 2026-10-07; not pushed. The bundle `computer-use-codex` stays open for the owner checks. Its decisions are d96 (supersedes d58), d97 (supersedes d57), d98 (supersedes d64), d99, d100 and d101.

**What it built:**
- **The `computer` tool (d99).** On macOS it is the only advertised computer tool. It runs JavaScript with Codex's `cua` API in a per-chat QuickJS REPL (`crates/engine/src/computer/js_tool/`). Each `cua` call re-enters `computer_action`, so it hits the same consent, refusals and Settings > Tools switches as a typed call.
- **Escape (d96).** Escape is now ordinary user input. The only stops are the composer Stop and the menu bar "Stop Using <App>".
- **Cursor (d100).** The driver draws the zeron.codex cursor: wallpaper fog, scoot motion, and a bounded swing while loading.
- **Surfaces (d97, d98).** The ring, pill and strip are gone. Approval is an in-thread card.
- **Observation.** Codex-style tree text with diffs.
- **Browser (d101).** The signed-in Chrome profile is reachable through `existing_profile`, with a card in every permission mode.

**Owner live checks still open:**
- a hardware Escape, or her own typing, during a drive;
- the menu bar item (the notch hides it);
- a real Chrome profile attach (recipe in `/tmp/codex-cu-probe/slice6-report.md`).

**Why:** Reina asked for "y chang codex", meaning tool, takeover and UI identical to Codex, including the cursor.

**How to apply (gotchas):**
- Agent-tool `isolation: worktree` branches start from upstream `origin/main`, not local `main`. All four agents had to run `git reset --keep main`. Say so in the agent prompt.
- Claude Code renders only `structuredContent` when a result has it, and drops the text blocks. Never return structuredContent from a text-first tool.
- Tool outputs never enter the doc (`crates/doc/src/parts.rs`, journal only), and the Claude normalizer emits `output: None`. A transcript feature must ride a whitelisted call badge instead: see `computer_badge` / `stamp_computer_summary`.
- Self-test recipe: re-sign a copy of `/Applications/Zeron.app` as `sh.zeron.app`, install `target/debug/zeron` and the freshly built driver, and launch the binary with `ZERON_DATA_DIR` and `ZERON_IPC_PORT=49901`. Use `ZERON_OPEN_CHAT=<id>` only after the chat has persisted (wait about 6 s after createChat before restarting). Script: `/tmp/codex-cu-probe/selftest.sh`. Related: [[zeron-computer-selftest-harness]], [[zeron-computer-use-design]].
