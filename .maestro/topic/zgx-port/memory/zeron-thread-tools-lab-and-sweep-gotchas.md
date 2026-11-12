---
name: zeron-thread-tools-lab-and-sweep-gotchas
description: "zeron-fork thread tools (feat/thread-tools, 2026-09-18): how to prove agent-to-agent flows on a scratch headless engine instead of the production one, the Claude MCP_TOOL_TIMEOUT ceiling, and two mechanical-sweep traps (perl /e clobbers captures; struct-field-add sweeps must skip type declarations)"
metadata: 
  node_type: memory
  type: project
  originSessionId: be94816e-b2d8-4777-afff-c036bfa4c81e
  modified: 2026-09-18T13:04:36.930Z
---

Learned 2026-09-18 building the thread tools (bundle `thread-tools`, branch
`feat/thread-tools`, decisions d25-d30).

- **Scratch engine for write-side proofs.** `ZERON_DATA_DIR=/tmp/<lab>
  ZERON_IPC_PORT=277xx [ZERON_HARNESS=mock] target/debug/zeron headless`
  serves a clean local profile at once; seed it with `rpc_probe` (`LocalDevice`,
  `Mutate createSpace/createChat/renameChat`, `QueueCommand`) and drive
  `zeron mcp --chat <id> --port 277xx` over stdio (driver:
  `/tmp/zeron-tt-lab/mcp_drive.py`). Real `claude`/`codex` CLIs work from a
  headless dev binary (they carry their own Little Snitch rules); a full
  Claude→Codex→Claude round trip took ~40s. Never point create/send tools at
  the production engine on 27654: they mint sidebar rows and spawn turns.
- **Claude Code kills an MCP tool call after `MCP_TOOL_TIMEOUT`** (default
  300000 ms, cap 1800000, read from CLI 2.1.274); a per-server `timeout` also
  exists in the mcp config. Any long-blocking tool (wait_threads) needs the
  env raised on the spawned `claude` child. Claude also defers MCP tools: the
  agent spends one `ToolSearch` call before the first zeron tool.
- **perl `s/…/…/e` with an inner `m{}` clobbers `$1/$2`** on a successful
  inner match: `continuation_of: Option<String>,` became `continuation_of: ,`.
  Compute the replacement without a second regex, or copy captures first.
- **Adding a struct field across the workspace**: sweep only literal sites
  (`^\s*field: value,` lines that are NOT type declarations, exclude lines
  ending in `Option<String>,` / `bool,`); hand-fix the read/raw mappings
  (`raw.field`, `str_field("…")`, manual Loro readers like
  `queued_from_json`) and the Loro writers (`write_queued_map`,
  `map.insert("…")`), which the sweep cannot see. Chat literals sit in 16
  files, entry literals in 17.
- **Codex fixture tests** `approvals_round_trip_as_input_requests`,
  `approval_no_answer_becomes_decline`, `models_discovers_visible_catalog_with_pagination`
  fail on this Mac when the codex test binary runs alone and pass inside
  `cargo test -p zeron-harness`; reproduced at base af1ce76c. Order/env
  dependent, not a regression signal.

**Why:** the first write-side smoke nearly went at the production engine;
the perl trap cost a compile cycle; the sweep missed three manual mappings
that would have silently dropped provenance.

**How to apply:** for any agent-facing write path, stand up the scratch
engine first; when adding a doc-resident field, grep the crate for every
manual reader/writer of a sibling field before trusting the build. See
[[zeron-fork-worktree-and-dev-bundle]] and [[zeron-fork-fmt-and-test-gotchas]].
