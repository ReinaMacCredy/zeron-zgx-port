# Brief: move the whole draft to a new thread (15A)

Reina picked 15A on 2026-11-13 (A only: the menu at the send button; the drag of option B is NOT in scope).
Spec: `.maestro/topic/zgx-port/draft-to-new-thread-mockup.html`, option A (read its CSS/JS).

## Behavior to deliver
1. A small chevron button (18 wide, the composer's chip height, quiet ink, hover wash) sits left of the send button whenever the draft has content (text, attachments, quotes, picks, comments). Empty draft: no chevron.
2. Clicking it opens a menu above (popover, the app's menu look, ~268 wide, align end):
   - "Send" ⏎
   - separator
   - "Move draft to new thread" ⌘⇧N: opens a new thread and puts the whole draft there UNSENT: the text with its caret at the end, every attachment (images, files, videos, pasted-text chips, appshots), quotes, browser picks, review comments. The source composer is left empty.
   - "Send in new thread" ⌘⇧⏎: same, then sends it at once in the new thread.
   Esc / outside click closes; ↑ ↓ Enter work in the menu. Check ⌘⇧N and ⌘⇧⏎ are free in zgx's shortcut table first; if taken, pick free ones and say which in the report.
3. The new thread: same project, checkout/worktree choice, device, model, effort, access mode and agent profile as the source chat; it opens as the active tab (a new tab in the strip) as New chat does today.
4. The draft is MOVED, not copied (the source draft cleared and its saved draft removed). A toast near the top of the chat area: "Draft moved to a new thread" / "Sent in a new thread" with "Undo" for ~5 s. Undo (move only): closes the new thread if it is still empty and unsent, and restores the draft into the source composer exactly. For "Send in new thread", the toast has no Undo.
5. Motion: the draft pill fades/slides out (~320 ms, the app's ease) and the new thread's composer arrives from 16 px below with fade; the new tab appears with the strip's own tab entrance. Reduced motion: 120 ms crossfades.
6. Works from the side chat composer too only if the same component carries it for free; otherwise main chat composer only (say which).

## Mechanism hints
- The draft's parts and how they are sent: screens/chat/carried.luau (Carried.pack), screens/chat/shared (cargo/chips), the composer's drafts persistence.
- New thread creation as the New chat command does it (find the command/shortcut path, e.g. app_commands / zeron_commands / shell new chat); prefer reusing it and seeding the new chat's draft through the existing draft store rather than a new channel.
- gpui reference for carrying a draft with attachments: crates/ui/src/composer.rs test `initial_canvas_carry_preserves_an_attachment_only_draft` and the code it covers.

## Owned scope
ds/composer.luau (the send group only: keep edits local, lane A is also editing this file for the footer and collapse), screens/chat/composer.luau, the new-chat path, locale strings, the template copy of screens/chat/composer.luau, tests/fixtures. Not: footer chip, collapse toggle (lane A).

## Proof
- One UI test: move draft with text + 2 attachments + a quote -> new thread active, its composer holds all of it unsent, source composer empty; Undo restores and removes the new empty thread. One for send-in-new-thread sending once with the attachments.
- Dev bundle screenshots: menu open; after move (new tab, draft present, toast); after undo.
