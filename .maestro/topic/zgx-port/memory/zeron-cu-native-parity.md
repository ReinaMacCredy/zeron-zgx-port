---
name: zeron-cu-native-parity
description: "Native-app CU parity with Codex merged local main d980d870 2026-10-17 (not pushed); AX facts for AppKit outlines, Little Snitch, the host takeover pause, and how to prove a driver path"
metadata:
  node_type: memory
  type: project
  originSessionId: b7d9b806-3237-4cdf-89a0-79222fe8eaef
  modified: 2026-10-17T09:28:39.885Z
---

Bundle `.maestro/bundle/cu-native-parity` (w267, w269-w271) merged to local main d980d870 on 2026-10-17, not pushed. It covers the table/outline walk limited to visible rows, closed menus left unwalked, every framed node numbered, Codex-style rendering, getApp waiting for a late window, and the LS sidebar row click. The gap table and the reasons for leftovers are in the bundle NOTES.

Non-obvious facts learned:
- When getApp is slow on small apps, look at the list_apps scan first. It spawned plutil 2-3 times per installed bundle (5.2 s); Info.plist is now read in process.
- In an AppKit outline, the expandable rows are exactly the ones whose AXDisclosing is *settable*. Otherwise the row advertises only AXShowDefaultUI/AXShowAlternateUI. The driver derives the row's expanded flag and Expand/Collapse from that.
- The Little Snitch source list accepts both a row AXSelected write and an outline AXSelectedRows write (both return success) and changes nothing. The driver maps a successful write that still reads back false as `SelectionOutcome::Ignored`, then falls back to a pointer click with a read-back check.
- Codex clicks the same row in about 150 ms with an unverified pointer click. Ours takes 1.6-2.4 s because of the read-back guards. This was left that way on purpose.
- LS custom actions (`_collapse`/`_expand`) return -25205 (kAXErrorAttributeUnsupported) even when they took effect, so only the read-back decides.
- The LS UI process quits when its last window closes.
- When the target app is brought frontmost by anyone else (for example osascript), the host refuses with `computer_input_paused` (userTakeover). The paused click then waits until the 30 s script timeout, by design.
  - Open-menu tests therefore cannot run in a Dev N.
  - A background AXPress does not open a menu either: AXSelected stays 0.
- `computer-audit.jsonl` records no diagnostics for verified actions. To prove which delivery path ran (ax vs synthetic_events), run the standalone driver (topic/cu-huge-ax-tree/g5probe.sh) and read `route`.
- In the driver output, sidebar AXRows have no label; the label is the child AXCell's description in `tree_nodes`.

Related: [[little-snitch-unsigned-cargo-helpers]], [[zeron-cua-driver-standalone-bench]], [[zeron-computer-use-codex]], [[zeron-computer-selftest-harness]].
