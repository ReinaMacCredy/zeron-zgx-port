---
name: zeron-tab-strip-stable
description: "Titlebar session tabs switched from an activity strip (idle hidden) to PA1 stable tabs with auto-open; merged local main b7741c72 2026-09-26, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 3f3fd9b0-ed1e-49b6-b5e5-f897e4ec44bb
  modified: 2026-09-25T23:10:46.533Z
---

Reina chose PA1 on 2026-09-26 after an HTML comparison demo (`docs/research/tab-strip-logic/demo.html`, 4 models, 5 pain-point scenarios). Merged to local main as b7741c72 (branch commit 18675e13), not pushed.

Rules now: a tab stays until closed, idle tabs dim; a person-opened chat (no `created_by_chat_id`, no `sidechat_source_chat_id`) that starts a NEW run appends its tab; ANY chat entering AwaitingInput appends its tab; edges only, so a closed tab stays closed for the rest of that run. Tab menu has "Close idle tabs".

**Why:** the old activity strip made tabs vanish on leave, resurface mid-strip, never return after close, and drag lost hidden slots. Reina rejected auto-opening agent-spawned threads while they merely run (strip spam).

**How to apply:** edge detection lives in `Shell::auto_open_tab_ids` (tabs.rs) with its own `tab_status_prev` baseline, not `sound_prev`; first-seen chats older than `tab_watch_since` seed silently; a stale-lease Idle keeps the old baseline. `UiSettings.open_tabs_stable` gates a one-time prune of stored tabs to the old visible set: Reina had 64 stored ids vs 3 visible, so never drop that migration. Related: [[zeron-fork-fmt-and-test-gotchas]].
