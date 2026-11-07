---
name: zeron-keep-awake
description: "Engine holds `caffeinate -i -w <engine pid>` while a local session is Working; committed local main 3c408fef9 2026-10-31, not pushed; remote wake from phone was dropped"
metadata:
  node_type: memory
  type: project
  originSessionId: b0883234-a93c-4ea0-88c4-0c01ffe00740
  modified: 2026-10-31T15:52:48.196Z
---

2026-10-31: Reina asked for two things: wake the Mac from the phone, and stop it sleeping while agents work. Wake was dropped after discussion (a sleeping Mac cannot be reached over the relay or Tailscale; only LAN WoL or an always-on relay box would work). Keep-awake was built and committed at 3c408fef9 on local main, not pushed.

- `crates/engine/src/keep_awake.rs`, spawned beside `desktop_notify` in `EngineRuntime.desktop_tasks` (desktop engines only).
- Working = `effective_indicator == Working` (same gate as the sidebar dot, so terminal panes running a program count too). Run heartbeat is 15 s and the stale gate is 45 s, so long tool calls keep the hold.
- Releases 60 s after idle (plus up to a 30 s tick). The pref `keepAwakeWhileWorking` (Settings > General > Power, on by default) releases it at once.
- Lid close still sleeps the Mac (`-i` only). Open follow-up if she wants it: `PreventSystemSleep`, which works only on AC power.

**Why:** Reina had been leaving macOS sleep set to never just so long agent runs could finish.
**How to apply:** proof recipe: `zeron ui launch --mock` with inherited ZERON_* removed, `ZERON_EDGE_URL=http://127.0.0.1:9` and `ZERON_MOCK_DELAY_MS=4000`; set `onboardingCompleted` in the bundle's ui-settings.json and relaunch; then `pgrep -fl caffeinate`. A quit Dev bundle leaves its engine running, so kill it before relaunching the same N. Related: [[zeron-dev-bundle-signin-leak]].
