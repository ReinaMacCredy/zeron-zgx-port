# Brief: "Beside this thread" as tabs by kind (BTB)

Reina picked B on 2026-11-13. Spec: `.maestro/topic/zgx-port/beside-thread-mockup.html`, option B (read its CSS/JS; "Hiện tại" lists what is wrong today).

## What is wrong today (apps/zgx/ui/screens/sidecar.luau, copied from gpui shell/summary.rs)
- `beside` lists every non-archived child thread, oldest first, in the live list: days-old side chats and delegated reviews sit between running agents and running shells, then "N more".
- The heading's "N running" contradicts a list that is mostly finished.
- "Previous agents (N)" holds only sub-agents; finished child threads never go there.
- Shell rows show the raw command (`EXTRA_ENV="ZER…`, `/private/tmp/…`) although `BackgroundTask.description` (crates/proto/src/entities.rs ~1493) carries the agent's one-line description.

## Behavior to deliver
1. The Beside section gets a segmented tab bar under its heading: Agent | Thread | Shell, each with its live count (agents running, threads working or asking, shells running), shape as in the mockup (24 high segments in a 2px-padded well, selected = popover surface + soft shadow).
2. Agent tab: running sub-agents, newest first; then a folded "Previous (N)" with "N failed" in danger ink: every finished sub-agent, newest first.
3. Thread tab: child threads that need you (input / approval / plan) first with the amber "asking" dot, then working ones, then a folded "Previous (N)": every other child thread of any age, newest first (by last message), with its age.
4. Shell tab: running shells, the description as the label (fall back to the command), the command in the row's hint/tooltip, Stop on hover as today.
5. Which tab opens: a tab holding an asking thread (and it shows an amber dot on its segment); else the first tab with live work; else Agent. The choice is per chat and kept while the chat stays open; switching tabs does not jump when counts change.
6. A kind with no rows at all hides its segment; with only one kind left the bar is not shown (plain list as that tab).
7. The heading's count is the total live count; "Stop all" stays at the section foot.
8. Copy via locale (en + every locale the sidecar strings have). The Sidecar's rail popover for Beside (`popover_for("beside", …)`) shows the same content.

## Owned scope
screens/sidecar.luau, its locale keys, tests/sidecar.test.luau (extend), the template copy if one exists (bless v2). Not ds/pills or the fan (keep your own lane-E changes there as they are).

## Proof
- Dev bundle (your Dev 86, mock engine, no sign-in) screenshots: a chat with 3 running agents + 2 finished, 2 old side chats + 1 asking delegate, 2 shells with descriptions: each tab, Previous open, light and dark. List differences against mockup option B.
- Extend the existing sidecar/beside test: old finished child threads land in Thread > Previous, not the live list; the asking thread's tab opens first; a shell row reads its description.
