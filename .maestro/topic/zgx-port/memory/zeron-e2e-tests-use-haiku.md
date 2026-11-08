---
name: zeron-e2e-tests-use-haiku
description: Tests never run a real expensive model: mock by default, else Haiku on Claude or Luna on Codex
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-20T16:56:45.294Z
---

Reina 2026-10-20: "khi test e2e luôn luôn test bằng haiku cho rẻ nhé!" When an e2e / Dev-bundle proof needs a real agent rather than `ZERON_HARNESS=mock`, run it on Claude Haiku (the `haiku` alias, which resolves to Haiku 5.5), not Opus/Sonnet/Fable.

Reina 2026-11-07, repeated: "khi tét khôgnd dược dùng mpdel thật nhá mock hoặ dùng mmodel rẻ như haiku hay luna thôi !" So Luna is also allowed on Codex, and the rule covers all testing, not only e2e.

**Why:** cost; e2e runs only need a working model, not a strong one.

**How to apply:** put "real-model e2e runs use Haiku" into every sub-agent brief that does Dev proofs; keep the mock harness for UI-only proofs. Gotcha (2026-10-20, lane gmc-e): a lab chat made with `Mutate createChat` and no config runs the default real Claude Code model, not mock, so briefs must say "every lab chat gets an explicit mock harness or `haiku` config". Related: [[zeron-fork-worktree-and-dev-bundle]].
