---
name: zeron-add-provider
description: "T3-style Add provider (provider instances + wizard + ACP Registry/Local agents) merged local main 593a07b2 2026-10-18, not pushed; live-proof recipe via Codex cua_repl"
metadata:
  node_type: memory
  type: project
  originSessionId: 364c2c29-4fef-4964-a04b-50506669a86c
  modified: 2026-10-18T06:27:39.994Z
---

Feature landed on local main at 593a07b2 (fast-forward, 2026-10-18, not pushed). Bundle `.maestro/bundle/add-provider`, reports in `.maestro/topic/add-provider-dialog/` (u1..u4b, v-report.md).

Model: `ProviderInstance {id, driver, label, accent, config}`; `InstanceConfig::Native {home_dir Custom|Managed}` or `Acp {source Registry|Local}`. Every run goes through `Inner::resolve_for_chat` (instance seam); a chat's `ChatConfig.instance_id` picks it; instance change = provider switch. Per-instance logins live in `<data>/agent-accounts/instances/<id>/`; a Custom home gets the auth written there at activation.

**Why:** main kept growing new `registry.resolve(harness_id)` call sites (the 2026-10-18 merge hit one in boundary compaction and a conflict in `nudge_tokens`). Any per-chat harness lookup must use `resolve_for_chat`, or ACP instance chats error ("An ACP agent runs only as a provider instance") or skip instance capabilities.

**How to apply:**
- When merging main into anything touching sessions.rs, grep the new side for `registry.resolve(` and route per-chat ones through `resolve_for_chat`.
- Generic ACP (HarnessId::Acp) picker default = model the agent's session opens on (7c516309); builtin ACP keeps catalog order. Engine model catalogs are stale-while-revalidate (disk after 100 ms), so an order change shows on the next fetch/relaunch.
- Live proofs in Dev bundles: drive with codex-cu through `.maestro/topic/add-provider-dialog/cx/cxprobe.py` (allow-list the dev bundle id; clicks use screenshot PIXEL coords; pass timeout_ms). See [[codex-cu-mcp-and-probe]], [[zeron-fork-worktree-and-dev-bundle]].
- Reina's pi login (2026-10-18): Copilot returns model_not_supported for every model and pi's openai-codex refresh token is invalid; pi-acp 0.0.34 turns errors into a silent end_turn.
- Residual fixes merged 77c80dcb (2026-10-18, not pushed): `WatchProviderInstances` stream feeds the UI `ProviderInstancesChanged` global (local list); `RuntimeConfig.instance` = launch-only instance config, so any new launch-relevant instance field must stay in InstanceConfig (label/accent/icon excluded) or edits won't restart live runs; one_shot_target takes the chat's instance harness. Left: mention chips + remote-device chats keep harness logo, ChatGPT logins share port 1455.
