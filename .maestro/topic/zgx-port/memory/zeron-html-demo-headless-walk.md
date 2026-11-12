---
name: zeron-html-demo-headless-walk
description: How to drive a docs/research/*/demo.html mock headless on this Mac (no playwright browsers installed; use playwright-core + installed Google Chrome executablePath)
metadata: 
  node_type: memory
  type: project
  originSessionId: 0c72c01c-811a-45da-8793-2d68419d6fdc
  modified: 2026-09-17T11:46:51.005Z
---

Design mocks live at `docs/research/<topic>/demo.html` (dark Zeron tokens, 1180x720 `.window`, toolbar with Reset + Vietnamese hint). To verify one without a screen: in a scratch dir run `bun init -y && bun add playwright-core`, then `chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true })`. A reference driver (pointer-event drags, state logging, screenshots) is checked in as `docs/research/split-view/walk.ts`. No `playwright` browsers are installed and `node` is nvm-shimmed, so run scripts with `bun run`.

**Why:** the docs/research tree is untracked and mocks are throwaway, but Reina reviews them visually; a headless walk with screenshots is the only way to see them from a session.

**How to apply:** copy walk.ts, point `page.goto` at the new demo, read the PNGs back with the Read tool. Related: [[zeron-fork-worktree-and-dev-bundle]].
