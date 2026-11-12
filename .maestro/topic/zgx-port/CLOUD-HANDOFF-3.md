# Cloud handoff 3: integrate upstream v0.3.2 (zeron + zgx)

You are the Lead of the zgx port in a cloud session. Reply to Reina in Vietnamese, call them Reina, use they/them when a pronoun is needed. No emoji, no em dashes, no flattery.

## The branch

Repo `ReinaMacCredy/zeron-zgx-port` (private), branch `zgx-port-cloud-032`: Reina's local `main` with today's ten lanes merged and its full suites settled (see `suite-fix-report.md`), plus one handoff commit carrying `.maestro/` (force-added, screenshots left out). Earlier cloud branches are history.

Read first, in order:
1. `.maestro/topic/zgx-port/CLOUD-RULES.md`: still in force (toolchain, memory, disk, Xvfb Dev, Mac proof list, report shape). Rebuild `/opt/...` tools if the machine is fresh and update the paths there.
2. `.maestro/topic/zgx-port/DECISIONS.md`, from "2026-11-13" on (RPB, RQB+RFA, BTB, "Upstream 0.3.x and gpui").
3. `.maestro/topic/zgx-port/batch-1113.md` (what each lane changed today) and `suite-fix-report.md`.
4. For how a prior upstream merge was settled: `up138-report.md`, `up138-notes.md` ("Lead rulings").

## What upstream did

- `zeronsh/zeron` tags `v0.3.0` (8f75cc28f "the zgx app's first stable release"), `v0.3.1`, `v0.3.2` (`703500ee1`) live on branch `zeron/stable-zgx`, not `main`. 767 commits our main lacks; merge base `82a81968e`.
- Its `release.yml` builds `apps/zgx` by default; `apps/zeron` (gpui) stays as the way back (`app: gpui`, `STABLE_APP=gpui`). `crates/ui` still takes commits.
- It pins zgx at `zeronsh/zgx` `ac935c6f888a4d2c5c8a6ac12bf47771b1a44e9b` (branch `zeron/pin-0.3.2`), 477 commits not in our fork `ReinaMacCredy/zgx` `zeron-fork` (`eac1fcf2a`). A trial merge conflicts in 40 files (zgx-script lower.rs/node.rs/router.rs/test_runner.rs, zgx scene/input/widgets, zgx-desktop application/window_chrome, vendor/taffy ZGX_PATCH.md, docs, changelog.d).

Reina's rulings (2026-11-13): keep gpui as upstream does (merge their `crates/ui` and `apps/zeron` changes; delete nothing); our release ships zgx; integrate now, in the cloud.

## Work, in this order

1. **zgx.** Clone `ReinaMacCredy/zgx` (public, branch `zeron-fork`), fetch `https://github.com/zeronsh/zgx` branch `zeron/pin-0.3.2` (public), merge `ac935c6f8`. Keep both sides' intent; our fork commits to preserve include `WebView::set_scroll_chain` (734835b6f, 9542cc621) and the text area caret/scroll fix (eac1fcf2a). Run the fork's own tests for touched crates. While working, point `apps/zgx` at the local clone with a `[patch."https://github.com/ReinaMacCredy/zgx"]` path override; rebuild the Luau runner `zgx` from the merged tree.
   - At the end: try `git push origin HEAD:zeron-fork-up032` to `ReinaMacCredy/zgx`. If the cloud cannot push there, write `git bundle create .maestro/topic/zgx-port/zgx-up032.bundle eac1fcf2a..HEAD` and commit it (force-add). Either way, say which in the report; the Lead pushes `zeron-fork` from the Mac and pins the final rev.
2. **zeron.** Upstream `v0.3.2` is in this repo as branch `upstream-v032` (`703500ee1`): `git fetch origin upstream-v032`, then merge it into `zgx-port-cloud-032`.
   - Conflicts: apply the up138 rulings' spirit: upstream's engine, proto, sync and crates/* win unless a fork feature recorded in DECISIONS or batch notes depends on ours; for `apps/zgx/ui`, keep every fork feature Reina accepted (pills and roster, Sidecar BTB, picks RPB/RQB, image chips RFA, Home panel, footer chips 11+13A, html scroll chain, worktree move-draft, Tasks morph) on upstream's new structure. Record every non-obvious ruling in `up032-notes.md`.
   - Workspace version: take upstream's 0.3.2 in Cargo files only where the merge requires it; do not bump beyond, do not tag.
3. **Settle.** Full `zgx test ui` and `cargo test --no-fail-fast --tests` from `apps/zgx` (one at a time, CLOUD-RULES memory notes). Compare with the Mac baseline in `suite-fix-report.md`. A test of a feature upstream removed is deleted with its reason; one expecting our old shape where upstream's now stands is adapted; a real regression is fixed. Root crates only per CLOUD-RULES. `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step` last.
4. **Report** `up032-report.md`: conflicts and rulings, what upstream brought (user-visible list for What's New), suite numbers before/after, reds left with reasons, the `## Mac proof list` (`M032-M1...`: Dev shots of the fork features above, real trackpad scroll over an inline page, the Little Snitch-free engine connect after signed packaging, iOS/Android builds if upstream touched them).
5. Commit as `zgx up032: ...` (paths only, `git add -f` the `.maestro/` files, footer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`), push `zgx-port-cloud-032`.

## Not in the cloud

What's New, the GPT 6.1 Terra high review, version bump, tags, any push to `zeronsh/*` or to `ReinaMacCredy/zeron`: these stay with the Lead on the Mac, after Reina sees the report. Never sign in, never a real model (mock only).

## Delegation

Use fresh Opus sub-agents for the two merges (zgx, then zeron) and one for an independent correctness review of the zeron merge's conflict rulings (`up032-review.md`), as in the earlier stretches. Sub-agents never call the zeron `compact` tool.
