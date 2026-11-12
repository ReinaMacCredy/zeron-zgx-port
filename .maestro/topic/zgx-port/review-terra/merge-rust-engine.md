# merge-rust-engine review

| id | severity | file:line | claim |
| --- | --- | --- | --- |
| E1 | high | crates/engine/src/doc_host_delegation.rs:327 | A delegated task can be marked complete while its agent is parked waiting for background work. |

## E1: Waiting delegated tasks settle before their wake

A delegated Claude or Muse turn calls `wait_on_background`, emits a completed assistant response, and parks while a process or agent is still running. `sessions.rs:10150-10157` publishes `SessionStatus::Idle` and sets `session.waiting`, holding back the turn completion. However, `settle_delegations` reads that session and `child_outcome` only treats Working and AwaitingInput as active; with a complete assistant entry it returns Completed. `finish_child` then persists a terminal delegation and can offer a handback to the owner before the background work wakes the child. The waiting indicator is a field on an Idle session, so adding only `SessionStatus::Waiting` to the status match would not resolve this path.

Smallest fix: treat a live `session.waiting` as pending in delegation settlement, including the early active check and `child_outcome`, while preserving explicit cancellation behavior. Account for the ordering of Idle publication and setting waiting when preventing premature settlement.

## Coverage

Partial review only. Read the brief, merge report and prior review, the combined output for the engine files (truncated), and the delegation settlement and parked-wait code. Verified the finding's delegation logic at merge commit 225207d78. Did not complete the requested one-file-at-a-time combined diffs and parent-by-parent analysis for every file, including full reads of sessions.rs and doc_host.rs. No tests, builds or app were run.
