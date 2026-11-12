---
name: zeron-upstream-integration-v02120
description: v0.2.120 merged to local main 72f96205 2026-10-24 and pushed to reina; 37 conflicts split harness/engine agents; iOS sessionsNav collision; UI sitting ~50 min
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-24T11:15:58.172Z
---

Upstream v0.2.119+v0.2.120 merged as 61cc3433 (docs fc069a8d, iOS fix 72f96205), ff to local main and pushed to reina main 2026-10-24. RELEASED v0.2.120 at 198cf6b0 (tag run 40085890901 green, Latest, 8 assets) 2026-10-24. The dry run's rust-tests flaked once on device_hub `the_hub_guard_refuses_foreign_hosts...` (rerun --failed fixed it). The rail update animation 56977ef1 sits on top, local only. Resolution notes: `.maestro/topic/integrate-v02120/{resolutions,harness,engine}.md`.

**Why:** next integration reuses the decisions. Engine J0: upstream test `run_recovery::a_rejected_resume_in_a_switched_chat_starts_fresh_and_says_so` stays `#[ignore]` (relies on upstream's dispatch-level provider switch, dead in the fork). Claude assistant errors stay held until result (fork). Muse approvals still read `auto_approve`, not `permission_mode` (open follow-up). Compat feed is `{edge_url}/releases/harness-compatibility.json`; 404 = empty policy.

**How to apply:**
- Splitting harness and engine conflicts across two background agents with a shared BRIEF.md worked; the lead takes proto/ui/iOS/Cargo.lock. Resolve Cargo.lock first or every agent's cargo blocks.
- iOS auto-merges compile in Rust's absence of checks: run build-for-testing before trusting them. `MainTabController` already has `private func sessionsNav()` (selects the tab); the fold/unfold hand-over uses a side-effect-free `sessionsStack` var.
- build-core.sh since upstream #982 keeps the caller's cargo first, so `PATH=/opt/homebrew/opt/rustup/bin:$PATH scripts/ios/build-core.sh iphonesimulator` works directly.
- Create a dedicated sim (iPhone-17-Pro on iOS-27-0; 27.1 runtime rejects it) and delete it after. Full sitting: ZeronTests + 101 UI tests about 50 min; known reds VoiceFlowTests x2, TransitionTourTests x2, LiveStackTests.
- Related: [[zeron-upstream-integration-v02118]], [[zeron-whats-new]], [[zeron-public-repo-releases]].
