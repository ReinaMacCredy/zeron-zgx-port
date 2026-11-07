---
name: zeron-ask-user-multiselect
description: "zeron mcp ask_user tool (multiSelect questions for every harness) at 6ec6b85f local main 2026-09-28, not pushed; why it exists and the scratch-engine proof recipe"
metadata:
  node_type: memory
  type: project
  originSessionId: db572f86-8350-423e-bfde-d4d583ffebea
  modified: 2026-09-28T06:03:41.447Z
---

Codex's built-in `request_user_input` has no multi-select at the protocol level (options "mutually exclusive"), so Reina asked for multi-select on "every agent". Fix: `ask_user` on the `zeron mcp` server (Claude, Codex, ACP mount it; OpenCode does not, but its native question maps `multiple`). Engine RPC `AskUser` authenticates with the run secret, calls `Sessions::raise_input`, settles the card after 25 min (under the 30-min MCP ceiling). The UI wizard already supported multi_select; no UI change. Merged fast-forward to local main 6ec6b85f 2026-09-28, not pushed.

Live proof driver: `/tmp/zeron-askuser-lab/drive.py <bin> <harness>` (scratch `zeron headless` on port 27791, seeds space+chat via rpc_probe, answers the card with two labels). Codex runs failed on the account usage limit (until 2026-10-05), so the proof used claude-code. The Codex model choosing `ask_user` over its native tool is unverified.

**Why:** the question gap was on Codex's side, not Zeron's UI; this is easy to misdiagnose as a UI bug.
**How to apply:** for question/input features, check the harness's own tool schema first. See [[zeron-thread-tools-lab-and-sweep-gotchas]].
