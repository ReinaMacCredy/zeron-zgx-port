#!/bin/bash
# launch.sh [UI_DIR] [RUN_DIR]: a mock Dev under Xvfb :99 with an engine of its own
# (engmini, mock harness, port 27899, own data and home). Prints APP and ENGINE pids.
set -u
ZGX=/home/user/zeron-zgx-port/apps/zgx
UI=${1:-$ZGX/ui}
RUN=${2:-/tmp/cloud/dev}
PORT=${PORT:-27899}
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
pgrep -x Xvfb >/dev/null || { Xvfb :99 -screen 0 1600x1000x24 >/tmp/xvfb.log 2>&1 & sleep 1; }
mkdir -p $RUN/home/project $RUN/apphome $RUN/engine
[ -d $RUN/home/project/.git ] || (cd $RUN/home/project && git init -q -b main && printf '# Mock project\n' > README.md && git add -A && git -c user.name=m -c user.email=m@example.invalid commit -qm init)
CLEAN=(env -i PATH=$PATH LANG=C.UTF-8 USER=root TERM=xterm-256color XDG_RUNTIME_DIR=/tmp/xdg-$PORT)
mkdir -p /tmp/xdg-$PORT && chmod 700 /tmp/xdg-$PORT
"${CLEAN[@]}" HOME=$RUN/home RUST_LOG=info ZERON_DATA_DIR=$RUN/engine ZERON_IPC_PORT=$PORT ZERON_HARNESS=mock ZERON_WORKOS_CLIENT_ID= \
  /opt/engmini/target/debug/zeron-engine > $RUN/engine.log 2>&1 &
echo "ENGINE=$!" > $RUN/pids
for _ in $(seq 100); do [ -s $RUN/engine/ipc-token ] && break; sleep 0.1; done
[ -s $RUN/engine/ipc-token ] || { tail -5 $RUN/engine.log; echo "engine did not start"; exit 1; }
( cd $RUN && exec "${CLEAN[@]}" DISPLAY=:99 HOME=$RUN/apphome ZGX_CHECK=0 ZGX_RENDER_WHEN_COVERED=1 ZERON_ZGX_MOCK=1 \
  ZERON_ZGX_ENGINE_SPAWN=0 ZERON_ZGX_ENGINE_PORT=$PORT ZERON_ZGX_ENGINE_DATA=$RUN/engine ZERON_ZGX_UI=$UI \
  $ZGX/target/debug/zeron-zgx main --inspect > $RUN/app.log 2>&1 ) &
echo "APP=$!" >> $RUN/pids
cat $RUN/pids
