# up138 working notes (parent)

Worktree `.maestro/worktree/up138`, branch up138, merge of origin/main accccc852 in progress (--no-commit).
zgx fork: merged upstream ce91055f into zeron-fork (no rebase; BRIEF-COMMON says never move the base), pushed 0f65313a3ba935aba1ae249a54316ccbde3196e4; zgx lib tests green (400+ ...). ~/Code/zgx fast-forwarded. Fork worktree `~/Code/zgx/.maestro/worktree/up138` (branch up138-merge) left. CLI rebuilt at 0f65313a.

Lead's scope changes (2026-11-08):
1. Composer = upstream's box + footer exactly (access chip w/ Plan switch inside, where chip device>project>branch + Work in panel, model chip + ring). Our U18 model picker/effort open from their chip. Our separate Plan toggle goes.
2. Deck vs U17 pill row NOT decided: keep pill row + waiting card; deck merged but OFF (`ds/composer_deck.luau`, `M.on` state false).
3. Option A: Review chip (U25) leaves composer entirely; host action + engine side stay for a later plugin.

Subagents: crates (up138-crates-brief/report), zgx Rust src (up138-zgxrs-*), UI non-composer + update stack (up138-ui-*), lane_tab + v2 composer (up138-lanes-*).

Done by me:
- ds/composer.luau = upstream + ports (scratchpad/up138/build_composer.py + edits): model picker props, prediction, limit, on_open_pasted, field, composer_surface hook, footer-status slot, our notice_line/pill_row/side_tab/caption/trays/compaction when deck off.
- ds/composer_dock.luau = ours; ds/composer_deck.luau = upstream's dock; composer_mentions + completions = upstream's; model_picker = ours.
- screens/chat/composer.luau resolved (union, dropped props removed, branch_fixed from upstream, tasks gated by Deck.on).
- add_project.luau, new_project*.test, composer_place test+fixture = upstream; session_place.luau and tests/project_drop.rs git rm'd.

TODO after agents: shell/init new_project_key -> add.open(); locales cleanup; deck tests set Deck.on; Review chip callers; ds/locale_en regen; full suites; Dev 64 shots; commit; report.

## duplicate ui agent

2026-11-08 23:43, second UI agent (spawned on up138-ui-brief after the first was thought stopped) stood down on finding the first one still active: in the worktree, `ds/sidebar.luau` was written at 23:42:52 and `screens/panel/init.luau` at 23:40:24, after this agent started (about 23:40) and while it had made no edits; `scratchpad/up138/hunks.py` is not this agent's.
- Paths changed by this agent: none. No `git add`, nothing written in the worktree.
- Written only: diff3 views of the 24 owned files and a hunk printer, in `scratchpad/up138ui/` (safe to delete).
- Reviewed read-only, before standing down, the first agent's resolutions with no markers left: `account/sessions.luau` (doc union), `ds/look.luau` (upstream's solid_theme then our popover.bg + wallpaper tint), `screens/chat/session.luau` (threads + open_sender), `screens/shell/keys.luau` (upstream's Application menu + rule), `screens/shell/session_tabs.luau` (TAB_STATES dropped for SessionRow.URGENCY, which has `waiting`), `screens/settings/init.luau` (our lazy add() + upstream's Activity page; our check_updates command moved out), `screens/chat/store.luau` (upstream's `failed` + ours returning the call, steer_all kept), `screens/chat/find.luau` (upstream's bind() + our plain/compaction sources), `screens/chat/asks.luau` (ours + upstream's queue_edits/Carried/say), `screens/shell/init.luau` (our check_updates prompt kept over upstream's Settings>About, upstream's ⌘W panel-first with our tab/window rule, hover card in upstream's pointer-events wrapper at our +4 offset). None looked wrong. Still open in shell/init.luau: line ~340 calls `add.new_project_key()`, which upstream's add_project.luau lacks (should be `add.open()`), and no `updates` mount was seen in shell/init.luau; top_bar.luau is unchanged since 23:14:47.

## duplicate lanes agent (2026-11-08 23:43, second lanes agent standing down)

Collision evidence: `scratchpad/lanes/` holds `c.*`, `lt.*`, `v2c.*`, `v2lt.*` (base/main/origin_main snapshots) written 23:38:16 by another process, after this agent started (~23:37) and before its own files there (23:40:44: `def_main`, `def_res`, `v2_main`, `v2_up`, `v2_base`, `v2_new`). The original lanes agent is live.

What this agent changed in owned paths (nothing staged, no `git add`):
- `apps/zgx/ui/templates/zeron-v2/screens/chat/composer.luau` (written 23:41:25): conflict markers resolved. Method: `git merge-file -p <main v2> <main default> <resolved default>`, so the merge's changes to the default composer were applied onto main's v2, then the two import conflicts were fixed by hand (drop `SessionPlace` and `Review`, keep v2's blank line and `Asks` after `Outgoing`, add `Appshots` and `Carried`). Result: `diff <resolved default> <this v2>` equals `diff <main default> <main v2>` (the same 58-line intended v2 differences: Asks position, no `new_chat_project` effect, `queue_pictures` order, no chat/sidebar snap effects, no `size.h >= 1` guards). Upstream's own v2 changes (branch_fixed `device`, `aside`/`on_pill_width`) come in through the resolved default. Copy at `scratchpad/lanes/v2_new.luau`. If the original agent writes its own version, theirs wins; this one can be dropped.
- `apps/zgx/ui/screens/chat/lane_tab.luau` and `templates/zeron-v2/screens/chat/lane_tab.luau`: NOT touched (still 20 and 16 conflict hunks, mtime 23:14:59).

Incidental: the resolved default `screens/chat/composer.luau` requires `Appshots` and `Carried` but never uses them.

## Lead, 2026-11-08 late: Reina rulings
- Sidebar: keep our Organize Inbox (Working, Settled). Upstream Activity merges as code, off (activity.on false), not offered anywhere. Told afc220b91f6d1f1ee.
- Inbox page on the rail stays.
- Deck: 1B, our U17 pill row stays; the deck later carries only Queue and Plan (later unit, deck stays off in this merge).
- After the merge lands: Reina wants the remaining units handed to the cloud again ("sau khi merge tôi muốn hand cho cloud làm"). Lead writes a new CLOUD-HANDOFF, pushes main to the private repo, Mac-only proofs stay for the Mac pass.
- Reina: after the merge lands in main, restart zgx (Dev 60, main, mock) for them to look at.

## Lead: from the lanes report (a87602e, done)
- lanes.luau defines take_keys twice (our hook vs upstream state): rename our hook (e.g. typing_takes) in lanes.luau, typing.luau, panel/init.luau; every side chat composer crashes at lane_tab.luau:765 until then.
- ds/composer.luau:736 calls context_usage.Card, which does not exist (ours has Body): any composer with the ring crashes.
- ds/composer.luau clears the draft after on_send always: return false to keep the draft no longer works; early returns (blocked project, too-large files) lose the words.
- Tests that click the deck (Open Alerts, Open Queued) fail with the deck off: adapt them to the pill row or mark per decision 1B.

## Lead rulings on the UI report (afc220b, done)
- Upstream sidebar_activity tests: delete them (Activity is off and offered nowhere by Reina's ruling); name the file in the report.
- Stop waiting in the chat menu: keep (waits feature, not Activity).
- Check for Updates: keep ours (the gpui-style prompt); change src/shortcut_tests.rs to expect our prompt, not /settings/about.
- Update button order (updates after Expand and session details, before the toggle): keep.
- The 25 restored locale keys we had deleted: prune them again.
- Left for you: add_project still mounted (fine, it is upstream's picker), page.luau lane_tab conflict markers, chat_tasks.test.luau pill row check, two Frosted glass Appearance tests (decide: our Appearance has no such switch; adapt or delete with a reason).
