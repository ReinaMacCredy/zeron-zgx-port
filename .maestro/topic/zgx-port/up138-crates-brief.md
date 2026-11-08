# Sub-brief: up138 merge, root workspace half

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md` (the "Rules for running things" part: `env -u` the seven ZERON_* variables, no ~/.zeron, no real model). Parent brief: `.maestro/topic/zgx-port/up138-brief.md`.

Worktree: `/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/up138` (branch `up138`). A `git merge --no-ff --no-commit origin/main` (upstream v0.2.138, `accccc852`, merge base `cb5f813bb`) is IN PROGRESS there. Another agent (the parent) is resolving `apps/zgx/**` in the same worktree at the same time.

## Owned paths
`Cargo.toml`, `Cargo.lock` (root), `crates/**`, `apps/ios/**`, `apps/android/**`. Nothing else. Never touch `apps/zgx/**`, never edit the main checkout `/Users/reinamaccredy/Code/zeron-fork`.

## Forbidden git operations
No `git commit`, `git merge --abort`, `git stash`, `git checkout`, `git reset`, `git add -A`/`.`/`-u`. The parent owns the merge commit. Take a side with `git show main:<path> > <path>` or `git show origin/main:<path> > <path>` (the dcg guard blocks `git checkout <ref> -- <path>`). When a file is resolved, `git add <that path>` only.

## Policy
Normal integration. Our features win where upstream did not touch the same behaviour; where both changed one thing, take upstream's. Usually that means a union: keep both sides' additions and make them compile together.

- Modify/delete conflicts: `crates/mcp/src/{jsonrpc,tools,zeron}.rs`, `crates/ui/src/background_tray.rs`, `crates/ui/src/shell/session_info.rs`. Our side deleted or moved these (find where: `git log --full-history --oneline main -- <file>`, and look for the code under a new path, e.g. the mcp tools may live in another crate after our relay-layer merge; `session_info.rs` went with f2ed4db60 "Drop the session card and move its actions into the sidecar"). Our deletion stands, but upstream's diff on each (`git diff cb5f813bb origin/main -- <file>`, e.g. `wait_on_background`, wait-through-chat) must be ported to wherever our tree has that code now, then `git rm` the file.
- `apps/ios/Zeron/Core/Generated/zeron_core.swift` is uniffi output: regenerate it if the repo has a script for that (look under `scripts/ios`), else take upstream's and say it needs regenerating from `crates/mobile`.
- `Cargo.lock`: resolve so `cargo build` re-resolves cleanly; do not hand-pick versions without need.
- Version: upstream bumped to 0.2.138. Keep whatever version line upstream has unless our side changed it for a fork reason; report which you took.

## Checks (from the worktree root)
- `scripts/gc-target.sh` first, then `CARGO_TARGET_DIR=$PWD/target cargo build` (the target is already APFS-seeded from main).
- `CARGO_TARGET_DIR=$PWD/target cargo test -p zeron-ui --lib -- --test-threads=1`.
- Run the tests of the crates whose conflicts you resolved (`cargo test -p <crate>`; `zeron-sync` needs `--features mock-server`). Compare any red against the same test at `main` before blaming the merge (a clean check at main: build it in a scratch worktree only if needed, or reason from the diff).
- iOS/Android: no build required; say what you did not build.

## Report
Write `.maestro/topic/zgx-port/up138-crates-report.md`: per conflicted file, how resolved (ours / theirs / union, and which behaviour was ported where); build and test commands with results; anything you could not resolve. Then return a short summary.
