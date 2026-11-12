# merge-rust-crates review (partial)

| ID | Severity | File:line | Claim |
|---|---|---|---|
| R1 | medium | crates/proto/src/entities.rs:726 | Waiting chats can move into Settled while their background work is still running. |

## R1: Waiting is omitted from the Inbox live-turn guard

**Scenario:** A chat has an explicit Settled mark or its last message is older than the configured settling threshold, and its agent ends its turn into a background wait. Its indicator is `Waiting`, but `inbox_settled_at` only exempts `Working` and `AwaitingInput`. It therefore returns a settled time and the client workspace view marks the row settled (`crates/client/src/workspace/view.rs:734`), hiding a still-active chat in the Settled grouping. This contradicts the function's live-turn rule and the merge's treatment of Waiting as working.

**Smallest fix:** Include `ChatIndicator::Waiting` in the live-turn guard.

## Coverage and limitations

Read the brief and `up138-crates-report.md`; listed the requested slice with `git show --cc --format= --name-only`. Requested combined diffs were invoked one file at a time, but the combined output was truncated, so the intervening files and hunks were not all examined. Inspected the MCP wait port excerpts, the proto settling guard and callers, and portions of the updater diff. Did not complete the required per-hunk comparison against both parents, including a full updater wrong-build audit. No tests or app were run. This is a partial review and must not be treated as clearance for the remaining files.
