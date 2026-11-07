---
name: zeron-upstream-integration-v0298
description: integrate/v0.2.98 LANDED on local main 2026-09-30 by fast-forward to da9d0939 (integrate/v0.2.98-tabfade = v0.2.98 + main incl. tab fade); main is now 0.2.98, not pushed; the two dirty main-checkout files were backed up in tmp/
metadata:
  node_type: memory
  type: project
  originSessionId: f864ecb9-4ce8-4449-a637-76fd58fbde10
  modified: 2026-09-29T21:17:55.876Z
---

Worktree `.maestro/worktree/integrate-v0298`, branch cut from integrate/v0.2.97 (ffd846e9), merged local main 7ad341f7 (266f1420, clean), then origin/main 8f62632a v0.2.98 (282b28ab). A later thread cut `integrate/v0.2.98-tabfade`, cherry-picked the tab fade (19af7d53) and merged main (da9d0939, conflicts in composer footer + transcript timestamps, tray skips the new `Fork` part). That exact tree is the /Applications build installed 2026-09-30 03:40.

Only conflict in the upstream merge: docs/mcp.md modify/delete. Every integration since v0.2.86 dropped upstream's docs/mcp.md (fork's zeron mcp kept), so it stayed deleted.

Landed 2026-09-30: Reina chose "back up then merge". The dirty pbxproj (Xcode reordering the two test targets, no signing settings) and subagent.rs (byte-identical to the branch) were copied to `tmp/*.dirty-20260922`, restored to HEAD, then `git merge --ff-only integrate/v0.2.98-tabfade`. zeron-ui lib on main 1793/0. Not pushed. Branches integrate/v0.2.92..v0.2.98 and their worktrees are superseded but were left in place.

**Why:** the blocker recurred five integrations in a row; the next integration starts from main at 0.2.98.
**How to apply:** start v0.2.99+ from main directly; see [[zeron-upstream-integration-v0297]] for seams and the install recipe.
