#!/bin/bash
# quit.sh [RUN_DIR]: stop the Dev and engine launch.sh started (by pid, never pkill -f).
RUN=${1:-/tmp/cloud/dev}
[ -f $RUN/pids ] || { echo "no $RUN/pids"; exit 0; }
. $RUN/pids
kill $APP $ENGINE 2>/dev/null; sleep 1; kill -9 $APP $ENGINE 2>/dev/null; rm -f $RUN/pids; echo stopped
