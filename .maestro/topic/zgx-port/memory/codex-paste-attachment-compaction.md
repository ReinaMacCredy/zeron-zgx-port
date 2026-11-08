---
name: codex-paste-attachment-compaction
description: "Codex app big paste = pointer to ~/.codex/attachments/<uuid>/Pasted text.txt; compaction keeps user msgs verbatim, folds tool output; tested 2026-10-18"
metadata:
  node_type: memory
  type: reference
  originSessionId: 11ba4394-364f-413e-98b8-e0662abf0310
  modified: 2026-10-18T09:44:34.551Z
---

Codex desktop (ChatGPT.app, bundle com.openai.codex 26.1013) turns a paste above a Statsig-gated threshold (~5k chars inferred) into a chip ("Show in text field" expands it back). The model only gets `# Files pasted by the user:` + `## "<preview>": <path>` (+ "Pasted text contains the user's request." when nothing typed); it must cat the file.

Live A/B 2026-10-18, 6 Luna Light, 8 canaries, /compact x3: inline 8/8 no-tools (Codex `compacted.replacement_history` keeps user messages verbatim); attachment 0/8 no-tools (spec lived in tool output, folded into the opaque compaction item), 3/3 with tools via self re-read of the file.

Zeron has no summarizer of its own: each harness `compaction()` decides (Codex/OpenCode Native, Claude/Pi/ACP `/compact`). Raw notes + extracted asar: `.maestro/topic/codex-paste-attachment/` in zeron-fork. Background cua paste/Cmd+V never reaches the Codex webview and the menu bar is refused; have Reina paste. codex-cu failed with "native pipe startup failed". Related: [[zeron-idle-compaction]].

Zeron port on local main 2026-10-18, not pushed: 8e1ad926 paste >= 5,000 chars -> `Pasted text N.txt` chip, 929709ab preview overlay, 6efbae3b markdown user bubble, 8da7a248 sent chip opens preview. Sent attachments with a chip render inline in the bubble (ChipOverlays), not the strip above it, so new click behavior must go in `chip_overlays`. In Zeron Dev the sent chip is an AX button ("Preview ..."), so cua can click it; composer paste still needs Reina's hands. Expanding a chip sends inline in both Codex and Zeron (Reina first assumed Codex keeps the attachment).
