#!/usr/bin/env bash
cd /Users/reinamaccredy/Code/zeron-fork
. .maestro/topic/zgx-port/u8/lab/env.sh
OUT=.maestro/topic/zgx-port/u8/item8-final; mkdir -p $OUT
scripts/gc-target.sh > $OUT/gc.log 2>&1
run() { name=$1; shift; "$@" > "$OUT/$name.log" 2>&1; echo "exit $? $name"; }
# named failures, in this shell's env (it inherits the real engine's ZERON_*), as the base run did
run engine-device-hub cargo test -p zeron-engine --lib device_hub
run engine-registry cargo test -p zeron-engine --lib registry::
run harness-acp cargo test -p zeron-harness --test acp all_acp_harnesses_use_project_scoped_session_command_updates
run harness-claude cargo test -p zeron-harness --test claude shared_skill_colliding_with_builtin_keeps_file_delivery
run mobile cargo test -p zeron-mobile whats_new_has_features
# changed surfaces, clean env
run proto clean cargo test -p zeron-proto computer
run doc clean cargo test -p zeron-doc
run mcp clean cargo test -p zeron-mcp ui_driver
run engine-js clean cargo test -p zeron-engine --lib computer::js_tool
run engine-rpc clean cargo test -p zeron-engine --lib rpc::
run harness-whole-acp clean cargo test -p zeron-harness --test acp
run harness-whole-claude clean cargo test -p zeron-harness --test claude
run ui-settings clean cargo test -p zeron-ui --lib settings:: -- --test-threads=1
run ui-transcript-computer clean cargo test -p zeron-ui --lib computer -- --test-threads=1
run examples clean cargo build --workspace --all-features --examples
