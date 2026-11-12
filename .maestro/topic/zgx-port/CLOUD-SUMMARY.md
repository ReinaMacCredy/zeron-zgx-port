# Cloud summary: zgx port U18 to U27

Branch `zgx-port-cloud` (mirrored on `claude/confident-franklin-6ll4a0`), from 627d3da. Linux cloud container, mock only: no real model, no sign-in, no zgx core change. Every unit was held to the Linux baseline (no new red), reviewed where the handoff asked, and left a Mac proof list. Details per unit in `NOTES.md` Current State and `uNN-report.md` / `uNN-review.md`.

## Units and hashes

| Unit | What | Commits | Review |
|---|---|---|---|
| U18 | Model picker, locked effort slider | b67bf28, fix d3a531a | `u18-review.md`, all answered |
| U19 | Agent profiles (`src/agent_profiles.rs`) | d906c49 WIP, aca9ed1, fix 919d4b9 | `u19-review.md`, 6 fixed, 3 low left |
| U20 | Compaction and context, Settings > Compaction | 71a0ad6 WIP, db1850c | none (not a big unit) |
| U21 | Threads and sub-agents | 1326f98, fix 03326e8, v2 bf80006 | `u21-review.md`, 6 must-fix fixed |
| U22 | Annotations | a8d725c | none |
| U23 | html_render, html_open, option picks | 51304dc, fix d32a06c | `u23-review.md`, 1 high + 4 medium fixed |
| U24 | Rest of the transcript | 9efa0e3, fix 7514e52 | `u24-review.md`, 30 answered |
| U25 | Phase 3 tools: right panel, terminal, review chip, computer use, Settings pages | 314f43a, a94d4fe | none (not in the required list) |
| U26 | Inbox and trimmed Tasks (mockup first) | 02d6520, review 1fa2333, fix a4e2e03, v2 bdc9e1c | `u26-review.md`, 21, all fixed (9 PARTIAL) |
| U27 | Remaining pages: Settings, palette and menus, PR and Git plugins, pages, dialogs/toasts/links/updates | 9e196f6, 96624b4, 66f7b3b, 75813d4, 2e08c58 (mount), eae48e8, 27fcfcc, e8e7811, 3ff163c; review cf50b1a, fix 21184d8; v2 ba8fff5, f85f9dc, 54b3216, 8c3df65 | `u27-review.md`, 10 (1 high), all fixed |

## Baseline and final reds (Linux)

Baseline at 627d3da: UI 1124 passed / 16 failed, host 589 / 12 (lists in `cloud/base-ui.reds`, `cloud/base-host.reds`; all Linux-only or long-standing, see NOTES "Cloud baseline").

Final Lead run on 15fdf81 (code as of 8c3df65):
- UI 1357 passed / 43 failed. 10 are baseline reds still red (the Appshots, About, settings link, editor menu, Settings tab list, archived thousands, plugin page list, and keyboard-to-composer tests); the 6 other baseline reds (5 `appearance_frame`, model name roll) passed. 33 were "script exceeded its time budget" at mount, each green alone. The cloud's Luau is built with its asserts (about a fifth slower), and the one-process suite slows as it runs; 66 budget lines this run against 0 to 26 in earlier runs. No new real red.
- Host 640 passed / 12 failed: exactly the baseline 12. Bin tests ran from their binary; the 15 integration test binaries were run directly (they compile no `src/` code; cargo was not used to relink them for lack of disk).

## What the Mac must run

1. Bring the branch home: merge `zgx-port-cloud` into `main` with the AGENTS.md merge gate. `crates/**` changed in the cloud: new `crates/computer-host` (gpui-free computer-use core, `crates/ui` re-exports it), `crates/proto/src/html_render.rs` and `agent.rs`, `crates/engine/src/{rpc,sessions}.rs` and `tests/thread_tools.rs`, `crates/harness/src/mock.rs`, `crates/mcp/src/lib.rs`, `crates/ui/src/{computer,html_open,html_render}.rs`, `crates/ui/src/browser/mod.rs`. Build gpui (`cargo build`, `cargo test -p zeron-ui --lib -- --test-threads=1`) and `cargo test -p zeron-computer-host` on the Mac: the cloud could not build anything that links gpui.
2. Both suites from `apps/zgx` against the Mac's own list: `zgx test ui` and `cargo test --no-fail-fast --tests`. Watch for the Linux-only reds clearing, and count time-budget reds on a release-like Luau (no asserts).
3. `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` only if the merge touched v2 copies.
4. `MAC-PROOFS.md`, every unit's list (U18-M1 onward to U27-M42; U27-M39 unused), on a `Zeron Dev <N>` bundle, mock first. Includes `zgx check ui` (luau-lsp was not installable here, U27-M38).
5. Named zgx core changes on ReinaMacCredy/zgx (rows left PARTIAL until then):
   - `crates/zgx-desktop/src/native_host/webkit.rs` and the WKWebView side: an isolated content world and a per-view navigation policy for html_render (U23-M12).
   - `crates/zgx-script/src/driver.rs` `tree_lines`: the inspect tree and accessibility value carry a text field's value (U24-M15).
   - `crates/zgx-desktop` `app_menu.rs`: script items in the app menu (Check for Updates…, About, Settings there; U27).
   - `crates/zgx-script`: Ctrl+N/P, Cmd+Enter, Backspace in core `ui.menu`; wheel smoothing option on scroll containers (U27).
   - An icon-only span kept out of copied text (`crates/zgx-script/src/node…`, Cmd-C, earlier unit).
6. Engine changes named, not built: a plugin permission for Write with AI (`crates/engine/src/plugins/manifest.rs` `KNOWN_PERMISSIONS`); Playbooks RPCs; per-agent usage per period for Usage curves; Home widgets RPCs; a `Session` field for spawned models (U17).
7. Then U28, U29 and the pill fix (gpui and zgx), as the handoff says.

## Acceptance additions

Reina's one acceptance covers the recorded defaults in `NOTES.md` "Acceptance list": the cloud paragraphs "- U18 (cloud):", "- U19 (cloud), Lead's and delegate's defaults:" and "- U20 (cloud) defaults" through "- U27 (cloud) defaults". The ones most worth a look:
- Outside-folder links now open read only (U27 part 5), reversing U24's "outside isn't a link".
- Escape closes ⌘K at once, typed text and all.
- Settings layout: Chat its own page, Lab heading, Tools and Routing under Devices; the list is four lines longer, so at 900 tall its foot needs a scroll.
- Skills keeps the chats sidebar, with agents as filters; Uninstall moves to `~/.Trash`.
- Source control settings left out until something reads them.
- U26: Supervisor and Mission Control not ported; quick capture is Cmd-Option-N in the window.
- App API on Beta stays off.

## Leftovers

- Rows left with reasons per unit in each report (C and D rows mostly); U27 left: Playbooks, Home cards and widgets, What's New, Docs, Agent updates' Update all, Source control settings, Usage curves, the toast stack's overlap and swipe, Claude Code settings popover.
- U26 finding 9 (Inbox banner) PARTIAL: no just-answered signal, no Supervisor.
- U22: the v2 copy of `lane_tab.luau` uses an undefined `split` in `annotate` (not fixed, v2 left as it was).
- Mount budget: the shell fixture's load is about 360 to 390 ms against the 500 ms budget on this Linux Luau (asserts on). Parts 2b and 5 made Settings pages and the design system's small components lazy; any new start-path require eats the margin.

## Incidents

- Disk was the constant problem. Each `zgx test ui` run hard-links the app binary into `/tmp/zgx-cli-helper-<pid>` (37 dirs, about 20 GB with `/tmp`'s other leftovers); the guard refused deleting them and nothing worked around it. Every rebuild of the app binary therefore cost about 600 MB for good. A sweep of leftover per-test dirs (`/tmp/zgx-split*`, `/tmp/zgx-test-storage-*`, about 6.6 GB) was refused too and left. The Lead freed its own `incremental/` dirs, `.rcgu.o` leftovers from failed links, the cargo crate cache, `/opt/engmini/target` intermediates (the engine binary kept) and its own `/tmp/cloud` dirs. A host build hit a Bus error once at 519 MB free; part 4's and part 5's host builds ran out of space, and the Lead ran their host suites from the binaries already built. About 830 MB free at the end.
- U27's first Lead run showed 142 time-budget lines: a real mount regression (load at 83% of budget since U25, U26 and U27 tipping it), fixed in part 2b, not machine noise.
- A Dev left running by the U26 reviewer (pid 31061 and its engine) was found and quit; later delegates were told to quit their Devs by pid, never `pkill -f`.
- GitHub reports 80 dependency alerts (1 critical) on the repository's default branch on every push; not from this work, not touched.
