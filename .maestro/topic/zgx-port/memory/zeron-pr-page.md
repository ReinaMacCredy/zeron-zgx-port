---
name: zeron-pr-page
description: "t3code Pull Requests page clone, 12 slices merged to local main 2026-10-04 (not pushed); a null RPC reply is dropped by the client; scratch-clone lab and what was never driven live"
metadata:
  node_type: memory
  type: project
  originSessionId: bc414fca-07c2-4d59-aec9-14cfd8bdb568
  modified: 2026-10-04T08:09:04.103Z
---

Reina asked for t3code's Pull Requests page cloned "y chang" (all 12 slices, layout b full-window takeover). Bundle `.maestro/bundle/pr-page` (SPEC/VERIFY), parent work w146 (left open: slices 11-12 only partly proven live), w150-w158 for slices 4-12, decisions d71-d77. In the Dev 62 lab a chat showing "Mock 1" produced a real-looking agent turn (gh pr view output, 18s, 58 tok/s), so check which harness actually runs before relying on ZERON_MOCK_REPLY. All merged to local main on 2026-10-04, nothing pushed.

- Engine replies of `RpcReply::Value(serde_json::Value::Null)` never reach the client: `ServerFrame.ok` is `Option<Value>`, so `"ok":null` reads back as no reply and the caller waits forever. Reply `json!({})` (fixed for every PR write at 01914b80; slices 6-9 shipped with the bug because writes were only scripted-tested). Scripted engine tests do not cross the wire, so they cannot catch this; `invalidate_change_requests_reply_survives_the_wire` is the guard.
- Never fire live writes against zeronsh/zeron (Reina has READ only). Live hand-off/checkout proofs use the scratch clone /tmp/prpage-lab/maestro-clone with ZERON_WORKTREES_DIR=/tmp/prpage-lab/worktrees and lab data /tmp/prpage-lab/data.
- GitHub GraphQL search caps `first` at 100; Load more needs the endCursor loop in `search()`.
- The zeron computer tool refuses background right-clicks (context_menu_unobservable); prove context menus with a gpui test using debug_selector + simulate_event. cmd-w is a key binding (CloseWindow) that fires before on_key_down, so page shortcuts on bound keys go into the shell's close cascade (`close_active_surface`).
- Not driven live: host writes, local checkout/fix findings/resolve conflicts hand-offs, Host/Device filters and peer fan-out (one host, one device), PR link click into the page (input paused by user activity). d76: no GitLab/Bitbucket/Azure port. d77: PR links open the page, not a thread-side panel.

**Why:** the next session touching the PR page or any engine RPC needs the null-reply trap and the lab boundaries.

**How to apply:** new unit RPCs reply `{}`; prove PR writes only in the scratch clone; related [[zeron-fork-worktree-and-dev-bundle]], [[zeron-thread-tools-lab-and-sweep-gotchas]].
