# Brief: bring upstream v0.2.138 in, take their composer, project picker and update stack

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, except where this brief says otherwise. Refer to Reina by name or as they/them.

## Reina's words (2026-11-08, looking at upstream's zgx on Dev 68)

- "Cái update họ đưa lên đây rồi nhá ta đưa lên đây luôn": upstream shows agent updates at the titlebar's right end (a stack of provider icons, then a download arrow, before the right-panel toggle). Bring it in.
- "dùng chung composer của họ đi": use upstream's composer.
- "dùng cả project picker từ main/etc của họ bỏ toàn bộ project picker của ta": use upstream's project picker (the composer footer's `machine > project > ref` crumbs and its "Work in" menu: machines, projects, branch search, the ASCII empty state) and remove ours entirely.

## Work

1. Worktree: `git worktree add .maestro/worktree/up138 -b up138 main`, then from it `/Users/reinamaccredy/Code/zeron-fork/scripts/seed-worktree-target.sh` (copy the script into the worktree's `scripts/` if missing), and APFS-clone `apps/zgx/target` with `cp -c -R`. Build with `CARGO_TARGET_DIR=$PWD/target` for the root workspace. Reina's Dev 60 loads the main checkout's `apps/zgx/ui` live: never edit the main checkout.
2. `git merge origin/main` (128 commits, upstream `accccc852`, v0.2.138). Resolve:
   - Composer (`apps/zgx/ui/screens/chat/composer*.luau`, `ds/composer*.luau`, the deck, the footer): upstream's version is the base. Our U15 to U18 composer work goes, except what upstream does not have at all and is wired to things we keep; the model picker and effort slider (U18, Reina locked them) open from upstream's model chip. For each of our composer behaviours, write in the report: kept (on their composer), dropped (theirs covers it, say how), or dropped (theirs lacks it). Do not rebuild dropped ones; Reina decides from the list.
   - The pill row above the composer and the agent fan (U17) overlap upstream's deck (queue, subagents, running, plan). Take the deck. Keep the fan tiles only where they sit outside the composer (tab, sidebar row, Sidecar heading). List what the pill row did that the deck does not.
   - Project picker: upstream's, everywhere a project is chosen. Delete ours (find every caller: the U13 centred card, ⌘K's project part if it is ours, New chat, sidebar) and its tests, locales and v2 copies. Say what each caller now opens.
   - Update stack at the titlebar's right: upstream's, wired to our Agent updates.
   - Everything else: normal integration. Our features win where upstream did not touch the same behaviour; where both changed a thing, take upstream's unless it breaks a locked decision in `DECISIONS.md`; name each such call.
   - `crates/**` and the root workspace merge too; build gpui (`cargo build`, `cargo test -p zeron-ui --lib -- --test-threads=1`).
3. Prove on your own zgx Dev n 64 from the worktree (`cd .maestro/worktree/up138 && /Users/reinamaccredy/Code/zeron-fork/target/debug/zeron app launch --zgx --mock --n 64`, copying `scripts/run-zgx-dev.sh` from main if missing). Upstream's own build is running as Dev 68 for Reina: never drive it; read upstream's code for reference instead. Shots of composer, footer crumbs, Work in menu, update stack, both themes, under `.maestro/topic/zgx-port/shots/up138-*`.
4. Tests: full `zgx test ui` and `cargo test --no-fail-fast --tests` from the worktree's `apps/zgx`; the zgx CLI is `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli/bin/zgx` (rebuild at the pinned rev if the merge moves the zgx rev). Known reds on main now: UI `a settings link (About's rows)`, `About says which Zeron this is`; host the five in BRIEF-COMMON. `ZERON_V2_BLESS=1` last.
5. Commit on branch `up138` in the worktree (the merge commit, then fix commits; footer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`). Do not merge into main, do not push. Quit your Dev.

Mock only, never a real expensive model, never sign in.

## Report

`.maestro/topic/zgx-port/up138-report.md`: conflicts and how each was resolved; the kept/dropped list for composer and pill row; project picker callers; update stack; test results against the known reds; shots; what is left.
