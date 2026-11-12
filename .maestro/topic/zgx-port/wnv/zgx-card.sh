#!/bin/bash
# usage: zgx-card.sh <label> <n>: n snapshots of the What's New card, each named by the card clock around it
Z=/Users/reinamaccredy/Code/zeron-fork/target/debug/zeron
S=/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/raw
T="Beta Dev 74"
clock() { $Z app state '{"json":true}' --target "$T" | rg 'whats_new_card_clock' | rg -o '[0-9.]+,?$' | tr -d , | cut -d. -f1; }
for i in $(seq 1 $2); do
  a=$(clock); $Z app snapshot '{"node":"#whats-new-card"}' --target "$T" --path $S/tmp.png >/dev/null; b=$(clock)
  mv $S/tmp.png $S/zgx-$1-card-c$a-$b.png; sleep 0.$((RANDOM % 9))
done
