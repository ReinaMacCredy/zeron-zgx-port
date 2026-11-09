# Cloud rules for zgx port units (override BRIEF-COMMON where they differ)

Read `BRIEF-COMMON.md` first, then this. Where they differ, this file wins.

## Where and how

- Repo `/home/user/zeron-zgx-port`, Linux, no macOS, no display of Reina's. Branch is whatever is checked out (second stretch: `zgx-port-cloud-138`). Do not switch branches, do not commit, do not push: the Lead commits.
- Edit `apps/zgx/ui` and `apps/zgx/src` in place. Nobody hot-loads this tree, so the scratch copy plus `mv` rule does not apply.
- Paths in BRIEF-COMMON under `/Users/reinamaccredy/...` or `/private/tmp/...` do not exist. Memory notes: `.maestro/topic/zgx-port/memory/`.
- Toolchain (rebuilt 2026-11-08 on the second stretch's machine, same paths as the first): `export ZIG=/opt/zig016/ziglang/zig` (`pip install --target /opt/zig016 ziglang==0.16.0`; ziglang.org is blocked). Luau runner: `/opt/zgxcli/bin/zgx`, built at rev `0f65313a` (the rev pinned in `apps/zgx/Cargo.toml`) from a shallow clone at `/opt/zgxsrc` with `CARGO_TARGET_DIR=/opt/zgxcli-target cargo install --locked --path crates/zgx-script --bin zgx --features inspect,i18n --root /opt/zgxcli` (its target dir deleted after). System packages: `libdbus-1-dev libxkbcommon-x11-0 libxkbcommon-dev mesa-vulkan-drivers imagemagick pkg-config libwebkit2gtk-4.1-dev libgtk-3-dev`.
- Unset these for every test and launch: `ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID`.
- UI tests, from `apps/zgx`: `/opt/zgxcli/bin/zgx test ui [name substring]` (0 passed means the filter matched nothing). Host tests, from `apps/zgx`: `ZIG=$ZIG cargo test --bin zeron-zgx -- <filter>`; the full `cargo test --no-fail-fast --tests` is slow on 4 cores, run it once at the end, or leave the full run to the Lead and say so.
- Memory (15 GB, 4 cores): the container restarted once (2026-11-09, exit 137) while two delegates built and ran full suites at once; run one full suite at a time, never `zgx test ui` beside `cargo test --tests`, and `cargo test -j2` when another build runs.
- `cargo test --tests` leaves a ~580 MB `zgx-cli-<name>-<pid>` dir per run in the temp dir (`tests/cli.rs`): run host suites with `TMPDIR=/tmp/cloud/tmp` and delete what your own run left there; the guard refuses sweeping `/tmp` itself.
- Disk is limited (about 25 GB free). Never build a second target dir, never `cargo build --release`, never build `crates/ui` (gpui) or the root `zeron` package; root crates such as `zeron-proto` or `zeron-engine` only when a brief says (`CARGO_TARGET_DIR=/opt/engmini/target CARGO_INCREMENTAL=0 cargo test -j2 -p <crate>` from the repo root: the root workspace's own `target/` would be a second target dir, and incremental dirs there grew to 7 GB in one run). Do not `cargo clean`.
- No `gh`, no reading `zeronsh/zeron` PRs: the cloud has no access. Each upstream PR a brief names goes on the report's Mac list as "to read on the Mac", with what to look for.

## Running the app

A live mock Dev runs here under Xvfb `:99`: engine `/opt/engmini/target/debug/zeron-engine` (a standalone crate at `/opt/engmini`, path deps on `crates/engine`, `crates/cli`, `crates/update`, no gpui; always the mock harness; answers `--build-id`, `--version`, `--noop-browser`, no `mcp` or `hook`), app `apps/zgx/target/debug/zeron-zgx`. On a fresh machine rebuild it from the copies in `cloud/` (`engmini-Cargo.toml`, `engmini-main.rs`, `launch.sh`, `quit.sh`, `DRIVE.md`): copy them to `/opt/engmini` (`Cargo.toml`, `src/main.rs`) and `cargo build -j2` there (about 4.4 GB of target). Read `/opt/engmini/DRIVE.md` for launch (`/opt/engmini/launch.sh [UI_DIR] [RUN_DIR]`, default run dir `/tmp/cloud/dev`, engine port 27899, own data and homes), quit (`/opt/engmini/quit.sh [RUN_DIR]`, by pid), driving with `zgx inspect --app $PID` (tree, find, click, type, key, wait, mark, frames) and the mock chat recipe. Rebuild the host with `cargo build` from `apps/zgx` (debug) before launching when `apps/zgx/src` changed. Use it for behaviour: keys, focus, click outside, idle frames, timing. Its numbers are Linux under Xvfb with software rendering: say so beside each, and never let them stand in for the Mac's. `snapshot` does not work; `DISPLAY=:99 import -window root <png>` gives a shot good for layout only. Colours, pixels, real popups, feel and keystroke timing still go on the Mac list. One Dev at a time: quit it when done.

## Mac proof list

Every shot, colour sample, live frame count, keystroke timing, feel and hand check the brief asks for goes into the report's `## Mac proof list` section, each with exact steps (which Dev, which seed, which keys, which file to save, what number to compare against), so one Mac session can run them all later. Number them `<unit>-M1`, `<unit>-M2`, and so on.

## Still in force

Mock only, never a real model (this machine has a `claude` CLI on PATH, `/opt/node22/bin/claude`: an engine set to Auto can find it, so on any cloud Dev set Settings > Code review's reviewer to Mock before pressing Review, and never send on a non-mock chat; U27b found this); if mock truly cannot produce a row, say so, do not run Haiku or Luna here either (no credentials). Never sign in. Do not rustfmt `apps/zgx`. No comments except a one-line why. Strings in both locales (`ui/locales/en.json`, `zh-Hans.json`; `tools/i18n.py merge` regenerates `ui/ds/locale_en.luau`; undo its `spend` reformat). Do not touch `crates/**` unless the brief says. Do not split `shell.rs`, `transcript.rs`, `composer.rs`, `pickers.rs`. v2 copies (`ui/templates/zeron-v2/`) get the same change where it applies; the Lead runs `ZERON_V2_BLESS=1` last, tell the Lead which v2 files changed.

## zgx fork

If a row needs a zgx core change, do not make it in the cloud unless the brief says so: name the change, the file in `ReinaMacCredy/zgx`, and leave the row PARTIAL with the reason.

## Report

`.maestro/topic/zgx-port/<unit>-report.md`: per feature what changed and how it was proven (layer: Luau test, Rust test), falsifications (break, see the check fail, restore), test results against the Linux baseline in NOTES.md, rows left with reasons, the `## Mac proof list`, files touched, and which v2 copies changed. Update the checklist verdict cells of rows you worked on (`HAVE` only when wired and proven by a test; a row whose only missing proof is visual stays `PARTIAL (Mac proof <id>)`).
