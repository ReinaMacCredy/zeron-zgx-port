# Docs audit: claims false for this fork

Tree: local `main` at cd7f1c3fd, `Cargo.toml` version 0.2.132, read 2026-11-05. Report only; nothing built, run or edited outside this file. Scope: `docs/**/*.md` minus `docs/research/**`, 90 docs. Skipped as instructed: `docs/app-api.md` line 154 and lines 126-127. Evidence is file:line in this tree unless it says otherwise.

Count: 35 docs with at least one false claim, ordered most misleading first. Dated measurements and incident narratives are not counted, and "uses gpui" is not treated as false.

How it was checked: PARITY, ci, program-status, pi and app-api were read and checked directly. The other docs went to three read-only lanes that returned this same evidence format. About 20 of their claims were re-read against code (harness-skill defaults, message-queue default and labels, image limits, preview port, iOS transcript class, Windows WebView2, sidebar_compact default, is_frost, background-processes a11y and strings, context ring, projectless cwd, storage link state, run journal tail scan) and all held, with one wording correction at `docs/image-preview.md:26`. Two lane items were reclassified as not false (`docs/memory-plan.md:139-140`, `docs/mobile-rewrite.md:5`). The rest are as the lanes reported them.

## docs/PARITY.md

The whole doc is a snapshot from "after M6". Its Deferred list and Summary are wrong on most counts.

- `docs/PARITY.md:12` "always-dark theme". False: `crates/theme/src/lib.rs:43-50` (`Appearance::{Light,Dark}`), `crates/theme/src/builtins.rs:286` ("Zeron Light"), `crates/ui/src/settings/appearance.rs`. The stale module comment `crates/ui/src/lib.rs:8` repeats the claim.
- `docs/PARITY.md:12` "Deferred: frameless-inset/traffic-light chrome". False: `crates/ui/src/lib.rs:563-568` (`TitlebarOptions`, `appears_transparent: true`, `traffic_light_position`).
- `docs/PARITY.md:12` "macOS packaging not executed", and `docs/PARITY.md:103` "config + steps in `dist/` only (needs a Mac)". False: `scripts/package-macos.sh`, `.github/workflows/release.yml:65-107` (macOS job, notary, dmg), tags through `v0.2.136`.
- `docs/PARITY.md:104` "Engine hardening: single-instance lock" listed as deferred. False: `crates/engine/src/instance_lock.rs:1`, `crates/engine/src/lib.rs:315`. The doc contradicts itself at `:46`.
- `docs/PARITY.md:12` "Deferred: ... single-instance lock" (window shell). False as far as a second app sharing a data dir goes: `crates/engine/src/lib.rs:326-328`, the headed app takes the same lock before binding its IPC port. Focus-the-existing-window behavior was not found (`rg -n 'focus_existing|try_activate|second instance' crates/ui/src crates/cli/src`: zero, only an unrelated logging comment), so that narrower reading stays deferred.
- `docs/PARITY.md:14` "sidebar (208–400)". False: `crates/ui/src/settings.rs:55` `SIDEBAR_MIN = 242.0`.
- `docs/PARITY.md:14` "right Changes pane (360–760, 52% cap)". False: no 760 or 52% cap. `crates/ui/src/shell.rs:2005` `right_pane_max_width = viewport - sidebar - chat_floor`; `rg -n '0\.52' crates/ui/src` hits only unrelated colors and a background gain.
- `docs/PARITY.md:23` "Gap: prefers-reduced-motion switch". False: `crates/ui/src/motion.rs:17-22` (`ReduceMotion`, OS setting or preference), `:124`.
- `docs/PARITY.md:38` "markChatSeen accepted as a no-op (unseen markers UI-local)". False: `crates/engine/src/rpc.rs:1183-1186` ("Synced seen marker (LWW + monotonic guard)"), handled at `:3437`.
- `docs/PARITY.md:38` "`SetChatConfig` ... not yet exposed as a Mutate op". False: `crates/engine/src/rpc.rs:1172`, `:3414`; sent by `crates/client/src/model_switch.rs:73`.
- `docs/PARITY.md:46` "Gaps: login-shell PATH capture for the headed app". False: `crates/harness/src/shell_env.rs`, `crates/engine/src/registry.rs:1308-1310` (`shell_env::prewarm`).
- `docs/PARITY.md:59` "Cursor (ACP) ... Shared `AcpHarness` spec; `cursor-agent acp`". False: `crates/harness/src/cursor/mod.rs:1-3` ("PINNED `@cursor/sdk` via a thin zeron-owned Node shim ... NOT over ACP").
- `docs/PARITY.md:59` "`cursor/ask_question` → requestInput". False: `crates/harness/src/cursor/mod.rs:27-30` (the tool is disallowed at agent creation, "Known gap vs the ACP surface"). The live-verified note describes the removed ACP path.
- `docs/PARITY.md:96` "Token-usage display dropped ... no doc `tokens`". False: `crates/ui/src/usage.rs:137`, `:335` (token metrics on the Usage page), `crates/ui/src/session_stats.rs:142`, `crates/doc/src/schema.rs:559`, `:573-579` (`contextUsage` with `tokens` in doc meta). `docs/PARITY.md:70` "`tokens` dropped per §8" fails on the same schema lines. "no WatchUsage" and "no profile heatmap" hold (`rg -n 'WatchUsage|heatmap' -i crates/ui/src crates/engine/src`: zero).
- `docs/PARITY.md:100` "Mobile app: out of scope for the native rewrite so far". False: `apps/ios`, `apps/android`, `crates/mobile`, `.github/workflows/testflight.yml`, `.github/workflows/android.yml`.
- `docs/PARITY.md:109` "40 done · 6 partial". False on its own table: `awk 'NR<108' docs/PARITY.md | rg -c '^\|.*\| done'` gives 44.
- `docs/PARITY.md:53-64` harness table lists 8 rows and omits `Fx`, `Opencode`, `Antigravity`, generic `Acp`, all in `crates/proto/src/agent.rs:71-93`. Omission, not a false sentence, but an agent reading the table gets the wrong set.
- Checked and still true: terminals 1MB/32/30-min (`crates/engine/src/terminals.rs:44-47`), 3MiB diff cap (`crates/engine/src/diff_sync.rs:70`), Pi 0.85.1 (`crates/harness/src/pi/mod.rs:155`), Hermes no effort ladder (`crates/harness/src/acp/mod.rs:525-527`), crash shield and parent-PID watchdog still absent (`rg -i 'shield|getppid|parent_pid' crates/engine/src crates/cli/src`: no such mechanism). Idle reaper at `:47` and `:105`: `crates/harness/src/codex/mod.rs:2051` mentions "the host's idle reaper", but no reaper was located in `crates/engine/src`, so left unjudged.

## docs/reference/ci.md

The doc describes upstream's CI. `origin/main` has these workflows, this tree and `reina/main` do not (`git ls-tree --name-only reina/main .github/workflows/`, 13 files; `git cat-file -e origin/main:.github/workflows/ci.yml` succeeds).

- `docs/reference/ci.md:3-4` "Pull requests, `main` and the merge queue all go through one workflow, `ci.yml`". False: `git ls-files .github/workflows/ci.yml` empty. Suites trigger themselves: `.github/workflows/macos.yml:3-4`, `ui-tests.yml:3-4` have their own `pull_request`.
- `docs/reference/ci.md:6-11` plan and admit jobs. False as running jobs: `rg -n 'admit' .github/workflows` zero; `scripts/ci/plan.py:4` and `admit.py:7` name a `ci.yml` job that does not exist here. The scripts are orphans.
- `docs/reference/ci.md:12-15` "Each is a reusable workflow". False: `rg -n 'workflow_call' .github/workflows` hits only `cursor-compatibility.yml:23`.
- `docs/reference/ci.md:53` "Nightly (`ci.yml`, schedule)". False: only `cursor-sdk-update.yml:3` and `release-profile-tests.yml:9` have `schedule`.
- `docs/reference/ci.md:61` "Weekly (`weekly-tests.yml`)". False: file absent (`git ls-files` empty).
- `docs/reference/ci.md:200` "CI emergency (`ci-emergency.yml`)". False: file absent; `scripts/ci/emergency.py:4` still names it.
- `docs/reference/ci.md:216-227` repository variables `CI_BUDGET_*`, `CI_ADMISSION`, ... False as live config: `rg -n 'CI_BUDGET|CI_ADMISSION|ci:full' .github/workflows` zero. Labels `ci:full`, `ci:priority`, `ci:lock` (`:87`, `:188`, `:192`) have no reader in workflows either.
- `docs/reference/ci.md:300` local command: not run. `scripts/tests/test_ci_plan.py:208` reads `.github/workflows/ci.yml`, which is absent, after a skip guard for missing PyYAML.

## docs/program-status.md

- `docs/program-status.md:44` "`list_chats`, `get_chat`, and `wait_for_turn`". False: `rg -n 'list_chats|get_chat\b|wait_for_turn' crates/mcp/src` zero. The tools are `list_threads`, `read_thread`, `wait_threads` (`crates/mcp/src/lib.rs:186`, `:202`, `:256`).
- `docs/program-status.md:44-45` "return the same `status` as the sidebar (`working`, `awaitingInput`, `completed`, `errored`, `idle`)". False: `crates/mcp/src/lib.rs:3414-3421` `status_of` returns `idle`, `working`, `awaiting_input`, `errored`; no `completed`.
- `docs/program-status.md:48-52` fields `sessionStatus`, `statusStale`, `lastTurnOutcome`, `terminalActivity`. False for the MCP rows: `rg -n 'sessionStatus|statusStale|lastTurnOutcome|terminalActivity' crates/mcp/src` zero; row built at `crates/mcp/src/lib.rs:1068-1085`.
- `docs/program-status.md:58` "`wait_for_turn` reports `interrupted`". False by name, same rg as `:44`.

## docs/app-api.md

Nearly all of it holds: every error string, env var, port rule, action name and zgx command list checked out against `crates/mcp/src/ui_driver.rs`, `crates/mcp/src/ui_driver/launch.rs`, `crates/ui/src/ui_driver/`, `crates/proto/src/ui_driver.rs:15-36`, `scripts/run-macos-dev.sh`, `scripts/ui-scenario.sh`. The false claims are selector labels and one pointer, which do cost an agent a failed `select`.

- `docs/app-api.md:43` "The full command guide is `docs/agents/inspect.md` in the zgx repository". False here: `ls apps/zgx/docs` has no `agents/`; `git ls-tree -r --name-only origin/main | rg 'inspect\.md|docs/agents'` zero; `rg -n 'docs/agents' apps/zgx crates` zero. It may exist in a separate upstream zgx repo (unverified), but not at any path an agent in this checkout can open.
- `docs/app-api.md:404-405` example tree `TabList "Chat or Work"`, `Tab "Chat"`. False: `rg -nF 'Chat or Work' crates/ui/src` zero.
- `docs/app-api.md:498` Home `TabList "New thread mode"`. False: `rg -F 'New thread mode' crates/ui/src` zero; none of the 10 `Role::TabList` sites is on Home.
- `docs/app-api.md:499` Sidecar `Button "New sidechat"`. False: `rg -nF 'New sidechat' crates/ui/src` zero; label is "New side chat", `crates/ui/src/files/sections.rs:588`.
- `docs/app-api.md:499` Sidecar `Button "Fork chat"`. False: label is "Fork this chat" (`crates/ui/src/files/sections.rs`); `rg -nF 'Fork chat' crates/ui/src` hits only comments and "Fork chat from here".
- `docs/app-api.md:499` `"Side chats"` section. False: `rg -nF '"Side chats"' crates/ui/src` zero.
- `docs/app-api.md:499` `Button "Collapse live state"` / `"Expand live state"`. False: `rg -F 'live state' crates/ui/src` has no such label; they are "Fold the Sidecar" (`crates/ui/src/shell/summary.rs:1011`) and "Expand the Sidecar" (`:1394`).
- `docs/app-api.md:921` "Still without [a11y nodes]: the composer's "New sidechat" tab". False: `crates/ui/src/composer.rs:10184-10187` has `.role(Button).aria_label("Side chat")`. The right pane "New sidechat" row at the same line also has a role and label: `crates/ui/src/files/sections.rs:1133-1134` via `header_action`.

## docs/mobile-polish.md

The doc describes the SwiftUI/UITableView app that `docs/mobile-rewrite.md` replaced. Prose about the old mechanism is present-tense.

- `docs/mobile-polish.md:3-4`: "The transcript uses a native `UITableView`... with `UIHostingConfiguration` for the existing SwiftUI message content." Evidence: `apps/ios/Zeron/Transcript/TranscriptListView.swift:86` `final class TranscriptListView: UIScrollView`; `rg -l "UITableView|UIHostingConfiguration" apps/ios/Zeron/Transcript` zero. Same root for the "native table" wording at :26, :40-41, :105-106, :113, :142.
- `docs/mobile-polish.md:52-54`: "The project selector uses the native glass Menu button style." Evidence: `rg -n "\bMenu\b|glassProminent|buttonStyle" apps/ios/Zeron -g '*.swift'` shows only two comments; `import SwiftUI` appears only in HostPageViewController, BrandMarks, LiveActivitySettingsViewController.
- `docs/mobile-polish.md:64-66`: "`ZeronTests/TranscriptFollowTests`... `ZeronTests/TranscriptLayoutTests` mounts the real SwiftUI transcript". Evidence: `rg -l` for each in apps/ios zero.
- `docs/mobile-polish.md:83`: "`ZeronUITests/MobilePolishTests` exercises..." Evidence: `rg -l MobilePolishTests apps/ios --glob '!*.pbxproj'` zero, and zero in pbxproj.

## docs/background-processes.md

- `docs/background-processes.md:54-55` "A viewport offers Stop and output only when the chat's host *and* its own engine ... do; otherwise the rows only say what runs." Only Stop is gated. Output watches and the row click to detail have no capability check. Evidence: `crates/ui/src/composer/background.rs:620-629` (gate), `:965` (Stop uses it), `:480` and `:1091-1108` (watches ungated), `:993-1000`, `:1044` (click ungated).
- `docs/background-processes.md:64` "a still busy-tone dot". Row and pill glyph use `RunState::Working`, which renders an animated `DotGrid` in `text_faint`. Evidence: `crates/ui/src/composer/background.rs:1006-1011`, `:2157-2170`, `:2259-2264`.
- `docs/background-processes.md:67-69` "clicking a row opens the tail of its output beneath it (up to 200 lines, 8 visible, scrolling) ... 'Earlier output not shown' marks a cut". Click replaces the list with a detail view in a 600 px card; the log is 300 px tall, with Copy and "Jump to latest". `rg 'Earlier output not shown' crates apps` = 0 hits. Evidence: `crates/ui/src/composer/background.rs:993-1000`, `:1055-1059`, `:50`, `:1702-1769`, `:1832`. 200 lines (`crates/engine/src/background_output.rs:11`) and "No output yet" are true.
- `docs/background-processes.md:70` "the row dims and reads `Stopping…`". Only the Stop slot swaps to `Stopping…`; the row has no dim. Evidence: `crates/ui/src/composer/background.rs:1030-1044`, `:1885-1892`.
- `docs/background-processes.md:71` "A failed request shows \"Couldn't stop that process\" under the list." `rg "Couldn.t stop" crates` = 0 hits (Android has an unrelated toast). Failure only logs: `crates/ui/src/composer/background.rs:1945-1947`.
- `docs/background-processes.md:72-73` "State (open flag, open row, stops in flight) is per chat, in memory for the app run, like the todo tray's." `BackgroundUi` holds one chat and is reset to default on chat change. Evidence: `crates/ui/src/composer/background.rs:165-181`, `:376-381`.
- `docs/background-processes.md:74-75` "the header, rows and Stop are buttons with `aria_label`, tab stops and a focus ring; Stop has a tooltip." `rg -c 'aria_label|tooltip|tab_stop|tab_index|focus_ring' crates/ui/src/composer/background.rs` = 0 hits (rc 1). See `stop_button` at `:2137-2155` and rows at `:1030-1044`.
- `docs/background-processes.md:79-81` "A closed card costs no frames: there is no animation (the dot is still), and its 1 s tick (clocks, plus re-reading the open output)". The pill glyph animates while the card is closed, on a pulse lease (`crates/ui/src/composer/background.rs:931-936`, `:2261`, `crates/ui/src/motion.rs:119-129`). Output arrives on a `WatchBackgroundOutput` stream, not the tick (`background.rs:1129-1155`, `crates/engine/src/rpc.rs:4846`, 300 ms poll at `crates/engine/src/background_output.rs:12`).
- `docs/background-processes.md:99` "Not done: Mobile (iOS/Android) pill." Both list shells with latest line and Stop. Evidence: `apps/android/app/src/main/java/sh/zeron/android/ui/session/AgentsPill.kt:196-228`, `AgentsRoster.kt:95`, `apps/ios/Zeron/Session/AgentsSheet.swift:10-12`, `:102-106`, `:223`, `crates/mobile/src/client_ffi/composer.rs:801-802`, `crates/client/src/session/background.rs:237`, `:261`.
- `docs/background-processes.md:100` "MCP `get_chat`/`list_chats`". Those tools do not exist; `rg '"get_chat"|"list_chats"' crates/mcp/src` = 0 hits. Tools are `list_threads` and `read_thread` (`crates/mcp/src/lib.rs:186`, `:202`). The substance (no process list reported) still holds.

## docs/harness-skill-completion.md

- `docs/harness-skill-completion.md:36` Codex "eleven total entries in an existing chat before skills". 13: native `compact`, `review` (`crates/harness/src/codex/mod.rs:850-863`), plus `/computer-use` and `/btw` (`crates/proto/src/command_catalog.rs:27-36`, `:62-73`, `:78-88`), plus nine workspace actions (`:236-261`, `:266-290`).
- `docs/harness-skill-completion.md:49` "Settings → Shortcuts → Composer completion". `rg 'Composer completion' crates/ui/src` = 0 hits. Controls sit on each agent's page in the Harnesses section: `crates/ui/src/settings/harnesses.rs:805`, `crates/ui/src/settings/completion.rs:29`, search map `crates/ui/src/shell.rs:1387`, `:1405-1410`.
- `docs/harness-skill-completion.md:53` control label "**$ for skills**". Label is "Use $ for skills": `crates/ui/src/settings/completion.rs:40`.
- `docs/harness-skill-completion.md:56-59` "Codex defaults to both enabled. Other harnesses default to both disabled ... To use Claude Code or OpenCode with `$` for skills ... enable both controls". All harnesses default to both enabled. Evidence: `crates/ui/src/settings.rs:1644-1649` (`_harness` ignored), test `skill_completion_defaults_overrides_and_persistence_are_per_harness` `:3393-3401`.

## docs/reference/message-queue.md

- `docs/reference/message-queue.md:34-35`: "The desktop labels both delivery paths **Steer**". Evidence: `crates/ui/src/queue.rs:1289-1291` labels are "Steer", "Send next", "Send now"; tooltips at :114-116.
- `docs/reference/message-queue.md:59`: "Desktop defaults to automatic steering when supported". Evidence: `crates/ui/src/settings.rs:1391-1396` `#[default] Queue`, used at :2078; `crates/ui/src/composer.rs:745-746` steers only when behavior is `Steer`. (The comment at `composer.rs:13744` "With Steer as the default" is stale too.)
- `docs/reference/message-queue.md:62-63`: "Command+Return on iOS activates the queue head." Evidence: `apps/ios/Zeron/Composer/ComposerBar.swift:1040-1042` `if hasContent { primaryAction() }`; `hasContent` (:924-926) covers text, images, quotes, comments only, so an empty composer is a no-op. No other Return key command: `rg UIKeyCommand apps/ios/Zeron` hits only that one for Return.
- `docs/reference/message-queue.md:86`: "`apps/ios/ZeronTests/MessageQueueTests.swift` covers projection, policy..." Evidence: `rg -l MessageQueueTests apps/ios --glob '!*.pbxproj'` zero; `ls apps/ios/ZeronTests` has only ComputerSurfacesTests, LineBreakAccuracyTests, QueueEditTests, RemoteVoiceLifecycleTests. `QueueEditTests.swift` covers only edit text replacement (5 tests), so it is not a rename.

## docs/generated-images-validation.md

- `docs/generated-images-validation.md:10` "Raster decoding accepts at most 4096 × 4096 pixels and 64 MiB of allocation". `decode_generated_image` goes through `decode_raster_image_bounded(.., Some(2048))`, which accepts up to 65536 px a side / 256 Mpx and downscales. Evidence: `crates/ui/src/image_media.rs:233-250`, `:280-297`, `:325-328`, `:350-358`. The 2048 cap at :12 is true.
- `docs/generated-images-validation.md:113-116` iOS "Generated downloads validate the declared and actual raster MIME type and the 24 MiB encoded-file limit. ImageIO reads dimensions before decoding, rejects sources exceeding 4096 pixels ... decodes one static frame at most 2048". Gone with the Rust-core iOS rewrite. Evidence: `apps/ios/Zeron/Session/CoreSessionSource.swift:946-952` is `UIImage(data:)?.byPreparingForDisplay()` with no validation; `rg -l CGImageSource apps/ios/Zeron` = `Design/Wallpaper.swift` only; `rg '4096|2048' apps/ios/Zeron --glob '*.swift'` (excluding Generated) = 0 limit hits.
- `docs/generated-images-validation.md:120-123` "`GeneratedImageTests` covers ... `TranscriptLayoutTests.testGeneratedImageArrivalResizesTheRowAndKeepsTheTailVisible` covers". Neither exists. `rg -c 'GeneratedImage|testGeneratedImageArrival' apps/ios -g '*.swift'` = 0 hits (rc 1). `apps/ios/ZeronTests/` holds only ComputerSurfacesTests, LineBreakAccuracyTests, QueueEditTests, RemoteVoiceLifecycleTests.
- `docs/generated-images-validation.md:131-134` the `xcodebuild test ... -only-testing:ZeronTests/GeneratedImageTests -only-testing:ZeronTests/TranscriptLayoutTests` command names those removed test classes. Same evidence.

## docs/reference/browser-annotations.md

The doc describes only the non-macOS path as if universal. On macOS the toolbar runs a different annotator.

- `docs/reference/browser-annotations.md:3-5`: annotate button is "Solar `cursor-square`, left of **Open in default browser**... macOS, Linux and Windows." Evidence: cursor-square and the left-of-open placement are `#[cfg(not(target_os = "macos"))]` (`crates/ui/src/browser/view.rs:671-700`, :701-703). macOS uses `icons::LUCIDE_PENCIL`, added after `open` (`view.rs:705-731`).
- `docs/reference/browser-annotations.md:9`: "`browser/annotate.js` is injected only while picking" (with no platform scope). Evidence: the macOS button calls `toggle_annotate` (`view.rs:727`), `crates/ui/src/browser/annotate/mod.rs:429`, which injects `annotate.generated.js` (:363), a T3 port (`annotate/overlay.ts:1`). `toggle_annotation` -> `annotate.js` is clicked only from the non-macOS button (`view.rs:696`).
- `docs/reference/browser-annotations.md:44`: "No screenshot is taken." Evidence: macOS `annotation_capture(picked, png)` builds a `CapturedAppshot` with `screenshot` (`annotate/mod.rs:520`, :546-563); `crates/ui/docs/browser.md:36` says "attaches a screenshot".
- `docs/reference/browser-annotations.md:66`: "A pick becomes an inline chip... `Annotation N`" (unscoped). Evidence: on macOS `BrowserEvent::AnnotationCapture` goes to the composer as an Appshot (`crates/ui/src/shell.rs:6097`, `crates/ui/src/composer.rs:8178`, `crates/ui/docs/browser.md:36`).

## docs/reference/browser-profiles.md

- `docs/reference/browser-profiles.md:15-16`: "Windows opens links in the default external browser... Zeron does not embed WebView2." Evidence: `crates/ui/src/browser/windows_webview.rs` (DirectComposition + `CreateCoreWebView2CompositionController`, line 584), wired in `crates/ui/src/browser/mod.rs:22-24` (`use windows_webview as native`). `docs/reference/windows-development.md:68` says the opposite and matches code.
- `docs/reference/browser-profiles.md:88`: `cargo test ... profile_contexts_share_a_live_helper -- --ignored` exercises the helper lifecycle. Evidence: the filter matches zero tests. `crates/ui/src/browser/linux/mod.rs:1399` `profile_contexts_share_a_live_helper_and_release_its_lock_on_shutdown(engine)` is a plain helper with no `#[test]`; the real tests are `gtk_profiles_share_a_live_helper_...` (:1434) and `wpe_profiles_share_a_live_helper_...` (:1440). Working filter: `profiles_share_a_live_helper`.

## docs/image-preview.md

- `docs/image-preview.md:16` "It requires a nonempty expected checkout ID." False for files outside the workspace, which read by absolute path with an empty id. Evidence: `crates/ui/src/files/image_preview.rs:104-109`, `crates/ui/src/files/client.rs:231-236`, `crates/engine/src/workspace_files.rs:575-578`, `:597-599`.
- `docs/image-preview.md:18` "Empty checkout identities and content hashes are rejected." Same evidence for the checkout half (empty id accepted for outside files).
- `docs/image-preview.md:20` "Raster decoding limits each side to 4096 pixels and decoder allocation to 64 MiB." Same as markdown-preview:37: `crates/ui/src/image_media.rs:280-297`, `:325-328`, `:350-358`.
- `docs/image-preview.md:26` "A projectless chat's working directory is the home directory, so any image under home on that host is readable." First half false for new chats (legacy chats that stored `~` do run in home, `crates/proto/src/projectless.rs:7-8`), second half false by reading, not run. New projectless chats run in `~/.zeron/scratch/<date>-<id>` (`crates/proto/src/projectless.rs:3-8`, `:13-17`). The `ReadAttachmentChunk` roots are raw `chat.cwd` values (`crates/engine/src/rpc.rs:7844-7851`); a stored `~` or `~/.zeron/...` is relative, `lexical_components` returns None for it (`crates/engine/src/uploads.rs:540-544`, test `:1076`) and `canonicalize` fails, so `jail` admits nothing under it (`uploads.rs:400-411`). No home expansion in `uploads.rs` (`rg 'home|"~"' crates/engine/src/uploads.rs` only hits an unrelated comment and the chat-image note). The same list at :26 also omits the registry-icons root (`rpc.rs:7852-7855`).
- `docs/image-preview.md:41` "The UI decodes within the shared raster limits (4096 pixels per side, 64 MiB decoder allocation, first frame)" for reply images. Path is `read_chat_image` -> `decode_raster` -> `decode_generated_image` -> `decode_raster_image_bounded`, with the same 65536 px / 256 Mpx / 512 MiB behavior. Evidence: `crates/ui/src/attachments.rs:827-841`, `:875-899`, `crates/ui/src/image_media.rs:250`. (`:28` for tool previews is true: `crates/ui/src/tool_images.rs:580` uses `raster_limits()`.)

## docs/context-usage.md

- `docs/context-usage.md:3` "Every selected conversation has a context ring beneath its composer". The ring renders only when a positive window is known. Evidence: `crates/ui/src/context_usage.rs:154`, `:335-339`, test `indicator_needs_a_reported_window` `:394-408`, `crates/ui/src/state.rs:2447-2453`.
- `docs/context-usage.md:4` "Hovering shows measured tokens and remaining capacity." The card opens on click; hover only tints the chip. Evidence: `crates/ui/src/context_usage.rs:161`, `:246`; `rg 'tooltip|on_hover' crates/ui/src/context_usage.rs` = 0 hits.
- `docs/context-usage.md:6-7` "A dash means the harness has not reported enough data". With no window reported there is no ring and so no dash; the dash shows only for a window with no tokens. Evidence: `crates/ui/src/context_usage.rs:154`, `:197-199`.
- `docs/context-usage.md:17` "ACP (Devin, Grok, Hermes, pi) | `usage_update.used`". Pi is not ACP: native JSONL RPC driver, context from assistant usage and compaction results. Evidence: `crates/proto/src/agent.rs:83-84`, `crates/harness/src/pi/mod.rs:1`, `crates/harness/src/pi/normalize.rs:102`, `:167`.
- `docs/context-usage.md:18` Cursor "The shared control shows unavailable." Cursor emits no `ContextUsage` (`rg 'ContextUsage' crates/harness/src/cursor` = 0 hits), so `has_window` is false and nothing renders: `crates/ui/src/context_usage.rs:154`.

## docs/chat2-sync.md

- `docs/chat2-sync.md:3` "Status: PLANNED". Built and wired: `edge/src/chat-room.ts:5` (ChatRoom, no loro-wasm), `edge/wrangler.jsonc:62,88` (binding + v3 migration), `crates/sync/src/chat_client.rs`, `crates/sync/src/store.rs:52-53` (C2 cursor/epoch), `crates/engine/src/doc_host.rs:3326-3328` (C3 512 KB / 200 rows checkpoint).
- `docs/chat2-sync.md:69-71` machinery incl. "`upload_tool_sidecar`" and blob routes "is built, tested, and dormant". `upload_tool_sidecar` has live callers: `crates/engine/src/sessions.rs:8976` and `:9826` (frozen subagent transcripts to `blob/{chatId}/{subDocId}`). Only the tool-output path is parked (`sessions.rs:9577-9582`).
- `docs/chat2-sync.md:73` "still 4 KiB-capped at the harness boundary". The harness-side cap is 32 KiB: `crates/proto/src/agent.rs:977-981` `COMMAND_OUTPUT_CAP = 32 * 1024`, used by harness adapters (`rg command_output_cap crates/harness/src`: 3 hits). `rg '4 \* 1024|4096|4_096|4 ?KiB' crates/harness/src`: no output cap. `crates/doc/src/parts.rs:16` calls the 4KB cap historic.
- `docs/chat2-sync.md:166-167` "`apps/ios/Zeron/Sync/`: `ChatRoomClient.swift` cloned from `RegistryClient.swift`; delete `LoroProtocol.swift`". Directory absent (`ls apps/ios/Zeron` has no `Sync`). `rg --files apps | rg 'RegistryClient\.swift|LoroProtocol\.swift|ChatRoomClient\.swift'`: zero. iOS syncs through Rust: `crates/client/src/live/room.rs`, FFI in `crates/mobile/src/client_ffi/`.

## docs/design/cloud-device.md

- `docs/design/cloud-device.md:26-27` "Opt-in. Nothing is provisioned ... until the user enables Cloud in Settings → Cloud." The apps enable it with no user action: `crates/ui/src/state.rs:4677-4688` ("Cloud is part of every signed-in account: one not set up yet is set up now", calls `CLOUD_ENABLE` when state is Off), `apps/zgx/src/cloud.rs:109-118`, `crates/ui/src/settings/cloud.rs:711-712` ("simply on for every signed-in account"). Enable mints the logical device: `edge/src/cloud/cloud-account.ts:763-786`. No sandbox starts until a chat does, so only the user-enables part is false.
- `docs/design/cloud-device.md:164` "Zeron MCP `create_chat { cloud: true }`". MCP tool is `create_thread` (`crates/mcp/src/lib.rs:218,836`); `rg '\bcreate_chat\b' crates/mcp/src`: zero; `rg -i cloud crates/mcp/src/lib.rs`: zero, so no `cloud` argument. `createChat {cloud}` exists only as the engine RPC (`crates/engine/src/rpc.rs:1086,1938`; `crates/engine/tests/cloud_delegates.rs:1`).
- `docs/design/cloud-device.md:274` "will be charged on to users" and `:299-300` "The balance is credits granted (a one-time `CLOUD_STARTING_CREDITS` on first enable; operator grants via `POST /admin/cloud/credits`)". Stripe billing is implemented: plan periods and bought packs feed the balance. `edge/src/cloud/stripe.ts:5-8,55`, `edge/src/cloud/routes.ts:10,12,300-317`, `edge/src/cloud/metering.ts:386-405`, `edge/src/cloud/cloud-account.ts:566` (`creditBreakdown(creditsGranted, listPeriods, listUsage, ...)`).
- `docs/design/cloud-device.md:595` "See `docs/mcp.md`." `rg --files | rg -i 'mcp\.md$'`: zero. Only mention outside this doc is a demo listing, `apps/zgx/ui/demos/files_snapshot.luau:4679`.

## docs/markdown-preview.md

- `docs/markdown-preview.md:37` "Raster images are decoded with 4096px dimension and 64 MiB allocation limits". Larger sources are downscaled, not limited: refused only above 65536 px a side or 256 Mpx; the non-PNG downscale path decodes under a 512 MiB `max_alloc`; PNG downscale is row by row with no such limit. Evidence: `crates/ui/src/image_media.rs:280-297`, `:325-328`, `:350-358`; test `large_images_are_downscaled_into_the_preview_budget` uses 8696×5208 (`image_media.rs:580-582`). `raster_limits()` (4096/64 MiB) applies only when target == source (`image_media.rs:289-294`).
- `docs/markdown-preview.md:45` "Inline images in chat keep their existing text rendering." Local images a reply names in Markdown now draw as image rows. Evidence: `crates/ui/src/reply_images.rs:1-13`, `crates/ui/src/attachments.rs:827`, `docs/image-preview.md:36`.

## docs/appshots.md

- `docs/appshots.md:7-8`: "A one-time introduction sheet on desktop routes to the settings page." Evidence: removed by c405c64b0 ("the New since, Mission and Appshots intros... are gone"). `rg -i appshot crates/ui/src/shell/intros.rs crates/ui/src/shell/intros/*.rs` zero; the old key survives only as ignored input in `crates/ui/src/settings.rs:5786` (`appshotWelcomeAcknowledged`). The settings page's intro card (`settings/appshots.rs:515`) is a separate thing, already covered by line 21.
- `docs/appshots.md:74`: iOS "queue scrolls after three rows." Evidence: `apps/ios/Zeron/Composer/QuestionPanel.swift:316-326` `QueuePanel.configure` renders `items.prefix(3)` in a plain `UIStackView`, then a "+N more queued" label; no scroll view.
- `docs/appshots.md:101-102`: "iOS's `-demo -appshots` fixture...; `AppshotUITests` verifies..." Evidence: `rg -l AppshotUITests apps/ios --glob '!*.pbxproj'` zero; `rg -- '-appshots' apps/ios` zero; `ls apps/ios/ZeronUITests` has no such file.

## docs/regressions/sidebar-pin-integrity.md

- `docs/regressions/sidebar-pin-integrity.md:13`: "Rust and Swift use the same byte-ordered... algorithm." Evidence: no Swift implementation: `rg "pinOrderKey|orderKeyBetween|OrderKey|order_key" apps/ios/Zeron -g '*.swift' -g '!*Generated*'` zero; iOS calls Rust via `client?.pinSessionAt` (`apps/ios/Zeron/App/AppModel.swift:626`). Algorithm lives in `crates/proto/src/sidebar_pins.rs:19`.
- `docs/regressions/sidebar-pin-integrity.md:39`: "Run `ZeronTests/PinnedSessionsTests`... for Swift key parity". Evidence: `rg -l PinnedSessionsTests apps/ios --glob '!*.pbxproj'` zero.

## docs/mobile-rewrite.md

- `docs/mobile-rewrite.md:28`: "UniFFI facade (Swift today, Kotlin later)". False: Android already uses it: `scripts/android/build-core.sh:31-42` builds `zeron-mobile` + `zeron-mobile-bindgen`; `apps/android/app/src/main/java/sh/zeron/android/transcript/Transcript.kt:59` `import uniffi.zeron_core.LayoutFrame`. `:5` "will back the Android app" is future tense and not counted, overtaken by the same evidence.
- `docs/mobile-rewrite.md:82-84`: build-core.sh builds "with the `mobile` cargo profile (always optimized)". Evidence: `scripts/ios/build-core.sh:25-26` Release config uses `mobile-dist`; `mobile` is Debug only.

## docs/memory-plan.md

- `docs/memory-plan.md:110-111` "`materialize_tail` exists unwired". Called at `crates/engine/src/doc_host.rs:3292` to publish the chat2 tail sidecar (`:3307`). Dated section (2026-08-03), but the wording is present tense.
- `docs/memory-plan.md:149` "Long-running modes on Linux/glibc (`apps/zeron/src/main.rs`) now run a `malloc-trim` thread". Moved: `crates/cli/src/logging.rs:15,18,94`. `rg -c malloc apps/zeron/src/main.rs`: zero (exit 1).
- `docs/memory-plan.md:160-162` "GPU atlas tiles for raw-bytes images still free only on window close (needs a small gpui-fork patch exposing a drop path for `ImageSource::Image`)". Drop path exists and is used: `crates/ui/src/attachments.rs:1176-1185` (`gpui::ImageSource::Image(image).evict(...)`, releases "the sprite-atlas tiles"); also `cx.drop_image` at `crates/ui/src/tool_images.rs:560`, `crates/ui/src/visuals.rs:577`.

## docs/reference/windows-development.md

- `docs/reference/windows-development.md:91-92`: "Content cards and popovers remain opaque because in-app backdrop blur is not supported." Evidence: `crates/ui/src/theme.rs:954-964` `is_frost` includes `target_os = "windows"` ("Windows in Direct3D"); `crates/ui/src/frost.rs:84` paints `paint_backdrop_blur` when `is_frost`; pinned zui rev 874a3e9 ships `crates/gpui_windows/src/directx_renderer/backdrop.rs`. `docs/theme-system.md:39-41` states the correct behavior.

## docs/preview-networking.md

- `docs/preview-networking.md:11` "A busy proxy port produces an inline error instead of changing the URL." Opposite: `crates/preview/src/service.rs:496-503` on AddrInUse logs "the preview proxy's port is taken; listening on another" and serves on port 0. `crates/preview/tests/discovery.rs:124-136` asserts `snapshot.error == None`, `proxy_port != 7331`, and the service URL uses the new port.

## docs/registry-sync.md

- `docs/registry-sync.md:133` "Moving sections is desktop-only". iOS and Android move sections: `apps/ios/Zeron/Threads/SessionListController.swift:752-753`, `apps/ios/Zeron/App/AppModel.swift:639-644`, `apps/android/app/src/main/java/sh/zeron/android/ui/SessionsScreen.kt:399-400,509-513`; shared API `crates/client/src/client.rs:2118`, `crates/mobile/src/client_ffi/mod.rs:319`.

## docs/regressions/contextual-tab-navigation.md

- `docs/regressions/contextual-tab-navigation.md:7-8`: main area, explorer, bottom terminal "cycle the visible session list in sidebar order." Evidence: `crates/ui/src/shell/tabs.rs:751-752` calls `switcher_step`, which by default opens the switcher (`crates/ui/src/settings.rs:2082` `switcher_cycles_tabs: false`) in MRU order (`crates/ui/src/shell/switcher.rs:82-95`, test `tabs.rs:3609` `switcher_opens_on_the_previous_session_and_commits_on_release`). With the setting on it walks open tabs, not the sidebar (`switcher.rs:273-284`). Neither path is sidebar order. Line 45 repeats it ("these cycle main sessions").

## docs/performance-workspace-search.md

- `docs/performance-workspace-search.md:30` "A search waits up to 300 ms (`SCAN_WAIT`) for the initial scan". False for name searches, which are two of the surfaces the doc lists: `SearchFiles` and `SearchWorkspaceFiles` wait 2000 ms via `NAME_SCAN_WAIT`. Evidence: `crates/engine/src/workspace_search.rs:43-46`, `crates/engine/src/repos.rs:2366`, `crates/engine/src/workspace_files.rs:1353`. 300 ms holds for content search (`workspace_search.rs:327`) and the `search_names` wrapper default (`:214`).
- `docs/performance-workspace-search.md:48` "no frecency database (`SharedDb::noop`)". Symbol gone. `rg 'SharedDb' crates --glob '*.rs'` = 0 hits; code calls `SharedFrecency::noop()` at `crates/engine/src/workspace_search.rs:608`.

## docs/sync-resource-resilience.md

- `docs/sync-resource-resilience.md:164-165` "The selected chat's connection caption displays queued sync or persistence trouble". Storage error maps to Live for the chat link: `crates/ui/src/state.rs:2015` `C::Local | C::Synced | C::StorageError => LinkSync::Live`; `link_notice` (`crates/ui/src/composer.rs:782-815`) has no persistence or queued text, only Offline/Reconnecting/Syncing. Persistence trouble is the global sidebar pill for any chat: `crates/ui/src/shell.rs:146-156`. `rg 'Sync queued|Sync is queued|sync queued' crates apps/zgx/src apps/zgx/ui`: zero. A waiting chat reads "Syncing…".

## docs/sync-capacity-calibration.md

- `docs/sync-capacity-calibration.md:46` "Reopening rescans historical journal content", fix must avoid "repeatedly reading the entire history". Reopen reads only the last event, backwards: `crates/engine/src/run_journal.rs:431-442` `scan_tail`, `:444-451` (64 KiB chunks from the end, memory bounded by longest line), `:207-209`. The 16-file cap and clear in the same sentence are true (`run_journal.rs:210-213`). Borderline: the doc's Status line says its measurements predate later changes, but `:46` is present tense ("currently"), so it is counted. The code comment at `run_journal.rs:208` says "reopens and rescans the tail".

## docs/transcript-browser-links.md

- `docs/transcript-browser-links.md:15` "Linux uses WebKitGTK and requires the Linux browser runtime packages". WPE WebKit is the default when the build includes its helper; WebKitGTK is the fallback. Evidence: `crates/ui/src/browser/linux/mod.rs:2-4`, `:43-54` (`WPE_FAILED`, `wpe::HELPER.is_empty()`), `docs/reference/linux-browser.md:3`.

## docs/todo-panel.md

- `docs/todo-panel.md:99` "The `[x]` / `[ ]` rendering in MCP `read_chat`". No `read_chat` tool (`rg '"read_chat"' crates/mcp/src` = 0 hits; it is `read_thread`, `crates/mcp/src/lib.rs:202`), and MCP has no such rendering: `rg '"\[x\]"' crates/mcp` = 0 hits; tool parts render as `[tool …]` at `crates/mcp/src/lib.rs:3457`. The mobile half is true (`crates/mobile/src/layout/tools.rs:259`).

## docs/screenshots/settings-search/README.md

- `docs/screenshots/settings-search/README.md:23`: "The index (`crates/ui/src/settings/search.rs`) lists the 57 settings rows". Evidence: wrong file and count. Rows are in `crates/ui/src/shell.rs:1140` `SettingsSection::rows`, matched at :1832; `settings/search.rs` holds only `SettingId` and reveal. `awk 'NR>=1140 && NR<=1832' crates/ui/src/shell.rs | rg -c "Some\(Target::Setting"` = 93.
- `docs/screenshots/settings-search/README.md:38-39`: wash "150 ms in, 900 ms held, 600 ms out." Evidence: `crates/ui/src/settings/search/reveal.rs:37-39` `WASH_IN` 250, `WASH_HOLD` 450, `WASH_OUT` 1200.
- `docs/screenshots/settings-search/README.md:59`: `cargo test ... -- settings::search shell::settings_search`. Evidence: no module of that name (`rg "mod settings_search" crates/ui/src` zero); those tests sit in `shell::tests` (`shell.rs:21262`, :21353) and `shell::settings_modal_regressions` (`shell.rs:26230`, :26701), so `shell::settings_search` matches nothing. The `settings::search` half still matches.
- `docs/screenshots/settings-search/README.md:65`: "`the_index_and_the_pages_agree` draws every page". Evidence: `rg the_index_and_the_pages_agree crates` zero; nearest is `settings_search_rows_land_on_their_rows` (`shell.rs:26701`).

## docs/screenshots/sidebar-layout/README.md

- `docs/screenshots/sidebar-layout/README.md:52`: "Compact mode defaults on when no preference is saved". Evidence: `crates/ui/src/settings.rs:2043` `sidebar_compact: false`; test `settings.rs:5064-5067` loads `{}` and asserts `!settings.sidebar_compact`.

## docs/screenshots/sidebar-avatar/README.md

- `docs/screenshots/sidebar-avatar/README.md:7-9`: "The sidebar footer uses a circular 21px avatar button... The account menu opens to the right". Evidence: removed by c405c64b0 ("Account (Enable sync, Sign out) in place of the rail avatar"); identity and sign-out now live in `crates/ui/src/shell/settings_account.rs:10-89`; `rg -i avatar crates/ui/src/shell.rs` has only the voice orb size; `rg "px\(21\.0\)" crates/ui/src -g '*.rs'` has 6 hits, none a button size (a height at shell.rs:2381, paddings, a line height, offsets).

## docs/screenshots/appshots/README.md

- `docs/screenshots/appshots/README.md:9`: "Reproduce phone frames with `AppshotUITests` using the `-demo -appshots` dataset." Evidence: same as appshots.md:101; both zero in apps/ios.

## docs/screenshots/browser/README.md

- `docs/screenshots/browser/README.md:15`: "Linux requires an X11 desktop session, `xdotool`, and ImageMagick." Evidence: `crates/ui/examples/browser-fixture.rs:43-46` runs `ZERON_BROWSER_CAPTURE_COMMAND` for Wayland with no xdotool; `crates/ui/examples/browser-fixture/linux.rs:11-16`; `crates/ui/Cargo.toml:15-17`; `docs/reference/linux-browser.md:81`; `scripts/test-linux-browser.sh:80` weston run.

## docs/sound-design/auditions/README.md

- `docs/sound-design/auditions/README.md:22`: "the product sound scope is intentionally limited to completion, input required, errors or durable disconnections, and Appshot capture." Evidence: voice cues ship and play: `crates/ui/src/sound.rs:29-30` (`voice-start.wav`, `voice-end.wav`), `crates/ui/src/voice.rs:138,210` `play_voice`. Note: the line is regenerated by `scripts/generate-sound-auditions.py:125`.

## Checked, nothing false found

- Top level: docs/pi.md, docs/remote-send-delivery.md, docs/transport-reliability.md, docs/session-publication.md, docs/whale-startup-reliability.md, docs/whale-ui-responsiveness.md, docs/performance-resource-usage.md, docs/performance-idle-presence.md, docs/performance-macos-stability.md, docs/performance-macos.md, docs/performance-runway-layout.md, docs/performance-runway-scroll.md, docs/performance-composer.md, docs/macos-frame-recovery.md, docs/transcript-selection-regressions.md, docs/file-tree-interactions.md, docs/syntax-highlighting.md, docs/theme-system.md
- docs/regressions: remote-chat-opening-outage.md, whale-session-revisit.md
- docs/reference: linux-browser.md, project-actions.md, desktop-dictation.md
- docs/plans: 2026-08-20-appshots-macos.md, 2026-08-20-appshots-ux-refinement.md, 2026-08-22-appshots-windows-linux.md
- docs/adr: 0001-custom-themes-compile-to-resolved-families.md, 0002-separate-surface-preference-from-theme-selection.md
- docs/design/desktop-parakeet-v3.md, docs/toolcraft/agent-worklog.md, docs/sound-design/README.md
- docs/screenshots/*/README.md: access-modes, background-processes, command-palette, compact-picker, fx, icon-tooltips, message-captions, message-markdown, project-selector, projectless, pull-request-destination, question-answers, sidebar-sections, sidebar-view-menu, subagent-fold, undelivered-send, user-bubble-fade
- docs/media/*/README.md: fork-settles-subagents, forward-subagent-text, native-subagents-setting, new-project-path, subagent-spawn-gate, typed-fork-chip, typed-fork-live

Stale but not counted as false:

- `docs/plans/2026-08-22-appshots-windows-linux.md:12` names absent `crates/ui/src/appshots/windows.rs`: bannered historical plan, future tense; `docs/appshots.md:55-56` correctly says Windows capture is not implemented.
- `docs/performance-macos.md:8` "The app pins zui `0003b923`" (now `874a3e9`, `Cargo.toml:244`), `docs/macos-frame-recovery.md:9` `8a32c0e`: dated reports.
- `docs/chat2-sync.md:89,135` plan-era line counts; `docs/memory-plan.md:64,109` `room.rs:341`, `room.rs:132` (`crates/sync/src/room.rs` is gone): the doc dates its refs "verified 2026-08-03" at `:27-28`, so its other section 4-6 file:line refs were not re-verified one by one.
- `docs/memory-plan.md:139-140` "mimalloc is now macOS-only ... Linux runs the system allocator": true for `apps/zeron`, the doc's scope (`apps/zeron/Cargo.toml:43-44`, `apps/zeron/src/lib.rs:25-27`). It does not describe zgx, whose `apps/zgx/Cargo.toml:34,44` enables `zgx-desktop`'s `mimalloc` feature with no target gate.
- `docs/design/desktop-parakeet-v3.md:5` "starts/stops recording" differs from today's hold-to-talk: design brief.

## Not checked

- Measurements, test counts, frame timing and historical runs in any doc: dated, and no builds or tests were allowed.
- Runtime and visual behavior: gesture feel, selection and runway geometry, mobile-polish geometry beyond its mechanism and test-name claims, real device or OS behavior on Windows, X11, Wayland and the iOS Simulator. Renderer internals in `docs/performance-resource-usage.md:73-84` and `docs/performance-idle-presence.md:70-77` live in zui and were only spot-checked at the pinned checkout.
- External state: production edge versions, Cloudflare config, GitHub environment approval, provider APIs and wire shapes against live CLIs, the Anthropic arrangement at `docs/design/cloud-device.md:369-377`, and all external links.
- `docs/PARITY.md:47`, `:105` idle reaper and stall watchdog, and `:48`, `:105` boot warm-open: no implementation located, but not proven absent, so not called false either way. `docs/PARITY.md:80-83` edge rows: only the route list at the top of `edge/src/index.ts` was looked at.
- `docs/app-api.md:921` right pane Browser, Terminal and Device rows: not traced.
- `docs/reference/ci.md` scheduler and fingerprint detail (`:91-287`): moot here because the workflow that runs it is absent; `scripts/ci/*.py` internals were not compared with the text.
- `docs/sync-resource-resilience.md` scheduler fairness, HLC merge edge cases in `docs/registry-sync.md`, iOS background delivery; `docs/transport-reliability.md:159-161` open issues beyond the missing ETag.
- `docs/design/cloud-device.md` Settings copy beyond Usage and Billing, `gh` hosts.yml writer, keychain avoidance (`:485-487`), "No login, no run" (`:488`), some admin route reply shapes (`:579`).
- `docs/chat2-sync.md` workstream and migration text (plan intent), `zeron sync` per-chat fields (`:231`).
- `docs/performance-workspace-search.md:146-149` and `docs/file-tree-interactions.md:69` "symbolic links are not indexed": fff's walk skips them, a comment at `crates/engine/src/workspace_search.rs:1011` says its watcher follows later ones; watcher path not run.
- `/Users/gaelcado/zeron/evidence/voice/` (`docs/reference/desktop-dictation.md:35`, `docs/design/desktop-parakeet-v3.md:3`): another user's path, not on this machine. Distro package names in `docs/reference/linux-browser.md`, `ONNX Runtime 1.28.0` beyond `crates/voice/NOTICE.md:11`.
