---
name: zeron-upstream-integration-v02130
description: "v0.2.130 RELEASED 2026-10-30 from cc4dfd42b (pushed from integrate branch; local main lags behind a peer's dirty tree); fx provider, Android parity, tool count 33"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-30T10:44:52.492Z
---

Upstream v0.2.130 (fx as ACP provider, Tailscale direct links) merged on integrate/v0.2.130 with fix/qc-folder,
fix/settings-close, fix/tool-count, fix/new-session-tab; pushed `HEAD:main` to reina at cc4dfd42b, dry run green,
tag v0.2.130 published Latest 2026-10-30 (8 assets, no APK uploaded this time). Resolutions in
`.maestro/topic/integrate-v02130/resolutions.md`.

**Why:** the main checkout had another thread's uncommitted edits (Cargo.lock, shell.rs, quick_capture/macos.rs), so
local main could not fast-forward; releasing from the integration branch worked.

**How to apply:** local main stays at b77d7181c until that thread commits; then `git merge reina/main`. For the fork's
What's New range use `<last fork release sha>..main`, not `v0.2.129..main` (local vX tags are upstream's). Related:
[[zeron-public-repo-releases]], [[zeron-upstream-integration-v02120]].
