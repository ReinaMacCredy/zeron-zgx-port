---
name: zeron-synara-shell
description: "Synara outer shell port (bundle synara-shell w242, then polish round 2 w251-w259, 2026-10-17): rail+inset tones, 44px tabs, handoff menu/divider, Inbox, Tasks/Kanban, ring hover card, plan-limit usage fetch + Usage page Plan limits, token counts; local main 94287269, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: bdb3c17d-6517-4c3e-936e-8cc2c6b29ca5
  modified: 2026-10-17T03:36:03.098Z
---

Round 1 (six slices, merges 652bfe8c..267089ee, review fixes 4a537884). Round 2 polish, each a delegate branch merged through the AGENTS.md gate: shell-tones 4caf6392 (inset shell = window tone + 5% white, opaque card, 0.5px edge at seam alpha, 3px gap; idle tabs text_muted, selected = card body; mic/avatar/update button moved into the rail; two concentric rings week outside / 5h inside), inbox-synara b10c776c (Synara Inbox layout + shared task card `tasks/card.rs` with "Hand it to an agent"), review-chip-scope 43f09a62, ring-hover 37f4230b (hover card + Synara usagePace math in account_usage.rs), tasks icon 424a9667 (Hugeicons apple-reminder), usage-fetch c0098561 (Fable window from /api/oauth/usage limits[], extra_usage field, re-probe ~5s after turn end and ~3s after window reset, Usage page Plan limits section), files-toggle-badge 609a5916, token-counts 94287269. Not pushed. Handbacks and shots in .maestro/topic/synara-shell/polish2/.

- Reina's calls: layout A with inset default on; Review chip in the titlebar; same-harness handoff shows ONE mark; "usage" means provider plan limits (5h/Weekly/Fable/Extra), never local token counts; Extra Usage approved; Usage page Plan limits approved from a mockup.
- Root causes worth remembering: Zeron shell looked unseamed because shell tone == card tone and only a bright 2px border separated them; the Files toggle went solid pink because zui's layered draw path (after any webview/inline page opens) skips paint_animated_quad fades, so full-tint pulse_glow covered the icon (same defect freezes spinners; real fix belongs in ReinaMacCredy/zui, needs push approval).
- Flaky tests seen: pull_request_repository_picker (menu_in 2px slide; fixed fc5f1a89), sidecar fork_chat_follows_new_sidechat (2s engine wait), computer::host retirement does_not_start_while_locked (passes alone).
- Knobs: ZERON_OPEN_DIALOG=handoff|review|rail-usage|rail-usage-hover|rail-usage-hover-details|task-card, ZERON_OPEN_HANDOFF=1, ZERON_OPEN_ROUTE=inbox|tasks, ZERON_TASKS_VIEW=kanban, ZERON_OPEN_CHAT.
- Disk filled to 100% with ~140G per delegate worktree target; Reina approved removing merged worktrees. Clean merged worktrees promptly after each gate.

**Why:** the next session needs merge points, Reina's scope rulings and the known flakes.

**How to apply:** for follow-ups read polish2/*-handback.md residual risks first. Related: [[zeron-provider-switch-design]], [[zeron-tab-strip-stable]], [[zeron-fork-worktree-and-dev-bundle]], [[zeron-spinner-paint-only]].
