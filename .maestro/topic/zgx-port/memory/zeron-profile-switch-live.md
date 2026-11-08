---
name: zeron-profile-switch-live
description: Mid-session profile switch now restarts the live run when instructions differ (Harness::launch_reads_instructions); Settings Agent profiles reloads per visit. Branch fix/profile-switch-live 2026-10-10
metadata:
  node_type: memory
  type: project
  originSessionId: 0b7e9680-51d6-4212-9efd-895140adc7e4
  modified: 2026-10-10T04:14:19.558Z
---

2026-10-10, branch `fix/profile-switch-live` (commits 722c674c + slot fix). Reina reported two bugs: agent-made profiles (SLP Peer/Lead/Supervisor) were missing from Settings > Agent profiles while the picker showed them, and switching profile mid-session had no effect.

- Settings: `AgentProfilesPage` is cached in `Shell.agent_profiles_page` and reloaded only on the UI-side `AgentProfilesChanged` global. Engine/MCP `agent_profiles upsert` never bumps it. Fix: `open_settings(AgentProfiles)` calls `page.load()`. The list load has its own `list_task` slot, so a reload no longer drops an in-flight save. Still not live while the page is on screen (the engine has no profile-change event).
- Live run: instructions and the host system prompt ride `ToolServer.guidance`, which is read only at launch (Claude `--append-system-prompt`, Codex `developerInstructions`, ACP first-prompt context). `RunRequest` has no field for them, so `RuntimeConfig::route` kept routing into the old process. Profiles that differ only in instructions (Orchestrator / SLP Lead / SLP Supervisor) showed no effect. Fix: `RuntimeConfig.instructions` records what the run launched with, `Inner::instructions_for(chat)` resolves it, and `route(.., instructions)` returns None on a difference when `Harness::launch_reads_instructions()` is true (Claude, Codex, ACP; Opencode/Pi/Cursor default false).
- Side effect: editing the host System prompt now restarts live Claude/Codex/ACP runs on their next send.

**Why:** a field on RunRequest was rejected because there are about 120 struct literals and no Default.
**How to apply:** any new launch-only input that is not in RunRequest needs the same treatment, or warm routing will silently ignore it. See [[zeron-agent-profiles-design]], [[zeron-active-profile-indicator]].
