---
name: zeron-agent-terminal
description: "zeron mcp `terminal` tool (list/read/send/open over engine PTYs) + terminal selection auto-staged as a composer quote; 3a4c6145 local main 2026-10-02 not pushed; headless screen drops PtyWrite; WriteTerminal base64 trap; known ownership gaps; denylist-by-point proof gotcha"
metadata:
  node_type: memory
  type: project
  originSessionId: 92283a55-ee49-4d1d-b95f-eb5854499495
  modified: 2026-10-02T06:49:02.975Z
---

Reina asked (2026-10-02) for agents to drive Zeron's own terminal (Cmd+J) natively, not via computer use, and to know what she selected there. Fast-forwarded to local main 3a4c6145, not pushed. Card w127 (children w128-w130).

- Shape: `terminal` in crates/mcp (not a computer tool, so it follows the harness permission mode like Bash). Engine RPCs ListTerminals/ReadTerminal/SendTerminalInput/SetTerminalSelection/WatchAgentTerminals; OpenTerminal gained `command` + `agent`. Engine keeps a headless alacritty `Screen` per PTY (crates/engine/src/terminals/screen.rs).
- The headless screen must drop `Event::PtyWrite` (the UI emulator already answers DSR/DA) and must be resized wherever the PTY is.
- Never send plain text through `WriteTerminal`: its lenient base64 decode turns words like `make`/`test` into garbage. Agent input goes through SendTerminalInput.
- Selection: terminal panel mouse-up stages a `Quote::terminal` (fixed id, own block header "Selected text from this chat's terminal (quoted):", own badge extractor) and pushes the text to the engine. One send consumes the quote; the highlight and engine copy stay.
- Known gaps, not fixed: canvas terminals are owned by `space-canvas:<id>` key; CreateWorktree setup-action terminals never get assign_chat; WatchAgentTerminals is local-engine only (remote chats get no tab).
- Proof recipe: scratch `zeron headless` (ZERON_HARNESS=mock, port 27731) + rpc_probe createChat/OpenTerminal + `/tmp/zeron-agentterm-lab/drive1.py` driving `zeron mcp --chat`; raw `target/debug/zeron` with same data dir/port + ZERON_OPEN_CHAT; `computer_click` count 3 selects a terminal line. Clicks are refused by point when ANY denylisted window (System Settings) covers that desktop point, even if the target window is pid-routed.

**Why:** the next session extending this should not rediscover the decode trap or the gaps.
**How to apply:** extend via the engine RPCs, keep chat ownership checks engine-side. Related: [[zeron-thread-tools-lab-and-sweep-gotchas]], [[zeron-native-browser-control]].
