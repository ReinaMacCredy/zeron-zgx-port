#!/bin/bash
# usage: gpui-at.sh <label> ; snapshots the dialog at 4 scroll positions
Z=/Users/reinamaccredy/Code/zeron-fork/target/debug/zeron
S=/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/raw
mkdir -p $S
T="Zeron Dev 77"
$Z app scroll '{"x":750,"y":450,"dy":5000}' --target "$T" >/dev/null
for pos in 0 1 2 3; do
  $Z app snapshot '{}' --target "$T" --path $S/gpui-$1-s$pos.png >/dev/null
  $Z app scroll '{"x":750,"y":450,"dy":-420}' --target "$T" >/dev/null
done
