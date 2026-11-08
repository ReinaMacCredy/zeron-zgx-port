---
name: zeron-btw-inline-sidechat
description: "/btw = /sidechat opens inline btw tabs in the main composer slot (D + tab), ff local main 56f388ef 2026-10-17 not pushed; ZERON_OPEN_DIALOG=btw|btw-closed|btw-expand knobs"
metadata:
  node_type: memory
  type: project
  originSessionId: d1544345-171a-4b94-b95a-773c45c6e623
  modified: 2026-10-17T06:34:29.154Z
---

btw IS sidechat (same engine object, no engine change). Fast-forwarded local main to 56f388ef on
2026-10-17, not pushed (work w261, bundle .maestro/bundle/btw, design in topic btw-design).

- Tabs are derived: `AppState::live_sidechats_of(source, now)` (unarchived, unexpired, by
  created_at). Shell holds `btw: HashMap<source, BtwView{open, active}>` + lazy
  `btw_tabs: HashMap<sidechat id, BtwTab{transcript, composer}>`; the btw panel renders in the
  persistent-composer slot instead of `self.composer`, so the main draft is never touched.
- `/btw q` from a sidechat composer opens a SIBLING of the source (request_sidechat resolves
  `sidechat_source_chat_id`); "Nested sidechats are not supported" is gone from the UI.
- Shortcut `ShortcutId::ToggleBtw`, default `mod-;` because `mod-/` is OpenModelPicker; Reina was
  asked whether to swap (Desktop parity) — check settings.rs before assuming.
- Proof: `ZERON_OPEN_DIALOG=btw|btw-closed|btw-expand` seeds draft "Okay + các" and asks two
  questions. Boot selects the most recently ACTIVE chat, and each btw run makes a sidechat the
  newest, so queue a run on the main chat right before relaunching with a knob.
- Each started btw gets an Inbox row titled "Sidechat: <source>" (pre-existing sidechat behaviour);
  raised with Reina, unchanged.

- Transitions merged local main 6ac435b9 2026-10-17 (w272, not pushed): `BtwView.phase`
  Open/Closing/Expanding with manual tweens; exits draw a ghost via `render_btw_ghost`. Btw phase
  changes call `composer_dock.jump()`, otherwise the dock's top-anchored glide slides the whole slot
  in from below the window. Proof: run the bursts with ZERON_MOTION_SCALE=10 and take one warm-up
  `screencapture` first, because the first call can stall for about 5s and skew frame times
  (script: .maestro/topic/btw-design/scratch/burst.sh).

Related: [[zeron-sidechat-composer-tab]], [[zeron-fork-worktree-and-dev-bundle]].
