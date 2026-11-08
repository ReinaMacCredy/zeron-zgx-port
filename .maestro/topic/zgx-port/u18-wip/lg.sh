#!/bin/bash
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
cd /Users/reinamaccredy/Code/zeron-fork
ZERON_DEV_ROOT=$PWD/target/macos-dev72 ZERON_DEV_APP_NAME="Zeron Dev 72" ZERON_DEV_BUNDLE_ID=sh.zeron.app.dev72 ZERON_DEV_IPC_PORT=49872 target/debug/zeron app launch --mock --n 72 2>&1 | tail -4
