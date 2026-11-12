# Ghost paint after scrolling: cause is in pinned zgx

```text
Status: DEPENDENCY_REQUEST
Claim: The ghost is stale window pixels, left because zgx loses the damage of a node removed in the same
       flush as a scroll jump past the view. The fault is in zgx `Scene`, not in Luau. Per the brief nothing
       was fixed or worked around; the ghost still reproduces on Dev 60. A 4-line zgx fix is proposed.
Proof: Runtime on Dev 60 (pixel diffs, judge trace, frame log) and a reduced Rust test against the pinned rev
       (fails before the patch, passes after). The patch was never run in the real app.
Assumptions not verified: The patch clears the ghost in the real app (needs a rebuild, which the brief excludes).
Residual risks: Ghost stays until the lead picks a path. See "Decision for the lead".
Incidental findings: Dev 60's window size changed during the run, see "Could not check".
```

Nothing is committed. `apps/zgx/ui/ds/markdown.luau` is byte-identical to HEAD again (`git status --short` lists
it no more), and `transcript.luau` was never touched. All temporary probes are reverted, all switches are on.

## The cause

**What is drawn.** Nothing is drawn. The ghost is pixels of the long reply's first Markdown run, kept in the
retained window texture from the last frame that legitimately painted them. No node paints there now.

**Where the stale position comes from.** Offset 0, the frame before the jump down. The tree at offset 0 has that
run's heading at `286,151 448x38` and the trace has the run at `y=151`. That is where the ghost's heading sits,
while the same run's box is at `y=-819` after the jump.

**The chain, in order, in one flush:**

1. A wheel jump from offset 0 to 970 (view 411 tall) runs the list's binding, which writes the content's new
   transform (`compose_variable.rs:840`).
2. `ui.effect` on the offset in `ds/markdown.luau:1705` judges the runs at once. `el.y` is live (`Scene::bounds`
   adds ancestor transforms), so it reads the new place. The first run is judged away and the presence at
   `markdown.luau:1606` removes its built column.
3. `Scene::remove_as` damages the removed subtree where it is **now**. `damage_painted` intersects that with the
   clip (`scene.rs:9313`). The node is off screen, so the result is empty and nothing is recorded.
4. At flush, `resolve_moves` finds `dy >= clip.height`, so no copy is possible. It damages "everything the content
   painted, at both positions", which walks only the nodes still mounted. `damage_before_move` translates recorded
   damage back to the old place, but step 3 recorded nothing.
5. So the old place of the removed run is never repainted. Later frames do not damage it either.

The holes in the ghost are the new rows' own damage rects, which do repaint (read from the shot and the source:
"Compacted." cuts the ghost at its text box).

**Why a run of short rows triggers it.** A run is released when its bottom is more than `OVERSCAN` (600) above the
view's top. At the end of the chat the run's box is `-819 + 220 = -599`, and the limit is `43 - 600 = -557`, so
it is 42 pt past. Removing the 4 notes (128 pt) gives `-471`, inside the limit: the run stays built, nothing is
removed, no ghost. The short rows matter only because they add height while the reply stays within the list's 3
overscan rows. `seam()` rows add the same height, which is why swapping the row's drawing changed nothing.

**Why "far from the end" is clean.** There the list unmounts the whole row, and it does so before it moves the
content (`compose_variable.rs:813` before `:840`), so the damage lands at the old place.

## Evidence

Protocol: open the chat, read clean pixels, scroll, diff against clean (threshold 60/255). The fixed run is
`scroll -9999`, `scroll +9999`, or the original `-400, -1000, +2000`.

| Experiment | Chat | Changed pixels | What it shows |
|---|---|---|---|
| Baseline, three times | hello from the merge | 28102 each | Deterministic |
| `partial_repaint` off | hello | **0** | Stale pixels; the scene does not hold the ghost |
| `scroll_copy` off | hello | 28102 | Scroll copies are not involved |
| Baseline | control shape near | 35674 | Same shape reproduces |
| Baseline | control shape F (short replies) | 0 | Control |
| Baseline | control long one (460-tall reply at top, unmounted at end) | 0 | List removal is safe |
| Same-flush judge removed (temporary) | hello | **0** | Removal moved one frame later clears it |
| That judge restored | hello | 28102 | Falsifier of the line above |
| `OVERSCAN` 800 / 660 (temporary, view 413) | hello | **0** / **0** | Run stays built |
| `OVERSCAN` 630 / 600 (temporary, view 413) | hello | 74598 / 74598 | Run bottom is `-597`: limit `-587` and `-557` |

The bracket 630 to 660 contains the predicted limit: bottom `-597` needs `OVERSCAN > 640`.

Judge trace (temporary instrumentation in `judge`), last jump down:

```text
4d2efd69…:t0:1 shows=true  y=151  h=220 viewtop=43 offset=0
4d2efd69…:t0:1 shows=false y=-819 h=220 viewtop=43 offset=970
```

Frame log: with the same-flush judge, frame 7188 writes `chat.transcript.offset` and `markdown_window_near`
together (ghost). Without it, frame 7080 writes the offset and frame 7081 writes `markdown_window_near` (clean).

Reduced Rust test against the pinned rev (a scroll view 200 tall, a lane at `y=100`, jump to 600):

```text
removed_after_a_jump_past_the_view   damage=[]                      uncovered=960   FAIL
shrunk_after_a_jump_past_the_view    damage=[0,100 40x16]           uncovered=1280  FAIL
removed_before_a_jump_past_the_view  damage=[0,100 60x16]           uncovered=0     ok
removed_one_flush_after_the_jump     first=[0,100 60x16]            uncovered=0     ok
removed_after_a_small_move           damage holds both places                       ok
```

`shrunk_` is a sibling: any box laid out smaller after a jump leaves the same stale pixels, so a fix limited to
`remove` would miss it. The framework's own test `a_moved_layer_repaints_what_changed_after_the_move_where_it_was`
uses a 30 pt move, where the node stays in the clip, so it never hits this case.

Upstream `zeronsh/zgx` main (07ebcf013, 2026-11-05) still has the same `resolve_moves` opening, with no jump case (read through `gh api`), so a rev bump alone will not fix this.

## Proposed fix (in zeronsh/zgx, not applied)

`ghost-proposed-scene.patch` in `crates/zgx/src/scene.rs`, `resolve_moves`: a jump past the view repaints all the
view shows, the path `again` already takes.

```rust
let jumped = self
    .world_clip(id)
    .is_some_and(|clip| dx.abs() >= clip.width || dy.abs() >= clip.height);
let again = again || jumped;
```

On a scratch copy under my scratchpad, never the pinned checkout:

- `ghost-repro.rs`: 5 passed, 0 failed; all three jump cases now give `damage=[0,0 200x200]`.
- `cargo test -p zgx --lib --test lists --test compose --test paint --test layout`: 866 passed, 0 failed.
- `cargo test -p zgx-gpu --lib`: 122 passed, 0 failed.

The `usable` filter already rejected jumps, so the patch only changes which fallback a jump reaches: the whole clip
(`again`) instead of the subtree at both positions plus `damage_before_move`. Nothing is damaged twice.

The cost is painting the whole view on a jump frame instead of the content's own rects. Everything the view showed
leaves on such a frame, so little is saved today. I did not measure it.

## Decision for the lead

The brief forbids a Luau workaround, so none is applied. The choices:

1. **Patch zgx and bump the rev (my recommendation).** Fixes every removal and shrink after a jump, not just this
   caller. Then run the verification sweep below.
2. **Add a Luau change as well, or instead.** The same-flush pass exists so runs *coming in* build during a fling
   (`markdown.luau:1711`); it has no need to release. Letting it build only and releasing on the tick would hide
   this one caller. The other removals and shrinks stay exposed, and I did not test this variant.

`markdown.luau:1716` says the immediate pass sees boxes "as last laid out, a frame behind". That is false on a jump,
where it sees the new place. Not changed, because it is harmless once zgx is fixed.

**Verifying either path:** Dev 60's window is now 1512x949, and at 100% zoom on that window the ghost does not
reproduce, so a plain re-run looks like a false fix. Zoom to window height / 500 first (see "Could not check").

## Files changed

None in the repository's tracked files. Added under `.maestro/topic/zgx-port/`:
`ghost-report.md`, `ghost-repro.rs`, `ghost-proposed-scene.patch`, and in `shots/`:
`ghost-repro-150pct.png`, `ghost-probe-partial-repaint-off.png`, `ghost-probe-removed-next-frame.png`,
`ghost-probe-overscan800.png`. The last three are probes, not a fix. There is deliberately no `ghost-fixed.png`.

## Commands and results

- `zgx test ui transcript`: 6 passed, 0 failed. `zgx test ui find`: 20 passed, 0 failed. Source is unchanged at HEAD,
  so these say nothing about the ghost; `zgx test` draws no pixels and cannot see this defect.
- Reduced test: `cargo test -p zgx --test ghost_repro --offline` on the scratch copy, results above.
- No test was added under `apps/zgx/ui/tests/**`: there is no fix in scope for it to pin. The regression test belongs
  in zgx beside the proposed patch.

## Frame numbers

There is no fix, so no before and after. Baseline for whoever applies one, on the ghost path plus 16 wheel steps of
120 pt, at 800x502 points (189% zoom), `frames since=… summary=true`:

```text
106 frames, every 8.35 ms (median), longest gap 367.35 ms, 28 over 1.5 frames; work 4.82 ms median, 10.26 ms p95, 10.82 ms most
19 input events: each 5.61 ms median, 10.82 ms p95, 10.82 ms most
```

An earlier run at another window size read 108 frames, work 3.70 ms median, 10.08 ms p95. Treat the difference as
noise between sizes. The longest gap is the pause between my commands.

## Could not check

- **The objective's verification.** Clean transcript on Dev 60, `ghost-fixed.png`, and the sweep (long reply top to
  bottom, open tool group, Find in chat, streaming reply) were not run, because nothing changed. All need a build
  with the patched zgx.
- **Real-app proof of the patch.** Damage-level only so far.
- **Window size.** Dev 60 went from 760x500 to 760x750, later to 1512x949. I ran nothing that resizes it and did not
  find the cause; a hot reload is not it, since other saves left the size alone. At 100% zoom on a tall window the
  ghost does **not** reproduce (`-337` stays inside the limit), so I used `zoom` to bring the view back to 411-413 pt.
  **Whoever verifies must do the same:** `zoom` to window height / 500, then the sequence above. Zoom is reset; the
  window is left at 1512x949.
- Ghost shape varied once. With other command timing the ghost shrank to a 1812-pixel strip of the heading, with
  `scroll_copy` on and off alike. I read this as damage rects merging differently (`add_damage`); that is not proven.
  Under the fixed protocol the count was the same on every run.
- A note count of exactly 2 or 3 in this chat was not run. The arithmetic says 3 ghost, 2 clean.

## Departures from the brief

I used verbs outside the listed ones on Dev 60 only: `sleep`, `hover`, `mark`, `state`, `windows`, `zoom`, `switch`
(switches restored). `markdown.luau` carried temporary probes during diagnosis, as above. My earlier probe
screenshots moved from `shots/` to the scratchpad. No other target was driven, and nothing was rebuilt or launched
in Dev 60.
