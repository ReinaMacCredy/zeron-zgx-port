---
name: zeron-sidechat-images-slash-prefetch
description: "Merged local main 4a8d3d7b 2026-09-25 (not pushed): /sidechat carries staged images, debounced / and $ catalog prefetch in the UI, command/skill tokens in accent; fast visual proof = run target/debug/zeron directly with env knobs + appshotWelcomeAcknowledged + zeron computer_screenshot"
metadata:
  node_type: memory
  type: project
  originSessionId: 00e45876-3649-4140-99f8-8721ef9cfaa0
  modified: 2026-09-25T06:29:10.546Z
---

Merged to local main `4a8d3d7b` (commit `1ffa55b6`) on 2026-09-25, NOT pushed.

- `/sidechat` moves the source composer's staged images/appshots into
  `ComposerEvent::OpenSidechat.staged` (`SidechatStaged`); the shell stages them
  in the tab composer and sends with the prompt. Bare `/sidechat` only stages.
  If CreateSidechat fails or the creation is deduped, the images are dropped.
- The slowness of the first `/` or `$` is one `claude --print` initialize probe (~1.5s warm)
  per fetch; the engine keeps no cache (`CommandDiscovery` only coalesces calls that overlap).
  Fix is UI-only: `prefetch_slash_catalog` (400ms debounce) fills `slash_cache`
  under the same `slash_context` keys. Engine-side TTL cache is an open
  follow-up (crates/harness/src/skills.rs), not done.
- Command/skill chips and a leading typed zeron-owned command use the thread
  mention look (accent, MEDIUM, no wash); a hand-typed `/model` stays plain.
- Proof recipe that worked: run `target/debug/zeron` directly with
  `ZERON_DATA_DIR`, `ZERON_IPC_PORT`, `ZERON_OPEN_ROUTE=new`, `ZERON_DRAFT_TEXT`
  (invocation links are `[/name](zeron-invoke:<hex of {"kind":"command","name":..}>)`),
  set `appshotWelcomeAcknowledged: true` in `ui-settings.json` or the welcome sheet
  covers the composer, then `computer_list_windows({app:"zeron"})` +
  `computer_screenshot`. No bundle or signing needed.

**Why:** the next session touching the popup or sidechat should know what was
left out on purpose (engine cache, image loss on a failed creation).

**How to apply:** see [[zeron-slash-dollar-split]], [[zeron-draft-proof-knobs-and-timing]].
