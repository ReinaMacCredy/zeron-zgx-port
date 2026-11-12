# Textarea theme colour report

## Cause
`TextEditor::set_text_style` (zgx `crates/zgx/src/widgets.rs`) handled a colour-only change (theme switch) by
recolouring only the editor's own `text` node and caret. A text area drawn a line at a time (multi-line text with
the `lines` hint, a long text, a highlighter, chips) shows each line in its own node in `CodeHint::line_nodes`,
coloured at draw time. Those were not touched, so they kept the old colour until the next draw (edit/focus).
Single-line plain text was fine (it shows in the `text` node). Fix: when line nodes are shown, the colour change
refreshes the editor (shaped lines reused through the LineCache, no reshaping).

## Fork
- ac61491756a54f72864971beaeb89896dbe29fa8 on origin/zeron-fork (fast-forward from 8d12a657e), pushed.
- Test: ui::editor_props::an_unfocused_text_area_s_text_follows_a_theme_switch (failed before: `lines`'s "two"
  kept Color(229,237,247) in zgx-light; passes after).
- zgx-script --test ui 418/0; zgx --test editor 183/0 (incl. colour-does-not-reshape), compose 106/0, text 140/0.

## Zeron main
- 6a67f814c on main (after a72093073 Merge branch 'live-pill'): rev 8d12a657e -> ac6149175 in apps/zgx/Cargo.toml
  (13) and Cargo.lock (22). Not pushed.
- `cargo build --bin zeron-zgx` green.

## App proof (Zeron Beta Dev 73, mock, never signed in; quit by pid 42648 + engine 49619)
Tasks page, task card notes with two plain lines, focus on the title (notes unfocused), appearance switched via
`zeron app set appearance`. Shots in .maestro/topic/zgx-port/shots/textarea-theme/:
1-dark-before.png, 2-dark-to-light-after.png, 3-light-to-dark-after.png. Notes follow both ways.

## Checks on main (6a67f814c)
- `zgx test ui` with a release CLI from ac6149175 built `--features i18n,inspect` (as the 8d12a657e CLI was):
  1557 passed, 0 failed. CLI: scratchpad/zgx-cli-theme-i18n/bin/zgx.
- A first run with a featureless CLI gave 1555/2: the two thousand-row tests expect "1,000" (i18n number
  formatting); both pass on the featured CLI, so not related to the fix.
- Fork worktrees theme-color and theme-cli removed; branch theme-color deleted (it is origin/zeron-fork).
