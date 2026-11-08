#!/bin/zsh
cd /Users/reinamaccredy/Code/zeron-fork
source .maestro/topic/zgx-port/u8/lab/env.sh
scripts/gc-target.sh >/dev/null 2>&1
clean cargo build --workspace --all-features --examples --keep-going > .maestro/topic/zgx-port/u8/item8-final/examples-after.log 2>&1
echo "exit $?"
rg -c "^error" .maestro/topic/zgx-port/u8/item8-final/examples-after.log
rg "^error|^ +--> crates/ui/examples" .maestro/topic/zgx-port/u8/item8-final/examples-after.log | cut -c1-130 | head -40
