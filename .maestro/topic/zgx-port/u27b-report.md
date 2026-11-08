# U27b report: Review as a built-in plugin

Base: HEAD on `zgx-port-cloud-138` at start (tree clean). Cloud, Linux. Nothing committed, nothing pushed. No zgx fork change. No `crates/**` or `.maestro/bundle/**` file changed. Mock only: no real model ran, no sign-in. The seven variables were unset for every test and launch. No rustfmt of `apps/zgx`.

The composer's review chip is gone (up138). Review now has three parts:
- a **Review** button in the chat header;
- a **findings block** in the transcript, at the point the review was asked;
- a **built-in plugin**, `plugins-builtin/review`, listed in Settings → Plugins. Its on/off gates both.

## Which route, and why

**Route: a built-in entry whose on/off gates core code.** `plugins-builtin/review/` is a real built-in package, registered with git, github and parallax-scenes through `SetBuiltinPlugins`:
- `zeron-plugin.json`: no permissions;
- a one-line `init.luau` that runs nothing;
- `icon.svg`.

The engine lists it as `builtin: true`, `author: zeron`, `status: on`. Built-ins can be turned off but not removed (engine `SET_PLUGIN_OFF`). Core reads its status from the `plugins` list the host already publishes: `screens/chat/review.luau` `M.on()`. It counts as on unless the engine lists `review` as `off`, so a store with no decision is on, as "all on" asks.

Why the plugin itself doesn't draw it (read `src/plugins/`, `plugins-builtin/{git,github}`, `zeron.luau`):
1. **The transcript block can't be reached.** A plugin places by selector (`zeron.place`). The transcript is a virtualized `ui.list` of the host's rows, with no slot between turns. A block at the point a review was asked needs a row in the chat's record, which only the host builds (`publish_messages`).
2. **The host actions aren't plugin actions.** `review.watch/scope/start/fix` are the app's own `ui.call`s, not in `grants::ACTIONS`. Granting them would make a public plugin API, with its own preview and consent path, for one built-in.
3. **The header button *could* be placed** (`#titlebar-actions`). Splitting the button into a plugin and the block into core would give two mechanisms for one feature.

**For U27c**, one key: the engine's plugin decision for id `review` (`status` in the `plugins` list), read by `Review.on()`. There is no separate store key. If gpui ever has a `ui-settings.json` key for this, U27c carries it; gpui has none (its chip is always there).

## What was built

### 1. The header button
**Files:** `screens/shell/title_bar.luau` (the button first in `#titlebar-actions`, built on the session route, loaded as a chat first shows) and `screens/chat/review.luau` `Button`.

**When it shows:** only while the built-in is on and the host says `reviewable`. That is true when there are counts in the scope (proto `Look` other than `Empty`) or a run of the chat's own: the chip's rule.

**How it runs:**
- On click it runs `review.start`. The run uses **Settings → Code review's reviewer**.
- While the run goes, it reads **Reviewing**, it's `disabled`, and a press does nothing (it's guarded as well).
- Its tooltip says what a press starts: proto `start_label`, "Review uncommitted". While it runs, it shows the host's tip.
- A secondary click opens the chip's old scope menu: scopes with counts, then Review uncommitted. There is no caret, so the header has one control.

**No other doors:** no composer chip, no palette entry. gpui has no palette entry for review; only Settings' search words.

**Fixed along the way, `src/chat/review.rs` `start`:** the host used to send `reviewer: Auto` explicitly. The engine's `p.reviewer.unwrap_or(settings.reviewer)` then ignored Settings → Code review. Now it sends the chat's own pick, or none (`start_choice`), so Settings' reviewer runs.

**Counts refresh:** they now load again as a shown chat's turn starts or ends: `review::sessions_changed` from chat.rs `WatchSessions`, gpui's `sync_review` stats key. Before, the counts were read once per chat switch, so after the agent's first edits the button only appeared after a switch. It is limited to chats open in a view.

### 2. The findings block in the transcript
**Where it goes:**
- The host inserts a `{ role = "system", line = "review", id = "review:<task>" }` row into the chat's `chat.messages`: `review::place`, called from `chat.rs publish_messages`.
- It goes after the last message made before the review was asked. That time is the reviewer child's delegation `started_at`, or when it was asked here.
- User rows now carry `created` (seconds) beside `at`, so they can be placed.
- The row appears once the run has ended (done, no issues, couldn't read, stopped, failed) and moves only when that changes (`PLACED`). While the run goes, the button says so.

**How it's drawn:**
- `ds/transcript.luau` draws the row by a new prop `review_block`.
- `screens/chat/row_props.luau` gives every transcript that prop: the chat page, a split's pane, a lane (v2's too) and a run's log. It lazy-requires `Review.Block`.

**What the block shows** (`screens/chat/review.luau` `Block`):
- **Head:** "Review", then "N findings · <reviewer>". The reviewer is the reviewer child's harness and model ("Mock · mock-1" on the Dev), else the choice's label. Other heads: No issues found, Couldn't read the findings, Stopped, Review failed: <why>.
- **Fix all open** in the head, while any finding is fixable.
- **One row per finding:**
  - a severity pill in gpui's `severity_colors`: Bug red on red, Risk muted red (never yellow), Nit quiet;
  - its title, and the reason when the finding was skipped or needed no change;
  - its `path:line` as a file link, which opens through the transcript's `open_link`, as U24's file links do (the panel, at the line);
  - its outcome: **✓ Fixed · abcdef1**, **Skipped**, **No change**, **Agent on it**, or a **Fix** button while it's Open and fixable. Once a finding has been handed (staged) it reads "Open" with no Fix.
- **Fix** stages one composer comment. **Fix all open** stages every fixable one, through `review.fix`: proto `take_fixable` (open, not handed, not outdated), then `HandReviewFindings`. Comments go on that chat's composer (`attach_comment { session = chat }`).

**Where the outcomes come from:**

| Outcome | From |
|---|---|
| Fixed (with commit), Skipped (with reason), No change | the engine: the reviewer child's `Delegation.findingOutcomes`, written by `ResolveReviewFindings` (the agent's `zeron mcp resolve_findings`), synced on `WatchChats` (`sync_child`) |
| Agent on it | the engine (`findingsHanded`, or `wake = always`) while the owner's turn runs |
| Open, fixable or not | here: proto `ReviewRun::state` / `fixable`; a Fix marks the finding handed here at once, and the engine records it (`HandReviewFindings`) |

**Lasting:** the block is rebuilt from the engine's review record, not stored in the transcript.
- **Interface reload or chat switch:** the host keeps `ChatReview` and re-inserts the row on every publish.
- **App restart:** `review.watch` adopts the reviewer child (proto `adopt`), the chats' watch sees it finished, and `TaskStatus` is read again. The outcomes come back from its delegation.
- **Limit:** one block per chat (the latest run, as gpui's chip keeps one). A new run replaces the old block when it ends.

### 3. The plugin's switch
- **Off:** the button goes (`ui.show` on `M.on()`). An already shown block stays readable with its Fix and Fix all open hidden; the file links still open.
- **On:** both come back at once.
- `review.watch` is only asked while the built-in is on. So **after an app restart with Review off, no block shows** until it's turned on.
- The engine's `review_changes` MCP tool is not gated: it's the agent's, not a door in the window.

### 4. Locales
`chat.review.*` in en and zh-Hans: button, running, title, counts, clean, unreadable, stopped, failed, fix, fix_named, fix_all, and the outcomes. The unused `dismiss` and `findings` were removed. `tools/i18n.py merge` was not needed (no `ds.*` key).

## Tests

**Luau, new `ui/tests/review_plugin.test.luau`** (5 tests) on new `ui/review_plugin_fixture.luau`: chat_fixture under the real title bar. Its review host stub is in `chat_fixture.luau`'s review section: `review_{idle,busy,done,none}`, `review_lands`, `review_plugin_{on,off}`.
1. `the chat's Review stands in its header only with something to review and the built-in on`: hidden with nothing reviewable; shown in `#titlebar-actions` with `review.watch`; off hides it and on brings it back; no `#composer-review`.
2. `Review runs the review, says Reviewing and takes no second press; its findings land in the transcript where it was asked`: checks one `review.start`, then the second press, then the 3 findings under the reply, each with severity, title, place and its outcome (Fixed · abcdef1, Fix, Skipped with reason).
3. `Fix stages that finding as one composer comment; Fix all open stages the open ones only`.
4. `a finding's place opens its file at its line` (`open_file:s2:crates/client/src/conn.rs@88`).
5. `the block stays through a reload and a chat switch; with the built-in off it stays readable, its actions gone`.

**Rust, `chat::review::tests`** (2 new, 1 extended):
- `the_findings_block_stands_in_the_transcript_where_the_review_was_asked`: placement, and `block_of` (none while starting, a failed start placed where it was asked);
- `the_review_runs_the_reviewer_settings_chose_unless_this_chat_picked_one`;
- `a_finished_review_reads…` extended: outcome keys, commit, fixable, block status, reviewable, and `take_fixable(None)` giving the open one only.

**New host actions:** none, so no old-host guard to test. On an older host, `reviewable` is never published, so the button never shows.

| Behaviour | Broken how | Seen failing | Restored |
|---|---|---|---|
| Built-in gate | `M.on()` always true | Luau test 1 :59, test 5 :139 | yes |
| Fix stages one | Fix sent no id | Luau test 3 :102 (`review.fix:s2` for `review.fix:s2:F2`) | yes |
| Block where asked | `place_at` pushes at the end | Rust `the_findings_block_stands…` (left `[…, "a2", "review:t1"]`) | yes |
| Settings' reviewer runs | `start_choice` sends `Some(Auto)` | Rust `the_review_runs_the_reviewer…` (left `Some(Auto)`) | yes |

## Mock Dev (Linux, Xvfb, software rendering: behaviour only)

**Setup:** `/tmp/cloud/u27b`, port 27901, engine with `ZERON_MOCK_SCRIPT=/tmp/cloud/u27b/mock-script.json`. That script makes a prompt containing `zeron-review` reply after 4 s with a three-finding fence; other prompts reply in a line.

**Safety first:** this engine finds a Claude Code install (`/opt/claude-code/bin/claude`, enabled). Auto would pick it for a mock chat's reviewer (`other_family`). So Settings → Code review was set to **Mock** first (`SetReviewSettings`); Claude Code can't be disabled while it's the only enabled harness. The chat's own harness was checked to be Mock 1 before sending. No real model ran: the reviewer was "Mock · mock-1".

Steps and results:
1. A mock chat was made in a worktree and replied. The button was absent: no changes yet.
2. With a file left in the chat's worktree, the next turn ended and the button appeared (counts refresh) beside Git's `+6 −0`. Shot: `shots/u27b-linux-header.png`.
3. Pressed: `#chat-review "Reviewing" disabled`, and a second press did nothing (`shots/u27b-linux-reviewing.png`).
4. About 5 s later, `#review-block` was under the last reply: "3 findings · Mock · mock-1", each finding with Fix (`shots/u27b-linux-block.png`).
5. `ResolveReviewFindings` (F1 fixed abcdef1234, F3 skipped with a note) showed live as ✓ Fixed · abcdef1 and Skipped with its reason (`shots/u27b-linux-block-outcomes.png`).
6. Fix on F2 gave the composer "1 comment"; F2's Fix and Fix all open went.
7. The file link opened `lib.rs` in the panel (`shots/u27b-linux-link.png`).
8. Reload interface: the block was the same.
9. `SetPluginOff review`: the button went, and the block stayed with no Fix buttons (`shots/u27b-linux-off.png`). Turned on again: back.
10. A new chat and back: the block was there (`shots/u27b-linux-after-switch.png`).
11. **App restart** (engine kept): the block was rebuilt from the engine, with F1 Fixed, F2 Open (handed, no Fix) and F3 Skipped (`shots/u27b-linux-after-restart.png`).
12. Idle `frames` over 10 s: **0**, with the button and the block showing, before and after the switch (Linux).

The Dev was quit (engine and app) after these steps. The run dir `/tmp/cloud/u27b` stays (scratch).

## Suite comparison

`cloud/full.sh u27b`, compared with `cloud/compare.sh` (`/tmp/cloud/u27b-compare.txt`), no Dev running.

**UI: 1423 passed, 9 failed.** No new reds: the 9 are exactly the baseline's.

**Host: 664 passed, 14 failed.** 13 are the baseline's. The one new red, `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, isn't U27b's:
- It names `screens/chat/composer.luau` and `screens/chat/lane_tab.luau`. The Lead was editing those, and their v2 copies, for U27a while the suite ran.
- `git status` now shows those files and other U27a files modified (`ds/composer*.luau`, `screens/chat/{dock,pills}.luau`, `lanes_fixture.luau`, two queue tests, and `tests/zz_u27a_fix_scratch.test.luau`).
- U27b changed no v2 copy.

**Rerun after the full run, on the current tree** (U27a's edits included): the 5 `review_plugin` Luau tests passed, and the 4 `chat::review` Rust tests were green in the full run. The last host change (counts refresh limited to shown chats) was type-checked before the host suite built, and the host suite built and ran with it.

## Rows

Checklist verdict cells updated:
- `### Review`: the findings row.
- `### Review chip` (now the plugin):
  - the chip, states, scope rows, Review now, findings card and Fix remaining rows: PARTIAL with Mac proofs;
  - Reviewer list: MISSING, by design, with the new Settings link;
  - Finding dismiss: MISSING, because the mockup's block has none.
- `### Code review`: three rows noted that the header's run now uses their pick.

Rows left:
- **Scope Commit and its filter, Reviewer model and thinking on the button:** not built. The header is one door, and Settings → Code review holds the reviewer.
- **Stop on hover:** not built (U25 left it). This host has no stop action for a review yet. `ReviewRun::stoppable` exists in proto; which engine RPC a stop would use was not checked.
- **Dismiss:** left out by the approved mockup. Say if Reina wants it back.
- **Scope menu:** built, but not driven by a test or on the Dev. The test API has no secondary click, and on the Dev it would be a real popup. It's U27b-M1 on the Mac.

## Defaults Reina should see at acceptance

1. **Review's button reads "Review"** with the checklist glyph, not "◎ Review", and shows no counts. The counts are in its secondary-click scope menu.
2. **Pressing Review after findings landed runs a new review.** Its block replaces the old one when it ends: one block per chat, the latest.
3. **While the reviewer works, only the button says so.** The block appears when it ends.
4. **No Dismiss on a finding.** A finding handed by Fix reads "Open" with no Fix until the agent settles it, which shows Agent on it while the agent works.
5. **With Review off after an app restart, the old block doesn't come back** until Review is on again.

## Mac proof list

- **U27b-M1 Header button.**
  1. Launch zgx Dev 60 (`zeron app launch --zgx --mock --n 60`). First set Settings → Code review to Mock.
  2. Open a mock chat in a git project and leave an uncommitted change. Send one prompt; the button shows after the turn.
  3. Shot `#titlebar-actions` in dark and light: `shots/u27b-m1-header-{dark,light}.png`. Compare with mockup section 2 ("◎ Review" beside the header icons) and with Git's `+N −M` toggle beside it.
  4. Sample the label (`$text.secondary`, `$text.primary` on hover) and the hover wash against the panel toggle's.
  5. Check the tooltip reads "Review uncommitted".
  6. Press: "Reviewing" and dimmed. Secondary click: the scope menu, a real popup, captured with popcap. Pick Latest turn and see the menu's check move.
- **U27b-M2 Findings block.** Same Dev:
  1. Run Review with a mock reviewer replying three findings (the fence in `/tmp/cloud/u27b/mock-script.json`, set as the engine's `ZERON_MOCK_SCRIPT`).
  2. Resolve F1 fixed and F3 skipped (`ResolveReviewFindings`, as in the Dev steps above).
  3. Shot the block in both themes: `shots/u27b-m2-block-{dark,light}.png`.
  4. Sample the Bug pill (gpui: danger at 0.14 wash) and the Risk pill (danger at 0.6, never yellow). Sample ✓ Fixed (`$success`) and Skipped (`$warning`) against gpui's `badge_look` from Dev 72's findings card (`ZERON_OPEN_DIALOG=review-findings`).
  5. Check the block's fill (`$surface.raised`) is not milky against the transcript.
  6. Check the window at three heights.
- **U27b-M3 Frames.** `zeron app frames` over 10 s idle with the button and the block shown: must be 0. Then a press through to the block landing, against the previous commit's idle on the same chat.
- **U27b-M4 Built-in switch.**
  1. Settings → Plugins: Review is listed as built-in (U27c draws the group).
  2. Turn it off: the button goes, and the block stays without Fix and Fix all open. On: both come back without a reload.
  3. Reload Zeron: the switch is kept.
- **U27b-M5 Fix to composer.** Fix on one finding gives one comment chip ("1 comment"). Open its list: the finding's `path:line` and "Risk: title". Send, and the agent's turn shows the finding Agent on it while it runs. Fix all open stages only the open ones.
- **U27b-M6 Reload, switch, restart.**
  1. Reload interface (⌘⇧R or the palette): the block stays in place.
  2. Switch to another chat and back: the same.
  3. Quit Dev 60 with the engine kept, then launch again: the block is rebuilt with its outcomes.
- **U27b-M7 v2.** Under the zeron-v2 template, a side chat lane with a review shows its block (RowProps). No v2 file changed.

## Files touched

**Host:**
- `apps/zgx/src/chat/review.rs`: start without an explicit reviewer, block placement and republish, counts refresh on turns, state fields (`reviewable`, `reviewer`, `block`, `fix_open`, per finding `outcome`, `fixable`, `commit`), tests.
- `apps/zgx/src/chat.rs`, three lines:
  - `review::place` in `publish_messages`;
  - `created` on user rows;
  - `review::sessions_changed()` in `WatchSessions`.

**UI:**
- `apps/zgx/ui/screens/chat/review.luau`: rewritten as `Button`, `Block`, `on`, `fix`; `Chip`, `Findings`, `M.open` and Dismiss removed.
- `apps/zgx/ui/screens/shell/title_bar.luau`: the button in `#titlebar-actions`.
- `apps/zgx/ui/ds/transcript.luau`: the `review_block` prop and the `line == "review"` row.
- `apps/zgx/ui/screens/chat/row_props.luau`: `review_block`.
- `apps/zgx/ui/locales/en.json`, `zh-Hans.json`: `chat.review.*`.

**Plugin:** `apps/zgx/plugins-builtin/review/` (new: `zeron-plugin.json`, `init.luau`, `icon.svg`).

**Fixtures and tests:**
- `apps/zgx/ui/chat_fixture.luau`: only its review section (the stub and commands, about lines 1676–1767). No composer or queue part was touched.
- `apps/zgx/ui/review_plugin_fixture.luau` (new).
- `apps/zgx/ui/tests/review_plugin.test.luau` (new).

**Checklist:** `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, the rows above.

**Shots:** `.maestro/topic/zgx-port/shots/u27b-linux-*.png`, layout only.

**Not touched:** none of the U27a files (`ui/ds/composer*.luau`, `screens/chat/composer.luau`, `lane_tab.luau`, queue tests). No v2 copy changed: the title bar, transcript, row props and review module have none, so no `ZERON_V2_BLESS` is owed for U27b.

## Not run, assumptions, leftovers

- **Not run:**
  - colours, pixels, hover and the real popup (Mac list);
  - a real reviewer (mock only);
  - the scope menu.
- **Upstream PRs:** none named by the brief.
- **Assumption:** a built-in with a no-op entry costs one tiny script load. The engine lists it like the others.
- **Incidental finding:** the engine on this machine offers Claude Code. A mock Dev chat with an Auto reviewer would start a real Claude Code reviewer. Set Settings → Code review to Mock before pressing Review on any cloud Dev.
- **Folders left:** `/tmp/cloud/u27b` (Dev run dir, script, trees).
