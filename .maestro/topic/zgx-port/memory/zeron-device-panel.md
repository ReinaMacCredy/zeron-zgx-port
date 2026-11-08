---
name: zeron-device-panel
description: "t3code Device panel clone, w159-w172: slices 1-10 incl. 3D view and iPhone Duo 3D merged local main 12771440 2026-10-06 not pushed; hub guard, Duo hinge facts, Dev proof recipe (mkdev.sh, rpc_probe, cua x/y)"
metadata:
  node_type: memory
  type: project
  originSessionId: e9832ee8-8d1f-4804-b3af-a7d070cf4d67
  modified: 2026-10-07T08:22:32.552Z
---

Owner asked 2026-10-05 to clone t3code's Device feature and run to completion ("Skip astra
đi bạn tiếp tục đến khi xong"). Plan: docs/research/device-panel/plan-fable.md + owner
decisions owner-decisions.md (d78-d89; d88 = procedural 3D models only, never Apple
USDZ/GLB assets; d89 = Duo 3D approved). Bundle .maestro/bundle/device-panel, NOTES is the
resume point; every slice has report/review/fixes files there. All slices merged on local
main by 2026-10-06 (last 12771440), NOT pushed; w159 closed, bundle archived. d86/d87 still carry
"needs owner" in the store: `maestro decision confirm` is Hub-room only.

Non-obvious facts learned:
- expo-device-hub 0.12.0 screenshot route returns 500 on Xcode 27; use `xcrun simctl io`.
- Hub leaks its exec token at `/vendor/serve-sim/api` and accepts any Host; Zeron runs node
  with `--import hub-guard.mjs` (loopback Host any port, refuse any Origin). Never GET the
  preview root `/vendor/serve-sim/`.
- The hub starts lazily: call `ListHubDevices` before watching; hinge commands need the
  device's 0x82 first, which only arrives after a main `WatchHubDeviceFrames` is running.
- iPhone Duo: first hinge command per socket takes 2-6 s (engine allows 15 s); facedown is
  refused at 180; inactive display streams black, so the 3D view uses the main feed only; an
  orientation iOS refuses times out after 5 s ("position is unknown" overstates it).
- Dev proof: /tmp/zeron-device-proof/mkdev.sh <wt> <N> <port> (rebuild resets Info.plist, re-add
  ZERON_OPEN_CHAT + ZERON_OPEN_DIALOG=device and re-sign), seedchat.sh, s4reproof.sh; zeron
  computer_click/scroll by x/y drives the canvas, AX refs for "3D view"/"Restore 3D view";
  Ctrl+scroll down opens the Duo hinge; one wheel gesture orbits about 60 degrees.
- Leftovers w173 merged local main f4c7b438 (not pushed): orientation refusal wording, per-feed
  stream links, Duo Rotate as an engine-queued orientation call (never the UI's latest-wins gesture
  slot), orientations skip the 15 s cold budget.
- 2026-10-06 Duo cover bezel/rounded-corner fix 86839f67, then /Applications/Zeron.app rebuilt from
  86839f67: package-macos.sh, sign cua-driver (--identifier sh.zeron.cua-driver) then the bundle with
  Apple Development G7APTPBM8W, `--options runtime` + Dictation.entitlements (the Oct 4 install had
  flags=runtime, unlike the 09-28 note in [[zeron-upstream-integration-v0296]]); swap by `mv` to
  ~/.zeron/app-backups + ditto, never relaunch from a session hosted by that app.
- `osascript quit` on a Dev bundle reports "User canceled (-128)" but the app does quit.
- 2026-10-07 the "flaky" device_panel tests (Duo pinch, Android network clicks, 3D touch) were
  test-only races against the tokio fake engine, fixed at b1f395c9 local main (UI suite 2470/0).
  A device_panel failure after that is a real signal, not a known flake. Waits must target the
  state the next step reads (hinge queue drained, controls enabled), and moves queued behind an
  in-flight touch collapse by design.
- Trackpad pinch on the Duo is unproven live (CGEvent cannot synthesize magnify): Reina's check.

Related: [[zeron-fork-worktree-and-dev-bundle]], [[zeron-computer-use-design]].
