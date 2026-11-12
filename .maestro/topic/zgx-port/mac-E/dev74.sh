#!/bin/bash
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
cd /Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch
export CARGO_TARGET_DIR=$PWD/target ZIG=/opt/homebrew/opt/zig@0.16/bin/zig
export ZERON_MOCK_SCRIPT=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/laneE/pill.json
exec target/debug/zeron app launch --zgx --mock --n 74
