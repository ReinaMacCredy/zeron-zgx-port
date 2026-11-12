#!/bin/bash
# usage: zgx-burst.sh <label> <id> <n>: n snapshots of one visual, each named by the dialog clock read before it
Z=/Users/reinamaccredy/Code/zeron-fork/target/debug/zeron
S=/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/raw
T="Beta Dev 74"
SC=$($Z app tree --target "$T" | awk '/dialog "What.s new"/{f=1} f && / scroll /{print $1; exit}')
y=$($Z app node "{\"node\":\"#whats-new-visual-$2\"}" --target "$T" | awk '/^box:/{split($2,a,","); print a[2]}')
$Z app scroll "{\"node\":\"$SC\",\"dy\":$((y - 300))}" --target "$T" >/dev/null
clock() { $Z app state '{"json":true}' --target "$T" | rg 'whats_new_dialog_clock' | rg -o '[0-9.]+,?$' | tr -d , | cut -d. -f1; }
for i in $(seq 1 $3); do
  a=$(clock)
  $Z app snapshot "{\"node\":\"#whats-new-visual-$2\"}" --target "$T" --path $S/tmp.png >/dev/null
  b=$(clock)
  mv $S/tmp.png $S/zgx-$1-$2-c$a-$b.png
  sleep 0.$((RANDOM % 9))
done
