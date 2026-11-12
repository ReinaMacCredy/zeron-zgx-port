# Lane F, sub-agent F-C: composer and deck FAILs (macproof2-P1)

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. Luau only, no cargo build, no Dev driven. Tests run with `scratchpad/zgx-cli-F/bin/zgx` (pinned rev 2750660e, i18n) after its arrival; the first runs used `zgx-cli-z` (5ccb0e95), same results.

Commits:
- `99020a58b` M138-S2 dot (`screens/panel/init.luau` + v2 copy)
- `32a3a2f8f` U27a-M3, M8, M9, M11 (`ds/composer.luau`, `ds/composer_deck.luau`, `tests/composer_deck_1b.test.luau`)

## Rows

| FAIL | Result | What changed | Proof |
|---|---|---|---|
| M138-S2 dot colour | Fixed, `99020a58b` | Whether both marks stay is answered by the recorded default (NOTES "up138 settle rulings"). The dot itself is now opaque. Its ground is `$popover.bg` (#0c0c0c dark, #fefefe light). The `$zeron.status.working` fill sits on top of that ground, so the dot reads grey (about #939393 dark, #6d6d6e light) whatever badge is under it. The working tone stays zgx's grey (upstream zgx's `palettes.luau` STATUS has no working hue). gpui draws this dot opaque blue #2b7fff (`shell.rs:19089`, `chat_status_tone`). I kept zgx's grey so the dot matches the "Working" mark at the tab's end. Choice for Reina: gpui's blue. | Colour, so no test. Existing `panel`/`lane` filters stay green. **Dev check:** a side chat working (ZERON_MOCK_DELAY_MS=15000, ⌘; and send) in both themes. Sample `.panel-tab-running`'s centre: it should be about #939393 dark and #6d6d6e light, not #e8bda4 / #623b25. Put it beside gpui Dev 85's right-surface dot. |
| U27a-M3 pill row overlaps | Fixed, `32a3a2f8f` | (1) The row's right padding is the side tab's measured room (`16 + width + 8`), not the constant 112. (2) The row rises (36) whenever its pills would run under the side tab, measured against that room. The rise uses the composer's whole width, since the tab stands below it then. Before, it rose only to clear the folded deck pill. (3) "Jump to latest" stands beside the folded pill only when there is no pill row. With a pill row, the transcript's room includes the row (see M8), so Jump stands over the pills and is never on their line. (4) Empty pill slots' gaps (a lane's row measures 12 with no pills) no longer count as pills. | New Luau test `at a narrow composer the pills, the side chat's tab, the folded pill and Jump to latest never meet, and the conversation's end clears the pill row`, at widths 400/460/480/600: agents, shells, side tab, folded pill and Jump stay pairwise apart, at rest, queued and scrolled up. Jump stays inside the composer. Falsified: rise for overflow off fails at :319. The pr value alone is not falsifiable: the rise uses the same room, so 112 and the measured room give the same picture. |
| U27a-M8 the conversation's end under the row | Fixed, `32a3a2f8f` | The composer reports to the transcript (`on_lift`) the row's own room (34 = 28 tall + 6 gap) whenever the row has pills, plus the rise. Before, it reported the rise only. Lane composers (side chat, split) use the same composer and get the same room. This settles the U17 open question ("whether the transcript's foot should keep constant room for it ... not built") as MAC-PROOFS M8 asks. List it at acceptance. | Same test: `#working-clock`'s bottom stands at or over `#composer-pills`'s top, at rest and queued, at all four widths. Falsified: the row's room removed fails at :334. Fixture numbers at 600 wide: clock bottom 541 against row top 577 at rest; lifted, 505 against 541. |
| U27a-M9 side tab over the failure card, card see-through | Fixed, `32a3a2f8f` | (1) The failure card sits on the composer's own glass: `$zeron.composer.tint` with a 16 blur, or `$zeron.composer.solid` when opaque, under its 0.05 wash. gpui's chip sits inside its composer, so the conversation never reads through it. (2) While the side tab shows, an 18-pt spacer under the card keeps the card clear of the tab's 24-pt rise. A margin was tried first, but the notice's presence kept the card's first height and clipped it. | Extended test `the folded pill and the pill row stand over the notice line, never on it`: `#composer-side-chat` is apart from the failure card. Falsified: spacer at 0 fails at :268. **Dev check:** Steer a queued row with the engine down (P1's recipe), dark and light, in a 261-wide composer (side panel open). The tab should stand under the card, and the transcript heading should be blurred, not readable, behind "Your message didn't send". |
| U27a-M11 Jump leaves the page when the pill is clamped | Fixed, `32a3a2f8f` | `composer_deck.luau` `placed()` now places the pair as a whole: centred, moved left as far as the side tab needs, never past the composer's left edge. When Jump + 8 + pill doesn't fit before the tab, the pair is "crowded". The folded pill then stops short of the tab alone, Jump stands centred, and the composer reports one more pill line (36) of room, so Jump stands over the folded pill. | New Luau test `Jump to latest beside a folded pill held short of the side chat's tab stays over the composer, or stands over the pill when the two don't fit`, at 400/450/520: Jump's left ≥ the composer's left, Jump is apart from the pill and the tab, and the pill is apart from the tab. Falsified: clamp and crowding removed fails at :358. |

## What the main thread should check on Dev 77 beside gpui Dev 85

Engine `ZERON_MOCK_BACKGROUND=1`, `ZERON_MOCK_DELAY_MS=15000`. Use a running side chat for the Agents pill, as P1 did. Send, then queue one or two.

1. Window 806 (composer 384): Agents + Shells. Check that the row rises over the side tab, that "3 Running" no longer runs under "Side chat", and that the Working row's foot clears the row. Then scroll up with one queued: Jump should stand over the pills, not over "3 Running".
2. Side panel open (composer 261): the two pills sit side by side on the risen row. 140 + 6 + 117 = 263 against 261 may still touch by 2 pt; see "Left". Check the failure card case (M9) here.
3. A split pane (composer 308), queued with the shells pill: the Working row clears the row at rest and lifted (P1's M8 rig).
4. No background pills, a queue and a plan, scrolled up at a 450-wide page beside the sidebar: Jump stays inside the page card, with its "J" visible. At 261: Jump stands over the folded pill, centred.
5. The M138-S2 dot sample, above.
6. Feel: the 180 ms rise. The row's room now stands whenever pills show, so the conversation's end sits 34 higher than before at rest.

## Left

- At a 261-wide composer, Agents (minimum 140 with a title) + 6 + Shells (117) = 263, so the two can still touch by about 2 pt even risen. The Agents pill's 140 minimum lives in `screens/chat/pills.luau`, which is not in my paths. Lowering it to its untitled 96 would fix this; that is the main thread's call.
- The "Waiting card opens above the raised row" part of M3 stays not run (the mock has no ask).
- `pairs` (Jump unpaired while pills show) has no falsifying test. Breaking it only moves the folded pill aside for a Jump on another line, which is cosmetic.

## Locale keys, v2, files

- Locale keys: none.
- v2 files changed: `ui/templates/zeron-v2/screens/panel/init.luau` (the dot), not blessed.
- Files touched: `apps/zgx/ui/screens/panel/init.luau`, `apps/zgx/ui/templates/zeron-v2/screens/panel/init.luau`, `apps/zgx/ui/ds/composer.luau`, `apps/zgx/ui/ds/composer_deck.luau`, `apps/zgx/ui/tests/composer_deck_1b.test.luau`.
- Filters green after the commits: `deck` 8, `pill` 34, `side chat` 74, `queue` 26, `Jump` 6, `split` 21, `notice` 9, `Steer` 8, `lane` 16, `omposer` 82, `Scroll to end` 1. Probe test files deleted.
