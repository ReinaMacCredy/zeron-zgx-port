---
name: zeron-upstream-integration-v02105
description: "v0.2.105 (Codex voice) LANDED on local main by fast-forward to 4aa3cfdc 2026-10-07 (not pushed); voice on RunSetup, orchestrators hidden via is_top_level + is_person_opened; /Applications rebuilt from it"
metadata:
  node_type: memory
  type: project
  originSessionId: 9fefca86-3cfb-43ea-9ff6-5c21c58d3060
  modified: 2026-10-07T12:18:13.615Z
---

Worktree `.maestro/worktree/integrate-v0105`, branch `integrate/v0.2.105`, cut from main e17efe97, merged origin/main 9e83ceea (v0.2.105) as 18fdc1da on 2026-10-07. The gate first refused on main's uncommitted `.gitignore` (upstream appends `/scripts/**/__pycache__/` at the same spot); landed later on Reina's request, see below. Not pushed.

Upstream content: Codex realtime voice (crates audio/orb/veil/voice-media/voice-session, engine voice + rpc voice_chat/voice_remote, ui voice stage, iOS voice + Live Activity).

Trades:
1. Voice rides the fork's `RunSetup::new`: a realtime channel only for Codex in `RunMode::Turn`; `RunHandle {voice, voice_active}`. Idle start (`dispatch_inner(.., idle)`) sets status Idle and skips user message, note_message, titles.
2. Codex driver: `run_with_mode(request, controls, one_shot, idle)`; `spawn_app_server` canonicalizes via `plain_executable` and `AppServer` carries `executable` for the voice helper; the fork's turn `Anchor` emission stays inside `if !idle`.
3. `Chat::is_top_level` = `delegated_by().is_none() && !is_orchestrator_chat` (upstream used parent_chat_id). `is_person_opened` also excludes orchestrators, which covers notifications, palette, tabs, client list. Archived lists keep the fork rule (all archived) minus orchestrators.
4. Orchestrator-created chats get no `created_by_chat_id`: filtered in rpc `CreateChat` and in `DocHost::create_thread`.
5. Upstream `crates/mcp/src/tools.rs` stays deleted; its two changes (orchestrator filter, full-id reply text) are covered by item 4 and the fork's `thread_message_prompt`, which already uses full ids. `set_ipc_port` dropped for the fork's `set_tool_server_port`; `zeron-mcp` stays out of engine deps.
6. Footer: voice trigger sits before the PR trigger, gap 4. Escape closes the voice stage first.

Compile-fix commit a4e5f402 on top (voice_stage ChatConfig permission_mode, prepare blur level 0, shell imports, probe realtime). Gotcha: `cargo check ... | sort -u | head` hid the errors under 200+ warnings; always filter with `rg error` and use `--all-targets`.

Test fix 4aa3cfdc: upstream Codex voice fixtures set `RunRequest.mcp`; the fork injects via `RunControls.tool_server`, so the tests set that. Tests 2026-10-07: ui lib 2471 ok; failures all base (proven or known): harness acp project_scoped, codex approvals x2, executable version_probe (load), opencode stalled_prompt; engine computer_run withdrew, e2e generated_image, workspace_sync x2, and NEW base-red `workspace_files` projectless_files_use_the_chat_directory + workspace_file_rpcs_list_search_read_write_and_watch (baseline watch timeout, reproduced at e17efe97).

Packaging: `dist/macos/voice.entitlements` is used only by the ad-hoc path; the signed path still uses Dictation.entitlements (audio-input). `package-voice-runtime.py` exists but package-macos.sh does not call it. Recipe otherwise as [[zeron-upstream-integration-v02104]].

Landed 2026-10-07 on Reina's request: main fast-forwarded to 4aa3cfdc; her 4 uncommitted .gitignore lines (/.maestro/, /docs/**/*.html, /tmp/, /.mcp.json) re-applied uncommitted under upstream's line (backup /tmp/gitignore.local-20261007*). Worktree + branch removed. Installed: package-macos.sh from the worktree with CODESIGN_IDENTITY Apple Development G7APTPBM8W (release target APFS-cloned from main via `cp -c -R`), staged at ~/.zeron/app-staging/Zeron-0.2.105.app, swapped by /tmp/zeron-tools/swap-relaunch-v0105.sh launched detached (python start_new_session; no setsid on this Mac). Result in /tmp/zeron-relaunch.log. A quit confirmation dialog cancels the swap (18:24 attempt failed with -128).

**How to apply:** the next integration starts from main and reuses these seams.
