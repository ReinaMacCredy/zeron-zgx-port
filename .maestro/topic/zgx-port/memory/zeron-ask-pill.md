---
name: zeron-ask-pill
description: "Cross-thread ask_user pill above the main composer, merged to local main 4a2154a2 2026-10-03 (not pushed); snapshot gotchas (AwaitingInput before Input commits, openingTail + subscribe_scoped), gpui test scheduler rejects tokio-thread wakes, cargo --example trap, ZERON_MOCK_QUESTION Dev recipe"
metadata:
  node_type: memory
  type: project
  originSessionId: 00d1f747-2ffd-4d9f-ba5c-e796948d6cac
  modified: 2026-10-03T09:53:40.486Z
---

Feature (w139, branch feat/ask-pill, fast-forwarded to local main 4a2154a2 on 2026-10-03, not pushed): when another thread waits on ask_user, the MAIN composer (chat_override None, not side_chat) shows a pill on the right of its pill row; click raises a tray with that thread's wizard (shared `wizard_body`, `WizardHost::Own|Ask`), tabs for several askers, Open thread (`ComposerEvent::OpenChat` -> `Shell::open_chat`), Esc defers. Code: `crates/ui/src/composer/ask_pill.rs`. Design mocks: `docs/research/ask-user-pill/{demo,composer}.html` (Reina picked composer option 1, pill on the right).

Gotchas learned:
- Session status flips to `AwaitingInput` BEFORE the Input part commits to the doc; a one-shot snapshot taken on the transition misses it. The fetch retries (10 x 400ms) while the chat still awaits.
- `WatchDocMessages {openingTail:true}` returns a 128-entry tail first; `client().subscribe_scoped` is the drop-cancelled form for one-shot reads (plain `subscribe` leaves the engine watch running).
- gpui's test scheduler panics ("Detected activity on thread tokio-rt-worker") if a fake engine REPLIES through `RpcClient`; tests can only read outbound frames. Inject results via the landing function instead.
- `cargo build -p zeron -p zeron-rpc --example rpc_probe` builds ONLY the example; build `-p zeron` separately (app package lives in apps/zeron).
- In-app proof: Dev bundle with `ZERON_HARNESS=mock ZERON_MOCK_QUESTION=1 ZERON_MOCK_DELAY_MS=400` (script /tmp/zeron-tools/mkdev40.sh), seed chats via rpc_probe, relaunch with `ZERON_OPEN_CHAT=<id>`, then QueueCommand a run in the other chat. Pill has no AX label: zeron `computer_click` by screenshot coords + `computer_press_key` worked in the background.

Open (not decided): whether Ask-mode permission prompts (kind None) should ride the pill; canvas (no selected chat) unproven in app; no 2s dead-run safety net in the tray.

Related: [[zeron-fork-worktree-and-dev-bundle]], [[zeron-ask-user-multiselect]], [[zeron-fork-fmt-and-test-gotchas]].
