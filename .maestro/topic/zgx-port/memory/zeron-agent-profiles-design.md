---
name: zeron-agent-profiles-design
description: "Agent profiles merged to local main 21d8e6cd on 2026-10-08 (fast-forward, not pushed); instructions + host system prompt added on Reina's request"
metadata:
  node_type: memory
  type: project
  originSessionId: 59aba3ee-0260-433c-bc8c-ff3e4bce627f
  modified: 2026-10-09T09:53:08.823Z
---

Agent profiles were built on branch `feat/agent-profiles` on 2026-10-08 and merged to local main by fast-forward at 21d8e6cd the same day. It is not pushed. The branch, the worktree and the Dev 31/32 bundles were removed. The design notes and mockup live in `.maestro/topic/agent-profiles/`. That folder also holds `mkdev.sh`/`mkdev32.sh` and `seed.sh` (rpc_probe seeding); both point at the removed worktree path and need a new path before reuse.

**What "agent profile like paseo" means.** It is paseo `origin/main` `packages/app/src/agent-profiles`. It is not paseo provider profiles. The local `~/Code/paseo` working tree is stale; read paseo with `git show origin/main:<path>`.

**Paseo has no per-profile instructions.** Its "custom instruction" is the host-wide Settings > Orchestration > System prompt (`appendSystemPrompt`). Reina asked for both (2026-10-08). Both now live in zeron:
- `ChatConfig.instructions`.
- The host `system_prompt` in harness-prefs.json, read through `GetSystemPrompt` and `SetSystemPrompt`.

**How the run gets them.** `Inner::tool_server_for` in sessions.rs puts the host prompt first, then the chat's instructions, at the head of the tool-server guidance:
- Claude receives it as `--append-system-prompt`.
- Codex receives it as `developerInstructions`.
- ACP receives it as context.
- Opencode, Pi and Cursor never receive it.

**Agents can manage profiles.** The zeron mcp tool `agent_profiles` (list, upsert, delete) was merged at 535c0d43 on 2026-10-08:
- An upsert is partial: it changes only the fields sent.
- The permission mode may never exceed the calling chat's mode, including when editing an existing profile.
- `byAgent` marks a profile "by agent" until a person saves it. Any human save clears the mark; an agent edit sets it again.
- The host system prompt stays person-only.

**Profiles have no icon or color.** Reina asked for the harness brand mark everywhere instead.

**Other built behavior:**
- The Profiles tab in the picker hides the traits tray and fits its content.
- Quick edit happens inside the picker.
- Settings dropdowns draw at priority 3, above modals.

**Long fields (2026-10-09, merge 5501f709 on local main, not pushed):**
- The notes fix (fe64385d) put the fields in `composer::scrolling_field`, so they scroll instead of clipping.
- Reina picked option B "giãn tại chỗ" (expand in place) from `.maestro/topic/agent-profiles/expand-demo.html`, over an overlay editor and a separate tab.
- The ⤢ toggle expands Instructions or When to use to fill the form. The other fields fold into one summary row, and a char count shows against the engine limits. Escape folds the field before it closes the form.
- Proof knobs: `ZERON_OPEN_PICKER=profile-settings` and `ZERON_OPEN_PROFILE_FIELD=notes|instructions`.
- Known quirk: a field opens scrolled to the end, because the caret lands at the end of the text.

**Pre-existing failures, not caused by this branch.** Two tests fail at base 13e23adf too: `workspace_sync` `two_engines_share_a_workspace` and `legacy_workspace_doc_migrates...`. The engine lib test `explicit_install_rpc_verifies_archive...` is flaky under load.

**Why:** Reina iterated the UI live in Dev 31. Treat Dev 31 as hers and capture in Dev 32. Do not relaunch a dev bundle she is using.

**How to apply:** the feature is on main; put follow-ups on a new branch. See [[zeron-provider-switch-design]] and [[zeron-delegate-task]].
