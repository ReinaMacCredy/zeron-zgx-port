---
name: zeron-profile-chip-split
description: "Profiled model chip split into profile half (opens profiles-only card) and model half, each with its own hover wash; fast-forwarded local main b13476a3 2026-10-15, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 303b32a3-c230-4f40-a432-32939f8d02d2
  modified: 2026-10-15T09:42:52.895Z
---

Built 2026-10-15 on `feat/profile-chip-split`; local main fast-forwarded to b13476a3 the same day. It is not pushed. Proofs live in `.maestro/topic/profile-chip-split/`.

- `trigger_chip` in `crates/ui/src/pickers.rs`: when a profile is applied, the chip renders two parts. One part is brand mark + name + drift dot (`picker-model-profile`, AX "<name> · Change profile"). The other is model + effort + fast mark. Each part has its own hover key (`{chip id}-profile` / `-model`) and its own open wash. With no profile, the chip is the single pill it was before.
- `Pickers.profiles_only` makes the model picker show only the Profiles list, without the tab row. `compact_model_picker()` returns false while it is set, so compact users get the full-style list.
- Knob `ZERON_OPEN_PICKER=profile-chip` boots with that card open.
- Gotcha: an open popover's `frosted_menu` guard eats the outside press that closes it. A press on the other chip half while a card is open only closes the card. `Popup::note_trigger_press` never fires in practice.

**Why:** Reina wanted profiles one click away, with only the hovered half lighting up.

**How to apply:** follow-ups go on a new branch. When background `computer` clicks stall on a Dev bundle, capture with knobs plus `screencapture -l` instead. See [[zeron-active-profile-indicator]].
