---
name: zeron-engine-outlives-app-update
description: The /Applications Zeron Engine daemon keeps running old code after an app update; check its start time before debugging host-side behavior that looks pre-fix
metadata:
  node_type: memory
  type: project
  originSessionId: 6afd595b-485d-4384-b31c-e1e2f944a414
  modified: 2026-11-01T13:48:28.019Z
---

2026-10-30: iOS showed "Couldn't load this page." for an html_render page. The 0.2.130 app was installed at 17:41, but the engine daemon (pid from `~/.zeron/engine.lock`) had been running since Oct 29 01:29 with pre-999128ab5 code: it served 45 KB ReadAttachmentChunk replies (not 384 KiB) and had no inlined-image downsizing, so the page was 2.1 MB = ~47 relay round trips. One device-room write stall (`socket write failed or stopped progressing`, the only one in the log) killed the read. The client then failed the whole page with no resume. Fixed in a053019ef (crates/client relay read_chunks retries HostUnavailable at the same offset, backoff 1/2/4 s).

2026-11-01: same skew broke the UI the other way. A 0.2.132 UI on a fork-0.2.131 engine (started Oct 31) failed to parse the whole WatchSessions list whenever any chat had a shell (`BackgroundTask` went from fork `label` to upstream `command`), so the shells pill vanished and Working rows read Done. Fixed f74a0576f (`alias = "label"`). Any proto field rename in a release must parse the previous engine's shape. Prove it by parsing a live `rpc_probe ... WatchSessions` dump with the new proto.

**Why:** the app UI restarts on update, the engine daemon does not, so host behavior can lag the installed version by days.

**How to apply:** when Mac-side behavior looks older than the code, first compare `ps -o lstart -p $(cat ~/.zeron/engine.lock)` with the app binary's mtime. A read-only probe works: `target/debug/examples/rpc_probe ws://127.0.0.1:27654 ReadAttachmentChunk '{"path":...,"offset":0}'` shows the chunk size the running engine actually serves. Related: [[zeron-html-render]], [[zeron-ios-dev-edge-and-xcode-mcp]].
