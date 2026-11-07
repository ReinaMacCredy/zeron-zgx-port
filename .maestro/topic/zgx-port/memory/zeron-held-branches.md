---
name: zeron-held-branches
description: "feat/desktop-pet, feat/typography-scale, feat/wait-checkin are intentionally held unmerged; never merge, nudge, or remove them"
metadata:
  node_type: memory
  type: project
  originSessionId: 9d924683-3f99-4328-b3a6-afe9bd98963a
  modified: 2026-10-29T13:40:21.725Z
---

As of 2026-10-07, three old zeron-fork branches stay unmerged in their worktrees on purpose: `feat/desktop-pet` (Sep 26, Aemeath pet), `feat/typography-scale` (Sep 27), `feat/wait-checkin` (Sep 30). Reina said: "để đó đừng chạm" (leave them, don't touch).

2026-10-29: for the Live2D companion (DeepSeek-chan model) Reina said to drop `feat/desktop-pet` as a base and rebuild from scratch ("cái này bỏ ... rebuild từ đầu"). The branch itself was not deleted; deleting it still needs her explicit ask.

**Why:** owner decision; they are not abandoned work.
**How to apply:** when auditing unmerged threads/branches or cleaning disk, list them as held and skip them. Do not merge, delegate a merge, delete the worktree, or trash its target. Related: [[zeron-fork-disk-hygiene]].
