---
name: zeron-needs-you-reasons
description: "Needs you carries a reason (NeedsYou enum in proto), shown on Tasks row + mission header; lead with background shell = Working. f37cd6b3 local main 2026-10-23 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-23T05:48:54.344Z
---

`zeron_proto::needs_you(task, lead, steps) -> Option<NeedsYou>` (crates/proto/src/entities.rs) replaced the bare fallback that set Needs you whenever a lead was idle and the task not done. Labels: Not sent, Lead asks you, Lead stopped on an error, Step N asks you, Step N failed, Plan ready, Ready to review. `task_status` derives from it. UI `Rollup.needs` (crates/ui/src/tasks.rs) feeds the Tasks row label, `tree::lead_status` shows "Ready to review" in the mission header, and spine.rs makes Mark as done `ActionTone::Solid` in that case. A lead that is Idle/Completed but has `background_tasks` counts as Working.

**Why:** Reina saw "Needs you" on the iOS mission row and could not find on the page what needed her (2026-10-23); the lead was idle with a shell still running.

**How to apply:** new Needs you sources add a NeedsYou variant with its own label, never a generic fallback. Follow-up 7024f5c0: the spine header counted every Waiting row as a question ("Needs you · 1 question" + Answer), so the review lead row is excluded there and Outline/root line use the root's word; proven on Dev 132 (mock mission, steps planned and marked done through `zeron mcp --chat <lead> --port <dev ipc>`). A lead row with Status::Waiting is read as "asks" by several consumers: check them when adding a Waiting reason. Related: [[zeron-task-unify]].
