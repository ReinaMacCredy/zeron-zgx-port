---
name: zeron-ui-driver
description: "App API, formerly the UI driver: `zeron app` CLI (hidden alias `ui`) + MCP app_inspect and app_drive; works on gpui and zgx; hidden from Settings > Tools and Docs, switch in Lab"
metadata:
  node_type: memory
  type: project
  originSessionId: 5fdde4c7-9b52-4b89-bdba-fa78dff01827
  modified: 2026-10-23T14:21:11.543Z
---

Renamed 2026-11-05: `ui_driver` to `app_inspect`, `ui_driver_drive` to `app_drive`, `zeron ui` to `zeron app`. Rust names (`ui_driver` modules, `ToolGroup::UiDriver`, `ui-<pid>.json`) stay on purpose. Current guide: `docs/app-api.md`. On zgx it is a thin client over `zgx inspect` (`crates/mcp/src/ui_driver/zgx.rs`); `node` names the node and `--target` the app. Older names below are historical.

The UI driver first reached local main by fast-forward at dcfe6e3a on 2026-10-18 (bundle ui-driver, w299). The follow-ups (bundle ui-driver-followups, w312) are in 73788259..7a1ec401. The Codex approval round and the last open items (bundle ui-driver-codex-approval, w327) are 23f96238..13eb21a6 plus 048c2b6a on 2026-10-19 (bundle archived, w327 done). None of it is pushed. The gpui fork branch ReinaMacCredy/zui `ui-driver` (5b30b3b) was pushed with Reina's approval.

- **Socket and builds.** Every headed app serves `~/.zeron/run/ui-<pid>.sock` + `ui-<pid>.json`; only `crates/proto/src/ui_driver.rs` (`socket_path(dir, pid)`, `descriptor_path`, `descriptor_pid`) spells those names. Observe actions work in every build; drive actions exist only under `cfg(debug_assertions)`. The guide is `docs/ui-driver.md`.
- **Two MCP tools** (decision d136, locked, supersedes d135).
  - `ui_driver` observes only. It has readOnlyHint and refuses `path` on snapshot.
  - `ui_driver_drive` takes drive actions plus frames/track with `during`. It keeps destructiveHint and refuses any app whose ipcPort equals the calling chat's engine port.
  - Codex: Zeron's thread config sets `mcp_servers.zeron.tools.{ui_driver_drive,device_close}.approval_mode = "approve"` (`PREAPPROVED_ZERON_TOOLS` in crates/harness/src/codex/mod.rs). Without it an Ask chat got "user rejected MCP tool call" (Zeron answers non-computer elicitations -32601) and Auto went to Guardian. Proved live both ways.
  - The `zeron ui` CLI and the raw socket stay ungated on purpose.
- **Waits.** `wait for:gone` takes `text`; an empty `text` (gone or text) is refused at parse time.
- **Scenarios.** `zeron ui scenario` lives in apps/zeron/src/ui_scenario (parser in parse.rs). Linux CI ui-tests runs `-p zeron --bins`. `scripts/ui-scenario.sh` runs the seeded JSON scenarios.
- **ui-driver-max (bundle ui-driver-max, w401-w412), merged local main ac0feb21 2026-10-23, not pushed.**
  - Disabled state: zui `aria_disabled`, so a tree line ends with ` disabled` and an element-addressed click on it is refused.
  - Web nodes: inline html_render cards and the Browser tab show up as `w<view>-<n>` nodes marked `web`; a click goes in as a real NSEvent.
  - New actions: `compare` (mockup against the native region), `record` (writes a scenario), `clock` (zui motion clock; ~212 sites use `gpui::motion_clock::{now,since}`), `zeron ui launch|quit`.
  - Windows transport is loopback TCP plus a token; it has not been tested live.
  - zui pin: ReinaMacCredy/zui branch `ui-driver-disabled` at rev 1d74f44 (pushed with Reina's approval).
  - What's New entries for this work are drafted in topic/ui-driver-max/u7-docs-report.md; fold them into 0.2.118.
- **Remaining a11y gaps.** The btw composer tab and the right-pane rows.
- **Pre-existing failure.** `zeron-engine` `source_control::tests::pr_first_page_is_stored_on_disk_and_served_when_cached` fails with `Decode` on main 671713e5 too. `fs_watch::registration_burst_applies_in_one_pass` is flaky under the full suite.

**Why:** agents debugged Zeron through computer use, which was slow and token-heavy.
**How to apply:**
- Verify UI work with `zeron ui ... --target "Zeron Dev <N>"` before reaching for computer use; never drive /Applications/Zeron.app. CLI args are JSON: `zeron ui click '{"select":"Button \"X\""}' --target <pid>`.
- A live Codex proof needs no bundle: run two bare `target/debug/zeron` with their own `ZERON_DATA_DIR` and `ZERON_IPC_PORT`, seed the chat by `rpc_probe` (`Mutate createChat` with `config.permissionMode`), open it with `zeron ui click`, type, `key enter`. The New chat composer in Chat mode with No project did not send; seeding avoided it.
- SIGTERM leaves `ui-<pid>.{sock,json}` like SIGKILL (gpui's quit hook does not run); `zeron ui list` prunes them.
- A fresh app shows the Appshots dialog; a click under it lands on the scrim and returns a frame with no effect. Click `Button "Not now"` first.
- A `mod x;` line inserted right under an existing `#[cfg(..)]` takes the gate from the next item; probe with `RUSTC_BOOTSTRAP=1 rustc --target x86_64-pc-windows-msvc -Zunpretty=expanded` on a no_core stub.
- `maestro decision draft <id> ... --work` fails on an edit; a following `lock` in the same `;` chain then locks the old text. Supersede with a new draft instead.

See [[zeron-worktree-and-dev-bundle]].
