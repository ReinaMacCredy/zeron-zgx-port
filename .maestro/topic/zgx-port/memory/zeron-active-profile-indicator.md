---
name: zeron-active-profile-indicator
description: "Active agent profile indicator merged to local main 4e0868bc 2026-10-09, not pushed: ChatConfig.profileId, chip name + drift dot, Profiles tab Active/Edited/Revert/Save, No profile row"
metadata:
  node_type: memory
  type: project
  originSessionId: 6834fdf2-18cb-4e03-9b85-be5e9889aa2e
  modified: 2026-10-09T05:04:02.900Z
---

Built 2026-10-09 on `feat/active-profile-indicator` (commit 74cd0da0), merged to local main at 4e0868bc. Not pushed.

- `ChatConfig.profile_id` (serde `profileId`, skipped when None) records the applied profile. `ProfilePick::write` sets it. `update_chat_config` preserves it like `instructions`. `ResolvedRunConfig` carries it so chat creation keeps it.
- Drift is computed only on the fields the profile sets (`profile_drift` in `crates/ui/src/pickers/profiles.rs`). The harness differing short-circuits to one Harness drift.
- "No profile" (Reina's "back to default"): clears `profile_id` + instructions and keeps harness/model/effort/mode. Reina left the meaning open; this is the default that was chosen.
- Save on an Edited row overwrites only the fields the profile already sets (`absorb_current`). Instruction-only drift shows Revert without Save.
- Delegation: the mcp `delegate_task` forwards `profileId`. The engine sets the child's `profile_id` from params, never from the owner (`derived_config` copies the owner's config).
- Follow-up fix 897537ff (merged 4e5203c0): mobile `set_session_config` keeps permission mode, instructions and profile_id from the row via `ChatConfig::over`; the FFI record never carried them, so every iOS edit had reset the mode to Full. `DeleteAgentProfile` clears the profile and its instructions from this host's chats (`detach_profile_from_chats`).

**Why:** Reina asked for a visible "which profile am I on" signal (mockup A chip + B picker) and a way back to default.

**How to apply:** follow-ups go on a new branch. The Dev 36 recipe and the seed script live in `.maestro/topic/active-profile-indicator/` (`mkdev36.sh`, `seed36.sh`; ROOT points at the removed worktree). See [[zeron-agent-profiles-design]].

Proof gotchas from this session:
- The zeron `computer` tool drives Dev bundles in the background. Bind with `cua.getApp({windowId})` from `cua.listWindows()`; app-name lookup timed out.
- Clicks from a call that timed out still land later. They applied a profile and pressed Revert unasked. Run one click per call and screenshot after each.
- Worktree builds plus two full UI test runs filled the disk to 128 MB free. dcg blocks `find -delete`. `git worktree remove --force` (the sanctioned gate step) freed about 39 GB.
