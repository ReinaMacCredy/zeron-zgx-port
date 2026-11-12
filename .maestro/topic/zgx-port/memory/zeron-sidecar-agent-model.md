---
name: zeron-sidecar-agent-model
description: "Subagent chip + sidecar row name the child by spawn model else subagent_type (never the parent's model); 9341f4d1 + efb571a7 local main 2026-10-14 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: cbf8975a-9aff-4bc2-b4b1-a05ebc4b49af
  modified: 2026-10-14T07:08:08.645Z
---

2026-10-13 ff local main 9341f4d1 (sidecar rows "<title>: <model>"), revised 2026-10-14 at efb571a7 (Reina picked option A), not pushed.

- Rule (transcript.rs `spawn_tag`): the model the spawn call named, labeled via `pickers::curated_model_label` (Claude catalog; "opus" reads Opus 5.5), else the call's `subagent_type` ("Explore"). Never the parent chat's model: an agent type can pin its own model, so the 9341f4d1 parent fallback was dropped.
- Chip blank was NOT a regression: since cb2f30d7 (2026-08-21) the chip only showed a model the spawn named; Claude's Explore spawns carry only `subagent_type`. Reina remembered it "working" from `model: "opus"` review spawns.
- Sidecar: `SidecarEntry.suffix` renders flex_none after a truncating title (`agent_tag_suffix`); `SubagentSummary.kind` carries subagent_type. Explorer footer list (files/sections.rs) untouched by design.
- Proof path: spawn tiny Agent calls in the current chat (one Explore, one model opus), Dev bundle built with `ZERON_DEV_BUILD_ONLY=1 ZERON_DEV_IPC_PORT=27654`, `sidecarCollapsed:false` in Dev ui-settings, `open -n --env ZERON_OPEN_CHAT=<this chat id>`; /tmp/zeron-tools/winid is a 10-line swift CGWindowListCopyWindowInfo filter, rebuild when /tmp is cleared.

**Why:** Reina wants each subagent to say what it runs on, like T3's Lineage card, without showing a wrong guess.

**How to apply:** new subagent surfaces use `spawn_tag`/`agent_tag_suffix`, not a parent-model fallback. See [[zeron-subagent-brand-icons]], [[zeron-astra-sidecar]].
