# U27c report: Zeron's built-in plugins, nine, all on

Base: HEAD `e08a301` on `zgx-port-cloud-138`. Cloud, Linux. Working tree only: nothing committed or pushed, no zgx fork change, no `crates/**` or `.maestro/bundle/**` edit. Mock only, no real model, no sign-in. The seven variables were unset for every test and launch. No rustfmt of `apps/zgx`.

Another agent (U27f) was editing the same tree throughout (`annotation_layer`, `lane_tab` and its v2 copy, `typing.luau`, `shell/init.luau` and its v2 copy, `chat_fixture.luau`, `shell_fixture.luau`, `lanes_fixture.luau`, annotation, side chat, split and keyboard tests, a few checklist rows). None of those files was touched here.

## What Reina gets

Settings → Plugins, Installed tab: Zeron's nine first, in the mockup's order and words (en and zh-Hans), each with a tile, "by Zeron", its one-line description, an outlined **Built-in** tag and a switch, all on in a fresh store. The trash button is there but disabled ("Usage is part of Zeron"), as for the engine's built-ins, so nothing can be uninstalled. Git, GitHub and Parallax scenes follow them, now also tagged Built-in; then everyone else's.

| Built-in | Words (en) | What off takes away |
|---|---|---|
| Review | A Review button in the chat's header; its findings in the chat | the header's Review button; a shown findings block stays readable without Fix / Fix all open (U27b's rule) |
| Usage | The Usage page and the limit ring on the rail | the rail's ring (and its limits watch), Settings → Usage, its palette entry and its search rows |
| Home widgets | The widget grid under New chat | nothing yet: zgx has no grid (stored, inert) |
| Keep awake | This computer doesn't sleep while an agent is working | the engine's `keepAwakeWhileWorking`, so the engine stops holding the Mac awake |
| Appshots | A shortcut that captures an app into the chat | Settings → Appshots, Shortcuts' Appshot row, its search rows, and the capture shortcut itself (the host is told `enabled = false`) |
| Predictions | Ghost text in the composer | the ghost text, General's Predictions section and its search row, and the host's prediction watch (so the engine predicts for no chat) |
| Browser annotate | Notes on a web page for the agent | the browser bar's Annotate toggle, ⌘⇧I (no key, does nothing), its palette entry and Shortcuts row; an annotation running stops |
| Device | The simulator and emulator panel | nothing yet: zgx has no device panel (stored, inert; U28) |
| Voice | The mic, to speak instead of typing | the composer's mic, in every composer (a lane's too) |

On brings everything back at once. No window reload happens (the Linux Dev's `reloads` counted none for a switch).

**Settings pages: hidden, not "Turned off in Plugins".** The feature's own page leaves the Settings list, the palette and the settings search while its built-in is off. A page open at that moment falls back to the first page. Fewer doors, and the Plugins row is the one place to turn it back on.

## How built-ins are made, and why

**One mechanism for all nine: a core list shown in the Plugins page's list, one key each, read by every door through `screens/plugins/builtins.luau` `on(id)`.** The engine's plugin system is not used for them, and U27b's `plugins-builtin/review/` package is removed. Review now reads the same module (`screens/chat/review.luau` `M.on()` → `Builtins.on("review")`).

Why not a built-in manifest per feature (U27b's route) for all nine:

1. **The engine forgets a built-in's off at every engine start.** `crates/engine/src/plugins/mod.rs` `scan_blocking` calls `prune_state` first, keeping only decisions whose folder is present. At start, `builtin_dir` is unset until an app sends `SetBuiltinPlugins`, and the engine rescans at once on its own. So the decision for `review` is pruned and saved away before zgx can say where the folder is.
   - Shown on engmini (`/tmp/cloud/u27c/prune/run.sh`, port 27907): `SetPluginOff review` gave `('review','off')`; after an engine restart and `SetBuiltinPlugins` again, it was `('review','on')`.
   - The same happens to Git, GitHub and Parallax scenes' off today (incidental, below).
2. **gpui's keys can't be carried into it.** `src/carried_settings.rs` writes `ui.persist` files before the scripts read them. An engine decision would need an RPC at launch.
3. **Each switch reloaded the window.** An engine plugin turning on or off changes what the host loads (`src/plugins/mod.rs` `apply` → `host.set_plugins` + `reload`), even for Review's one-line `init.luau`. The brief asks for no reload.
4. **A plugin VM each on the mount path.** Nine no-op entries would be nine script loads at startup.
5. **Order.** The engine and the host sort by name; the mockup's order needs a list of Zeron's anyway.

**The keys** (one per built-in):

| Built-in | Store key | Where |
|---|---|---|
| Review, Usage, Home widgets, Appshots, Predictions, Browser annotate, Device, Voice | `builtin_<id>` (`ui.persist`, default on) | the window's script state, `screens%2Fplugins%2Fbuiltins.luau%3A%3Abuiltin_<id>.json` |
| Keep awake | `keepAwakeWhileWorking` (default on when absent) | the engine's `ui-settings.json`, which the engine reads as it holds the Mac awake (`crates/engine/src/keep_awake.rs`); host `keep_awake.get` / `keep_awake.set` (src/settings.rs) |

**Settings table (gpui `ui-settings.json` → zgx)**, as the brief asks. `src/carried_settings.rs` is unchanged, because no gpui key means "this built-in is on":

| gpui key | Meaning in gpui | zgx | Carried? |
|---|---|---|---|
| `keepAwakeWhileWorking` (default true) | Settings → General → keep the Mac awake | **is** the Keep awake built-in's key, in place | no copy needed: zgx reads and writes the same file, so gpui and zgx show one value |
| `appshotsEnabled` (default false) | the Appshots shortcut listens | stays Appshots' own "Enable" switch, `appshots_enabled` | already carried (`carried_settings.rs` `appshots_enabled`); not the built-in's key, as its default is off and "all on" is the brief's |
| Predictions' `enabled` | the engine's `PredictionSettings` in harness-prefs, not `ui-settings.json` (default off) | stays General → Show predictions, the engine's | nothing to carry: zgx reads the engine's |
| `homeWidgets.*` | per-widget toggles | no grid in zgx | no |
| none for Usage, Review, Browser annotate, Device, Voice | | | |

**Cost on the mount path.** `builtins.luau` requires nothing at load. On first require (the rail, the composer, Settings' pages) it reads its eight `ui.persist` keys, one small file each, and runs two effects:
- Voice into the `builtins.voice` shared, which the design system's composer reads, since ds can't require app modules;
- Predictions to the host, only when off.

The rows, their words and Keep awake's host call wait for the Plugins page (`visits.once("plugins")` → `Builtins.load()`). Mount time was not measured separately on this Linux build.

## Changes

**UI**
- `ui/screens/plugins/builtins.luau` (new): `LIST`, `COMMANDS` (`panel.annotate` → `browser_annotate`), `on`, `command_on`, `set`, `load`.
- `ui/screens/plugins/page.luau`:
  - the nine as rows of this device's Installed list, first (`core`, `core_row`, `CoreControl`);
  - the engine's built-ins tagged Built-in, after them;
  - the Installed count includes the nine;
  - another device's list doesn't show them, as they're this window's.
- `ui/screens/chat/review.luau`: `M.on()` reads the built-in.
- `ui/screens/shell/rail.luau`: the usage ring in a `ui.presence` on Usage, so its watch goes with it.
- `ui/screens/shell/settings.luau`: a page's `shown` (nav, `M.page`, the first-page fallback, the palette through `M.page`); `M.shown(id)`.
- `ui/screens/settings/init.luau`: Usage and Appshots pages `shown` by their built-in.
- `ui/screens/settings/search.luau`: hidden pages' entries and a row's own `shown`.
- `ui/screens/settings/general.luau`: the Predictions section and its search row.
- `ui/screens/settings/shortcuts.luau`: built-in-owned rows and the Appshot section follow their built-in.
- `ui/screens/shell/palette.luau`: menu commands a built-in owns are left out while it's off.
- `ui/screens/chat/composer.luau` **and its v2 copy** `ui/templates/zeron-v2/screens/chat/composer.luau`: no prediction while Predictions is off.
- `ui/screens/chat/appshots.luau`: `M.active()` (its own Enable and the built-in) goes to the host's `appshots.configure`.
- `ui/screens/panel/browser.luau`: the Annotate toggle in a `ui.show`; the command's key is `""` and its run does nothing while off; a running annotation stops when it goes off.
- `ui/ds/composer.luau`: the mic shows while the `builtins.voice` shared isn't false (or while dictating).
- `ui/locales/en.json`, `zh-Hans.json`: `plugins.builtin.*` (tag, nine names and lines). No `ds.*` key, so `tools/i18n.py merge` was not run.

**Host**
- `src/settings.rs`: `keep_awake.get` / `keep_awake.set` on the engine's `ui-settings.json` through the existing merge-write (other keys kept, a broken file refused); `keep_awake_at`, `set_keep_awake_at`.
- `src/chat.rs`:
  - the prediction watch is its own (`Open.prediction_watch`, `View::watch_prediction`), started only while `PREDICTIONS_ON`;
  - host action `chat.predictions` → `set_predictions`: off drops every window's watch and the prediction shown; on starts it again.
  - An older Luau never sends it, so the host stays on, as before.

**Plugin:** `plugins-builtin/review/` removed (`zeron-plugin.json`, `init.luau`, `icon.svg`).

**Fixtures and tests**
- `ui/settings_stub.luau`: answers `keep_awake.get` and `keep_awake.set`.
- `ui/review_plugin_fixture.luau`: `review_builtin_{on,off}` commands, through `Builtins.set`.
- `ui/tests/builtins.test.luau` (new, 4 tests).
- `ui/tests/review_plugin.test.luau`: its two off/on steps use `review_builtin_*`; header line.
- `ui/tests/plugins_in_place.test.luau`: window 1000×1600, room for the nine above the fixture's plugins; the empty-list test reworded (see Suite comparison).
- `ui/tests/plugins_devices.test.luau`: window 1000×1600, for the same reason.
- `src/chat_pending_tests.rs`: one test.

**v2 copies changed:** `ui/templates/zeron-v2/screens/chat/composer.luau` (two lines, same as the default). The Lead's `ZERON_V2_BLESS=1` covers it.

## Tests

**Luau, `ui/tests/builtins.test.luau`** (shell_fixture with the Plugins page on, and panel_fixture):
1. `Settings → Plugins lists Zeron's nine first, in order, each Built-in and on, none removable`:
   - the nine switches in mockup order, each `checked`;
   - each with its disabled "<name> is part of Zeron";
   - nine "Built-in" tags;
   - Keep awake asked of the host.
2. `each switch off takes its doors away at once, and on brings them back`. One assertion per built-in:
   - Usage: `#rail-usage` and the Usage nav tab, off then on;
   - Appshots: its nav tab, off then on;
   - Voice: the composer's "Dictate", off then on;
   - Keep awake: `keep_awake.set` reached the host and the switch reads off;
   - Review, Home widgets, Device: their keys false (Review's door is tests/review_plugin's, through the same store);
   - Predictions: General loses "Show predictions" and gets it back.
3. `a switch turned off stays off at the next launch, its door with it`: a second `mount` (the next launch, same storage). `#rail-usage` still gone, the Usage switch off, Review's still on.
4. `Browser annotate off takes the browser bar's Annotate and its key away, and on brings them back`: with a page loaded, off hides the toggle and `panel.annotate` starts nothing; on, the toggle is back and the command starts the picker.

**Luau, existing:** `review_plugin` 7/7 with `review_builtin_*`; `plugins_in_place` green at the new size.

**Rust:**
- `settings::tests::keep_awake_is_the_engine_s_own_key_on_until_turned_off`:
  - no file reads on;
  - another key is kept;
  - off then on are written;
  - a broken file is neither read as on nor written.
- `chat::pending_tests::predictions_turned_off_take_the_shown_one_and_watch_for_none_until_on`: a main view showing a prediction; `set_predictions(false)` clears it at once and holds the host off; on again.

**Falsified** (broken in place, seen failing, restored, seen passing):

| Behaviour | Broken how | Failed at |
|---|---|---|
| Usage's ring follows its built-in | rail presence always `"usage"` | builtins.test.luau:68 |
| A switch survives a launch | `ui.persist` → `ui.state` in builtins.luau | builtins.test.luau:119 |
| Browser annotate's command does nothing while off | run guard removed | builtins.test.luau:145 |
| Predictions off clears the host's | `set_predictions` skips the views | chat_pending_tests.rs:209 (left `"Run the tests next."`) |

A first try at the annotate falsification didn't fail: the test ran the command on an empty tab, where the picker can't start either way. The test now loads a page first and checks that on does start it.

## Mock Dev (Linux, Xvfb, software rendering: behaviour only)

Setup: `/tmp/cloud/u27c`, port 27906, host rebuilt with this tree.

1. **Settings → Plugins:** Installed 12; the nine first, then Git, GitHub, Parallax scenes. No `review` from the engine. Shot `shots/u27c-linux-plugins.png`.
2. **Usage off:** `#rail-usage` gone; the Usage tab out of the Settings list. Shot `shots/u27c-linux-usage-off.png`.
3. **Idle `frames` over 10 s:** **0**.
4. **Keep awake:** each click wrote `RUN/engine/ui-settings.json` `keepAwakeWhileWorking` false, true, false.
5. **Reload interface:** the ring still gone; Usage and Keep awake still off, Review on.
6. **Quit and relaunch, engine too:** the same. The engine-decision route lost this.
7. **Usage on again:** the ring and the tab back at once.
   - `reloads` listed only the launch's own (#1, the plugins' load), none for the switch.
   - Toggle frames: 2 input events.
   - Idle 10 s after: **0**.
   - Shot `shots/u27c-linux-usage-on.png`.
8. Keep awake set back on, and the Dev quit (app and engine).

`lint` showed no finding in any file touched here; those it showed are elsewhere and were there before.

## Suite comparison

Ran `cloud/full.sh u27c` once, then `/tmp/cloud/compare.sh`. Output is `/tmp/cloud/u27c-compare.txt`; logs `/tmp/cloud/u27c-{ui,host}.log`. No Dev was running. U27f's agent was editing the tree during the run.

| Suite | Passed | Failed | New reds | Fixed |
|---|---|---|---|---|
| UI (`zgx test ui`) | 1442 | 11 | 2 (mine, fixed after, below) | none |
| Host (`cargo test --no-fail-fast --tests`) | 678 | 13 | 1 (`zeron_v2_is_in_step_with_the_default`, to bless) | `split_tests::a_dragged_sidebar_edge_builds_no_list` (known fixed) |

- **UI new reds, both mine, fixed and rerun alone (green):**
  - `plugins_devices` `this computer's actions name no device…`: the nine pushed Focus below the fixture's 900-high window. Its window is now 1000×1600.
  - `plugins_in_place` `with none installed…`: the Installed tab is never empty on this device now, since Zeron's own are always there.
    - Renamed `with none installed, Zeron's own still list, a search says nothing matches, and Yours says how to get one`.
    - It checks a built-in is listed, searches "pinger" (Voice's "typing" matches "ping"), and finds the empty state on Yours.
- **The other 9 UI reds** are the baseline's.
- **Host's one new red, `zeron_v2_is_in_step_with_the_default`:** it names `screens/chat/composer.luau` (mine; its v2 copy has the same two lines), and `lane_tab.luau`, `shell/init.luau`, `shell/page.luau` (U27f's). The Lead's `ZERON_V2_BLESS=1` settles it.
- **The new tests** were green in this run: 4 `builtins`, 7 `review_plugin`, and the 2 Rust tests.

## Rows

Checklist (`SURFACE-CHECKLIST.md`):
- **New `### Plugins: Zeron's built-ins` under `## Settings`, before General.** There were no Plugins rows to update. Its five rows:
  - the list: PARTIAL (Mac proof U27c-M1);
  - can't be removed: HAVE;
  - doors at once, no reload: HAVE;
  - survives reload and relaunch: HAVE;
  - Home widgets and Device switches: PARTIAL, inert.
- **Updated:**
  - the rail's Usage ring (HAVE, note);
  - Usage page route (note);
  - Keep this Mac awake: MISSING → PARTIAL (Mac proof U27c-M4);
  - General's Predictions switch (note);
  - prediction placeholder (note);
  - Enable Appshots (note);
  - Browser annotate's Linux entry and ⌘⇧I (notes);
  - Dictation button (note);
  - Review chip (U27b's key note).

Rows left:
- **Home widgets and Device switches are inert:** zgx has no grid and no device panel. Both are listed and kept for when those land (U28 for Device).
- **Browser annotate's View menu item stays while off.** It has no key and does nothing. zgx's `ui.command` has no hidden or enabled flag. The zgx change would be a `visible`/`when` function on `ui.command` (`crates/zgx-script/src/command.rs`, `ReinaMacCredy/zgx`), published again as it changes, like `key`. Optional polish, so not made.
- **Built-in rows sit inside the catalog card.** So the page's offline and setup states, which replace the card, hide them too. Moving them out of the card would need a slot in `ds.Settings.Catalog` (ds/settings.luau), outside this unit's scope.

## Defaults Reina should see at acceptance

1. **Where the nine appear:** the built-ins are the first rows of the Installed list (searchable with the rest), not a card of their own. Git, GitHub and Parallax scenes are tagged Built-in after them.
2. **Off hides the feature's own Settings page** (it leaves the list, the palette and search), rather than showing "Turned off in Plugins".
3. **Keep awake's only door is its Plugins row.** zgx had no switch for it; gpui's is on General. It is the same engine key, so gpui and zgx agree.
4. **Two switches for Appshots and Predictions.** The built-in says whether the feature exists in the window. Its own page keeps the feature's switch, which stays gpui's: Appshots' Enable (the shortcut listens, default off) and Show predictions (the engine predicts, default off).
5. **Another device's Plugins list doesn't show the nine:** they are this window's.
6. **Review's switch moved from the engine's plugin list to this store.** Anyone who turned Review off on a U27b build finds it on once.

## Mac proof list

- **U27c-M1 The list.**
  1. Dev 60 (`zeron app launch --zgx --mock --n 60`), Settings → Plugins.
  2. Shot dark and light: `shots/u27c-m1-plugins-{dark,light}.png`. Compare with `mock/after-merge.html` section 3: order, words, Built-in tag, switch.
  3. Sample the tag's ink and outline against the version badge, and the row tiles against Git's.
  4. Switch the language to 简体中文 and shoot `shots/u27c-m1-plugins-zh.png`.
- **U27c-M2 Usage off and on.**
  1. On Dev 60, `zeron app mark a`, then turn Usage off: the rail ring and Settings → Usage go.
  2. `zeron app frames --since a` over 10 s idle: must be 0.
  3. Turn it on: the ring is back with no reload (the inspector's `reloads`: none new).
  4. Quit and relaunch Dev 60: an off switch stays off.
  5. Shots `shots/u27c-m2-usage-{off,on}.png`.
- **U27c-M3 Each door, by hand.**
  1. **Review** (set Settings → Code review to Mock first): the header button goes and comes back.
  2. **Appshots:** with Appshots' Enable on, turn the built-in off. ⌃⌥Space captures nothing, Settings → Appshots is gone, and Shortcuts has no Appshot row. On again: the shortcut captures.
  3. **Predictions:** U15's fake local endpoint, with Show predictions on. A ghost text shows; built-in off, it goes, and the engine log shows no further prediction one-shot after a turn.
  4. **Browser annotate:** a browser tab with a page. Off: no Annotate toggle, ⌘⇧I does nothing, the palette has no "Annotate Element", and the View menu item is inert.
  5. **Voice:** off, no mic in a chat's composer and a side chat lane's.
- **U27c-M4 Keep awake.**
  1. Dev 60, with `ZERON_MOCK_DELAY_MS=20000` on its engine. Send on a mock chat.
  2. While it works, `pgrep -fl caffeinate` shows the hold.
  3. Turn Keep awake off: the hold goes within the engine's 30 s tick.
  4. On: it comes back on the next working tick.
  5. Read the Dev's engine `ui-settings.json` (never `~/.zeron`): `keepAwakeWhileWorking` follows the switch.
- **U27c-M5 Frames while switching.** `zeron app frames` across a switch: the knob's slide only, then 0. Compare with the previous commit's idle on the same page.

## Not run, assumptions, leftovers

- **Not run:** colours, pixels and feel (Mac list); the real Appshot shortcut and `caffeinate` (macOS only); a real prediction (mock only; the host gate is a Rust test); mount-time cost on its own.
- **Upstream PRs:** none named by the brief.
- **Assumption:** the Mac Dev's engine reads the same `ui-settings.json` the host writes (`engine::get().ipc_endpoint()` data dir), as notifications already do.
- **Incidental findings, not fixed:**
  1. **The engine prunes a built-in's off decision at every start** (`prune_state` before `SetBuiltinPlugins`). Git, GitHub and Parallax scenes turned off come back on after an engine restart. Engine fix: keep decisions for ids the engine has listed as built-in, or don't prune while `builtin_dir` is unset. In `crates/engine/src/plugins/mod.rs`, `scan_blocking` / `prune_state`.
  2. **shell_fixture has no `plugins.check_updates` stub:** opening the Plugins page there prints a runtime error. Harmless; tests pass. The file belonged to the other agent this run.
  3. **`chat_fixture.luau`'s `review_plugin_{on,off}` commands are now unused.** Left, as the file was the other agent's this run; remove them once U27f lands.
- **Folders left:** `/tmp/cloud/u27c` (Dev run dir, the prune repro, `.bak` copies used while falsifying).
