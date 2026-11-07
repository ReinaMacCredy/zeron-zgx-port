---
name: zeron-agent-compact-slot-race
description: "Compaction queued" stuck forever = agent compaction lost the per-chat run slot to compact-ahead; fixed 693f5d15e local main 2026-11-02 not pushed
metadata:
  type: project
---

Symptom: agent calls `compact` with continueWith, turn ends, UI sits on "Compaction queued · starts when the turn settles" until a new message. Engine log shows no `agent compaction ran|declined|dropped` line.

Cause: `crates/engine/src/auto_compact.rs` shares one `running` slot between compact-ahead (`run_once`) and `run_agent_compaction`. For in-place harnesses (Claude, settle 0) both fire the same loop tick; compact-ahead took the slot first and the agent compaction returned silently with its `agent_due` already removed. Only hit when the Compact ahead setting is on (Reina enabled it 2026-11-01 13:00Z).

Fix 693f5d15e (merged local main 2026-11-02, not pushed): compact-ahead skips chats with a waiting agent compaction; a busy slot re-arms `agent_due` at +1s (`AGENT_RETRY_MS`) with an info log. Regression test `an_in_place_agent_compaction_runs_with_compact_ahead_on` uses `worker_threads = 1` to make the race deterministic (`current_thread` hangs the engine's turn).

Needs an engine restart to take effect, see [[zeron-engine-outlives-app-update]].

Pre-existing unrelated failures in `cargo test -p zeron-engine` at base 957a981da: device_hub open_registers tests and registry antigravity tests.
