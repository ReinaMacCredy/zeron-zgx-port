#!/bin/zsh
cd /Users/reinamaccredy/Code/zeron-fork
source .maestro/topic/zgx-port/u8/lab/env.sh
O=.maestro/topic/zgx-port/u8/item8-final
clean cargo check -p zeron-doc -p zeron-mcp -p zeron-proto -p zeron-ui > $O/check-after-comments.log 2>&1; echo "root check exit $?"
(cd apps/zgx && ZIG=/opt/homebrew/opt/zig@0.16/bin/zig clean cargo check -p zeron-zgx) > $O/zgx-check-after-comments.log 2>&1; echo "zgx check exit $?"
tail -1 $O/check-after-comments.log | cut -c1-120; tail -1 $O/zgx-check-after-comments.log | cut -c1-120
