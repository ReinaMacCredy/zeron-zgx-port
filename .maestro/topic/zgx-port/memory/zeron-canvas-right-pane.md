---
name: zeron-canvas-right-pane
description: "Right pane opens on the New chat canvas, merged local main f4181a0b 2026-10-07 not pushed; Terminal+Browser only, canvas terminals keyed by space canvas, empty-draft browsers released; keep_per_pr test is a base flake"
metadata:
  node_type: memory
  type: project
  originSessionId: af8ceba5-8d3e-4f65-b1f3-f6c7d91d75ac
  modified: 2026-10-07T06:19:18.438Z
---

Right pane on the new-chat canvas merged to local main f4181a0b on 2026-10-07 (w180), not pushed.

- Pane keys by the draft id (`panel_key`), so it rides through the send. Terminal and Browser only; Files/Diffs/History/Device stay thread-only.
- Canvas terminals live in the right TerminalPanel under `space-canvas:<space>`, not the draft; `adopt_canvas_terminals` (called from Shell::render) re-lists them on whichever draft holds the canvas.
- `prune_canvas_browsers` (on_state_changed) releases browsers on drafts that died empty; it remembers drafts that had content, because background starts discard the draft before the chat row lands (no optimistic chat insert).
- No in-app visual proof was done (input helpers gone after a reboot); only gpui tests.
- `shell::pr_chat::tests::keep_per_pr_resumes_the_newest_session_and_switches_between_sessions` flakes under CPU contention at base too (3/25 base vs 4/25 main): its `pump` is a fixed yield budget. Compare against a seeded base worktree under the same load before blaming a change.
- A disk-full episode left `git fsck` reporting missing objects outside main/branch history; check with `git rev-list --objects main <branch> | git cat-file --batch-check`.

Related: [[zeron-fork-worktree-and-dev-bundle]], [[zeron-home-widgets]].
