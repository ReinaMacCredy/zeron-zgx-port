---
name: zeron-agent-token
description: "Agents default to the scoped ipc-token-agent; terminal, computer and saving Actions only in a Full access chat; Lab switch for the full token; the full token file stays readable by agent shells"
metadata:
  node_type: memory
  type: project
  originSessionId: b9c87aed-20f1-4ca1-9ddf-1a0757feccdb
  modified: 2026-11-05T05:21:11.598Z
---

Layers: `ipc-token` (full), `ipc-token-agent` (scoped). `agent_gate`: an unproven chat gets the least; `terminal` and `computer` only with `chat_in_full_access`; `tool_switch` maps methods to Settings > Tools switches, enforced at the engine. Level 3 is `ToolSettings.agents_use_full_token`, the Lab switch "Agents use the full token". Fork methods live beside upstream's in `crates/rpc/src/lib.rs` so upstream merges of `agent_allowed` stay clean.

**Measured:** a Codex auto-accept or Claude shell can read `{data_dir}/ipc-token` and dial the port (Claude has no OS sandbox, and Codex workspace-write has network on). The batch does not close that; a keychain is a separate decision.

**Why:** Reina: "Vậy làm như bên upstream luôn" (agents limited by default), custom levels "làm 1 2 3". Plugins run after the v0.2.136 merge, and a full-token agent could approve its own.

**How to apply:** Behavior change: chats below Full access lose terminal, computer and saving Actions. A refused tool in a report points here first. Proofs: `.maestro/topic/integrate-v02136/proof/level*.txt`, design in `token-design.md`. Related: [[zeron-upstream-integration-v02136]].
