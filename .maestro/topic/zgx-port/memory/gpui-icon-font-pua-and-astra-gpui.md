---
name: gpui-icon-font-pua-and-astra-gpui
description: gpui at zui 53869c2 draws private-use icon-font codepoints as the fallback box even after add_fonts registers the family; extract glyphs to SVG instead. Also where the astra-gpui port lives.
metadata:
  node_type: memory
  type: project
  originSessionId: 24da0575-9af1-497d-8499-28b364719be2
  modified: 2026-09-24T22:05:50.129Z
---

At gaelcado/zui 53869c2 (zeron-fork's pin), `text_system().add_fonts` on a valid TTF (Cursor icon font, converted from woff2) registers the family ("Cursor Icons 16" shows in `all_font_names`), but its U+E000-F8FF glyphs still render as the LastResort "?" box. The fix was to extract each used glyph with fontTools `SVGPathPen` (viewBox = advance x unitsPerEm, path `transform="matrix(1 0 0 -1 0 upm)"`) and draw it with `svg().path(...)`.

`~/Code/astra-gpui` (created 2026-09-25) is a gpui port of the Astra/paseo web UI on zeron's gpui pin, with local commits only. A Cargo.lock copied from zeron-fork resolves cleanly for a gpui-only workspace. Its REPORT.md and docs/animation-catalog.md are the resume points.

**Why:** an hour of font-debugging is avoidable next time.
**How to apply:** for any icon font in a zeron or astra gpui view, go straight to SVG extraction. See [[zeron-own-window-capture-and-mock-pacing]] for the capture technique used there.
