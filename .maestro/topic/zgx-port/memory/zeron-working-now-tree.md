---
name: zeron-working-now-tree
description: "Home Working now tree (option B) 370749d2 local main 2026-10-25 not pushed; background-only chats + subagent/shell lines, click opens roster/tray; mock-script recipe for background tasks and roster"
metadata:
  node_type: memory
  type: project
  originSessionId: dd09b248-a145-4a14-b91b-ad0912b228fb
  modified: 2026-10-24T17:44:52.476Z
---

Working now widget option B (Tree) committed 370749d2 on local main 2026-10-25, not pushed. Topic folder .maestro/topic/working-now-widget (DECISIONS.md, mock-script.json, proof/).

- `home::running_agents` now keeps Idle/Completed chats with background work; `background_work()` lists agent tasks, running delegates, an unnamed "N subagents" line (running_subagents minus named agents), shells, others.
- Click path: `HomeEvent::OpenChatPanel` -> `Composer::open_panel_when_bound` (pending survives the BackgroundUi reset, 3 s PANEL_WAIT).
- The composer roster lists only transcript Agent spawns with `subagent_ref` (`zeron_doc::background::agent_runs`), not `BackgroundTask` agents; a mock script needs `toolCall` `{"kind":"unknown","name":"Agent: X"}` plus a `subagent` event with `parentToolUseId` for the roster to have rows.
- A mock turn keeps its background tasks after the turn only if the stream stays open: script `done` then `{"sleep":3600000}`; `remove_run` at stream end clears them.
- Proof gotchas: `icon()` svgs draw nothing without `.text_color`; a fresh Dev bundle opens onboarding with no a11y nodes, so set `onboardingCompleted: true` in `<root>/data/ui-settings.json` and relaunch; rpc_probe needs `ZERON_DATA_DIR=<root>/data` for the IPC token; `createSpace` on a path that already has a space returns ok but `createChat` then says "no such space"; a fully covered Dev window stops drawing, so run every capture in one script right after launch; `zeron ui launch` with a minimal PATH needs a dir holding cargo/rustc symlinks (/opt/homebrew/bin).
- `escape_monitor::the_first_arm_wakes_a_listener_thread_already_asleep` fails at base 8b03cc42 too (timing under load).

Related: [[zeron-home-widgets]], [[zeron-ui-driver]], [[zeron-fork-worktree-and-dev-bundle]].
