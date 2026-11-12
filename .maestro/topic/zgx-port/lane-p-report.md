# Lane P: html_render picks in the composer (RPB + RQB) and attachment chips (RFA)

Branch `lane-p` in `.maestro/worktree/lane-p`, based on main 759221a2e. There is one commit, **6b8e6b4cb**. It is not merged and not pushed. No zgx fork change was needed.

## RPB: a pick is an inline token in the draft
- **Before:** picks lived in a tray of slots (`HtmlPicks.Tray` in `ds/composer_cargo`).
- **Now:** a pick lands as a `references` token of the new kind `pick`, at the caret:
  - The token shows the code in semibold, then the label, on the pick colour at 16% (`references.pick_wash`).
  - The caret comes from `references.caret`, which the field's `on_caret` records per draft.
  - `shared.put_words` does the inserting and adds a space before and after as needed.
- **Re-pick in the same group:** swaps the token in place (`pages.place`, then `swap_token` through `find_chip`).
- **Same option clicked again:** removes its token.
- **Token deleted from the words:** the cargo pick goes, and the page un-ticks. `ds/composer` runs an effect over `references.gone`, which works in every composer, side chat included.
- **What the agent gets:** each token is sent as its code (for example `B1 A2 làm theo`), followed by the unchanged picks block (`with_picks`, which proto still parses).
- **Tray removed:** `HtmlPicks.Tray` and its locale keys are deleted.

## RQB: a pill and a card
- **Option data:** `PICK_SCRIPT` `ready` now sends `menu()`: each group with its options as `{code, label, desc}`. `desc` comes from `data-zeron-desc`, falling back to `title`.
  - The pick message's `groups` stays `code`/`name` only.
  - `html_card` `groups_of` parses both the ready message and a pick's groups, which folds the duplicate parsing that was in `clean_pick`.
- **Page registry:** `pages.ready` records each page in the shared `chat.picks.pages`. `pages.waiting(chat, messages)` returns the newest page that is still in the chat and still has groups left to pick, net of picked and sent groups.
- **Pill and card:** `screens/chat/picks_pill.luau`, joined to `Pills.Row` (prop `picks`, its own `picks_open`, exclusive with the other cards).
  - The card lists every group and option with its description and a tick.
  - A click picks through the same path as the page (`Pages.place`).
  - The card closes when nothing is left to pick. The pill counts down and hides.
- **Copy:**
  - `PICK_GUIDE` in `crates/proto/src/html_render.rs` now names `data-zeron-desc`.
  - The mock pick page (`crates/harness/src/mock.rs`) carries descriptions.

## RFA: attachment chips
- **Images:** every staged image is renamed `Image N.ext`, as gpui does. Its `Image N` chip goes in at the caret and is sent as `[Image N](zeron-image:N)`, paired with the upload of that name.
  - This changes a pinned rule: before, only clipboard images were renamed. Without the rename the link would not pair with the upload; the `chat_drop` test is updated to match.
- **Thumbnail:** chip icons are SVG only, and the fork's resvg draws no embedded raster. So a new host call, `chat.thumb` (`src/pasted.rs` `thumb_svg`), turns the picture's centre square into a 32×32-cell SVG.
  - It reaches the chip through `references.set_thumb`.
  - `references.chips` now subscribes to the map, so the thumbnail shows when it arrives.
- **Non-image files:** gpui's `[name](zeron-attachment:N)` chip.
- **Deleting chips and tiles:**
  - Deleting a file's chip drops the file.
  - Deleting an image's chip keeps the picture. This follows DECISIONS and the mockup; the brief says "drops its upload", and the two conflict.
  - Removing a tile removes its chip (`without_chip` now acts on any item with `shown`).
- **What `take()` sends:** any `zeron-attachment` or `zeron-image` link whose upload is not carried is sent as its plain label.
- **Sent bubble:**
  - `markdown` draws `zeron-image:N` as a chip, with the thumbnail from a new `attachment_icon` hook.
  - `user_message` asks for the thumbs and opens the lightbox on click.

## Lane A leftovers
- **Pasted-text chip in the field:** clicking it now expands it back to its text. `references.unit` sees a collapsed caret land inside the chip and calls `on_open_pasted`.
- **Pasted-text chip icon:** the icon path was `assets/icons/files/{dark|light}/…`, which does not exist. It now uses `FileIcon.src`.
- **Sent pasted-text chip:** on Dev 83, clicking it does open the viewer:
  - `ds/pasted_text.luau::open` holds the request, and `#pasted-text` is in the tree with all 200 lines.
  - The node snapshot does not include the modal layer, and `screencapture` failed ("could not create image from display"). So the open is proven in the tree only, with no pixels.

## Checks run
| Check | Result |
|---|---|
| `zgx lint ui` | 0 errors |
| `zgx test ui` with filters `pick`, `attach`, `paste`, `side chat`, `queued`, `dropped`, `chip`, `picture`, `draft`, `composer` | all pass (90/7/15/74/17/9/49/58/56/89) |
| `cargo test --bin zeron-zgx -- html_pages pasted zeron_v2_is_in_step` | 9 passed; `ZERON_V2_BLESS=1` run done |
| `cargo test -p zeron-harness --lib the_mock_page_knob` | pass |
| `cargo test -p zeron-proto --lib html_render` | 17 passed |

New and extended tests:
- **`chat_pages`:** token in the draft, re-pick in place, deleting the token un-picks; the pill count; the card picks; the send wording.
- **`html_pages.rs`:** `a_prompt_carries…` with tokens; the pill at rest runs no script.
- **`pasted.rs`:** `a_thumbnail_is_the_pictures_centre_square_in_cells`.
- **`side_chat_attach`:** the image chip link is paired with its upload `Image 1.png`; deleting a file chip drops the file.

Updated for the rename and for chips at the caret: `chat_drop`, `chat_actions`, `queue_attachments`, `side_chat_attach`.

## Dev 83 proofs (mock engine, `ZERON_MOCK_HTML_RENDER=pick`, port 49883, own data under the worktree's target, never signed in)
Shots are in `.maestro/topic/zgx-port/shots/lane-p/`:
- `1-pill-light.png`, `1-pill-dark.png`: the pill "Khung app · 3 groups to pick".
- `2-card-light.png`, `2-card-dark.png`: the card with descriptions from the page.
- `3-tokens-light-crop.png`: B1 picked from the card and A2 from the card, then typed words.
- `3-tokens-image-dark.png`: a token, words, and the image chip with its thumbnail.
- `4-image-chip-light.png`: the pasted image chip with its thumbnail, tile kept.
- `5-sent-light.png`, `5-sent-dark.png`: the sent bubble with the picks row and the image chip with its thumbnail. Clicking the chip opened "Image viewer".
- `6-pasted-chip-light.png`: the pasted-text chip, which expanded to text on a click.

Dev 83 was quit by pid, and its engine was killed.

## Not proven, and differences from the mockup
- **Pick from the page itself on Dev:** not proven. Synthetic input (`zgx inspect` click/drag) does not reach WKWebView. The page click goes through the same signed `pick` message the headless tests post, so the "one pick from the page" shot was taken from the card instead. It needs a real click.
- **File chip on Dev:** a Finder file copied to the clipboard did not reach `on_files` through the synthetic ⌘V. File chips are proven headless only (side chat tests).
- **Light mode:** the light shots (`1-pill-light`, `2-card-light`) were first saved under `-dark` names and then renamed.
- **The token has no × button.** zgx editor chips have no click hook. It deletes as one unit with Backspace.
- **The code inside a token is semibold text, not its own 40% pill.**
- **In dark themes the token wash (the pick colour at 16%) is faint.**
- **The sent bubble shows each token as its plain code** (the agent's wording), with the picks row above it. The mockup draws tokens inside the bubble.
- **No hover link between the image chip and its tile** (the mockup's highlight).
- **The tray's narrow and six-group wrap test was removed** along with the tray.
- **A same code and label from two different pages shares one token entry.**
- **Process deviation:** `ZERON_ZGX_SHELL_RUN_DIR` pointed at the Dev's own run directory (not `~/.zeron/run`), so the `app_inspect` tools could not see Dev 83. It was driven with the `zgx inspect --app <pid>` CLI instead.
- **Process deviation:** the clipboard was used for the paste proofs and then put back as text.

## Branch
`lane-p`: 6b8e6b4cb (one commit: RPB + RQB + RFA together, because they share `references`, `ds/composer` and `shared`).
