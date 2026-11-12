---
name: zeron-upstream-integration-v02131
description: "upstream v0.2.131 (#1092 Background processes) merged local main b31cfa987 2026-11-01 as option A, not pushed; fork pill UI on upstream data, tray dropped"
metadata:
  node_type: memory
  type: project
  originSessionId: 71013f97-69f0-473c-a519-476283418dd7
  modified: 2026-11-01T07:43:58.063Z
---

Upstream v0.2.131 merged into local main as b31cfa987 on 2026-11-01. It was not pushed. Reina approved releasing it as 0.2.132.

Reina chose option A: keep the fork's composer pills, card and roster, and run them on upstream #1092's background-process data. Upstream's `background_tray.rs` was dropped.

Decisions:
- `startedAt` is required.
- Agents stay on the session row as `kind: Agent`, written only by the fork's Claude event; the engine joins the two lists.
- Shell Stop is gated on the `background-tasks-v1` capability; agent Stop stays Claude-only.
- `WatchBackgroundOutput` reads upstream's process output, so Codex output updates live.

The pill reads "N Working · ✓ M Done". Finished child threads stay listed as Done when they started this turn.

Report, proofs and test logs are in `.maestro/topic/integrate-v02131/`.

Gotchas:
- `cargo test -p zeron-sync` needs `--features mock-server`, or its integration tests do not compile.
- `docs/background-processes.md` still describes the dropped tray.

Related: [[zeron-release-v02131]], [[zeron-background-shells-and-run-replacement]].
