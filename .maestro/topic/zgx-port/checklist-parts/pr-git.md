## PR page, Git page, Changes pane, history

Note on transport. zgx's GitHub plugin asks through `gh` on this Mac (`zeron.run("gh", ...)`, `apps/zgx/plugins-builtin/github/gh.luau:154`), not the engine's change request RPC, for every list, detail, diff, and write. Only the per-session PR watch goes through the engine (`WatchCheckoutChangeRequest`, `apps/zgx/src/plugins/github.rs:8`). Consequence: a project or chat whose checkout is on another device has its repository resolved from this Mac's folder (`pulls.luau:523`), and no device can be picked. The plugin layer these depend on is on the engine now (`LIST_PLUGINS`, `SET_BUILTIN_PLUGINS`, crates/rpc/src/lib.rs:686, :831).

### PR board (page and list)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Board as sidebar page with its own route | crates/ui/src/pull_requests.rs:2338 | HAVE | from plugin: apps/zgx/plugins-builtin/github/init.luau:99 `zeron.page { id = "pulls"` real page in sidebar, builds Board | - | C |
| Page title "Pull requests" with open count beside it | crates/ui/src/pull_requests.rs:2437 | PARTIAL | from plugin: board.luau:340 `zeron.t("board.title")` has title; count only at foot as `board.count` (shown of total), not in head | plugin? | C |
| Refresh button with spinner while refreshing | crates/ui/src/pull_requests.rs:2447 | PARTIAL | from plugin: board.luau:341 `icon = "refresh"` asks again quietly; no spinner swap in the button | plugin? | C |
| Refresh tooltip with freshness "Loaded Xm ago · Refresh pull requests" | crates/ui/src/pull_requests.rs:2411 | MISSING | searched `Loaded`, `fetchedAt` use in board.luau: fetchedAt only drives re-ask at :252, label is plain `board.refresh` | plugin? | C |
| Keeps last results on failed refresh and toasts "Showing the last loaded results." | crates/ui/src/pull_requests.rs:2367 | PARTIAL | from plugin: board.luau:260 `if h.quiet and state:peek() == "ready" then return` keeps rows, says nothing; a non-quiet refresh goes to the failed state | plugin? | C |
| Stale first page re-asked behind what shows (5 min) and 15 s refresh guard | crates/ui/src/pull_requests.rs:2411 | HAVE | from plugin: board.luau:253 `old > FRESH_SECONDS`, pulls.luau:509 `os.time() - at < 15` | - | C |
| Repository menu trigger (label, tooltip, "Detecting repository…", "Choose repository") | crates/ui/src/pull_requests.rs:1186 | PARTIAL | from plugin: board.luau:357 `Dropdown { value = project_value` picks a project and shows found repo as text at :371; picks project, not repository | plugin? | C |
| Repository menu: Projects group with per-row "Finding repository…" | crates/ui/src/pull_requests.rs:1345 | PARTIAL | from plugin: board.luau:318 `project_options` lists projects by name with search; no per-row finding state | plugin? | C |
| Repository menu: "Recent repositories" group | crates/ui/src/pull_requests.rs:1442 | MISSING | searched `recent`, `Recent` in plugins-builtin/github: nothing | plugin? | C |
| Repository menu: type owner/repository, Open button, validation toast | crates/ui/src/pull_requests.rs:597 | MISSING | searched `owner/`, `valid_repository` in board.luau and pulls.luau: only project folders; host validator apps/zgx/src/plugins/github.rs:198 is unused by the board | plugin? | C |
| Device switcher chip and "Desktop devices" menu (This device, Offline) | crates/ui/src/pull_requests.rs:1950 | MISSING | searched `device`, `Desktop` in board.luau and pulls.luau: nothing; gh runs on this Mac (pulls.luau:280 `Its folder on this Mac`). Changes the verdict: gh direct cannot reach another device | core? | C |
| Filter tray Authored, Reviewing, All with fade | crates/ui/src/pull_requests.rs:2498 | HAVE | from plugin: board.luau:392 `Tabs {` over FILTER_KEYS, pulls.luau:469 `author:@me` and :471 `review-requested:@me` | - | C |
| Search field with magnifier, placeholder, clear button | crates/ui/src/pull_requests.rs:579 | HAVE | from plugin: board.luau:412 `SearchField { value = query`; apps/zgx/ui/ds/search_field.luau:70 `clearable = true` | - | C |
| "N of M pull requests" line while searching | crates/ui/src/pull_requests.rs:2712 | PARTIAL | from plugin: board.luau:526 `board.count` shows loaded of total regardless of search, not matched of loaded | plugin? | C |
| Sort menu: Recently updated, Least recently updated, Newest, Oldest, Largest, Smallest | crates/ui/src/pull_requests.rs:1564 | MISSING | searched `sort`, `Sort` in plugin: only fixed `sort:updated-desc` at pulls.luau:467 | plugin? | C |
| Needs you toggle pill | crates/ui/src/pull_requests.rs:2630 | MISSING | searched `needs`, `Needs` in plugins-builtin/github: nothing | plugin? | C |
| Starred toggle pill | crates/ui/src/pull_requests.rs:2637 | MISSING | searched `star`, `Star`: only `start`; no stars setting in plugin | plugin? | C |
| Star button on each row (Star or Unstar, tooltip, saved setting) | crates/ui/src/pull_requests.rs:131 | MISSING | same search as above; `pull_request_stars` absent from apps/zgx | plugin? | C |
| Groups: Needs attention, Awaiting review, Approved, Drafts | crates/ui/src/pull_requests.rs:3035 | MISSING | board.luau:454 flat `for _, item in items:peek()`; searched `group`, `attention`, `Awaiting` in plugin: nothing | plugin? | C |
| Group header: chevron rotates, label, count, collapse, aria expanded | crates/ui/src/pull_requests.rs:3070 | MISSING | no groups (row above) | plugin? | C |
| Row glyph by draft state, colored by tone | crates/ui/src/pull_requests.rs:3378 | PARTIAL | from plugin: board.luau:173 `Badge.PullRequest { state = (if item.isDraft` glyph in badge at row end; no tone from CI or blockers | plugin? | C |
| Row title with full title tooltip | crates/ui/src/pull_requests.rs:3373 | PARTIAL | from plugin: board.luau:155 `FadeText { item.title` shows and fades; no tooltip with full title | plugin? | C |
| Row author avatar and name, "Unknown author" | crates/ui/src/pull_requests.rs:3399 | HAVE | from plugin: board.luau:170 `people.face(who(login, ...), 16)`, name at :171; no-author wording differs (blank) | - | C |
| Row list badge (number, state) | crates/ui/src/pull_requests.rs:3418 | HAVE | from plugin: board.luau:173 `Badge.PullRequest` with number | - | C |
| Row CI text with short head SHA | crates/ui/src/pull_requests.rs:3460 | PARTIAL | from plugin: board.luau:91 CI word in status line; no short SHA | plugin? | C |
| Row CI tooltip: state, full commit, what is missing, "Next: action" | crates/ui/src/pull_requests.rs:3438 | MISSING | searched `Next`, `missing`, `assess` in board.luau: nothing; assessment lives in `zeron_proto::change_request_assessment` | plugin? | C |
| Row status text (Draft, Changes requested, Merge conflicts, Approved) | crates/ui/src/pull_requests.rs:3473 | HAVE | from plugin: board.luau:77 `local function status(item: Item)` same words | - | C |
| Row diff stats +N -N with exact tooltip | crates/ui/src/pull_requests.rs:3487 | PARTIAL | from plugin: board.luau:156 `Badge.DiffStat`; no "N additions, N deletions" tooltip | plugin? | C |
| Row date (compact relative, "Opened" variant) with exact date tooltip | crates/ui/src/pull_requests.rs:3193 | MISSING | searched `updatedAt`, `createdAt`, `ago` in board.luau: `age` used only for re-ask; no date on a row | plugin? | C |
| Row layouts by width: Narrow, Compact, Wide | crates/ui/src/pull_requests.rs:3102 | PARTIAL | from plugin: board.luau:71 `NARROW = 640` tightens gutters only; rows have one layout | plugin? | C |
| Wide window split: list beside detail, slide tween, divider | crates/ui/src/pull_requests.rs:2880 | PARTIAL | from plugin: board.luau:427 `props.panel.open_tab` opens in the page's panel (resizable right pane) with tab; no slide tween or own list row form | plugin? | C |
| Compact list row in split (title, author and number, accent bar when selected) | crates/ui/src/pull_requests.rs:3247 | PARTIAL | from plugin: board.luau:188 `selected = props.chosen` selection wash on the same row; no accent bar, no compact form | plugin? | C |
| Up and Down arrows step PR in split list; Esc parks focus | crates/ui/src/pull_requests.rs:2898 | MISSING | searched `on_key`, `arrow` in board.luau: nothing (ListRow click only) | plugin? | C |
| Virtualized board list keeping place across rebuilds | crates/ui/src/pull_requests.rs:2779 | MISSING | board.luau:473 plain `ui.column` of rows, no `ui.list` | plugin? | C |
| Board skeleton during first load | crates/ui/src/pull_request_skeleton.rs:31 | HAVE | from plugin: board.luau:491 `skeleton.Row { lead = 24` four rows in a card | - | C |
| Load more with remaining count, "Loading more…", "Try again" | crates/ui/src/pull_requests.rs:1901 | PARTIAL | from plugin: board.luau:537 `zeron.t("board.load_more")` single label; no remaining count, no busy or retry word, a failed page replaces the list | plugin? | C |
| Empty: "Choose a repository" with Choose repository action | crates/ui/src/pull_requests.rs:2125 | PARTIAL | from plugin: board.luau:495 `norepo` and :482 `idle` empty states, no action button | plugin? | C |
| Empty: "Ready when you are" with Load pull requests action | crates/ui/src/pull_requests.rs:2129 | MISSING | board.luau loads as soon as a project is chosen; no such state. Likely no port needed | plugin? | C |
| Empty per filter (Authored, Reviewing, All) with "Show all pull requests" action | crates/ui/src/pull_requests.rs:2134 | PARTIAL | from plugin: board.luau:463 `empty_words(chosen.filter)` same copy; no Show all action | plugin? | C |
| No results (search or view) with Show all action | crates/ui/src/pull_requests.rs:2746 | PARTIAL | from plugin: board.luau:463 `board.empty.nomatch_title`; no action | plugin? | C |
| Errors by kind: gh missing, sign in, rate limit, load failure, device offline, update Zeron on device, Try again | crates/proto/src/pull_request/board.rs:279 | PARTIAL | from plugin: board.luau:502 `banner.Callout` with raw reason and Try again; gh.luau:66 `plain(why)` rewords some; no device kinds | plugin? | C |
| "Could not detect repository" toasts and detection timeout | crates/ui/src/pull_requests.rs:803 | PARTIAL | from plugin: board.luau:291 falls to `norepo` empty state, no timeout word | plugin? | C |
| Board state kept: project and filter between runs | crates/ui/src/pull_requests.rs:233 | HAVE | from plugin: board.luau:202 `zeron.store("board", { project = nil` | - | C |
| Scrollbar rail and edge fade on list | crates/ui/src/pull_requests.rs:2763 | HAVE | from plugin: board.luau:568 `ui.scroll { fade = { 16, 16 }, fade_overflow = true` | - | C |
| Bottom page dock: Pull requests or Git segmented control with count | crates/ui/src/pull_requests/git.rs:4708 | MISSING | searched `PageTab`, `Pull requests or Git`: board page has no Git tab; Git lives in a chat's panel | plugin? | C |

Not present in gpui, listed so nobody looks: kanban columns and card drag. `rg 'drag'` on pull_requests.rs hits only the scrollbar rail (:2278, :2324); the board is grouped rows.

### PR detail: frame, header, navigation

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Detail opens as full page or split, per setting | crates/ui/src/shell.rs:17463 | PARTIAL | from plugin: viewer in a panel tab, init.luau:94 `zeron.tab("github-pr"`; no full-page route | plugin? | C |
| Setting "Open pull requests in" (Native, Browser tab, External) actually routes the click | crates/ui/src/shell.rs:5977 | PARTIAL | apps/zgx/ui/screens/settings/prefs.luau:40 `M.pull_requests = ui.persist("settings_pull_requests", "native")` drawn in Settings; `rg` finds no reader outside settings: plugin always opens a tab | plugin?/core? | C |
| PR link clicked in chat opens native detail or Browser tab | crates/ui/src/shell.rs:5964 | MISSING | searched `/pull/`, `pull_link`, `github.com` in ui/screens, ds/links.luau, ds/markdown.luau: no route; links go out by the normal link path | core? | C |
| Titlebar: title line "Pull request N: title" | crates/ui/src/pull_request_detail.rs:681 | PARTIAL | from plugin: tab title only, init.luau:52 `now.title`, number when no title; no titlebar string in zgx | plugin? | C |
| Titlebar action: Refresh pull request | crates/ui/src/pull_request_detail.rs:739 | HAVE | from plugin: viewer.luau:1970 `icon = "refresh"`, on_click refresh | - | C |
| Titlebar action: Copy link with "Link copied" check | crates/ui/src/pull_request_detail.rs:750 | MISSING | viewer.luau:836 `Links.can_copy = false`; searched `Copy link`, `pr-copy-url`: none on the header | plugin? | C |
| Titlebar action: Open in default browser | crates/ui/src/pull_request_detail.rs:773 | HAVE | from plugin: viewer.luau:1978 `icon = "arrow-up-right"`, `zeron.open_url(d.url or url)` | - | C |
| Titlebar action: Close pull request (dismiss view) | crates/ui/src/pull_request_detail.rs:782 | HAVE | apps/zgx/ui/screens/panel/init.luau:28 `click or × closes it`, Cmd+W at :30; the PR is a panel tab | - | C |
| Header title wraps, 20pt | crates/ui/src/pull_request_detail.rs:1692 | HAVE | from plugin: viewer.luau:2013 `git.header({ ... title = d.title` | - | C |
| Header meta: avatar, author, "Deleted account" | crates/ui/src/pull_request_detail.rs:1722 | PARTIAL | from plugin: viewer.luau:2017 `author = who(d.author)`; missing author reads "someone", not "Deleted account" | plugin? | C |
| Header meta: repository item | crates/ui/src/pull_request_detail.rs:1734 | MISSING | ds/git.luau:103 header has state, number, title, author, opened, branch, base, stats; searched `repository` in viewer page(): not passed | plugin? | C |
| Header meta: number item | crates/ui/src/pull_request_detail.rs:1739 | HAVE | from plugin: viewer.luau:2015 `number = d.number` | - | C |
| Header meta: "Loaded Xm ago" | crates/ui/src/pull_request_detail.rs:1750 | MISSING | searched `Loaded`, `fetched` in viewer.luau: none; viewer shows `opened` age instead (:2018) | plugin? | C |
| Section pill dock: Summary, Code, Activity with slide | crates/ui/src/pull_request_detail.rs:1052 | PARTIAL | from plugin: viewer.luau:2034 `git.tabs` same three with counts, as top tabs under the header; not a floating dock | plugin? | C |
| Pill: number and Back to pull requests | crates/ui/src/pull_request_detail.rs:1358 | MISSING | panel tab, no back affordance; searched `Back to`, `pill` in github plugin: none. Not needed in tab model | plugin? | C |
| Show or Hide pull request tabs chevron on the pill | crates/ui/src/pull_request_detail.rs:1405 | MISSING | searched `Hide pull`, `Show pull` in plugin: none | plugin? | C |
| Digit keys 1-3 select tab | crates/ui/src/shell/pr_chat.rs:151 | MISSING | searched `on_key` in github plugin: only viewer.luau:376 (a details fold) | plugin? | C |
| Esc closes the PR when focus is parked | crates/ui/src/shell/pr_chat.rs:216 | MISSING | no key handler (above) | plugin? | C |
| Cmd or Ctrl+C copies selected description text | crates/ui/src/pull_request_detail.rs:2552 | UNSURE | ds/markdown.luau:29 says text is selectable through whatever holds it; need a drag-select in a running PR tab to settle | plugin? | C |
| Load failure with Try again | crates/ui/src/pull_request_detail.rs:1885 | HAVE | from plugin: viewer.luau:2111 `title = T.s("viewer.failed_title")`, :2116 try again | - | C |
| Summary skeleton while loading (fields, Current assessment, Checks, Hand off, Verification, Checkout) | crates/ui/src/pull_request_skeleton.rs:151 | PARTIAL | from plugin: viewer.luau:2101 `progress.ProgressRing` and "loading" words, no skeleton | plugin? | C |
| Cached detail shows at once, refresh behind, 5 min | crates/ui/src/pull_request_detail.rs:847 | HAVE | from plugin: pulls.luau:288 `gh.cached(key, ...)` with FRESH_SECONDS | - | C |
| Device-aware load ("Connect to your device to load this pull request") | crates/ui/src/pull_request_detail.rs:847 | MISSING | from plugin: gh on this Mac only, pulls.luau:270 `gh.graphql(DETAIL`; no device. Changes the verdict: engine RPC `GetChangeRequest` would resolve per device (apps/zgx/src/plugins/github.rs:113) | core? | C |

### PR detail: Summary

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Field row Status chip (Open, Draft, Merged, Closed tones) | crates/ui/src/pull_request_detail.rs:1924 | HAVE | from plugin: viewer.luau:2014 `state = state_of(d)` in header badge | - | C |
| Field row Review chip, "No review decision" | crates/ui/src/pull_request_detail.rs:1934 | HAVE | from plugin: viewer.luau:2010 `Badge.Review { state = review_of(d)` | - | C |
| Field row Branch | crates/ui/src/pull_request_detail.rs:1944 | HAVE | from plugin: viewer.luau:2019 `branch = d.headRefName`, :2020 base | - | C |
| Field row Changes (+N -N) | crates/ui/src/pull_request_detail.rs:1950 | HAVE | from plugin: viewer.luau:2021 `added = d.additions or 0` | - | C |
| Labels row: colored chips, "None" | crates/ui/src/pull_request_actions.rs:577 | MISSING | searched `labels`, `Labels` in github plugin: no label data or draw (viewer `label` hits are control labels) | plugin? | C |
| Change labels picker: search, checkmarks, "no labels", "more than listed", triage-access tooltip, toasts | crates/ui/src/pull_request_actions.rs:598 | MISSING | same search; no `addLabels` mutation in pulls.luau | plugin? | C |
| Reviewers row (people, teams, requested) | crates/ui/src/pull_request_actions.rs:579 | MISSING | searched `reviewRequests`, `Reviewer`, `requested`: viewer.luau:1429 lists past verdicts only, no requested list | plugin? | C |
| Request a review picker: search people with access, withdraw, write-access tooltip, toasts | crates/ui/src/pull_request_actions.rs:605 | MISSING | same search; no `requestReviews` mutation in pulls.luau | plugin? | C |
| Checks card: toggle with count and rollup chip, expand | crates/ui/src/pull_request_detail.rs:1981 | HAVE | from plugin: viewer.luau:1731 `git.checks_block { list = list, open = checks_open` ; failing puts it first (:1750) | - | C |
| Check row: name, status chip, link opens details | crates/ui/src/pull_request_detail.rs:2064 | HAVE | from plugin: viewer.luau:200 `checks_of`, :213 `zeron.open_url(link)` | - | C |
| Checks empty copy | crates/ui/src/pull_request_detail.rs:2025 | HAVE | from plugin: viewer.luau:1735 `checks.none_body` or `unavailable_body` | - | C |
| Current assessment card: blockers, "No blockers reported", "Assessment incomplete" | crates/ui/src/pull_request_detail.rs:2113 | PARTIAL | from plugin: viewer.luau:1480 `standing(d)` says draft, conflicts, behind, why not yet, ready; inside merge section, not as assessment with missing-data list | plugin? | C |
| Assessment: "Next: action" line | crates/ui/src/pull_request_detail.rs:2137 | MISSING | searched `Next`, `Fix failing`, `Address requested`: none in plugin | plugin? | C |
| Assessment: commit chip "Commit abc1234" with tooltip | crates/ui/src/pull_request_detail.rs:2150 | MISSING | searched `headRefOid` in viewer draw: only used for asks | plugin? | C |
| Description rendered markdown, "No description provided." | crates/ui/src/pull_request_detail.rs:2194 | HAVE | from plugin: viewer.luau:1744 `prose(body, ...)` else `viewer.no_description` | - | C |
| Description media: images load through allowed hosts, placeholders, "Loading image…", "Image unavailable here" | crates/ui/src/pull_request_media.rs:337 | PARTIAL | from plugin: viewer.luau:252 `picture(src)`, html.luau parses HTML, ds lightbox; "network" grant; no unavailable-host wording read | plugin? | C |
| HTML in descriptions converted (img, details) | crates/ui/src/pull_request_media.rs:68 | HAVE | from plugin: viewer.luau:352 details fold, html.luau | - | C |
| Image lightbox, Escape closes, retry opens in browser | crates/ui/src/pull_request_interactions.rs:467 | PARTIAL | from plugin: viewer.luau:332 `Lightbox.open` and :2192 `Lightbox.Host()`; no "Couldn't load image, click to open in browser" fallback read | plugin? | C |
| Avatars from GitHub with fallback | crates/ui/src/pull_request_media.rs:523 | HAVE | from plugin: viewer.luau:137 `who(author)`, gradient via people | - | C |
| Hand off to an agent card: Review, Address feedback, Fix checks, Resolve conflicts | crates/ui/src/pull_request_handoff.rs:103 | MISSING | searched `Hand off`, `handoff` in github plugin: none. pull_request_handoff prompts live in zeron_proto | plugin? | C |
| Handoff: "Finding a checkout…", no-checkout error, Add project action | crates/ui/src/pull_request_handoff.rs:148 | MISSING | as above | plugin? | C |
| Handoff opens new session with prompt ready | crates/ui/src/pull_request_handoff.rs:59 | MISSING | as above | plugin? | C |
| Verification block (commands to run) | crates/ui/src/pull_request_handoff.rs:214 | MISSING | searched `Verification` in plugin: none | plugin? | C |
| Checkout block with Copy checkout command | crates/ui/src/pull_request_handoff.rs:253 | MISSING | searched `checkout` in viewer.luau: none. Plugin manifest has "clipboard" | plugin? | C |

### PR detail: merge, approve, comment

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Merge card: title, "Into base once you confirm." | crates/ui/src/pull_request_actions.rs:257 | HAVE | from plugin: viewer.luau:1635 `viewer.merge.title` section, :1561 ready words | - | C |
| Merge method chooser, allowed methods only | crates/ui/src/pull_request_actions.rs:216 | HAVE | from plugin: viewer.luau:1643 options, :1664 `RadioGroup { value = method` | - | C |
| Merge button with "Merging…", blocked on conflicts | crates/ui/src/pull_request_actions.rs:283 | HAVE | from plugin: viewer.luau:1683 `viewer.merge.merging`, :1511 conflicts row | - | C |
| Merge confirm dialog with Cancel and Escape | crates/ui/src/pull_request_actions.rs:299 | MISSING | searched `Dialog`, `confirm` in viewer merge_section: merge fires on click (:1694 `act("merge"`) | plugin? | C |
| Permission gating (`can_write`, methods from controls) | crates/ui/src/pull_request_actions.rs:198 | HAVE | from plugin: viewer.luau:1472 `may_write(d)` | - | C |
| Review trigger button "Review" or "Reviewing…" with menu | crates/ui/src/pull_request_actions.rs:983 | PARTIAL | from plugin: viewer.luau:535 and :546 Request changes and Approve as flat buttons beside Comment; no menu | plugin? | C |
| Review: Approve | crates/ui/src/pull_request_actions.rs:1052 | HAVE | from plugin: viewer.luau:1774 `gh.review(d.id or "", event, body)`, label at :546 | - | C |
| Review: Request changes needs text, tooltip "Write a summary in the box first" | crates/ui/src/pull_request_actions.rs:1055 | HAVE | from plugin: viewer.luau:532 `Asking for changes needs words`, :535 | - | C |
| Review: Comment as review | crates/ui/src/pull_request_actions.rs:1058 | MISSING | pulls.luau:439 accepts COMMENT, viewer only offers approve and changes plus plain comment | plugin? | C |
| Review menu note: own PR gets comment review only | crates/ui/src/pull_request_actions.rs:1099 | PARTIAL | from plugin: viewer.luau:1767 `not d.viewerDidAuthor` hides verdicts; no note | plugin? | C |
| Review length limit and empty-summary toast | crates/ui/src/pull_request_actions.rs:948 | PARTIAL | from plugin: empties disable; no 60,000 byte check in viewer (`rg 60` none) | plugin? | C |
| Action toasts: merged, approved, changes requested, couldn't | crates/ui/src/pull_request_actions.rs:176 | PARTIAL | from plugin: viewer.luau:978 `act` updates state, failure shown at :1573; no toast calls | plugin? | C |
| Comment composer floating at bottom of Activity | crates/ui/src/pull_request_interactions.rs:238 | PARTIAL | from plugin: viewer.luau:574 `TextArea` in CommentBox inline in Summary and Activity (not docked) | plugin? | C |
| Comment placeholder "Type @ to mention someone", mention popup, avatars, arrow keys, accept | crates/ui/src/pull_request_interactions.rs:307 | MISSING | searched `mention`, `Mention` in viewer.luau: none | plugin? | C |
| Comment draft kept per PR across reopen, in-flight survives closing view, failure returns draft | crates/ui/src/pull_request_interactions.rs:229 | PARTIAL | from plugin: viewer.luau:499 failure restores body; draft `ui.use_state("")` at :490 lost on close | plugin? | C |
| "Posting comment" line and Send tooltip | crates/ui/src/pull_request_interactions.rs:277 | PARTIAL | from plugin: viewer.luau:1000 optimistic `send(entry, ...)` holds entry; no words | plugin? | C |

### PR detail: Code tab

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Changed files tree with filter "Find a changed file…", "No matching files" | crates/ui/src/pull_request_code.rs:586 | PARTIAL | from plugin: viewer.luau:1312 and ds/git_changes.luau:794 filter, one level of folder headers that fold (:192); gpui indents a real tree by depth (pull_request_code.rs:641) | template? | C |
| Tree keyboard stepping | crates/ui/src/pull_request_code.rs:600 | MISSING | searched `on_key`, `e.key` in ds/git_changes.luau and viewer code(): no key handler | template? | C |
| Narrow: "Choose a changed file" popover | crates/ui/src/pull_request_code.rs:802 | HAVE | from plugin: viewer.luau:1307 narrow list opens the file in place (one list, different form) | - | C |
| Previous file, Next file, "File N of M" | crates/ui/src/pull_request_code.rs:815 | MISSING | searched `Previous`, `File .* of`, `next_file` in viewer and ds git_changes: none | plugin? | C |
| Expand all or Collapse all files | crates/ui/src/pull_request_code.rs:855 | MISSING | searched `Expand all`, `Collapse all`: only per-folder fold in ds/git_changes.luau:192 | plugin? | C |
| Unified or split toggle | crates/ui/src/pull_request_code.rs:867 | HAVE | ds/git_changes.luau:779 `ToggleButton { on = props.split or git.prefs.split` used by viewer via Changes.panel | - | C |
| Copy diff | crates/ui/src/pull_request_code.rs:878 | MISSING | searched `Copy diff`, `copy` in viewer code(): none | plugin? | C |
| Copy path per file | crates/ui/src/pull_request_code.rs:530 | MISSING | viewer.luau:1263 open-file link only; searched `Copy path` in plugin: none | plugin? | C |
| Sticky file header in the stream | crates/ui/src/pull_request_code.rs:540 | HAVE | ds/git_changes.luau:405 `local sticky = ui.computed` used by the list | - | C |
| Virtualized diff rows | crates/ui/src/pull_request_code.rs:895 | HAVE | ds/git_changes.luau:239 `ui.list` at line grain | - | C |
| Diff skeleton and tree skeleton | crates/ui/src/pull_request_skeleton.rs:293 | PARTIAL | from plugin: viewer.luau:1245 `progress.ProgressRing` in foot; no skeleton | plugin? | C |
| Retry diff, "Couldn't load the diff" | crates/ui/src/pull_request_detail.rs:2222 | HAVE | from plugin: viewer.luau:1249 `viewer.code.failed`, :1250 try again | - | C |
| Too-large diff handling | crates/ui/src/pull_request_code.rs:844 | HAVE | from plugin: viewer.luau:89 `MAX_LINES = 2000`, :1253 cut note | - | C |

### PR detail: Activity

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Message rows: avatar, actor, time, body | crates/ui/src/pull_request_detail.rs:2316 | HAVE | from plugin: viewer.luau:1802 `events_of(d)`, ds/git.luau:1321 `M.activity` | - | C |
| Empty: "No activity yet", "Comments and reviews will…" | crates/ui/src/pull_request_detail.rs:2284 | HAVE | from plugin: viewer.luau:1874 `viewer.activity.empty_title` | - | C |
| Banner "Inline review threads are unavailable" | crates/ui/src/pull_request_detail.rs:2252 | MISSING | searched `unavailable` around Activity in viewer: only checks wording | plugin? | C |
| Inline review thread chip: path:line, Resolved, Unresolved, Outdated, Reply | crates/ui/src/pull_request_detail.rs:2381 | PARTIAL | from plugin: viewer.luau:1810 outdated and :1813 reply in "where", :762 location; no Resolved or Unresolved word in Activity | plugin? | C |
| Open review comment on GitHub link | crates/ui/src/pull_request_detail.rs:2437 | HAVE | from plugin: viewer.luau:1824 `where_label`, ds/git.luau:1219 `where_chip` | - | C |
| Thread Reply action with Reply composer | crates/ui/src/pull_request_actions.rs:1116 | HAVE | from plugin: viewer.luau:1118 `gh.reply(url, t.id, text)` on Code tab threads; not on Activity rows | - | C |
| Thread Resolve or Unresolve | crates/ui/src/pull_request_actions.rs:1171 | HAVE | from plugin: viewer.luau:1139 `gh.resolve(url, t.id, now)`; Code tab | - | C |

### PR chat dock and pr_chat

All searched together: `ask ai`, `pr_chat`, `prchat`, `Open as thread`, `github-pr` chat in apps/zgx: no PR chat of any kind. zgx does have side chats on the wire (`2b543aa53`), so the engine path exists.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Ask AI orb in dock, tooltip "Ask AI  /", unread count, working mark, draft dot | crates/ui/src/pull_request_chat.rs:139 | MISSING | search above | plugin?/core? | C |
| Press / on a PR to open chat | crates/ui/src/shell/pr_chat.rs:125 | MISSING | search above | core? | C |
| Chat sheet over the page with cap height, expand and fold | crates/ui/src/shell/pr_chat.rs:1273 | MISSING | search above | core? | C |
| Header: sessions button "Chat sessions" | crates/ui/src/shell/pr_chat.rs:1323 | MISSING | search above | core? | C |
| Sessions menu: rows with title, detail, live state, "New chat" draft row "Not sent yet" | crates/ui/src/shell/pr_chat.rs:1490 | MISSING | search above | core? | C |
| Header status "Nd left" or "expired" | crates/ui/src/shell/pr_chat.rs:534 | MISSING | search above | core? | C |
| Header: New chat button | crates/ui/src/shell/pr_chat.rs:1357 | MISSING | search above | core? | C |
| Header: Open as thread (promote) | crates/ui/src/shell/pr_chat.rs:1363 | MISSING | search above | core? | C |
| Header: Fold chat | crates/ui/src/shell/pr_chat.rs:1374 | MISSING | search above | core? | C |
| Context chips on composer (PR context, removable) | crates/ui/src/shell/pr_chat.rs:880 | MISSING | search above | core? | C |
| Continue pills with suggested prompts (sparkle) | crates/ui/src/shell/pr_chat.rs:1620 | MISSING | search above | core? | C |
| "back to previous" divider and day labels (Today, Yesterday) | crates/ui/src/shell/pr_chat.rs:1457 | MISSING | search above | core? | C |
| Resumes newest session per PR, idle expiry, retarget on PR change, parks on leave | crates/ui/src/shell/pr_chat.rs:245 | MISSING | search above | core? | C |
| Chat mint on project with checkout and any permission | crates/ui/src/shell/pr_chat.rs:763 | MISSING | search above | core? | C |

### PR badges elsewhere and change_requests surfaces

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Sidebar row badge: glyph, number, state color, click opens (normal, compact and child rows) | crates/ui/src/shell.rs:13792, :13932, :14639 | HAVE | from plugin: init.luau:32 `at = ".session-title"`, badge.luau:45 `Badge.PullRequest { state` | - | C |
| Badge hover tooltip card "PR #N · State" and title | crates/ui/src/change_requests.rs:67 | PARTIAL | from plugin: badge.luau:9 "No tooltip, on purpose"; state and title in the session hover card (card_row.luau:50) | template? | C |
| Setting: show PR on sidebar rows | crates/ui/src/shell.rs:4250 | MISSING | searched `show_pull`, `sidebar.*pull` in ui and plugin: none (plugin can be turned off whole) | plugin? | C |
| Right pane details row with PR badge | crates/ui/src/files/sections.rs:1102 | HAVE | from plugin: init.luau:90 `slot:zeron.panel.details`, panel_row.luau:61, checks badge at :90 | - | C |
| Title bar tab with PR or work-tree badge | crates/ui/src/shell/tabs.rs:1859 | MISSING | searched `.session-tab`, `tab` places in github plugin: only sidebar, card, panel, git slot places | plugin? | C |
| Composer branch chip with PR badge or work tree | crates/ui/src/pickers.rs:6363 | MISSING | searched `composer`, `branch` places in github plugin: none; apps/zgx/ui/ds/composer_dock.luau has no PR | plugin? | C |
| Per-session PR watch by cwd, branch, device | crates/ui/src/change_requests.rs:364 | HAVE | apps/zgx/src/plugins/github.rs:17 `watch_params`, :8 `WatchCheckoutChangeRequest` | - | C |
| Watch on old device marked unsupported | crates/ui/src/change_requests.rs:268 | PARTIAL | apps/zgx/src/plugins/github.rs:49 `Retry` backs off and retries; no per-device unsupported state read | core? | C |
| Conversation branch rule (source branch first) | crates/ui/src/change_requests.rs:420 | HAVE | apps/zgx/src/plugins/github.rs:23 `session["source_branch"]` before `branch` | - | C |
| PR chip in History rows, click opens | crates/ui/src/history.rs:3777 | HAVE | from plugin: git_history.luau:8 `git.commit` slot; history.luau:603 `zeron.slot("commit"` | - | C |

### Git page: frame and toolbar

zgx has no Git page. Git is two chat panel tabs (Changes, History) plus a commit tab, from plugin. Each row below says what the panel tabs do instead. Git work runs in a plugin service on the checkout's device with that device's `git` (`git/service.luau`, `repo.luau:197 zeron.service(device):call`), so devices are reachable, unlike the GitHub plugin.

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Git tab in the PR route, chat-style column, page dock "PRs" and "Git" | crates/ui/src/pull_requests/git.rs:4600 | MISSING | searched `PageTab`, `pages` in git plugin: init.luau:30 only `zeron.tab(Repo.KINDS.changes`; a `zeron.page` could host it, but the model needs a session (view.luau:346 `tab.no_session_title`) | plugin? | C |
| Git works without a chat, per project | crates/ui/src/pull_requests/git.rs:4650 | MISSING | view.luau:346 empty state "No chat here. Git shows a chat's checkout." | plugin? | C |
| Project and repository menu on Git toolbar | crates/ui/src/pull_requests/git.rs:4838 | MISSING | follows the chat, no picker; searched `project` in git/view.luau: none | plugin? | C |
| Device switcher on Git toolbar | crates/ui/src/pull_requests/git.rs:4839 | MISSING | device is the chat's: repo.luau:197; no switch | plugin? | C |
| Empty "Pick a project" | crates/ui/src/pull_requests/git.rs:1644 | MISSING | no page, so no such state (see above) | plugin? | C |
| Checkout menu: Main checkout, Agent worktrees, "No agent worktrees in this project", detached label | crates/ui/src/pull_requests/git.rs:1778 | MISSING | searched `worktree`, `Worktree` in git plugin: comments only; chat decides checkout | plugin? | C |
| Pull chip | crates/ui/src/pull_requests/git.rs:1876 | HAVE | from plugin: changes.luau:130 `zeron.s("pull.button"`, view.luau:327 in ⋯ | - | C |
| Push chip with ahead count | crates/ui/src/pull_requests/git.rs:1885 | HAVE | from plugin: changes.luau:154 `zeron.s("push.button"`, Publish branch at :152 | - | C |
| Sync menu: "Pushing branch…", "Pulling up into branch…", Push confirm, Close | crates/ui/src/pull_requests/git.rs:1904 | PARTIAL | from plugin: changes.luau:698 `push.pushing` progress in dock; no confirm before push, no pull progress menu | plugin? | C |
| Compact toolbar under 760 pt | crates/ui/src/pull_requests/git.rs:1882 | HAVE | from plugin: git/view.luau:28 width split, changes.luau:56 `props.wide` | - | C |
| Agent busy banner, three policies (Safe actions only, Read-only, Allow everything) | crates/ui/src/pull_requests/git.rs:4254 | MISSING | searched `agent`, `busy` in git plugin: only model busy flag repo.luau:267 | plugin? | C |
| Reasons a checkout or cherry-pick waits ("An agent is running…", "Commit or stash…") | crates/ui/src/pull_requests/git.rs:1099 | PARTIAL | from plugin: en.json `code.dirty` after the fact for a branch switch; agent reason absent | plugin? | C |
| Commit orb in dock: count, draft dot, tooltip "Commit  c", c key opens | crates/ui/src/pull_requests/git.rs:4749 | MISSING | commit box is always there at Changes foot, changes.luau:782; searched `orb`, key `c`: only panel-home letter C opens Changes (init.luau:68) | plugin? | C |
| Esc dismisses overlay first | crates/ui/src/pull_requests/git.rs:4537 | MISSING | no key handling in git/view.luau; ds menus close themselves | plugin? | C |
| Toasts: Checked out, Created branch, Cherry-picked, Committed | crates/ui/src/pull_requests/git.rs:1313 | PARTIAL | from plugin: changes.luau:43 `said_notice` for failures only; success is silent | plugin? | C |

### Git page: commit composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Working tree header, "Reading the working tree…", "Could not read" | crates/ui/src/pull_requests/git.rs:2456 | HAVE | from plugin: view.luau:444 `tab.asking`, :460 try again | - | C |
| "Partial snapshot: only the first files are listed." | crates/ui/src/pull_requests/git.rs:2562 | HAVE | from plugin: changes.luau:510 `changes.partial` | - | C |
| Staged and Changes sections with counts and empties | crates/ui/src/pull_requests/git.rs:2572 | PARTIAL | from plugin: changes.luau:255 one list with a checkbox per file; no two sections | template? | C |
| Stage all, Unstage all | crates/ui/src/pull_requests/git.rs:2016 | HAVE | from plugin: changes.luau:284 `stage_all = Checkbox`, service.luau:788 stage, :800 unstage | - | C |
| File row: status, path, stage or unstage with tooltip | crates/ui/src/pull_requests/git.rs:2123 | HAVE | from plugin: changes.luau:255 `box(f)`, menu at :337 | - | C |
| File row: Discard with tooltip, inline confirm (Delete for untracked) | crates/ui/src/pull_requests/git.rs:2188 | PARTIAL | from plugin: changes.luau:360 trail, :822 dialog; one wording, no "Delete" for untracked | plugin? | C |
| Discard all | crates/ui/src/changes.rs:3879 | HAVE | from plugin: view.luau:330 `more.discard_all` then dialog :824 | - | C |
| File row click opens inline diff with Staged or Unstaged tag | crates/ui/src/pull_requests/git.rs:2645 | HAVE | from plugin: changes.luau:298 `lines_of`, opens in place when narrow, beside when wide | - | C |
| Commit message box, Cmd+Enter | crates/ui/src/pull_requests/git.rs:3293 | PARTIAL | from plugin: changes.luau:782 `TextArea`, placeholder `commit.placeholder`; Cmd+Enter not read in plugin | plugin? | C |
| Generate commit message: Write with AI, Rewrite, "Writing… Esc to stop" | crates/ui/src/pull_requests/git.rs:3015 | MISSING | searched `generate`, `AI`, `model` in changes.luau, `GenerateCommitMessage` in apps/zgx/src: none. RPC exists (crates/rpc/src/lib.rs:501) | core? | C |
| "Written by model · ..." note; error "Could not write a message"; "model picked above is for this commit only" | crates/ui/src/pull_requests/git.rs:3339 | MISSING | as above | core? | C |
| Instruction and default model button to Settings | crates/ui/src/pull_requests/git.rs:3089 | MISSING | searched `Instruction` in git plugin: none | core? | C |
| Commit kind menu: Commit, Amend, Commit all; More commit options | crates/ui/src/pull_requests/git.rs:3185 | PARTIAL | from plugin: changes.luau:761 `commit.amend`, :754 `commit.and_push` (extra); Commit all absent | plugin? | C |
| "Stage files first" disabled tooltip | crates/ui/src/pull_requests/git.rs:3071 | PARTIAL | from plugin: changes.luau:749 disabled state; failure copy en.json `code.nothing_staged`; no tooltip | plugin? | C |
| Button label "Commit N files", "Committing…" | crates/ui/src/pull_requests/git.rs:3005 | HAVE | from plugin: changes.luau:660 `commit.files` | - | C |
| Stash button | crates/ui/src/pull_requests/git.rs:2738 | MISSING | searched `stash`, `Stash` in git plugin: only `--autostash` on pull (service.luau:931) | plugin? | C |
| Stash menu: Stash all (N files), Stashed list, Pop, Delete, delete confirm, "No stashes" | crates/ui/src/pull_requests/git.rs:2789 | MISSING | as above | plugin? | C |
| Pop conflict note ("The stash is kept") | crates/ui/src/pull_requests/git.rs:330 | MISSING | as above | plugin? | C |
| Cherry-pick banner with Abort cherry-pick | crates/ui/src/pull_requests/git.rs:3378 | PARTIAL | from plugin: changes.luau:215 `state.cherry_pick` notice with commit-to-finish words; no Abort | plugin? | C |

### Git page: commit panel

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Commit panel beside graph, or full width when compact, "Back to history" | crates/ui/src/pull_requests/git.rs:3433 | HAVE | from plugin: history.luau:685 `CommitDetail`, :744 `history.back` when narrow | - | C |
| Panel resize handle with persisted width | crates/ui/src/pull_requests/git.rs:3515 | MISSING | searched `resize_handle`, `Splitter`, `cursor` in history.luau: `on_resize` only measures; panel tab itself resizes | plugin? | C |
| Close the commit button | crates/ui/src/pull_requests/git.rs:3478 | PARTIAL | from plugin: commit opens as its own tab too (repo.luau:614); wide list has no × in CommitDetail | plugin? | C |
| Virtualized commit file list | crates/ui/src/pull_requests/git.rs:192 | HAVE | from plugin: history.luau:907 `Changes` list, ds/git_changes.luau:239 | - | C |
| Sticky commit file header | crates/ui/src/pull_requests/git.rs:3580 | HAVE | ds/git_changes.luau:405 `sticky` | - | C |
| Header: subject, Author, Date, Parents | crates/ui/src/pull_requests/git.rs:3961 | HAVE | from plugin: history.luau:747 subject, :812 committer, :837 parents, :713 open parent | - | C |
| Copy SHA with Copied | crates/ui/src/pull_requests/git.rs:4003 | HAVE | from plugin: history.luau:644 `sha_chip`, :672 copied | - | C |
| Open diff or Fold diff | crates/ui/src/pull_requests/git.rs:4012 | MISSING | searched `Fold diff`, `Open diff`: files open one by one | plugin? | C |
| Cherry-pick with confirm | crates/ui/src/pull_requests/git.rs:3990 | MISSING | searched `cherry` in history.luau, service.luau: only state reading at service.luau:377 | plugin? | C |
| "Merge commits cannot be cherry-picked here." | crates/ui/src/pull_requests/git.rs:3725 | MISSING | as above | plugin? | C |
| Checkout commit or ref, detached HEAD confirm, "Checked out" state | crates/ui/src/pull_requests/git.rs:3714 | MISSING | searched `Check out`, `detached` in history.luau: en.json `code.detached` only as push failure; switch takes a branch (view.luau:90) | plugin? | C |
| Branch switcher: switch branch, new branch | crates/ui/src/pull_requests/git.rs:3714 (commit header Checkout), :134 (BranchForm) | HAVE | from plugin, different place: git/view.luau:38 `branch_switcher(m)` chip in the Changes head, search at :111, current tag at :68, New branch dialog at :131 and :144; gpui switches from a commit or ref, zgx from a list | - | C |
| Create branch form: name, Check it out checkbox, Create, Cancel | crates/ui/src/pull_requests/git.rs:3844 | PARTIAL | from plugin: history.luau:1446 Dialog, `history.branch_from` always switches; no checkbox | plugin? | C |
| Row states: "Reading the commit…", "No file changes", "Working…" | crates/ui/src/pull_requests/git.rs:3692 | HAVE | from plugin: history.luau:896 skeleton, :900 `no_files_title` | - | C |
| Diff row notes: Binary, too large, no text, Loading diff | crates/ui/src/pull_requests/git.rs:4486 | HAVE | from plugin: changes.luau:306 binary, :313 cut, :319 loading; history shares | - | C |
| Commit file rows a11y labels, focus | crates/ui/src/pull_requests/git.rs:4083 | PARTIAL | ds/list_row and ds/git_changes roles; row label read, focus order not checked | template? | C |
| Scroll stays smooth with long diffs (virtualized fix) | crates/ui/src/pull_requests/git.rs:200 | UNSURE | ds/git_changes.luau:1 says a thousand files cost the visible slice; only a running 1000-file commit settles the feel | template? | C |

### History and graph

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Graph with lanes, bends, colors | crates/ui/src/history.rs:3288 | HAVE | from plugin: history.luau:237 `draw_row`, graph.luau | - | C |
| Graph hover lights a path, row dims others | crates/ui/src/history.rs:169 | HAVE | from plugin: history.luau:62 comment on GraphFocus, :286 `hit`, :525 `on_path` | - | C |
| Graph geometry shrinks with width, compact rail | crates/ui/src/history.rs:83 | HAVE | from plugin: history.luau:67 `Geometry`, :60 COMPACT_ENTER | - | C |
| Graph geometry morph animation between modes | crates/ui/src/history.rs:92 | PARTIAL | from plugin: history.luau:354 `ui.tween` on opacity; no path morph | template? | C |
| View mode: Show all commits or Show branch tips | crates/ui/src/history.rs:1493 | PARTIAL | from plugin: history.luau:1321 `history.all_branches` toggles every branch vs this one; no tips view | plugin? | C |
| Row transition when view changes | crates/ui/src/history.rs:182 | MISSING | no row motion read in list(); history.luau:551 opacity only | template? | C |
| Count label in head | crates/ui/src/history.rs:1249 | HAVE | from plugin: history.luau:1301 `head_all`, :1303 `head`, :1296 `found` | - | C |
| Fetch all with spinner, "Fetching…" | crates/ui/src/history.rs:1482 | HAVE | from plugin: history.luau:1336 `history.fetch`, :1332 ring | - | C |
| Fetch failed line | crates/ui/src/history.rs:4463 | HAVE | from plugin: history.luau:1372 `history.fetch_failed` | - | C |
| Search: expanding control, tooltip, Close search, animated collapse | crates/ui/src/history.rs:1552 | PARTIAL | from plugin: history.luau:1354 always-open `SearchField`; no expand motion | template? | C |
| Search: sha prefix or fuzzy over sha and subject | crates/ui/src/history.rs:20 | PARTIAL | from plugin: service.luau:627 `--grep={query}` substring on message, sha matched among loaded rows (:622); not fuzzy | plugin? | C |
| Compare pill with ahead and behind tooltip | crates/ui/src/history.rs:1795 | HAVE | from plugin: history.luau:1247 `history.base_tip` | - | C |
| Column header row (Commit, Author, Date) | crates/ui/src/history.rs:2995 | MISSING | searched `column`, `Column` in history.luau: none; a row is subject, chips, time | plugin? | C |
| Column resize with ghost | crates/ui/src/history.rs:360 | MISSING | as above | plugin? | C |
| Column drag reorder with ghost | crates/ui/src/history.rs:363 | MISSING | as above | plugin? | C |
| Columns menu: Author, Date, Reset | crates/ui/src/history.rs:3198 | MISSING | as above | plugin? | C |
| Author display menu: Avatar or Name | crates/ui/src/history.rs:3162 | MISSING | searched `Avatar`, `display` in history.luau: fixed face; no setting | plugin? | C |
| Author cell: face, tooltip name and email | crates/ui/src/history.rs:3824 | HAVE | from plugin: history.luau:408 tooltip `{c.author} <{c.email}>`, GitHub face via slot git_history.luau:185 | - | C |
| Date cell | crates/ui/src/history.rs:3899 | HAVE | from plugin: history.luau:608 `when_short`, :615 tooltip whole | - | C |
| SHA cell with click to copy, Copied | crates/ui/src/history.rs:3916 | PARTIAL | from plugin: history.luau:617 sha text when wide, copy via row menu :1108; not click to copy on the row | plugin? | C |
| Ref chips: branch, remote, tag with tooltip | crates/ui/src/history.rs:3679 | HAVE | from plugin: history.luau:180 `chip(r, max_w)` by kind | - | C |
| Ref overflow: Expand or Collapse group, count | crates/ui/src/history.rs:3571 | PARTIAL | from plugin: history.luau:193 `more_badge` with list in tooltip; no expand in place | plugin? | C |
| Uncommitted changes row at top | crates/ui/src/history.rs:3965 | MISSING | searched `uncommitted`, `Uncommitted`, `working` in history.luau: none | plugin? | C |
| Commit row click opens commit | crates/ui/src/history.rs:4168 | HAVE | from plugin: history.luau:1097 `open_commit` | - | C |
| Column header right click opens the columns menu | crates/ui/src/history.rs:3042 | MISSING | no columns in zgx (rows above) | plugin? | C |
| Load more, Loading, Retry row | crates/ui/src/history.rs:4029 | PARTIAL | from plugin: history.luau:1176 `history.older` and loading; retry at :1403 is for the page, not the row | plugin? | C |
| Empties: "No repository selected", "Loading history…", "No matching commits", "No branch tips found", "No commits found" | crates/ui/src/history.rs:4377 | PARTIAL | from plugin: history.luau:1430 none found, :1438 empty, :896 skeleton; no branch tips one | plugin? | C |
| Scroll anchor kept across updates | crates/ui/src/history.rs:196 | UNSURE | history.luau:944 `settle` and keyed rows; needs a live fetch while scrolled | plugin? | C |
| Column widths and view mode persisted | crates/ui/src/history.rs:334 | PARTIAL | from plugin: repo.luau:155 keeps history_all on the model while the window is; not across launches read | plugin? | C |

### Right pane Changes (changes.rs)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Changes tab in right pane, opens from panel home | crates/ui/src/changes.rs:1 | HAVE | from plugin: init.luau:30 `zeron.tab(Repo.KINDS.changes`, :92 `empty_page.changes` | - | C |
| Scope menu: Working tree, Branch changes, Latest turn | crates/ui/src/changes.rs:3941 | HAVE | from plugin: view.luau:168 `scope_chip`, :178 labels and about line | - | C |
| Last turn is always known | crates/ui/src/changes.rs:574 | PARTIAL | from plugin: init.luau:107 noted only when a window sees the chat start ("its turn began unseen"), service.luau:1001 `turn_start`; gpui reads engine turn state | core? | C |
| Base ref selector: search, list, "No branches", "No matching branches", keys | crates/ui/src/changes.rs:3972 | HAVE | from plugin: view.luau:206 `base_chip`, :269 search, en.json `branches.no_match` | - | C |
| Header strip: scope label, +N, −N | crates/ui/src/changes.rs:4180 | HAVE | ds/git_changes.luau:771 `Badge.DiffStat`, head words in `M.panel` at :719 | - | C |
| "Partial snapshot" badge | crates/ui/src/changes.rs:4230 | HAVE | from plugin: changes.luau:510 `changes.partial` | - | C |
| Split view toggle, unified default | crates/ui/src/changes.rs:3665 | HAVE | ds/git_changes.luau:779 `ToggleButton`, persisted `ds.git.diff_split` (ds/git.luau:461) | - | C |
| Wrap long lines toggle | crates/ui/src/changes.rs:3680 | HAVE | ds/git_changes.luau:780 `git.prefs.wrap` | - | C |
| Expand all or Collapse all files | crates/ui/src/changes.rs:2400 | MISSING | searched `Expand all`, `Collapse all` in ds and git plugin: folder folds only | template? | C |
| Refresh button | crates/ui/src/changes.rs:3863 | PARTIAL | from plugin: live by repo.luau:335 `:on("changed"`, Fetch in ⋯ view.luau:324; no manual refresh | plugin? | C |
| Discard changes button with shell-owned confirm | crates/ui/src/changes.rs:3879 | HAVE | from plugin: view.luau:330, changes.luau:824 dialog | - | C |
| Live watch of the checkout | crates/ui/src/changes.rs:1720 | HAVE | from plugin: service.luau:1235 `keep_watched`, repo.luau:289 `watch = true` (own watch, not `WatchCheckoutDiffs`) | - | C |
| Stream messages: "Diff stream interrupted - retrying", "Diff watch unavailable" | crates/ui/src/changes.rs:1720 | PARTIAL | from plugin: en.json `reason.*` when a call fails; repo.luau:60 SAFETY re-ask quietly; no live banner | plugin? | C |
| "Preparing diff…" | crates/ui/src/changes.rs:5037 | HAVE | from plugin: view.luau:444 `tab.asking` | - | C |
| Empty per scope: No uncommitted changes, No changes vs base, No changes this turn | crates/ui/src/changes.rs:644 | HAVE | from plugin: changes.luau:581, :594, :602 | - | C |
| "No turn recorded yet" | crates/ui/src/changes.rs:4989 | HAVE | from plugin: en.json `code.no_turn` shown by view.luau:452 | - | C |
| "Older Zeron" notice | crates/ui/src/changes.rs:4995 | HAVE | from plugin: en.json `reason.old_engine` | - | C |
| File header: chevron fold, path, BIN tag, +N −N | crates/ui/src/changes.rs:3382 | HAVE | ds/git_changes.luau:48 file row, :239 list; git.luau:865 `diff_head` | - | C |
| File header: Open in file browser button with tooltip | crates/ui/src/changes.rs:3533 | MISSING | changes.luau:545 `git.diff_head(..., nil)` no action; searched `open_file`, `Open in` in git plugin: none | plugin? | C |
| Sticky file header | crates/ui/src/changes.rs:3544 | HAVE | ds/git_changes.luau:405 `sticky` | - | C |
| Virtualized line rows | crates/ui/src/changes.rs:975 | HAVE | ds/git_changes.luau:1 comment and `ui.list` at :239 | - | C |
| Hunk headers | crates/ui/src/changes.rs:4264 | HAVE | ds/git.luau:731 `hunk_row` | - | C |
| Notice rows ("New file", "Binary file - contents not shown") | crates/ui/src/changes.rs:4249 | PARTIAL | from plugin: changes.luau:306 binary; no new-file notice read | plugin? | C |
| Syntax highlighting | crates/ui/src/changes.rs:163 | HAVE | ds/git_changes.luau:510 `git.highlight(lines, f.path)` | - | C |
| Shared horizontal scroll across diff | crates/ui/src/changes.rs:224 | HAVE | ds/git.luau:885 "The diff scrolls sideways as one column" | - | C |
| Diff: gutter add-comment button on hover | crates/ui/src/changes.rs:4773 | HAVE | from plugin: changes.luau:413 `on_comment`, `ranges = true` at :502 | - | C |
| Comment draft "Request a change…" | crates/ui/src/changes.rs:2713 | HAVE | from plugin: changes.luau:479 `Inline.Composer`, :485 `comment.placeholder` | - | C |
| Comment card in diff with Edit and Remove | crates/ui/src/changes.rs:3301 | PARTIAL | from plugin: changes.luau:452 `zeron.compose_comment` goes to the composer as a chip and marks lines (:401); no card in the diff | plugin? | A |
| locate_file jump from file browser to its diff | crates/ui/src/changes.rs:1567 | MISSING | searched `locate`, `reveal` in git plugin: reveal is inline composer only | plugin? | C |
| Per-commit pinned diff tab from History | crates/ui/src/changes.rs:604 | HAVE | from plugin: repo.luau:614 `open_commit`, init.luau:37 | - | C |
| Panel home Changes and History rows, keys C and H | crates/ui/src/changes.rs:2019 | HAVE | from plugin: init.luau:92 and :93, letters at :68 | - | C |
| Panel home branch row with diff stat, opens Branch scope | crates/ui/src/changes.rs:574 | HAVE | from plugin: branch_row.luau:73 `home.diff_label`, init.luau:101 | - | C |

### Coverage notes

- `crates/ui/src/pull_request_test_support.rs`: test fixtures only, no surface.
- `crates/ui/src/pull_requests/git.rs` from :4864, `changes.rs` from :5115, `history.rs` from :4622, `shell/pr_chat.rs` from :1710, `pull_request_code.rs` from :987, `pull_request_actions.rs` from :1308, `pull_request_interactions.rs` from :528, `change_requests.rs` from :427, `pull_requests.rs` from :3739: tests, not walked.
- `crates/ui/src/pull_request_chat.rs`: covered by the chat dock rows. Remaining helpers in `shell/pr_chat.rs` (index save, prune, park, settle) have no surface of their own.
- Not run. Nothing was launched, so motion rows and scroll feel come from code only.
- `gh` versus engine RPC changes these verdicts: the device switcher and device-aware load are MISSING because gh runs on this Mac (`pulls.luau:270`), and the host's proxy (`apps/zgx/src/plugins/github.rs:113`, `GetChangeRequest`, `ListChangeRequestPage`, `PostChangeRequestComment`, `ResolveChangeRequestThread`) exists but the plugin's board and viewer do not use it. Engine RPC also covers labels and reviewers (`LIST_CHANGE_REQUEST_LABEL_CANDIDATES`, `LIST_CHANGE_REQUEST_REVIEWER_CANDIDATES`, `GET_CHANGE_REQUEST_CONTROLS`, crates/rpc/src/lib.rs:482-486) but the proxy's op list at github.rs:159 does not expose them, so moving those rows to RPC needs a host change. With `gh` and GraphQL they stay plugin-reachable.
- Notifications: gpui has no PR status notifications (crates/engine/src/desktop_notify.rs has no PR case, `rg` for `notify` with `change`, `pull`, `merged` in crates/ui/src/state.rs is empty). zgx has them, from plugin: notices.luau:69 `zeron.notify({` on merged, closed, review wanted, changes requested, failing. A gain, keep it.
- Chat PR link routing: `apps/zgx/ui/screens/chat/where.luau` matches `github` only for Cloud projects; it does not route `/pull/` links or read `prefs.pull_requests`.
- zgx-only, no gpui row to map, keep in the port: merge, rebase and revert state notices with conflict counts (changes.luau:213), History row context menu (history.luau:1108 copy id, :1115 copy subject, :1123 new branch here, :1132 plugin entries; gpui rows have none), Close and Reopen PR and Mark ready or Back to draft menu (viewer.luau:1942-1956), Update branch (viewer.luau:1514), delete branch after merge (viewer.luau:1670), inline line comments plus edit and delete your comment on the Code tab (viewer.luau:1195, :1127, :1133), Create pull request in Changes head opening GitHub's page (git_slot.luau:91), Commit and push (changes.luau:754), Publish branch and Pull then push recovery (changes.luau:152, :713), Refresh pull requests command (watch.luau:464), pull conflict and auth wording (git/locales/en.json `code.*`). `ds/github_block.luau` is Settings > Cloud's GitHub connect (settings region), not PR.
- Coverage net `.maestro/topic/integrate-v02136/zgx-inventory.md`: line 124 maps to Changes and History rows; line 125 to board and detail rows; line 201 to chat dock, Git page, handoff rows; line 277 to Generate commit message rows. Line 105 and 118 (Cloud GitHub) belong to settings and onboarding.
- Belongs elsewhere: Settings > Source Control (crates/ui/src/settings/source_control.rs, commit instruction, default model, chat history Keep per PR, New chat when idle, agent busy policy) to settings. Setting "Open pull requests in" (crates/ui/src/settings/shortcuts.rs:1390) to settings; its zgx row prefs.luau:40 has no reader. Home PR and CI widgets (crates/ui/src/home.rs:713) to newchat-pages. Composer branch chip (crates/ui/src/pickers.rs:6363) to composer-pills or model-picker. Pane tool picker "Changes or History" (crates/ui/src/shell/pane_tools.rs:207) and diff scope in right pane frame to right-side. Files tab git status dots (crates/ui/src/files/git_status.rs) to right-side. Comment chip in composer (crates/ui/src/comment_ui.rs) to annotations. Work tree badge (crates/ui/src/work_tree_badge.rs, shell/tabs.rs:1859) to sidebar or frame-nav.
