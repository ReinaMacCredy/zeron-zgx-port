---
name: zeron-task-unify
description: "Task + Mission Control unified, feat/task-unify MERGED to local main 8a169779 2026-10-23, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-23T01:52:13.606Z
---

Task and Mission Control are one model, merged into local main as 8a169779 on 2026-10-23 (branch commits ef1dffa8..a4a0a7a2, worktree removed, bundle task-unify copied into the main checkout; merge report `.maestro/topic/task-unify/MERGE-REPORT.md`). Design: `.maestro/topic/task-unify/flow.html`. A mission is a task with steps or plan_pending; `mode` stays on the wire. No MC rail item or index page; Tasks chips All/Missions/Trees/Needs you; the card has a Plan first switch; mission tabs gather in a titlebar group.

**Why:** Reina approved the flow 2026-10-23 after looking at Dev 96, then asked for the merge.

**How to apply:** Group titles shrink first (flex_shrink 100) down to `TAB_GROUP_TITLE_MIN_WIDTH` (72px), and the titlebar + shows on every tab route, so the strip does not move between Tasks and chats. Residual: the chat Review chip loads ~200ms late and resizes tabs once on a first open (pre-existing). A group wider than the strip scrolls to its left edge (gpui scroll_to_active_item), so a far-right member can be clipped. Supersedes [[zeron-task-center]] page layout.

Watched pill is an eye; TreeMotion on a built tree enters with no delay (200 ms rise, 160 ms leave, 45 ms stagger span) and the strip card height is presence-weighted; Shell keeps one StripTree per Lead (`mission_trees`) so folds survive tab switches; Spine Spec/Overview widen to the 744px lane. ui_driver frame intervals swing 8 ms vs 35-42 ms with window occlusion, so compare settle times, not fps.
