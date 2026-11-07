---
name: zeron-ux-bloat-audit
description: "Zeron UX consolidation (fewer doors per job) MERGED local main 892e32c85 2026-10-31, not pushed; triage pill/tray, New chat cards, Plan card, children as pane tabs, Sidecar 3 sections, Cmd+J dock only, usage ring, 8-section Settings"
metadata:
  node_type: memory
  type: project
  originSessionId: 71013f97-69f0-473c-a519-476283418dd7
  modified: 2026-10-31T07:00:00.000Z
---

On 2026-10-30 Reina asked why Zeron feels heavy and has many doors to the same job. The audit, mockups and DECISIONS.md are in `.maestro/topic/ux-bloat-audit/`. She approved `mockups/final.html`.

The build was 10 slices plus a docs pass. It merged to local main as 892e32c85 on 2026-10-31 and is not pushed. Reports `build/S1..S10-report.md`, `REVIEW.md` and `DOCS-report.md` are in the same topic folder. What's New has a 0.2.131 entry, and the version assert in `whats_new.rs` was relaxed to `entry_for(CURRENT_VERSION).is_some()`.

Key seams:
- `Shell::triage` (shell/triage.rs) is the one needs-you/running source.
- `Shell::open_child` (shell/children.rs) is the one child-tab door.
- `Shell::approve_plan` (task_actions.rs) is the one plan approval.
- An action's exit state comes from a prompt hook; the shell stays open.

Follow-up decisions settled 2026-10-31 (DECISIONS.md), ff local main 66addb44f, not pushed:
- plan text sync, ExitPlanMode always asking, and the old-engine fork are all kept as built;
- What's New dialogs list only releases up to the running version;
- desktop /config has no Usage tab (the phone keeps it);
- docs shots were recaptured with a neutral ring.

Still open:
- `/rename` for children without a row;
- the folded Sidecar rail is not at the window edge.

Lab lesson: `zeron ui launch` and `run-macos-dev.sh` pass only a fixed env list, so a Dev bundle reads the real `~/.codex` and Claude keychain for the usage ring. Fake usage needs an empty CODEX_HOME/CLAUDE_CONFIG_DIR plus a pre-filled cache (build/RING-report.md).

**Why:** Reina wants fewer surfaces per job before more features. Her biggest pain is multi-thread multitasking.
**How to apply:** treat these seams as the owners; do not add a second count, child-open path or approval path. Lab lesson: a slice lab once started a real Claude run on a Claude-configured chat, so Dev labs must turn real harnesses off, not only set HARNESS=mock. Related: [[zeron-dev-bundle-signin-leak]], [[zeron-astra-sidecar]].
