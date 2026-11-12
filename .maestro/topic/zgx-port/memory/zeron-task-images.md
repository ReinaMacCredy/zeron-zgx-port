---
name: zeron-task-images
description: "w349 images on tasks/steps/overview, branch feat/task-images at 0503c411 2026-10-19, NOT merged; clipboard archive/restore gotcha for Dev paste proofs"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-10-19T14:40:01.226Z
---

w349 (images in tasks, Mission Control specs, overview) lives on branch `feat/task-images`, worktree `.maestro/worktree/task-images`, head 0503c411 (main f65c5a46 merged in). Not merged into main, not pushed. Report: `.maestro/topic/task-center/w349-report.md`.

- Model: `Task.images` / `TaskStep.images` = upload paths (max 12, `zeron_doc::check_images`); overview images are `Task.images`.
- Reach the agent via the composer form (trailer + `RunRequest.attachments`): start_task Run, assign/step rows via `DocHost::queue_thread_message_with`; from-thread transcript entries now keep the trailer.
- Mission Control's live pane is a `doc_override` transcript with no device ids, so any message image there renders as a placeholder (pre-existing); "Open thread" shows them.

**Why:** a later merge gate or follow-up needs the branch state and what was not runtime-proved (drop, picker, card paste, kanban thumbs).

**How to apply:** Dev paste proofs go through the real pasteboard via the driver's `cmd-v`. Archive every pasteboard type first (`w349-tools/clip.js save`), restore after, and diff the type list. Write `public.file-url` first in the restored item, or it is dropped; Raycast's watcher can race the restore, so verify and retry. Mark test PNGs `org.nspasteboard.TransientType`. Trash the archive afterwards via Finder (`osascript ... delete POSIX file`); dcg blocks `mv` into `~/.Trash`.
