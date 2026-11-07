---
name: zeron-composer-predictions
description: Codex-style composer predictions, harness source f631f888 + custom OpenAI-compatible API 046595d0 on local main 2026-10-10, not pushed
metadata:
  node_type: memory
  type: project
  originSessionId: 97cb9bf7-bfc6-424f-8ec8-245c28c61daf
  modified: 2026-10-14T10:23:02.161Z
---

Composer predictions (w194 done: w195 harness source f631f888, w196 custom API 046595d0) on
local main 2026-10-10, not pushed. Engine `predictions.rs` runs a one-shot after each
completed turn, only for chats with a live `WatchComposerPrediction` watcher; settings are
`PredictionSettings {enabled, harness, model, custom}` in harness-prefs.json (off by default).

- Measured latency: through the engine's one-shot path Claude haiku answered in 1.7s, while
  a cold `claude -p --model haiku` from the shell took 4.1s and `codex exec` about 5s. The
  CLI number overstated the cost; the direct-API custom provider was pitched to fix a 4s gap
  that the engine path does not have.
- Live proof without input: scratch `zeron headless` (ZERON_HARNESS=mock) + rpc_probe
  `SetPredictionSettings {"enabled":true,"harness":"claude-code","model":"haiku"}`, seed a chat,
  `WatchComposerPrediction --stream`; then a Dev bundle with `ZERON_DEV_IPC_PORT=<scratch port>`
  and `open --env ZERON_OPEN_CHAT=<chat>` shows the prediction as the composer placeholder.
  Transcript parts are tagged `kind`, not `type`.
- The registry test `legacy_allow_list_migrates_to_opt_outs` used to grep the prefs file for
  `"enabled"`; any nested `enabled` field broke it, so it now checks the top-level key.
- dcg blocks `mv <path> ~/.Trash/...` (rule mv-sensitive-source-root-home); a dev bundle built
  under the worktree's own `target/macos-dev` goes away with `git worktree remove --force`.

- Custom API key: Keychain service "Zeron prediction API key", account = engine data dir,
  written with `security -i` over stdin (verified by hand: no access prompt on read, exit 44
  after delete). write_secret also requires empty stderr (unverified whether `security -i` exits non-zero on a failed command).
  No masked input exists in the UI; the card's "Paste key" sends the clipboard straight to
  the engine. No local chat model existed to test a real provider (Ollama empty, LM Studio
  embedding only); proof used a fake API on localhost.
- Settings card sits below the fold on General; cua returned stale_desktop_epoch on every
  attempt, so the capture used a throwaway build with the card moved to the top.

- 2026-10-14 prompt audit, d9d2f0ef local main (not pushed): Haiku 5.5 invented outcomes
  ("done, chưa lỗi gì" before the test ran), wrote acks/promises instead of completion reports,
  and padded. Rule-only rewrites stayed noisy; what worked was a two-line output
  ("Next: <kind>" then "Message: <text>"), and `clean_prediction` now returns empty without
  "Message:". Unpredictable turns then give no suggestion. Offline eval (real thread turns,
  mirrors the one-shot CLI flags) lives in `.maestro/topic/composer-prediction-audit/run_eval.py`.

**Why:** slice 2 scope rests on the latency number; the proof recipe saves the next session
from the CGEvent/cua dead ends (cua reported stale_desktop_epoch three times in a row).

**How to apply:** reuse the scratch-engine recipe (plus a fake localhost API for the custom
source) for any prediction change; never point it at the production engine. See
[[zeron-fork-worktree-and-dev-bundle]].
