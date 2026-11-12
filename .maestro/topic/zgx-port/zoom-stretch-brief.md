# Brief: window zoom stretches the page on zgx

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, with the exceptions below. Refer to Reina by name or as they/them.

## The report

Reina's recording: `/Users/reinamaccredy/.zeron/orgs/org_01M5DGYF13K9KSQ4AGKV1ADY62/user_01M5DGXNKRCS6E2XTKYC097Q7H/uploads/346a038b-CleanShot_2026-11-06_at_18.52.48.mp4` (3024 wide, about 48 fps). Reina's words: "khi mở lớn để zoom ra màn hình thì chữ bị méo rồi mới zoom ra". Frames cut at `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zoomvid/` (`crops.png`, `gpui-crops.png`; `f_NNN.png` start at 2.0 s).

What the frames show. zgx, window zooming from small to the screen: for about 0.4 s (2.8 to 3.25 s) the page is the old frame scaled, so text is wide and the tab titles keep the small window's cut ("Checkout wi"). Then it snaps to a real layout ("Checkout with help"). gpui, same gesture later in the clip: text keeps its shape and the tabs lay out fully on every frame I looked at.

## Behavior to deliver

While the window zooms, the page never shows stretched text: each shown frame is laid out and drawn at that moment's size, or the old pixels stay at scale 1 (not stretched), whichever works. The same for a real drag of a window edge and for entering and leaving full screen, if they share the cause. Check both and say.

## Reference and leads, unverified

- gpui: `crates/gpui_macos/src/window.rs` in `~/.cargo/git/checkouts/zui-433448717ab776f1/53869c2/`: `setFrameSize:` updates the drawable and calls the resize callback synchronously, `display_layer` draws with `presentsWithTransaction` on.
- zgx: `crates/zgx-desktop` on winit 0.30, `crates/zgx-gpu/src/layer_present.rs` (`setDrawableSize`, `presentsWithTransaction`), `frame_source.rs` display link. My guess is that the layer's contents gravity stretches the last frame because no frame arrives during AppKit's animation; I did not trace it. Find the real cause first. Do not take a shortcut that costs Reina idle frames or scroll latency.

## Where to work

U14 is writing in the main checkout. Do not edit it, and do not build into its `target/`.
- Fix in `~/Code/zgx`, branch `zeron-fork`, with a test if one can catch it. Commit there and `git push origin zeron-fork` when proven: authorized per BRIEF-COMMON. Never send anything to zeronsh/zgx.
- Prove it in a worktree per the repo's `AGENTS.md`: `.maestro/worktree/zoom-stretch`, branch `zoom-stretch`, `scripts/seed-worktree-target.sh`, own target. Change the rev in `apps/zgx/Cargo.toml` and `Cargo.lock` there (all occurrences) and commit that on the branch. Leave the merge to me.
- Your Dev is n 68. Dev 60, 61, 62, 65 and Dev 72 are not yours.

## Proof

Reproduce before fixing, on Dev 68 with a real `NSWindow` zoom (a driver action if one exists, else an `osascript` or menu path you name; never to Reina's windows). `screencapture` is barred, so read what you can from inside: per frame, the window's size against the drawable's size and the layout's size through `zeron app frames` or a temporary log; a capture of your own window with `CGWindowListCreateImage` if you need pixels (memory note `zeron-own-window-capture-and-mock-pacing`). Show the mismatch before and its absence after, at each step of the animation. Then say plainly what only Reina's eye can confirm.

Measure the cost: frames idle 10 s (0), and the frame times during zoom, against base. Library tests of `zgx` in a clean environment (the seven variables unset). In the worktree, `zgx test ui` then `cargo test --no-fail-fast --tests` from `apps/zgx`, against the known red list; never while another build of yours runs.

Report: `.maestro/topic/zgx-port/zoom-stretch-report.md`, with the cause, the fix, the numbers, what was not checked, the fork commit and the branch commit. Quit your Dev at the end and name folders left behind.
