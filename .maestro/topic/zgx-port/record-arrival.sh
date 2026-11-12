#!/usr/bin/env bash
# Fresh zgx Dev 81 each run, so the "moved from gpui" arrival plays again. Mock engine, dead edge, no drafts carried.
set -euo pipefail
ROOT="$HOME/Code/zeron-fork"
R="$ROOT/target/zgx-rec/$(date +%s)"
mkdir -p "$R/data" "$R/home"
cp "$HOME/.zeron/ui-settings.json" "$R/data/"
cp -R "$ROOT/.maestro/topic/zgx-port/rec-seed/profiles" "$R/data/"
cp -c "$ROOT/target/debug/zeron-engine" "$R/zeron-engine"
exec env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT \
  -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID \
  -u ZERON_IPC_TOKEN -u ZERON_IPC_TOKEN_FILE -u ZERON_RUN_SECRET \
  HOME="$R/home" ZERON_ZGX_SHELL_RUN_DIR="$HOME/.zeron/run" \
  ZERON_DEV_APP_NAME="Zeron Dev 81" \
  ZERON_ZGX_ENGINE_PORT=49881 \
  ZERON_ZGX_ENGINE_DATA="$R/data" \
  ZERON_ZGX_ENGINE_HOME="$R/home" \
  ZERON_ZGX_ENGINE_BIN="$R/zeron-engine" \
  ZERON_ZGX_EDGE=http://127.0.0.1:9 \
  ZERON_ZGX_NO_BROWSER=1 \
  ZERON_ZGX_MOCK=1 ZERON_MOCK_DELAY_MS=300 \
  ZERON_ZGX_MIGRATE=1 \
  "$ROOT/apps/zgx/target/debug/zeron-zgx" main --inspect
