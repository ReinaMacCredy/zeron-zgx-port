---
name: zeron-review-button
description: "Composer Review chip runs a fresh reviewer child; local main f0e56b68, stop/retry 1c76f63f, own Settings > Code review section 5318b479, review fixes 68e9c4e0, thinking cd8b0b1d, commit+agent tool 453ce740 (2026-10-14), not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 7ebf6185-ccf4-4ea5-833f-5c5a83eaa40c
  modified: 2026-10-13T15:38:10.588Z
---

Review button (bundle .maestro/bundle/review-button, decisions .maestro/topic/review-button/DECISIONS.md) merged to local main as f0e56b68 on 2026-10-13, not pushed. /Applications/Zeron.app rebuilt from it the same day (package-macos.sh, staging ~/.zeron/app-staging/Zeron-0.2.112-f0e56b68.app, /tmp/zeron-tools/swap-relaunch-f0e56b68.sh, result in /tmp/zeron-relaunch.log).

Shape: split chip next to attach (scope menu Uncommitted/Branch/Latest turn + Reviewer rows with harness marks and a hover model submenu built on popover::HoverIntent like the shell Copy submenu); status rides the subagent pill/roster; findings render as inline cards in Changes (review::CARD_PREFIX ids, Fix stages a ReviewComment, Dismiss drops it); Settings > Code review (its own section under Agent profiles) holds the default; composer "N comments" badge opens a click popover with per-comment remove + Clear all (tooltips cannot host buttons).

Reina's design picks 2026-10-13: card A (neutral bg, severity bar + dot, bold title, muted body), Risk is muted red never yellow, popover B for staged comments, hover submenu A for models.

**Why:** comment card heights are guessed (comments::card_height), so bodies are capped at CARD_BODY_MAX_WIDTH 480 with CARD_WRAP_COLUMNS 74 to stop empty space on wide panes.

**How to apply:** the hover submenu and comments popover were never seen open in a proof (background CU cannot hover); ask Reina or drive a key window. The correctness review agent stalled and never reported; a fresh review of main is still owed. Dev bundle mock reply must be written with plistlib, PlistBuddy strips JSON quotes.

Follow-up 2026-10-14 (fix/review-stopped, ff local main 1c76f63f, not pushed): a cancelled/interrupted reviewer is RunStatus::Stopped (review::read_outcome, unit-tested) shown as dashed "Review again" and pill "stopped"; the busy chip stops only the reviewer (hover shows Stop review, click proven, hover not); "Couldn't read findings" re-runs on click; a reviewer change applies to the next run and the chip names it ("Review again · Claude Code"); the Code reviewer card moved from General to Agent profiles under the profile list (Reina). Decisions 10-14 in DECISIONS.md. The Mock harness delay applies per step, so ZERON_MOCK_DELAY_MS 45000 keeps a run going for minutes. Open: the agents pill aggregates two stopped children as "2 Completed".

Settings placement 2026-10-14: Reina rejected both General and the Agent profiles page; the default lives on its own Settings section "Code review" (SettingsSection::CodeReview, slug code-review, CodeReviewPage in settings/code_review.rs) right under Agent profiles, Reviewer select with harness marks + Model row, merged ff local main 5318b479.

Review round 2026-10-14: two Opus reviewers (correctness 14 findings, regression 4) filed under .maestro/topic/review-button/; disposition in review-disposition.md. Fixes ff local main 68e9c4e0 (pill Stopped e43bd6f9 + fixes). Left open by design: restart restores dismissed/fixed findings (C7), reviewer runs with the owner's permissions and tools (C14), a review counts against the delegated-children limit (R4). Comment cards in lists now size themselves; comments::card_height_at(body, width) is only for the fold tween and the editor overlay.

Thinking 2026-10-14 (ff local main cd8b0b1d, not pushed): ReviewerChoice::Harness carries reasoning; Settings > Code review Thinking row and a Thinking slider at the foot of the model submenu, both via pickers::LevelSlider (pickers/level_slider.rs) which draws the model picker's glass_track or stepped_track per compact_effort_slider. Root cause of "picked Claude, still Codex": a press in the model submenu fell outside the menu card, so on_mouse_down_out closed the menu before the pick landed (guarded by model_bounds like the shell Copy submenu); Auto on a Claude chat picks Codex by design.

Commit + agent tool 2026-10-14 (local main merge 453ce740, not pushed): the engine owns review launch (StartReview RPC in engine/src/rpc.rs, logic in engine/src/review.rs: ReviewScope incl. Commit, ReviewerChoice, ReviewSettings, prompt, resolve_reviewer, default_base_ref) and review settings (Get/SetReviewSettings in harness-prefs.json `review`, adopted once from ui-settings.json reviewReviewer/reviewInstructions). UI launch_review and the zeron mcp tool review_changes (wake always) both call StartReview; the chip adopts a newer reviewer child (agent-started) and follows its scope. Scope menu has a Commit hover submenu (LIST_GIT_HISTORY, filter input); client_request_id carries the sha as zeron-review:commit:<nonce>:<sha>. Proven in a Dev bundle: migration, commit pick + review, agent tool via `zeron mcp --chat chat-lab --port 49832` stdio, wake, adoption. Known flakes on main: thread_tools an_owner_stop_disposes (1/5), device_hub hub_reads (full-suite only), proto engine_info capability list.
