---
name: zeron-upstream-integration-v02111
description: "v0.2.111 fast-forwarded to local main d1947003 2026-10-11, not pushed; tabbed cmd+K + fork palette drag kept; session card being dropped for the sidecar (E3, fix/drop-session-card)"
metadata:
  node_type: memory
  type: project
  originSessionId: 80d46764-f954-4ba7-9b5a-c99450c1c2bd
  modified: 2026-10-11T08:57:06.488Z
---

origin v0.2.111 (40091d46) merged as d1947003 on integrate/v0.2.111 and fast-forwarded to local main 2026-10-11. Not pushed. Gate on main: touched crates build, zeron-ui lib 2647 ok. Engine: 4 failures, all pre-existing (see [[zeron-upstream-integration-v02108]] verdict).

Seams (full report .maestro/topic/integrate-v0111/report.md, decisions DECISIONS.md E1-E3):
- Cmd+K = upstream tabbed palette (fff search) + fork terminal commands, row drag, person-opened filter, harness marks.
- Columns = upstream panel_layout window fit; sidecar + split take from the remaining conversation width; cached panel key.
- Titlebar = fork session/terminal tabs + upstream folder-tree and pane toggles.
- E3 (owner, same day): upstream's session card dropped (session_info.rs deleted); Fork chat + Actions section moved into the Astra sidecar, labels brighter. f2ed4db6.
- E4: project actions in Cmd+K ("<action> · <project>", Add action…), same handlers as the sidecar, split uses focused pane. 0057f019. Both fast-forwarded to local main 0057f019 2026-10-11, gate 2651 ok, not pushed.

Proof trick that worked: fresh Dev bundle data is empty, so seed a mock chat with rpc_probe (LocalDevice, Mutate createSpace/createChat/renameChat, QueueCommand run) and relaunch with `ZERON_OPEN_CHAT=<id>`; flip UI settings in the bundle's data/ui-settings.json before launch to open panels.

**How to apply:** next integration starts from main and keeps these seams.
