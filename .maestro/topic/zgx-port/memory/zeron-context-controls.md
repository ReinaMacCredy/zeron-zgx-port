---
name: zeron-context-controls
description: "Claude auto-compact window + per-chat/profile tool sets + Context card, merged local main 48b7c825 2026-10-10 not pushed; CLI facts (launch-only window, 200K flag, deferred tools)"
metadata:
  node_type: memory
  type: project
  originSessionId: e423721e-3095-4428-ba7d-60d5724a6063
  modified: 2026-10-10T10:09:54.789Z
---

Merged to local main 48b7c825 on 2026-10-10 (not pushed). Bundle `.maestro/bundle/context-controls` (NOTES.md has all probe facts), mockups and probes in `.maestro/topic/claude-autocompact-window/`.

- autoCompact model option (auto/300k/400k/600k/800k) launches `--settings {"autoCompactWindow":N}` on 1M only. CLI 2.1.293 reads it at LAUNCH only: `apply_flag_settings` changes get_settings but not the threshold, so a change restarts the runtime (resume). Threshold = window - 33K (`catalog::compact_threshold`).
- `CLAUDE_CODE_DISABLE_1M_CONTEXT` gives a 200K window (docs + probe). Reina twice recalled 256K; docs say 200K. If she raises it again, cite model-config "Turn off 1M context".
- `disabled_tools` on ChatConfig/AgentProfile/RunRequest in Claude spelling (`WebFetch`, `mcp__<server>`, `mcp__zeron__<tool>`): Claude `--disallowedTools`; zeron mcp unions via GetToolSettings {chatId}; global Settings > Tools is the ceiling. Built-in tools are mostly deferred, so turning them off saves little context.
- zeron mcp: `context_settings` (get/set own autoCompact), `agent_profiles` modelOptions/disabledTools/apply (own chat, same harness, no permission or tool widening). RPC `ListHarnessTools` probes CLI `mcp_status`.
- The CLI's `modelUsage.contextWindow` is always the model's full 1M, regardless of autoCompactWindow, and only arrives on its next turn. So the footer ring/popover budget comes from the chat's own picks: `context_usage::with_chat_budget`, applied in `AppState::context_usage_for` (merged local main ebeeeba5 2026-10-10, not pushed).
- Reina reported "a pick in another chat changed this one" (2026-10-10). It did not reproduce in the Dev lab: neither canvas pick + send, nor pick in A then switch to B. Registry clocks showed the 400k landed on a chat 7s after it was created. Canvas picks go to ComposerDefaults sticky memory and seed the NEXT new chat by design.
- Second "chats sync" report (2026-10-10, chats 990f567c/4eccf15e): a live WatchChats watcher (`.maestro/topic/context-sync-audit/watch.py`) showed every pick wrote only its own chat. The trigger was the yellow "200K: ~N in use" line, shown under every window choice once usage passed 200K, read as current state. Reworded to "Switching to 200K compacts this chat (~N in use)" when unselected, merge 09871c8a local main, not pushed. It then truncated on one line; it wraps in a two-line slot (`CONTEXT_WARNING_HEIGHT` 32, line_height 14) at 6ea68568 local main, not pushed; /Applications/Zeron.app rebuilt from 6ea68568 (staging ~/.zeron/app-staging/Zeron-0.2.107-6ea68568.app, /tmp/zeron-tools/swap-relaunch-6ea68568.sh, result in /tmp/zeron-relaunch.log). Registry snapshot (docs.sqlite3 `snapshots` doc `registry1`, JSON) has per-field HLC clocks for when a config was last written.
- UI picked after five rounds: Context card = "Long context" pill + detached 200K BUTTON (no thumb) + Glass/Stepped track 300K..1M (1M = auto); pill on jumps to 1M and drops autoCompact; cross-zone picks are ONE update_chat_config (`pick_options`).

**Why:** Reina wanted Claude-style custom compact (300K/400K) and lean profiles. **How to apply:** extend via the catalog option + harness launch flag, never live flag settings; keep the 200K label. See [[zeron-agent-profiles-design]], [[zeron-tool-toggles]], [[zeron-picker-layout-toggle]].
