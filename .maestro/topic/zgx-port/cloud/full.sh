#!/bin/bash
# full.sh <tag>: both suites from apps/zgx, then compare
cd /home/user/zeron-zgx-port/apps/zgx
export ZIG=/opt/zig016/ziglang/zig
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
/opt/zgxcli/bin/zgx test ui > /tmp/cloud/$1-ui.log 2>&1
cargo test --no-fail-fast --tests > /tmp/cloud/$1-host.log 2>&1
/tmp/cloud/compare.sh /tmp/cloud/$1-ui.log /tmp/cloud/$1-host.log
