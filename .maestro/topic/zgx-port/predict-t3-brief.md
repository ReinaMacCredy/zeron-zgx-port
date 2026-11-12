# Brief: composer predictions from the agent's own turn (T3's way)

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/predict-t3-report.md`, written as you go.

## Why

Reina: T3 built and benchmarked "suggest next prompt" and it is good; take theirs in place of ours to stop spending tokens benchmarking ours. Ours (`crates/engine/src/predictions.rs`, `crates/proto/src/prediction.rs`, `PredictionSettings {enabled, harness, model, custom}` in harness-prefs.json, Keychain custom API key) runs a separate one-shot model call after each turn. T3's asks the turn's own agent, reusing its prompt cache:

- T3 source: `~/Code/t3code` (run `git fetch` first; read at `origin/main`). Commits `b24959d579` "Labs option to suggest your next prompt after Claude and Codex turns (#28047)" and `b48b8ea2a0` "prompt suggestions show after a steered turn (#33706)". Read `ClaudeAdapterV2.ts`, `CodexAdapterV2.ts`, `ProviderSessionManager.ts`, `ProjectionStore.ts`, `usePromptSuggestion.ts`, `docs/user/composer.md` there.
- Claude: start the CLI with `--prompt-suggestions` (Claude Code 2.1.322 here; in stream-json mode it emits a `prompt_suggestion` message after `result`). Take it only while that completed turn is still the latest and no new turn is running; skip continuation turns. The CLI itself skips a thread's first turn and near usage limits.
- Codex: after a turn completes (not a subagent's, not one continuing a run or held for a goal), app-server request `thread/sample` with `{threadId, expectedTurnId, prompt: CODEX_PROMPT_SUGGESTION_PROMPT, effort: "low"}` (T3's prompt verbatim), best effort: an older Codex or a sample after the user sent again just fails quietly. Codex 0.167 here.
- Delegated threads (subagents, `delegate_task` children, threads another agent drives) never ask.
- Keep the latest suggestion per chat (bounded), replace it on the next one, clear it when the person sends or a new turn starts, and never serve one for a deleted chat. Include #33706's fix (a steered turn still gets its suggestion).

## What to change

1. Engine and harnesses (`crates/harness/src/claude`, the Codex harness, `crates/engine`): the suggestion source above, delivered over the existing `WatchComposerPrediction` stream so both apps' composers keep working unchanged (ghost text, Tab fills, Esc dismisses, placeholder).
2. Remove our one-shot path: `predictions.rs`'s model call, the harness/model/custom-API settings and their RPCs, the Keychain key reads. Settings keep one switch: zgx Settings > General's "Show predictions" (and gpui's equivalent row), now meaning "suggest next prompt after Claude and Codex turns", with T3's one-line cost note adapted (one extra request that reuses the turn's cache). Old prefs with harness/model/custom fields must still load (ignore them). zgx `apps/zgx/ui/screens/settings/predictions.luau` and its test, `builtins.luau`'s Predictions entry, gpui's settings page, `crates/client` and `crates/mobile` prediction code: shrink to what the new source needs. Strings in both locales of each app.
3. Mock harness: a way to emit a suggestion after a turn (both drivers' shapes), so tests and Dev proofs need no model.

## Where and how

- Worktree: another agent is editing `apps/zgx` in the main checkout (onboarding, settings, migration, a What's New screen). `git worktree add .maestro/worktree/predict-t3 -b predict-t3 main`, then `scripts/seed-worktree-target.sh` from it before any build; build with `CARGO_TARGET_DIR=$PWD/target`. Do not merge into main: the Lead does.
- Verify: engine, harness, proto, client tests for what you touched (filters); `cargo test -p zeron-ui --lib -- --test-threads=1` (main: 2800/0); zgx UI suite (main: 1534/0, CLI at `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli-up/bin/zgx` if it exists, else build one from `~/Code/zgx` at the rev in `apps/zgx/Cargo.toml` with `--features inspect,i18n`); `zgx check` not above 1261; zgx host tests at the 5 known reds only.
- One live proof per driver is allowed on the cheapest models only: Claude `haiku`, Codex `gpt-5.6-luna` or the cheapest the installed Codex lists, low effort, in a scratch headless engine or zgx Dev 74 with its own `ZERON_DEV_ROOT`, a throwaway project folder, never signed in to Zeron, 2-3 short turns. Record the suggestion text and the extra tokens per suggestion. Everything else mock.

## Rules

Never drive Dev 60-63, 66, 68, 69, 72; never port 27654; never write under `~/.zeron`. Do not rustfmt `apps/zgx`; other Rust per file through stdin (`rustfmt --edition 2024 < f > f.tmp && mv f.tmp f`), never `cargo fmt`. No comments except a one-line why. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push, no version bump. Keep disk above 10 GB.
