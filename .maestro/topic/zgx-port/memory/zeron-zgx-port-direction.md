---
name: zeron-zgx-port-direction
description: "2026-11-05 Reina confirmed the end state: zgx replaces gpui. App API (app_inspect, app_drive, zeron app) is ported first; feature order comes from what she really uses"
metadata:
  node_type: memory
  type: project
  originSessionId: b9c87aed-20f1-4ca1-9ddf-1a0757feccdb
  modified: 2026-11-05T09:10:37.476Z
---

On 2026-11-05 Reina answered "CÓ" to whether the end state is replacing gpui with zgx, allowed cleanup "để chuẩn bị đường", and asked that the Zeron driver become a private API for testing and orchestrating the app, renamed and ported first. Proposal and sizing: `.maestro/topic/zgx-port/PROPOSAL.md`. Real use, from reading her 2340 messages: `.maestro/topic/zgx-port/thread-usage-report.md`.

What the threads showed: html_render and mockups, compaction and per-chat context, thread links, pills and profiles are daily and missing on zgx, so they go before Tasks. Tasks, Mission Control and Supervisor cost the most to build and she uses them least, and she called them "khá rối và phức tạp": don't port them as they are, ask first. Device and Voice barely appear, last. Silent mouse use (sidecar, terminal, split) is undercounted in text.

Upstream direction is inferred, not stated: d898f936e says "zgx as a beta channel of Zeron.app", calls gpui "the current app", betas ship several times a day.

**Why:** the fork's gpui layer (+236K lines past v0.2.136) is what makes each integration expensive; it dies at cutover.

**How to apply:** don't split `shell.rs`, `transcript.rs` or `composer.rs` meanwhile. Before porting a feature, check open upstream zgx PRs: dictation (#1223), plan usage (#1164), subagent blocks (#1171), asks in the composer (#1182). Keep fork code in its own files, since `apps/zgx` churns fast upstream. Prove on zgx with `zeron app launch --zgx --mock`. Related: [[zeron-zgx-beta-lab]], [[zeron-ui-driver]], [[zeron-upstream-integration-v02136]], [[zeron-ui-cleanup-audit]], [[zeron-held-branches]].
