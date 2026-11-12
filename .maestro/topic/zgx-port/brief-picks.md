# Brief: html_render picks in the composer (RPB + RQB) and image chips (RFA)

Reina picked on 2026-11-13. Spec: `.maestro/topic/zgx-port/picks-surface-mockup.html` (tab 1 option B = RQB, tab 2 option A = RFA) and DECISIONS.md entries RPB, RQB+RFA. Read the mockup's CSS/JS for sizes and motion.

## Behavior
1. RPB: a pick clicked on an inline html_render page lands in the draft as an inline token at the caret (code + label, e.g. "A2 Dark"), not as typed "a1 b2" text; re-picking the same group replaces that group's token; deleting the token un-picks it on the page.
2. RQB: while a page in the chat has unpicked groups, a pill sits above the composer: "<page title> · N groups to pick". Clicking opens a card listing every group and its options with their descriptions; clicking an option picks it (same path as clicking on the page). The pill counts down and hides when all groups are picked or the page is gone.
   - The pick script (`apps/zgx/src/html_pages.rs` PICK_SCRIPT) must report every option's code, label and description in its "ready" message, not only groups (code, name).
3. RFA: pasting or attaching an image inserts an "Image N" chip with a 16px thumbnail at the caret; the message carries `[Image N](zeron-image:N)` paired with the upload of that name (proto `crates/proto/src/attachment_mentions.rs`), as gpui `crates/ui/src/composer.rs` `adopt_staged_attachments` does for files. Non-image files get gpui's file chips `[name](zeron-attachment:N)`. Deleting a chip drops its upload. Sent messages show the same chips.
   - Lane A just landed the inline pasted-text chip (zeron-attachment link + upload, `ds/composer.luau`, `ds/references.luau`, `ds/user_message.luau`); build on it, do not make a second chip system. Also finish lane A's two leftovers there: clicking a chip in a sent message opens its viewer (the click never reached the handler), and clicking the pasted-text chip in the composer expands it back to text.
4. Copy through locale (en + every locale shipped).

## Lane rules
Read `.maestro/topic/zgx-port/lane-rules-1113.md` and follow it (worktree `.maestro/worktree/lane-p`, branch `lane-p` off current main, seed target, Dev 83 with its own root/name/bundle id/IPC port, mock engine, no sign-in, no port 27654, nothing under ~/.zeron, bless v2 if a template copy changes, no real models: mock, else Haiku/Luna). Disk: scripts/gc-target.sh before each build; stop building under 12 GB free and say so.

## Proof
- Dev 83 screenshots, light and dark: a page with 3 groups → pill → card open → one pick from the card and one from the page → tokens in the draft; pasted image chip with thumbnail in composer and in the sent message; a file chip.
- List differences against the mockup options.
- Extend the nearest existing tests (chat_pages pick tests, chat_paste) for: pick lands as a token and re-pick replaces; pill count; image chip link paired with its upload.
- Report: `.maestro/topic/zgx-port/lane-p-report.md`.
