---
name: zeron-background-shells-and-run-replacement
description: "Background shells die whenever the engine replaces a run instead of steering; how to prove which request field forced the replacement; live output tray and in-place Claude effort (local main 92175bed, 2026-09-26, not pushed)"
metadata:
  node_type: memory
  type: project
  originSessionId: 703826a5-a698-41db-ac5f-f957310bba87
  modified: 2026-09-25T22:47:19.041Z
---

A Claude background shell lives in the CLI process, so anything that makes `dispatch` replace the run (interrupt + new process) kills it and the tray pill vanishes. `RuntimeConfig::can_route` decides; the "restarting live harness" line is DEBUG, so the headed log (`~/.zeron/logs/zeron-headed.log`, INFO) never shows it. Proof path instead: the chat journal `~/.zeron/profiles/local/journals/<chat>.jsonl` shows `done interrupted` then `sessionStarted`; to see which field differed, copy `docs.sqlite3*` to /tmp and read the chat doc's commands with a scratch `crates/engine/examples` probe (`SessionDoc::read_commands`, print each Run request minus prompt). The 2026-09-26 case was Reina lowering reasoning high to low.

Landed on local main (not pushed): attachments steer (1a042f5e), reasoning changes steer a live Claude run via `apply_flag_settings {effortLevel, ultracode}` (92175bed; verified on CLI 2.1.281 with `get_settings` -> `applied.effort`), shells tray shows live output via `WatchBackgroundOutput` (7b2be1f4, 83fd916a). The Bash launch text ends ".output. You will be notified", so strip the trailing period (ef8b08ac). Model changes still restart. `subagent_tail` is dead by Reina's 2026-08-18 call; no live line for subagent rows.

**Why:** two rounds of guessing (stale tray, replaced run) were wrong until the journal and command ledger were read.
**How to apply:** when a shell or run "disappears", read the journal and the command ledger before theorizing. See [[zeron-session-status-and-subagent-sinks]] and [[zeron-fork-fmt-and-test-gotchas]].
