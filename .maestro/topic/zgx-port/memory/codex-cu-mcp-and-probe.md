---
name: codex-cu-mcp-and-probe
description: "codex-cu user MCP server (Codex cua_repl) registered 2026-10-07; outside Codex, browsers need x-codex-turn-metadata and app approval comes as MCP elicitation; stdio probe client recipe"
metadata:
  node_type: memory
  type: reference
  originSessionId: 8e78bfe6-b300-4e3e-8d96-0a2b7486901a
  modified: 2026-10-17T08:22:15.802Z
---

On 2026-10-07 `codex-cu` was registered at user scope with the command, args and env of `cua_repl` from the unified-computer-use plugin 26.928.20755. Its tools are `js`, `js_reset`, `js_add_node_module_dir` and `turn_ended`.

The comparison report is at `docs/research/codex-cu-vs-zeron/REPORT.md`. Its Codex UX evidence is in the bundle `.maestro/bundle/computer-use-codex/codex-ux-findings.md`. The parity build that followed is [[zeron-computer-use-codex]].

**Why:** two things break codex-cu outside Codex:
- Browser calls need `_meta["x-codex-turn-metadata"]={session_id,turn_id}` on every `tools/call`.
- Sky asks for each app's approval through `elicitation/create`.

**How to apply:**
- To probe Codex outside Codex, use the stdio client at `/tmp/codex-cu-probe/client.py`. Server request ids collide with client ids, so treat a message as the reply only when it has no `method`.
- Capture Codex's cursor with `screencapture -l <Software Cursor window id>`. It is a 126 pt window owned by "ChatGPT Computer Use", and it is hidden whenever its target is occluded.
- Never drive the Codex and Zeron drivers on the same desktop in one turn.
- 2026-10-17: `mcp__codex-cu__js` with `getApp` on an app not yet approved hangs the full 1800 s MCP
  timeout, because this session never answers Sky's "Allow Computer Use to use X?" elicitation
  (timeout_ms is ignored). It is not an off-screen-window bug. Use
  `.maestro/topic/cu-huge-ax-tree/cxprobe.py` (spawns cua-repl with the codex-cu env from
  ~/.claude.json, accepts only allow-listed apps, has its own timeout). codex-cu js also cannot write
  files under the repo (EPERM); return text instead.
