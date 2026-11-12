#!/bin/bash
# usage: zgx-shots.sh <label> [ids...]: scroll each visual into the dialog's view and snapshot it, printing the dialog clock
Z=/Users/reinamaccredy/Code/zeron-fork/target/debug/zeron
S=/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/raw
T="Beta Dev 74"
label=$1; shift
ids=${@:-answer-pill keep-awake compaction-morph swipe-dot tab-drag}
SC=$($Z app tree --target "$T" | awk '/dialog "What.s new"/{f=1} f && / scroll /{print $1; exit}')
for id in $ids; do
  y=$($Z app node "{\"node\":\"#whats-new-visual-$id\"}" --target "$T" | awk '/^box:/{split($2,a,","); print a[2]}')
  $Z app scroll "{\"node\":\"$SC\",\"dy\":$((y - 300))}" --target "$T" >/dev/null
  c=$($Z app state '{"json":true}' --target "$T" | rg 'whats_new_dialog_clock' | rg -o '[0-9.]+,?$' | tr -d ,)
  $Z app snapshot "{\"node\":\"#whats-new-visual-$id\"}" --target "$T" --path $S/zgx-$label-$id.png >/dev/null && echo "$id clock=$c"
done
