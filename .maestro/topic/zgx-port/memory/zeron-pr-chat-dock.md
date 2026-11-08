---
name: zeron-pr-chat-dock
description: "PR mini chat 2026-10-07 - fixes merged 4e79d3d2 (footer + any permission mode, New chat button, idle expiry setting default 30 min); redesign to docked growing bar locked d102-d105 (w184), built + fast-forwarded to local main 39f090f5, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 38ad7cbd-106a-4e51-b581-280bd81570a5
  modified: 2026-10-07T13:23:39.613Z
---

Fixes merged local main 4e79d3d2 2026-10-07, not pushed: PR chat no longer forced to Ask (Reina reversed the 2026-10-05 Ask-only lock: "like the main composer"), full composer footer, header New chat, Settings > Source Control "New chat when idle" (Never/5/10/30 min/1h/1d, default 30).

Redesign locks (w184): d102 docked bar that grows (idle = composer only; sheet grows up; Fold/Esc), d103 drop Mini chat style setting, d104 selecting another PR keeps the sheet open and switches session, d105 height follows content capped at 60%. Mockup `.maestro/demo/pr-chat-redesign/index.html` (v1 placement options in placement-v1.html); reports fix-report.md / dock-report.md there.

**Why:** next PR chat change must respect these locks.
Built: a48daecd..39f090f5 on local main (ff from 4e79d3d2, rollback = reset to it). Open: time-left label has no timer, draft dropped on PR switch, empty band under transcript, Esc/animation/cards unchecked by hand; send knob needs composer-defaults.json harness mock.

**How to apply:** read dock-report.md before touching shell/pr_chat.rs. Related: [[zeron-pr-page-chat-style]], [[zeron-git-tab-and-pr-chat-design]].
