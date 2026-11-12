#!/bin/bash
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
exec /Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch/target/debug/zeron app "$@" --target "Zeron Dev 82"
