---
name: zeron-review-outcomes
description: "Review card per-finding outcome (Fixed/Skipped/No change/Open/Agent on it) via zeron mcp resolve_findings; merged local main b267c7c8 2026-10-17, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: ff3637de-bc30-46dc-a8c3-68c568965b8d
  modified: 2026-10-17T03:26:29.721Z
---

w256, merged local main b267c7c8 2026-10-17, not pushed. Engine now owns the zeron-review fence parse (engine/src/review.rs parse_findings, ids F1.. by reply order, gaps on dropped items); Delegation carries finding_outcomes / findings_handed / findings_announced; task_status lists findings + next; RPCs ResolveReviewFindings + HandReviewFindings; context_nudge names each handed unresolved id once. Report + shots in .maestro/topic/review-outcomes/.

**Why:** Reina could not tell which of 5 findings the agent fixed after an agent-run review (thread c38a6c24); the agent's narration skipped the two Risk findings.

**How to apply:** Fix/Fix all hands ids at staging, not at send (clearing staged comments still leaves them handed). "Agent on it" was never seen on screen, only unit-tested. Capture knob ZERON_OPEN_DIALOG=review-findings opens the card. Dev reviewer resolves to real Claude Code even with restricted PATH, so mock replies are not used. Builds on [[zeron-review-button]].
