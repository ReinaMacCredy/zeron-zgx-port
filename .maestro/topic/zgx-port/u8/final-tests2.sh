#!/usr/bin/env bash
cd /Users/reinamaccredy/Code/zeron-fork
. .maestro/topic/zgx-port/u8/lab/env.sh
OUT=.maestro/topic/zgx-port/u8/item8-final; mkdir -p $OUT
run() { name=$1; shift; "$@" > "$OUT/$name.log" 2>&1; echo "exit $? $name"; }
run mcp clean cargo test -p zeron-mcp ui_driver
run doc clean cargo test -p zeron-doc --lib
run engine-e2e clean cargo test -p zeron-engine --test e2e a_rejected_command
run mobile-computer clean cargo test -p zeron-mobile computer
run linux-mcp clean cargo check --target x86_64-unknown-linux-gnu -p zeron-mcp
scripts/gc-target.sh > $OUT/gc2.log 2>&1
run examples clean cargo build --workspace --all-features --examples
run build clean cargo build -p zeron
