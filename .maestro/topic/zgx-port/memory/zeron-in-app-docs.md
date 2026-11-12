---
name: zeron-in-app-docs
description: "In-app Docs route (overview grid + 36 bundled markdown articles, action buttons, zeron:// links), merge 9b5f7961 local main 2026-10-18 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: f36d2978-8c1e-4fae-9e36-a19ce8c98f50
  modified: 2026-10-18T11:10:41.296Z
---

Docs is a main-column route (`Route::Docs`, `NavEntry::Docs(Option<&'static str>)`), opened from the rail Help menu "Docs" row ([[zeron-whats-new]]). Data in `crates/ui/src/docs.rs` (index `crates/ui/docs/index.toml` + one `.md` per article in BODIES, closed `Action` enum: tasks/inbox/usage/pull-requests/changelog/settings/<slug>/docs/<id>); render in `crates/ui/src/shell/docs.rs`. Blockquotes render as Tip callouts. Images reuse whats_new IMAGES. Knobs `ZERON_OPEN_DIALOG=docs` and `docs:<id>`. Commits 4faa9cd6 + ffe73855, merge 9b5f7961, not pushed.

**Why:** Reina locked "C then B" surface, markdown in repo, cover ALL features, article style with action buttons (design in .maestro/topic/in-app-docs/design.md).
**How to apply:** when a feature changes or a new one lands, update or add its article and index entry; the docs test checks every action, link, icon and image resolves. Copy was agent-drafted; Reina still reviews. Known gap: TOC does not scroll to the selected row.
