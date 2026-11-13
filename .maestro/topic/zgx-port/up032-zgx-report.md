# zgx lane: upstream zeron/pin-0.3.2 merged into zeron-fork

Repo: /opt/zgx, branch `zeron-fork-up032` (made from `zeron-fork` at `eac1fcf2a`). Nothing pushed.

- Merge commit: `d862328b000f3d58ac604ad8dc1d58e28089e21b` (parents `eac1fcf2a`, `ac935c6f8`)
- HEAD: `cd9e7b754cc9ccca22815abf7ec6d77c51359192`
- Commits after the merge:
  - `63ef9a86` An element's caret_rect is typed (the fork's `el:caret_rect()`, from d0d85186, had no declaration, so `tooling::types::engine_objects_methods_and_fields_are_typed` failed; it failed on the fork alone too). The example types files are regenerated.
  - `cd9e7b75` Formatting with rustfmt (stdin, per file) of the merged text run in compose.rs, one swipe check in elastic.rs, and tests/scene_jump_damage.rs. The jump test's `let mut` labs became `let` because upstream prepares a frame through `&Ui`.

## Method

Of the 57 fork commits, 29 were early copies of upstream work. Upstream later landed them as its own commits, often reworked: baked loops, looping layers (`e9f6a741`), a window at rest (`326f1f28`), Metal's queue at rest (`5745e306`), long lists, folded values, list keys, taffy 0.9.2, mesh triangles, app menu items, accessibility pacing (`84c573b3`), watched scripts, the collector (`f69e65b4`). Every file that only those commits touched was taken whole from upstream (62 files, conflicted or not), so clean auto-merges could not leave duplicate code behind. Files that the 28 fork-only commits touched were merged by hand. For each one I reviewed `git diff ac935c6f8 -- <file>` after the merge, and it holds only fork features. The tree differs from upstream in 72 files (+6905/-210). zgx-gpu and vendor/ are byte-identical to upstream.

## Conflicted files and rulings (40)

| File | Ruling |
|---|---|
| changelog.d/collector-goal.md | Upstream's entry only. The fork's entry described the always-125% goal, which is gone (see the zgx-script lib.rs row). |
| changelog.d/queue-goes-at-rest.md | Upstream's entry only. The fork's own queue-at-rest code was replaced by upstream's delayed version (10 s past trim). |
| crates/zgx-gpu/src/lib.rs, loops.rs, tests/baked_loops.rs | Upstream's. |
| crates/zgx-desktop/src/accessibility.rs, app_menu.rs, tests/menu_services.rs | Upstream's. |
| crates/zgx-script/src/value.rs, markdown/mod.rs | Upstream's. |
| crates/zgx-script/tests/idle_gc.rs, scene3d.rs, state/main.rs, ui/main.rs | Upstream's. |
| crates/zgx/src/idle.rs, reactive.rs | Upstream's. |
| docs/reference/scrolling.md, docs/releasing.md, vendor/taffy/ZGX_PATCH.md | Upstream's. |
| crates/zgx/src/scene.rs | Upstream's file, with the 4 lines of the fork's 58fe18b3 put back (a jump past the view repaints all the view shows). |
| crates/zgx-script/src/lib.rs | Both: `ScriptHost::gpu_view` beside upstream's `surface`/`hosted_surface`, the module top level (`at_top_level`), and `smooth_scrolling` in `window_zoom`. The fork's `GC_GOAL` (125%) was dropped for upstream's `large_heap_goal` (`weaken_cache`/`heap_settled` taken). |
| crates/zgx-script/src/lower.rs | Both: gpu views beside surfaces, chips, keep_focus, on_swipe, on_key_up code, beside upstream's list `estimate` and `items()`. |
| crates/zgx-script/src/node.rs | Upstream's list block (`estimate`, `key_field`). All other fork node work (gpu_view, chips, keep_focus, on_swipe, `isolated`, `decide_navigation`, `scroll_chain`) auto-merged beside upstream's pointer lock and `ahead`. |
| crates/zgx-script/src/router.rs | Both: fork `last_move` and `set_history`, beside upstream's bounded history (`leave`). |
| crates/zgx-script/src/test_runner.rs | Both: fork `key_down`/`key_up`, `scroll(target, dy, dx)`, `hold`/`release`, `gesture`, `commands`, beside upstream's `wheel`. |
| crates/zgx-script/tests/ui.rs | Both tests in each hunk. |
| crates/zgx/tests/composition_menu.rs | Both tests. |
| crates/zgx-script/types/zgx.d.luau.in, zgx.d.luau | Both. The span icon doc joins upstream's icon well text with the fork's "icon alone" text. zgx.d.luau was regenerated with `ZGX_BLESS=1`. |
| crates/zgx-desktop/examples/.zgx/types.d.luau, examples/zgx_monitor/.zgx/types.d.luau, crates/zgx-script/examples/.zgx/types.d.luau | Regenerated with `zgx types <dir>`. crates/zgx-fx/examples/gallery/.zgx/types.d.luau (new upstream) was regenerated too. |
| crates/zgx/src/compose.rs | Upstream's icon wells and `room_after`, with the fork's icon alone: no text run for a span with no text (now `if text_end > start`). The fork's keep_focus and chips are kept. |
| crates/zgx/src/elastic.rs | Both: the fork's swipe following now runs on upstream's `crate::clock::now()`, and upstream's finger speed tracking sits beside the fork's `undecided_scroll`. |
| crates/zgx/src/input.rs | Upstream's hit testing (`with_hits`, `boxless`, `cursor_at`). `hit_target` is `pub(crate)` again for the fork's swipe decision. |
| crates/zgx/src/widgets.rs | Both: `wheel_jumps` beside upstream's `paging`. |
| crates/zgx-desktop/src/window_chrome.rs | Upstream's live title bar zoom (`performSelectorOnMainThread:zoom:`), which supersedes the fork's a5a27cc0 for the double click. The fork's `zoom_outside_handler` is kept for `WindowCommand::Maximized` (`set_maximized`), which upstream does not defer. `double_click` takes upstream's `&Window` signature again. |
| crates/zgx-desktop/src/application.rs | Upstream's rest stages (`Rest::after_trim`, `QUEUE_REST_DELAY`, `ATLAS_TRIM_DELAY` 30 s; the fork's 6 s came from the superseded 61b0c2bf). Wheel handling: see the scroll_resample.rs row. |
| crates/zgx-desktop/src/scroll_resample.rs | Both intents, see "Wheel notches" below. |
| docs/scripting.md | Upstream's paragraph (pointer lock, dx/dy), with the fork's `on_key_up(key, code)`. |

### Wheel notches (the one real design collision)

- Upstream `2853eecc` (#1537): on macOS a notch moves whole on the next refresh, as AppKit does. Windows and Linux keep the exponential ease, with spin handling. The macOS default is set by `set_wheel_eases(cfg!(not(macos)))`.
- Fork `771400b9`: a notch glides as Chrome's does (`wheel_glide.rs`), and `Ui::set_wheel_glides(false)` / `ui.window.smooth_scrolling:set(false)` turns it off.
- Merged:
  - Upstream's resampler is kept whole (trackpad changes, spins, whole notches, all its tests).
  - `ScrollResampler::set_wheel_glides(bool)` adds the fork's Chrome glide as a mode.
  - application.rs sets the mode at each notch from `Ui::wheel_glides()` and starts the resampler with `set_wheel_eases(false)`. So the default (`wheel_glides()` true) glides on every platform, and smooth_scrolling false moves each notch whole on the next refresh.
  - Upstream's exponential ease is no longer reached at runtime; only its tests use it.
- This changes upstream's macOS default from whole notches to glide, which is the fork's stated intent. changelog.d/wheel-glide.md says so.
- Revert point if the owner prefers upstream's AppKit default: the per-notch `set_wheel_glides` call in application.rs, plus `Ui::set_wheel_glides(false)` in the app.

## Fork commits: status

**Survive as is or with mechanical adaptation (fork-only features, all present on HEAD):**
- eac1fcf2 caret from shaped line heights. widgets.rs auto-merged; zgx editor tests pass.
- 9542cc62, 734835b6 WebView scroll chain (`set_scroll_chain`, `web:scroll_chain`). web_view.rs, webkit.rs and node.rs auto-merged.
- 94ed19e5 popover keep_focus.
- ac614917 text colour unfocused.
- 8d12a657 text area chips.
- 499991cd GPU view (`ScriptHost::gpu_view`, `ui.gpu_view`).
- 2102cb93 module top level.
- ac58686d, adb5b546 password field placeholder and masked trees.
- e9257c97, cda02c15 isolated page scripts.
- f830e35c, c673dde2 terminal selection.
- e9cb8df3 navigation decisions.
- 5d7940cd icon-only span (adapted onto upstream's `room_after`).
- 5560a7e1 Ctrl+N/P menus.
- 215a5aec hidden commands.
- add005fe on_key_up code.
- d0d85186 caret_rect (its type added after the merge).
- e35e2c66 driver type.
- 589fca01 zoom steps test (macOS only, not run here).
- 98ef40eb layer covers.
- e2f53607 covered/overlaid/last_move.
- e75892b8 swipe follow (adapted to upstream's clock and hit testing).
- 58fe18b3 scene jump repaint (re-applied on upstream's scene.rs).

All 76 `pub fn`/`struct`/`enum`/`const`/`type` lines the fork added still exist on HEAD. The one exception is the `double_click(&Arc<Window>)` signature, which went back to upstream's `&Window`.

**Adapted (both sides kept):**
- 771400b9 wheel glide (see above).
- a5a27cc0 zoom outside handler: kept for `set_maximized` only; upstream's covers the title bar double click.

**Superseded by upstream (taken upstream's):**
- a444d4ca collector 125%. Replaced by `ScriptHost::large_heap_goal`; the zeron app already calls `.large_heap_goal(150)`.
- 9e60b467 Metal queue at rest. Replaced by upstream 5745e306, which gives the queue back 10 s after the idle trim instead of at the trim.
- 61b0c2bf window at rest. Replaced by 326f1f28 and later commits; the atlas trim delay is back to 30 s.
- ce91055f, 79be322a looping layers. Replaced by e9f6a741 and the disagreement logging.
- 21f8fa29, bebc9b34 accessibility (84c573b3).
- 6a84e2ac, 69eac498, 009138d5, b5713461, 026b0939, 6251f3f9, 8fcbfb87, fe3effc9 long lists, folded values and list keys (upstream's later forms: `weaken_cache`, `values_filed`, `items()`, `estimate`).
- b78bfc32, b4c09c40, 32c69dac viewports, layout and taffy 0.9.2.
- 2e2334a3, 7714321b mesh.
- 24633113 app menu.
- 88ff58c0, 7646e862, 0d76897c, de5205be, fc4fe100, a7146971 baked loops.
- 3de58685 watched scripts.

## Tests (Linux container, Xvfb :98 for zgx-desktop)

All runs after the merge, on HEAD or on the merge commit plus the two follow-ups:

| Crate / target | Result |
|---|---|
| zgx (all targets) | 1642 passed, 0 failed, 2 ignored |
| zgx-script `--features inspect,i18n,scene3d --lib --tests` | 1389 passed, 0 failed, 10 ignored |
| zgx-desktop `--features mimalloc,terminal,webkitgtk --lib --tests` (DISPLAY=:98) | 370 passed, 0 failed, 5 ignored |
| zgx-terminal, zgx-3d | 149 passed, 0 failed |
| zgx `--test scene_jump_damage` (after the rustfmt commit) | 5 passed |
| zgx-run `--test inspect` | 19 passed |

- The only red found was `tooling::types::engine_objects_methods_and_fields_are_typed` (untyped `caret_rect`). It came from the fork (d0d85186), not the merge, and `63ef9a86` fixed it.
- Not run:
  - zgx-gpu tests: identical to upstream; GPU-bound.
  - macOS-only harness tests (zoom_steps, menu_services).
  - Examples: the first full zgx-script run ran out of shared disk. Test binaries were about 400 MB each, the target reached 25 GB, and the hot_reload example link died with a Bus error. The runs above were rebuilt with `CARGO_PROFILE_DEV_DEBUG=0`, without examples, and test binaries were deleted between crates.
- `cargo check` passed with no warnings for zgx `--tests`, zgx-script (inspect,i18n,scene3d) `--tests`, zgx-desktop (mimalloc,terminal,webkitgtk) `--tests --examples`, and zgx-gpu/zgx-terminal/zgx-run/zgx-3d `--tests`.
- Cargo.lock needed no change.

## Runner

`CARGO_TARGET_DIR=/opt/zgxcli-target cargo install --locked --path crates/zgx-script --bin zgx --features inspect,i18n --root /opt/zgxcli -j3` from HEAD `cd9e7b75` finished in 6m33s. `/opt/zgxcli/bin/zgx` (24.8 MB) runs; it has no `--version` flag and prints its usage text. `/opt/zgxcli-target` and `/opt/zgx/target` were removed afterwards.

## What apps/zgx (zeron) will meet

Fork APIs the app uses are all still there: `zgx::gpu_view::GpuView`, `ScriptHost::gpu_view`, `ScriptHost::large_heap_goal`, `WebView::set_scroll_chain`, chips, keep_focus, on_swipe, isolated pages, `decide_navigation`, `Ui::set_wheel_glides`.

Changes it may notice:
- **Wheel:** on macOS, notches now glide by default where upstream v0.3.2 moves them whole. `ui.window.smooth_scrolling:set(false)` or `Ui::set_wheel_glides(false)` gives upstream's AppKit behaviour (whole on the next refresh). This now applies on Windows and Linux as well, where it used to bypass the resampler. Upstream's notch distance on macOS (10 points a line, 30 a notch) applies.
- **Collector:** the fork's unconditional 125% goal is gone. Only `large_heap_goal` remains, and it applies above 32 MB of heap. The app's `.large_heap_goal(150)` keeps working.
- **Idle:** the atlas trim is back to 30 s past rest (it was 6 s on the fork). Metal's queue is given back 10 s after the trim instead of at it.
- **Upstream API shifts seen in the diff:**
  - `Ui::advance_interactions` takes `&self` (was `&mut self`).
  - `ScrollResampler::sample` takes a refresh interval (internal to zgx-desktop).
  - `TaskRunner`'s field is `pub(crate)`.
  - `compose` re-exports grew: `TooltipTiming`, `set_tooltip_timing`, `measured_rows_watched` and others.
  - Many `Ui` methods are reached through `&Ui`, so callers holding `let mut ui` get unused-mut warnings.
  - grep found no use of these in apps/zgx/src.
- **Luau surface additions from upstream** that the app's types will see: `ui.list` `estimate` (needs `key` and `data`), `el:lock_pointer`/`unlock_pointer`/`on_pointer_lock`, span icon `bg`/`pad`/`radius`, `ui.image` `host:` surfaces (macOS `ScriptHost::surface`), the scrollbar style options, paging scroll views, and `on_visible` margins. Test runner: `app:wheel(target, { dx, dy, mouse, shift })` beside the fork's `app:scroll(target, dy, dx)`.

The branch stays unmerged into `zeron-fork` and unpushed; `zeron-fork` is unchanged at `eac1fcf2a`.
