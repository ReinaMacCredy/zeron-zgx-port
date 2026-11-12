# Lane E report

Worktree `.maestro/worktree/lane-e`, branch `lane-e` off main 279cc5610. Dev N=86 (port 49886).

## 1. Sub-agent thinking chip followed the main chat's effort

Cause: `apps/zgx/ui/screens/chat/roster.luau` `spawn_row` set `reasoning = sub.reasoning or input.reasoning`, and `pills.luau` `runs_of` passed `reasoning = s.effort` (the open chat's current effort) as `input.reasoning`. A spawn whose call names no effort (every Claude Code `Agent` call without `effort`) took the parent's live effort, so changing the parent's picker changed every row. The spawn's own effort comes from its call input (`apps/zgx/src/chat.rs` `subagent_reasoning`, the same keys as `zeron_proto::ToolCall::subagent_reasoning`); no harness reports a running sub-agent's effort (no such field in crates/engine), so the spawn's input is the only source.

Fix: the row takes `sub.reasoning` alone; the parent's effort is no longer passed in. A spawn with no known effort shows no thinking chip. The drill-in card reads the same row (`first.reasoning`), so it is right too. Delegated children (`c.reasoning`) were already their own.

Commit: 528a441c5.

Check: new UI test `a row's thinking is its agent's own effort, never the chat's, before or after the chat's changes` in `apps/zgx/ui/tests/chat_pills.test.luau` (chat effort medium, sub a with no effort, sub b with xhigh; then chat effort low).
- Before fix: `FAIL ... chat_pills.test.luau:105: expected true to be false` (row a showed "Medium").
- After fix: `ok ... 1 passed, 0 failed`.
- Neighbours: `zgx test ui` filters "roster" 3/3, "Stop" 8/8, "drill-in" 1/1, "parent stays" 1/1, "one run names" 1/1, "fan" 4/4. `zgx lint ui`: 0 errors.

Second cause (the source): the spawn's effort never reached any client. `crates/doc/src/parts.rs` `sanitize_tool_call` strips a spawn's input before the call enters the doc and keeps only `zeron_proto::SUBAGENT_INPUT_KEEP` (model keys + `subagent_type`). The effort keys were not on that list, so `sub.reasoning` (zgx) and `run.reasoning` (gpui) were always empty in real docs, and the parent fallback was the only thing that ever drew the chip. Found on Dev 86: spawn n1 named `"effort":"high"`, the engine journal has it, but the host's `chat.subagents` row had `reasoning: null`.

Fix 2: `SUBAGENT_INPUT_KEEP` also keeps `effort`, `reasoning_effort`, `reasoningEffort`, `reasoning` (short level words, same privacy class as the model id; the prompt still stays host-local). Commit e30b95206.

Check: `crates/doc` test `sanitize_keeps_a_spawns_model_and_drops_its_prompt` extended with `"effort": "high"` and `clean.subagent_reasoning() == Some(High)`: before the keep-list change `FAILED` (left lacked `effort`), after `ok` (`cargo test -p zeron-doc --lib sanitize`: 8 passed). `cargo test -p zeron-proto --lib subagent`: 3 passed.

Dev 86 (old engine, before fix 2): rows with no named effort show no thinking chip although the chat runs at High (`shots/lane-e/dev86-native-roster.png`); before fix 1 they showed the chat's High.

Dev 86 after fix 2 (engine rebuilt from this branch, `cargo build -p zeron --bin zeron-engine`): chat "beside" spawns Lane B with `"effort":"high"` and Lane A/C with none. The roster shows `thinking High` on Lane B only (`shots/lane-e/dev86-roster-effort-high.png`, chat at High). After ⌘− twice the chat is at Low; Lane B still says High and A/C show no chip (`dev86-roster-effort-after-chat-low.png`).

Left: gpui `crates/ui/src/composer/background.rs:773` and `:1365` keep the parent fallback (`run.reasoning.or(chat_reasoning)`). Not changed (gpui slated for removal; `zeron-ui` build cost). If gpui ships again: `run.reasoning` alone, drop `chat_reasoning`.

## 2. Tab icon: "Z" tile with a Claude badge

Cause: the "Z" was not a Zeron mark. It was the zeron-fork project's tile (initial Z, pink hue). The tab in Reina's shot is the Lead's own chat "Redesign Settings Page Plan" (claude-code, Opus, working), not a sub-agent thread. While a chat runs agents, `session_tabs.luau` `agents_lead` drew the agent fan, putting the project tile in front and one bordered provider tile per maker behind it (here one Claude tile, read as a "badge"). The sidebar and Inbox row drew the same bordered tiles (`screens/shell/sidebar.luau` `fan_view`) next to the row's own bare brand mark. This was DECISIONS.md "Agent fan across providers (2026-11-06)" option B as built.

Fix (per Reina's follow-up, relayed by the Lead): "nếu là sub agent cùng họ ... thì nó phải claude logo thay vì cái z với icon claude", and "dùng icon không viền ... khỏi cần card kiểu này cho sidebar và tabbar":
- `Pills.foreign(tiles, chat)` keeps only the fan tiles of another maker than the chat's own (its `mark`, model maker first, or its `agent`).
- Tab: a chat of a known brand whose agents are all its own shows just its bare brand mark (`own` state). If another maker's agents run too, it shows its bare mark with those makers' bare marks beside it (AgentFan `bare`: side by side at 14 pt, no tile, no turn, no shadow). A chat of no known brand keeps the old project tile plus bordered fan. The asking dot of a folded agent goes on the lead mark in the mixed state.
- Sidebar and Inbox row: the fan holds only other makers' agents, drawn bare (`bare = true`). A row whose agents are all its own shows no fan.
- `ds/agent_fan.luau` gained `bare`; the composer pill's fan and the Sidecar heading are unchanged.

Amendment to record: this amends the 2026-11-06 agent-fan decision. Option B's tab, "the project's tile in front and at most 2 providers behind it", now holds only for a chat with no known brand. Otherwise the chat's own agents fold into its bare mark. The Lead is relaying this to Reina.

Behaviour to note for acceptance:
- A tab whose agents are all native shows its brand mark, not the working spinner. The fan used to replace the spinner the same way.
- With nothing on the tab or row to click, a tab or row with only native agents no longer opens the roster from there. The composer pill still opens it.
- Sidebar row with only native agents: the row falls back to its pre-fan running count (bot glyph plus N, `ds/sidebar.luau`, gpui's count). The Lead ruled: keep the count.
- The asking dot of a folded native agent shows on the tab's lead mark only in the mixed state; with only native agents (the bare mark alone) and on sidebar rows it is not shown. The composer pill and the roster still mark the asking agent.

Commit: 14737fd5f.

Check:
- New UI test `a chat's own agents fold into its mark on its tab and its row; another maker's still fan out` (`apps/zgx/ui/tests/session_tabs.test.luau`, fixture command `agents_at_work` in `ui/shell_fixture.luau`).
  - Without the fix (the four source files swapped back to HEAD): `FAIL ... session_tabs.test.luau:938: expected true to be false`.
  - With the fix: `1 passed, 0 failed`.
- Neighbours: filters "fan" 5/5, "tab" 129/129, "sidebar" 50/50, "roster" 3/3. `zgx lint ui`: 0 errors.
- Dev 86 (mock harness; chats on model `claude-opus-5-5` via `ZERON_ZGX_MOCK_CATALOG`; mock script spawns two native agents in "native" and one native plus one `gpt-5.5` in "mixed"):
  - `shots/lane-e/dev86-native-tab-sidebar.png`: tab "native" shows only the bare Claude mark; its sidebar row shows no tile.
  - `shots/lane-e/dev86-mixed-tabs-crop.png`: tab "mixed" shows a bare Claude mark plus a bare OpenAI mark, the same size as the other tab's mark.
  - `shots/lane-e/dev86-mixed-sidebar-crop.png` and `dev86-mixed-tab-sidebar.png`: row "mixed" shows only the bare OpenAI mark, and row "native" shows the bot count.
  - Shots are under `.maestro/topic/zgx-port/shots/lane-e/`.
- Rig: no build (disk at the 10 GiB floor; both fixes are Luau only). The Dev ran the main checkout's `apps/zgx/target/debug/zeron-zgx` (built 03:01) and `target/debug/zeron-engine`, both APFS-cloned, with `ZERON_ZGX_UI` pointed at this worktree's `apps/zgx/ui`. Launch script and mock files: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/dev86/` (`launch.sh`, `script.json`, `catalog.json`). The data root is under `.maestro/worktree/lane-e/target/zgx-dev86/`.

## BTB: Beside this thread as tabs by kind (Reina's option B)

Scope: `apps/zgx/ui/screens/sidecar.luau`, `ui/locales/en.json` and `zh-Hans.json` (the sidecar strings live only there), and `ui/tests/sidecar.test.luau`. sidecar.luau has no zeron-v2 template copy.

What changed:
- **One model per kind.** The old `beside` list put agents first, then every child thread oldest first behind an "N more" row, then shells. It is now `kinds`: for each kind, its live rows, its Previous list, its live count and its failed count.
- **Agent tab.** Running sub-agents, newest first. Previous holds every finished sub-agent, newest first, with the failed count.
- **Thread tab.** Asking threads (input, approval, plan) come first, then working ones (working, connecting, waiting), each newest first. Previous holds every other child thread, newest first by `updated`, with its age.
- **Shell tab.** Running shells. The label is the task's `name`, which the host sets to `BackgroundTask.description` (or to the command when there is none). The command goes in the hint and tooltip, and Stop still shows on hover. The old code put the command in the label.
- **Which tab opens.** Once a chat has work, its tab is pinned: to the tab holding an asking thread, else to the first kind with live work. The pick holds while the chat stays open, so counts moving do not switch it, and is let go when the chat changes. Clicking a segment sets the pick and closes the fold.
- **Hiding.** A kind with no rows, live or previous, hides its segment. With one kind left there is no bar, just that list. With nothing at all the section says "Nothing beside this thread".
- **Heading count.** `sidecar.running`, now "{n} running", counts all live work: agents, threads working or asking, and shells. The rail badge and the rail's Beside popover read the same data, so the popover shows the same tabs.
- **Agent row icons (Reina's addition).** Each agent row shows its provider's bare mark, model maker first. A sub-agent uses its own `agent` (its model's maker), else the chat's `mark`, else the chat's `agent`. A child thread run by an agent uses its own `mark` or `agent`. Side chats and forks keep their glyphs, and shells keep the terminal glyph. The generic bot glyph shows only where no brand is known.
- **Tab bar.** 24-high segments in a 2px-padded well (`$zeron.secondary.bg`, radius 8). The selected segment is `$popover.bg` with `$shadow.sm`. Counts are faint. The Thread segment shows an amber (`$warning`) dot while a thread asks.
- **Locale.**
  - `sidecar.previous` is now "Previous ({n})" / "之前（{n}）".
  - Added `sidecar.tabs` and `sidecar.tab.{agent,thread,shell}`.
  - `sidecar.running*` no longer says "agents".
  - Removed `sidecar.more` and `sidecar.show_fewer`, which nothing uses once the "N more" row is gone.

Checks:
- **New test:** `beside the thread by kind: the asking thread's tab opens, old threads fold under Previous, a shell reads its description`. It checks that:
  - the asking thread's tab opens, with the asking thread above the busy one, and the Thread segment shows the asking dot;
  - a 3-day-old side chat stays out of the live list and appears only once Previous is opened;
  - the shell row reads "Launch Dev 86", not its command;
  - the Agent tab shows the running agent and not the finished one.
- **Updated tests:**
  - `running agents lead and the rest fold under Previous` also asserts that a chat with only agents shows no bar.
  - `elapsed and ago ...` opens Thread > Previous, where the old children now live. It also moves the pointer out of the Sidecar before hovering the machine row: the refresh runs when the pointer enters the Sidecar, and after the clicks the pointer was already inside.
- **Targeted filters, all passing:**

  | Filter | Result |
  |---|---|
  | "stop all" | 3/3 |
  | "stands beside" | 2/2 |
  | "folded by hand" | 1/1 |
  | "narrow column" | 1/1 |
  | "rail button" | 1/1 |
  | "fold under Previous" | 2/2 |
  | "by kind" | 1/1 |
  | "elapsed and ago" | 1/1 |
  | "tick comes" | 1/1 |
  | "comparison answered" | 1/1 |
  | "Expand" | 5/5 |
  | "panel's home" | 3/3 |
  | "side chat" | 74/74 |
  | "sidebar view option" | 1/1 |

- **Lint:** `zgx lint ui` reports 0 errors.

Dev 86 proof (mock harness):
- Setup: chat "beside" spawns 5 agents (3 running, 1 done, 1 failed) and reports 2 shells with descriptions. Side chats opened from it: one asking (the mock `ask` step), some finished, one still working.
- Shots, under `shots/lane-e/`:
  - `btb-agent-light.png`: the Agent tab, with Claude marks and "Previous (2) · 1 failed".
  - `btb-agent-previous-light.png` and `-crop`: the Agent tab with Previous open.
  - `btb-thread-previous-light.png` and `-crop`: the Thread tab with the amber dot and Previous open.
  - `btb-shell-light.png` and `-crop`: the Shell tab, with "Launch Dev 82 with mock usage" and "Launch Dev 86", and Stop on hover.
  - `btb-agent-previous-dark.png`, `btb-thread-previous-dark.png` and their `-crop` files: the same in dark.

Differences from mockup option B:
- A thread row that is open in the panel reads "Open" (in accent) instead of its state. That is the Sidecar's existing rule for open lanes, kept.
- In the Thread tab, working threads follow the asking ones, as the brief says. The mockup shows asking threads alone above Previous.
- Sizes follow the app's tokens: rows 28, text md, counts xs.
- The heading keeps its existing agent fan (bordered tiles) beside "Beside this thread". That fan is not an agent row and was left as is.
- The mock cannot name threads or age them by days, so the shots show "Sidechat: beside" titles and ages in minutes. The test covers the 3-day-old case.

Left:
- The asking tab wins only when the chat opens or first gets work. If an ask arrives after the tab is pinned, the amber dot on the Thread segment is the only signal. This follows the brief's rule that switching tabs does not jump when counts change.

## Branch

`lane-e` (worktree `.maestro/worktree/lane-e`), off main 279cc5610. Commits:
- 528a441c5: the roster's thinking chip shows the sub-agent's own effort, never the chat's (bug 1, the UI half).
- 14737fd5f: native sub-agents fold into the chat's bare brand mark on its tab and sidebar row (bug 2).
- e30b95206: the doc keeps a spawn's effort keys (bug 1, the source half). This is Rust, in crates/proto and crates/doc, so the engine must be rebuilt.
- 6869f5362: BTB, the Sidecar's Beside section as Agent | Thread | Shell tabs, with brand marks on agent rows.

Not merged. The running app keeps the old code until Reina rebuilds; e30b95206 also needs a new engine. Dev 86 (app and engine) has been quit, and its data is under `.maestro/worktree/lane-e/target/zgx-dev86/`.
