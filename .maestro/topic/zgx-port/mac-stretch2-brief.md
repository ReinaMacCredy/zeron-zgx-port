# Brief: Mac stretch round 2, lane {LANE}

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/mac-stretch-brief.md` (worktree, builds, commits, zgx fork, Devs, mock only, locales, v2 copies), then this file, which wins where they differ. Refer to Reina by name or as they/them.

Four lanes (H2, I2, J, K) share the worktree `.maestro/worktree/mac-stretch` at once. Round 1's lanes H and I stopped mid-way on quota, so the tree holds their uncommitted edits; the owner of each is named below. Shared files (`ui/locales/*.json`, `ui/ds/icon.luau`, `ui/ds/icon_svgs.luau`, `ui/screens/settings/init.luau`): stage only your own hunks (`git diff <f> > p`, trim `p` to yours, `git apply --cached p`, then `git commit -m ... ` without paths) and leave the rest unstaged.

Keep your own context small: read only the files your items need, run targeted tests with a filter, and write findings to your report as you go so a stop on quota loses nothing.

Devs: H2 zgx Dev 74 / gpui 82, I2 Dev 75 / 83, J Dev 76 / 84, K Dev 77 / 85. Never drive Dev 60-63, 66, 68, 69, 72; Dev 60 is Reina's.

## Lane {LANE}

{TASK}

## Report

`.maestro/topic/zgx-port/mac-{LANE}-report.md`, as in round 1's brief.
