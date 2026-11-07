---
name: zeron-whats-new-feature-vs-fix
description: "What's New rule from 2026-10-25 - new features get their own card with a live animation; fixes and improvements go together in one grouped \"Improvements and fixes\" block, no visuals"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-24T19:15:56.864Z
---

Reina, 2026-10-25: "từ bây giờ thì những gì như fix lỗi, improvement thì cho vào 1 kiểu [chung], còn cái nào mới thì vẫn có animation".

- New feature (user could not do it before): own `[[entry.features]]` card with a live gpui `visual` (build one in `crates/ui/src/shell/intros.rs` if missing).
- Fix or improvement to an existing feature: one line in a single grouped "Improvements and fixes" block per release; no card and no visual, EXCEPT an animation fix/rework: its line still shows the animation live (Reina: "không card nhưng animations nếu nó là animation fix đồ thì vẫn show"). As of 2026-10-25 the changelog schema (`crates/docs/src/changelog.rs` `Entry`) had no such block, so the first release using the rule adds it.

**Why:** the per-item cards made fixes look like headline features and diluted the animated ones.
**How to apply:** the rule is also written into the project skill `.claude/skills/zeron-whats-new-docs/SKILL.md` section 2 (git-ignored, single copy); follow the skill. Related: [[zeron-whats-new]].
