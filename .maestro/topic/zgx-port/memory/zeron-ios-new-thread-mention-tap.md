---
name: zeron-ios-new-thread-mention-tap
description: "iOS New thread @ pick closed the list without inserting (root-view dismiss tap vs suggestions in root view); fixed 9f2ed78d1, merged local main 8ff365ed6 2026-11-02, not pushed; how the phone repro was done without a device"
metadata:
  node_type: memory
  type: project
  originSessionId: d1c00f2a-7e7a-4ef4-8131-c2f71452d196
  modified: 2026-11-02T06:52:20.896Z
---

Merged to local main `8ff365ed6` (fix `9f2ed78d1`) on 2026-11-02, not pushed.

The composer's `MentionSuggestions` is added to the screen's root view, so any root-view gesture must skip it. `ComposerBar.owns(_:)` covers composer + suggestions; `NewSessionViewController`'s dismissTap uses it. `SessionFlowTests.testFileMentionSuggestions` now loops over the `chat:chat-deploy` and `new` routes. Without the fix it fails on "token inserted (new)".

On the same day a Codex-to-Claude switched thread showed an empty transcript on the phone, but it loaded later. The host snapshot laid out fine in the mobile layout, and the registry row had roomGen 2. iOS ignores `TranscriptStatus.hydrated`, so a slow room catch-up looks blank. No loader was added.

Repro tooling: `xcrun devicectl device process launch ... --console <bundle> -- -route chat:<id>` opens a chat on a paired device, but only when it is unlocked. Fresh worktree iOS builds need a new simulator core (about 10 min), because `target/ios-core` in main can be stale against the committed bindings.

**Why:** two hours went to chasing the blank thread before asking Reina. One question narrowed the bug to "New thread only, tap closes list".

**How to apply:** ask for exact phone symptoms early when no device is reachable. Mind root-view gestures whenever composer overlays are involved. See [[zeron-ios-dev-edge-and-xcode-mcp]].
