# Brief: U18, 2d model picker and the locked effort slider

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`. Refer to Reina by name or as they/them. Base is HEAD at start.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, under `## Model picker and agent profiles`, sections `### Tabs, search, model rows`, `### Provider and model switch mid chat`, `### Every place the picker opens`, and those of `### Other pickers living in pickers.rs` that U16 and U17 left. Profile rows and `### Saving or editing a profile from the picker` are U19: leave them with their door working. Update the verdict cells of the rows you work on.

## Behavior to deliver

Reina changes model and reasoning many times a day. The picker opens, reads and answers the keys as gpui's does: tabs, search, rows, context card, compact or full layout, provider switch mid chat. `crates/ui/src/pickers.rs` and `composer.rs` are the reference. Read the memory notes in `/Users/reinamaccredy/.claude/projects/-Users-reinamaccredy-Code-zeron-fork/memory/`: `zeron-effort-slider-card`, `zeron-picker-layout-toggle`, `zeron-provider-switch-design`, `zeron-profile-chip-split`, `zeron-add-provider`, `zeron-subagent-brand-icons`.

Habits, each pressed on Dev:
- A picked model lands on this chat at once and the chip says it. A model null chat shows the default as gpui, not `Choose…` (U15 and U16 both named this).
- Keyboard all the way: open, type to filter, arrows, Enter, Esc, Tab between tabs. Focus returns to the draft on close. Click outside closes.
- The composer does not jump as the chip's label changes.
- Tokens, not dollars. Zeron icons.

## The slider, locked

Reina clicked `.maestro/topic/zgx-port/mock/effort-slider.html` and said "okay rồi chốt đi". Build what `.maestro/topic/zgx-port/DECISIONS.md` section "2026-11-06, effort slider in U18" says, on every point: the fill from `effort_slider.luau`'s ASCII field, and the rest as locked. Read the section and the page first. Motion is checked frame by frame against the locked numbers, and the page is the reference for feel. Idle 0 frames with the slider showing and at rest: the ASCII field does not run unless the locked rule says so, and then only while the card is open.

## Upstream PRs to read first, read only

#1237 is named (the picker answers the keys, lists say when they could not be had). Also check open PRs touching `ds/model_picker.luau`, `ds/effort_slider.luau` and `screens/chat/composer*.luau`. `gh pr view N -R zeronsh/zeron`, `gh pr diff N -R zeronsh/zeron`. Name each overlap: taken, part, or left and why. Nothing goes back upstream.

## Keep

U15 to U17 as landed. zgx's strengths: private text, plugins and their slots, templates, themes, zh-Hans, the 6-pane tree: the picker from a pane's or the side chat's composer changes that chat. Too many doors is a complaint: where zgx has a second way to do what gpui does in one, say which you kept and why.

## Performance

The picker's open with many providers and many models (extend the mock until it has 200 rows): first frame, max frame, script, and filter per keystroke. Idle 0 with it closed; 0 with it open at rest, unless the locked slider rule says otherwise, then say how many. No watch left once closed. The keystroke at 1, 500, 5,000 characters on the final tree against `u16-report.md`, with the load average.

## Owned scope

`apps/zgx/ui/ds/model_picker*.luau`, `ds/effort_slider*.luau`, `ds/composer*.luau` for the chip, `screens/chat/composer*.luau`, `apps/zgx/src/*` when Luau cannot reach data, v2 copies, fixtures, tests, locales. Other files only when a row needs it; say which. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`, `screens/sidecar.luau`, `screens/shell/**` beyond a one-line need, which you name.

If mock lacks a row's data (a provider with no key, an instance, a locked model, effort by provider), extend the mock seed. Send only on a `mock` chat.

A new host action or stream raises `no host action named ...` on running Devs with an older host. Dev 60 and 61 are Reina's. Guard each so an old host reads as absent; name each.

## Saving into a tree Reina's windows load

Prove each change on a scratch copy of `apps/zgx/ui` first, tokens and one-liners included, then install by temp file and `mv`. A change over several files goes in by dependency order: what adds a thing, then its callers, then the removal of the old one. Read a patch's `+++` lines before any `git apply`.

## Proof

Your Dev is n 64, gpui reference isolated `Zeron Dev 72` on mock chats. Dev 60, 61, 62, 63, 66, 69 are not yours: never drive them. The picker stands in a real popup: colour proofs via `popcap`, per BRIEF-COMMON.

Shots side by side with gpui, both themes, with art and without: each tab, search with and without results, compact and full, the slider at each level, the context card, a mid chat switch, each place the picker opens. Long names, many rows, none, narrow split pane. Sample colours and name differences. Falsify what could regress. Name what only Reina's hand can confirm (a real drag on the slider, for one).

Tests: full `zgx test ui` alone, then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies, last, after every other edit. Run the full suites after your last edit, comment-only ones included.

Report: `.maestro/topic/zgx-port/u18-report.md`, shots `.maestro/topic/zgx-port/shots/u18-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind.
