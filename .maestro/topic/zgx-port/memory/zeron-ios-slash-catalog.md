---
name: zeron-ios-slash-catalog
description: "iOS / and $ catalog in-flight dedupe + focus prefetch, typed /usage opens Usage page; merged local main 7b96ff520 2026-10-31 not pushed, around a peer's dirty iOS files"
metadata:
  node_type: memory
  type: project
  originSessionId: 2943b224-83e3-44b9-8d78-5d9b0c014d2b
  modified: 2026-10-31T16:43:56.717Z
---

Merged to local main as `7b96ff520` (branch commit `f918c02fe`) on 2026-10-31, not pushed; worktree and branch removed. Reina said "merge đi" after the gate refused on a peer's uncommitted edits in `CoreSessionSource.swift` and `SessionViewController.swift` (last saved 2026-10-30 22:52, disjoint hunks). Done without stash: `git merge-tree --write-tree`, `commit-tree` + `update-ref`, `git reset -q`, then write branch files from HEAD and the two dirty files as `git merge-file` of peer copy / old main / new main; the peer diff was checked identical afterwards.

Root causes: the iOS catalog cache kept only finished fetches, so every `/` or `$` keystroke started a new phone->edge->Mac host_rpc (30 s relay timeout); the Mac probe itself is about 0.5 s. A typed `/usage` ran `claude -p /usage` as a card while desktop opens the Usage page. Fix adds `InvocationCatalogs` (shared, failure not cached), prefetch on composer focus, and FFI `opens_usage_page`.

**Why:** the merge-around-dirty-files recipe works when hunks are disjoint and the owner asks to merge anyway.
**How to apply:** reuse the recipe only with explicit approval and after `git merge-file` reports 0 conflicts; back up the peer files first. Build notes in [[zeron-ios-dev-edge-and-xcode-mcp]].
