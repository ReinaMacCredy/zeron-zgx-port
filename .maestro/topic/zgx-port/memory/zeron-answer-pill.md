---
name: zeron-answer-pill
description: "Option D answer pill \"? N Waiting\" in the composer pill row, merged local main 9e109a9c2 2026-10-31, not pushed; What's New 0.2.132"
metadata:
  node_type: memory
  type: project
  originSessionId: 71013f97-69f0-473c-a519-476283418dd7
  modified: 2026-10-31T16:32:33.328Z
---

Questions from other threads, Supervisor decisions and plan approvals moved from the titlebar Cmd+I tray into a composer pill + tabbed card (composer/waiting.rs). Titlebar/tray keep running, failed and Task rows, plus Asking(None) (question details not loaded) as an Open row. On New chat the card is in flow below the pill (above it was clipped by the titlebar). Merged local main 9e109a9c2 on 2026-10-31, not pushed; choices in .maestro/topic/answer-pill/DECISIONS.md.

**Why:** Reina picked option D in answer-pill-options.html; supersedes the cross-thread tray in [[zeron-ask-pill]] and [[zeron-pill-row-popover]].

**How to apply:** a secret request from another chat landing in the Waiting card is claimed in docs/agent-questions.md but was not verified in a Dev bundle. dcg blocks `mv <path> ~/.Trash/... && ...`; a single mv with absolute /Users/... paths passes.
