#!/bin/bash
ROOT=/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch
DEV_ROOT=$ROOT/target/zgx-dev74
cp -c "$ROOT/apps/zgx/target/release/zeron-zgx" "$DEV_ROOT/zeron-zgx"
exec env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID -u ZERON_PROJECT_ROOT -u ZERON_IPC_TOKEN -u ZERON_IPC_TOKEN_FILE -u ZERON_RUN_SECRET \
  HOME="$DEV_ROOT/home" ZERON_ZGX_SHELL_RUN_DIR="$HOME/.zeron/run" ZERON_DEV_APP_NAME="Zeron Beta Dev 74" \
  ZERON_ZGX_ENGINE_PORT=49874 ZERON_ZGX_ENGINE_DATA="$DEV_ROOT/data" ZERON_ZGX_ENGINE_HOME="$DEV_ROOT/home" \
  ZERON_ZGX_ENGINE_BIN="$DEV_ROOT/zeron-engine" ZERON_ZGX_EDGE=http://127.0.0.1:9 ZERON_ZGX_NO_BROWSER=1 \
  ZERON_HARNESS=mock ZERON_MOCK_SCRIPT=$(dirname "$0")/pill.json ZERON_ZGX_MOCK=1 ZERON_MOCK_DELAY_MS=300 \
  "$DEV_ROOT/zeron-zgx" main --inspect
