---
name: zeron-upstream-integration-v02113
description: "v0.2.113 merged to local main 068cf431 2026-10-15, not pushed; #866 PR side pane REVERTED (E5, fork PR page kept); show_visual ported into fork zeron mcp"
metadata:
  node_type: memory
  type: project
  originSessionId: 5b96fc2f-5315-416f-9a3a-84cb1618eba1
  modified: 2026-10-15T04:02:36.943Z
---

origin 6ac88599 (v0.2.113) merged as 068cf431 and fast-forwarded to local main 2026-10-15. Not pushed. Report: .maestro/topic/integrate-v02113/report.md.

Seams:
- E5 (my default, Reina can overturn): #866 "PR side panes beside board and chat" reverted on `upstream/v0.2.113-no-866` (e97984c0) before merging; it rewrites pull_request_detail/pull_request_open/pr_chat into a tabbed pull_request_pane and cannot coexist with the fork's split board + dock pill + PR chat. Technique that worked: revert the colliding upstream PR on a scratch branch of origin/main, then merge that branch (32 conflict files fell to 25, shell.rs 27 hunks to 6). Next integration must merge origin on top: the revert commit stays in history, so future upstream edits to #866 code will conflict.
- #900 show_visual: upstream puts it in crates/mcp/src/tools.rs (fork deletes that file); fork copy is crates/mcp/src/visual.rs + spliced after html_render in tool_list (the big json! literal hits the recursion limit). Pages tool group holds both; html_render::GUIDANCE routes charts/3D to show_visual, mockups to html_render.
- repos workspace_checkout: upstream worktree_paths includes the main checkout; fork needs `.skip(1)` (test workspace_checkout_accepts_a_detached_linked_worktree).
- #725: side chat tabs show agent_brand_icon for any configured side chat (fork icon_tint path kept).
- iOS zeron_core.swift: scripts/ios/build-core.sh fails here (Homebrew rustc, no ~/.cargo/bin, no iOS std); generate from host build instead: `cargo build -p zeron-mobile --lib --profile mobile` + bindgen bin, `target/mobile/uniffi-bindgen generate --library target/mobile/libzeron_mobile.a --language swift`.
- Flaky engine tests seen: explicit_install_rpc_verifies_archive_and_refreshes_descriptors, interactive_handoff_prefers_an_unprotected_slot_over_a_view.

**How to apply:** next integration starts from main, keeps E3 (no session card) and E5 (no #866 pane) unless Reina says otherwise.
