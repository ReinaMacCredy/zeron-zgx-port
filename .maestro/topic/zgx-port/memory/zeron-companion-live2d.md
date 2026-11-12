---
name: zeron-companion-live2d
description: "Live2D companion REBUILT for DeepSeek-chan 2026-10-31 on feat/companion worktree, UNCOMMITTED; release Dev 77 left for Reina; Ellen-era code dropped"
metadata:
  node_type: memory
  type: project
  originSessionId: 4c517f5a-ac6f-4a74-8625-9fd067648fe5
  modified: 2026-10-31T18:00:00.000Z
---

Companion (cargo feature `companion`) was rebuilt from scratch on 2026-10-31 for the official free DeepSeek-chan model, after Reina dropped the Ellen-era build ("bỏ toàn bộ và làm mới"; old code backed up in topic ellen-v1/, main checkout restored). Final e2e ran while she slept ("Bạn làm e2e nhá tôi đi ngủ"). NOTHING is committed: everything sits in worktree `.maestro/worktree/companion` on branch feat/companion (from main 1e4c7c165). Commit and merge are Reina's call.

- Bundle `.maestro/bundle/companion` (SPEC U1-U5, VERIFY rows 1-6, `maestro bundle check companion --final` OK). Topic `.maestro/topic/deepseek-chan-live2d/`: BRIEF-deepseek.md, DECISIONS.md, d1-d5 handbacks, perf-handback.md, final2-review.md (B1-B12), final2-fixes.md, final2/ (sheets, proof/run stats, tools/launch77.sh).
- Renderer: official CubismWebFramework 5-r.4 + Core 5.1.0. The framework bundle `crates/ui/assets/companion/cubism-framework.js` is gitignored (license: keep out of the public repo), rebuilt by `scripts/companion-framework.sh` (clones tag 5-r.4); crates/ui/build.rs panics with that hint when the file is missing and the feature is on.
- Release Dev 77 (`target/macos-dev77`, port 49877, data seeded with model + Core + mock chats, whatsNewSeenVersion current): topic `final3/tools/launch.sh 77 release`. Proof knobs (ZERON_COMPANION_PROOF/_STATE/_IMPORT) are debug-only since round 6, so proofs run on debug Dev 78 (`launch.sh 78 debug proof`, driver `final3/tools/do.sh`), where `zeron ui` can also click/key. In debug, rust-embed serves assets/companion from disk: edit JS, then proof `js location.reload()`.
- Clicks are synthesized in proofs with PointerEvent dispatch on #cv (`__tap(y)`), since CGEvent input never reaches Dev bundles. The Shell window capture (proof `shot name <shellWindowNumber>`) includes the in-app webview; gpui `zeron ui snapshot` does not.
- Pacing: floating p99 25 ms, Sidecar 26-27 ms, renderer work p99 6 ms; 20 ms target missed from frame scheduling. The old in-app 43-46 ms came from the What's New sidebar card looping forever in Dev data dirs with whatsNewSeenVersion 0.0.0 (topic perf/whats-new-card-loops.patch, applied uncommitted in round 6; meant as its own commit).
- Feature-off reach: shared Carbon hotkey dispatcher in appshots/macos.rs (ungated), composer queue_message_params/interrupt_params/resume visibility, ask_pill transcript_tail split, debug-only ZERON_DICTATION_WAV in crates/voice. Feature-off ui lib 2971/0/1 = base.

**Why:** next session must not mistake the uncommitted worktree for stray work, and must not re-measure in-app fps with the What's New card looping.
**How to apply:** resume from bundle NOTES.md; do not commit, merge or revert without Reina; never touch feat/desktop-pet ([[zeron-held-branches]]); seed Dev data with whatsNewSeenVersion current before any frame measurement ([[zeron-whats-new]]).

2026-11-05 update: Reina said to commit and clean builds. Work is commit 06053c947 on feat/companion (local, unmerged, worktree kept). Target cleaned; Dev 71-78 bundles went to ~/.Trash/zeron-cleanup-20261105/companion-dev, so the seeded Dev 77 data needs re-seeding once Trash is emptied. This supersedes "do not commit" and the release Dev 77 note above.
