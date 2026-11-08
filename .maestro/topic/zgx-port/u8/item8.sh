#!/usr/bin/env bash
cd /Users/reinamaccredy/Code/zeron-fork
OUT=.maestro/topic/zgx-port/u8/item8-${1:-base}
mkdir -p "$OUT"
git rev-parse HEAD > "$OUT/head.txt"; git status --short > "$OUT/status.txt"
scripts/gc-target.sh > "$OUT/gc.log" 2>&1
run() { name=$1; shift; echo "== $name: $*"; "$@" > "$OUT/$name.log" 2>&1; echo "exit $? $name"; }
run engine-device-hub cargo test -p zeron-engine --lib device_hub
run engine-antigravity cargo test -p zeron-engine --lib registry::antigravity
run harness-acp cargo test -p zeron-harness --test acp all_acp_harnesses_use_project_scoped_session_command_updates
run harness-claude cargo test -p zeron-harness --test claude shared_skill_colliding_with_builtin_keeps_file_delivery
run mobile cargo test -p zeron-mobile whats_new_has_features
run allfeatures-examples cargo build --workspace --all-features --examples
