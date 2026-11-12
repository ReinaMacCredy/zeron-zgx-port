---
name: zeron-zgx-fork
description: "Reina decided 2026-11-05: zgx is forked to ReinaMacCredy/zgx and developed in parallel, like the zui fork for gpui; no asks sent to zeronsh/zgx"
metadata:
  node_type: memory
  type: project
  originSessionId: e1e8f0cb-9248-4500-9fd3-98322f7a1570
  modified: 2026-11-05T14:27:17.277Z
---

Reina, 2026-11-05: "không gửi ta fork và phát triển song song như gpui cũ ta đã fork". Library fixes for zgx go in our fork instead of a request to upstream.

- Fork: github.com/ReinaMacCredy/zgx, public. Local clone `~/Code/zgx`, remote `upstream` = zeronsh/zgx. Work branch `zeron-fork`, based on the rev the app pins.
- First commit: the ghost pixel fix in `Scene::resolve_moves`, plus test `scene_jump_damage`.
- Upstream's pin `21f8fa29` is on side branch `zeron/local-test-pin-2`, not on zgx main, so a pin bump may mean a different base branch.

**Why:** she wants the same freedom she has with zui, and pending edits should not wait on someone else's repo.

**How to apply:** when a port row needs a zgx change, make it on `zeron-fork` with its test, push, and bump the rev. Every upstream rev bump in an integration must rebase `zeron-fork` onto the new rev, or the fork silently keeps old zgx. Sending anything to zeronsh/zgx still needs her word. Related: [[zeron-zgx-port-direction]], [[zeron-spinner-paint-only]].
