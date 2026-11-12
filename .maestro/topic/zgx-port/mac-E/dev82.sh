#!/bin/bash
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
cd /Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/mac-stretch
export CARGO_TARGET_DIR=$PWD/target
mkdir -p target/macos-dev82/data
[ -f target/macos-dev82/data/ui-settings.json ] || echo '{"onboardingCompleted": true}' > target/macos-dev82/data/ui-settings.json
export ZERON_DEV_ROOT=target/macos-dev82 ZERON_DEV_APP_NAME="Zeron Dev 82" ZERON_DEV_BUNDLE_ID=sh.zeron.app.dev82 ZERON_DEV_IPC_PORT=49882
export ZERON_HARNESS=mock ZERON_EDGE_URL=http://127.0.0.1:9 ZERON_MOCK_SCRIPT=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/laneE/pill.json
exec scripts/run-macos-dev.sh
