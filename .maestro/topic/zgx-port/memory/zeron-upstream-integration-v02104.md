---
name: zeron-upstream-integration-v02104
description: "v0.2.104 upstream merge 32fe575f fast-forwarded onto local main 2026-10-06 (not pushed); ChipKind::Thread + accent-flow gate for / $ # tokens, compact picker tab strip with ModelRail::All for committed chats, repository-identity sidebar groups"
metadata:
  node_type: memory
  type: project
  originSessionId: 6163672d-9083-4ed0-b869-3cbb941efef8
  modified: 2026-10-06T12:17:25.561Z
---

Worktree `integrate-v0104` cut from main 86839f67, merged origin/main d5c1cdc1 (v0.2.104 + 5) as 32fe575f, fast-forwarded onto local main 2026-10-06. Not pushed.

Trades:
1. Upstream #775 made every reference a pill chip (`composer/chip.rs`, `ChipKind`, `SentMentionSpan {path, kind, attachment, upload}`). Fork's `SentMentionTarget` is gone; thread mentions are `ChipKind::Thread` (path = chat id). `ChipKind::in_accent_flow()` (Thread/Skill/Command) keeps the fork's accent text and no pill in the composer, transcript echo, and queue (`chip_text` filters them out). File, folder, and attachment refs use upstream pills. Flipping `/` `$` to upstream pills is a one-line change in `in_accent_flow` plus 3 tests (inline_reference_text..., rich_projection..., queue_rows_label_commands...).
2. Upstream #799 replaced the compact picker's provider page with a tab strip. The fork dropped its page; `show_compact_models` always uses `ModelRail::All`, so a committed chat browses every provider and foreign rows go through `pick_foreign_model`.
3. The @ popup order is Threads, then attachments, then files. `Composer::mention_item_count` sums all three.
4. Sidebar: `grouped_visible_order` takes a `project_group` closure (`sidebar_project_group`, repository identity). The fork rule "no ByProject header under a space filter" lives in both `sidebar_group_key` and the `ActiveChatRow` group.
5. `draft_store` persists `isFile` + `mention` for the new `StagedAttachment {content, mention}`.
6. Upstream retargeted `archive_pill_follows_a_still_pointer_down_the_list` to compact-only `chat-time-*`; the fork keeps `chat-*-corner` (sidebar_compact defaults off).

Known: `crates/engine/examples/mcp_standalone_smoke.rs` fails to compile on main since v0.2.102 (imports the deleted zeron_mcp). `device_panel::tests::a_failed_android_action_rereads_the_detail_and_keeps_its_error` is flaky (1 of 3 alone).

Installed: /Applications/Zeron.app rebuilt from 32fe575f on 2026-10-06 (package-macos.sh, then cua-driver and bundle signed with Apple Development G7APTPBM8W, `--options runtime` + Dictation.entitlements). The swap ran from a session hosted by that app, via /tmp/zeron-tools/swap-relaunch.sh detached with setsid; check /tmp/zeron-relaunch.log for the result.

**How to apply:** the next integration starts from main and reuses these seams plus [[zeron-upstream-integration-v02102]].
