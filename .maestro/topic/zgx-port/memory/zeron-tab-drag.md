---
name: zeron-tab-drag
description: "Chrome/Helium tab drag f65bb4c53 (in 0.2.132) - real tab rides the strip with selected look, thumbnail + split cards when pulled out; gotchas"
metadata:
  node_type: memory
  type: project
  originSessionId: 71013f97-69f0-473c-a519-476283418dd7
  modified: 2026-11-01T11:21:07.692Z
---

Tab drag shipped on local main f65bb4c53 + What's New cc862f9cc, pushed to reina main; RELEASED v0.2.132 at 1d41ded35 2026-11-01 (Latest, 8 assets). Decisions in `.maestro/topic/tab-drag/DECISIONS.md`.

- In the strip the dragged tab itself is drawn as an overlay under the pointer with the selected folder look; its flow slot is an invisible spacer. Reina rejected a floating bordered chip.
- Do NOT auto-select the dragged tab: the selected chat cannot split beside itself, so drop-to-split broke.
- Tab width must stay frozen during a drag (strip hugs content -> feedback loop dropped a sibling).
- Drop needs `on_drop` on every tab and the split chip too: child BlockMouseExceptScroll hitboxes keep the strip from being hovered.
- Split cards (option A): white on light, near-black on dark; Helium style, no scrim.
- What's New improvement visuals get a 104px frame (`IMPROVEMENT_VISUAL_HEIGHT`): card <= 96 tall and no caption, or it is cropped (the swipe visual was too).
- Pair half drag (b0d18af79): once out, the pair chip stays in the strip; the selected half is not inert when it is in the pair (dropping it on the other side flips the pair).
- Same push: decf03b06 `attachment_display_name` strips `{id8}-` only for bare names or files in an `uploads` dir (a `20261101-clip.mp4` linked file kept its name); 2bdfb3c19 engine titles use `harness_prompt` so chips do not leave raw `zeron-attachment:` links in titles.

- 1d41ded35: the sidebar What's New card hero is ~240x96 and centers its visual, so a dialog-sized `hero_visual` is cut on both edges (looked like a second card under it). 0.2.132 uses `answer-pill-hero` (hero flag in `answer_pill_visual`); the 0.2.131 triage-tray hero had the same overflow.

Related: [[zeron-split-polish]], [[zeron-whats-new]].
