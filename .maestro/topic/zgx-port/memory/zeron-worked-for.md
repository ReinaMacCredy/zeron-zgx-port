---
name: zeron-worked-for
description: "Normal transcript mode folds every settled turn's work under a \"Worked for 1m 14s ───\" divider (option C), merged to local main fbb7d916 2026-09-29, not pushed; proof gotchas for fold animations"
metadata:
  node_type: memory
  type: project
  originSessionId: e6edaff8-cb28-482c-bd45-7486e0a2a982
  modified: 2026-09-29T11:00:57.558Z
---

Reina asked (2026-09-29) to see how long the agent worked once a turn ends. Picked option C from `docs/research/worked-for/demo.html`: settled turns reuse the compact-mode `#work` fold in normal mode too. Commits 1e4cb52f + 09668c0e on feat/worked-for, merged at fbb7d916, not pushed.

- Data was already there: engine stamps `durationMs = now - createdAt` on the assistant entry at finish (`crates/doc/src/schema.rs` `finish`). It excludes send/queue time; the live trailer counts from `session.started_at`, so the two can differ.
- Production callers pass `compact || !streaming` to `rows_for_entry`; the function itself is unchanged, so plain-split tests stay valid.
- Settle animation: sync marks `{entry}#work` in `settling_work` while streaming; on settle it mounts the fold open, then `render_tool_group` calls `toggle_fold` once the body probes report heights. Fold bodies outside compact mode skip the arrival-reveal loop, else merged groups reopen mid-close.
- Known leftovers: text -> tools -> text -> tools turns reorder at settle (trailing tools jump above the reply, compact semantics); the crossfade clips the summary to the label width.

**Proof gotchas:**
- `ZERON_MOTION_SCALE` does not scale `FOLD_TWEEN_WINDOW` (400ms). Above ~2.8 the body is swept mid-tween; use 2.5.
- `/tmp/zeron-tools/burst <winid> <n> <dir>` captures ~25 fps via `dlsym("CGWindowListCreateImage")` (the Swift symbol is obsoleted). The first call can stall 30s; warm it with one frame into a throwaway dir.
- dcg blocks `find -delete`; use a fresh dir per burst.
- Dev 33's `transcriptCompactMode` flipped to true on its own between two runs (cause unknown); check the bundle's `ui-settings.json` before trusting a normal-mode proof.

**How to apply:** when touching transcript folds, see [[zeron-fork-worktree-and-dev-bundle]] for the bundle recipe and [[zeron-effort-slider-card]] for the motion-scale handover rule.
