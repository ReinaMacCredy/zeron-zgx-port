# U18 report: 2d model picker and the locked effort slider

## Paused

Paused 2026-11-07 on the coordinator's word: Reina is leaving with the Mac. A fresh delegate takes over and this section is everything it gets. Nothing is committed. No real model turn was run: none.

### State of the live tree

- `apps/zgx/ui`: untouched. No U18 file has been installed. It matches HEAD `ccb1b90ee`, so Reina's windows load no half-applied change.
- `apps/zgx/src/chat.rs`: edited in place, uncommitted (`git diff` saved as `u18-wip/chat-rs.patch`, 220 lines). Every change adds to the host and reads as absent to the current UI. `apps/zgx/target/release/zeron-zgx` was built with it. What it does:
  - `listed_models` sets `isNew` from the mock's `newIds`.
  - New `tabs_of(listed, by, errors, done)` publishes `catalog.tabs`, one per harness: `id, label, mark, icon, state` (`ready|loading|error`) and `error`.
  - New `mock_catalog()` reads `ZERON_ZGX_MOCK_CATALOG` (JSON: `harnesses`, `models` by agent, `errors` by agent, `newIds`). It is only read with `ZERON_ZGX_MOCK=1` and is merged in `load_catalog`.
  - `Chats.model_errors: RefCell<HashMap<String,String>>`, and `catalog_of(..., errors)` takes it.
  - `model_value` adds `description` and `new`. The start effort falls back to `levels.first()`.
  - The send path's switch note is now `provider_note(from,to)`, "Provider changed from X to Y." with a hint, replacing "Switched to".
  - `configure` passes `args.note` / `note_hint` into the Mutate `note {text,hint}`. An old UI never sends it.
  - No new host action or stream was added, so there is no `no host action named ...` risk yet.
- `git status --short` at pause: ` M apps/zgx/src/chat.rs`, plus `.omo/`, `.openidea/` and `skills/`, which are not ours and must not be touched.

### Where the work is

`S=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad`. It sits under `/private/tmp`, which macOS empties on reboot, so a durable copy is in `.maestro/topic/zgx-port/u18-wip/`.

- `$S/u18/tree/ui`: the scratch copy of `apps/zgx/ui` with all U18 UI work (23 MB). It sits under `tree/` because `zgx test ui` needs the `tree/ui` layout. Run tests from `$S/u18/tree`. `$S/u18/tree/tools/i18n.py` is a copy of the i18n tool.
- `u18-wip/ui-scratch-vs-head.patch`: `diff -ruN apps/zgx/ui $S/u18/tree/ui`, 23 files.
  - To rebuild scratch if `/private/tmp` is gone: copy `apps/zgx/ui` to `<new>/tree/ui`, then run `patch -p2` from inside `<new>/tree/ui`. The `+++` lines read `tree/ui/<path>`, so read them first.
  - `u18-wip/pending_edits.py` holds the last batch of edits. It is already applied to scratch and in the patch, so do not run it again.
- `u18-wip/`: copies of the helper scripts. Their paths point at `$S/u18`, so fix `S=` if you move them.
  - `check.sh "<test name substring>"` runs one test.
  - `fullscratch.sh` runs the full `zgx test ui` on scratch and writes `full.log`.
  - `build.sh` does the host release build.
  - `launch.sh <ui dir> [env]` starts Dev 64 on mock: engine port 49864, data `target/zgx-dev64`, dead edge `127.0.0.1:9`.
  - `re.sh` quits Dev 64 and relaunches it on scratch UI with `catalog.json`.
  - `z.sh` runs `zeron app` against "Zeron Beta Dev 64". `g.sh` does the same against gpui "Zeron Dev 72".
  - `lib.py` (zgx) and `g.py` / `gl.py` (gpui) are the drivers. Shots are saved as `u18-*` and `u18-g-*`.
  - `lg.sh` launches gpui Dev 72.
  - `keys.py <tag>` is the keystroke bench at 1, 500 and 5,000 characters.
  - `catalog.json`: the 200-row mock with 203 models. Harnesses: claude-code, codex, cursor, opencode, antigravity, pi, hermes, devin, muse and grok; `fx` errors with "Not signed in to Fx"; `agent` has no models. `newIds` are gpt-6-sol and sonnet-5.
  - `frag.json`: `{}`, for `i18n.py merge`.
  - `t1,t2,t4,t5.py`: Dev drive scripts.
- Shots: 21 files in `.maestro/topic/zgx-port/shots/u18-*` are drive shots from earlier scratch builds. Only `u18-g-panel-dark.png` (gpui compact panel) and `u18-t5-dialog-dark.png` are reference-quality. Retake all final shots.

### What the scratch tree holds, by file

- `ds/effort_slider.luau`: rewritten to the lock (DECISIONS "2026-11-06, effort slider in U18").
  - Constants: H 36, rail 28 full round, thumb 44x32 fixed, `PAST=14`, `FPS=12`, Fast `to` +.12, `wander` +.1, drift x2.5, halo breath 925 ms.
  - Geometry: `spot(f)=22+floor(f*(W-44)+.5)`, fill to `min(W,x+14)`, ramp ends at `max(1,x-22)`.
  - The fill is keyed by presence and crossfades in 220 ms; the settle is 140 ms `out(3)`. Ticks are 2x6. The press layer is a 120 ms tween. The halo shares the field's 12 fps cadence.
  - Props: `value, levels, on_change, fast, live, highlighted, plain, none, label, keys`.
  - Design lint warning at :633, `shadow = { … }` hard-coded for the halo: move it to a token or name it.
- `ds/dropdown.luau`: the old folding machinery is removed.
  - New props: `take, on_key, rank, row_h, view, list_full, query, offset, highlight, row_note, ghost, no_mark_icon, content_opacity, close_with`.
  - Item `inert` and `tip`. Empty `action` and `skeleton`.
  - The list settles only when the query or the row count changes, so a star keeps the scroll.
- `ds/model_picker.luau`: full rewrite to gpui's `pickers.rs` / `pickers/compact.rs`.
  - Compact panel, 256 wide: header 48/36, the effort over the model, bolt 32, layout toggle, slider, account row, context card, option rows.
  - Compact list: back plus a group strip, search, rows 32+2.
  - Full layout, 304 wide: tabs, search, list, then a tray with the effort card, context and options.
  - Persists `model_favorites`, `model_picker_compact` (default true), `model_last_used` and `model_last_effort`.
  - Keys: ⌘⇧F stars; ↑↓, Enter/Space, Tab, ←→/Home/End, `f` for Fast; a typed character seeds the search; ⌘1-9 picks; Esc goes from the list back to the panel.
  - The chip shows the default on a model-null chat, as gpui does. It has a trail (Fast bolt with a 700 ms mount sheen, usage ring), a loading ghost and a 200 ms reveal.
  - Also: NEW badge, star tooltips, the Cursor Effort option drawn as a slider, and the context card using gpui's HEADROOM 33000 and threshold maths.
- `screens/chat/model_switch.luau` (new): `has_history`, the gpui wording for the provider and model switch prompts, and `M.use(key,{current,history,land}) -> take, dialog` (`#model-switch`, `-yes`, `-no`; keys 1/Enter, 2, Esc).
- `screens/chat/composer.luau` and `screens/chat/lane_tab.luau`:
  - A pick lands on the chat at once through `configure`, with the switch note. The old draft-held `picks` path is removed from these.
  - A chat with history asks first.
  - Sending passes model, effort and harness only while the session model is nil.
  - `close_picker` closes the panel after a dialog answer.
- `screens/chat/shared.luau`: adds `same_pick` and `resolve_model`. `M.picks` is still present because the v2 copy `templates/zeron-v2/screens/chat/lane_tab.luau:290` still uses its own `picks()`.
- `ds/composer.luau`: chip props `model_committed, model_take, model_looking, model_retry, context_tokens, model_close`. Focus returns to the draft when the picker closes, by `ui.after 0` on the falling edge.
- `ds/tokens.luau` (and its v2 copy): new `slider` token block. `ds/themes/zeron-light.json`: slider tint .3 and ring .45 in light. That is deliberately deeper than the locked .14/.3 for contrast; name it in the report.
- Locales: new `ds.model_picker.*` keys and `chat.composer.switch.*`, in `en.json`, `zh-Hans.json` and the regenerated `ds/locale_en.luau`. The `spend` reformat by `i18n.py merge` is undone in both JSONs (checked: no `spend` lines in the diff).
- Fixtures and tests:
  - `picker_fixture.luau` and `lanes_fixture.luau` (a `configure` stub).
  - Changed: `chat_actions`, `chat_in_place`, `lanes_in_place`, `session_tabs`, `model_picker_in_place` and `model_picker_motion`.
  - New: `tests/model_picker_keys.test.luau`.

### Decisions taken, and why

- Picks land on the chat at once (brief habit 1) instead of being held in the draft. That is why the `picks` store is going away. A chat with history asks first, as gpui's `needs_switch_warning` does.
- Page swap: gpui resizes the panel with a RESIZE animation. Here the popup is a real window, so it takes its size in one step and the content fades in over 200 ms. Name this difference in the report.
- The compact layout is the default, as in gpui. Stars stay per-store in zgx. gpui keeps them in `composer-defaults` in its data dir and they are not carried over.

### Measures so far

| | Baseline HEAD `ccb1b90ee` | U18 scratch on Dev 64 |
|---|---|---|
| Closed, 10 s | 0 frames, load 44 | not remeasured |
| Open at rest | 119 frames / 10 s; script 2733 us; frame p50/p95/max 950/2718/3756 us; load 36 | 57 frames / 5 s (84.85 ms), work 1.10/3.06/4.41 ms |
| Open at rest, Fast on | n/a | 58 frames / 5 s; the halo shares the 12 fps tick |
| After close, 10 s | 0 frames | not remeasured |

- The U18 open-at-rest rate is the locked 12 fps rule.
- Baseline keystrokes, load 25.3:
  - 1 character: 22 frames, script p50/p90/total 16/613/11687 us, frame 4880/9708/10582.
  - 500 characters: 8 frames, script 634/1006/4570, frame 6816/7820/7820.
  - 5,000 characters (load 23.7): 8 frames, script 1101/1231/7051, frame 6436/9703/9703.
- Final-tree keystroke, 200-row first frame, max frame and filter per keystroke: not yet measured.

### Rows

- Pressed on Dev 64, on scratch:
  - The chip reads "Mock 1 Medium" on a model-null chat; `Choose…` is gone.
  - Picking Opus lands `claude-code/opus-5-5`.
  - ←→, End and Home work; `f` toggles Fast (`fastMode:on`) and the chip shows the bolt.
  - Tab browses.
  - The compact panel matches gpui's crop (`u18-g-panel-dark.png`).
  - Evidence layer: running Dev, before the last edits.
- Done in code, not yet proven: everything listed under "What the scratch tree holds".
- Left so far, with reasons to confirm or redo:
  - Provider instances (`ListProviderInstances`, per-instance `ListModels`, `instanceId`): not started.
  - Hover config card: not started.
  - Option-row hover intent: partial.
  - Title-mode pickers: in the settings region.
  - Previous-harness mark stack: `ds/sidebar.luau` is excluded.
  - Task/Supervisor rows: no Tasks in this port.
  - "Other pickers" rows: U15 seems to have done most (`access_only`, `tip`, `search_refs`, `detached`). Verify each.
  - New-model notice toast: `announce` is still false.
  - Carried setting `compactModelPicker` -> `ds%2Fmodel_picker.luau%3A%3Amodel_picker_compact.json` in `src/carried_settings.rs`: not added.
- Checklist verdict cells: not yet updated. The sections are at `SURFACE-CHECKLIST.md` lines 2223, 2320, 2338 and 2393.

### Last full `zgx test ui` on scratch

Result: 1136 passed, 12 failed. The run came before `pending_edits.py`, so it predates `close_with` and the trail wrap. Of the 12, 2 are on the known red list: `a settings link`, `About says`. The other 10:

1. `chat_actions:145` (pick with history asks first) and `chat_in_place:267` (no agents): `role:option "GPT"` is not found. The likely cause is that the fixture label is `GPT-5.5` (`chat_fixture.luau:1559`, the `catalog_grows` step), or that the picker is not on the list page. This is unverified.
2. `composer_place:185`: needed the empty trail to take no gap. The trail is now wrapped in `ui.show`; rerun.
3. `model_picker_in_place:180`, Devin `304x292` against an expected `304x367`. `test_picker_committed=true` is now set before opening; rerun. While it failed it left the compact state unrestored. That probably caused both `model_picker_motion` failures in the full run (`role:dialog matches 2 nodes`); both pass alone.
4. `model_picker_keys`:
   - :38 expects "high" but gets "medium": opus keeps medium, so press End first or expect medium.
   - :67: the `shows(app,"search")` locator is wrong; use `role:textbox "Search"`.
   - :120 and the ⌘3 line: key names are `cmd+shift+f` and `cmd+3`, now fixed.
   - :146: the ranking assert needs rechecking against the fixture's descriptions.

### Traps hit

- `ui.use_state` works only inside `ui.component`. Use `ui.state(key)` elsewhere: `model_switch.use`, plain `Composer`.
- `gradient` needs literal colours (`ui.theme.get`).
- A `bg` function cannot evaluate `alpha(...)`; a token can, e.g. `"alpha({accent}, 0.16)"`.
- `shadow` takes a token or a table, not a literal string.
- States carried through a computed list in `ui.each` arrive as numbers. Key a map instead (`ask_of(key)`).
- A closed `ds.Dialog` stays in the tree, hidden. Check visibility, not presence.
- Driver key names are `cmd+shift+f`, not `cmd-shift-f`.
- Hot reload on a store with about 1,250 chats hit `script exceeded its time budget` at `ds/sidebar.luau:2706`, and the sidebar collapsed. Relaunch with `re.sh`. This is an incidental finding and was not fixed.
- Dev 64 chats beginning `z-a…` were given claude-code/opus config by picks. Never press Enter on them. Read a chat's harness first and send only on `mock` chats.
- `check.sh` filters by substring, not regex. "0 passed" means the filter matched nothing.
- `tools/i18n.py merge` reformats `"spend"` in both locale JSONs. Undo it each time.

### Next, in order

1. Run `fullscratch.sh` on scratch and fix the remaining failures above.
2. Give the v2 copies the same change, `templates/zeron-v2/screens/chat/composer.luau` and `lane_tab.luau`; tokens are already done. Then remove `M.picks` from `shared.luau`.
3. Add `compactModelPicker` to `src/carried_settings.rs`, then the new-model notice. Decide whether a Rust test for `tabs_of`, `description` and `new` is warranted, and run the existing catalog tests, e.g. `a_models_options_reach_the_picker_but_fast_is_its_own`.
4. Prove the remaining rows on Dev 64 and gpui Dev 72 (`lg.sh`, mock chats only):
   - Chip glide, the composer not jumping: width over frames.
   - Retry and skeleton on the `fx` tab.
   - Side chat and narrow split pane.
   - The divider note.
   - Focus return, and that it does not steal a click outside that lands on another field.
5. Install in dependency order, by temp file and `mv`, after checking `git status --short`:
   1. Tokens, the theme and locales.
   2. `effort_slider`, `dropdown` and `model_picker` together.
   3. `shared` and `model_switch`.
   4. `composer`, `ds/composer` and `lane_tab`.
   5. Fixtures and tests.
   Then read `zeron app errors` on Dev 60 and 61, read only.
6. Shots side by side with gpui, both themes, with art and without, colours sampled with `popcap`. Then:
   - Motion frame by frame: 140 ms settle, 220 ms crossfade, the halo.
   - Performance: 200 rows, first frame and filter per keystroke; closed 0, reduced motion, no watch after close.
   - Keystroke at 1, 500 and 5,000 characters with load.
   - Falsifications: break, see the check fail, restore.
7. Upstream table:
   - #1237: keys taken; the "could not be had" wording was done by U15b.
   - #1164: part, the usage ring.
   - Still to view and classify: 1254, 1225, 1223, 1185, 1182, 1150.
8. Update the checklist verdict cells.
9. Run the full `zgx test ui` alone, then `cargo test --no-fail-fast --tests` from `apps/zgx`, then last `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`.
10. Write the full report.

### Running state and folders left

- Dev 64 and its engine are quit, and gpui Dev 72's engine (pid 20351) was stopped. `pgrep` shows no process from `target/zgx-dev64` or `target/macos-dev72`.
- Folders left:
  - `target/zgx-dev64`: the Dev 64 store, seeded mock chats and the catalog knob.
  - `target/macos-dev72`: the gpui reference bundle.
  - `$S/u18`: scratch.
  - `.maestro/topic/zgx-port/u18-wip/`: the durable copy.
