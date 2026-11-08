# Brief: U17, 2c pills, tray, triage, and the agent fan

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`. Refer to Reina by name or as they/them. Base is HEAD at start.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, sections `### Pill row above the composer`, `### Answer pill and waiting card`, `### Background agents and shells pills (composer/background.rs)`. Update the verdict cells of the rows you work on.

## Behavior to deliver

A person who runs agents on gpui all day finds the same pills on zgx: they see what runs, what is asking and what finished, across threads, and answer without leaving the chat. `crates/ui/src/composer/background.rs`, `composer.rs`, `transcript.rs`, `pickers.rs` are the reference. Read the memory notes in `/Users/reinamaccredy/.claude/projects/-Users-reinamaccredy-Code-zeron-fork/memory/`: `zeron-ask-pill`, `zeron-answer-pill`, `zeron-pill-row-popover`, `zeron-tray-row-detail`, `zeron-working-now-tree`, `zeron-subagent-brand-icons`, `zeron-sidecar-agent-model`, `zeron-child-input-wake`, `zeron-session-status-and-subagent-sinks`, `zeron-ask-pill-jump-hunt`.

Habits, each pressed on Dev:
- The pill row and its popovers float over the page; a pill coming or going does not move the composer or scroll the transcript.
- Answering from the waiting card goes to the thread that asked and leaves you where you are. This is the old jump bug: prove it does not jump.
- Stop on one row does not stop anything else. Stop does not kill sub-agents except where gpui's does.
- Click outside and Esc close, Esc before anything else. Hover shows actions.
- A row's state is never ambiguous: Reina complains about unclear thread state.

## The agent fan, locked

Reina clicked `.maestro/topic/zgx-port/mock/agent-fan.html` and said "B + C + A". Open that page, and build what `.maestro/topic/zgx-port/DECISIONS.md` section "Agent fan across providers (2026-11-06)" says: tiles on the composer's agent pill, the chat's tab, the sidebar row and the Sidecar's heading. Its motion and numbers are locked; the existing tile stack is `screens/shell/session_tabs.luau` `FAN`, `STACK`, `TILE`. The Lead's defaults at the end of that section are recorded for Reina's acceptance: build them.

Answer what the section asks: whether a chat not open has its children's provider data. If a host change is needed, name its cost. Measure the sidebar with fan rows at 1,000 sessions: scroll p50 and max against base, idle 0, no per-row timer.

## Upstream PRs to read first, read only

#1171, #1182, #1160, #1185 are named. `gh pr view N -R zeronsh/zeron`, `gh pr diff N -R zeronsh/zeron`. Reina's gpui fork has its own option D answer pill and roster, so those win over an upstream shape where they differ. #1182's "questions without stopping" and #1185's "empty Send stops background tasks" and #1160's "stop one tool alone": take them if they fit behind gpui's habits; say taken, part, or left and why, for each. #1171 is shared with U21: take here only what the pills need, and leave the transcript block to U21. Nothing goes back upstream.

## Keep

U15, U15b and U16 as landed. zgx's strengths: private text, plugins and their slots, templates, themes, zh-Hans, the 6-pane tree (pills per pane; a split tab shows no agents, by the locked rule). Too many doors is a complaint: where zgx has a second way to do what gpui does in one, say which you kept and why.

## Performance

- Idle 0 frames with a running agent's pill present only as gpui's own animation requires; say what ticks and how often. A settled roster: 0.
- Host: one watch per chat in view, one for the sidebar's data only if gpui has one. Say what closes each.
- Open and close of the roster at 50 rows, a chat with 100 finished agents: frame max, script. The keystroke at 1, 500, 5,000 characters on the final tree against `u16-report.md`, with the load average: the pill row does not read draft state.

## Owned scope

`apps/zgx/ui/ds/composer_dock.luau`, new `ds/*` for pills and the fan, `screens/chat/asks.luau`, `screens/chat/composer*.luau`, `screens/chat/session.luau`, `screens/shell/session_tabs.luau`, `ds/sidebar.luau` and `screens/sidecar.luau` for the fan alone, `apps/zgx/src/*` when Luau cannot reach data, v2 copies, fixtures, tests, locales. Other files only when a row needs it; say which. Excluded: `crates/**`, `.maestro/bundle/**`.

If mock does not produce a row's data (a child on another provider, an asking child, a shell), extend the mock seed so it does; never a real harness. Send only on a `mock` chat.

A new host action or stream raises `no host action named ...` on running Devs with an older host. Dev 60 and 61 are Reina's. Guard each so an old host reads as absent; name each.

## Saving into a tree Reina's windows load

Prove each change on a scratch copy of `apps/zgx/ui` first, tokens and one-liners included, then install by temp file and `mv`. A change over several files goes in by dependency order: what adds a thing, then its callers, then the removal of the old one. Read a patch's `+++` lines before any `git apply`.

## Proof

Your Dev is n 64, gpui reference isolated `Zeron Dev 72` on mock chats. Dev 60, 61, 62, 63, 66, 69 are not yours: never drive them. Popovers and cards stand in real popups: colour proofs via `popcap`, per BRIEF-COMMON.

Shots side by side with gpui, both themes, with art and without: each pill, the roster, a row's detail, the waiting card with several questions and tabs, background shells, finished. Fan shots beside the mockup: pill, tab, sidebar, Sidecar, three providers, one asking, one leaving, reduced motion. Sample colours and name differences. Long names, many rows, nothing there, narrow split pane. The motion is checked frame by frame by `frames` and captures, against the numbers locked.

Falsify the behaviours that could regress. Name what only Reina's hand can confirm.

Tests: full `zgx test ui` alone, then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies, last, after every other edit.

Report: `.maestro/topic/zgx-port/u17-report.md`, shots `.maestro/topic/zgx-port/shots/u17-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind.
