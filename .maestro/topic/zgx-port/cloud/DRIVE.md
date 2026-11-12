# Driving the cloud mock Dev (second stretch machine, rebuilt 2026-11-08)

Engine: /opt/engmini/target/debug/zeron-engine (standalone crate /opt/engmini, path deps on
crates/engine, crates/cli, crates/update; mock harness always; line-tables debuginfo, deps none).
Rebuild after crates/engine changes: `cd /opt/engmini && ZIG=/opt/zig016/ziglang/zig cargo build -j2`.
App: apps/zgx/target/debug/zeron-zgx (`cargo build` from apps/zgx when src/ changed).

Launch: `/opt/engmini/launch.sh [UI_DIR] [RUN_DIR]` (defaults apps/zgx/ui, /tmp/cloud/dev).
Starts Xvfb :99 if none, an engine on port 27899 (PORT=... to change) with data RUN/engine and
home RUN/home (a git project at RUN/home/project), and the app with ZERON_ZGX_MOCK=1, its own
home RUN/apphome, `--inspect`. Pids in RUN/pids (APP=, ENGINE=). Logs RUN/app.log, RUN/engine.log.
Quit: `/opt/engmini/quit.sh [RUN_DIR]` (by pid). One Dev at a time.

Drive (run from /tmp so zgx finds no zgx.json): `. /tmp/cloud/dev/pids; Z="/opt/zgxcli/bin/zgx inspect --app $APP"`
then `$Z tree [--depth N]`, `$Z find`, `$Z click '"Label"'`, `$Z type @<id> "text"`, `$Z key enter|ctrl+enter|cmd-k`,
`$Z wait <target> --text T`, `$Z mark a`, `$Z frames --since a`. Key names: `ctrl+enter` works, `ctrl-enter` does not.

Mock chat recipe (fresh run dir):
1. `$Z click "#rail-new-chat"`, then `$Z click '"Add a project"'` (upstream's New project palette).
2. `$Z key enter` (picks device `vm`), `$Z type "#palette-search" "/tmp/cloud/dev/home/project"`, `$Z key ctrl+enter` (Add project).
3. The composer's field is `textbox "Message"`: find its @id in `$Z tree --depth 40 | grep Message`, `$Z type @<id> "hello mock"`, `$Z key enter`.
4. The mock reply ("Every turn flows through the same path: ...") lands in a few seconds.

Shots: `DISPLAY=:99 import -window root <png>` (layout only; software rendering). `snapshot` gives no picture on X11.
Engine RPC: `python3 -I apps/zgx/scripts/smoke_rpc.py 27899 /tmp/cloud/dev/engine <Method> '<json>'`.
