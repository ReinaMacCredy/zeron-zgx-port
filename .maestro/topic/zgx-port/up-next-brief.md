# Brief: upstream integration (zeron origin/main + zgx upstream)

Refer to Reina by name or as they/them. Write your findings to `.maestro/topic/zgx-port/up-next-report.md` as you go (a stop on quota must lose nothing).

## Goal

A branch `up-next` in worktree `.maestro/worktree/up-next` (from local `main` c44c0c725) that carries zeronsh/zeron `origin/main` (19 commits ahead: edge relay layer, chimes kernel-deadlock fix #1333, Windows mic names #1334, codex usage key, change-request git off-runtime, Linux dropped-image fix, zgx plugin scene3d + "Open on GitHub" fix, long chats on other devices) and a zgx pin on a `zeron-fork` rebased onto upstream zgx `2e2334a3f3611caa23684ef40709c466456a36b5` (the rev upstream zeron pins). Verified green as below. Do not merge into main: the Lead runs the merge gate.

## Steps

1. `git worktree add .maestro/worktree/up-next -b up-next main`, then `scripts/seed-worktree-target.sh` from the worktree before any build. `git fetch origin`, `git merge origin/main`. Resolve conflicts keeping the fork's behavior and adding upstream's; for `apps/zgx/Cargo.toml`/`Cargo.lock` take ours for now (step 3 bumps it). Our Device 3D view stays on our own `ui.gpu_view` (upstream scene3d has no texture and no screen touch); upstream's plugin scene3d API must still work for plugins.
2. zgx fork `~/Code/zgx` (remotes: `origin` = ReinaMacCredy/zgx, `upstream` = zeronsh/zgx). Branch `zeron-fork` is at `d4ab8d9eb`; merge-base with 2e2334a3 is `ce91055fb`; ours has 23 commits, upstream 2 (`7714321b1` ui.mesh, `2e2334a3f`). First push a backup branch `origin zeron-fork-pre-2e2334a3` at `d4ab8d9eb` (main's current pin must stay fetchable). Then rebase `zeron-fork` onto `2e2334a3f` (in a zgx worktree if `~/Code/zgx` has other work; its `.maestro/` is untracked, leave it), run zgx's own tests for the crates you touched in conflicts, `git push --force-with-lease origin zeron-fork` (authorized for this fork branch only). Bump `apps/zgx/Cargo.toml` and `apps/zgx/Cargo.lock` to the new head in its own commit on `up-next`.
3. Build a zgx CLI at the new head: `cargo install --locked --path crates/zgx-script --features inspect,i18n --root <scratch>/zgx-cli-up` from the zgx checkout (own `CARGO_TARGET_DIR`), use it for `zgx check`/`zgx test` in `apps/zgx`.
4. Verify on `up-next`, all with `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` and `scripts/gc-target.sh` before cargo:
   - root crates the merge touched (`cargo build`/`cargo test -p` engine, rpc, sync with `--features mock-server`, mcp, voice, proto, harness), `cargo test -p zeron-ui --lib -- --test-threads=1`;
   - `apps/zgx`: `cargo build`, host tests (`cargo test`), the zgx UI suite with the new CLI, `zgx check` error count;
   - `edge/`: its own test command (read `edge/package.json`), only if it runs offline with no real credentials.
   Known reds that are not yours (also red on main): host `fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`; engine `git_service_tests::a_watched_checkout_says_when_it_moves_and_never_for_its_own_reads` (and the flaky `a_linked_worktree_is_told_of_its_own_branch_and_index`); `agent_context_budget`. Main's baselines: zeron-ui lib 2799/0, zgx UI 1533/0, `zgx check` 1261 errors. Any new red: check it against main before chasing it (`git stash` is not allowed; use a second build of main if needed), fix what the merge broke.
5. Report: merge commit, conflicts and how each was resolved, zgx rebase result (new head, conflicts), bump commit, each suite's numbers, anything left with the reason.

## Rules

- Never push zeronsh/zeron or zeronsh/zgx, never push the zeron repo at all, no tag, no version bump (stays 0.2.132), no What's New.
- Mock only, never a real model. No Devs needed; if you must launch one, zgx Dev 74 / gpui Dev 82, mock, never signed in, quit by pid. Never drive Dev 60-63, 66, 68, 69, 72; never port 27654; never write under `~/.zeron`.
- Do not rustfmt `apps/zgx`; Rust elsewhere only per file through stdin (`rustfmt --edition 2024 < f > f.tmp && mv f.tmp f`), never `cargo fmt`.
- The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`: use `git show ref:path > path` and `find X -mindepth 1 -maxdepth 1 -exec rm -r {} +`.
- Commit messages in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No comments in code except a one-line why. Strings in both locales.
- Keep disk above 10 GB (`df -h /`).
