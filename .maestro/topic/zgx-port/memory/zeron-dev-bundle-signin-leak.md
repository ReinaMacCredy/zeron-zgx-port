---
name: zeron-dev-bundle-signin-leak
description: "A fresh Zeron Dev bundle's onboarding \"Continue\" opens browser login and the browser's live session signs it into Reina's real account; briefs must forbid it"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-31T10:56:31.407Z
---

2026-10-29: a builder clicked through a fresh Dev 86 bundle's onboarding by coordinates; one Continue opened the
browser login and Reina's existing browser session completed it, signing the Dev bundle into her real Zeron
account (signed out ~39 s later with `zeron logout` on the bundle's data dir; local sample projects/tasks may have synced).

**Why:** Dev bundles share the browser's auth session, so "mock harness" alone does not keep them off her account.

**How to apply:** every Dev-bundle brief says: point the edge at an unreachable URL (the v0.2.122 integration
agent did this), skip onboarding with `ZERON_ONBOARDING`/`onboarding_seen` in the bundle's own settings, never
click Sign in/Continue that opens a browser, confirm the dead edge in the engine log first.

2026-10-30: a builder hand-launched Dev 75 with `open --env ZERON_HARNESS=mock`; `open --env` replaces the bundle's
whole LSEnvironment, so ZERON_DATA_DIR/IPC_PORT dropped and Dev 75 opened Reina's real ~/.zeron data for ~1 min.
Briefs must say: launch via `scripts/run-macos-dev.sh`, or pass DATA_DIR, IPC_PORT, EDGE_URL and HARNESS together.
2026-10-31: a shell running inside a Zeron chat inherits ZERON_DATA_DIR=~/.zeron, ZERON_IPC_PORT=27654,
ZERON_EDGE_URL and friends from the engine; `open "Zeron Dev N.app"` from that shell passed them through over
the bundle's LSEnvironment, and Dev 71 attached to Reina's real engine for ~1 min. Launch with every inherited
var removed: `env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE
-u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID open ...`, then confirm with `ps -E -p <pid>` before driving it.
Related:
[[zeron-fork-worktree-and-dev-bundle]].
