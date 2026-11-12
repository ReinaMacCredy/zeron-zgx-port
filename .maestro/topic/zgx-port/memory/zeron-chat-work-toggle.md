---
name: zeron-chat-work-toggle
description: "ChatGPT-style Chat | Work toggle on New chat + hand a projectless chat off to a project as a read_thread pointer; merged local main 359f0cb2 2026-10-17, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: ab4fab3c-a5b0-4d0f-9dd9-a3c554385101
  modified: 2026-10-17T04:53:39.571Z
---

Built 2026-10-17 (w262, children w264-w266; w263 cancelled). Merged to local main as 359f0cb2
(toggle dc1b6eda + handoff 5cd6dffb), not pushed. Decisions: `.maestro/topic/chat-work-toggle/owner-decisions.md`.

- Chat = existing upstream projectless chat (`space_id: None`, folder `~/.zeron/scratch/<date>-<id8>`),
  toggled via `select_space(None)`/`no_project`; Work restores the project left (`AppState.work_space`,
  `select_work`). No hidden "Chats" space: `sweep_orphans` would delete it. Chat choice persists
  through `composer-defaults.json` (`noProject`), so restarting keeps the tab.
- Sidebar: rows off the current tab dim to 0.45 only on the New chat canvas (no chat selected), in
  every sidebar mode; ByProject merges projectless chats of all devices into a "Chats" group pinned top.
- Handoff: `ContinueInNewThread {targetSpaceId}` creates the new thread in the project cwd; packet is a
  pointer (`HandoffKind::Pointer`, "Read it with the zeron read_thread tool") when the tool server is up
  and read_thread is not disabled, else the old text transcript packet. Source gets a plain note
  "Handed off to <project> › <title>". Menu section "Hand off to project" in shell/handoff.rs.
- Proof knobs that worked: seed `composer-defaults.json` (`project`/`noProject`) + `ui-settings.json`
  (`appshotWelcomeAcknowledged: true`, `sidebarOrganization`) before launch to pick the tab without
  clicks; `ZERON_OPEN_CHAT=<id>` + `ZERON_OPEN_DIALOG=handoff` for the menu; rpc_probe `CreateChat`
  without `spaceId` but with `deviceId` mints a projectless chat; `QueueCommand` request needs a
  string `cwd` (null is rejected).

**Why:** Reina wanted ChatGPT's Chat/Work split where Chat is still a full agent, only projectless.
**How to apply:** follow-ups (clickable "Handed off to" link, "+" on the Chats header) build on these
paths; see [[zeron-fork-worktree-and-dev-bundle]].
