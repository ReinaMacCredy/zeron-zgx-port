# What's New visuals in zgx: report

Brief: `whats-new-visuals-brief.md`. Written as the work goes.

## Scope

The dialog can show 0.2.132's entry (0.2.137's is hidden until the version bump). Its visuals:
`answer-pill-hero` (card hero), `answer-pill`, `keep-awake` (features), `compaction-morph`,
`swipe-dot`, `tab-drag` (improvements). gpui source: `crates/ui/src/shell/intros.rs`,
`crates/ui/src/shell/intros/release.rs`, framed in `crates/ui/src/shell/whats_new.rs`.

## Plan

- Data: `apps/zgx/src/whats_new.rs` passes `hero_visual`, each feature's `visual`, and
  improvements as `{ text, visual }`.
- Registry: `apps/zgx/ui/screens/shell/whats_new_visuals/` keyed by the toml's visual id
  (period, rest, build); a missing id keeps the gradient.
- Clock: one per surface (dialog, card), a capped timer started and stopped by the dialog's
  open state and the card's show predicate, each visual's `t = clock % period`; reduced motion
  gives `rest`.

## Progress

(filled in below)

### Slice 1: data, registry, clocks, five visuals

- `apps/zgx/src/whats_new.rs`: `hero_visual`, feature `visual`, improvements as `{ text, visual }`;
  its test `the_scripts_read_the_released_entries_newest_first` now asserts all three.
- `apps/zgx/ui/screens/shell/whats_new_visuals/`: `init.luau` (registry by toml id, `clock`,
  `Stage`, `Frame`), `kit.luau` (gpui's cubic beziers with eval's clamp, `ramp`, `lerp`, text
  helpers, gpui's tree spinner: faint ring plus a rotating quarter arc, 900 ms a turn),
  `answer_pill.luau` (card and hero variants), `keep_awake.luau`, `compaction_morph.luau`,
  `swipe_dot.luau`, `tab_drag.luau`.
- `whats_new.luau`: a feature with a registered visual gets a 172 frame where the gradient was
  (visual, then image, then gradient); an improvement with one gets a 104 frame indented 12 under
  its line; the card's hero is 96 tall with the visual, a 40 pt bottom fade and the shine (the
  76 gradient with its version when the entry has no registered hero visual).
- Clocks: `whats_new_dialog_clock` runs while the dialog is open on Highlights with an entry that
  has a visual; `whats_new_card_clock` while the card shows with a hero visual. A 60 fps capped
  `anime.createTimer` writes elapsed ms; it is cancelled when the predicate goes false (the modal
  keeps its content mounted after close, so mount/cleanup could not be the switch). Reduced
  motion: no timer, each visual at gpui's `rest`.
- Tokens: `zeron.whats_new.*` in `ds/tokens.luau`. Icon: `lucide-shield` added (svg, generated
  line, `Name` union).
- Found, not fixed: at HEAD `ds/icon_svgs.luau`'s `tasks` entry (448d4c046, hand-edited) no longer
  matches `assets/icons/ui/tasks.svg`, so `tools/icon_svgs.py` reverts it; I added the shield line
  by hand to keep 448d4c046's icon.
- UI tests (release_motion.test.luau): every registered id draws in the dialog and the card hero,
  an unknown id doesn't; the card clock stops when the dialog opens, the dialog clock runs while
  open and stops after Escape; reduced motion runs no clock and holds `rest` (keep-awake reads
  "Working 43s", answer-pill shows the question).

### Proof and fixes after the first Dev 74 look

- Fixed from the captures: text sizes are fixed points, not the font tokens (Dev 74 has
  uiFontSize 18, which scaled the token-sized text inside a fixed frame); the working tone is
  gpui's #2b7fff (`zeron.whats_new.working`, from `zeron.tab.working`) and done #00bc7d, not
  zgx's grey status ink; gpui's raised card and split-card fills are per theme in
  `zeron-dark.json` / `zeron-light.json` (`zeron.whats_new.raised`, `.split.*`) since the
  template tints `popover.bg`; the tab-drag thumb lets its title run past its edge, as gpui's.
- `ui/templates/zeron-v2/ds/tokens.luau` carries the same token group (blessed:
  `zeron_v2_is_in_step_with_the_default`).
- Captures: `.maestro/topic/zgx-port/shots/whats-new-visuals/` (gpui Dev 77 left, zgx Beta Dev 74
  right, both mock, dead edge, never signed in). Per visual: `<id>-<theme>-rest.png` (both apps
  with reduced motion: exact `rest`), and two mid-motion moments per theme
  (`<id>-<theme>-t<seconds>.png`): zgx snapped live with its dialog clock read around each
  snapshot (about 50-90 ms apart), gpui stepped to the same t with `clock pause`/`advance`.
  `answer-pill-hero-<theme>-rest.png` for the card. Contact sheets: `contact-sheet-dark.png`,
  `contact-sheet-light.png`. Raw frames in `raw/` (unused bursts in `raw/unused/`).
- Idle: Dev 74 `frames since=<mark>`: dialog open 60 fps (16.67 ms median, ~1.5 ms work);
  dialog closed 0 frames in 3 s; card shown 60 fps; card dismissed 0 frames in 3 s.

### After the review

- Card clock gated on the hero being in view (`on_visible` -> `whats_new_card_in_view`): with the
  sidebar folded it had kept writing state at 60 fps (card box 0x0). Now: folded 0 frames in 3 s,
  unfolded it runs, folded again it stops. The UI test folds and unfolds the sidebar; it failed on
  the old code (clock 1016 -> 1516 while folded) and passes now.
- Layout warnings seen in `errors` while the visuals ran (tab drag's narrowing column overflowing
  its clip, the swipe page 1 pt past its card, the compaction chevron's 0-wide box): fixed; four
  rounds of scroll-and-snapshot across all five plus a tab-drag burst leave `errors` at "none".
- Runtime design lint: the strict-mode UI test log has no finding from `screens/shell/whats_new*`;
  no host toast on Dev 74 with the dialog open.
- Host tests, `cargo test --no-fail-fast` in apps/zgx: reds are `fit_tests::a_window_resize_moves_everything_one_way`,
  `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`,
  `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`
  (all on the brief's known list; the leftovers ones name main.rs, composer_mentions.luau and
  transcript.luau, not my files), plus one extra not on the list:
  `the_design_system_s_icons_are_its_assets_inlined` ("tasks.svg isn't inlined as it is"),
  from 448d4c046 hand-editing icon_svgs.luau's `tasks` entry without `tasks.svg`. Not mine; left for
  its owner. `zeron_v2_is_in_step_with_the_default` failed on my tokens change and passes after
  bringing the group into v2's tokens and blessing. `design_lint`, `reload` (other tests), etc. pass.
- Dev hot reload in this checkout often times out (full reloads, "script exceeded its time budget")
  and once left the What's New modal unshown with its open state true; I relaunched Dev 74 instead
  of trusting reloads. Not from this change (a dev-only path), noted only.
- Dev state: Dev 74's settings are back as found (seen 0.2.132, reduce motion on, pause in background
  on, dark). `target/macos-dev77` (gpui Dev 77, mock, dead edge) is left in place with reduceMotion on
  and seen 0.2.131; both Devs are quit.

## Result

Commits on local main, not pushed: `1ae07db42` (the visuals), `ea24e09e8` (card clock only while
in view), `945477918` (no layout warnings while moving). The running app carries the old code until
Reina rebuilds.

Ported (all 0.2.132 visuals): `answer-pill`, `answer-pill-hero`, `keep-awake`,
`compaction-morph`, `swipe-dot`, `tab-drag`. None was inexpressible in zgx.

Differences from gpui, deliberate:
- The dialog keeps zgx's layout: a feature's visual sits where its gradient was (above the title),
  gpui puts it after the description. The card keeps zgx's body (title and description), gpui's
  shows "New · v…" and the count; only the hero is gpui's.
- The keep-awake switch is zgx's switch look (40x24), inert, not gpui's 44.8x28.8 switch.
- Accent is the zgx theme's (pink on Dev 74's preset).
- Text is fixed size (gpui's ui_rems would scale with the UI font, and overflow the fixed frame).
- gpui paints a later absolute box's text over an earlier one's fill (tab-drag's "Fix login
  redirect" over the left split card); zgx paints in order, so the card covers it.
- The hero's mid-motion moments were not paired (gpui's card clock starts at boot, which the
  driver can't step); the hero is paired at rest in both themes.
- "Working 43s" uses `$font.mono`, which on Dev 74 renders closer to proportional than gpui's mono.

Checks: `zgx test ui` 1542 passed, 0 failed at 1ae07db42 (main 1540 + 2 new); the What's New
tests pass again after each later commit; `zgx lint ui` 0 errors, 10 warnings (the same 10 as
before, none in my files); `zgx check` clean on my files; host tests as listed above. Devs quit by pid.
