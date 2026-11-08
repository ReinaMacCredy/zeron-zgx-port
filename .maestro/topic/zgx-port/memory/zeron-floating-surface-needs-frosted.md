---
name: zeron-floating-surface-needs-frosted
description: "Any zeron surface floating over the transcript must be wrapped in crate::frost::frosted; surface_bg / composer_surface_bg alone are translucent on frost and text reads through (tray fix 238c1d0c local main 2026-10-05, not pushed)"
metadata:
  node_type: memory
  type: project
  originSessionId: 05542ff8-dd24-458a-b472-bd0cdf123807
  modified: 2026-10-05T03:18:48.241Z
---

On the frosted surface (Reina's setting: `surface: frosted`, dark), `popover::surface_bg` and `Theme::composer_surface_bg` are translucent tints that assume a backdrop blur underneath. A card that sets one of them without `crate::frost::frosted(radius, MENU_BLUR, card)` shows transcript text through it. The background roster tray, ask tray and the agents/shells/ask pills shipped that way; fixed at 238c1d0c (local main, not pushed). Animated cards scale the blur with progress (`MENU_BLUR * rise`), as `popover::frosted_menu` does on exit.

**Why:** Reina reported the tray as "trong suốt" (see-through) 2026-10-05; tests cannot catch it, only a Dev bundle capture.
**How to apply:** when adding a new floating card/pill near the composer, wrap it in `frosted`; prove with a Dev bundle (`ZERON_MOCK_SUBAGENT=1 ZERON_MOCK_SUBAGENT_DELAY_MS=8000`, `/tmp/zeron-tools/run60.sh` pattern) and `screencapture -l <winid>`. Related: [[zeron-frost-dim-backdrop]], [[zeron-tray-row-detail]].
