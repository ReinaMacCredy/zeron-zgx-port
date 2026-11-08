---
name: zeron-resumed-subagent-no-pill
description: "A settled Claude sub-agent resumed with SendMessage by NAME shows no pill in Zeron; by agent id it does. Found 2026-11-06, not fixed"
metadata:
  node_type: memory
  type: project
  originSessionId: e1e8f0cb-9248-4500-9fd3-98322f7a1570
  modified: 2026-11-06T10:13:08.871Z
---

Found 2026-11-06, Reina saw no pill while `u13` ran. Not fixed. Reina's word: fix after the zgx port ends, on gpui and zgx both, proving the pill on a Dev of each.

`crates/harness/src/claude/normalize.rs` (~line 1407) turns a `SendMessage` into a steer only through `agent_tasks.get(to)`, keyed by agent id, so `to: "u13"` emits no `UserMessage`. In `crates/engine/src/sessions.rs` (~line 8769) only a steer clears `settled_subagents`; otherwise later traffic for a settled spawn with no sink hits `continue` as a straggler, before the chip goes back to `running` and before `live_subagents`. The roster (`crates/doc/src/background.rs`) lists from the chip status, so no pill.

Journal evidence (`journals/2de9b44b-...jsonl`): 5 of 5 sends by id were followed at once by a tagged `userMessage`; 7 of 7 sends by name were not. Reading the chip itself was not done, and the installed engine may be older than HEAD.

**Why:** the resumed agent keeps working unseen, its sub-agent page stops updating, and the idle reaper may not count it (unverified).

**How to apply:** until fixed, resume with the raw agentId, not the name. Fix idea: in the `task_started` alias branch (`Some(spawn) if spawn != tool`) emit the reopen there, which covers any form of `to`, and extend the test at normalize.rs ~3045. See [[zeron-session-status-and-subagent-sinks]].
