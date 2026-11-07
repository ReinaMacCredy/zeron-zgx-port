---
name: zeron-upstream-integration-v0294
description: "v0.2.94+ upstream merge (2026-09-28) on integrate/v0.2.94 656a93f7, gate refused (dirty pbxproj); iOS is now UIKit on a Rust core (crates/client + crates/mobile) and the fork's Computer surfaces were re-ported there; base-failure additions"
metadata:
  node_type: memory
  type: project
  originSessionId: 5e85fdfb-3b27-4ddb-9748-f549b2c401c5
  modified: 2026-09-27T20:08:58.399Z
---

origin/main 35a9139a merged into integrate/v0.2.94 (worktree .maestro/worktree/integrate-v0294): merge f7c0c19c, dc8ce095 (Ctrl+Tab from Settings closes Settings then opens the fork MRU switcher; upstream's cycle_navigation cycles right-pane tabs when focus is there, else switcher_step), a2362fd9, 8a9207d8 (dead-command sweep re-reads status before rejecting: a stale drain snapshot overwrote Applied with "interrupted before completion"), 656a93f7 (iOS Computer port). Supersedes integrate/v0.2.92 (a05775ab is an ancestor). NOT on main: gate step 1 refused because main checkout has a dirty apps/ios/Zeron.xcodeproj/project.pbxproj (old-app edit, differs from branch) and crates/harness/src/acp/subagent.rs (identical to branch). Not pushed.

Upstream #570 replaced the SwiftUI iOS app: logic lives in crates/client (session/workspace) and crates/mobile (uniffi FFI + Rust-painted transcript layout), Swift is UIKit. Reina chose to re-port Computer surfaces in the branch: crates/client/src/computer.rs, crates/mobile/src/layout/cards.rs, Session/ComputerStillPreview.swift. Known gap: the denied card never shows for live turns because tool outputs never enter the doc. d50 on iOS: child chats listed flat (upstream's hide-children filters removed in workspace/view.rs). crates/client needs the fork's struct fields and created_by_chat_id each merge (fillfields.py).

iOS build on this Mac: Homebrew rust shadows rustup, so scripts/ios/build-core.sh fails from Xcode; build the core with ~/.rustup/toolchains/stable-aarch64-apple-darwin/bin first on PATH, then xcodebuild with ZERON_SKIP_CORE=1 ARCHS=arm64 CODE_SIGNING_ALLOWED=NO for 'generic/platform=iOS Simulator'.

Base-failure additions: harness opencode stalled_prompt_post_has_a_bounded_timeout fails ~4/5 at base (paused-clock race). message_queue failures seen only under full-suite load.

**Why:** the next merge starts from this branch and the same seams (steer_at, side chats, navigation, iOS core).
**How to apply:** land or rebase integrate/v0.2.94 before the next upstream merge; see [[zeron-upstream-integration-v0292]] for older trades and base failures.
