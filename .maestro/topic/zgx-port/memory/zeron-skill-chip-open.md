---
name: zeron-skill-chip-open
description: "Skill chip names the skill in sidecar branch violet and opens its SKILL.md on click; path comes from the CLI's synthetic \"Base directory for this skill:\" frame, ListSkills is only a ~2s fallback"
metadata:
  node_type: memory
  type: project
  originSessionId: 5e869fac-d7be-43e6-8bd0-27e2521ee1ee
  modified: 2026-10-18T10:43:21.469Z
---

Built 2026-10-18 on local main (w298), not pushed.

- Claude Code names a loaded skill's file only in a synthetic user frame (`isSynthetic: true`, text `Base directory for this skill: <dir>`) that arrives after the Skill call's tool_result and carries no tool id. The Claude normalizer keeps the last Skill call per feed (`pending_skill`) and re-sends its ToolCall with `input.path = <dir>/SKILL.md`; the doc upserts ToolCall by id, and `skill_badge` keeps `{skill, path}`.
- That frame used to emit a User Anchor, which replaced the prompt's checkpoint uuid (sessions.rs `AnchorRole::User => current_user_id`), and in a subagent it read as a steer. It is now in `is_synthetic_user_text`.
- Calls recorded without a path fall back to `ListSkills` by name (`Shell::open_skill_file`). That RPC takes about 2s on every call, because the Claude driver probes the CLI each time (`CommandDiscovery` does not cache on purpose), so it only suits old calls.
- Calls recorded before 2df6ab29 (2026-10-15 18:24) lost even the skill name in the doc and show a bare "Skill".
- `theme.branch_ink()` is the shared violet (c4b4ff dark, 7f22fe light) used by the sidecar branch row and the chip.

Related: [[zeron-sidecar-colors]], [[zeron-fork-fmt-and-test-gotchas]]
