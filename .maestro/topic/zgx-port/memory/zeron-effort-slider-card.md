---
name: zeron-effort-slider-card
description: "zeron-fork composer model picker: the Reasoning + speed rows are one effort card (synara ComposerEffortSliderCard port), merged to local main 9855a1f8 on 2026-09-22, not pushed; manual-drive EffortTween + CubicBezier::eval_unclamped for the overshoot snap; per-stop commits during drag are safe because setChatConfig is a full-config LWW write"
metadata: 
  node_type: memory
  type: project
  originSessionId: e2a4395c-6b98-4f25-8691-33c0f52aaeeb
  modified: 2026-09-22T01:26:10.900Z
---

Built 2026-09-22 on `feat/effort-slider` (92fc769b), merged to local main as 9855a1f8 the same day (not
pushed; worktree removed, branch kept; maestro card w66 done), from the HTML reference
`docs/research/composer-effort-slider/demo.html` (untracked) that Reina approved.

- Design: `setting_groups()` keeps `ModelSetting::Reasoning` as the FIRST trait row (so every
  `model_rows_len + ix` keyboard index stays valid) but `render_traits_sections` renders it as
  `render_effort_card`. The bolt owns the model's speed select via `SPEED_TOGGLES`: Claude
  `fastMode` off/on OR Codex `serviceTier` Standard/Fast (synara maps Codex fast mode to service
  tier `fast`/`default` too), only when the select has exactly those two choices; a 3-tier list
  (Flex, Ultra Fast) and ladderless models keep the row. Reina's first review caught that GPT
  models showed a Service Tier row instead of the bolt.
- Keyboard: ←/→ on the card row call `step_effort`; Enter opens nothing there. Tests that used
  `open_setting(ModelSetting::Reasoning)` had to move to option rows.
- Animation: gpui `with_animation` asserts delta in [0,1], so an overshooting bezier
  (0.22,1.1,0.36,1) cannot be a gpui easing. Use the shell `WidthTween` pattern instead
  (`EffortTween { from, to, started }`, evaluated in render with
  `motion::SNAP.curve.eval_unclamped`, frames kept alive with `window.request_animation_frame()`
  from `Pickers::render`). `.left(gpui::relative(p))` + `.ml(px(-14))` positions an absolute child
  by fraction of its parent, which makes the thumb/fill/marks resolution-independent.
- Drag: the track's `on_mouse_down` picks the nearest stop; while `effort_dragging` the canvas
  paint registers window-wide `MouseMoveEvent`/`MouseUpEvent` hooks (the submenu-corridor
  pattern). Keep `on_mouse_up` + `on_mouse_up_out` on the track too: a fast click can release
  before the frame that arms the hooks. `dismiss()` clears the drag/tween state.
- Committing on every stop crossed during a drag is safe: `update_chat_config` stamps the row
  synchronously and the mutate is a full-config `setChatConfig` LWW write with no cleanup, so a
  dropped in-flight task loses nothing the last write does not carry. `reset_effort` still folds
  reasoning + fastMode into ONE `update_chat_config` call (two calls back to back drop the first).
- Mock catalog `mock-fable-5` has a 4-stop ladder and no options: enough for a dev-bundle proof
  of the slider, not of the bolt; the Codex tab's static catalog (no CLI run needed on a new
  chat) shows the bolt. Helper binaries: `/tmp/zeron-tools/{winid,winbounds,cgdrag,cgdisplays}`.
- Never hand Reina a bundle launched with `ZERON_MOTION_SCALE=10`: she tried Dev 19 while the
  knob was on and reported the snap as slow. Relaunch without the knob before handing over.
- Front-app guard by NAME is not enough: `lsappinfo` reports every Zeron instance as "Zeron";
  compare the front pid with the bundle's pid before any CGEvent click.

**Why:** the first pass rebuilt the whole slider DOM on every change in the HTML demo and lost the
transition and pressed state; the Rust port keeps the same shape (state survives, only values move).

**How to apply:** any further stepped/animated control in the picker should reuse `EffortTween`
and the render-tail raf, not `with_animation`. See [[zeron-fork-worktree-and-dev-bundle]] and
[[zeron-fork-fmt-and-test-gotchas]].
