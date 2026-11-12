---
name: zeron-release-hang-symbolize
description: "How to symbolize a `sample` of the stripped /Applications Zeron when it hangs; the 2026-10-22 router watch-guard deadlock found this way (fix 61ba9eea)"
metadata:
  node_type: memory
  type: reference
  originSessionId: dc8866d4-8eae-4340-bd34-336b3877a8ec
  modified: 2026-11-02T15:30:48.142Z
---

Installed Zeron is release with `strip = "symbols"` + thin LTO, so `sample <pid>` shows only `zeron + 0x...` offsets. A rebuild of the same commit with `CARGO_PROFILE_RELEASE_STRIP=none` (built from the same source path, `.maestro/worktree/app-build`, into a scratch CARGO_TARGET_DIR) is NOT byte-identical (`__text` differed by 0x2200), so atos on raw offsets lies.

What works: `dyld_info -function_starts` on both binaries (the stripped one keeps LC_FUNCTION_STARTS), then map each sample address to function index k in the stripped table and find the index j in the symbol build whose neighbour sizes (k-3..k+3) match; demangle with `rustfilt` (installed in ~/.cargo/bin; strip one leading `_`). Script kept at the session scratchpad as symmap.py; rewrite it if gone (about 40 lines). Chains came out self-consistent (harness poll -> core poll -> task closure -> named fn -> lock).

Crashes (SIGABRT `.ips` in ~/Library/Logs/DiagnosticReports): the panic text is in `~/.zeron/logs/zeron-headed.log.old` ("application panic"), since a relaunch rotates the log. The installed commit is the detached HEAD of `.maestro/worktree/app-build`. `dyld_info -function_starts` on the stripped binary already names some functions (exact names only, `+N` names are nearest-symbol junk). A strip=none rebuild misses the cloned cache and recompiles everything (~10 min, 11G). 2026-11-02 crash: gpui List renders rows (`cx.processor(render_row)`) INSIDE its ListState borrow_mut, so anything on a row-render path that reads or syncs the list panics "RefCell already mutably borrowed" (render_tool_group -> toggle_fold -> sync_rows); defer such work out of render.

Hang signature: Mutate/CreateChat "Mutate timed out", tool approvals never answered, edge sockets CLOSED with no reconnect logs, `timed out waiting on app_will_quit`; all tokio-rt-worker threads in __psynch_mutexwait or parking_lot RwLock wait inside task polls.

2026-10-22 cause: `spawn_supervisor_router` held watch::Ref guards across `observe()`, which locks SessionsEngine `statuses`; every statuses publish (`set_compact_plan` etc.) holds `statuses` and `send_replace` waits for readers. Invariant to keep: never hold a sessions/chats watch borrow while calling into SessionsEngine; clone first.
