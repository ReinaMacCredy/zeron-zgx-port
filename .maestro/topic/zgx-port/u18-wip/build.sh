#!/bin/bash
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
export ZIG=/opt/homebrew/opt/zig@0.16/bin/zig
cd /Users/reinamaccredy/Code/zeron-fork/apps/zgx && cargo build --release 2>&1 | rg '^error|Finished|-->' | head -12 | cut -c1-150
