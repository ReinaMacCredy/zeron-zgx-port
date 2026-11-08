---
name: zeron-tray-row-detail
description: "Background tray drill-in (raw output/transcript, subagent tokens, thinking level) merged local main e4f5bf6f 2026-09-29, not pushed; Claude task_progress usage semantics; subagent tokens live in child doc meta; zeron computer_click drives Dev bundles in background"
metadata:
  node_type: memory
  type: project
  originSessionId: c664f56d-6f18-46fb-9a23-746fabb66a96
  modified: 2026-10-03T23:20:40.133Z
---

Merged to local main at e4f5bf6f (branch feat/tray-row-detail, 409571cb) on 2026-09-29, not pushed. Card w123.

- Claude 2.1.284 wire (probed live): `system/task_progress` fires per subagent tool call and `system/task_notification` at the end, both with `usage: {total_tokens, tool_uses, duration_ms}` and the spawn's `tool_use_id`. `total_tokens` = the LATEST message's input + cache_creation + cache_read + output (context size, what Claude Code shows), not a cumulative sum. Tagged subagent assistant frames repeat `message.usage` per content block with partial output_tokens, so never sum them. No frame carries a subagent thinking level.
- Subagent token totals are written as tagged `ContextUsage` into the CHILD doc meta (`update_context_usage`), which `WatchDocMessages` already streams as `contextUsage`; the parent doc is untouched. Codex child `thread/tokenUsage/updated` now routes to its spawn the same way.
- 2026-10-04 (w145, 0d5da4d1 local main, not pushed): roster ROWS also show thinking + tokens chips (Reina picked option A from docs/research/tray-cards/demo.html). Tokens now live in `BackgroundUi.tokens` keyed by doc_id, one `WatchDocMessages` per run while the roster is open (decoded for `contextUsage` only); the drill-in reads that map, `AgentFeed` has no tokens field. Mock subagents emit tagged `ContextUsage` (135.5k / 88.2k) so `ZERON_MOCK_SUBAGENT=1` Dev bundles show the chip; send via `ZERON_OPEN_ROUTE=new ZERON_DRAFT_TEXT=.. ZERON_OPEN_DIALOG=background-send` on the raw binary (AX type_text does not reach the composer), then zeron computer_click the sidebar row and the pill.
- The thinking level shown is the spawn input's effort key if any, else the chat's level; Claude child inheritance is unverified.
- Shell detail shows at most the engine's last 200 lines (`TAIL_LINES` in background_output.rs).
- `generated_image_is_materialized_before_publication_and_survives_reopen` (engine e2e) fails at base 5a5d5c1a too; not a regression signal.
- Proof recipe that worked: scratch `zeron headless` on its own port + rpc_probe seeding a claude-code chat (model haiku), then a Dev bundle with `ZERON_IPC_PORT=<scratch port>` + `ZERON_OPEN_CHAT`, driven with `mcp__zeron__computer_click` (background synthetic events, x/y from its own screenshot): every click landed, unlike raw CGEvent in [[zeron-draft-proof-knobs-and-timing]].

**Why:** the token number's meaning and the carrier choice are easy to get wrong; the click path saves a knob.
**How to apply:** reuse the child-doc-meta carrier for any per-subagent live stat; drive Dev bundle proofs with zeron computer tools first. See [[zeron-session-status-and-subagent-sinks]].
