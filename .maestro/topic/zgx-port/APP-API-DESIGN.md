# Private app API: design

Reina, 2026-11-05: "CÓ" (end state: zgx replaces gpui). "bạn đọc các thread của tôi để hiểu rõ sau đó back lại với tôi nhá", "cho phép dọn để chuẩn bị đường", "cái zeron driver đồ của ta để bạn drive á! cho nó là kiểu private api để ta test và điều phối app nội bộ chỉnh qua bản mới thành như vậy và đổi tên 2 cái đó+ ưu tiên port cái tool đó qua để tăng hiệu suất bạn test".

Assumption, state it in the report: "2 cái đó" = the `ui_driver` and `ui_driver_drive` tools (and with them the CLI `zeron ui`). She named no new names.

## Names

- MCP `ui_driver` -> `app_inspect`; `ui_driver_drive` -> `app_drive`. Constants `TOOL`, `DRIVE_TOOL` in `crates/mcp/src/ui_driver.rs`; `UI_DRIVE_TOOL` in `crates/harness/src/codex/mod.rs`; list in `crates/mcp/src/lib.rs:3794`; `crates/proto/src/tools.rs:137`; tests in both.
- CLI `zeron ui` -> `zeron app`, hidden from `--help`; `ui` stays as a hidden alias so running threads and `scripts/scenarios` don't break. `crates/cli/src/lib.rs:100,260`.
- Internal Rust module names stay (`ui_driver`, `UiDriverDescriptor`, `ui-<pid>.json`): not agent-facing, and `crates/ui/src/ui_driver` dies with gpui.

## Private

- Not in Settings > Tools: filter `ToolGroup::UiDriver` out of the visible list (`crates/ui/src/settings/tools.rs:611`, `crates/proto/src/tools.rs`), tool stays available to agents.
- Not in public Docs: `crates/ui/docs/agent-tools.md:35,56`, `crates/ui/docs/command-line.md:30`, `crates/ui/whats_new.toml:531` (old entry, leave history or reword).
- Doc stays for us: rename `docs/ui-driver.md` -> `docs/app-api.md`, add zgx section. Update `AGENTS.md:41`, `.claude/skills/zeron-whats-new-docs/SKILL.md:66`, `scripts/scenarios/README.md:9`.

## Reaching zgx: thin client, not a port of 8K lines

`zgx inspect` already serves tree, node, find, state, errors, lint, frames, memory, snapshot, click, hover, right-click, drag, type, key, scroll, command, set, wait, sleep, mark, record, replay, search, zoom, switch. Wire: unix socket `$TMPDIR/zgx-inspect-<uid>/<pid>.sock`, one JSON line each way: request `{"cmd":"tree","target":"..."}`, answer `{"ok":true,"text":..,"data":..}` or `{"ok":false,"error":..}`. Field names per cmd are in `~/.cargo/git/checkouts/zgx-d8dd6e15d8b4009f/99a50ad/crates/zgx-script/src/bin/zgx.rs:568-640` (`target`, `text`, `to`, `dy`, `keys`, `id`, `name`, `value`, `ms`, `n`, `query`, `timeout_ms`). Guide: `.../99a50ad/docs/agents/inspect.md`. Snapshots render on a locked Mac.

1. `crates/proto/src/ui_driver.rs`: `UiDriverDescriptor` gains `#[serde(default)] protocol` (Native default, Zgx). Add `ZGX_INSPECT_COMMANDS` and `ZGX_DRIVE_COMMANDS`; unknown commands refused by `app_inspect` (fail closed). The app-identity `--target` stays; the node target is `node` in JSON, mapped to the wire's `target`.
2. `apps/zgx/src/main.rs` `serve_with` (line ~823): when devtools serve on the main window, write `~/.zeron/run/ui-<pid>.json` with `protocol: zgx`, the inspect socket, label, data dir and port from `engine::get().ipc_endpoint()` (may need a retry until the engine answers), `input: true`, version. Remove on exit; the client already prunes dead pids. Label from `ZERON_DEV_APP_NAME`, default `Zeron Beta Dev`.
3. `crates/mcp/src/ui_driver.rs` `run_in`: for a Zgx target, send `{"cmd": action, ...args}`, unwrap answer to `text` or `data`. Own-engine refusal applies unchanged. Snapshot: `out` path. `list` shows both kinds.
4. `launch`: `{"action":"launch","zgx":true,"mock":true}` builds and starts zgx through a new `scripts/run-zgx-dev.sh`: N 60-99, port 49800+N, root `target/zgx-dev<N>`, env as in `.maestro/topic/integrate-v02136/tools/zgx-lab.sh` (`ZERON_ZGX_ENGINE_PORT/DATA/HOME/BIN`, `ZERON_ZGX_EDGE=http://127.0.0.1:9`, `ZERON_ZGX_MOCK=1`, `ZERON_ZGX_NO_BROWSER=1`, `ZERON_HARNESS=mock`), release binary `apps/zgx/target/release/zeron-zgx main --inspect`. `quit`: SIGTERM the pid and the engine in `<data>/engine.lock`, guards unchanged (never port 27654). Lab repo needs a commit, or first send is undelivered.
5. Not ported until a port needs them: `clock`, `compare`, `audit`, scenario runner on zgx. Say so.

## Proof

Launch via `zeron app launch --zgx --mock`; `zeron app list` shows it; `tree`, `click`, `type`, `snapshot`, `frames`, `wait` work; a chat turn runs on mock; `app_drive` refuses the app serving its chat; gpui Dev 66 still answers through the same CLI; `zeron ui` alias works. Settings > Tools no longer shows the group on a gpui Dev. Tests: `cargo test -p zeron-mcp ui_driver`, `-p zeron-proto`, `-p zeron-harness` codex approval, `-p zeron-ui --lib settings::tools` and `docs::`.

Never touch Beta pid 38436: Reina runs it on the real engine (27654) from `target/package-beta` since 15:49. Don't rebuild `target/package-beta` or quit it.
