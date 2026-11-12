# Lane L: round-2 reds on mac-stretch

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. zgx Dev 78 (gpui 86 not needed: nothing visual changed). CLI `$S/zgx-cli-d4/bin/zgx`, S = this session's scratchpad.

Status: DONE. Commits: `b2b630588` (app fix), `1c3585863` (stale tests). No zgx-fork change, no rev bump, no v2 file touched (the device screens and these tests have no v2 copy).

Method: each red checked at `main` and at the stretch commits from `git archive <c> apps/zgx/ui` copies (`$S/L-at/<c>`, script `$S/L-bisect.sh`), all green at main.

| # | Red | Made red by | Cause | Fix | Which |
|---|---|---|---|---|---|
| 1 | `appearance_frame.test.luau:116` Choose folder | `4778c6e32` (J: Home widgets row on Appearance > New chat) | the new row puts Choose folder about 200 pt lower; after `scroll(PAGE, 800)` the button sat at y 810 below the window, outside `#appearance-new-chat`'s visible clip | test scrolls 1000 (button at y 610) | test stale |
| 2a | `device_tab.test.luau:188` iOS keys / frame replaces picture | `cf43471f8` (H2: a tab opens in 3D) | in 3D the host draws the picture on `ui.gpu_view`, so `frame_src` is never asked; the trace has `3d:on`, not `src:` | test switches to Flat after opening (the frame-image claim is the flat view's); 3D is covered by the 3D test | test stale |
| 2b | `device_tab.test.luau:531` hub not started, Refresh | `dd474ec02` (H2's restart fix) | the stub's restarted (idle) hub now answers `ListHubDevices` only on `device_stub.let_list`; after the refused list the hub is still idle, so Refresh's list waited forever | test runs `device_stub.let_list` after Refresh | test stale |
| 2c | `device_tab.test.luau:636` iPhone Duo | `cf43471f8` (H2) | `panel.luau:1117` refused-hinge mark: `ui.text { weight = "bold" }` throws `weight expects a Num, got Str("bold")`; the error mark never drew (on a real Dev too) | `weight = "$font.weight.bold"` | app bug |
| 3 | host `every_menu_item_is_in_the_command_palette` | `aee672ae2` (K: Appshots page) | K's settings index adds a "Quick capture" row (Appshots · Quick capture to Tasks); with the menu item's own "Quick capture" row, `role:option "Quick capture"` matches 2 nodes and `find` refuses ambiguity | test: when the label matches several nodes, take `[1]`; probed: `[1]` text is the command's keycap "⌥", `[2]` is "Appshots · Quick capture to Tasks" | test stale (both rows are intended) |
| 4 | Settings 1 frame/s idle (K) | not reproduced | see below | none | no regression |

H2's "70 device tests green" used the filter `device`, which matches test names only (case-sensitive); none of the three red test names contain "device", so they never ran there.

## Proof
- Targeted: `zgx test ui "Choose folder keeps"` 1/0, `"iOS keys go as HID"` 1/0, `"a hub the engine hasn't started"` 1/0, `"an iPhone Duo's tab"` 1/0. Host `cargo test --bin zeron-zgx -- every_menu_item_is_in_the_command_palette` 1 passed.
- Falsification: each was red before its change (the Lead's `r2-ui-full.log` / `r2-host-full.log`, and re-run here before each edit: same lines). The Duo red comes from the `weight = "bold"` runtime error.
- Full `zgx test ui` on the worktree after both commits: **1533 passed, 0 failed** (`$S/L-ui-full.log`). The two UI known reds in BRIEF-COMMON (About rows) are green already (d2bddb2a2). Full host `cargo test --tests` not rerun (one targeted host test changed); host known reds untouched.

## Item 4: Settings idle frames, Dev 78
Measured with `zeron app mark` / `sleep 10000` / `mark` / `frames since until summary` (`$S/L-idle.sh`), window in front (a positive control, a tab click, counted its frame).
- HEAD binary + HEAD ui: Settings > General 0 frames / 10 s; Appshots 0; Appshots with Enable on ("Listening: press ⌘ + ⌘ to snap", tap installed; shot `shots/mac-L-appshots-enabled.png`) 0, then General 0. Enable switched back off before quitting.
- Baseline main: HEAD release binary with `ZERON_ZGX_UI` = main's `apps/zgx/ui` (`$S/L-main`): General 0, Appshots 0 (2 frames in the first window were the updates check settling 3 s after launch, not idle). Main's Rust was not rebuilt (the main checkout's release binary predates main's last `src` change); the Rust deltas between main and HEAD are the Appshots host and device3d, and HEAD itself idles at 0.
- So no regression. K's 10 frames / 10 s on Dev 77 is unexplained; most likely its binary or state mid-work (e.g. a permissions guide open polls every 2 s by design). Not chased further.

## Left / notes
- Dev 78 quit (app and engine). `target/zgx-dev78` left in the worktree.
- Scratch copies `$S/L-main`, `$S/L-at/*` left in the scratchpad.
