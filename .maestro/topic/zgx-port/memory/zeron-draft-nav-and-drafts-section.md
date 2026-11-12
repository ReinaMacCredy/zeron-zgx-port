---
name: zeron-draft-nav-and-drafts-section
description: "NavEntry::Draft history + own sidebar Drafts section (Reina picked mockup C), merged local main 7c82cd87 2026-10-17, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: dd1cd7b5-c79d-4a5f-b4ad-4ada49ca6868
  modified: 2026-10-17T08:59:22.246Z
---

Reina reported swipe back onto a draft landed on New chat, and draft rows sat under Pinned. Merged local main 7c82cd87 (branch commit 850991e0), not pushed.

- History: `NavEntry::Draft(id)`; `Shell::focus_nav_entry` + `record_nav_focus` (shell.rs) record on every focus change via `nav_focus`, replacing a bare-canvas `Chat("")` or a dead draft entry (sent or discarded) instead of pushing. open_new_session / land_in_space / open_home call `record_nav_focus` after the state update (no more pre-pushed `Chat("")`).
- Sidebar: `render_drafts_section` (spaces.rs) is a disclosure (collapse key `drafts`) spliced at `pinned_count` and counted in `custom_count`.
- Test: tabs.rs `walking_back_from_a_chat_lands_on_the_draft_left_for_it`.
- Proof trick: prod `composer-drafts.json` often has zero sessions; seed one into a Dev bundle data dir (sessions[] + drafts{id:{prompt,attachments,appshots}}).

**Why:** the next draft/history change should extend these hooks rather than add explicit pushes.
**How to apply:** new canvas entry points call `record_nav_focus` after mutating state. Related: [[zeron-swipe-nav]], [[zeron-sidebar-inbox-design]].
