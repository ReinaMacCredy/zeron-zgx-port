# Cloud handoff: zgx port U18 to U27

You are the Lead of the zgx port from here, in a cloud session, while Reina is away from their Mac. Reply to Reina in Vietnamese, call them Reina, use they/them when a pronoun is needed. No emoji, no em dashes, no flattery.

## What this branch is

Repo `ReinaMacCredy/zeron-zgx-port` (private), branch `zgx-port-cloud`. It is Reina's local `main` at `ccb1b90ee` (U17 committed) plus one handoff commit carrying:
- `apps/zgx/src/chat.rs`: U18's additive host change, uncommitted on the Mac (catalog tabs, mock catalog knob, `description` and `new` on models, a `configure` note, "Provider changed from X to Y."). The UI does not use it yet.
- `.maestro/` (git-ignored on the Mac, force-added here): the bundle `.maestro/bundle/zgx-port/` (SPEC, NOTES, VERIFY) and the topic folder `.maestro/topic/zgx-port/` (briefs, reports, reviews, DECISIONS, SURFACE-CHECKLIST, mocks, `u18-wip/`). Screenshots were left out.
- `.maestro/topic/zgx-port/memory/`: a copy of the memory notes the briefs name. Where a brief says `/Users/reinamaccredy/.claude/projects/-Users-reinamaccredy-Code-zeron-fork/memory/`, read this folder.

Read first, in order: `.maestro/bundle/zgx-port/SPEC.md` (units U18 to U29, from line 151), `NOTES.md` (state, acceptance list, Next Action), `.maestro/topic/zgx-port/BRIEF-COMMON.md`, `DECISIONS.md`, then `u18-brief.md` and the `## Paused` section of `u18-report.md`.

## Scope in the cloud

U18 to U27, in SPEC order. U28 (Device and Voice: simulators, mic) and U29 (cutover prep: macOS build and packaging) wait for the Mac; so does the pill fix in NOTES "After U29". Stop after U27 and write the summary below.

## How the loop runs

Per unit, as on the Mac:
1. Write `uNN-brief.md` from SPEC and the checklist rows, in the shape of `u17-brief.md` and `u18-brief.md`, adapted by the cloud rules below.
2. Spawn a fresh sub-agent (Opus) to write the code: "Work the brief at <path> on branch `zgx-port-cloud`. Its first line names the rules file to read too. Write your report to the path the brief names and return when done. Refer to Reina by name or as they/them. Tests never run a real expensive model: mock only; if mock truly cannot produce a row, Haiku (Claude) or Luna (Codex), named with turns and tokens." Never resume a delegate with a large context; take a fresh one.
3. On big units (U18, U21, U23, U24, U26 at least) an independent correctness review by a separate sub-agent, findings in `uNN-review.md`, answered in the report.
4. Verify yourself on the final tree: full `zgx test ui`, then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the baseline you measured (below). `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last, when v2 copies changed.
5. Commit the unit's paths only, never `git add -A`; message in the style of `git log -5`, ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Force-add the unit's `.maestro/` files (`git add -f`). Then `git push origin zgx-port-cloud` so the work survives the session.
6. Update `NOTES.md`: Current State, acceptance list defaults for any choice that was Reina's, leftovers, Next Action.

## Cloud rules (override BRIEF-COMMON where they differ)

- No macOS here. Every rule about `Zeron Dev <N>` on macOS, Dev 72 gpui reference shots, `popcap`, `ZGX_POPUP_WINDOWS`, `~/.zeron`, Zeron Beta and Dev numbers does not apply: there is nothing to drive or protect. Do not try to reach Reina's Mac.
- Instead, each unit's report gets a section `## Mac proof list`: every shot, colour sample, frame count, keystroke timing, feel and hand check its brief asks for, with the exact steps, so one Mac session can run them all later. Collect them all into `.maestro/topic/zgx-port/MAC-PROOFS.md` in unit order.
- zgx has a Linux backend. Try once, early, whether `zeron app launch --zgx --mock` runs here under a virtual display (Xvfb). If it does, use it for behaviour (keys, focus, click outside, idle frames, timing) and say so in each report; colours and pixels still go on the Mac list. If it does not after a reasonable try, record why in NOTES and continue with tests only.
- Toolchain: Zig 0.16 (`ZIG=<path to zig 0.16>`), Rust per `rust-toolchain` if present. The Luau runner `zgx` must be built at the rev pinned in `apps/zgx/Cargo.toml` (`ReinaMacCredy/zgx`, `rev = 50ef4515...` at handoff, crate `zgx-script`, bin `zgx`, features as the workspace uses: `inspect`, `i18n`). A CLI at another rev fails with errors like `missing method 'covered'`.
- Baseline first: before U18 work, run both full suites on this branch's head with the U18 UI not applied, and record the red list in NOTES. On the Mac the known reds were UI `a settings link (About's rows)`, `About says which Zeron this is`; host `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`, `fit_tests::a_window_resize_moves_everything_one_way`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`. Linux may differ; the Linux baseline is what each unit is held to, and any test that is red only on Linux goes on the Mac list.
- Still in force: unset `ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` for every test and launch. Mock only, never a real expensive model. Never sign in. Do not rustfmt `apps/zgx`. No comments except a one-line why. Strings in both locales. Do not touch `crates/**` unless a brief says so. Do not split `shell.rs`, `transcript.rs`, `composer.rs`, `pickers.rs`.
- Pushing: only `git push origin zgx-port-cloud` (this private repo), and, when a unit needs a zgx change, `git push origin zeron-fork` on a clone of `ReinaMacCredy/zgx` followed by the rev bump in both `apps/zgx` files. Never push to `zeronsh/zeron`, `zeronsh/zgx` or `ReinaMacCredy/zeron`, never tag, never bump the version.
- The "save into a tree Reina's windows load" rule (scratch copy, then `mv`) existed because Dev windows hot-reload the live tree. Here nobody loads it, so edit in place.

## U18 resume

U18 was paused mid-work. `u18-wip/ui-scratch-vs-head.patch` is the delegate's UI work against `apps/zgx/ui` at HEAD (23 files); `chat-rs.patch` is already applied in this branch. Read the patch's `+++` lines, apply it, then finish from the Paused section: the last scratch run had 10 new failures, listed there with likely causes, and it predates the last edits. Slider and picker numbers are locked in DECISIONS "2026-11-06, effort slider in U18".

## Reina's word (verbatim, in force)

- "okay rồi tiếp tục tới khi xong đi toi nghiệm thu 1 lần" and "Okay xong hết thì cứ tiếp tục đến khi end nhá": no stops, Reina accepts once at the end; their choices become recorded defaults on the acceptance list.
- "khi tét khôgnd dược dùng mpdel thật nhá mock hoặ dùng mmodel rẻ như haiku hay luna thôi !"
- "fix sau, ở gpui và cả zgx luôn sau khi xong": the pill fix waits until after U29, on the Mac.

## Plan doc

If the Claude Docs connector is attached, keep the plan doc's progress line current after each unit: doc `74S28TvxRBwEkw4XZi3hG9`, progress paragraph `m0ag4rm87ab.23039` (read it first with `{"kind":"search","blocks":{"first":"m0ag4rm87ab.23039"}}`, reword with engine `prose`, replace with `ifHash`/`ifRev`). If it is not attached, skip and say so in NOTES.

## When U27 is committed

Write `.maestro/topic/zgx-port/CLOUD-SUMMARY.md`: units committed with hashes, the Linux baseline and final reds, what the Mac must run (`MAC-PROOFS.md`), acceptance list additions, leftovers and incidents, then push. Tell Reina in Vietnamese, in a few lines, that the branch is ready to bring back to the Mac.
