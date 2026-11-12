---
name: zeron-home-widgets
description: "Home widget grid under the New thread composer, merged local main d30a7892 2026-10-06 not pushed; decisions d90-d94; summary-pill collapse glides composer between anchor 0.3 and 0.5; Dev proof recipe"
metadata:
  node_type: memory
  type: project
  originSessionId: 9133f077-1ccf-4691-b700-4b8a451ba683
  modified: 2026-11-02T11:11:40.744Z
---

Home page (bundle home-page archived, w175, d90-d94) merged to local main d30a7892 on 2026-10-06, not pushed.

- Engine RPCs GetGitActivity / ListListeningServices / GetSystemStats in crates/engine/src/home_widgets.rs (libc mach + statvfs, no sysinfo; lsof via zeron_preview::discovery). `git log --since` stops at the first older commit in date order, so test repos must commit in chronological order.
- UI: crates/ui/src/home.rs (HomeView), settings/home.rs, composer Running agents tab (crossfade inside the pill, no frosted overlay: owner called the overlay blur ugly). UiSettings.home_widgets is one struct field (one merge! entry).
- Composer hero anchor: DockState::set_hero_anchor (0.3 raised when the grid is open, 0.5 when collapsed/all off); setting `moving = true` makes the route spring glide instead of snapping. Hero height lerps on the shell RESIZE tween.
- Owner taste: collapse = harness-update-card style summary pill with rotating chevron, Customize = quick popover (not a Settings navigation), instant per-day hover labels.
- Dev proof: bundle in worktree target/macos-dev40, seed spaces/chats with rpc_probe, `ZERON_OPEN_ROUTE=new`, PATH limited to /usr/bin etc plus a dir holding only `gh`. Reina drives Dev bundles herself while reviewing; do not relaunch under her without saying so.

- Follow-up 11cc07d9 (2026-10-07): PR widget scope follows the composer's selected project (PrScope via listing.projects, clones by repository_id) with a picker; Working now shows model + effort via Pickers::model_label; This Mac meters show used/total on hover (RAM in GiB). /Applications rebuilt from b4873b50 on 2026-10-07. `shell::pr_chat::tests::keep_per_pr_resumes_the_newest_session_and_switches_between_sessions` failed once in the full suite, passes alone 3/3 (order-dependent).

- 2026-11-02: d150555a1 (New chat redesign) dropped the collapsed->0.5 anchor and the `home_raise` tween, so the composer and wallpaper crop stayed raised while collapsed. Owner wants raise ONLY when widgets are expanded. Restored in dddee60eb, merged local main 680305745 2026-11-02 not pushed (zeron-ui lib 2953 passed); worktree and branch removed.

Related: [[zeron-fork-worktree-and-dev-bundle]].
