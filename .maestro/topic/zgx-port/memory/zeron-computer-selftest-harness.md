---
name: zeron-computer-selftest-harness
description: "How to live-test Computer (cua) fixes without quitting /Applications/Zeron.app, which hosts this Claude session; the 2026-09-23 fix loop and its gotchas"
metadata:
  node_type: memory
  type: project
  originSessionId: 270db930-99b2-4043-9a6e-673d67e6bd22
  modified: 2026-10-17T08:22:18.995Z
---

This Claude session can run as a child of /Applications/Zeron.app (check `ps` ancestry). Quitting Zeron kills the turn, so host/engine/driver fixes are proven on a second instance instead:

- Copy the release bundle into `<worktree>/target/selftest/Zeron.app`, install the worktree's debug `zeron` (optionally rebuild `Contents/Resources/cua-driver/cua-driver` via scripts/build-cua-driver.sh and re-sign it as `sh.zeron.cua-driver`), then re-sign the app as `sh.zeron.app` with the Apple Development identity. The same identifier and certificate inherit the existing TCC grants; `sh.zeron.app.dev` does not.
- Launch the binary directly with `ZERON_DATA_DIR=<selftest>/data ZERON_IPC_PORT=49901`, and copy ~/.zeron/computer-settings.json into the data dir so Computer is on.
- Drive it with `cargo build -p zeron-rpc --example rpc_probe`:
  - `Mutate {op:createSpace}` and `{op:createChat, config:{harness:"claude-code", sandbox:"danger-full-access", permissionMode:"full"}}`
  - `QueueMessage {chatId,text}` to start the prompt
  - `WatchDocMessages --stream 1` to read the transcript
  - the self-test's own agent then drives the self-test's own window
- 2026-10-17 confirmed for scripts/run-macos-dev.sh bundles too: as built (sh.zeron.app.devN, driver sh.zeron.cua-driver.dev) every computer call fails with input_monitor_unavailable (the app's own Escape event tap lacks Input Monitoring) and listWindows is []. Set Info.plist CFBundleIdentifier to sh.zeron.app, re-sign the app `--identifier sh.zeron.app` and the driver `--identifier sh.zeron.cua-driver`, then re-inode both binaries (cp+mv). The in-bundle claude-code agent writes no data/journals; read its tool results from its Claude CLI transcript under ~/.claude/projects/<cwd-encoded>/.
- UI-only fixes can also be probed from the prod host's computer_* tools against the self-test window. Driver and engine fixes need the self-test's own agent, because prod tools run the prod driver.
- Poll gotcha: grep for a key unique to the agent's reply, because the prompt text itself contains the keys it asks for.

- Driver unit tests do not catch main-queue traps: the test binary has no TSM session, but the live driver traps on TIS/TSM off the main queue (2026-09-24 every press_key crashed). Always run one live press_key/hotkey on the self-test after touching driver input code; crash reports land in ~/Library/Logs/DiagnosticReports/cua-driver-*.ips.
- Reviewer loop: `codex exec -m gpt-6-luna -s read-only -C <worktree> -o <bundle>/audit-*.md "<prompt>"` works (owner prefers Luna, Sol if Luna is weak).

Fixes landed in this loop (local main 9e06731a, not pushed): the Escape listener was never woken, the post-action screenshot picked up the macOS sharing pill, gpui text fields had no AXValue/SetValue, the cached sidebar dropped its a11y nodes, Settings nav had no labels, off-screen AX Click missed, and type_text now appends through AXValue. Details in the bundle NOTES "Live test loop" section. See also [[zeron-computer-use-design]].
