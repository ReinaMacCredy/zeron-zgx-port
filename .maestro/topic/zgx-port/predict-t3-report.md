# predict-t3 report

**Result:** built, verified and committed on branch `predict-t3` at **29ad2d22d** (one commit on main 750b0e4e3), in worktree `.maestro/worktree/predict-t3`. Not merged, not pushed. Both live proofs passed: Claude haiku and Codex luna each produced suggestions in a scratch engine.

## T3 source read (origin/main 71dfe27e45)
- **b24959d579 (#28047), Claude:** turns on `promptSuggestions`. The CLI sends a `prompt_suggestion` message (`{type, suggestion, uuid, session_id}`) after `result`. T3 takes it only while the settled turn is still the latest, is not a continuation, and no turn is active.
- **b24959d579, Codex:** after a completed root turn, T3 calls `thread/sample {threadId, expectedTurnId, prompt, effort:"low"}`, best effort. It skips subagent turns, `continueRun` and goal-held turns.
- **b24959d579, both:** delegated threads never ask. The server keeps the latest suggestion per thread, up to 256, and checks the thread is not deleted before serving it.
- **b48b8ea2a0 (#33706):** client-side fix. A queued run promoted to a steer (cancelled before it started) no longer hides the suggestion of the last run that actually ran.
- **Versions here:**
  - Codex 0.167 has `thread/sample` in its experimental schema. The reply carries `text`, `inputTokens`, `cachedInputTokens` and `outputTokens`.
  - Claude 2.1.322 takes `--prompt-suggestions [value]`. The 2.1.319 and 2.1.321 binaries also have the flag.

## Design as built
- **Proto:** new `AgentEvent::PromptSuggestion { text }`. It is never folded into docs (a no-op arm in doc/parts.rs), journaled or published.
- **Where the on/off flag lives:** `TurnControl::{set_,}prompt_suggestions`, a shared `Arc<AtomicBool>`.
  - Not a `RunRequest` field: that is 168 literal sites, and the field would ride the command plane.
  - Not in `launch_args`: there, a toggle would replace live runtimes through `same_runtime`.
  - The engine sets it at run start, at every turn start (`note_turn_start`, so a chat row that arrives late is picked up), and for every live run on `SetPredictionSettings`.
  - `Inner::suggests_prompts` = the setting is on and `chat.is_person_opened()`.
- **Claude:** `Launcher.prompt_suggestions` adds `--prompt-suggestions=true` when all of these hold:
  - the turn flag is on;
  - the run is not a one-shot;
  - the CLI is 2.1.319 or newer. An older CLI exits on an unknown flag; the version is probed with `spawn_blocking`.
  - The flag is set at launch, so an open Claude chat follows a toggle only once its process restarts. Turning the switch off takes effect at once anyway, because the engine stops offering suggestions.
  - Parsing: `prompt_suggestion` becomes `Frame::PromptSuggestion(trimmed)`. It is forwarded only when no turn is open, no result is held and no steer is pending.
- **Codex:** after `turn/completed`, the harness spawns `thread/sample` with T3's prompt verbatim and `effort: "low"`, when all of these hold:
  - the status is Completed;
  - the run is not a one-shot and the turn was not a native command;
  - no queued steer becomes the next turn;
  - the mailbox is open and the turn flag is on (read live, so Codex follows a toggle at once).
  - Guards: a 60 s timeout, and a `sends` counter bumped by every mailbox message. A reply that lands after the person sent again is dropped, so a slow sample for turn N cannot be shown under turn N+1. This guard was added after the live run and is covered by unit tests only.
  - Failures are logged at debug and dropped; token counts are logged at debug.
- **Engine (`drive_run`):**
  - At a turn's Done, it records `suggestion_for = (completed entry id, Predictions ticket)`, but only if the turn counts as completed and was not self-continued.
  - A `PromptSuggestion` event is handled before the parked gate. It is offered only while the session is parked, not in a wait, with the setting on and a matching ticket.
- **`Predictions`** (rewritten, about 120 lines):
  - A watch slot and a generation number per chat.
  - `clear` runs on a person's send, a steer or a turn start (already wired) and bumps the generation, so a late suggestion for an older turn is dropped.
  - It holds at most 256 suggestions and drops the oldest.
  - `forget` runs on `delete_chat` (children included) and on a watch of a chat the workspace reports as `Ok(None)`.
- **#33706 equivalent:** a mid-turn steer clears before the turn's Done, and the ticket is taken at Done, so the steered turn still gets its suggestion. An engine test covers it.
- **Which chats are "delegated":** only chats where `is_person_opened()` is true get suggestions: no `delegation`, no `created_by_chat_id`, not a system chat.
  - This is stricter than T3, which excludes subagent lineage and `delegatedFrom` but not MCP-created threads.
  - I chose it because the brief names "threads another agent drives", and that is what `created_by_chat_id` chats are.
- **Removed:**
  - the one-shot model call, `PredictionContext` and `clean_prediction`;
  - the custom OpenAI-compatible API and the harness/model pick;
  - the Keychain key reads and writes. Any "Zeron prediction API key" item already stored stays orphaned in the Keychain.
  - `PREDICTION_INSTRUCTIONS`.
- **Moved:** `is_person_prompt`, `entry_text`, `head` and `tail` to compact_boundary.rs; `key_account` and `valid_api_key` (with their test) to jev.rs.
- **Settings:** `PredictionSettings { enabled }`.
  - Old prefs with harness/model/custom fields still load, because serde ignores unknown fields; a registry test covers it. This matters because a prefs file that fails to parse loses all of harness-prefs.json.
  - The RPC names stay; the shape is `{enabled}` in both directions.
- **Other harnesses** (OpenCode, Pi, Cursor, ACP, Muse) now get no predictions, as the brief intends.
- **Mock harness:**
  - A script can emit `{"type":"promptSuggestion","text":...}` after `done`: right after it is Claude's shape, after a `sleep` step Codex's. A script test covers it.
  - Without a script, the knob `ZERON_MOCK_SUGGESTION=<text>` (plus `ZERON_MOCK_SUGGESTION_MS`) adds one after each knob run's Done while the turn flag is on.
  - Both are documented in `docs/app-api.md` and the mock.rs knob list.

## UI and docs
- **gpui:** `crates/ui/src/settings/predictions.rs` is one switch row. Its description reads: "Suggest your next message after Claude and Codex turns. Tab accepts it. Each is one extra request that reuses the turn's cache." The search entries for Predict with, Agent model and Base URL are removed from shell.rs.
- **zgx, every file touched (for the merge, since the peer edits `apps/zgx`):**
  - `ui/screens/settings/predictions.luau`: one switch.
  - `ui/screens/plugins/builtins.luau`: drops the `predictions` built-in and its `chat.predictions` invoke. Its only job was gating the host's watch, which no longer costs anything.
  - `src/chat.rs`: drops `PREDICTIONS_ON`, `chat.predictions`, `set_predictions` and `predictions_changed`; edits two comments.
  - `src/chat_pending_tests.rs`: deletes `predictions_turned_off_take_the_shown_one_and_watch_for_none_until_on`, which tested only the removed built-in.
  - `ui/screens/chat/composer.luau` and `ui/templates/zeron-v2/screens/chat/composer.luau`: drop `Builtins.on("predictions")` and the now-unused require.
  - `ui/templates/zeron-v2/.base.json`: re-blessed with `ZERON_V2_BLESS=1`. **Redo the bless if the peer also changed `screens/chat/composer.luau`.**
  - `ui/settings_stub.luau`.
  - `ui/tests/settings_predictions.test.luau` (rewritten) and `ui/tests/builtins.test.luau` (its Predictions block removed).
  - `ui/locales/en.json` and `ui/locales/zh-Hans.json`: `settings.predictions.*` shrunk to title, terms, show and show_description.
- **Docs:** the Predictions section of `crates/ui/docs/composer.md` is rewritten from T3's composer.md, and `docs/app-api.md` gains a mock-script bullet.

## Live proofs (scratch in-process engine, temp data dir, throwaway project, never signed in)
How it ran: `crates/engine/tests/prompt_suggestions_live.rs`, an ignored test kept out of the branch (its copy and logs are in `.maestro/topic/zgx-port/predict-t3/`). It uses a person-opened chat with Show predictions on, runs 3 short turns, and reads `WatchComposerPrediction` through `SessionsEngine::watch_prediction`.

- **Claude, `haiku` (claude-haiku-5-5), effort low, CLI 2.1.322** (`claude-run.log`; raw frames captured by a tee wrapper in `claude-frames.jsonl`):

  | Turn | Suggestion | Arrived after the turn completed |
  |---|---|---|
  | 0 | none (the CLI skips a thread's first turn) | |
  | 1 | "show me the notes.md" | 1.8 s |
  | 2 | "commit this" | 1.6 s |

  - Status stayed Idle 2 s later every time.
  - Between `result` and `prompt_suggestion` the CLI sends only `command_lifecycle` frames, no stream_event deltas. So the 1 s resume gate never reopens a phantom turn.
  - Tokens per suggestion (session `modelUsage` delta minus the next turn's own `usage`): about 518 uncached input, 71.0-71.3K cache-read, 21 cache-write and 9-35 output tokens.
  - Each turn including its suggestion cost about $0.0024.
  - After turn 0 the same extra request shows up (70,950 cache-read, 35 output) although no suggestion was emitted. The CLI seems to spend that request and drop its result.
- **Codex, `gpt-5.6-luna`, effort low, codex-cli 0.167.0** (`codex-run.log`; the `thread/sample` reply was logged at debug):

  | Turn | Suggestion | Arrived after | Input (cached) | Output |
  |---|---|---|---|---|
  | 0 | "Now list those items as a numbered list." | 7.6 s | 37,344 (37,120) | 117 |
  | 1 | "Remove eggs from the list." | 9.8 s | 37,626 (37,376) | 46 |
  | 2 | "Add butter to the list." | 8.8 s | 37,895 (37,632) | 48 |

  - Uncached input per suggestion was 224-263 tokens. Status stayed Idle throughout.
- **Mock knob, same rig** (`ZERON_MOCK_SUGGESTION="ship it"`, `ZERON_MOCK_SUGGESTION_MS=800`): all 3 turns got "ship it" 0.77-0.88 s after Done, each with a new entry id. This confirms the stored suggestion is replaced each turn. Log: `mock-run.log` in scratchpad/predict-live.

## Verification
- **Engine lib**, filtered on `suggest predictions`: 7 passed, 0 failed.
  - `a_steered_turn_still_gets_its_suggestion` (the #33706 equivalent);
  - `no_suggestion_for_an_unfinished_turn_or_a_continuation`: a mutation check confirmed it fails when the continuation filter is removed;
  - `only_a_chat_a_person_opened_asks_for_suggestions`: the turn flag is true for a plain chat and false for a `create_chat_from` chat, and switching off reaches the live run;
  - 3 `Predictions` unit tests: the ticket/clear race, forget, and the 256 bound.
- **Engine lib, broader filter** (`sessions:: registry rpc:: jev compact_boundary predictions`), rerun on the final code: 150 passed, 0 failed, 2 ignored.
- **Engine integration tests** that drive the steer and turn-start paths (`steer_now`, `side_chats`, `queue_attachments`, `thread_tools`): 4 / 9 / 3 / 51 passed.
- **Harness lib** (`claude:: codex:: mock`): 200 passed, 0 failed, including the wire parse test and the mock script test. Rerun after the Codex `sends` guard.
- **proto / client / doc lib:** 452 / 69 / 201 passed.
- **`cargo test -p zeron-ui --lib -- --test-threads=1`:** 2800 passed, 0 failed, 1 ignored.
- **`cargo check --workspace --tests`:** clean, so no exhaustive `AgentEvent` match breaks elsewhere.
- **zgx UI suite:** 1534 passed, 0 failed (`zgx test ui`, zgx-cli-up).
- **`zgx check ui`** (luau-lsp from scratchpad/luau-lsp-bin): 1261 errors, not above 1261, and none in the changed lines.
- **zgx host tests** (`cargo test --no-fail-fast --tests`): only the 5 known reds fail (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`).
  - One new red, `zeron_v2_is_in_step_with_the_default`, came from the composer edit and is fixed by the re-bless.
- **Formatting:** rustfmt through stdin, applied only to the hunks I touched; `apps/zgx` was not formatted.

## Caveats for the Lead
- **No screenshot of the gpui row.** I took no Dev bundle screenshot of the gpui Settings row; the zgx copy is covered by its UI test.
- **Old app on a new engine:** an older gpui or zgx client reading `GetPredictionSettings` from this engine fails to parse it, because the old `PredictionSettingsState` required `hasApiKey`. The card would then show an error until the app updates too. A new app on an old engine works.
- **Claude chat whose row arrives after launch:** if a chat's row is not yet in the workspace when its Claude process launches (a chat started on another device), that process runs without the flag until it restarts. Codex picks the flag up at the next turn start. A missing row is deliberately not treated as "person opened", because a delegated child on another machine can be in the same state.
- **Unchecked Codex assumption:** I assume `thread/sample` emits no `turn/started` of its own. The live run shows normal turns and Idle status, but this is not checked directly. The `sends` guard deliberately does not count `turn/started` for this reason.
- **Dead locale key:** `plugins.builtins.predictions` was already unused before this change and is left alone.
