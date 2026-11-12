# Brief: up138 settle, the merge's test reds

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (`5e362b5` on `zgx-port-cloud-138`: Reina's main `5d6c083fa` plus the upstream v0.2.138 merge `225207d`). Tests never run a real model: mock only.

Read first: `.maestro/topic/zgx-port/up138-report.md` (what was kept and dropped under option A, "Tests run", "Reds seen in passing", "Left for the cloud session"), `up138-notes.md` ("Lead rulings", "Rulings on the UI report"), and `DECISIONS.md` from "2026-11-08, upstream v0.2.138" on. The four lane reports `up138-{crates,zgxrs,ui,lanes}-report.md` hold per-hunk detail: read the one a red points at.

## The measurement (Lead, this machine, Linux, 2026-11-08)

- UI `zgx test ui`: 1368 passed, 99 failed. Names in `.maestro/topic/zgx-port/cloud/s0/s0-ui.reds`, first error lines in `cloud/s0/ui-fail-detail.txt`, full log `/tmp/cloud/s0-ui.log`. 9 of the 99 are the first stretch's Linux-only baseline reds (in `cloud/base-ui.reds`): leave those. No time-budget reds this run. The Mac's main before the merge was 1396 passed / 4 failed, so nearly all of the other 90 come from the merge.
- Host `cargo test --no-fail-fast --tests`: 660 passed, 16 failed. Full log `/tmp/cloud/s0-host.log`. New against `cloud/base-host.reds`: `plugins::official::tests::zeron_v2_is_in_step_with_the_default` (expected: the Lead blesses v2 last, do not bless it), `a_reload_puts_the_page_back_with_the_same_rows_in_the_same_places`, `every_resize_edge_shows_its_cursor_alone_and_in_a_split`, `split_tests::a_dragged_sidebar_edge_builds_no_list`. Run each of the last three alone; if green alone, it is a load flake, say so; if red, settle it like a UI red.

## Behavior to deliver

Every one of the 90 new UI reds and the 3 host reds gets one of these verdicts, written in the report as a table (test, file, verdict, why, what changed):
1. **Deleted**: a test of a feature Reina dropped under option A (the "Dropped" rows of `up138-report.md`'s composer table: plan chip and Start plan morph, access per agent words, Resume button, dimmed Send with reason, session stats chip in the footer, footer terminal toggle, the profile chip half on the model chip, compaction in the ring, our session branch popover and project chip, our mention menus and `completions.luau`, the Review chip over the pill; also the U13 centred project card and session_place). Delete the test (or the one assertion, if the rest of the test still proves something kept), with its reason in the table. Do not delete a test because it is hard.
2. **Adapted**: a test that expects our old footer, picker, place chip or mention menu where upstream's now stands, for a behaviour that is still wanted (it proves something kept). Change the test to drive upstream's control (their place line with Work in, branch search, add_project palette, completions) and keep what it proves. Where upstream's fixture contract differs from ours (for example `completions_fixture.luau: screens/chat/completions.luau:75: attempt to index nil with 'get'`, 17 tests), fix the fixture, not upstream's file, unless upstream's file has a real bug.
3. **Fixed**: a real regression of something kept (the "Kept" rows: U18 model picker and effort slider on their model chip with its full picker's Profiles tab, predictions, usage limit card, pasted text chip viewer, Cmd-Return follow-up inversion, `composer_surface` type to focus, footer status slot, notice line, side chat tab, caption, compaction chip and resume offer, our queue and todo trays in `ds/composer_dock.luau`; the U17 pill row; Organize Inbox; the Inbox page; upstream's update stack; zh-Hans). Fix the code, smallest change. Named ones from the merge Lead: the side chat's panel tab Working dot (`lanes_in_place` "a lane's tab wears the Working dot", `panel/init.luau` shows upstream's `Lanes.state` mark), and `lanes_in_place` "a new side chat's footer is the chat page's" line 308 (`by > ay`, adapt to upstream's one-row footer).
4. **Linux-only**: red here for a reason that cannot be the merge (a font, a display, a Mac API), proven by running it at `5d6c083fa`'s version of the file where you can (`git show 5d6c083fa:<path>`), never by checking out the old tree over this one. Goes on the Mac list.

Judgement calls you make (for example: are threads and tasks in `@` a dropped feature, since upstream's completions lack them? Is `#model-tab-profiles` the kept full picker or the dropped profile chip?) are written in the report under "Rulings to confirm", each with the reading that decided it (file and line). For threads and tasks in `@`: the up138 report lists `chat_thread_mentions` "@ threads" under dropped by option A; take that unless the code shows upstream's completions offer a place for extra kinds cheaply (then say so and leave it as a later row, not built here).

## Keep

Everything in the "Kept" rows, the deck off (`ds/composer_deck.luau`, `M.on` false: U27a decides it later, not you), Activity off. Do not rebuild dropped features. Do not touch `ds/composer_deck.luau`'s behaviour, the Review plugin, tok/s, the model chip width or `boundary.luau:155`: those are U27a to U27f.

## Owned scope

`apps/zgx/ui/tests/**`, `apps/zgx/ui/*_fixture.luau` and stubs, `apps/zgx/src/*_tests.rs` and `apps/zgx/tests/*.rs` (adapting), and for a real regression the smallest code change in `apps/zgx/ui/**` or `apps/zgx/src/**`, with the v2 copy (`ui/templates/zeron-v2/`) where the same file is copied there: name each v2 file you change. Excluded: `crates/**`, `.maestro/bundle/**`, `templates/zeron-v2/.base.json` (the Lead blesses).

## Proof

- Each red rerun alone after its change (`/opt/zgxcli/bin/zgx test ui "<name>"` from `apps/zgx`), green or deleted.
- At the end, the full UI suite once and the host bin tests (`ZIG=$ZIG cargo test --bin zeron-zgx`), compared with `.maestro/topic/zgx-port/cloud/compare.sh` (copy it to `/tmp/cloud/` first; it reads `/tmp/cloud/compare.sh`'s own path for the baseline lists). Target: UI reds only the 9 Linux baseline ones plus any "Linux-only" you proved, host reds only the baseline 12 plus `zeron_v2_is_in_step`. Say exactly what is left and why.
- Falsify one adapted test and one fixed regression: break the code it proves, see it fail, restore.
- No new Mac proofs are expected from this; if one is needed, put it in `## Mac proof list` numbered `M138-S1`, `M138-S2`.

Disk: about 18 GB free. Do not build a second target dir, do not `cargo clean`, do not build root crates.

Report: `.maestro/topic/zgx-port/up138-settle-report.md`. Working tree only, nothing committed. Return when done.
