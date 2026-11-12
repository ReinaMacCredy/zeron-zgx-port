#!/bin/bash
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
sub=$1; shift
exec /Users/reinamaccredy/Code/zeron-fork/target/debug/zeron app "$sub" --target "Zeron Beta Dev 64" "$@"
