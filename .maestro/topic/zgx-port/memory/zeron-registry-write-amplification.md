---
name: zeron-registry-write-amplification
description: "Zeron's huge disk writes came from the local-only registry pending queue (never acked) re-serialized to SQLite each second; fixed by fold_pending at 468cfa17 on local main (not pushed); how to measure per-process writes on macOS"
metadata:
  node_type: memory
  type: project
  originSessionId: b43b9474-2972-4ed9-91cc-76887a694d61
  modified: 2026-10-23T08:57:58.251Z
---

2026-09-25 audit (Reina feared SSD wear, Activity Monitor showed 127 GB written by Zeron):

- Cause: profile `local` has no edge, so `RegistryDoc.pending` never got acks. 44.7k batches (mostly session status upserts) accumulated since 2026-09-17, and `persist_snapshot` rewrote the whole 20 MB JSON into `docs.sqlite3` about once a second (WAL writes it twice). The old app wrote 219 GB in 18 h.
- Fix: `RegistryDoc::fold_pending` is called in `persist_snapshot` when `config.edge.is_none()` (commit 468cfa17, fast-forwarded onto local main 2026-09-25, not pushed). On real data: 20.4 MB -> 405 KB with identical reads. `read_all` went from 173 ms to 1 ms, and it runs on every publish.
- Backup made before the first folding boot: `~/.zeron/backups/pre-registry-fold-20260926-0602/docs.sqlite3`.
- Next biggest writer after the fix: each chat Loro doc exports a full snapshot every debounce (`doc_host.rs` save_snapshot, ~860 KB for a long chat) while it streams. Not addressed.
- Measuring: `proc_pid_rusage` flavor 4 via python ctypes (`/tmp/zeron_rusage.py` that day) gives `diskio_byteswritten` and `logical_writes`. A short-lived lab engine can report diskio 0 while its WAL grows, so compare with `logical_writes`. `smartctl -a disk0` works (Homebrew): 3% used, 62.8 TB written on 2026-09-25.
- Reina interrupted an A/B script that moved old lab dirs to `~/.Trash`. Do not repeat that pattern without asking.

2026-10-23 re-audit (150 GB in 20 h, ~2 MB/s): fold fix holds (pending = 1). New split, both upstream code: (1) `touch_session` 10 s heartbeat per live session -> `mutate` -> full 1.47 MB registry save (21/23 saves changed only sessions.updatedAt); (2) `ChatPersistence` full `export_snapshot` every 1 s per streaming chat (6.3 MB doc = 6.3 MB/s). Profile is signed in (registry room joins the org), so heartbeats must still reach the edge; only disk saves are waste. Report + scripts: `.maestro/topic/disk-writes-audit/` (rusage.py, poll.py, regdiff.py). Fixed at ea1dc50d local main (not pushed): lazy 30 s registry save for touches and room frames, chat interval bytes/128KiB s (1-30 s) when outbox-backed, and own-write acks (`advance_cursor`) no longer force an urgent full chat export - that ack path was the hidden third writer. Diverges from upstream in 5 engine files; carry it through integrations.

**Why:** the local-only mode silently depends on server acks to drain `pending`, and any new local-only store can hit the same trap.
**How to apply:** when Zeron disk or CPU usage climbs, first check `length(bytes)` of the `snapshots` rows and how often `saved_at` changes. See [[zeron-fork-worktree-and-dev-bundle]].
