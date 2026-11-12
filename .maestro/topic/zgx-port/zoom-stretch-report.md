# Zoom stretch: report

Status: fix proven on Dev 68, app suites below.

## Cause

A zoom asked from inside the app ran inside winit's event handler, and that is what stretched the page.

1. A double click on the title bar reaches `window_gesture` from `WindowEvent::MouseInput`, which calls `NSWindow zoom:`. `WindowCommand::Maximized` does the same through winit's `set_maximized`.
2. AppKit runs the whole zoom animation inside that call. Measured: `zoom:` did not return for 357 ms.
3. Each step fires `frameDidChange:`, where winit sees its handler in use and queues `Resized` for later instead of delivering it.
4. So no frame is drawn during the animation, while the window server grows the window and the layer's old frame scales with it. That is the "wide text".
5. When `zoom:` returns, the queued sizes play back oldest first. The window is already at its final size, so these stale layouts stretch too. In the run below that replay added about 340 ms, 41 sizes in all. That is why the tab titles keep the small window's cut until the last one.

The brief's guess about contents gravity is half right: the layer does stretch the last frame, but the cause is that no frame could arrive. Present mode, `setDrawableSize` and `presentsWithTransaction` are not at fault. zgx already presents with the transaction on a resize (`zgx-gpu/src/lib.rs` `set_transaction_present(true)` inside `resize`).

gpui overrides `setFrameSize:` (`window.rs:2978`), which per the brief draws synchronously and so would have no such queue. I only located that function; I did not read its body or run gpui.

## Fix

`zoom:` and `set_maximized` now run from the main queue through one helper, `zoom_outside_handler` in `crates/zgx-desktop/src/window_chrome.rs`. The handler has returned by then, so each `Resized` is delivered at once and the existing synchronous draw on resize covers each step.

The change only moves when those two calls start. It does not touch present mode, the frame source or scrolling.

`window.set_maximized` at window creation (`application.rs`, about line 3778) is left alone, on the assumption that it runs before the window is on screen. I did not check that or test the path.

## Proof at the running app (Dev 68)

Same binary for both columns, a temporary probe build, with the old behaviour behind a switch. The gesture is a real NSEvent double click posted into the app's own queue, so it takes the normal path through `sendEvent:`, zgx's gesture detection and `double_click`. Three zooms each way from 1000x700 to 1512x949, with `CGWindowListCreateImage` of the Dev's own window about every 25 ms.

"Edge error" is how far the page card's left edge sits from its true 311 pt. The sidebar has a fixed width, so a stretched page moves that edge by the stretch factor.

| | before (handler) | after (run loop) |
|---|---|---|
| `frameDidChange` with handler in use | 40-41 of 40-41 | 0 of 32-37 |
| samples with edge error above 3 pt, 6 zooms | 125 of 147 | 4 of 158 |
| worst edge error, zooming up | 161 pt (scale 1.518) | 5 pt |
| worst edge error, zooming down | 105 pt | 5 pt |
| window at final size, page still stale | about 340 ms | none measured |

One zoom up, before: the page's scale against the window's width at each capture.

```
 77 ms 1059x729 1.074
148 ms 1204x800 1.209
214 ms 1354x873 1.357
299 ms 1480x934 1.486
347 ms 1512x949 1.518   window has arrived
439 ms 1512x949 1.376   stale sizes replaying
541 ms 1512x949 1.135
689 ms 1512x949 1.003   real layout
```

After, at the same steps: 1.003 throughout, in the run I printed step by step (`fix-dbl-cap`), with one sample at 0.990.

The residual: the 4 samples off by 3-5 pt are not stretching as far as I can tell. In 3 of them the red window button, which AppKit draws and we do not, is shifted by the same 4-5 px and the text is the same size, so the whole window content is offset in that capture. In the 4th (`down2`, 265 ms) my check could not find the button, so it is unexplained.

Picture at 1 px per point, before on the left, after on the right: `.maestro/topic/zgx-port/shots/zoom-stretch-before-after.png`.

Layer note: captures sample about every 25 ms and the animation steps about every 8 ms, so most individual steps were not photographed. The `frameDidChange` and draw logs do cover every step.

## The other gestures

| Gesture | Shares the cause? | Measured |
|---|---|---|
| Window > Zoom menu (System Events), base build | No, AppKit calls it outside the handler | 0 of 34 steps in the handler, edge error at most 1 pt on every capture |
| Real edge drag: posted NSEvent down, 30 drags, up, with AppKit's own tracking. Fixed build only; this path does not reach the changed code | No | 0 of 29 in the handler, edge error at most 1 pt on 13 captures |
| Full screen in and out (AX green button in, AX `AXFullScreen` out). Fixed build only | No | 0 of 1 in the handler each way. One resize, drawn at the new size before the system transition; correct layout on the captures either side |

Full screen limit: during the system transition (about 600 ms) my captures stopped, so I saw nothing inside it. The window server animates there, not our code, so this measurement cannot say what the transition looks like.

The in-app `ui.invoke("window.full_screen")` path was not run. It calls `set_fullscreen` from inside the handler; winit's `toggleFullScreen` was not measured from there.

## Cost

Idle over 10 s: 0 frames on base and 0 on the fix, in both probe and unprobed builds.

Frames during a zoom, Window > Zoom menu, unprobed release builds, four zooms each. Base is `8ecb04d3`, fix is the pinned rev.

| | frames | median gap | median work | p95 work |
|---|---|---|---|---|
| base | 38-39 | 8.41-8.68 ms | 4.84-5.65 ms | 7.51-9.52 ms |
| fix | 36-40 | 8.60-9.22 ms | 4.76-5.70 ms | 7.68-11.02 ms |

The menu path does not go through the changed code, so this table only shows the fork rev costs nothing on an untouched path. The two ranges overlap; the fix's top p95 is higher in this sample of four and I do not read a difference into it.

Frames during the double click itself, probe build, one zoom each way:

| | frames | median gap | median work | p95 work | longest gap |
|---|---|---|---|---|---|
| before | 40, 41 | 6.50, 6.37 ms | 5.53, 5.61 ms | 10.12, 9.17 ms | 11.65, 13.49 ms |
| after | 35, 37 | 9.48, 9.22 ms | 5.54, 6.18 ms | 9.82, 9.54 ms | 18.87, 13.72 ms |

The before gaps are short because those frames are the replay burst after the animation, all stale. Both columns count 8 input events per double click, so moving the zoom lost no press or release in these posted runs; a hand's release arriving mid-animation was not tried. Scroll was not measured: the changed code is not on any scroll path, but that is a reading, not a number.

## Tests

- New test `crates/zgx-desktop/tests/zoom_steps.rs` (harness off). It opens a real window, calls `set_maximized(true)`, and at each layout compares the page's width with the `NSWindow`'s.
  - With the fix: `42 layouts, 42 widths, 0 behind the window`, exit 0.
  - With the deferral removed: `40 layouts, 40 widths, 39 behind the window`, exit 1.
  - It covers `WindowCommand::Maximized`. The double click has no test of its own: it was checked on Dev 68 only.
  - It needs a logged-in screen and draws a window for about 2 s. It skips under Reduce motion.
- `cargo test -p zgx --no-fail-fast`, clean environment: 14 result lines including doctests, 0 failed. `cargo test -p zgx-desktop --lib`: 243 passed.
- Not compiled for Linux and Windows: `cargo check --target` for both stopped on third-party crates here before reaching ours. The changed signature (`double_click` takes `&Arc<Window>`) is read at its three call sites only.

## Commits

- Fork `ReinaMacCredy/zgx`, branch `zeron-fork`: `8e04d084` (the test), `e82b7bcb` (the fix), pushed to `origin`. Nothing sent to `zeronsh/zgx`.
- Worktree `.maestro/worktree/zoom-stretch`, branch `zoom-stretch`: `e8f1fbd3f` pins the rev in `apps/zgx/Cargo.toml` (13) and `Cargo.lock` (21). Not merged.

The push rests on BRIEF-COMMON's line authorizing it. I did not get it from Reina directly.

## Risks that remain

- `WindowHandle::set_maximized` is now asynchronous on macOS. A caller reading `window.is_maximized()` in the same event-loop tick sees the value from before the zoom. No caller in `apps/zgx/src` uses it; the library's own read is on later events.
- `zoom_steps` skips only under Reduce motion or when `Application::run` returns an error. A machine that opens the window but draws nothing (covered, no GPU) exits 1, which reads as a regression.
- The double click shares `zoom_outside_handler` with `set_maximized` but no automated test covers it.

## What only Reina's eye can confirm

- That the zoom looks right on a chat with real text and tabs, the case in the recording. My Dev had no chats (the "Add a project" page), so tab titles were not observed; the sidebar and card edge were the measure.
- The recording's gesture itself. I assumed a title bar double click from the cursor sitting there and from the menu path being clean. If Reina used something else (Option-click on the green button goes through AppKit, so it should already have been clean), the report would not match this cause.
- A hardware double click: CGEvents posted to the Dev's pid did not reach it, so I used NSEvents posted inside the app.
- How the full screen transition looks.

## Test suites

Run in the worktree at the pinned rev, clean environment, one after the other. This was the worktree at `b9a51e824` plus the pin, so U14's uncommitted work in the main checkout is not in it.

- `zgx test ui`: 974 passed, 2 failed. Both are on the known red list: `a settings link (About's rows)`, `About says which Zeron this is`.
- `cargo test --no-fail-fast --tests` from `apps/zgx`: 5 failed across 4 targets, exactly the known red list: `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`, `fit_tests::a_window_resize_moves_everything_one_way`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`.

## Left behind

Dev 68 is quit and its engine stopped.

- `.maestro/worktree/zoom-stretch`, its branch `zoom-stretch`, and its `target` (59G by `du`, seeded with APFS clones, so real disk use is lower; I did not measure it) and `apps/zgx/target` (19G). It waits for your merge. Nothing is merged, so the main checkout still pins `8ecb04d3`.
- `target/zgx-dev68` inside that worktree (396M).
- `~/Code/zgx/target` grew by the test and check builds. I did not measure by how much.
- Scratchpad `zoomprobe/` (the probe binaries, tools, logs and captures behind the numbers above) and `zoomvid/`.
- 7 crash reports in `~/Library/Logs/DiagnosticReports`, all mine: `winbounds-*` (a bad argument to my tool) and `zeron-zgx-probe-*` (my probe moved a folder while its capture thread was writing). Neither is a bug in the app.

The throwaway probe worktree and its local branch `zoom-probe` in `~/Code/zgx` are removed with `git worktree remove --force` and `git branch -D`, which a hook flags as destructive. Both were mine, made in this session, and never pushed. `.maestro/` in `~/Code/zgx` (an empty maestro store, untracked, stamped 18:55:55, not committed) is very likely mine: it appeared after I ran `maestro recipe show` from that folder at the start. I left it; it is safe to delete.
