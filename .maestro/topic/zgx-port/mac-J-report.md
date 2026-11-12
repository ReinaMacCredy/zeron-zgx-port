# Lane J report (Mac stretch round 2)

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. There are four commits. None is merged or pushed.

| Item | Commit |
|---|---|
| 1. Built-ins move out of Plugins | 4778c6e32, plus 9e105f699 (`plugins_in_place` test now reads Review's switch, not Usage's) |
| 2. Agent profiles centred | 518e23e4b |
| 3. Rail Tasks icon | 2fbaa9c90 |

**Call for Reina: Home widgets is hard to find.** Its row sits in Appearance > New chat, which is inside the collapsed Advanced disclosure. That follows the brief's default literally, but a switch that only search finds works against making these ordinary settings. If Reina prefers, it can move to General's first card.

**Device files.** I edited `settings/device_hub.luau` (the top row) and `tests/device_hub.test.luau`, despite the brief's "device files (H2)" line, because the task puts Device on Device hub. Neither file had uncommitted H2 edits. H2 was told the details.

Shots are in `.maestro/topic/zgx-port/mac-J/`. They come from zgx Dev 76, launched with mock from the worktree's existing release binary (`scripts/run-zgx-dev.sh` minus its two cargo lines, because the zgx build was red mid-edit from lane K's `src/appshots`). The Dev was quit, and its app and engine were stopped by pid.

## Item 1: Settings > Plugins carries only Review

**gpui check.** gpui has no Plugins list for these features:
- Keep awake is a General row ("Keep this Mac awake while agents work").
- Appshots has `appshots_enabled` on its own page.
- Home widgets are per-widget toggles in the home grid's customise menu.
- Usage, Predictions, Annotate, Device and Voice have no master switch in gpui.

I followed gpui for Keep awake (General, gpui's exact copy) and for Appshots (its page's own switch is the gate). Everything else follows Reina's default.

**What changed** (all store keys are the same as before):

| Feature | Store key | Now switched at |
|---|---|---|
| Usage | `builtin_usage` | Usage page top row, "Usage on the rail" |
| Keep awake | engine `keepAwakeWhileWorking` via `keep_awake.get/set` | General, first card; General's visit now calls `Builtins.load()` |
| Predictions | `builtin_predictions` | General > Predictions |
| Home widgets | `builtin_home_widgets` | Appearance > New chat, the first row of that section |
| Browser annotate | `builtin_browser_annotate` | Browsing top row, "Annotate" |
| Device | `builtin_device` | Device hub top row, "Device panel" |
| Voice | `builtin_voice` | Voice top row, "Voice" |
| Appshots | `builtin_appshots` (no longer read) | Lane K's page "Enable Appshots"; K changed `M.active()` to `M.enabled:get()` |

- **Plugins page.** `screens/plugins/builtins.luau`: `M.LIST` now holds only Review, and the moved ids sit in `M.SETTINGS`. Each moved row uses the new `Builtins.Row(id)` / `Builtins.Switch(id, label)`, which shows a toast if a host refuses the change. Review, Git, GitHub and the engine's own built-ins stay on Plugins.
- **Predictions deviates from the default.** General already had the engine's "Show predictions" switch, so I made that one switch also set the built-in rather than stacking two switches. The section is always shown now (before, it hid when the built-in was off).
- **Home widgets has no door in zgx yet.** Only its key flips. Its New chat section sits under Appearance's Advanced disclosure, so the row is found by the settings search ("Home widgets" jumps to it) or by opening Advanced.
- **The lock-out trap is fixed.** `screens/settings/init.luau` hid the Usage, Voice, Device hub and Appshots pages when their built-in was off. With the switch now on those pages, that would make it impossible to turn back on. The `builtin` argument and the `Builtins` require are gone, so those pages are always listed.
- **Strings.** New `settings.features.*` keys in `en.json` and `zh-Hans.json`. The old `plugins.builtin.<moved>.*` keys are now unused and were left in place.

**Tests** (rewritten or edited): `ui/tests/builtins.test.luau` (all three Plugins tests), `ui/tests/device_hub.test.luau` (one test), and `ui/tests/voice.test.luau` (one test). The rewrites assert that each switch on its owning page takes the feature's door away and that the page stays listed.

**Falsified.** I made `Builtins.Switch` always pass `true`, and "each feature's switch..." failed at `builtins.test.luau:63` (rail ring still shown). I then restored it.

**Shots:**
- `plugins-{light,dark}.png`, `usage-*`, `general-*`, `general-predictions-*`, `voice-*`, `browsing-*`, `device-hub-*`.
- `appearance-new-chat-{light,dark}.png` (reached through the settings search).

## Item 2: Agent profiles centred

- **Cause.** `agent_profiles.luau` wrapped the Page in `ui.column { w_full = true, Page, Dialog }`. The shell centres a page's root, so that full-width wrapper held the max-width Page at the left.
- **Fix.** The page now returns `ds.Settings.Page` directly, with the Dialog as its last child, as Devices and Members do.
- **Proof.** Page title left edge in a 3004 px shot: before 723 (`agent-profiles-before-light.png`, Dev relaunched on HEAD's file); after 1203 (`agent-profiles-after-light.png`). Appshots and Usage measure 1203/1204 in both themes (`agent-profiles-{light,dark}.png`, `appshots-*`).
- **Hot reload missed this file.** It did not pick up the swapped file even after waiting, so both states were shot on fresh launches. The cause is unknown and not chased.

## Item 3: rail icons

- **Source.** Reina's "new icon set" was not found as such:
  - origin/main's `assets/icons/ui` is a subset of ours with identical content.
  - `~/Code/zgx` has only the same `checklist.svg`.
- **Following the Lead's pointer.** The set behind upstream's "Zeron Icons" (dbb639be3) is icons.zeron.sh. Its `collection.js` has a `checklist` glyph ("todo task", 24 px, 1.75 round strokes). It has no chart or usage glyph. The rail's `pull-request` and `usage-chart` are already from that set (gpui's icons.rs says so; the files are identical to gpui's).
- **Tasks** now uses the new `assets/icons/ui/tasks.svg` (the Zeron Icons checklist geometry), named `tasks` in `ds/icon.luau` and regenerated into `icon_svgs.luau`. The old `checklist` stays for its 7 other callers.
- **Usage is unchanged.** It is the Zeron Icons `usage-chart`, the same as gpui, at 0.5 opacity in the ring when no account is reported.
- **Alternatives.** gpui's rail uses Synara's `hugeicons-apple-reminder` for Tasks (424a96674). If Reina meant that, or another set, it is a one-line swap.
- **Proof.** Shots `rail-{light,dark}.png`; zoomed `first-tasks.png` (before) and `rail-light-tasks.png` (after).
- **Other rail icons not in the Zeron Icons style** (report only, not changed):
  - New chat `pen-new-square` (Solar); Zeron Icons has `compose`.
  - Skills `magic-stick` (Solar); Zeron Icons has `wand`, and gpui uses `magic-stick-3`.
  - Inbox `inbox` (custom 1.5 stroke); gpui uses `bell`, and Zeron Icons has `bell`.
  - Settings `settings` (custom gear, 1.5); gpui uses `lucide-settings`. Zeron Icons' `settings` is sliders, not a gear.
  - Help is `lucide-circle-help` (Lucide 1.75), which is close to the Zeron style.

## Tests run

Luau tests used `~/Code/zgx/target/debug/zgx` (built at d4ab8d9e). The brief's scratchpad CLI is older and lacks `app:commands()`.

| Filter | Result |
|---|---|
| plugin | 40/40 |
| Plugin | 5/5 |
| rail | 19/19 |
| shell | 15/15 |
| Settings | 20/20 |
| settings | 35/36 |
| profile | 7/7 |
| predict | 2/2 |
| Usage | 3/3 |
| hub | 6/6 |
| Appearance | 14/14 |
| browser | 19/19 |
| Browser | 6/6 |
| built | 12/14 |
| Voice | 7/7 |
| General | 4/4 |

Run after the commits:
- `rail` 19/19 and `shell` 15/15 again on the committed tree.
- Each `plugins_in_place` test touching built-ins: "with none installed" (red before 9e105f699, green after), "Zeron's own says so", "narrow, one of Zeron's own", "each plugin shows", "the switch, Review and Remove", "search narrows".
- "permission rows" (`plugin_settings`), "choosing another computer" (`plugins_devices`), and "a letter the home has no row" (`panel_home`, which sets `builtin_device`). All green.
- `tools/icon_svgs.py` re-run on the committed tree gives no diff.
- `pull-request.svg` is byte-identical to gpui's.

The failures in the table are not mine:
- The one `settings` failure is `ui/tests/zz_k_debug.test.luau`, lane K's scratch file.
- The two `built` failures are "thousands archived..." and "a thousand tasks...". They also fail on the main checkout with the same CLI.

Idle frames: Dev 76's last frame stayed at #256 over 10 s, so 0 frames.

Not run: the Rust suites (the Lead runs them), including `the_design_system_s_icons_are_its_assets_inlined`. `icon_svgs.luau` came from `tools/icon_svgs.py` plus lane K's screen-capture line, which K has since regenerated in order.

## Files touched

- `ui/screens/plugins/builtins.luau`, `page.luau`.
- `ui/screens/settings/`: `init`, `general`, `predictions`, `usage`, `appearance`, `browser`, `device_hub`, `voice`, `agent_profiles` (`.luau`).
- `ui/screens/shell/rail.luau`, `ui/ds/icon.luau`, `ui/ds/icon_svgs.luau`, `ui/assets/icons/ui/tasks.svg`.
- `ui/locales/en.json`, `zh-Hans.json`.
- `ui/tests/builtins.test.luau`, `device_hub.test.luau`, `voice.test.luau`.

No v2 copies: `templates/zeron-v2` has no copy of settings, plugins or the rail's Tasks entry. H2 was told about the `device_hub` page and test change.

Left behind: `target/zgx-dev76/` (Dev root) in the worktree, and the shots folder.
