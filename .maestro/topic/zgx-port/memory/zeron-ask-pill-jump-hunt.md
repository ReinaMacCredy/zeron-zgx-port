---
name: zeron-ask-pill-jump-hunt
description: "2026-10-04 Reina reported answering an ask-pill question jumps to the asking thread; 5 Dev-bundle repros (mock, real Claude, parked asker, canvas, fresh Working chat) never jumped; instrumented branch fix/ask-pill-stay + Dev 43 lab left waiting; ruled-out paths listed"
metadata:
  node_type: memory
  type: project
  originSessionId: 3df642f3-b563-4c6c-8616-d10a109c8fef
  modified: 2026-10-03T23:29:27.165Z
---

Reina (2026-10-04, ~22:42Z prod) said answering a cross-thread question from the ask pill (see [[zeron-ask-pill]]) switched the view to the asking thread. Not reproduced.

Ruled out by code + repro: ask_finish/respond_input (no OpenChat, no select), JumpSession (keymap is mod-1..9, no bare digits), tab auto-open (appends only), appshot Automatic target (no capture artifact at that time; interaction tracks selected chat), notifications/status menu (user-click only), apply_nav (titlebar arrows only), split focus button, gpui keyboard-activation (exact is_focused; tray has no on_click), computer-use audit (no actions 22:20-22:50Z).

Lab recipe that worked: headless engine on 27794 from the worktree build (`/tmp/zeron-jump-lab/lab.sh start|seed|run <chat> <prompt>|sessions`), Dev bundle UI attaches by setting LSEnvironment `ZERON_IPC_PORT=27794` (not ZERON_DEV_IPC_PORT, which does not exist). Real Claude AskUserQuestion with two questions renders as a 2-page tray. Instrumentation: `tracing::info!(target: "jumpdbg", bt = Backtrace::force_capture())` in AppState::select_chat and Shell::open_chat; read `<data>/logs/zeron-headed.log`.

Reina's own clicks in Dev 43 did not jump either. Permanent diagnostic merged to local main a92a1ed3 (commit aab0d22d, not pushed): `#[track_caller]` on AppState::select_chat and Shell::open_chat/select_existing_chat/navigate_to, logged at info under target `chat_selection` with from/to/caller file:line (survives the release `strip = "symbols"`; Backtrace does not). On recurrence: `rg chat_selection ~/.zeron/logs/zeron-headed.log`.

**Why:** the next attempt should start from the untested conditions (real mouse/keyboard on prod, other threads parked, split/child pane) instead of re-reading the pill.
**How to apply:** if it recurs, get a backtrace from an instrumented build before editing ask_pill.rs.
