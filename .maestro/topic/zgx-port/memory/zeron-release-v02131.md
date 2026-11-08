---
name: zeron-release-v02131
description: "v0.2.131 = fork-only release (UX consolidation + 0.2.130 fork merge) from bc87b9ad8, local main == reina/main; upstream #1092 Background processes deliberately NOT integrated"
metadata:
  node_type: memory
  type: project
  originSessionId: 71013f97-69f0-473c-a519-476283418dd7
  modified: 2026-10-31T10:23:12.370Z
---

On 2026-10-31 Reina said "release + integrate". The release was built this way:
- `reina/main` (the 0.2.130 release plus the worded update-check fix 373122157) was merged into local main. That ended the lag noted in [[zeron-upstream-integration-v02130]].
- The version was bumped to 0.2.131 at bc87b9ad8.
- The ff push went to reina/main, followed by the release.yml dry run and then tag v0.2.131.

Upstream origin/main had 12 untagged commits past v0.2.130, mostly Edge/Web. One is #1092 Background processes: 44 files and a new Background tray above the composer. Merging it gave 24 conflicts and overlapped the UX consolidation (Sidecar Running, triage tray), so it was left out.

Merge resolutions:
- `adopt_canvas_terminals` was dropped, because S6 778f5845c moved the right-pane terminal into the dock.
- `chat_backdrop` was renamed to `page_backdrop` (theirs).
- release.rs visuals were unioned, 19 in total.

RELEASED 2026-10-31 at ce9ee8e85: Latest, 8 assets, tag run 41188796645. The first dry run failed on two problems, fixed in this order:
- 956c115cd: 778f5845c had deleted `set_right_occlusion` but left its `#[cfg(any(macos, windows))]` behind, and that cfg then attached to `set_presentation`, which broke the Linux build.
- ce9ee8e85: the harness test was updated so that Full access still asks for plan approval.

Run a Linux-only scan when deleting a cfg-gated fn: macOS builds never catch an orphaned cfg. Local `cargo test -p zeron-harness/-engine` on this Mac also has failures CI does not: device_hub (live sims), antigravity (`agy` installed), acp Antigravity, and claude `shared_skill_colliding` (/var vs /private/var). Use `--no-fail-fast`, because acp.rs aborts before claude.rs runs.

**Why:** the fork ships upstream releases (tags), not upstream main. Numbering 0.2.131 ahead of upstream means upstream's own 0.2.131 lands as the next free number.
**How to apply:** integrate #1092 when upstream tags it. Design its tray against [[zeron-ux-bloat-audit]] seams (`Shell::triage`, Sidecar) instead of adding a door. Related: [[zeron-public-repo-releases]].
