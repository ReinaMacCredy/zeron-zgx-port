---
name: zeron-ios-trees-time-of-day-flake
description: "TasksFlowTests.testAgentTreesOpenTheirOutline fails when run 00:00-02:00 local; demo chat-agents is 2h old and tree_index keeps only today's trees"
metadata:
  node_type: memory
  type: project
  originSessionId: 4bdea001-aa22-4183-a747-0eb8a5adb21c
  modified: 2026-10-23T19:15:35.222Z
---

TasksFlowTests.testAgentTreesOpenTheirOutline fails if it runs between 00:00 and 02:00 local time. The error is "Failed to tap tree-chat-agents Cell".

Cause: the demo fixture chat-agents (crates/client/src/demo/fixtures.rs) has `last_ago_ms: 2 * HOUR`. `zeron_doc::tree::tree_index` drops an idle tree whose last activity is not on today's local date.

This was seen 2026-10-24 during the ios-parity main-merge, at merge commit f6dca4a4. The 01:49 run failed and the 02:09 rerun passed 14/14. Not fixed.

**Why:** the failure looks like a merge regression, but it comes from the clock.

**How to apply:** if this test fails, check its "Start Test at" time before you bisect. Rerun it after 02:00, or clamp the fixture's age or pin the clock. Related: [[zeron-ios-keyboard-window-attach]].
