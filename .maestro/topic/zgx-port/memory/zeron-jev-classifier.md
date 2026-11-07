---
name: zeron-jev-classifier
description: "TypeSafe Jev 1.14 as the compaction boundary classifier (TypeSafe or OpenRouter source), ff local main a4b89045 2026-10-18 not pushed; rule H thresholds, agent notes skip Jev, fake endpoint knob, port 8765 trap"
metadata:
  node_type: memory
  type: project
  originSessionId: 38226062-1b51-4a26-8189-ad68aa364f34
  modified: 2026-10-18T13:13:20.356Z
---

Jev 1.14 merged to local main by fast-forward to a4b89045 on 2026-10-18 (not pushed). Card w300 (w301-w304). Bench and proof live in `.maestro/topic/compact-nudge-bench/jev/` (report.md, live-proof.md, shots/).

**What it is.** Jev (TypeSafe System One) is not a chat model. You POST `state` plus typed `questions` and get probabilities back.
- Native endpoint: `api.typesafe.ai/v1/systemone`, model `jev-1.14.0`.
- OpenRouter endpoint: `openrouter.ai/api/v1/systemone`, model `typesafe/jev-1.14`.
- $0.042/Mtok input. A real call took about 1.1s and cost $0.00005.

**Engine** (`crates/engine/src/jev.rs`):
- `compaction.jev: Option<JevSource>`, which is "typesafe" or "openrouter".
- One Keychain entry per source: "Zeron TypeSafe API key" / "Zeron OpenRouter API key", account = engine data dir.
- RPC Get/SetCompactionSettings carry `hasJevKey` / write-only `jevApiKey`; an empty string removes the key.
- Questions come from `jev_questions.json`, byte-identical to the bench fixture.
- Rule H:
  - NEW if p(NEW) >= 0.55 and new_task >= 0.55
  - else CONTINUE if CONTINUE/(CARRY+CONTINUE) >= 0.85
  - else CARRY
- Agent notes never call Jev; they record CARRY with `DecidedBy::AgentNote`, because the bench showed Jev has no signal on notes.
- `ZERON_JEV_ENDPOINT` overrides the URL for proofs (`fake_jev.py`).

**Gotchas:**
- Port 8765 is mcp-agent-mail's default: other Claude sessions POST `/api/` to anything listening there. Run fakes on another port (8799 worked).
- The context reading persists across a Dev bundle restart, so the first message after a relaunch can already be past the floor.
- The OpenRouter `/api/v1/key` usage figure lags about a minute behind a call.
- TypeSafe source never tested against a live key.

**Live trial (option 1, Reina picked 2026-10-18):**
- Plan: Reina runs Jev on real chats for 1-2 weeks.
- Then collect the decisions with `jev/collect_live.py`. It is read-only against the app engine on 27654: WatchChats plus WatchDocMessages, 397 chats in 1.4s. It writes `live/decisions.jsonl` holding each record plus the next 6 turns.
- Label the decisions with two hindsight Opus labelers, the way the dataset bench did.
- Replay Sonnet on the same `record.input` for a paired comparison.
- Only then tune the CONTINUE-vs-CARRY question wording (AUC 0.77).
- No extra logging was added: the transcript record already holds the exact input, all probabilities, latency and context size.
- Volume: at Check from 200K the app made only 9 classifier decisions on Oct 17-18, so 100K was suggested for the trial.

**Open, noted only:** the agent-note row shows "Sent to the classifier", an empty Reply box and a "Jev 1.14" header although nothing was sent. Streak and Ceiling rows do the same.

**Why:** Reina asked for Jev as a cheap, fast classifier option, with both sources and tests on OpenRouter, where she has credit.

**How to apply:** change thresholds or questions only after a rerun of `run_jev.py`/`tally_jev.py`. Related: [[zeron-idle-compaction]], [[zeron-composer-predictions]] (same custom-API key pattern).
