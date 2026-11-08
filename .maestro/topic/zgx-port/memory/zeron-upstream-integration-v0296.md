---
name: zeron-upstream-integration-v0296
description: "v0.2.96+ upstream merge (2026-09-28) on integrate/v0.2.96 2c9c8d4e, built on integrate/v0.2.94 + local main; gate refused again (dirty pbxproj + subagent.rs); desktop auto-update made opt-in (3c6f0817); resolution trades"
metadata:
  node_type: memory
  type: project
  originSessionId: ae27cee1-49c1-461f-9a4b-5fbda35c0c61
  modified: 2026-09-28T02:39:22.336Z
---

origin/main f739b5de (v0.2.96+8) merged in `.maestro/worktree/integrate-v0296`: branch cut from integrate/v0.2.94 (656a93f7), local main merged in (9af1b680, switcher doc + render hook both kept), then origin (2c9c8d4e). Supersedes integrate/v0.2.94 and v0.2.92 (both ancestors). NOT on main, not pushed: gate step 1 refused on the same two dirty main-checkout files as before (apps/ios/Zeron.xcodeproj/project.pbxproj differs from branch; crates/harness/src/acp/subagent.rs byte-identical).

Trades: queued rows check upstream missing_row_attachments first, then fork computer gate/thread framing, and pass the resolved `attachments` (not item.attachments) to steer_with and the request. Pickers: fork has no harness_locked; `harness_is_committed` (chat bound AND not side_chat_harness_editable) gates browse/pick_foreign_model, so upstream #590 unsaved side chats pick harness locally; upstream tests renamed to it, rail len==1 assert dropped. Upstream parent_chat_id -> fork created_by_chat_id (composer completion params + test JSON). zeron_update::relaunch_app_after_exit is now relaunch_after_exit("/usr/bin/open", bundle). app_update init + install_on_quit go in the fork's post-drafts boot block in lib.rs.

Upstream #595 made /Applications .app builds background-download and install-on-quit any newer upstream release; Reina chose opt-in, so 3c6f0817 makes desktop_auto_update_enabled() delegate to auto_update_enabled() (ZERON_AUTO_UPDATE=1 only). Re-apply if upstream touches it again.

Checks: cargo check --workspace --all-targets clean; zeron-ui lib 1714/0; engine lib 1 known base failure (long_command_survives_delayed_shell_startup); e2e 1 known (generated_image_is_materialized); queued_attachments 2/2; zeron-client and zeron-update green; iOS sim xcodebuild (CODE_SIGNING_ALLOWED=NO) succeeded with regenerated zeron_core.swift. Upstream #589 adds Zeron.entitlements with aps-environment and CODE_SIGN_ENTITLEMENTS in pbxproj; a Personal Team device build likely rejects it (unverified).

Installed to /Applications 2026-09-28 from 3c6f0817: scripts/package-macos.sh without CODESIGN_IDENTITY (its identity path adds hardened runtime; the installed app has flags=0x0), then codesign --force --sign "Apple Development: reina.maccredy@outlook.com (G7APTPBM8W)" the cua-driver (--identifier sh.zeron.cua-driver) and the bundle; /tmp/zeron-tools/swap-relaunch.sh quits, backs up to ~/.zeron/app-backups, ditto-installs, reopens (log /tmp/zeron-relaunch.log).

**Why:** the next merge starts from this branch and hits the same seams.
**How to apply:** land or rebase integrate/v0.2.96 first; regenerate zeron_core.swift instead of hand-merging (see [[zeron-upstream-integration-v0294]] for the rustup PATH recipe).
