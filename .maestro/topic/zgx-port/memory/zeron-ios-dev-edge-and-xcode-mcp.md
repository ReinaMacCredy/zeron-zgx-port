---
name: zeron-ios-dev-edge-and-xcode-mcp
description: "Recipe for running the Zeron iOS app (apps/ios) against a local dev edge with no WorkOS login, on Reina's iPhone 15 Pro and on the simulator, plus the Xcode 27 MCP (xcrun mcpbridge) device-interaction gotchas learned 2026-09-19"
metadata: 
  node_type: memory
  type: project
  originSessionId: 639e8bb8-3bca-4d6a-b654-0aaff1009132
  modified: 2026-10-31T16:58:54.572Z
---

Learned 2026-09-19 while remote-testing the iOS app.

- Signing: the project's team `5XY3M483YQ` and bundle id `sh.zeron.ios` belong to upstream; on this Mac
  build for the physical iPhone with `xcodebuild ... -destination 'id=00008130-000209E6140A001C'
  -allowProvisioningUpdates DEVELOPMENT_TEAM=37KC5R4999 PRODUCT_BUNDLE_IDENTIFIER=sh.zeron.ios.reina`
  (Personal Team; `G7APTPBM8W` in the cert name is NOT the team id). Install with
  `xcrun devicectl device install app`, launch with `... process launch --terminate-existing <bundle> -- <args>`;
  the profile needed a one-time Trust in iPhone Settings, and without `--terminate-existing` an already
  running app just foregrounds and ignores launch args.
- No-login path: `cd edge && npx wrangler dev --ip 0.0.0.0 --port 27640 --var AUTH_MODE:dev`; desktop
  host = an isolated Dev bundle (see [[zeron-fork-worktree-and-dev-bundle]]) with LSEnvironment
  `ZERON_EDGE_URL=http://127.0.0.1:27640` + `ZERON_EDGE_TOKEN=reina@zeron-dev` (assembly script that
  day: /tmp/zeron-ios-remote/make-dev-bundle.sh); Little Snitch did not block loopback. Phone/sim launch
  args `-setedge <url> -setmode dev -setuser reina -setorg zeron-dev` skip the sign-in screen
  (AppModel.restore overrides). The iPhone could NOT reach the Mac's Tailscale IP 100.87.24.30 even
  though `tailscale ping` reached the phone; LAN `http://192.168.1.9:27640` worked immediately.
  ATS is fine with IP literals. Verify with `GET /registry/zeron-dev/rows` (bearer `reina@zeron-dev`):
  `presence` lists every device id.
- WorkOS sign-in on iOS is hard-wired to `https://edge.zeron.sh` (SignInView.Endpoints) via the system
  browser; the production desktop (`/Applications/Zeron.app status`) was local-only/signed-out, and
  `zeron login` needs the engine stopped plus a restart, so pairing the phone with the real app is
  Reina's account action, not something to script.
- Xcode 27 MCP: `.mcp.json` at repo root = `xcrun mcpbridge` (project scope). First tool call must be
  `XcodeOpenWorkspace` (that is what triggers the approval prompt in Xcode). Its simulator device set
  differs from `simctl`'s default set (different UUIDs/runtime build), so pass Xcode's UUID from the
  error list, not simctl's. Interaction syntax lives in the `device-interaction` skill exported by
  `xcrun agent skills export <abs dir>` (relative paths fail): `t x y`, `t x1 y1 f x2 y2 0.4` swipe,
  `w secs`, `sender keyboard kbd <text>` (must be last), empty command = capture. Hierarchy dumps land
  in `$TMPDIR/ActionArtifacts/default/DeviceInteractionSynthesize/`; ending a session kills the app,
  so a later tap may hit a relaunched Home instead of the screen you left.

- 2026-10-31 build/test prerequisites: `scripts/ios/build-core.sh` needs
  `~/.rustup/toolchains/stable-aarch64-apple-darwin/bin` first on PATH (Homebrew cargo has no
  `aarch64-apple-ios-sim` std); xcodebuild needs `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer`
  (Xcode-beta fails on `axisBehavior` in SessionViewController) plus `ARCHS=arm64 ONLY_ACTIVE_ARCH=YES`
  and `ZERON_SKIP_CORE=1` after the core is built. The first UI test after a cold sim boot can fail at
  `composer-input` waitForExistence (app still on Welcome); rerun before blaming the diff. agent-device
  click/fill timed out on the demo app, so XCUITest was the proof path.
- The UniFFI per-function checksum in `zeron_core.swift` covers the Rust doc comment (uniffi_meta), even
  though bindgen's `Function` marks docstring `checksum_ignore`. Editing a `///` on an export means
  regenerating the committed binding (build-core.sh), never hand-editing it; a stale value = apiChecksumMismatch.

**Why:** an hour of the first attempt went to signing (wrong team id, taken bundle id), the
Tailscale route silently failing, and launch args being ignored by an already-running app.

**How to apply:** for any phone/sim proof in this repo start from the dev edge + Dev bundle, use the
LAN IP for the phone, and drive the simulator through the Xcode MCP instead of CGEvent clicks.
