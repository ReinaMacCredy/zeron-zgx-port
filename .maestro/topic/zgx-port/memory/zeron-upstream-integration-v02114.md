---
name: zeron-upstream-integration-v02114
description: "upstream v0.2.114 on local main b497f812 2026-10-19 (ff, not pushed); #895 and #903 reverted, upstream zatex math replaced the fork's math.rs"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-19T13:19:53.544Z
---

Upstream v0.2.114 landed on local main by fast-forward to b497f812 on 2026-10-19. It is not pushed. The release as 0.2.114 waits for Reina.

Choices:
- **#895 (session card lanes): reverted.** This is E3; it needs the session card and removes the explorer Subagents/Chats footer the fork uses.
- **#903 (sidebar hover card): reverted.** The fork's w233 card is richer. Upstream's only extra field is age. Not ported: upstream's dismiss on press, scroll and context menu.
- **#912 math: took upstream's zatex.** Upstream adds the Render math / Math font / Math size settings. The fork's `crates/markdown/src/math.rs` is deleted. Test `parser::math_tests::shell_lines_and_prices_in_prose_stay_text` guards `$HOME`, `$5` and similar. The fork's typed-newline `parse_full_line_breaks` was ported via `parse_guarded(…, line_breaks)`.
- The reverts are done on scratch branches of the tag (the E5 technique), so later upstream edits to #895 or #903 code will conflict.

Fix the merge needed: #909 section drag broke while a Drafts section was present. Drafts now renders outside the measured container, and offsets start at `pinned_count + drafts_count`.

Two engine/harness tests also fail on pre-merge main, so they are not from the merge: `source_control::tests::pr_first_page_is_stored_on_disk_and_served_when_cached` and `opencode::tests::stalled_prompt_post_has_a_bounded_timeout`.

Report: .maestro/topic/integrate-v02114/report.md. Previous integration: [[zeron-upstream-integration-v02113]].
