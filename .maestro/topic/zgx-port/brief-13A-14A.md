# Brief: composer footer chip (13A) and long-draft collapse (14A)

Reina picked 13A and 14A on 2026-11-13. Build both in zgx (apps/zgx/ui), mirroring any edited template copy (templates/zeron-v2, see lane rules).

## 13A: one footer chip with words; plan usage only near its limit

Spec: `.maestro/topic/zgx-port/footer-rings-mockup.html`, option A (read its CSS/JS for values).

Behavior:
1. The composer footer's right group shows: the model chip ("✳ Opus 5.5 High"), then ONE chip: context ring (16 box, radius 6, stroke 1.8, gpui's footer ring; `context_usage.Ring { footer = true }`) + the context percent ("12%", tabular, ink = context_usage.ink: secondary text, warning from 75%, danger from 90%) + " · " + clock glyph + cache short ("4m", "41s", "cold"; ink quiet, warning when under a fifth of the TTL is left, faint when cold). Chip: 24 high, 6 px side padding, radius 6, 5 gap, hover wash, as gpui's `ring_chip` (crates/ui/src/context_usage.rs:224). The cache part hides when no cache is known; the percent hides while the window is unknown (ring alone, as today).
2. The account-usage ring is removed from the model chip (ds/model_picker.luau `usage_ring` in the chip's `trail`; the fast glyph stays). The account dropdown inside the picker keeps its per-account rings.
3. When the account in use is at 80% or more of a window: a second chip appears left of the context chip: the provider's brand mark + "5h 82%" (the window's short label and its percent), ink = context_usage.usage_ink (warning from 80%, danger from 95%). Below 80%: no chip.
4. Hovering (or keyboard-focusing) the context chip opens the one card (context_usage.Card), extended with a plan section at the bottom: heading "<provider> · plan" (the plan name if known), one row per usage window ("5-hour 82% · resets 2h 10m", "Weekly 41% · resets Mon") each with a 4 px meter in usage_ink. The plan chip from (3) opens the same card. Rows: context (used / window, left), last turn tok/s, output, prompt cache (countdown, live while shown). Copy strings via locale (en + every locale the composer strings have).
5. Coordinate with item 11: if lane A already added a cache countdown next to the ring, fold it into this chip rather than keeping two.

## 14A: collapse a long draft to its last 3 lines

Spec: `.maestro/topic/zgx-port/draft-collapse-mockup.html`, option A.

Behavior:
1. A "Collapse" toggle (label + chevron, 24 high, quiet ink, hover wash) shows at the composer pill's top-right only when the draft is long: more than 6 text lines, or attachments wrap past one row. It is not shown otherwise.
2. Collapsed: the text box shows only its last 3 lines (the caret's end), still editable and typed into, with the top edge fading over ~22 px; attachments become one strip of 28 px thumbnails (radius 6) followed by "+N" for the rest. Toggle reads "Expand" with the chevron turned up.
3. Transition: height eases over 220 ms (the app's standard ease); text slides, never jumps. Reduced motion: no slide, a 120 ms crossfade.
4. Expanded again on: the toggle, ⌘⇧↓ (toggles), sending the message (the next draft starts expanded), switching chat (each chat remembers nothing; a chat opens expanded).
5. The transcript above gets the freed height (the composer's own height shrinks; no overlay).

## Owned scope
ds/composer.luau, ds/context_usage.luau, ds/model_picker.luau (usage ring only), screens/chat/composer.luau, locale files, the template copies, fixtures/tests for these. Not: other screens.

## Proof
- Dev bundle screenshots (mock): footer at calm (12%, cache 4m), plan at 82% (plan chip visible), context 91% (danger ink), cache cold; the card open. Compare item by item to the mockup option A; list differences.
- 14A: a long draft (12 lines + 10 attachments) expanded and collapsed; type a line while collapsed (it shows at the bottom); send restores expanded.
- Tests: extend an existing composer UI test for "toggle shows only past the threshold, collapsed keeps typing at the end, send expands"; footer: one test that the plan chip appears at >=0.8 and not below, and the model chip no longer carries a usage ring (update tests that asserted model-picker-usage on the chip).
