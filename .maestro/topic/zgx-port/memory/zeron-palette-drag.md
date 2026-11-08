---
name: zeron-palette-drag
description: "Cmd+K palette chat rows drag like sidebar rows (b9af8ee6 local main 2026-09-28, not pushed); palette hides while dragging, accepted drop closes it, miss/Esc restores query; overlays only render in Ready so palette tests call settle_command_palette_drag directly"
metadata:
  node_type: memory
  type: project
  originSessionId: 4a0823f9-4881-4519-a2a1-88f067968775
  modified: 2026-09-27T22:27:49.989Z
---

Merged to local main at b9af8ee6 on 2026-09-28, not pushed (work w108). Design picked by Reina from `docs/research/palette-drag/demo.html` (option A).

- Palette rows pass `palette_session_drag` (same `SidebarSessionDrag` payload as the sidebar) into `render_chat_row`, so split halves, composer mention and sidebar pin/section all take the drop.
- `begin_sidebar_session_transfer` lifts the palette; a chat the sidebar does not list gets no transfer (sidebar rejects it). Accept sites set `drop_accepted`: `finish_sidebar_session_transfer` success, `drop_session_on_side`, and `ComposerEvent::ThreadMentionDropped` (main, split and sidechat composers). `settle_command_palette_drag` runs in the palette render once `!cx.has_active_drag()`: accepted closes, anything else restores.
- Not exercised live: Esc while the search input is unmounted, focus hand-off on restore/close.

**Why:** the shell's overlays only render in the Ready branch, so `window.draw` in a test shell never reaches the palette; gpui clears `active_drag` at window level on mouse up (window.rs ~5221), so unmounting the drag source mid-drag is safe.

**How to apply:** test palette drag state by calling `settle_command_palette_drag` directly. Related: [[zeron-split-polish]], [[zeron-thread-mention]].
