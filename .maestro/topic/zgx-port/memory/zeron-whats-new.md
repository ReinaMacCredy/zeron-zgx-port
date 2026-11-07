---
name: zeron-whats-new
description: "Synara-style post-update What's New (sidebar card + dialog + changelog), merged local main f7f79f6a 2026-10-17, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: f36d2978-8c1e-4fae-9e36-a19ce8c98f50
  modified: 2026-10-18T10:16:53.180Z
---

What's New port of Synara's whatsNew: card at the sidebar bottom above "Star on GitHub", dialog with staggered features, changelog accordion; re-entry via the rail Help menu ("?" under the account avatar: 3 newest releases by first feature title + date, Full changelog, Keybindings -> Settings Shortcuts, c0c53b34 2026-10-18, replaced the account-menu row; Send feedback and GitHub Docs rows removed at Reina's ask b16904ad, Docs returns as an in-app route, w297) and macOS app menu "What's New…". Knob ZERON_OPEN_DIALOG=help-menu. Commit 33c1b7e0, merge f7f79f6a on local main 2026-10-17, not pushed. Design/brief/handback/shots in .maestro/topic/whats-new/.

- Content: hand-written `crates/ui/whats_new.toml` + images in `crates/ui/assets/whats_new/` (listed in `IMAGES` in `crates/ui/src/whats_new.rs`). Entries carry fork features first, then upstream highlights; the agent doing an upstream merge drafts the new version's entry and Reina reviews.
- `UiSettings.whats_new_seen_version`: field-level serde default "0.0.0" so a pre-existing settings file counts as an upgrade; no file = fresh install, silent.
- Knobs: ZERON_OPEN_DIALOG=whats-new-card | whats-new-card-gradient | whats-new | whats-new-changelog.

**Why:** Reina chose layout A, extra motion (spring, shine, stagger), toml compiled in, optional images "như bên synara".
**How to apply:** on each upstream integration ([[zeron-upstream-integration-v02113]] pattern), add a `[[entry]]` for the new version or the card never shows for it.
