---
name: zeron-inherited-autocompact-env
description: "Claude chats compacting at ~267K with the ring at 27% = CLAUDE_CODE_AUTO_COMPACT_WINDOW=300000 inherited by Zeron.app; build_command now strips it (2026-10-23, uncommitted at write time)"
metadata:
  node_type: memory
  type: project
  originSessionId: e3b1c9e7-2b29-4044-a6fa-b904b9fef775
  modified: 2026-10-23T00:17:42.203Z
---

2026-10-23 Reina: "autocompact fired at the wrong time" in chat 4f034fb1 (ring 27%). Every "Context compacted · ~268K → ~19K" was the CLI's own auto-compact at 300K - 33K headroom. The running /Applications/Zeron.app (pid launched by swap-61ba9eea.sh via `open`) carried `CLAUDE_CODE_AUTO_COMPACT_WINDOW=300000` in its env, and every Claude child inherited it, overriding the chat's `autoCompact: auto` (1M) pick that the ring measures against. Source of the var: `~/.zshrc:216` alias `ca` (terminal Claude); an agent shell with it ran the swap script and `open` passed the env to the app. Self-perpetuating: agent shells under a poisoned app relaunch it poisoned.

Fix: `ClaudeHarness::build_command` env_removes `CLAUDE_CODE_AUTO_COMPACT_WINDOW` and `CLAUDE_CODE_DISABLE_1M_CONTEXT` before `launch.apply` (instance env still wins). Check a live app with `ps eww -p <pid> | tr ' ' '\n' | rg COMPACT`.

**Why:** a later "compacts too early / ring disagrees" report should check the process env first. **How to apply:** see [[zeron-context-controls]], [[zeron-idle-compaction]].
