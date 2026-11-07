---
name: zeron-zgx-beta-lab
description: "How to build, package and prove Zeron Beta (apps/zgx) without touching the real engine; lab launcher, inspect commands, undelivered first send, 256 fds from launchd"
metadata:
  node_type: memory
  type: reference
  originSessionId: b9c87aed-20f1-4ca1-9ddf-1a0757feccdb
  modified: 2026-11-05T05:21:20.385Z
---

zgx is its own workspace in `apps/zgx`, target `apps/zgx/target`. Do not rustfmt its files.

- Build: `cd apps/zgx && ZIG=/opt/homebrew/opt/zig@0.16/bin/zig cargo build --release` (add `--features beta` and `ZERON_BETA_VERSION=0.2.132-beta.1`). A release beta ignores dev switches and args; a debug beta reads `ZGX_INSPECT_SOCKET=1`.
- Package: `env -u ZERON_* BETA_VERSION=... ZGX_BETA_DMG=0 ZGX_BETA_ENGINE=$PWD/target/debug/zeron-engine ZGX_BETA_ZGX_BIN=<release bin> scripts/package-zgx-beta.sh`. Output `target/package-beta/Zeron Beta.app`, bundle `sh.zeron.app.zgx`.
- Launch only against a Dev engine: `open -n -W --env ZERON_DATA_DIR=<dev data> --env ZERON_IPC_PORT=<dev port> --env HOME=<lab home> ...`. Prove with `lsof` that only that port is used. Never 27654 or `~/.zeron`.
- Preferred lab since 2026-11-05: `zeron app launch --zgx --mock`, then `zeron app tree|click|type|key|snapshot --target "Zeron Beta Dev"`, on its own engine under `target/zgx-dev<N>`. Add a project with Add a project, Enter, type the path, cmd+Enter; the repo needs a commit.
- Lab: `.maestro/topic/integrate-v02136/tools/zgx-lab.sh [screen]` (port 27881, mock). Inspect with `target/zgx-lab/tool/bin/zgx inspect tree|click|type|key|set|state|windows|errors|snapshot`. Luau tests: `zgx test ui <test name>` from `apps/zgx`; "0 passed" means the filter matched nothing. Luau messages need both `ui/locales/en.json` and `zh-Hans.json`.
- zgx inspect snapshots render on a locked Mac; gpui Dev bundles draw no frames then.

Gotchas already fixed once, in case they return:
- launchd starts apps at 256 open files and zgx holds one fd per script, about 730: "Too many open files". `raise_open_files` in `main.rs`.
- First send of a new chat stuck on Sending: the composer defaults to a new worktree, an empty repo is refused at drain, and the wire does not report it. The lab repo needs a commit. `expect_delivery` shows "Not delivered" after 120 s.
- `open` drops the environment, so the Lab row passes `ZERON_DATA_DIR` and `ZERON_IPC_PORT` via `open --env`.

Side chats in zgx sit behind `chat_lanes_enabled=false`, off upstream. Related: [[zeron-upstream-integration-v02136]].
