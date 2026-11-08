# Cloud handoff 2: finish the v0.2.138 merge, then the after-merge units, U28, U29

You are the Lead of the zgx port again, in a cloud session. Reply to Reina in Vietnamese, call them Reina, use they/them when a pronoun is needed. No emoji, no em dashes, no flattery.

## What this branch is

Repo `ReinaMacCredy/zeron-zgx-port` (private), branch `zgx-port-cloud-138`. Fetch it and work on it (`git fetch origin && git switch zgx-port-cloud-138`); the earlier branches `zgx-port-cloud` and `claude/confident-franklin-6ll4a0` are history, already in Reina's main.

It is Reina's local `main` at `5d6c083fa` (U18 to U27 from the first cloud stretch, brought home and proven), plus:
- `225207d78`: upstream v0.2.138 (`accccc852`) merged, not yet fully tested. zgx is pinned to `ReinaMacCredy/zgx` `0f65313a` (upstream zgx `ce91055f` merged into our `zeron-fork` branch). Rebuild the Luau runner `zgx` at that rev before any UI test: a CLI at the old rev fails.
- One handoff commit carrying `.maestro/` (force-added, screenshots left out): the bundle `.maestro/bundle/zgx-port/` and the topic folder `.maestro/topic/zgx-port/`. Memory notes the briefs name are in `.maestro/topic/zgx-port/memory/`.

Read first, in order:
1. `.maestro/bundle/zgx-port/NOTES.md` (Current State, acceptance list, Next Action).
2. `.maestro/topic/zgx-port/CLOUD-RULES.md`: the cloud rules from the first stretch, still in force. The `/opt/...` paths (Zig 0.16, zgx CLI, engmini, Xvfb launch) are from that session's machine. If they are gone, rebuild them the same way and update CLOUD-RULES.md with the new paths.
3. `BRIEF-COMMON.md`, then `DECISIONS.md`, from the section "2026-11-08, upstream v0.2.138 composer, plugins, tok/s" on.
4. `up138-report.md`, then `up138-notes.md` ("Lead rulings", "Rulings on the UI report"). The four lane reports `up138-{crates,zgxrs,ui,lanes}-report.md` hold per-hunk detail; read them when a red points there.

## Work, in this order

### 0. Finish the merge

The merge delegate stopped after the crash fixes and test cleanup, at Reina's word. Left:
- Full `zgx test ui` and `cargo test --no-fail-fast --tests` from `apps/zgx`. The Mac's main before the merge was UI 1396 passed / 4 failed; your Linux baseline from the first stretch is in NOTES "Cloud baseline". Measure this branch, then settle every red listed in `up138-report.md` under "Tests run" ("Reds seen in passing") and "Left for the cloud session": a test of a feature Reina dropped under option A is deleted with its reason; a test that expects our old footer or picker is adapted to upstream's; a real regression is fixed.
- Root crates the crates lane saw red (`zeron-client` `refresh_is_single_flight_and_reported`, three `zeron-engine` tests under parallel load, `agent_context_budget`): run each alone here and at `5d6c083fa`; red at the base too means pre-existing, say so. Respect the disk rules: no second target dir.
- `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last.
- The dropped and kept composer rows in `up138-report.md` go on the acceptance list in NOTES as recorded defaults (Reina rules on them once, at the end).
- Shots, frame counts, and the iOS and Android builds go on `MAC-PROOFS.md` as `M138-M1...`.
- Commit as `zgx up138 settle: ...`, push.

### 1 to 6. After-merge units (Reina approved `mock/after-merge.html` as drawn, and `mock/selection-merge.html`)

Name them U27a to U27f, one brief and report each, in the loop below. Specs are in DECISIONS "2026-11-08" and the two mockups (open the HTML, read its states; `after-merge.html` has the five items in order).
1. U27a deck 1B: upstream's deck shows only when there are queued messages or a plan, tabs Queue and Plan; its Subagents, Processes and alert parts stay off. Our U17 pill row (Agents with brand tiles, ? Waiting with the answer card, Shells) stays above the composer. The notice line and our queue trays (`ds/composer_dock.luau`) were kept only because the deck was off: settle with the deck which one carries the queue, so it never shows twice.
2. U27b Review as a built-in plugin: Review button in the chat header, findings block in the transcript with per-finding Fix and Fix all open, outcomes Fixed / Skipped / Open. The host action and engine side are still in the tree (U25 part 1); the composer chip is gone.
3. U27c built-in plugins: Settings > Plugins lists nine built-ins, all on by default (Review, Usage, Home widgets, Keep awake, Appshots, Predictions, Browser annotate, Device, Voice). Turning one off hides its buttons and pages. Device and Voice are listed here; their bodies are U28.
4. U27d tok/s: A, live tok/s on the Working row while a turn runs (as gpui); B, the context ring's card shows the last turn's tok/s, output tokens and cache time left. The session stats chip is removed.
5. U27e model chip fits its text; when narrow the model name shortens and the effort stays. Fix the warning at `boundary.luau:155`.
6. U27f transcript selection: upstream's glass pill and motion (`ds/transcript.luau` Action: under the selection's end, scroll dismisses, fades where it stood) with three words: Mention (theirs: the quote into the draft), Add to chat (ours: comment input at the line, numbered badge, composer annotation chip), Ask in side chat (ours). Their Attach goes. Logic stays in `ds/annotation_layer.luau`.

### 7. U28 Device and Voice as plugins

Reina's word: Device and Voice become plugins (two of the nine in U27c). Port gpui's Device panel (memory note `zeron-device-panel.md`) and Voice into zgx behind those plugins. Simulators, real devices and the microphone exist only on the Mac: build what can be proven with tests and mock, and put every live check on the Mac list.

### 8. U29 cutover preparation

SPEC U29: settings and draft migration from gpui to zgx, app identity, updater. It stops before release, push of the real repo, and gpui removal. "A migrated copy of real settings opens on Dev" is a Mac proof: build the migration against fixture copies of `ui-settings.json` shapes here, and put the run against Reina's real copy on the Mac list (a copy, never `~/.zeron` itself).

### Not in the cloud

The pill fix (NOTES "After U29", gpui and zgx) waits for the Mac, as does everything on `MAC-PROOFS.md`.

## How the loop runs

As in the first stretch, per unit:
1. Write `uNN-brief.md` in the shape of `u27-brief.md`, first line naming `CLOUD-RULES.md`.
2. Spawn a fresh Opus sub-agent to write the code: "Work the brief at <path> on branch `zgx-port-cloud-138`. Its first line names the rules file to read too. Write your report to the path the brief names and return when done. Refer to Reina by name or as they/them. Tests never run a real model: mock only." Never resume a delegate with a large context.
3. An independent correctness review by a separate sub-agent on U27a, U27b, U27f, U28 and U29, findings in `uNN-review.md`, answered in the report.
4. Verify yourself on the final tree: full UI suite, full host suite, against the baseline from step 0; bless v2 last when v2 copies changed.
5. Commit the unit's paths only, never `git add -A`, message in the style of `git log -5`, ending with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. `git add -f` the unit's `.maestro/` files. `git push origin zgx-port-cloud-138`.
6. Update NOTES: Current State, acceptance list defaults, leftovers, Next Action.

## Pushing

Only `git push origin zgx-port-cloud-138`, and, when a unit needs a zgx core change the brief allows, `git push origin zeron-fork` on a clone of `ReinaMacCredy/zgx` followed by the rev bump in both `apps/zgx` files. Never push to `zeronsh/zeron`, `zeronsh/zgx` or `ReinaMacCredy/zeron`, never tag, never bump the version (it stays 0.2.132).

## Reina's word (verbatim, in force)

- "okay rồi tiếp tục tới khi xong đi toi nghiệm thu 1 lần" and "Okay xong hết thì cứ tiếp tục đến khi end nhá": no stops, Reina accepts once at the end; their choices become recorded defaults on the acceptance list.
- "khi tét khôgnd dược dùng mpdel thật nhá mock hoặ dùng mmodel rẻ như haiku hay luna thôi !"
- "fix sau, ở gpui và cả zgx luôn sau khi xong": the pill fix waits until after U29, on the Mac.
- "ok duyệt 5 mục đó": `mock/after-merge.html` as drawn.
- "lấy menu của họ lúc chọn + thêm mention của họ": `mock/selection-merge.html`.
- "phần 2 giữ", "phần 1 giữ của ta": the Inbox page stays; the sidebar keeps our Organize Inbox, upstream's Activity stays off and is offered nowhere.

## Plan doc

If the Claude Docs connector is attached, keep the plan doc's progress line current after each unit: doc `74S28TvxRBwEkw4XZi3hG9`, progress paragraph `m0ag4rm87ab.23039` (read it first, reword with engine `prose`, replace with `ifHash`/`ifRev`). If not attached, skip and say so in NOTES.

## When U29 is committed

Write `.maestro/topic/zgx-port/CLOUD-SUMMARY-2.md`: units with hashes, the baseline and final reds, what the Mac must run (`MAC-PROOFS.md`), acceptance list additions, leftovers and incidents, then push. Tell Reina in Vietnamese, in a few lines, that the branch is ready to bring back to the Mac.
