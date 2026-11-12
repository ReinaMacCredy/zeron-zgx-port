---
name: zeron-zgx-port-decisions-1105
description: "Reina's 2026-11-05 answers on the zgx port: names OK, App API drives every build (C), switch does not gate the CLI, plugin first starting with wallpaper, zgx animation fixes after the port, release and keychain wait"
metadata:
  node_type: memory
  type: project
  originSessionId: b9c87aed-20f1-4ca1-9ddf-1a0757feccdb
  modified: 2026-11-05T09:20:11.451Z
---

Reina answered on 2026-11-05:

- Names `app_inspect`, `app_drive`, `zeron app` are fine.
- App API reach: option C, agents may read and click on every build, Beta and release included. Proofs still run on Dev only.
- The Lab switch stays and turning it off does NOT block `zeron app` in a shell.
- Terminal, Split and Sidecar are really used, so don't rank them low from thread text.
- Tasks, Mission Control and Supervisor get trimmed before porting.
- Plugin first: if a feature can be a zgx plugin, make it one; core only when the API doesn't reach. Try wallpaper first and measure smoothness.
- Base zgx UI has some animation issues. Fix them after the port is done, not during it. List: `.maestro/topic/zgx-port/AFTER-PORT.md`.
- Release 0.2.137, the keychain decision and trashing lab folders wait until the full port is done.

Mission plan for her review: https://claude.ai/artifact/74S28TvxRBwEkw4XZi3hG9 (8 phases, 0 to 7). Full gap list: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`. The plan is not approved until she answers; question 2 (Full access condition on `app_drive`) is still open.

**How to apply:** don't re-ask these. Don't release or trash `target/package-beta`, `target/zgx-lab`, `target/macos-dev66` until the port is done. Related: [[zeron-zgx-port-direction]], [[zeron-ui-driver]].
