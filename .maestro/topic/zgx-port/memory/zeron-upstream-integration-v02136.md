---
name: zeron-upstream-integration-v02136
description: "upstream v0.2.136 + zgx + agent token ff local main 8f270d149 2026-11-05, What's New 3bdbd52c5 + visual fixes a78222b52, not pushed; Cargo stays 0.2.132, so the 0.2.137 entry is hidden until a bump; on-screen proofs done"
metadata:
  node_type: memory
  type: project
  originSessionId: b9c87aed-20f1-4ca1-9ddf-1a0757feccdb
  modified: 2026-11-05T05:21:06.125Z
---

Fast-forwarded local main to 8f270d149 on 2026-11-05 (111 commits, 2225 files, 1832 of them apps/zgx), then What's New, visuals and Docs at 3bdbd52c5. Nothing pushed, tagged or bumped.

Upstream's gpui-visible changes in 0.2.133-0.2.136 are few: Cursor usage (#1098) and PR watches without git in every project (#1128). Almost everything else in those notes is zgx. The output tail and exit code (#1168) reach the doc, but the gpui transcript does not render them.

**Reversal to remember:** 716b997a9 removed the fork's `fold_pending` (the 127 GB fix, [[zeron-registry-local-fold-disk-writes]]). Upstream's `local_only` covers a Local-scope profile; `set_local_only(false)` on room attach. Disk writes were not re-measured after the swap.

**On-screen proofs closed 2026-11-05 (a78222b52):** gpui shows Beta's message and side chat, Lab row and Open work on the Dev engine only, all 9 visuals seen moving, Docs labels checked. Not exercised live: real live-preview card, worktree footer, task dependency row, Pinned/Recent rail. No new Docs images captured. `target/macos-dev66`, `target/zgx-lab` and `target/package-beta` are kept because Reina is using that Beta; `package-beta` is the only copy, so Trash them only when they say so. Beta "launching by itself" was Reina clicking Open.

**Why:** Reina approved all 8 steps ("Duyệt làm toàn bộ") and said to note and fix errors found along the way. Log: `.maestro/topic/integrate-v02136/ISSUES.md`, `REPORT.md`.

**How to apply:** Later with approval: release including a Linux orphan-cfg check, keychain for the full token, deleting `cloud/*` on remote `reina`. Failing locally by machine, not by code: `device_hub` 2, `registry::antigravity`. See [[zeron-agent-token]] and [[zeron-zgx-beta-lab]].
