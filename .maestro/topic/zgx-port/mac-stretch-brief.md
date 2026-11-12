# Brief: Mac stretch code lane {LANE}

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then this file, which wins where they differ. Refer to Reina by name or as they/them.

## Where

Worktree `/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch`, branch `mac-stretch`, made from `main` after cloud stretch 2 landed. Three code lanes (E, Z, V) share it at once, each on its own paths below; three proof agents drive Devs off the main checkout at the same time, so never edit the main checkout.

- Build with `CARGO_TARGET_DIR=$PWD/target` from the worktree root for root crates; `apps/zgx` keeps its own `apps/zgx/target` inside the worktree. Run `scripts/gc-target.sh` before a build. Cargo's lock serializes builds between lanes; that wait is expected.
- `git status --short` before each commit: other lanes' changes will show. Commit only your own paths (`git commit -m ... -- <paths>`), never `-a`, `add -A` or `add .`. Message in the style of `git log -5`, ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Do not merge into main, do not push this repo.
- Targeted tests only (filters); the Lead runs the full suites after all lanes. A red in a test you did not touch: check whether another lane's half edit causes it before chasing it.
- zgx fork (`~/Code/zgx`, branch `zeron-fork`): before a change there, `git -C ~/Code/zgx pull --ff-only`; commit with a test, push `origin zeron-fork` (authorized), then bump the rev in `apps/zgx/Cargo.toml` and `apps/zgx/Cargo.lock` in its own commit. If another lane bumped since, bump to the newest `zeron-fork` head, which carries both.
- Proof on a Dev: zgx Dev n {DEV} and gpui `Zeron Dev {GPUI}`, launched from the worktree's binaries with its own `ZERON_DEV_ROOT`, mock only, never signed in. Quit by pid when done.
- Mock only, never a real model. Do not rustfmt `apps/zgx`. No comments except a one-line why. Strings in both locales. v2 copies get the same change where it applies; tell the Lead which, the Lead blesses.

## Lane {LANE}

{TASK}

## Report

`.maestro/topic/zgx-port/mac-{LANE}-report.md`: per item what changed, the commit, how it was proven (test name, falsification: break it, see the check fail, restore; Dev shot path), what is left with the reason, files touched, v2 files changed.
