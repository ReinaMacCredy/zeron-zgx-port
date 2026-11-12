# Sub-brief: up138 merge, apps/zgx Rust half

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md` (read in full; "Rules for running things" applies: `env -u` the seven ZERON_* variables, `ZIG=/opt/homebrew/opt/zig@0.16/bin/zig`, no rustfmt on apps/zgx files, no comments beyond a one-line why). Parent brief: `.maestro/topic/zgx-port/up138-brief.md`.

Worktree: `/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/up138` (branch `up138`). A `git merge --no-ff --no-commit origin/main` (upstream v0.2.138, `accccc852`, merge base `cb5f813bb`) is IN PROGRESS. Two other agents work in the same worktree at once: one on `Cargo.toml`/`Cargo.lock` (root), `crates/**`, `apps/ios/**`, `apps/android/**`; the parent on `apps/zgx/ui/**`.

## Owned paths
`apps/zgx/src/**`, `apps/zgx/Cargo.toml`, `apps/zgx/Cargo.lock`. Nothing else; never edit the main checkout `/Users/reinamaccredy/Code/zeron-fork`.

Already done by the parent: `apps/zgx/Cargo.toml` is upstream's file with the zgx git URL/rev switched to `https://github.com/ReinaMacCredy/zgx` rev `0f65313a3ba935aba1ae249a54316ccbde3196e4` (our fork, now merged with upstream's zgx `ce91055f`) and our `zeron-computer-host` path dep kept. `apps/zgx/Cargo.lock` is main's with the rev swapped; let cargo re-resolve it (upstream added `miniz_oxide`, `chrono`, `serde`). `src/main.rs` conflict is resolved (upstream's `raise_open_files`). `git add` those three when you have built.

## Forbidden git operations
No `git commit`, `git merge --abort`, `git stash`, `git checkout`, `git reset`, `git add -A`/`.`/`-u`. Take a side with `git show main:<path> > <path>` or `git show origin/main:<path> > <path>`. `git add <path>` only for files you resolved.

## Policy: a union
The Luau side decides which features show, and it may call any host action from either side, so keep every host action, watch and field of both sides. Concretely:
- `src/chat.rs` (14 hunks), `src/sessions.rs` (12): keep both sides. Upstream reworked a chat's rows (out-of-view rows kept compressed, `FoldedEntry`, built on a worker: `stepping`), routed actions to a chat's host (`which`/`pick`), added waits/sleep (`stop_waiting`, `sessions.sleep`), the heartbeat publishing nothing; ours added queue/steer_all/limit/compact/predictions/work tree/stats/pills/review/profiles/parents (`with_parents`) and more. Where both changed one line, merge their intent (e.g. our `with_parents` plus upstream's `by_field`; upstream's `stepping` filter plus our `stats` field). Upstream's `chat.queue` host routing: take the routed form (`pick`) where ours already uses it.
- `src/shortcut_tests.rs`: upstream changed ⌘W to close the visible panel's tab wherever the keyboard is; ours changed it so a new chat's page never closes the window (only off the chats, e.g. Settings, does). Both rules hold together: take upstream's tests and adjust their "no chat: the window" steps to our rule (from `/` ⌘W stays; from Settings it closes), keeping our settings step. The Luau side of ⌘W (`ui/screens/shell/keys.luau`) is the parent's; if the test cannot pass until it lands, say so.
- Any other conflict under `src/`: same union rule; name each call in the report.

## Checks (from `apps/zgx`)
- Wait until the root workspace conflicts are cleared before building (`git -C .. diff --name-only --diff-filter=U -- ../../crates ../../Cargo.toml` empty, run from `apps/zgx`; poll at most every few minutes, do not hold on sleep loops longer than needed). The target `apps/zgx/target` is APFS-seeded from main.
- `env -u ... ZIG=... cargo build --bin zeron-zgx`, then `cargo test --bin zeron-zgx --no-run`.
- Pure-Rust tests that do not mount the Luau UI (e.g. `cargo test --bin zeron-zgx -- sessions::` / `chat::` unit tests): run them. Tests that mount `ui/` depend on the parent's unfinished Luau; do not try to fix those.

## Report
Write `.maestro/topic/zgx-port/up138-zgxrs-report.md`: per conflicted file and hunk group, how resolved; build/test results; anything left. Return a short summary.
