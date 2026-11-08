---
name: zeron-upstream-integration-v02112
description: "v0.2.112 (+2 commits, origin 09beace0) fast-forwarded to local main a744a67c 2026-10-12, not pushed; upstream session card #867 dropped again; Zeron.entitlements carries fork apple-events key"
metadata:
  node_type: memory
  type: project
  originSessionId: 3948c21a-7c1d-4f59-995c-33bb3e69f209
  modified: 2026-10-12T07:59:50.721Z
---

origin 09beace0 (v0.2.112 + #867, #873) merged as a744a67c and fast-forwarded to local main 2026-10-12. Not pushed. Gate: `cargo build -p zeron` on main, zeron-ui lib 2664 ok, engine lib 2070 ok, proto/mcp + engine projectless/device_routing/workspace_files/rich_composer_delivery ok.

Seams:
- Upstream session card (#867, session_info.rs, `session_info_hidden`, titlebar toggle, transcript right reserve) stays dropped per E3 of [[zeron-upstream-integration-v02111]]; the fork keeps `sidecar_collapsed`. DockedComposer `shift_x` from #876 is left in, unused by the shell.
- #812 renamed Dictation.entitlements to Zeron.entitlements; the fork's `com.apple.security.automation.apple-events` key moved into it, and the fork's signing scripts (cua-driver signing, identity lookup) point at it.
- #843 two-worker runtime applied to the fork's `Command::Mcp { chat, port }` / `mcp_cli` bridge. Upstream crates/mcp/src/tools.rs is not a module on the fork; deleted again.
- #876 projectless scratch folders: the engine mints the scratch cwd in createChat and doc_host routes `~` runs to the chat row, so fork tools (zeron mcp create_thread, delegate_task, sidechat) needed no port. Fork's `ensure_sidechat_active` runs before the upstream `resolve_chat_cwd`.

Installed: /Applications/Zeron.app rebuilt from a744a67c on 2026-10-12 (package-macos.sh from the main checkout, staging ~/.zeron/app-staging/Zeron-0.2.112-a744a67c.app, /tmp/zeron-tools/swap-relaunch-a744a67c.sh via python3 Popen start_new_session; result in /tmp/zeron-relaunch.log). Same day origin/main had nothing new; origin/zeron/mcp-orchestrator (f329d667, async delegation) is an unreleased upstream branch, not merged.

**How to apply:** next integration starts from main and keeps these seams.
