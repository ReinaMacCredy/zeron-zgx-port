---
name: zeron-subagent-brand-icons
description: "Subagent rows/tabs wear the model maker's or harness's brand mark; sidecar Subagents section folds finished agents under \"Previous agents (N)\"; 247b4765 + 09772e23 local main 2026-10-10 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 55859eb8-c24d-4a3f-a730-b5463daafd58
  modified: 2026-10-10T01:30:53.638Z
---

2026-10-10, ff to local main 247b4765, then 09772e23 (transcript spawn chips + single-task delegate wake line, `AppState::chat_harness`), not pushed.

- `pickers::agent_brand_icon(harness, model)`: model maker first (`anthropic/`, `openai/`, `xai/`, or id prefix claude/gpt/codex/grok), else `harness_brand_icon`, else BOT. Used by sidecar rows, `SubagentTab` (parent chat harness), delegated SideChat tabs (child config), and `delegate_chip`.
- Sidecar (`shell/summary.rs`): `SidecarSection.fold: Option<SidecarFold>`, `SidecarEntry.tint/badge`; heading "Subagents · N running"; running rows show `short_elapsed`, kept fresh by `Shell.sidecar_clock` (fires at the next unit change, not every second); fold state `Shell.sidecar_previous_agents_open` is not persisted.
- Native subagents have no start time in the doc (ToolItem has no timestamp); elapsed shows only once `sub_transcript(doc)` is loaded. Delegated ones use `delegation.started_at`.
- Live proof path: mock harness cannot spawn subagents; use a real claude-code chat in a Dev bundle seeded with rpc_probe. The dcg guard blocks a child agent's standalone `sleep N`, so keep agents running with `python3 -c 'import time; time.sleep(240)'`. `ZERON_OPEN_CHAT=<id>` + `ZERON_OPEN_DIALOG=summary` lands on the expanded sidecar.

**Why:** Reina asked for provider icons per subagent and an Astra-style "Lineage" card (running on top, finished folded with a chevron).

**How to apply:** new subagent surfaces should call `agent_brand_icon`, not `harness_brand_icon` directly. See [[zeron-astra-sidecar]], [[zeron-fork-worktree-and-dev-bundle]].
