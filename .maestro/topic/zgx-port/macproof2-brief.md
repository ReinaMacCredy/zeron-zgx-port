# Brief: Mac proofs for cloud stretch 2, part {PART}

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`. Refer to Reina by name or as they/them. Base is `main` at its HEAD when you start: upstream v0.2.138 merged, then the cloud's settle, U27a to U27f, U28 and U29.

## What this is

Cloud stretch 2 was written on Linux with no macOS app. Every check it could not run is in `.maestro/topic/zgx-port/MAC-PROOFS.md`. You run your share on the Mac: {RANGE}. Two other agents run the other parts at the same time on their own Devs; never touch theirs. Code lanes work at the same time in the worktree `.maestro/worktree/mac-stretch`, not in the main checkout, so the main tree you run stays still.

Already done by the Lead, skip them: M138-M12 (both suites on the Mac: UI 1480 passed / 4 failed, host 726 / 5, all reds on the Mac's known list).

## How

- Proof only. Do not edit code, tests, locales or anything under `apps/` or `crates/`. When an item fails, write what you saw, the evidence, the likely cause with file and line, and the smallest fix you would make. The Lead fixes after reading all three reports.
- For each item: PASS, FAIL or NOT RUN, with evidence: shot paths (`.maestro/topic/zgx-port/shots/macproof2-{PART}-*` unless the item names a file), sampled colours beside gpui's, numbers (frames, ms, load average). NOT RUN only with the reason; effort is no reason.
- Your zgx Dev is n {DEV} (`env -u` the seven variables, `target/debug/zeron app launch --zgx --mock --n {DEV}`); your gpui reference is an isolated `Zeron Dev {GPUI}` per `scripts/run-macos-dev.sh` on mock chats. Where an item names Dev 64 or Dev 72, use yours instead. Dev 60, 61, 62, 63, 66, 68, 69 are Reina's, and other numbers belong to the other two agents: never drive them. Quit yours by pid at the end, never `pkill -f`.
- The binaries are built by the Lead (`target/debug`, `apps/zgx/target`). No `cargo clean`, no full test suites. A launch may rebuild; fine.
- Timing items: other Devs run beside yours, so give the load average with each number, and repeat an item over budget once when the load is lower before calling it a FAIL.
- Real popups need `popcap` for colour (BRIEF-COMMON); if it is missing, build the equivalent in `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/macproof2-{PART}/`.
- Mock only, never a real model, never sign in. Set Code review's reviewer to Mock on your Dev before any Review item: a real reviewer is reachable from a mock chat on a machine with a `claude` CLI.
- Anything reading Reina's real settings: copy `~/.zeron/ui-settings.json` into your scratch folder and work on the copy; never write under `~/.zeron`.
- Items that need Reina's hand (a real drag, trackpad feel, mic, a physical device): mark HAND and say exactly what to try.

## Report

`.maestro/topic/zgx-port/macproof2-{PART}-report.md`: a table per unit (item id, verdict, evidence), then FAILs in detail with proposed fixes, then the NOT RUN and HAND lists, then folders left behind.
