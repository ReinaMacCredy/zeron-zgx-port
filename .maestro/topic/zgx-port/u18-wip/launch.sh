#!/bin/bash
# launch.sh <ui dir> [extra env...] : Dev 64 on mock, scripts from <ui dir>
S=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad
ROOT=/Users/reinamaccredy/Code/zeron-fork
DEV=$ROOT/target/zgx-dev64
UI=$1; shift
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID ZERON_PROJECT_ROOT ZERON_IPC_TOKEN ZERON_IPC_TOKEN_FILE ZERON_RUN_SECRET
cd $ROOT/apps/zgx
REALHOME=$HOME
env HOME=$DEV/home ZERON_ZGX_SHELL_RUN_DIR=$REALHOME/.zeron/run ZERON_DEV_APP_NAME="Zeron Beta Dev 64" \
  ZERON_ZGX_ENGINE_PORT=49864 ZERON_ZGX_ENGINE_DATA=$DEV/data ZERON_ZGX_ENGINE_HOME=$DEV/home ZERON_ZGX_ENGINE_BIN=$DEV/zeron-engine \
  ZERON_ZGX_EDGE=http://127.0.0.1:9 ZERON_ZGX_NO_BROWSER=1 ZERON_ZGX_MOCK=1 ZERON_HARNESS=mock \
  ZERON_ZGX_UI=$UI ZERON_MOCK_DELAY_MS=20 "$@" \
  $ROOT/apps/zgx/target/release/zeron-zgx main --inspect > $DEV/launch.log 2>&1 &
disown
sleep 6
