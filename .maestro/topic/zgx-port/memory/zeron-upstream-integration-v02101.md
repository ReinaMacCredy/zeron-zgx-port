---
name: zeron-upstream-integration-v02101
description: "v0.2.101 upstream merge landed on local main 29bd3f2f 2026-10-02 (fast-forward, not pushed); compact picker vs fork effort card split, normalizer alias merge, canvas_target vs drafts"
metadata:
  node_type: memory
  type: project
  originSessionId: 364ddc91-b205-408a-9dba-f35d79914842
  modified: 2026-10-01T19:15:30.860Z
---

Worktree `.maestro/worktree/integrate-v0101`, branch from main 5c56b6cb, merged origin/main b42fc2b8 (v0.2.101, 15 commits) as 29bd3f2f; main fast-forwarded. Not pushed.

Trades:
1. Claude normalizer: both sides built resumed-agent aliasing. Kept fork `spawn_aliases`/`spawn_of`; adopted upstream `Normalizer::for_resume` (native-history scan) and the task_id-first parent lookup, applied to task_progress too. Upstream `agent_tool_spawns` dropped.
2. Upstream #471 compact model picker (default ON) vs fork effort card: every pickers.rs seam branches on `compact_model_picker(cx)`; compact = upstream panel, full = fork effort card + bolt. Both sides named a field `effort_dragging`; upstream's is now `compact_effort_dragging`. Fork `open_model_width` dropped (upstream `chip_width` tween replaces it). Model chip is always beside Send now, so the popover is end-anchored everywhere.
3. Fork has no `harness_locked` (provider switch mid-chat): compact.rs lock guards removed; in a committed chat `pick_compact_provider` browses (viewed_harness) and opens the model list, foreign pick goes through the switch dialog. Upstream test edited to match.
4. state.rs: upstream `canvas_target` save/restore kept in select_chat; it seeds minted drafts. `open_draft` clears `canvas_target` so the draft's own target wins.
5. `new_thread_background_effects::prepare` gained blur_level in the fork; upstream's adjustment dialog passes 0.

Base failures (proven or known): harness `opencode::stalled_prompt_post_has_a_bounded_timeout` fails at main 5c56b6cb too; engine `long_command_survives...`; e2e `generated_image_is_materialized...`; engine `a_self_hosted_ghes_login...` flakes under load, passes alone.

**How to apply:** start the next integration from main and reuse these seams; the compact-picker default (on) hides the fork effort card until toggled off in Settings > General, an open product question for Reina.
