# Cloud summary 2: the v0.2.138 settle, U27a to U27f, U28, U29

Branch `zgx-port-cloud-138`, from `5e362b5` (Reina's main `5d6c083fa` plus the upstream v0.2.138 merge `225207d`). Linux cloud container, mock only: no real model, no sign-in, no zgx core change, no `crates/**` change. Each unit followed CLOUD-HANDOFF's loop (brief, fresh delegate, independent review where required, Lead's own full run, commit). Detail per unit in `NOTES.md` Current State and `uNN-report.md` / `uNN-review.md`.

**Push: not done.** Every `git push origin zgx-port-cloud-138` from the first commit (`2d2636d`) on was refused by this session's auto mode classifier. Nothing was worked around. All commits below are local to the cloud container until Reina allows the push (a permission rule for that command) or pushes it.

## Machine

A fresh machine: Zig 0.16 (`/opt/zig016`, from PyPI), the zgx CLI at rev `0f65313a` (`/opt/zgxcli/bin/zgx`, from a shallow clone at `/opt/zgxsrc`), and engmini (`/opt/engmini`, a gpui-free engine crate) were rebuilt; the mock Dev runs under Xvfb `:99` and a mock chat sends and gets its reply. Paths and recipe in `CLOUD-RULES.md`; engmini's sources, `launch.sh`, `quit.sh` and `DRIVE.md` are copied to `cloud/` so the next machine can rebuild them.

## Units and hashes

| Unit | What | Commits | Review |
|---|---|---|---|
| Step 0 | up138 settle: 90 UI and 3 host reds each settled, 7 regressions fixed, root crates run alone, v2 blessed | 2d2636d | settle report's own verdict table |
| U27a | Deck 1B: Queue and Plan only, our rows in the deck, trays off, pill row stays | e5f5b1c WIP, fix e0895de | `u27a-review.md`, 3 medium + 3 low, all fixed |
| U27b | Review as a built-in: header button, findings block in the transcript, outcomes | 64c1d02 WIP, fix 7513efd | `u27b-review.md`, 1 high + 2 medium + 5 low, all fixed |
| U27c | Settings > Plugins lists the nine built-ins, all on, each gating its doors | 0eb388e | none (not in the required list) |
| U27d | tok/s and tokens on the Working row, Last turn in the ring's card, stats chip gone | 3ef8ebb | none |
| U27e | Model chip fits its text, footer fold, boundary.luau:155, mention popover habits | a29252c | none |
| U27f | Selection pill: Mention, Add to chat, Ask in side chat | 2dfe5e5 WIP, fix 1794d59 | `u27f-review.md`, 2 high + 2 medium + 4 low, highs and mediums fixed |
| U28 | Device and Voice behind their built-ins | cad2f88 WIP (with U29, at the container restart), 599f535, fix d189ddc | `u28-review.md`, 1 high + 5 medium + 9 low, all but 8 fixed |
| U29 | Settings and draft migration, app identity (feature `cutover`), updater | cad2f88 WIP, 6696576, fix 5d0efe2 | `u29-review.md`, 5 medium + 6 low, all fixed |

Notes commits: ed3f0f8, d1e1105, e08a301, 70c9dfe, bc8eb15.

## Baseline and final reds (Linux)

- Before the settle (5e362b5): UI 1368 passed / 99 failed, host 660 / 16 (`cloud/s0/`).
- After the settle: UI 1411 / 9, host 662 / 14; that became the second stretch's base (`cloud/base-ui.reds`, `cloud/base-host.reds`; the first stretch's lists are `cloud/base1-*`).
- Final Lead run on the final tree: UI 1475 passed / 9 failed, host 709 / 12: the base lists exactly, no new red, no time-budget flake. v2 blessed last (d189ddc).
- The 9 UI reds are the first stretch's Linux-only ones (About, two Appshots, the Appshot hotkey on Shortcuts, a plugin's page under Plugins, the settings link, the editor menu, the Settings tab list, keyboard to composer). The 12 host reds are the first stretch's baseline. Both lists are on `MAC-PROOFS.md`'s "Baseline" to confirm green on the Mac.
- Root crates (`cloud/s0/crates.md`): the four reds the merge's crates lane saw are green alone (load); `agent_context_budget` is red at `5d6c083fa` too, same numbers (stale JSON on main; a re-bless is Reina's).

## What the Mac must run (`MAC-PROOFS.md`)

1. Bring the branch home with the AGENTS.md merge gate (after the push).
2. Both suites from `apps/zgx` against the Mac's own list (the Mac's main before the merge was 1396 / 4), M138-M12.
3. The new sections of `MAC-PROOFS.md`, in order: M138-M1 to M12 and M138-S1 to S3 (composer, Work in, update stack, side chat, Organize Inbox, idle frames, iOS and Android builds, crates), U27a-M1 to M11, U27b-M1 to M11, U27d-M1 to M6, U27e-M1 to M5, U27f-M1 to M10, U27c-M1 to M5, U28-M1 to M21 (M1: read upstream #1223), U29-M1 to M9 (M1: the run against a copy of Reina's real `ui-settings.json`, never `~/.zeron` itself).
4. Named changes outside `apps/zgx`, rows left PARTIAL until then:
   - Engine `crates/engine/src/plugins/mod.rs` `prune_state`: runs before `SetBuiltinPlugins`, so a built-in plugin's off (Git, GitHub, Parallax scenes) is forgotten at every engine start (U27c).
   - Engine `crates/engine/src/rpc.rs` `start_review`: its fallback picks a real agent when the engine offers no Mock (U27b-M8).
   - zgx core `ui.command`: a hide flag, so Browser annotate's View menu item can go while it is off (U27c).
   - Release workflow or `crates/update`: the fork's feed must mark zgx builds before cutover ships, or a cutover app's Check for Updates… offers gpui's release (U29).
   - `crates/voice` into the zgx host (live dictation; its ONNX runtime did not fit this machine) and H.264 frames (zgx asks the hub for MJPEG) (U28).
5. The pill fix (NOTES "After U29", gpui and zgx), as before.

## Acceptance additions

Reina's one acceptance covers `NOTES.md` "Acceptance list"; this stretch added: "up138 composer (option A)" (kept and dropped rows), "up138 settle rulings", and "U27a" to "U29 (cloud) defaults". The ones most worth a look:
- **The composer has no way to apply an agent profile now** (option A dropped the profile chip half; the picker's Profiles tab only opened that card). Settings > Agent profiles and `req.profile` stay.
- Threads and tasks are no longer offered in `@` (upstream's completions lack them).
- The deck stands folded by default; Edit at .72 at rest.
- The nine built-ins are the first rows of Plugins' list; off hides the feature's Settings page; Keep awake's only door is its Plugins row.
- Selection pill under the selection's end, a scroll dismisses it, a Mention line names who said it.
- Automatic updates stay off unless `ZERON_AUTO_UPDATE` (U27-M14 still Reina's call); only a released cutover build migrates, updates itself and owns its engine.
- Live dictation is unavailable in a zgx build until `crates/voice` joins it: no mic shows, nothing downloads.

## Leftovers

- Rows left with reasons in each report: U28's 3D, fold and hinge, floating device window, tools drawer, wheel and pinch, landscape rotation (U28-M20), Codex voice call; U29's zgx-own draft persistence beyond migrated drafts; U27b's commit scope and per-run reviewer; U27f's pill gone while a reply streams (upstream's rule, U27f-M9).
- `lanes.tasks` and `lanes.open_task` unused after U27a; `chat_fixture.luau`'s `review_plugin_{on,off}` unused after U27c; U20's `ds/compaction.luau` CardPart mounted nowhere since the merge.
- Leftover folders: `/tmp/cloud/*` run dirs (each under 50 MB), `/opt/engmini/target` (its deps deleted for disk; the engine binary kept; a rebuild takes about 6 minutes).

## Incidents

- **Push refused** by the auto mode classifier from the first commit on (above).
- **Container restart** (2026-11-09, exit 137) while U28 and U29 delegates both built and ran full suites: both lost their in-memory state; the Lead committed the tree as WIP `cad2f88` and fresh delegates resumed each unit from disk. Rule added: one full suite at a time.
- **Disk**: about 30 GB at the start; `cargo test --tests` leaves a ~580 MB temp dir per run (`tests/cli.rs`), and the guard refused sweeping `/tmp`, so about 6 GB of those stay in `/tmp/zgx-cli-helper-*`; later runs used `TMPDIR=/tmp/cloud/tmp`. The Lead freed incremental dirs, stale test binaries and engmini's intermediates.
- **A real reviewer was reachable from a mock chat** (U27b's delegate found it; the machine has a `claude` CLI): fixed in U27b's review pass, and a cloud rule says to set Code review to Mock on any cloud Dev.
- Delegates worked side by side in one tree for U27a/U27b, U27b/U27d, U27e/U27f, U27c/U27f and U28/U29; each kept to its files and commits were split by path (two hunk-level splits for shared fixtures and locales).
