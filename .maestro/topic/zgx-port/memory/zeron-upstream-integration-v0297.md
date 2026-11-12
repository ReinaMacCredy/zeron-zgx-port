---
name: zeron-upstream-integration-v0297
description: integrate/v0.2.97 ffd846e9 (2026-09-29) = integrate/v0.2.96 + local main 4bb65b34 + origin 50cf9e97; supersedes v0.2.96 branch; gate refused a fourth time on dirty pbxproj + subagent.rs; two semantic seams
metadata:
  node_type: memory
  type: project
  originSessionId: a35d1077-0931-4f46-9b4e-5c92de7ab83c
  modified: 2026-09-28T22:38:02.424Z
---

Worktree `.maestro/worktree/integrate-v0297`, branch cut from integrate/v0.2.96 (3c6f0817), merged local main (c5b1e43d, clean), then origin/main v0.2.97+2 (b316acc1, clean), then fix ffd846e9. Not on main, not pushed.

Semantic seams (compile-only, no textual conflict): main's computer-use-ux added `UserInputKind::Consent { tool, params }` and `UserInputKind::Foreground`, which upstream's crates/client and crates/mobile (iOS Rust core) did not know; client matches now use `_ =>` like crates/ui/src/computer/cards.rs. Main's status_menu::drive called `open_notified_chat`, which the integrate side renamed to `open_notification_target` (takes a chat id or notify::AGENT_UPDATES_TARGET).

Checks: cargo check --workspace --all-targets clean; zeron-ui lib 1780/0; client/mobile/proto/update green. `auth::tests::refresh_is_single_flight_and_reported` in zeron-client fails when run alongside the UI suite (load flake), passes alone 3/3.

Gate step 1 refused: main checkout still has apps/ios/Zeron.xcodeproj/project.pbxproj (differs from branch, 91+/103-) and crates/harness/src/acp/subagent.rs (byte-identical to branch) modified. integrate-v0296 worktree also holds someone's uncommitted PLUS -> CHAT_ROUND_LINE icon edit in files/sections.rs and shell/tabs.rs.

Installed to /Applications 2026-09-29 from ffd846e9 (0.2.97) with the v0.2.96 recipe; engine lib 1609/0 at that commit. This Claude session is a child of /Applications Zeron, so swap-relaunch.sh was started under python os.setsid() to survive the quit.

**Why:** the next merge starts here; the dirty-checkout blocker recurs until Reina decides those two files.
**How to apply:** land integrate/v0.2.97 once the main checkout is clean; see [[zeron-upstream-integration-v0296]] for the install/signing recipe.
