---
name: zeron-rail-frame-and-lab
description: "Window frame (Off/Dark/Glass) + S2 sidebar-on-frame looks + Settings Lab/Cloud groups, ff local main 2cfa177e7 + Sidebar blend 63bdc1bfe 2026-11-02 not pushed; text shadow waits on a zui change"
metadata:
  node_type: memory
  type: project
  originSessionId: f1963c75-d228-413b-a8c4-eac56085e21b
  modified: 2026-11-02T11:51:42.995Z
---

Landed on local main 2cfa177e7 (2026-11-02), not pushed. Decisions and proofs: `.maestro/topic/lab-rail-backdrop/DECISIONS.md`.

- `shellFrame { style, sidebar: Plain|Darker|Glass, shade, blur }`; frame pieces live in `chat_background.rs` `frame_pieces` (column pieces flagged for the sidebar look).
- Settings: groups Cloud (Cloud, Billing; hidden unless `cloud_offered`) and Lab (Updates, Devices, Device hub, Experimental; Beta tag). Nav filters empty groups, so `settings_nav_focus` index = position in the filtered list.
- Lab › Experimental (`CompactAheadCard`) shares the ShortcutsPage's `CompactionCard` entity: each card saves the whole CompactionSettings, so a second instance would overwrite fields.
- A new `SettingsSection` needs its slug in `from_slug` too; the round-trip tests catch it.
- 63bdc1bfe: `shellFrame.blend` Whole|Fade; the look applies whenever the frame shows (rail alone when the sidebar is hidden), else the tab bar changes shade on sidebar toggle. `frame_pieces` must stay disjoint: each piece gets its own shade quad, so an overlap paints a dark strip.
- Open: sidebar text shadow ("Bóng chữ") needs a zui fork primitive + rev bump, waiting on Reina.

**Why:** Reina picked A4+A5 frames, S2 and L1 from mockups in that topic folder.
**How to apply:** extend these owners rather than adding parallel settings pages or frame paints. See [[zeron-synara-shell]].
