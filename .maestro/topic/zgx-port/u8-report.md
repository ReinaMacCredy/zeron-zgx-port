# U8 report

Base commit cd7f1c3fd. Nothing is committed. Raw evidence is in `.maestro/topic/zgx-port/u8/`. "Base" below means binaries copied before my edits to `target/u8-base/` (`zeron`, `zeron-engine`, `rpc_probe`); they were built at 18:35 and 18:42, and `git diff cd7f1c3fd^1 cd7f1c3fd -- crates` is empty, so they carry the same crates as the base commit.

| # | Item | Result |
|---|---|---|
| 1 | `zeron app list` loses a live app | Fixed and proven |
| 2 | A chat on a zgx Dev cannot see its app | Fixed and proven |
| 3 | Dev apps share state | Fixed and proven |
| 4 | `target: "self"` doc | Corrected |
| 5 | Typed text in stored rows | Fixed and proven on mock runs; the run journal still holds it (owner decision) |
| 6 | Reason for a rejected command | Fixed and proven; iOS unaffected, does not show it |
| 7 | Shared-engine conflicts | Both reproduced, both fixed and proven |
| 8 | Listed failures | 5 of the 6 listed failed at base and now pass or build; `whats_new_has_features` passes at base and now |
| 9 | Disk writes | Measured: settled about 0 B/min; streaming 1.7-20 MB/min on small docs, scales with doc size; #1127 changes streaming only |
| 10 | Stale docs | Reported, 35 docs |

Changes I did not make, seen in the tree while working (the rail agent's, untouched by me): `apps/zgx/ui/ds/sidebar.luau`, `apps/zgx/ui/ds/account_row.luau`, `apps/zgx/ui/screens/engine/update.luau`, `apps/zgx/ui/screens/shell/*`, several `apps/zgx/ui/tests/*`. **`apps/zgx/ui/locales/en.json` and `zh-Hans.json` hold both of us:** my change is one line in each (`chat.composer.didnt_send_why`); the rest of those files' diff (`rail.*`, `app_rail`, the removed `star`) is not mine, so a path commit of them carries the rail agent's strings.

## 1. `zeron app list` loses a live app

**Changed:** `crates/mcp/src/ui_driver.rs` (`alive`, new `pid_taken_since`, `process_start_secs`, one test), `docs/app-api.md:126-130`.

**The fix goes one step further than "only when the pid is gone".** With a pure pid check, a crashed app whose pid a later process took would stay listed forever, and `zeron app quit` on a zgx entry would SIGTERM that innocent process. So a refused connect now removes the descriptor only if `kill(pid, 0)` fails (no such process, or another user's, which this user's app cannot be) or the process holding the pid started after the descriptor was written (more than 5 s, for clock slack). A live app whose socket refuses stays listed, and a request to it fails with the connect error.

**Windows:** no pid check exists there today, so a refused loopback endpoint still removes the descriptor as before. The doc says so. I did not add Windows process code for a port that is not this unit's.

**Proof, runtime layer,** `u8/lab/item1-repro.txt`, Dev 60 with `SIGSTOP` and its accept queue full:

```text
refused after 129 ECONNREFUSED
connect while stopped: ECONNREFUSED
fixed client list: ['Zeron Beta Dev 60']
base client list (private HOME copy of the descriptor): []
after continue, fixed client: ['Zeron Beta Dev 60']
```

The base client on a copy of the descriptor pruned it, which shows the setup still triggers the bug. New test `a_live_app_whose_socket_refuses_stays_listed`; the existing `list_prunes_dead_apps...` keeps covering a taken pid (pid 1, descriptor from 1970).

**Not run:** the Linux branch of `process_start_secs` has never executed. `cargo check --target x86_64-unknown-linux-gnu` cannot run here (no std for that target on this toolchain), so I type-checked that function alone with `rustc` against a libc rlib (exit 0, `u8/item8-final/linux-mcp.log`).

## 2. A chat on a zgx Dev cannot see its own app

**Changed:** `scripts/run-zgx-dev.sh`, `apps/zgx/src/app_api.rs`, `apps/zgx/src/dev.rs`, `docs/app-api.md`.

Items 2 and 3 are one design. Everything in item 3 keys off `HOME` inside vendored zgx crates (`app_data_dir`, `zoom_store`, the font cache), so the script now sets `HOME=$DEV_ROOT/home` for the app, the home the engine already uses. That alone puts the descriptor where a chat looks. To keep `zeron app list` from a shell working, the app also writes it to `ZERON_ZGX_SHELL_RUN_DIR` (the real `~/.zeron/run`, passed by the script). The switch goes through `dev::smoke_switch`, so a beta build ignores it.

**Proof, runtime layer,** `u8/lab/item2-matrix.txt`: standard `target/debug/zeron app launch --zgx --mock` (Dev 60), no hand relaunch. The chats' command, run secret and token file came from `ZERON_MOCK_TOOL_SERVER_FILE`, run through `u4/u5/mcp_call.py` with the engine's `HOME`, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `ZERON_DATA_DIR`, `ZERON_IPC_PORT`, `ZERON_EDGE_URL`. Each click's effect was read back from the tree.

| Chat | Call | Result | Tree after |
|---|---|---|---|
| Ask | `app_inspect list` | lists Dev 60 | |
| Ask | `app_drive` click, named | refused | `Settings` unchanged |
| Ask | `app_drive` click, unnamed | refused | `Settings` unchanged |
| Full | `app_inspect list` | lists Dev 60 | |
| Full | `app_drive` click, unnamed | refused | `Settings` unchanged |
| Full | `app_drive` click, named | `clicked @784` | `Close settings`, `Back to chats` |

`zeron app list` from the shell listed Dev 60 throughout.

**What was not run:** no model called the tool in this proof. It is the same stand-in U5 Part B used. A real chat on a zgx Dev still has no Claude login, since its `CLAUDE_CONFIG_DIR` is the lab's.

**Left behind by design:** a Dev killed by SIGTERM leaves its descriptor in `<root>/home/.zeron/run` until a chat lists there. The shell's copy is removed by the next `zeron app list`.

## 3. Dev apps share state

**Changed:** same as item 2. Shipped builds are unchanged: they do not run this script, and a beta ignores the switch.

**Proof, runtime layer,** `u8/lab/item3-proof.txt`, Dev 60 and Dev 61 at once:

```text
HOME of Dev 60: HOME=.../target/zgx-dev60/home
HOME of Dev 61: HOME=.../target/zgx-dev61/home
real folders digest before: 7f8e58474c8cd429
zoom: Dev 60 zoom 150%   zoom: Dev 61 zoom 100%
zooms file Dev 60: zeron-zgx-main 1.5     zooms file Dev 61: none
real zooms mtime: Nov 5 19:04:39 (before my launch)
collapsed before: 60=(none) 61=(none)
collapsed after toggling in 60: 60=true 61=(none)
zoom: Dev 61 still 100%; zooms file Dev 60: zeron-zgx-main 1.1
real folders digest after: 7f8e58474c8cd429
```

The digest covers path, mtime and size of every file in both real folders.

**One wrinkle:** two files in the real `zeron-zgx` folder changed at 19:40:37-39, after my launch started but before Dev 60's process existed (19:40:53). The other agent's Dev 71 (pid 42446, started 19:09 on the old script, `HOME` the real one) is the only process with that home, so I attribute them to it. That Dev keeps writing there until it relaunches.

**Side effects to know:** a Dev's terminal panel now starts with the Dev's `HOME`, and each new root builds its own font cache once.

## 4. `target: "self"`

**Changed:** `docs/app-api.md`, the `self` row: it picks the app serving the chat the same way as omitted, but counts as naming it, so a Full chat can `app_drive` it. Code unchanged. Checked by reading against `crates/mcp/src/ui_driver.rs` (`target.is_some()`); U5 logged the live `clicked @1537`. I did not repeat that call.

## 5. Typed text in stored tool rows

**Changed:**
- `crates/proto/src/computer/presentation.rs`: the owner of the wording. `computer_action_label` no longer quotes (`Typed text in Notes`, `Set a value in Notes`); `computer_output_hidden` is true for `computer`; new `computer_action_keeps_detail`, an allow-list (`scroll`, `perform_action`, `press_key`, `browser_press`, `browser_navigate`). Removed `computer_action_detail`, `ACTION_DETAIL_MAX` and the test of that truncation, since nothing else used them. Updated the label tests to the new wording.
- `crates/doc/src/parts.rs`: `stamp_computer_summary` and `computer_badge` strip `detail` through one helper, `storable_actions`. This is the storage boundary.
- `crates/engine/src/computer/js_tool/mod.rs` and `tests.rs`: `action_summary` drops it too, so the line the model and the journal get is clean. The test that pinned `{"tool":"type_text","detail":"hello world"}` now asserts its absence. The long-list test moved to `press_key`, which still has details to cut.
- `crates/ui/src/transcript.rs`: action lines come first, then the hidden check, the order mobile already had.
- `apps/zgx/src/tool_details.rs`: **removed `withheld_label` and `action_line`, and the `found.tool == "computer"` special case.** They were the duplicate of what proto now does.
- `crates/mobile/src/layout/tests.rs`: `computer_tools_take_the_desktop_label...` pinned the old quoted label; it now asserts `Typed text in App` and the secret's absence. `crates/mobile/src/layout/tools.rs` needed no edit and gets the fix through proto. Mobile computer tests: 3 passed.

**Kept:** the app name and action names. `press_key`'s key stays. `title` is what the agent wrote, not typed text, and it stays.

**Behaviour change to know:** opening a JS computer row in gpui or mobile no longer shows any stored output, only its action lines. That matches zgx.

**Proof, mock harness on a real engine.** `u8/lab/mock-computer.json` plays a `zeron computer` call whose result line carries secrets in the exact form the base engine emits, so it stands in for a real typing run. I did not run a real `typeText`: it would type into an app on Reina's Mac.

`u8/lab/item5-doc.txt`, same script on both engines:

```text
== base engine
decoded doc secrets: ['U8SECRET-typed', 'U8SECRET-v']
./data/profiles/local/docs.sqlite3-wal:3
./data/profiles/local/journals/<chat>.jsonl:3
== fixed engine
decoded doc secrets: []
{"kind":"mcp","server":"zeron","tool":"computer","input":{"app":"Notes","actions":[{"tool":"type_text"},{"tool":"set_value"},{"tool":"press_key","detail":"cmd+s"}],"title":"Sign in to Notes"}}
./data/profiles/local/journals/<chat>.jsonl:3
```

"Decoded" is the `WatchDocMessages` reset frame. The raw search is `rg --binary` over the data folder; a raw miss alone would prove little, so the base run is its control.

Rows stored earlier, on a copy of the base engine's data (the doc still holds the secret: `docs.sqlite3:3`; nothing was rewritten), row opened:

| Client | Output of the opened row | Secret in tree |
|---|---|---|
| Base gpui (control, `u8/lab/item5-gpui-base-control.txt`) | `Typed text “U8SECRET-typed” in Notes`, `Set to “U8SECRET-v” in Notes` | yes |
| Fixed gpui, Zeron Dev 78 (`item5-gpui-tree.txt`, `item5-gpui.png`) | `Typed text in Notes`, `Set a value in Notes`, `Pressed key in Notes`; Call `App: Notes` | 0, text and `json` |
| Fixed zgx (`item5-zgx-tree.txt`, `item5-zgx.png`) | `App: Notes`, `Typed text in Notes⏎Set a value in Notes⏎Pressed key in Note…` | 0 |

**Owner decision, not fixed:** the host's run journal (`profiles/local/journals/<chat>.jsonl`) still holds the script's `code` and full output, on both engines: 3 lines with the secret in this run. `crates/doc/src/parts.rs` documents that as where full text lives; it never syncs. The brief's bar was the doc and the tree. If typed text must also leave the journal, the fix site is the journal writer, and it changes what resume and `ReadToolOutput` can replay.

**Residual:** `browser_navigate` keeps its URL, which could carry a token in its query.

## 6. Engine tells a client why a command was rejected

**Finding:** the reason already existed. `resolve_command` writes it as `resolution` on the command in the doc. What was missing was transport: zgx talks RPC, reads only `WatchDocMessages` and `WatchQueue`, and `doc_messages_stream` skipped a command-only commit as an empty delta. gpui and iOS hold a doc replica (`crates/client/src/session/mod.rs:523`), which is why they have the status at all.

**Changed:**
- `crates/doc/src/schema.rs` (`command_rejections`), `crates/doc/src/transcript_delta.rs` (`CommandRejection`), `crates/engine/src/rpc.rs` (`doc_messages_stream`): a frame gets the key `commandRejections`, `[{commandId, reason}]`, the whole list, whenever it changes, even when the frame is otherwise empty. It is set on the JSON value, the way `historyPending` is, so `TranscriptUpdate` and its 25 test literals did not change.
- `apps/zgx/src/chat.rs`: a prompt remembers its command id. A rejection marks it failed at once, not at the 120 s grace, and sets the session's `notice`, a slot `store.luau` already documented and the host never filled. RPC-level refusals take the same path. Retry clears it. `expect_delivery` stays as the fallback for an older engine.
- `apps/zgx/ui/screens/chat/composer.luau`, `store.luau`, `locales/en.json`, `zh-Hans.json`: the composer's notice line says `Your message didn't send: {reason}`. No `locale_en.luau` entry: `chat.composer.*` keys are not kept there.
- `crates/engine/tests/e2e.rs`: new test `a_rejected_command_reaches_the_transcript_watch_with_its_reason`, passes (1). PR #1127's change mask (item 9) could plausibly stop this frame, since it stops publishing on a command-only commit, so this needed a check that fails then. `usage_envelope_is_compatible_with_old_hosts_and_readers` in `transcript_delta.rs` gained one assertion that an old reader ignores the key.

**iOS, what I checked (read only, nothing run on a device):** `apps/ios` has no `WatchDocMessages` or `QueueCommand` in Swift; it goes through UniFFI (`Core/Generated/zeron_core.swift`) and `crates/client`. Its Rust decoders, `session/background.rs` and `subagents.rs`, read `TranscriptUpdate` with serde, and `rg deny_unknown_fields` over `crates/doc`, `crates/client`, `crates/mobile` and `apps/ios` finds nothing, so an old client ignores the key. **iOS does not show the reason:** `rg resolution crates/mobile/src` has no hit for commands, so it still only reads the status. Fix site if wanted: the pending row in `crates/client/src/session/mod.rs:987`.

**Proof, runtime layer,** `u8/lab/item6-proof.txt`, `item6-zgx.png`: zgx mock Dev 61, a project on `git init` with no commit, a message typed and sent through the app:

```text
['commandRejections','contextUsage','replayBaseline','reset']
[{"commandId":"e8fb118d-...","reason":"git: fatal: invalid reference: HEAD"}]
@820 button "Not delivered — send again"
full text: Your message didn't send: git: fatal: invalid reference: HEAD
retry while the repo is still empty: same line, rejections now 2
commit in the repo, retry: the line goes, the turn runs, title "hello empty repo"
```

The failed state came within the 6 s I waited, not at 120 s. The reason reads as git's words because that is what the engine holds; a friendlier sentence would be an engine change at `materialize_worktree`.

**One edit came after that run:** `p.command = None` in `retry`, which closes a small window where a frame for the old command could fail a retry in flight. It is covered by compile and the zgx unit tests, not re-driven live.

## 7. Shared-engine conflicts

Reproduced both with both clients on one engine: a gpui app and a zgx app (`ZERON_ZGX_ENGINE_PORT` and `_DATA` pointed at the gpui's, `ZERON_ZGX_ENGINE_SPAWN=0`). `u8/lab/item7-base.txt`, `item7-fixed.txt`.

### Notification toggles revert

**Cause:** gpui's `SettingsStore` keeps every setting in memory and each save writes the whole file; zgx patches its three keys into the same `ui-settings.json`. gpui's next save of anything put its stale copy back.

```text
base gpui:  after zgx turns it off: notificationsEnabled= False
            after gpui saves anything else (set theme): notificationsEnabled= True
fixed gpui: after zgx turns it off: False; after gpui saves: False; after gpui saves again: False
```

**Changed:** `crates/ui/src/settings.rs`. `flush_latest` calls `adopt_disk_changes` first: a key another writer changed since this store last knew the file, and this store has not changed, is taken. On a key both changed, gpui's own wins. One new test.

**Limit:** gpui learns of the change at its next save, not live. Its own switch showed off once it had saved. Until then it shows the old value, and it still never writes it back. Live following would need a file watch; I did not add one.

### Registry agents hidden from gpui

**Cause:** deliberate upstream gating. `descriptors_for` leaves registry agents out unless a client asks with `includeRegistry`, because older clients read harness ids strictly. zgx asks; gpui never did. This gpui decodes `acp.*` already (`HarnessId::Registry`).

**Changed:** gpui asks at its catalog sites: `pickers.rs`, `shell/skills.rs`, `settings/agent_profiles.rs`, `settings/harnesses.rs` (load and toggle), `review.rs`. `voice.rs` only looks for Codex, so I left it. `crates/client` (iOS, the older-client case) is unchanged.

```text
base gpui, model picker:  Mock,Claude Code,Codex,Devin,Grok,Pi,Muse Code
fixed gpui, model picker: Mock,Claude Code,Codex,Devin,Grok,Hermes,Pi,OpenCode,Muse Code,U8 ACP
fixed gpui, Settings > Providers: Switch "U8 Own Agent" toggled=true
```

Hermes and OpenCode also differ between those two lists. They are not registry agents and I did not investigate why; I do not claim them for this change. `U8 ACP` is `crates/harness/tests/fixtures/fake-acp.sh` added by `AddOwnAgent`, the call zgx makes. `U8 Own Agent` (`/usr/bin/true`) shows on Providers but gets no picker row, which I read as its having no models; I did not confirm that from the code.

**Not run:** no chat sent through a registry agent from gpui, and icons there are the generic bot (`pickers.rs:9924`).

## 8. Recheck of listed failures

All 6 were reproduced at the base commit or checked there (`u8/item8-base/`, status clean except the three untracked folders). Finals are in `u8/item8-final/`. **None of the test failures was a product bug: each read this Mac's real home or the parent Zeron's environment.** So every test fix isolates the test from the machine; none drops an assertion.

| Check | At base | Cause | Now | Change |
|---|---|---|---|---|
| `device_hub` tests (2) | 126 pass, 2 fail | `~/Library/Android/sdk` exists here, so Android counted as available | 128 pass | Tests use `ios_only()` platforms: `device_hub/mod.rs`, `agent.rs` |
| `registry::antigravity` | Filter matches 0 tests; the real one, `registry::tests::antigravity_server_path_controls_detection_and_enablement`, fails only with inherited `ZERON_DATA_DIR` | It found the real `~/.zeron/adapters/antigravity-acp`. This shell runs inside Zeron and inherits `ZERON_DATA_DIR=~/.zeron`; with a clean env all 33 pass | 33 pass, 1 ignored, also in the inherited env | The test's child removes `ZERON_ADAPTERS_DIR` and `ZERON_DATA_DIR`: `registry.rs` |
| acp `all_acp_harnesses_use_project_scoped_session_command_updates` | Fails | Antigravity listed 29 commands from the real `~/.gemini` skills | Whole acp suite 89 pass | Antigravity gets a temp home via `with_launch`, that harness only: on all of them Devin returned 182 commands. `tests/acp.rs` |
| claude `shared_skill_colliding_with_builtin_keeps_file_delivery` | Fails | Global skill entries here are 1750 + 1426 + 1158 = 4334, over `MAX_DISCOVERY_ENTRIES` 4096, and project roots scan last, so the test's project skill was never reached | Whole claude suite 50 pass, 5 ignored | Temp config via `with_launch`: `tests/claude.rs`. **The same limit hits the real app, see Incidental findings** |
| mobile `whats_new_has_features` | 1 pass | Nothing to fix | 1 pass | None |
| `--all-features` examples build | Fails | See below | `cargo build --workspace --all-features --examples --keep-going`: exit 0, 0 errors (`examples-after.log`) | See below |

**Examples build, what was wrong:**
- `crates/ui/src/shell.rs`: two helpers named `fixture_open_browser` and a missing `gpui::point`, which stopped every example. The second helper is now `fixture_open_browser_at`; `browser-annotation-fixture.rs` calls it.
- Five examples still called `serve_ipc` with 2 arguments: `computer`, `computer-settings`, `computer-preview`, `pull-request`, `tool-images`. They now pass their `ui` folder, as the examples already on the new signature do.
- `subagent-fold-fixture.rs` lacked `output_lines`.
- `session-card-fixture.rs` and `right-panel-fixture.rs` set `github_star_banner_dismissed`, a setting that no longer exists; line removed.
- `right-panel-fixture.rs` used `settings::FILES_PANEL_DEFAULT`, removed when Files became a pane tool tab. I put its last value, 286.0, inline.

**Not run:** the examples compile; none was executed. `right-panel-fixture` drives the old right-hand files panel by coordinates (overridable with `ZERON_RIGHT_TREE`), so it may need those overrides or a rewrite to prove anything today. I did not look further; that is a fixture's upkeep, not this list.

**Also note:** my first `--all-features` log in `item8-base/` is not a base result, as it compiled against my half-applied edits (`computer_action_keeps_detail` errors). The base failure is established from HEAD's sources: the same call sites and the duplicate helper are in `cd7f1c3fd`.

**Other test results on the final tree:** proto computer 110, doc lib 195, mcp `ui_driver` 17, engine js 30, engine rpc 51, e2e rejection 1, ui settings 229, ui computer 311 (1 ignored), mobile computer 3, zgx Rust `tool_details i18n_tests dev:: chat::` 55. `cargo build -p zeron` exit 0. **Not run:** the Luau tests, as the only `zgx` CLI is under `target/zgx-lab`, which is off limits; and the full suites of root or zgx. After those runs I only removed comment lines, then re-ran `cargo check` (see Handback).

## 9. Disk writes

**Result: since `fold_pending` was removed, a settled engine writes about 0 B/min and the registry does not grow on a `local_only` engine. A streaming chat still rewrites its whole doc about once a second, so its cost is the doc's size.** No code changed for this item.

**Method:** `u8/lab/disk_writes.py` (`ri_logical_writes` and `ps` DISKIO of the engine pid, per window), the engine only, as the brief asked, so the rail agent's Luau reloads do not count. Logical is what the engine wrote; DISKIO is what reached the device. Raw: `u8/lab/item9.jsonl`, `item9-fast.jsonl`. The mock stream is the load; no model was called.

| Phase | Dev 62, 340 ms deltas, 180 s: logical / DISKIO (B/min) | Headless, 40 ms deltas, 120 s: logical / DISKIO (B/min) |
|---|---|---|
| Idle, fresh engine, 1 chat | 10,881 / 0 | 2,031 / 0 |
| Streaming, short chat, watched | 1,741,219 / 0 | 3,068,476 / 647,011 |
| Idle after a long chat settled | 0 / 0 | 0 / 0 |
| Streaming, long chat, watched | 11,916,177 / 8,242,024 | 13,747,853 / 9,887,155 |
| Idle, 300 more chats in the registry | 0 / 0 | 0 / 0 |
| Streaming, long chat, 300 more chats | 13,943,035 / 9,624,463 | 20,193,148 / 15,831,402 |
| Idle again | 0 / 0 | 0 / 0 |

**What the writes are:** `rewritten` in the jsonl counts snapshot rows whose `saved_at` changed. In the Dev run's long-chat window the chat doc (172 KB) was written whole 174 times in 180 s, about once a second; the registry 18 times, about every 10 s, only while streaming. These are the same two writers the 2026-10-23 audit named (`ChatPersistence` export every 1 s, `touch_session` heartbeat into a full registry save), and both are still there.

**The question behind `fold_pending`:** its bug was a registry whose `pending` queue never drained, so the row kept growing and every save got bigger. Here the row stays flat over its rewrites: 11,709 B to 11,538 B across 18 saves, and 768,801 B to 768,628 B across 18 saves with 300 more chats. I read the row's size, not `pending` itself. Windows are 2-3 minutes, so slow growth would not show.

**What this means on a real chat, by arithmetic and not measured:** one snapshot a second means a 6.3 MB chat costs about 6.3 MB/s while streaming, as the October audit measured on the real store. A 1.47 MB registry adds about 147 KB/s. So the old order of magnitude can still happen during a turn on a big chat; it no longer happens at rest.

**Limits on this result:**
- Devs have a dead edge, so this is a `local_only` engine. October's real profile is signed in; a signed-in engine and Reina's real store were not measured, by the brief's rule.
- The mock stream is slow next to a fast model, and the largest doc here is 280 KB.
- One Dev window reports DISKIO 0 while logical is 1.7 MB/min: short-lived lab engines can show that (noted in the memory file), so read logical as the main number.

**PR #1127, read only on the remote (`gh pr view`, `gh pr diff --name-only`), not merged, not run:** open, 72 files, +21151/-1254. Its claims: a snapshot delta log takes a 5 MB chat from 5.0 MB/s to 1.1 KB/s, and S-stream disk from 31.6 MB to 4.0 MB. These are its own numbers, not checked by me.
- **It changes the streaming answer, not the settled one.** Settled is already about zero here. Streaming's whole-doc rewrite is exactly what it targets.
- `crates/doc/src/registry.rs` is not in its file list (`crates/sync/src/store.rs` is), so I expect the registry's 10 s rewrite to remain.
- Its own open idle regressions are wakeups and PSS, not disk.
- **It overlaps this unit's edits** in `crates/doc/src/parts.rs`, `schema.rs`, `transcript_delta.rs` and `crates/engine/src/rpc.rs`. Its change mask could stop publishing on command-only commits, which would silently kill item 6. The e2e test from item 6 fails if that happens.

**Owner's call:** nothing here blocks the port on disk. Taking #1127 is a merge decision with the conflicts above.

## 10. Stale docs

Report only, nothing edited: **`.maestro/topic/zgx-port/u8/docs-audit.md`**, written by a read-only lane, each claim with path:line and its evidence. 35 of 90 docs have at least one false claim, most misleading first:

1. `docs/PARITY.md`: a snapshot from "after M6". Its Deferred list and Summary are wrong on most counts: "always-dark theme", macOS packaging not executed, Cursor over ACP, mobile out of scope, "40 done · 6 partial" (44 on its own table).
2. `docs/reference/ci.md`: describes upstream's `ci.yml`, which this tree and `reina/main` do not have.
3. `docs/program-status.md`, `docs/app-api.md`, `docs/mobile-polish.md`, `docs/background-processes.md`, `docs/harness-skill-completion.md`, `docs/reference/message-queue.md`, then 26 more in the file.

The lane was told to skip the two `app-api.md` passages I own; its other `app-api.md` findings are not fixed here, as the brief asked for report only. Not re-verified by me beyond reading the file's first sections. The lane says about 20 of its claims were re-read against code.

## Left behind

All my Devs and lab engines are quit: no process under these paths after the last proof (`ps`), and `zeron app list` no longer shows them. Beta 38436, Dev 66, port 27654 and `target/package-beta`, `target/zgx-lab` were not touched.

The guard blocks recursive deletes and moves to the Trash, so these stay for you to remove:

| Folder | Size |
|---|---|
| `target/zgx-dev60` (existed before me, reused) | 396M |
| `target/zgx-dev61` | 395M |
| `target/zgx-dev62` | 402M |
| `target/macos-dev78` | 892M |
| `target/u8-lab` | 333M |
| `target/u8-base` | 764M |

`target/zgx-dev60/home/.zeron/run/ui-57320.json` is a stale descriptor from a killed Dev, inside that folder only.

## Handback

**Status:** DONE. Every item has a result. Nothing is committed.

**Claim:** items 1, 2, 3, 5, 6, 7 are fixed and proven on Dev. Item 4's doc is corrected. Item 8's 5 failures are fixed in the tests or examples, and the sixth passes. Item 9 is measured with #1127 read. Item 10 is listed.

**Proof:**
- Runtime, Dev or lab engine: items 1, 2, 3, 5, 6, 7 and 9, each with its command and output above, against base binaries where a control applies. Item 5's source is a mock playing the engine's result line, not a real `typeText`.
- Unit and integration: the counts at the end of section 8.
- Build: `cargo build --workspace --all-features --examples --keep-going` exit 0; `cargo build -p zeron` exit 0.
- Compile after the last comment trim: `cargo check -p zeron-doc -p zeron-mcp -p zeron-proto -p zeron-ui` exit 0; `cargo check -p zeron-zgx` exit 0 (`u8/item8-final/check-after-comments.log`, `zgx-check-after-comments.log`).
- Doc read against code: item 4. Read-only lane: item 10.

**Assumptions not verified:**
- Base binaries carry the base crates, from `git diff cd7f1c3fd^1 cd7f1c3fd -- crates` being empty, not rebuilt.
- The real `zeron-zgx` writes at 19:40 came from Dev 71, by elimination.
- `U8 Own Agent`'s missing picker row is from having no models.
- A bigger or signed-in store behaves as item 9's arithmetic says.

**Residual risks:**
- `crates/ui/src/settings.rs`: gpui adopts another writer's setting only at its next save, and shows the old value until then.
- A key both clients change: gpui's wins.
- Linux `process_start_secs` has never run.
- `p.command = None` in `retry` is not re-driven live.
- Rollback: each item is separate paths apart from `docs/app-api.md`, `chat.rs` and the two locale files. Reverting item 5 restores stored typed text. Luau tests were not run on `composer.luau`.

**Commit care:** `apps/zgx/ui/locales/en.json` and `zh-Hans.json` hold the rail agent's strings too. `apps/zgx/src/*` may also hold the rail agent's host edits, since `main.rs` and others are modified in the tree by someone else. Check hunks, not paths.

**Incidental findings, not fixed:**
- **`crates/harness/src/skills.rs`, `discover_at`:** it scans global roots first and stops at 4096 entries. This Mac has 4334 global entries, so the real app can silently lose project skills. By count and code order; not proven in the real app.
- This Zeron-hosted shell leaks `ZERON_*` into every test: `ZERON_DATA_DIR=~/.zeron`, `ZERON_IPC_PORT=27654`. The base and named test runs inherited them. I saw no write to the real store and cannot prove none. Later runs used a cleaned env. Agents working from a Zeron chat need this in `AGENTS.md`, or the test harness should clear them.
- The run journal keeps typed text (item 5). `browser_navigate` keeps its URL, which may carry a token.
- `docs/app-api.md` has other false claims, in the audit, not fixed here.
- `right-panel-fixture.rs` likely no longer proves anything (section 8).
