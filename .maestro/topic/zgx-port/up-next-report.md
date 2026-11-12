# up-next report

## Progress log
- worktree .maestro/worktree/up-next on branch up-next from main c44c0c725 created.
- seed: target/debug cloned in 74s.
- merge commit b8c2ccd87 (origin/main 7437e3e98 into up-next). Conflicts:
  - Cargo.lock (root): only zui `source` lines in [patch] entries; kept ours (ReinaMacCredy/zui 874a3e90). gpui-base cab50b0 auto-merged.
    NOTE: upstream's Linux dropped-image fix lives in zui 15ee708 (one commit on b564a34: window.rs, wgpu_atlas.rs, wgpu_renderer.rs). Our [patch."https://github.com/zeronsh/zui"] overrides it, so the fix is NOT in effect until 15ee708 is cherry-picked onto ReinaMacCredy/zui ui-driver-disabled-b564a34 and the patch rev bumped. Not done: pushing ReinaMacCredy/zui is outside this brief.
  - apps/zgx/Cargo.toml: ours (pin d4ab8d9, zeron-computer-host kept) + upstream's `scene3d` feature on zgx-script (with its comment). apps/zgx/Cargo.lock: main's + zgx-3d (cargo metadata).
  - crates/mcp/src/tools.rs, zeron.rs (modify/delete): deletion stands (as in up138). Upstream's #1307 diff there (TranscriptFollow/windows, send_message delivers before reading) is for upstream's cross-device `Zeron` client; the fork's ThreadTools in lib.rs refuse chats not on this device ("no thread X on this device"), so the relay frame cap and send-before-read failure cannot occur. Engine/rpc/sync/doc halves of #1307 merged cleanly. Not ported: windowed read_thread (would be an optimization only).
- zgx: backup branch pushed origin zeron-fork-pre-2e2334a3 = d4ab8d9eb. Rebased zeron-fork --onto 2e2334a3f from ce91055fb: 22 commits replayed (the 0f65313a3 merge of ce91055f drops out), NO conflicts. New head 499991cd1ab810d912dd88ffeecad23f0490f291. Check: `git diff d4ab8d9eb 499991cd1` equals `git diff ce91055fb 2e2334a3f` except hunk line offsets (13 files, +790/-32).
- edge (worktree, npm ci): typecheck clean; `npm test` unit 31 files / 248 tests pass, workerd 33 files / 329 tests pass (fakes for Boat/Stripe/WorkOS, no credentials).
- bump commit: 611d78cfd pins 499991cd1 (Cargo.toml + Cargo.lock, 13 sources swapped, no other lock change).
- zgx's own tests at 499991cd1 (no conflicts, so sanity only): zgx-3d all pass; zgx-script --features scene3d --test ui: scene3d 20/0, meter 1/0, gpu_view 1/0.
  - zui 15ee708 applies cleanly onto ReinaMacCredy/zui 874a3e9 (git merge-tree with base b564a34: CLEAN). Not pushed/pinned: needs Reina's OK to push ReinaMacCredy/zui.
- doc fix commit b59c4e7b9: upstream's TranscriptWindow test missed the fork's asked_at_ms/answered_at_ms on MessagePart::Input (compile error). zeron-doc then 201/0 + doc tests ok.
- zgx CLI built at 499991cd1 into scratchpad/zgx-cli-up (release, 2m18s). `zgx check ui` (luau-lsp 1.70.1): 1261 errors, 96 warnings in 702 files = main's baseline 1261.
- engine fix commit f51c00c0b: upstream's windowed_doc_messages_stream built TranscriptUpdate without the fork's `session_stats` (lib did not compile); it now tracks (context_usage, session_stats) like the fork's doc_messages_stream. big_remote_chats.rs (upstream test) imported upstream's deleted zeron_mcp::{Zeron,Tools,Origin}: rewritten to read over RpcClient (WatchDocMessages with/without `window`, targetDeviceId) and keep the relay assertions (window of 1: total/start/entry, warm < 2s, host message < 64 KiB; full 40 MiB read whole with no message > 1 MiB and no reconnects). Upstream's send_message/wait_for_turn half dropped (tools the fork lacks). Passes, 5.5s.
- zgx UI suite (new CLI): 1534 passed, 0 failed (main 1533 + upstream's new plugin_links test).
- zgx host cargo build: ok. First `cargo test` stopped at bin: 755/1 (fit_tests::a_window_resize_moves_everything_one_way, known red); rerunning --no-fail-fast.
- root: zeron-proto 452/0; zeron-harness all ok (595 lib + integration); zeron-voice 20/0; zeron-mcp 122/0; zeron-rpc 33/0 + 16/0 (1 ignored); zeron-sync --features mock-server 71/0, 11/0, 1/0; zeron-doc 201/0.
- zgx host `cargo test --no-fail-fast`: 794 passed, 5 failed; the 5 failures are exactly the known reds (fit_tests::a_window_resize_moves_everything_one_way, the_controls_slide_to_the_lights_place_in_full_screen_and_back, no_debugging_left_in_src, no_debugging_left_in_ui, a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled).
- zeron-engine `cargo test --no-fail-fast` (run while the zgx host suite built and ran beside it): 3157 passed, 4 failed. Known: agent_context_budget, flaky a_linked_worktree_is_told_of_its_own_branch_and_index (the a_watched_checkout known red passed this time). Also red under load: plugins::tests::plugins_watcher_re_signs_own_plugin_on_save, queued_attachments::queued_row_waits_for_attachment_bytes_then_sends_resolved_paths; both green 3/3 rerun in isolation, and the merge touched neither (no plugins/, queue code in its diff). big_remote_chats passes.
- zeron-ui `--lib -- --test-threads=1`: 2800 passed, 0 failed, 1 ignored (main 2799 + upstream's sound test).
- `cargo check --workspace --tests` on up-next: clean.
- disk: ~85 GB free throughout.

- Engine rerun alone (nothing else building): same 3157/4, same four. plugins_watcher_re_signs_own_plugin_on_save and queued_row_waits_for_attachment_bytes_then_sends_resolved_paths fail in a full run, pass in isolation, and fail the same way on main c44c0c725 (main checkout, `cargo test -p zeron-engine --lib --test queued_attachments`: lib 2598/2 with the same two lib reds, queued_attachments 2/1). Pre-existing, not the merge's.
- Rebase equivalence re-checked: diff of the two diffs with `index`/`@@` lines dropped is empty.
- Count attributions verified: zeron-ui +1 is #1333's new test in crates/ui/src/sound.rs (4 -> 5 #[test]); zgx UI +1 is upstream's new plugin_links test ("a pull request's link a plugin opens itself goes where links go").
- voice #1334: not cfg(windows) code (runtime `cfg!(windows)`), so it compiled and its 2 new tests ran here (voice 20/0).
- Chimes #1333 reach: it fixes only the gpui app (crates/ui/src/sound.rs). The zgx app plays chimes through its own `play()` in apps/zgx/src/settings.rs:821, still an `afplay` child on macOS (upstream's zgx app too), so the zgx app keeps the coalition/exec kernel-deadlock risk.

## Summary
- NOT in effect: upstream's Linux "texture must exist" dropped-image fix (zui 15ee708). Our [patch."https://github.com/zeronsh/zui"] to ReinaMacCredy/zui 874a3e9 shadows it. 15ee708 cherry-picks cleanly onto 874a3e9 (merge-tree CLEAN); the ask: push that to ReinaMacCredy/zui (outside this brief) and bump the 14 patch revs in Cargo.toml + Cargo.lock.
- NOT covered: #1333 chimes fix does not reach the zgx app (afplay in apps/zgx/src/settings.rs `play`); needs a port of macos_system_sound.
- Branch `up-next` (worktree .maestro/worktree/up-next) on main c44c0c725, not merged, zeron repo not pushed:
  b8c2ccd87 merge origin/main 7437e3e98; 611d78cfd zgx pin to 499991cd1; b59c4e7b9 doc test fix; f51c00c0b engine windowed-stream fix + big_remote_chats port.
- zgx: origin/zeron-fork force-pushed d4ab8d9eb -> 499991cd1 (22 commits rebased onto upstream 2e2334a3f, no conflicts); backup origin/zeron-fork-pre-2e2334a3 = d4ab8d9eb.
- Device 3D unchanged (ui.gpu_view; apps/zgx ui/src diff vs main is only upstream's plugin_links/plugins init); scene3d feature on for plugins.
- Suites: zeron-ui lib 2800/0; zgx UI 1534/0; zgx check 1261 errors (= baseline); zgx host 794/5 (the 5 known reds); engine 3157/4 (agent_context_budget + flaky linked-worktree known; plugins_watcher_re_signs and queued_row_waits red on main too); doc 201/0, proto 452/0, harness ok, voice 20/0, mcp 122/0, rpc 49/0, sync 83/0; edge unit 248/0, workerd 329/0; `cargo check --workspace --tests` clean.
- Judgment call for the Lead: upstream's crates/mcp tools.rs/zeron.rs half of #1307 not ported into lib.rs (up138 did port its predecessor's changes). Reason: the fork's thread tools refuse chats not on this device, so relay-sized reads and send-before-read cannot occur; windowed read_thread would be an optional optimization.
- Running app carries the old code until Reina rebuilds after the merge gate.
