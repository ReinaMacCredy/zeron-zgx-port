---
name: zeron-public-repo-releases
description: "Fork published as standalone public ReinaMacCredy/zeron (not a GitHub fork, by choice); remote `reina`; updater reads its GitHub Releases"
metadata:
  node_type: memory
  type: project
  originSessionId: f1ee250d-069c-4bab-9100-9bfca1675ff1
  modified: 2026-10-20T22:03:52.643Z
---

2026-10-17: local main pushed to new public repo ReinaMacCredy/zeron (remote `reina`, main tracks reina/main). `origin` stays zeronsh/zeron for upstream merges, done locally as before. Reina chose a standalone repo so GitHub shows no "forked from"; README credits upstream and LICENSE keeps Wing's line plus a ReinaMacCredy line.

Updater: `zeron_update::RELEASES_FEED` = github.com/ReinaMacCredy/zeron/releases/latest/download, passed by engine, UI and `zeron update` instead of edge_url (merge 91f1f3c5). On upstream merges, keep those three call sites and RELEASES_PAGE pointing at the fork, or fork installs update to upstream builds.

**Why:** fork builds must never self-update onto upstream releases.
**How to apply:** push only `main` (never `--tags`: 180 upstream tags are local). Disabled on the repo: deploy, TestFlight, Cursor SDK updates. Versions must stay pure X.Y.Z (parse_version and package-windows.ps1 reject `-reina.N`). Reina chose: same version as upstream. First release v0.2.113 published 2026-10-17 on 2a3505ab; tag pushed as `git push reina <sha>:refs/tags/vX` because the local vX tag is upstream's. Dry-run release.yml via workflow_dispatch first; rust-tests gates publish. Builds are unsigned (README explains Gatekeeper/SmartScreen).

CI on a main push (verified 2026-10-21): macOS tests, UI tests (Linux) and Windows tests also run on push to main via path filters, not only on PRs. Only the release dry-run catches Linux/Windows compile breaks of mac-only deps (v0.2.114 needed `libc` under the linux target in crates/ui/Cargo.toml; tag went on ad7f9dd9, not the planned sha). Linux UI tests and Windows engine/ui tests carry pre-existing runtime failures (device_panel stream_view, appshots, transcript html card, files_panel, Windows working_tree/rpc git tests); releases shipped with them red.
