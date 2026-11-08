#!/usr/bin/env bash
# A second, throwaway instance whose HOME is under target/zgx-dev62: Keep and Revert write app data
# (template-trust, script-state) to $HOME/Library/Application Support/zeron-zgx, which Dev 60/61/62 share.
exec env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID -u ZERON_PROJECT_ROOT -u ZERON_IPC_TOKEN -u ZERON_IPC_TOKEN_FILE -u ZERON_RUN_SECRET \
  HOME=/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/keep/home ZERON_DEV_APP_NAME="U7 keep lab" ZERON_DEV_ROOT=/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/keep ZERON_DEV_BUNDLE_ID=sh.zeron.app.dev92 ZERON_DEV_IPC_PORT=49892 ZERON_HARNESS=mock \
  ZERON_ZGX_ENGINE_PORT=49892 ZERON_ZGX_ENGINE_DATA=/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/keep/data ZERON_ZGX_ENGINE_HOME=/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/keep/home ZERON_ZGX_ENGINE_BIN=/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/zeron-engine \
  ZERON_ZGX_EDGE=http://127.0.0.1:9 ZERON_ZGX_NO_BROWSER=1 ZERON_ZGX_MOCK=1 ZERON_MOCK_DELAY_MS=300 \
  /Users/reinamaccredy/Code/zeron-fork/apps/zgx/target/release/zeron-zgx main --inspect
