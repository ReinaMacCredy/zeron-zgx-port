---
name: zeron-html-open-card
description: "HTML \"Open in\" card merged to local main 2f7f1694 on 2026-09-28 (not pushed); browsers = html handlers that open https but not ssh; file:// in the Browser tab is scoped to the workspace root"
metadata:
  node_type: memory
  type: project
  originSessionId: 4aadbc8f-5944-4ffa-ba27-42d4e05ea4e0
  modified: 2026-09-29T00:48:46.113Z
---

The ChatGPT-style "Open in" card under a settled reply that links workspace `.html` files was merged to local main at 2f7f1694 on 2026-09-28 (commit bb5f976d). It is not pushed.

- The menu lists Zeron plus browsers only. Reina asked for this on 2026-09-28 after seeing editors and terminals in the list. A browser is a `.html` handler that also opens `https://` but not `ssh://`. iTerm and kitty declare http, https and public.html, so only the ssh rule excludes them.
- "Default" means the system default browser, not the default `.html` app.
- The remembered pick is `htmlOpenApp` in ui-settings.json.
- The Browser tab loads the file with `loadFileURL`, with read access scoped to the canonical workspace root. `allowed_file_navigation` in browser/model.rs gates file:// navigations. The card is macOS only.
- `ZERON_MOCK_REPLY=<markdown>` appends reply text to a mock run. With rpc_probe seeding, it puts a card on screen with no typing.
- In that session the shell and the zeron computer tools had no Screen Recording, so screencapture failed. Reina checked the Dev 40 bundle by eye instead.
- 2026-09-29 (merge d072e584, local main, not pushed): the card never showed in practice because agents write the path in backticks, not as a link. `HtmlTarget { dest, linked }` now also takes whitespace-free inline-code `.html` spans. The asymmetry is deliberate: a linked target to a missing file keeps the disabled card, but an inline-code target renders only once `html_files` holds `Ready` and the chat is local, so a passing mention shows nothing. The row goes Empty to card on the notify frame; gpui `layout_items` re-measures visible rows every frame, so no `remeasure_items` is needed.
- `html_files` never evicts `Missing`: a path mentioned before the file exists stays hidden (code span) or disabled (link) until the app restarts.

**Why:** the next session touching the card or the Browser tab needs the browser heuristic and the file:// boundary, which are not obvious from the code.

**How to apply:** keep file:// rejected in `normalize_address`, and widen access only through `open_workspace_file`. Related: [[zeron-fork-worktree-and-dev-bundle]].
