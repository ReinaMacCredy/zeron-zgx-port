---
name: zeron-frost-dim-backdrop
description: "Dark frost \"dim bright backdrops\" (UiSettings.frost) merged to local main 548ecf89 2026-09-26, not pushed; backdrop brightness k under tint a == one tint 1-(1-a)k, no gpui change; proof recipe with a white NSWindow behind a Dev bundle"
metadata:
  node_type: memory
  type: project
  originSessionId: 1fd5780f-bd61-421d-8786-13ce84862a0a
  modified: 2026-09-25T22:49:06.659Z
---

Reina's frosted dark glass went grey (#3d3d3d) over light windows because gpui strips the
NSVisualEffectView material (CAChameleonLayer hidden) and Zeron paints only an 80% tint.
Fix merged 548ecf89 (branch feat/frost-dim, commit e95e3841): `UiSettings.frost`
{tint 0.80, dimBackdrop true, backdropBrightness 0.30}, three rows under Glass in
Settings > Appearance (dark + Frosted + GLASS_ALPHA<1 only), `appearance::update_frost`.

Non-obvious: dimming the backdrop by k (CSS brightness / CAFilter) under tint a is
pixel-identical to one tint of coverage 1-(1-a)k with the color scaled by a/that, so it
lives in `Theme::dark_glass_tint`, not in gpui. Theme literals use `FrostTuning::UNDIMMED`
so tests keep today's glass; the app reads settings in `install_selection_inner`.

Proof recipe: /tmp/zeron-tools/whitewin x y w h (AppKit coords) puts a white window
behind, launch Dev bundle, `screencapture -R`, sample with /tmp/zeron-tools/px. Measured
over white: off #393939, on #0e0e0e. Live slider/switch clicks in the bundle unverified
(CGEvent input does not reach Dev bundles, see [[zeron-draft-proof-knobs-and-timing]]).
Demo mock: docs/research/frosted-backdrop/demo.html. Related: [[zeron-fork-worktree-and-dev-bundle]].
