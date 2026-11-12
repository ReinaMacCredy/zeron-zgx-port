---
name: zeron-appshots-synara-clone
description: "Appshots reshaped after Synara AppSnap + Codex hotkey menu on 2026-09-22 (committed on local main 488a75ad, not pushed): TCC grants die on every rebuild of an ad-hoc-signed dev bundle (sign with the Apple Development identity); CGEventMaskBit overflows on TapDisabledByTimeout; canvas captures must key to the draft id; one-time sheets gate on a boot-time flag; /tmp/zeron-tools/cgchord posts a modifier chord"
metadata: 
  node_type: memory
  type: project
  originSessionId: 5b7596af-b018-424a-a105-ca9565eea69a
  modified: 2026-09-22T04:23:40.914Z
---

Learned 2026-09-22 cloning Synara's AppSnap UX onto Zeron Appshots (tmp/synara is the
Synara source dump; settings page, 208x128 composer chip, capture flash, welcome sheet,
Codex-style hotkey menu). Committed on local `main` as 488a75ad on 2026-09-22 (not pushed).

- TCC keys an ad-hoc-signed bundle by cdhash: every `install` of a rebuilt binary makes
  Input Monitoring / Screen Recording / Accessibility read Denied even when the toggle is
  on, and Reina had to remove and re-add the entry. `/tmp/zeron-tools/mkdev20.sh` now
  signs with `Apple Development: reina.maccredy@outlook.com (G7APTPBM8W)` (team
  37KC5R4999); grants then survive rebuilds. No CLI grants TCC (tccutil only resets; the
  shell has no Full Disk Access for TCC.db). Add by hand via + and Cmd+Shift+G with the
  bundle path.
- core-graphics `CGEventTap::new` computes `1 << type`; putting `TapDisabledByTimeout`
  (0xFFFFFFFE) or `TapDisabledByUserInput` in `events_of_interest` panics with "shift
  left with overflow" the moment the tap can install (that is, right after the grant
  lands). Those notices reach the callback regardless of the mask.
- A capture with no session target must be staged under `state.focused_id()` (the
  canvas is always a draft, d20): the composer only merges its `""` bucket on a key
  switch, so staging into `""` while already on the canvas shows nothing. Staging into a
  key the composer has not switched to yet must also `draft_store::set` it, because the
  switch reloads the bucket from the store.
- One-time sheets (the Appshots welcome) gate on `appshots::set_welcome_pending`, armed
  in `lib.rs` from the loaded settings file, never on an in-memory default: shell tests
  build `Shell::new` with `UiSettings::default()` and a modal scrim there breaks their
  clicks, Escape and drags.
- The macOS hotkey model is a chord enum (`ChordModifier::{Command,Option,Shift}` stored
  as `command-command` etc., `NO_HOTKEY = "none"`) watched by one listen-only session tap
  on `flagsChanged` using the device flag bits (Cmd 0x08/0x10 keycodes 0x37/0x36, Opt
  0x20/0x40 0x3A/0x3D, Shift 0x02/0x04 0x38/0x3C). Legacy recorded combos migrate to
  the default chord in `UiSettings::migrated`. Linux keeps the recorder.
- `/tmp/zeron-tools/cgchord cmd|opt|shift` posts both keys of a modifier as
  `flagsChanged` with device bits; it triggers the tap without touching the keyboard
  (targets whatever app is front, so do not fire it while Reina is working).
- Rust `c"..."` literals and `objc` 0.2 `msg_send!` need a custom `Encode` for CGRect
  (`{CGRect={CGPoint=dd}{CGSize=dd}}`); `block::ConcreteBlock` works for
  `NSAnimationContext runAnimationGroup:completionHandler:`.

**Why:** an hour went to "permission granted but still Denied" before the ad-hoc
signature was found, and the first live capture crashed the app on the mask overflow.

**How to apply:** build dev bundles with the identity from the start; keep tap masks to
real event types; when a capture "works but shows nothing", check which composer key it
was staged under. See [[zeron-fork-worktree-and-dev-bundle]] and
[[zeron-fork-fmt-and-test-gotchas]].
