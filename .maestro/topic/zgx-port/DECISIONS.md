# Locked choices, zgx port

## 2026-11-06, shell chrome: A2 + B2 + C1

Reina's word: "A thì A2 b2 c1". Spec: `mock/shell-chrome.html`. Options not taken: `mock/shell-chrome-options.html`.

- A2: the page card rises to 4 pt from the window top with radius 12; art and tab bar are one block inside it; the selected tab stays the Dia folder tab. With the sidebar hidden, lights and toggle stand over the card's top left. A1 (exact upstream, pill tab) and A3 (art melting into the sidebar) not taken.
- B2: no line under the bar with Inset off. On chat the band's shade fades over 46 pt; on Settings the list runs to the window top in one tone. B1 (flat bar with a line) not taken. CHANGED 2026-11-06, Reina's word during U13 ("nó phải y chang lúc bật inset card chứ liền mạch"): on art the tab and the bar's shade are the same with Inset on or off, so the 46 pt fade and the boxed tab are gone. The bar's foot at y 42 now shows the same step as Inset on. The Settings part stands.
- C1: with Inset off and the sidebar hidden, art runs to the window's left edge under a transparent rail, with a 72 pt scrim from .72. C2 (rail in the page's tone, art fading over 48 pt) not taken.

Lead's additions while locking, for Reina to overrule at acceptance:
- Without art under it, the Off rail takes gpui's tone (32 dark, 232,232,234 light). Moved from U12. CORRECTED 2026-11-06: that measure (`u11-report.md`) was gpui with Inset on. With Inset off, the only state this rule applies to, gpui's rail is 13 dark and 243,243,245 light, one tone with its sidebar (`shots/u12-gpui-off-insetfalse-*`). The rail goes back to one tone with the sidebar beside it. Done in U12 by removing the fill and `zeron.rail.off`: rail reads 8,8,10 dark and 245,245,246 light. With the sidebar hidden and no art, that leaves a step at x 46 beside the page (14,14,16 and 253); gpui's reading in that state was not taken.
- The rail's fill fades over 180 ms instead of snapping. Gone with the fill in U12.
- The Settings list runs to the window top. The mock showed a horizontal step at y 42 in light.
- The card rises the same way on every page in Inset card, and in frame Dark and Glass, which the mock does not draw.

Decided while building, for Reina to overrule at acceptance (`shell-chrome-report.md`):
- Sidebar toggle and everything sharing `motion.sidebar` and `motion.column` move in 260 ms instead of 180 to 240, list in the report's "Motion token grant".
- In a split or under the expanded panel with Inset off and the sidebar hidden, the rail takes the sidebar's tone with a straight edge at x 46, because the picture cannot run under it there. In a split that is a near-black rail beside art, the look Reina complained of; U14 rechecks it.
- A plugin wallpaper stays right of the rail in C1's look.
- Sidebar rows reveal their right side while opening; the mockup's come out from behind the rail.
- In a split without art in light, a white strip stands over the paler 245 panes.
- The script per frame during a toggle is about 0.04 to 0.2 ms over the baseline, from the bar shade's effect. The brief's line asking for none is not met.
- Reduced motion turned on in a running window reaches the card and rail fill only; the page row, title bar and sidebar decide at build.

## 2026-11-06, effort slider in U18

Reina's word after clicking `mock/effort-slider.html`: "okay rồi chốt đi". The page's recommended combination, on every picker sharing the component:

- Form from gpui: rail 28 full round, glass thumb 44 x 32 that keeps its size, a press lifting it on a softer shadow.
- Fill from zgx's `effort_slider.luau`: the ASCII field, 3 rows, colour per level (`$zeron.effort.*`, tint .14, ring .3), 12 fps drift, 220 ms crossfade between levels, thumb under the pointer while held and settling 140 ms `out(3)`, hover ghost.
- The field's ramp ends at the thumb's left edge, not its centre, so the densest glyphs show. The fill runs to centre + 14 as gpui.
- Fast: field denser (`to` +.12, `wander` +.1), drift x 2.5, breathing halo under the thumb in the level's colour. gpui's sheen and streaks dropped.
- Marks: zgx's 2 x 6 ticks at the stops between the ends.
- Stops when the picker closes, still under reduced motion. Measure CPU on Dev; check the level colours' contrast in light, where the mockup read pale.

## 2026-11-06, html_render in U23

Reina's word: "note và làm thêm cái html preview này trong tương lai luôn". Seen in the thread: the agent could not load a page by URL and read the 16 KB file back to send it inline.

- Add `path` to `html_render`, as `html_preview` has, so a written page needs no read-back.
- The `url` failure, `bad params: missing field html`, came from engine skew. Engine pid 1603 started Nov 5 15:12, the installed binary is dated 16:37, and current code has `html` optional (`crates/proto/src/html_render.rs:30`). The reply should name that skew.

## 2026-11-06, option picks land in the composer, in U23

Reina's word after clicking `mock/html-pick.html`: "Khay trên khá okay đó chốt". Built with `html_render` on zgx. The inline token (B) is not taken: it shows nothing of what is missing and zgx's input has no inline chips (`ds/composer_mentions.luau:11`).

- A card's options are buttons the agent marks `data-zeron-pick`, `data-zeron-group`, `data-zeron-label`. The tool's description tells the agent to use them when offering options.
- Clicking one places it in a tray above the composer's input, one fixed slot per group, so what is missing stays visible. The code flies from the option to its slot, 480 ms.
- Picking another option in a group swaps that slot in place. Clicking the chosen option again, or the slot's x, clears it.
- The input stays free for a note, and the tray is the composer's existing carried tray with a new kind. It costs 34 pt of composer height while choosing.
- A page can only attach. It never sends: sending stays with the composer's own button and Enter (the forged auto-send lesson from Browser annotate).
- After sending, the card keeps the record: chosen ticked, others quiet, count "Đã gửi", no more clicks. The message shows the chips and the note. CHANGED by the partial-send line below for groups left unanswered.
- The agent receives the note, then `Đã chọn trong "<card>":` and one `A = A2 (label)` line per group.

Reina's word after clicking `mock/html-pick-open.html`: "1 A, 2 A, 3 A, 4 B, 5A".

- Reload: picks not yet sent survive with the chat's draft, and the card ticks from the tray; sent picks are read back from the sent message. Whether drafts can hold this tray kind is unchecked, U23 finds out.
- No groups: each click adds a free chip, several allowed, a click on a chosen one removes it. The agent receives `- label` lines. Six groups wrap the tray to two rows, 68 pt.
- Flight: the page reports the button's position and the app draws the chip across both layers. Under reduced motion, or when the button is covered, the slot lights up instead. Do not depend on rAF or `transitionend` in the page: the Zeron preview engine fired neither; the inline host's reading was not taken.
- Narrow, as in a split: options stay in two columns and long names truncate, so the card stays low. The tray keeps codes only. The iPhone's composer is separate and out of U23.
- Light: the accent is the deeper #c0347a (tick 3.8, send 5.2 against the composer, text 12.9); dark keeps #ec83b7.

Reina asked whether one or two of three or four questions can be sent. Yes. Lead's default, for Reina to overrule at acceptance, not in the mockup:

- Send works with any pick or note; missing groups never block it.
- The agent also receives `Chưa chọn: C (Rail)`, so it knows the rest is unanswered rather than declined.
- Answered groups lock. Unanswered groups stay clickable, so the rest can go in a later message, and the count reads `2/3 đã gửi`.

Still open for U23: only the real WKWebView host, driven by hand.

## Agent fan across providers (2026-11-06)

Reina's word after clicking `mock/agent-fan.html`: "B + C + A". A chat running agents on different providers shows them as a fanned stack of brand marks in all of: the composer pill row (A), the chat's tab (B), the sidebar row and the Sidecar's Subagents heading (C).

Locked from the mockup:

- One tile per provider, by `agent_brand_icon`'s rule (model maker first, else harness). The count of agents is words on the pill and heading.
- Order: an agent asking first, with a warning dot on its tile, then newest. At most 3 tiles. A lone tile stands square.
- Spacing 0, 14, 28 at size 20, scaled with size (16 in sidebar and Sidecar). Split panes keep `FAN` 0, 6, 10: marks at that spacing are unreadable slivers. Same turns (-3, 3, 7), enter 220 ms `outBack(1.6)` scale 0.6 to 1, exit 120 ms `inQuad`, slide 150 ms `out(3)`.
- The tab holds the project's tile in front and at most 2 providers behind it, so a third provider is only on the pill and the sidebar. A split tab keeps its panes' tiles and shows no agents.
- A finished agent's tile leaves; the roster holds it under Previous agents. Nothing running: no pill, no fan.
- Roster popover: same rows from pill, tab or sidebar; Esc and outside click close.

Lead's defaults, for Reina to overrule at acceptance, not in the mockup:

- Clicks: a tab or sidebar row not selected selects it first; the fan opens the roster only on the selected one. The pill always opens it. The mockup opens it from the fan directly.
- The sidebar fan shows only on rows with an agent running or asking, drawn without per-row timers; measure at 1,000 sessions.
- The fan has one accessibility label such as "3 agents, 1 asking", and its focus goes with its row or tab. Reduced motion is a short fade.

U17 must check: whether a chat not open has its children's provider data; if a host change is needed, name its cost.


## 2026-11-08, upstream v0.2.138 composer, plugins, tok/s

- Composer: upstream's, option A (`mock` in chat, "Composer của họ"): the pill (+, mic, Send) and its footer (access chip with Plan mode's switch in its panel, device › project › branch with Work in, model chip, context ring). Our project picker is removed. U18's picker and slider open from their model chip. Reina: "A + bỏ cái này tách ra thành plugon".
- Review leaves the composer and becomes a built-in plugin: a Review button in the chat header, findings with Fixed / Skipped in the transcript.
- Built-in plugins, all on by default (Reina: "bật full"): Review, Usage, Home widgets, Keep awake, Appshots, Predictions, Browser annotate, Device, Voice. The session stats chip goes, folded into the context ring's card.
- tok/s: A + B. Live on the Working row while a turn runs (as gpui); the last turn's average, its output tokens and the cache countdown in the context ring's card.
- Deck versus U17 pill row: 1B (Reina: "1b", mock/q3-simple.html). Our U17 pill row stays above the composer (Agents with brand tiles, ? Waiting with the answer card, Shells); upstream's deck carries only Queue and Plan, so its Subagents, Processes and alert parts stay off. The Lead picked 1C.
- Activity versus Inbox (mock/q3b-gpui.html): gpui has two things, the sidebar's Inbox organize mode (T3: Working and Settled shelves, already in zgx's sidebar) and the Synara Inbox page on the rail (U26). Reina: "phần 2 giữ", "phần 1 giữ của ta". The sidebar keeps our Organize Inbox (Working, Settled, the settle tool); upstream's Activity view merges in but stays off and is not offered (no Sleep, Asleep, Archived shelf). The Inbox page stays. The Lead picked Activity and dropping the page.
- Transcript selection (Reina, mock/selection-merge.html, "lấy menu của họ lúc chọn + thêm mention của họ"): upstream's glass pill and its motion (ds/transcript.luau Action: under the selection's end, scroll dismisses, fades where it stood) with three words: Mention (theirs: the quote into the draft), Add to chat (ours: comment input at the line, numbered badge, composer annotation chip), Ask in side chat (ours). Their Attach goes. Logic stays in ds/annotation_layer.luau.
- After-merge mockup (mock/after-merge.html) approved as drawn (Reina: "ok duyệt 5 mục đó"): 1B deck pill shows only with queued messages or a plan, tabs Queue and Plan; Review button in the chat header, findings block in the transcript with per-finding Fix and Fix all open, Fixed/Skipped/Open; Settings > Plugins lists the nine built-ins, all on, off hides their buttons and pages; tok/s A on the Working row, B in the context ring card (last turn tok/s, output tokens, cache left), stats chip removed; model chip fits its text, when narrow the model name shortens and the effort stays; boundary.luau:155 warning fixed.

## Batch 2026-11-13 design picks (Reina)
- 13A: composer footer = one chip (context ring + % + cache countdown); account usage ring leaves the model chip, returns as a "5h 82%" chip only at >= 80%; one hover card with context, last turn, cache, plan windows. Mockup footer-rings-mockup.html. Build: lane A (brief-13A-14A.md).
- 14A: long draft collapses to its last 3 editable lines + a 28 px thumbnail strip "+N"; toggle only past 6 lines or one row of attachments; send/expand restores. Mockup draft-collapse-mockup.html. Build: lane A.
- 15A: chevron menu at the send button: "Move draft to new thread" (unsent, Undo) and "Send in new thread"; the draft moves, not copies; new thread keeps project/model/effort/access. Drag of option B not taken. Mockup draft-to-new-thread-mockup.html. Build: lane G (brief-15A.md).
- Amends 2026-11-06 agent fan (option B): a chat with a known brand leads with its borderless brand mark; same-family sub-agents fold into it, no tile in sidebar or tab; project tile only for a chat with no brand. Build: lane E.

- 2026-11-13 html_render picks: Reina picked RPB (a pick becomes an inline token in the draft text, code + label, x to remove; same-group pick replaces it; agent still receives the picks block). Follow-ups mocked in picks-surface-mockup.html: where picks surface (RQ A dock on composer / B pill + card) and attachment chips in text (RF A thumb chip / B name chip). gpui already inserts file chips via proto attachment_mentions; images only get the "Image N" name, no chip.
- 2026-11-13 picks surface: RQB (a pill above the composer "<page> · N groups to pick" opens a card listing every group and option with its description; a pick inserts the RPB token). Attachment chips: RFA (pasting or dropping an image inserts an "Image N" chip with a 16px thumbnail at the caret, the tile row stays; files get their name chip as gpui; deleting an image chip keeps the image, deleting the tile removes its chips; agent receives [Image N] paired with the upload "Image N.png").
- 2026-11-13 Beside this thread: Reina picked BTB (tabs Agent / Thread / Shell, each with its running count; in a tab: live first, then a folded "Previous (N)" newest first with failed count; Stop all at the foot). Lead defaults: a tab with a thread asking shows an amber dot and opens first; else the first tab with live work, else Agent; a kind with no rows at all hides its tab, one kind left shows no tabs; shells show their description with the command in the tooltip; finished threads (any age) go in Thread > Previous, not the live list.

## 2026-11-13 Upstream 0.3.x and gpui (Reina)
- Upstream v0.3.0 (8f75cc28f, "the zgx app's first stable release"), v0.3.1, v0.3.2 (703500ee1) are on origin/zeron/stable-zgx, not origin/main. release.yml builds apps/zgx by default; apps/zeron (gpui) stays as the way back (app: gpui / STABLE_APP=gpui), and crates/ui still takes commits.
- Picked: keep gpui as upstream does; ship zgx; delete gpui only when upstream deletes it. Supersedes "tag gpui-final and remove gpui".
- Picked: integrate v0.3.2 (767 zeron commits, 477 upstream zgx commits not in our fork) after lane P merges and the full suites run once on main.
