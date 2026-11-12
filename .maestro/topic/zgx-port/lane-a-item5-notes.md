# Lane A item 5: composer text one line high after page back

## Repro (Dev 82 pid 37656, before fix)
- Tasks rail button, then title-bar Back: textbox 461,656 626x154 focused, but its line nodes sit at scroll 22
  (first line at 634), and after the composer was made again a second time, scroll 44 (only 3 lines in
  view, first at 656). Snapshot showed the caret two rows under the last line (native caret, placed from
  the caret node's laid-out bounds at scroll 0) while the text is scrolled.
- `zgx inspect errors`: none (no layout feedback hold).

## Investigation
- Instrumented build (scratch copy of apps/zgx with `[patch]` onto the fork worktree, env `ZI5=1`
  logs every multiline long draw, each `refresh_if_resized` and each `set_text_style`). Reproduced
  on the instrumented Dev (pid 24153; 4th to 8th Tasks->Back round trips, first line at box_y - 22).
- Trace of the remounted composer's editor (same text, 499 bytes, box 626x154 all along):
  1. draws unstyled/unwrapped (240x156, SansSerif 13), then focus: horizontal reveal 313;
  2. `set_text_style` (Geist 14, line 22, wrap) -> draw: **th=220** cy=198, reveal -> scroll 66;
  3. next draw (same inputs): **th=176** cy=154, scroll clamped to 22;
  4. good runs: one more draw (th=154, scroll 0). Bad runs: no further draw, nothing to trigger one
     (`refresh_if_resized` sees the same 626x154 each pass), so it stays at scroll 22.
- Same text, width, font and shaper revision give th 220 -> 176 -> 154: the per-line layout
  (`editor_lines::LinesLayout`) **estimates** a wrapped line's height from its byte length times the
  advance of "0" until the line is shaped (`estimate`, module doc). The draw reads `caret_position`
  (caret line shaped, but its top sums the estimated lines above) and `size()` (estimates), reveals
  and clamps scroll on those, and only then `lines_between` shapes the lines in view, which corrects
  their heights. Lines are then placed at their corrected `top(i) - scroll`, the caret at its
  estimated `cy - scroll`, and scroll stays clamped to the estimated height. That is exactly the
  observed state: lines 22 high, caret on an empty row below the last line (caret at 788 = its
  estimated place, last line at 766). Any key draws again with all lines shaped: fixed.
- Why after page back: the composer is made again, so its editor's `LineCache` (heights by line
  text) starts empty; the first wrapped draw is a focused one with the caret at the end.
- Failing fork test: `crates/zgx/tests/editor_wrapped_estimate.rs` (registered in
  tests/editor/main.rs): a 300x100 wrapped text area with a two-byte-per-char first line
  (estimated 3 rows, shaped 2) + 3 short lines, focused, caret at end, wrap turned on.
  Before: first line at -20 (scrolled 20) though the text fits exactly.

## Fix (fork, the owner: the editor draw in crates/zgx/src/widgets.rs)
- The draw's caret / reveal / clamp step now runs in a bounded loop (at most 4 passes): place the
  caret and scroll from the layout, then shape the band the draw shows (`lines_between(scroll - row,
  scroll + inner + row)`, the same band the selection reads), and place again from the scroll the
  draw entered with if shaping moved the total size, the caret or the asked-for place. The one-shot
  reads (`reveal_caret`, `reveal_at`, `reveal`) are taken once, before the loop. Short (non per-line)
  texts take one pass, as before.
- Fork commit `eac1fcf2a07ebf68cfdf968e42eded518d7b028e` "A focused draw places its caret from shaped
  line heights", pushed to origin/zeron-fork (rebased once over lane-f's 9542cc621). The rev also
  carries lane-f's 734835b6f and 9542cc621 (page scroll hand-on) into lane-a.
- Fork test: `crates/zgx/tests/editor_wrapped_estimate.rs` (+ registration in tests/editor/main.rs).
  Before the fix: `assertion left == right failed: the text fits: nothing scrolled, left: -20.0`.
  After: passes.
- Checks (fork worktree ~/Code/zgx/.maestro/worktree/lane-a): `cargo test -p zgx --test editor`
  184 passed (after rebase too); `--test compose --test text --test input` 106/121/140 passed;
  `cargo test -p zgx --lib editor` 14 passed; `cargo clippy -p zgx` no warnings.
- Rev bump: apps/zgx/Cargo.toml (13) and Cargo.lock (22) 94ed19e54... -> eac1fcf2a...
- Lane commit: `bd4715b91` on branch lane-a (only apps/zgx/Cargo.toml + Cargo.lock). Not merged.
- Lane build: `cargo build --locked --bin zeron-zgx` in the lane worktree's apps/zgx: OK.
  (Before it I ran `cargo clean -p zgx -p zgx-script -p zgx-desktop -p zgx-gpu -p zgx-3d
  -p zgx-components -p zgx-terminal` in apps/zgx/target: 9.2 GiB of stale old-rev zgx artifacts.)

## Verification (Dev 82 on the lane binary at the bumped rev)
- New chat page: 12/12 Tasks->Back round trips, first line at the box top every time
  (`/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/i5/repro.sh`). Before the fix the same script went bad from round 4.
- In a chat ("hello" sent, mock): 12/12 good in light, then 6/6 good in dark.
- Snapshots: caret at the end of the last line, nothing clipped.
- UI tests: `zgx test ui "composer"` with the new CLI: 88 passed, 0 failed.

## Shots (.maestro/topic/zgx-port/shots/lane-a/)
- 5-before-light.png (instrumented build, new chat page: first line gone, caret on an empty row)
- 5-before-dark.png (pid 37656, a chat: first two lines gone, caret two rows under the text)
- 5-after-light.png, 5-after-dark.png (a chat, after a round trip), 5-after-newchat-light.png

## New zgx CLI (from the fork worktree at eac1fcf2a)
- /private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli-lane-a5/bin/zgx

## Left / notes
- The per-line estimate itself (byte length x the advance of "0") is still rough; with the fix the
  draw no longer trusts it for anything it shows, so no change there.
- Dev 82 quit (pid 83528 and its engine). An old Dev engine (pid 96079 from my first run) had kept
  port 49882 and made later Devs "offline"; killed. Fork worktree ~/Code/zgx/.maestro/worktree/lane-a
  (branch lane-a-editor, == origin/zeron-fork at eac1fcf2a) and its 2 GB target are kept for the CLI.
- Scratch instrumented copy lives under scratchpad/i5/w (its target is in ~/.Trash/i5-scratch-target,
  ~13 GB of APFS clone blocks freed only when the Trash is emptied; the guard blocked deleting it).
