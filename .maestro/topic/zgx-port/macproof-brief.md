# Brief: Mac proofs for the cloud units, part {PART}

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`. Refer to Reina by name or as they/them. Base is HEAD at start (`main`, the cloud units U18 to U27 merged).

## What this is

U18 to U27 were written in a Linux cloud session with no macOS app. Every check it could not run is in `.maestro/topic/zgx-port/MAC-PROOFS.md`. You run your share on the Mac: {RANGE}. Two other agents run the other parts at the same time on their own Devs; never touch theirs.

## How

- Proof only. Do not edit code, tests, locales or anything under `apps/` or `crates/`. When an item fails, write down what you saw, the evidence, the likely cause with file and line, and the smallest fix you would make. The Lead fixes after reading all three reports.
- For each item: PASS, FAIL or NOT RUN, with its evidence: shot paths (`.maestro/topic/zgx-port/shots/macproof-{PART}-*`), sampled colours beside gpui's, numbers (frames, ms, load average). NOT RUN only with the reason; effort is no reason.
- Your zgx Dev is n {DEV} (`target/debug/zeron app launch --zgx --mock --n {DEV}`), your gpui reference is an isolated `Zeron Dev {GPUI}` per `scripts/run-macos-dev.sh` on mock chats. Dev 60, 61, 62, 63, 66, 69 are Reina's; other numbers belong to the other two agents: never drive them. Quit yours by pid at the end, never `pkill -f`.
- The binaries are already built by the Lead (`target/debug`, `apps/zgx/target`). Do not run `cargo clean`. If a launch must rebuild, fine, but no full test suites: the Lead ran them.
- Timing items (frames, keystroke at 1, 500, 5,000 characters, open and filter times): other Devs run beside yours, so give the load average with each number, and repeat any item over its budget once when the load is lower before calling it a FAIL.
- Real popups need `popcap` for colour (BRIEF-COMMON). It may not exist yet: build an equivalent from the description there (CGWindowListCreateImage per on-screen window of your Dev's pid) in your own folder `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/macproof-{PART}/`.
- Mock only, never a real expensive model, never sign in.
- Items that need Reina's hand (a real drag, trackpad feel): mark HAND and say exactly what to try.

## Report

`.maestro/topic/zgx-port/macproof-{PART}-report.md`: a table per unit (item id, verdict, evidence), then FAILs in detail with proposed fixes, then the NOT RUN and HAND lists, then folders left behind.
