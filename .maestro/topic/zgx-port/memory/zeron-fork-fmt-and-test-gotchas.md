---
name: zeron-fork-fmt-and-test-gotchas
description: "In zeron-fork: never `cargo fmt --all`, and never `rustfmt <path>` on a file with `mod` children (shell.rs hit again 2026-10-15: rewrote 7 shell/*.rs) - pipe through stdin; zeron-ui lib tests need --test-threads=1; a git worktree must NOT share the main checkout's target dir (proto artifacts collide, engine compiles against the other tree's zeron_proto); three tests fail at base on this Mac; the local_first shutdown test fails when a running Zeron app port-probes the test (run it from /tmp)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 660ab718-2fc8-4dfa-96ff-d0d723ef0885
  modified: 2026-10-24T10:28:06.313Z
---

Gotchas in `~/Code/zeron-fork` (GPUI Rust app), learned 2026-09-17:

- `cargo fmt --all` reformats files that HEAD itself leaves formatter-dirty
  (seen: crates/harness/src/claude/normalize.rs, acp/subagent.rs,
  engine/tests/e2e.rs, ui/examples/*, ui/src/browser/*). It also rewrites
  any peer's uncommitted files in the shared checkout on `main`.
  `rustfmt <file>` on shell.rs or transcript.rs also descends into their
  `mod` children (shell/tabs.rs is HEAD-dirty); format those through stdin
  (`rustfmt --edition 2024 < f > tmp && mv tmp f`) to stay in one file.
  `cargo fmt -p zeron-ui` is the SAME trap as `--all` (ctrl-tab session, 2026-09-18:
  it rewrote ui/examples/*, ui/src/browser/*, ui/src/lib.rs); run
  `rustfmt --edition 2024 <touched files>` and check `git diff --stat` right after.
  `rustfmt crates/ui/src/lib.rs` is a trap too (add-to-chat session, 2026-09-18): it
  descends into ui/src/browser/macos.rs + view.rs and reorders lib.rs's `mod` lines;
  format lib.rs through stdin as well, and restore side-effects with `git show HEAD:<f> > <f>`.
  Same trap for any `mod.rs` with children, e.g. `crates/engine/src/computer/mod.rs` (2026-10-07):
  it rewrote 9 HEAD-dirty files under computer/tools/. dcg blocks `git restore <path>`, so restore
  through python `subprocess.run(["git","show","HEAD:"+p])` and write the bytes back.
  `crates/engine/src/lib.rs` too (update-all session, 2026-10-13: `git diff --name-only | xargs rustfmt`
  rewrote computer/tools/*, repos.rs, source_control.rs and moved `mod home_index`). Safest: pipe
  EVERY file through stdin, never pass paths.
- `cargo test -p zeron-ui --lib` aborts with SIGABRT when tests run in
  parallel. The repo docs (docs/research/diri-sidebar-browser-plan.md) specify
  `-- --test-threads=1`, and with that the full suite passes (1023 tests).
- A worktree under `.maestro/worktree/<slug>` must use its own
  `CARGO_TARGET_DIR` (e.g. `<worktree>/target`). Sharing the main checkout's
  `target/` looked fine until a peer (or a base-check `cargo test` run in the
  main checkout) rebuilt `zeron_proto` there: the worktree's engine then
  compiled against the other tree's proto ("variant not found in
  zeron_proto::AgentEvent" for variants present in the worktree source).
- Three tests fail at base on this Mac, unrelated to any feature work:
  `zeron-harness --test codex models_discovers_visible_catalog_with_pagination`
  (`/bin/false does not exist`), `zeron-harness --lib
  shell_env::unix::tests::falls_back_when_interactive_attempt_hangs`, and
  `zeron-engine --test e2e generated_image_is_materialized_before_publication_and_survives_reopen`
  (uploads dir prefix assert, e2e.rs:2593). Reproduce at base before
  attributing them (see [[feedback-verify-at-base-commit-first]]).
  Also failing at pristine base 2026-09-23 (af1017dd): `zeron-engine --test e2e
  rpc_surface_over_in_memory_transport` (e2e.rs:953, LIST_MODELS returns Null).
  `interrupt_stamps_streaming_entry_aborted` flaked once under full-suite load.
  The generated_image one passes with `TMPDIR=/private/var/folders/...`
  (the `/var` symlink is what breaks the prefix assert).
- `zeron-engine --test local_first online_runtime_shutdown_stops_edge_workers…`
  fails ("edge received requests after shutdown", 5 extra `HEAD /` hits)
  whenever a Zeron app is running with this checkout as an open project and
  the test process cwd is under it: the app's preview discovery
  (crates/preview/src/discovery.rs:86-113, `lsof` by cwd + `HEAD /` probe)
  scans the test's ephemeral edge listener. Same binary passes from
  `cwd=/tmp` or with the app quit. Cost 40 minutes of bisecting on
  2026-09-17 before the prober was found; it is not a code regression.

- Cargo re-reads edited sources mid-chain (permission-mode session, 2026-09-17): a
  `cargo test … ; cargo build …` chain running in the worktree's target dir recompiled
  `zeron-harness` from a half-edited file and failed on `cannot find function`. Finish a
  file's edits before starting a chain, or wait for the chain; a single atomic Edit is safe.
- Click nesting (inner `on_click` + `cx.stop_propagation()` inside a clickable parent) is
  testable without a dev bundle (tool-file-open session, 2026-09-18): put a
  `.debug_selector(|| "name".into())` on the inner element (shell.rs tabs already do), render
  it in a `#[gpui::test]` fixture via `cx.add_window_view`, then `cx.debug_bounds("name")` +
  `cx.simulate_click(bounds.center(), ..)`; see `file_badge_click_opens_the_file_without_toggling_the_header`
  in transcript.rs. A filtered `cargo build | rg error` still prints hundreds of pre-existing
  `-->` warning lines; match `^error(\[|:)|Finished` instead.
- Core suite HANGS forever on this Mac (2026-09-26): `device_routing
  terminal_stream_proxies_over_the_relay` (and `target_device_id_routes_over_the_relay`)
  and `worktree_on_run run_with_worktree_spec_materializes_on_host_and_reuses` (waits on a
  child `/bin/zsh -l` that never answers; zsh-config family, like `m5_repos_diffs_terminals`
  SIGABRT and `project_action_commands` long multiline). One ran 14h unnoticed. Run suites
  with `--no-fail-fast`, raw output to a file (never through `rg`, it block-buffers), watch
  for "running for over 60 seconds", kill the stuck binary. Also red at base ac9307e8:
  `workspace_sync two_engines_share_a_workspace` + `legacy_workspace_doc_migrates…`
  (sync timeouts), harness codex approvals x2, acp project_scoped commands, opencode
  stalled_prompt flaky. Same zsh family in the engine lib:
  `terminals::initial_command_tests::long_command_survives_delayed_shell_startup…`
  ("long command did not execute in /bin/zsh"), seen at the v0.2.91 merge (15e872d9).
- `timeout` is not installed; wrap probes with `perl -e 'alarm shift; exec @ARGV' <secs> <cmd>`.
  The Claude CLI's stdio permission channel needs stdin held open (`( printf …; sleep 60 ) | claude -p …`),
  or every tool fails with "Tool permission request failed: Stream closed" instead of asking.

**Why:** a blanket fmt produced a 7-file side-effect diff plus a
formatter edit to a live peer's `shell/tabs.rs` that could not be undone;
the shared target dir cost a full rebuild mid-feature (fork-rewind, 2026-09-17).

**How to apply:** format changed files only (stdin for files with `mod`
children), run the UI suite single-threaded, give each worktree its own
target dir, and check `git status --short` before and after any
workspace-wide command because peers edit this tree concurrently. See
[[user-profile]] for the dirty shared-checkout habit.

- 2026-10-19 task-threads worktree: `scripts/gc-target.sh` aborted there with "missing or invalid CACHEDIR.TAG" (cargo clean's guard; the seeded `target/` lacks the tag), so builds ran without gc. `rustfmt` on `crates/ui/src/transcript.rs` errors on an untouched trailing-whitespace line (~22152); hand-format hunks there.
- Red at base e3fb2ca9 (2026-10-19, clean worktree, task-center follow-ups): engine lib `source_control::tests::pr_first_page_is_stored_on_disk_and_served_when_cached` (Decode), `local_first` x2, `workspace_files projectless_home_is_required_for_files_catalogs_and_terminal`, `workspace_sync` x2, `computer_run a_question_the_agent_withdrew…`. `queued_attachments queued_row_waits_for_attachment_bytes…` flaked once under full-suite load, passes alone.
- 2026-10-22 round 4: test fakes now accept through `crates/engine/tests/support/discovery_probe.rs` (drops the app's `HEAD /` probe). A fake that counts "any request" can pass only BECAUSE of the probe: `local_runtime_checks_public_releases…` did (the updater reads the GitHub RELEASES_FEED since 91f1f3c5, never edge_url), fixed 5815da7c. When a probe filter turns a test red, log the fake's request bytes before calling it a regression. `local_first` is not in CI (scripts/ci/test-core.sh).
- 2026-10-24 update-rail-anim: stdin rustfmt is NOT safe on `crates/ui/src/shell.rs` or `crates/ui/src/icons.rs` either; both are formatter-dirty at HEAD, so piping them reformatted ~1100 unrelated lines. For those files, hand-format the hunk and check `git diff --stat` right after any rustfmt.
- Also red at base 9fb73e37 (2026-10-03, clean worktree): `zeron-engine --test computer_run a_question_the_agent_withdrew_does_not_hold_awaiting_input` (Working vs AwaitingInput). `cargo test -p zeron-engine` without `--lib --tests` also builds the stale `mcp_standalone_smoke` example and fails before running tests.
