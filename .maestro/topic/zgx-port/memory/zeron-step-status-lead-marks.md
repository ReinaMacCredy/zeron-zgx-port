---
name: zeron-step-status-lead-marks
description: "Mission step reads Done only from the lead's mark; finished turn = Planned \"Waiting on lead\"; 671713e5 local main 2026-10-23"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-23T11:28:24.435Z
---

671713e5 on local main (2026-10-23, not pushed). Before this commit, `zeron_proto::step_status` derived Done whenever a step thread's turn ended Completed or a delegate_task child Completed. Progress counted unfinished steps, and `tasks step state=open` looked like a no-op because it only clears `outcome`.

A finished turn now reads Planned, which the tree labels "Waiting on lead". `view::task_thread_status` counts a thread with live `background_tasks` as Working, for leads and step threads alike, and it is used by the UI rollup and by mcp `statuses_of`.

**Why:** Reina, via the iOS mission lead: "a step is done only when the lead marks it".

**How to apply:** Never clear `turn` to reopen a step. `settle_task_steps` re-records Completed on its next tick (`turn_end` returns Completed when recorded is None). Related: [[zeron-task-center]], [[zeron-needs-you-reasons]].
