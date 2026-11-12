---
name: zeron-markdown-math
description: "$…$ / $$…$$ math renders as Unicode text via crates/markdown/src/math.rs (merge 5c56b6cb local main 2026-09-30, not pushed); closer glued to a word stays literal for shell vars; no visual proof yet"
metadata:
  node_type: memory
  type: project
  originSessionId: 4085462c-0a7b-4d64-bbf0-704204206b92
  modified: 2026-09-30T09:22:20.366Z
---

Zeron had no math at all, so Gemini replies showed raw `$\text{T}$`, `\implies`. On 2026-09-30 the fix landed on local main at merge 5c56b6cb (commit 8b7daea6). It is not pushed.

- pulldown-cmark 0.12.2 `ENABLE_MATH` gives `InlineMath`/`DisplayMath`; `math::tex_to_text` converts to Unicode (⟹ ≠ ⋅ 2³). Scripts with no Unicode glyph stay spelled out (`S_A`, `x_(AB)`). Unknown commands pass through as `\name`.
- pulldown pairs shell vars as math (`$HOME/$USER`, `set $A=$B`). The guard: an InlineMath followed directly by alphanumeric Text renders as the literal `$…$`. Currency (`$5 and $10`) is never math because the closer follows a space.
- Display math goes on its own line inside the paragraph runs, not centered; renderers were not touched.
- Not verified: glyph fallback for ⟹/≠ in the running app (no Dev bundle proof). Streaming an unclosed `$` shows raw text until it closes.

**Why:** the next session touching math or `$` rendering needs the shell-var tradeoff and the unproven glyph question.

**How to apply:** if Reina reports tofu boxes for math symbols, check the gpui font fallback first. Related: [[zeron-fork-fmt-and-test-gotchas]].
