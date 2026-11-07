---
name: zeron-fork-orphans-and-compacting
description: "Fork phantom-orphan fix (CLAUDE_CODE_RESUME_SOURCE_ALIVE), Compacting indicator, 200K warning merged to local main af1017dd 2026-09-23, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: dad4d3ac-958e-4457-9712-9163843179fc
  modified: 2026-09-22T18:43:04.020Z
---

Merged to local main af1017dd on 2026-09-23 (not pushed): w89 fork phantom orphans, w90 Compacting indicator, w91 200K warning.

- A forked chat's first CLI run copies the source transcript. Any background agent still running in the source shows up as `<task-notification> failed ... didn't finish before the previous session ended`, and the fork's model relaunches it. The fix is the undocumented CLI 2.1.280 env `CLAUDE_CODE_RESUME_SOURCE_ALIVE=<this run's session id>|<fork ISO time>`, plus `--session-id <minted>` on the branch run. It must be set on every later resume too. A bare boundary, or the source or parent id, silently skips copying file-history into the fork, which breaks code restore.
- Switching the Context Window changes model_options, so the engine replaces the live CLI process (RuntimeConfig::can_route). Going down to 200K with more than 200K in use makes the CLI auto-compact for about 50s on resume.
- Unverified: why the fork session was parked (idle) during that compaction. Candidates are a stray empty result, or no compact_boundary on stdout. The raw CLI stdout is not recorded anywhere.
- w90 maps every system/status frame to Compacting{active: status=="compacting"}.

**Why:** Reina hit this on 2026-09-23 testing 200K in a fork. **How to apply:** check here before touching fork/resume env or compaction status. Related: [[zeron-session-status-and-subagent-sinks]].
