#!/bin/bash
unset ZERON_APP ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
export ZERON_DATA_DIR=/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch/target/zgx-dev74/data
cd /Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch
exec env CARGO_TARGET_DIR=$PWD/target cargo run -q -p zeron-rpc --example rpc_probe -- ws://127.0.0.1:49874 "$@"
