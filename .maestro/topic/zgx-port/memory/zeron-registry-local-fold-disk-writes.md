---
name: zeron-registry-local-fold-disk-writes
description: "Zeron wrote ~6-8 MB/s because the local-only registry never drained its pending queue; fixed by fold_pending at 468cfa17 (local main, not pushed); how to measure per-process writes on macOS"
metadata:
  node_type: memory
  type: project
  originSessionId: 528f3735-2af2-41c6-ac58-1e1b9dae555a
  modified: 2026-11-05T05:21:22.370Z
---

2026-11-05: `fold_pending` was removed by 716b997a9 for upstream's `local_only` (see [[zeron-upstream-integration-v02136]]); writes not re-measured since. If writes climb again, start here.

2026-09-25: Activity Monitor showed Zeron at 127 GB written. Cause: profile `local` has no edge, so
`RegistryDoc.pending` never got acks (44.7k batches since 2026-09-17, ~40k of them session-status
upserts) and `persist_snapshot` re-serialized the whole 20 MB JSON into `docs.sqlite3` about once a
second. Fix `468cfa17` (fast-forward on local main, not pushed): `RegistryDoc::fold_pending` runs
inside `persist_snapshot` when `config.edge.is_none()`. Snapshot 20.6 MB -> ~405 KB, `read_all`
173 ms -> 1 ms. A/B on a copy of the live store, 60 renames: old 1244 MB logical, new 2.1 MB.
Backup of the pre-fold store: `~/.zeron/backups/pre-registry-fold-20260925/docs.sqlite3`.

**Why:** the running /Applications app keeps the old code until Reina rebuilds; the first boot of
the new code rewrites the snapshot one-way.

**How to apply:**
- Per-process writes: `proc_pid_rusage` flavor 4 (`ri_logical_writes`) via python ctypes.
  `ri_diskio_byteswritten` can read 0 for a lab process with plenty of WAL writes, so don't trust it alone.
- Check what an engine rewrites: poll `select doc_id, saved_at, length(bytes) from snapshots`.
- Secondary writer left unfixed: chat Loro docs save a full `export_snapshot` (up to ~860 KB) on a 1 s
  debounce while a long chat streams.
- `engine terminals::...long_command_survives_delayed_shell_startup` fails at base on this Mac.
- dcg blocks `mv /tmp/x ~/.Trash/` (home path); leave /tmp scratch in place.
- After a resume the session id changes; `maestro work done` needs `MAESTRO_SESSION_ID=<old id>` to
  take the old lease.
