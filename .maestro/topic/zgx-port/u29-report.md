# U29 report: cutover preparation (settings and draft migration, app identity, updater)

Resumed from the Lead's WIP commit `cad2f88` (U28 and U29 mixed). Working tree only, nothing committed, nothing pushed, no tag, version stays 0.2.132. Mock only; never signed in; `~/.zeron` and port 27654 never touched; no release build.

## What U29 had in `cad2f88`, and what this session added

In the commit (U29's part, read and verified, kept):

- `apps/zgx/Cargo.toml`: feature `cutover = ["beta"]`.
- `src/identity.rs` (new): the three builds (Development, Beta, Cutover) as one `Identity` value: name, bundle id, zgx-desktop application id (single instance and `zeron://` delivery), `ui.persist` folder, URL scheme, engine rule, `updates_itself`, `migrates`. `CURRENT` is picked by the features; a debug cutover build never starts production's engine.
- `src/migration.rs` (new): the settings table, older-shape reading, the run-once marker, draft migration, the log line.
- `src/carried_settings.rs`: `carried`/`carried_picture` made `pub(crate)`; `carry_into` became `carry_with` (extra values, a "held" test, a "worth writing" test, returns what it wrote). The beta's own behaviour is unchanged (same `held` = file exists, `worth` = always).
- `src/about.rs`: `app_feed` (cutover: the fork's `RELEASES_FEED`; beta: none; dev: its edge), `automatic` (cutover only: `ZERON_AUTO_UPDATE`, else `autoUpdate` read in place, else off), `app_name` and `releases` fields for About; `update_tests` over fixture manifests.
- `src/engine/manager.rs`: production config's `spawn` follows `identity::CURRENT.engine`; `spawn_production` starts the bundle's engine through `zeron_launch` as Zeron.app does (only a released cutover build reaches it).
- `src/main.rs` (wiring lines only): `mod identity; mod migration;`, `APP_ID` from identity, `application_id` from identity, the beta's per-launch carry skipped when `migrates`, `migration::at_launch` + `migration::seed_drafts` around the main host. (The `mod device; mod voice;` and `device::install`/`voice::install` lines in the same file are U28's, untouched.)
- `src/dev.rs`: `ZERON_ZGX_MIGRATE` added as a debug-only switch.
- `scripts/package-zgx-cutover.sh` (new, macOS only, not run).
- `tests/fixtures/migration/{v0.2.100,v0.2.120,v0.2.132,empty,broken,composer-drafts}.json`, `tests/fixtures/updates/*.json`.
- `ui/screens/settings/about.luau`: `M.release_notes` (the build's own releases page), `App: <name>` in Version info; `ui/tests/settings_in_place.test.luau` "as the Zeron app itself, About says it updates itself…". No new locale keys were needed (the self-updating wording `settings.about.updates_self_description` was U27's).
- `SURFACE-CHECKLIST.md` cells (App updates, Updates, Draft saved to disk).

Added or fixed this session:

1. **Table completed with U28's homes.** `dictationEnabled`, `dictationInput`, `codexVoice`, `codexVoiceDevice`, `deviceAutoFloat` and the keymap's `toggleDictation` were "no home (U28's)"; U28's WIP now reads them (`ds/dictation.luau` `dictation_enabled`, `dictation_input`, `dictation_key`; `screens/settings/voice.luau` `codex_voice`, `codex_voice_device`; `screens/settings/device_hub.luau` `device_auto_float`). `src/migration.rs` now carries them (rows, defaults, `more`), and the fixture `v0.2.132.json` gives non-default values (`toggleDictation: mod-shift-d`, `codexVoice: juniper`). The test `each_home_is_read_by_a_script_at_the_default_kept_here` reads those U28 files, so **if U28 renames any of these keys or changes their defaults, that test goes red: U28 should update the row in `src/migration.rs`** (U28 files read, none edited). `deviceFloatFrame` stays no-home (U28 keeps no frame).
2. **Reduce motion left the app rail empty** (found by the Dev run): `screens/shell/rail.luau:115,128,470` passed `motion.ms(150)` (0 with Reduce motion on) as a `ui.tween` duration, which zgx refuses ("duration must be positive"), so every rail button failed to build. A gpui user with `reduceMotion: "on"` would have opened the cutover app on an empty rail. Fixed with `math.max(motion.ms(150), 1)` at the three sites; Luau test added to `ui/tests/app_rail.test.luau` ("with motion reduced (as a carried-over setting can be), a rail entry made then still shows"), red before the fix, green after. `rail.luau` has no v2 copy.
3. Two stale doc comments: `about.rs` `Desktop.automatic`, `manager.rs` `Config.managed`.

## Per feature

### 1. Settings migration (`src/migration.rs`)

- Runs once, at the main window's opening, when the build `migrates` (cutover) or a debug build has `ZERON_ZGX_MIGRATE=1`. Reads the engine data dir's `ui-settings.json` (the shipping app's), writes `ui.persist` files into this app's folder, writes the marker `migrated-from-zeron.json` there (what was written, the theme, draft count, every no-home key with its reason, and any unknown key).
- `TABLE`: every key of crates/ui `UiSettings` (checked against `crates/ui/src/settings.rs:1794` struct, 125 fields plus the legacy `accentColor`) and the legacy keys it still reads, each with a `Persist` home, `InPlace` (zgx reads `ui-settings.json` itself: notifications, `autoUpdate`, `keepAwakeWhileWorking` per U27c, `onboardingCompleted`), `ThemeChoice` (engine's `theme-choice.json`), or `None(reason)`. 92 keys land from today's fixture; 39 have no home, each with a reason (e.g. `splitRatio`: a split's ratios are each tab's own here).
- Never overwrites a value zgx holds unless it equals zgx's default; a carried value equal to zgx's default is not written (so a later default follows). The beta's "a set touched is left whole" rule for the frame and the art is kept.
- Older shapes, as crates/ui `load` and `migrated` read them: `filesEditorFontSize` → `codeFontSize`; `pullRequestDestination` → `pullRequestOpenIn`; `soundEnabled` → `appshotSoundEnabled`; `accentColor` names (violet/indigo/red/purple → zeron, teal → cyan) when `accent` is the theme's; keymaps from before Save File (Cmd+S / Cmd+B were defaults); `mathSize` non-numbers ignored; `skillsInSlashMenu` → every agent's completion.
- Clamps: conversation width 560 to 1200 (carried_settings), frost tint 0.5–1, backdrop 0.1–1, math size to zgx's steps, text sizes to zgx's steps, right pane at least 360.
- A broken file (not JSON, or not an object) writes nothing and no marker, logs `… can't be read (…): nothing carried, and it's tried again next launch`.

Settings table: the full gpui key → zgx key table is `TABLE` in `apps/zgx/src/migration.rs:39` (one row per key; homes are `module::name` of `ui.persist`). New this session: `dictationEnabled` → `ds/dictation.luau::dictation_enabled`; `dictationInput` → `ds/dictation.luau::dictation_input`; keymap `toggleDictation` → `ds/dictation.luau::dictation_key`; `codexVoice` → `screens/settings/voice.luau::codex_voice`; `codexVoiceDevice` → `screens/settings/voice.luau::codex_voice_device`; `deviceAutoFloat` → `screens/settings/device_hub.luau::device_auto_float`.

Proof (Rust, `migration::tests`, 10 tests): `every_key_the_other_interface_writes_has_a_row`, `each_home_is_read_by_a_script_at_the_default_kept_here`, `today_s_file_lands_whole`, `older_files_are_read_as_the_shipping_app_reads_them` (v0.2.100, v0.2.120), `a_value_of_yours_stays_and_a_default_doesn_t`, `it_runs_once`, `a_broken_file_changes_nothing_and_says_so`, `an_empty_file_or_none_carries_nothing_and_is_done`, `combinations_read_as_this_app_writes_them`, plus drafts below. All pass with and without `--features cutover`.

### 2. Draft migration

`composer-drafts.json` (gpui `draft_store.rs`): each chat's (and side chat's) unsent prompt with its attachments and Appshots; staged files are copied into `<app folder>/migrated-drafts` (gpui removes its own); a linked file is kept by its path when it is still there; a gone file is left out; the newest draft session (a chat not yet made) becomes the new chat's draft; empty drafts are dropped. Seeded into `chat.composer.text/cargo` (new chat) and `chat.composer.drafts` (others) before the composer reads them. zgx keeps no drafts across launches yet, so at the one launch this runs it holds none and nothing of zgx's can be overwritten ("a draft zgx already holds wins" holds trivially; the checklist row "Draft saved to disk across launches" stays MISSING for zgx's own drafts).
Proof: Rust `migration::tests::drafts_come_across_with_the_files_still_there`; Linux Dev run 3 below.

### 3. App identity (`--features cutover`)

`identity::of(Build::Cutover, release)`: name `Zeron`, bundle id and application id `sh.zeron.app` (dist/macos/Info.plist's), `ui.persist` folder `zeron`, URL scheme `zeron`, engine Production (port `ZERON_IPC_PORT` or 27654, data `ZERON_DATA_DIR` or `~/.zeron`, the beta's resolution), started when none answers only in a release build; updates itself; migrates once. Development and beta values are exactly the old ones (`zeron-zgx` / staging; `zeron-beta`, `sh.zeron.app.zgx`, never starts the engine).
Packaging: `apps/zgx/scripts/package-zgx-cutover.sh` (macOS only; refuses elsewhere; `bash -n` clean): builds the root engine and the interface `--release --features cutover`, checks both are 0.2.132 and carry no staging edge, Zeron.app's Info.plist with `zeron://` asserted, icon via `scripts/macos-app-icon.sh`, cua-driver, signing as package-macos.sh, the updater's `zeron-<v>-macos-<arch>-app.tar.gz`. Not run (macOS; and it is a release build).
Proof: Rust `identity::tests::each_build_is_the_app_it_says`, `this_build_is_the_one_its_features_name` (also checks the script's bundle id, name and `--features cutover`), `engine::manager::tests::*` under both builds, `dev::tests::*`.

### 4. Updater

Cutover: `Desktop::start` uses crates/update's desktop checker on `zeron_update::RELEASES_FEED` (the fork's releases), channel claim and staged install as Zeron.app's; About shows "Zeron updates itself…" when `self_updating`, its Release notes go to `RELEASES_PAGE`, Version info says `App: Zeron <v>`; the top bar's updates button already lists this Mac's Zeron from `about` (screens/shell/updates.luau), so it follows with no change. Automatic download and install on quit: `ZERON_AUTO_UPDATE` when set, else gpui's `autoUpdate` (read in place), else off (gpui's default). The engine's own update stays `engine_update.rs`'s. Beta: no app updater (as before); dev: its edge, never a bundle so never asked.
Proof: Rust `about::update_tests::a_release_is_offered_as_the_checker_decides` (fixture manifests: newer, same, older, garbage version, needs newer macOS held/offered, beta chosen, leaving beta switches unless the beta's engine is newer: crates/update `offer`, no network), `the_zeron_app_updates_itself_from_the_fork_s_releases`, `about::tests::a_development_build_reports_without_updating_itself` (asserts `app_name`/`releases` only under cutover); Luau `as the Zeron app itself, About says it updates itself and its release notes are the fork's`.

## Builds

- `cargo build` (debug, no feature): OK, 16 warnings, all pre-existing (none in U29 files).
- `cargo build --features cutover` (debug): OK, `zeron 0.2.132`.
- `cargo test --features cutover --bin zeron-zgx -- migration identity about carried_settings engine:: dev:: auth engine_update`: 46 passed.
- Same filter without the feature: 36 passed (+ migration's 10 after the U28 rows).

## Falsifications (each broken, seen red, restored)

1. Marker check disabled in `migrate` → `migration::tests::it_runs_once` FAILED.
2. "Held" ignoring zgx's default (`Some(_mine) => true`) → `a_value_of_yours_stays_and_a_default_doesn_t` FAILED.
3. Cutover's `app_feed` → `None` → `about::update_tests::the_zeron_app_updates_itself_from_the_fork_s_releases` FAILED.
4. About's `release_notes` ignoring `a.releases` → Luau "as the Zeron app itself…" FAILED (`settings_in_place.test.luau:581`).
5. Rail: the new Luau test failed before the `rail.luau` fix ("duration must be positive", `app_rail.test.luau:54`).

## Linux mock Dev (Xvfb, software rendering; layout and behaviour only)

`/opt/engmini` engine (mock), port 27909, run dir `/tmp/cloud/u29`, debug build without the feature plus `ZERON_ZGX_MIGRATE=1` (launch.sh copy with that one variable). Engine data seeded with `v0.2.132.json` (`$DATA` → the data dir), an `art.png`, and a `composer-drafts.json` (a newest draft session with a picture and a gone picture, and a draft for a chat the engine lacks).

- Run 1 (binary before the U28 rows): log `carried 86 settings and the themes and 2 drafts`; the app rail empty, 17 "duration must be positive" errors (Reduce motion carried: finding 2 above). After the rail fix hot-reloaded, the rail came back.
- Run 2 (same data, relaunched): no migration line, composer empty, `chat.composer.drafts` empty, accent still pink, dictation not carried late: the marker stops a second run.
- Run 3 (fresh data, current build): `zeron-zgx: migration: carried 92 settings and the themes and 2 drafts from /tmp/cloud/u29/engine/ui-settings.json`; 0 runtime errors; `ui-settings.json` byte-identical before and after; engine `theme-choice.json` `{ "dark": "github-dark" }`; marker: 92 written, theme true, 2 drafts, 39 no-home, unknown `[]`.
  Settings showed the carried values: General: switcher 8h, at most 12, Ctrl+Tab cycles tabs on. Chat: Send with Ctrl+Enter (mod), Follow-up Steer, Stop with Escape on, Compact mode on. Appearance: Dark, theme GitHub, accent pink, Match wallpaper colors on, IBM Plex Sans, 15 pt, JetBrains Mono, 14 pt, Conversation width 912 pt. Files: Autosave on, 1.5 s, Word wrap on, hidden files on. Shortcuts: Toggle sidebar Ctrl+Shift+B, Toggle terminal Ctrl+`, Session 9 Ctrl+9 (each with Reset). Appshots: on, sound off, Ctrl+Shift+2, New session. Voice: style Juniper, Shortcut Ctrl+Shift+D (the Dictation switch reads off while U28's model isn't downloaded, though `dictation_enabled` is true: U28's page). Sidebar width 301.5, compact.
  New chat (after adding the mock project): the draft "carried over from the other interface" with its `pic.png` chip (copied to `migrated-drafts/`), the gone picture left out; the other chat's draft kept under its key.
- Idle frames: Settings open, 10 s: 0 frames. New chat with the composer focused, 10 s: 6 frames, "no writes" each (the caret's blink pacing, about 400 ms), not from U29.
- Shots (layout only): `shots/u29-appearance-carried.png`, `u29-chat-carried.png`, `u29-voice-carried.png`, `u29-new-chat-draft-carried.png`. The earlier delegate's `u29-dev-*` shots (older binary) were removed.
- Dev quit (`/opt/engmini/quit.sh /tmp/cloud/u29`); the run dir stays (my scratch, small): `/tmp/cloud/u29`.

## Full suites (one at a time)

Host `cargo test -j2 --no-fail-fast --tests` (`/tmp/cloud/u29-host.log`) and UI `zgx test ui` (`/tmp/cloud/u29-ui.log`), compared with `/tmp/cloud/compare.sh`:

- Host: 699 passed, 13 failed. Against `base-host.reds` (12): one new red, `plugins::official::tests::zeron_v2_is_in_step_with_the_default`: "The default's [screens/panel/init.luau] changed since Zeron v2 was last brought in step": U28's file, not U29's. None fixed.
- UI (11 min 37 s): 1449 passed, 23 failed. Against `base-ui.reds` (9): 14 new reds, none U29's:
  - 11 are the settings nav now overflowing its clip, so a test's click on a lower tab misses (`… is outside … in #settings-nav's clip: scroll it into view first`): cloud_billing ×3, new_project_cloud, private_text, settings_in_place "a member who isn't an admin…", settings_lab ×3, shell_in_place "settings pages list under their groups' headings…" and "a settings page chosen in the list opens at its top". The nav gained U28's Voice and Device hub tabs (`screens/settings/init.luau`, U28's).
  - 3 are U28's own voice tests (`ui/tests/voice.test.luau`).
  - U29's About test and the new rail test pass; the two About reds are the baseline's.
- Temp dirs the runs left in `/tmp` (`zgx-cli-helper-10017`, 590 MB, and the runs' small `zgx-*` dirs) deleted after the Lead's message; this unit runs no more suites.

## Rows

- App updates: "Update button label on chrome" PARTIAL (cutover runs the app's own updater; no chrome button); "Glyph Available" MISSING (now reachable under cutover, not built); "Automatic updates switch" PARTIAL (behaviour under cutover, no switch drawn).
- Updates: "Check for Updates, Download, Retry, Restart to update, Open download page" HAVE (+ U29 cutover note, real update is U29-M3); "Automatic updates switch" PARTIAL.
- Draft region: "Draft saved to disk across launches" stays MISSING (cutover carries gpui's drafts once; zgx's own drafts still last the run only).
- No checklist row names settings migration or the bundle identity (searched "migrat", "bundle id", "identity"); the work above stands as the brief's behaviours 1–4.

## Left, assumptions, findings

- `ZERON_ZGX_MIGRATE` is a debug-only switch (`dev::switch`); `scripts/run-zgx-dev.sh` builds and runs a **release** zgx, so a `zeron app launch --zgx` Dev ignores it. The Mac proof below runs a debug binary directly.
- Not verified here: macOS single instance and `zeron://` delivery under `sh.zeron.app`, the bundle's icon, `spawn_production` (release only), a real update download/install. All on the Mac list.
- A cutover build run while Zeron.app (gpui) is still installed would share `~/.zeron` with it and claim the same bundle id; the cutover package replaces Zeron.app, it is not meant to sit beside it.
- If gpui's `ui-settings.json` changes after the migration ran, nothing follows (by design: once).
- The onboarding window, if it ever opened before the main window on a first cutover launch, would read `ui.persist` before the migration writes; with gpui's `onboardingCompleted: true` the beta path goes straight to main (`finished_in_zeron_app`), so not exercised.
- `dictationInput` is carried as gpui's device string; whether U28's host matches it to a microphone is U28's (an unknown name should fall back to the system's).
- Incidental, not fixed: the host test `plugins::official::tests::zeron_v2_is_in_step_with_the_default` is red because `ui/screens/panel/init.luau` (U28's) changed without its v2 copy; for U28 / the Lead's bless.
- v2 copies changed by U29: none.

## Files touched by U29 (working tree on top of `cad2f88`)

`apps/zgx/src/migration.rs`, `apps/zgx/src/about.rs` (doc line), `apps/zgx/src/engine/manager.rs` (doc lines), `apps/zgx/tests/fixtures/migration/v0.2.132.json`, `apps/zgx/ui/screens/shell/rail.luau`, `apps/zgx/ui/tests/app_rail.test.luau`, this report, shots `u29-*.png`. (`CLOUD-RULES.md`'s diff is the Lead's.) U28's files: none edited; `src/migration.rs` reads U28's persist keys (named above).

## Mac proof list

- **U29-M1: a migrated copy of Reina's real settings opens on a Dev.** Never `~/.zeron` itself; only copies.
  1. `S=/tmp/u29-real; mkdir -p $S/data $S/home`; `cp ~/.zeron/ui-settings.json $S/data/`; `cp ~/.zeron/composer-drafts.json $S/data/ 2>/dev/null; cp -R ~/.zeron/composer-drafts $S/data/ 2>/dev/null` (read only).
  2. Build debug: `cd apps/zgx && ZIG=/opt/homebrew/opt/zig@0.16/bin/zig cargo build` (debug: the switch is read only there). Engine: `cargo build -p zeron --bin zeron-engine` at the root, `cp target/debug/zeron-engine $S/`.
  3. Launch as `scripts/run-zgx-dev.sh` does but with the debug binary and the switch: `env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID HOME=$S/home ZERON_ZGX_SHELL_RUN_DIR=$HOME/.zeron/run ZERON_DEV_APP_NAME="Zeron Beta Dev 61" ZERON_ZGX_ENGINE_PORT=49861 ZERON_ZGX_ENGINE_DATA=$S/data ZERON_ZGX_ENGINE_HOME=$S/home ZERON_ZGX_ENGINE_BIN=$S/zeron-engine ZERON_ZGX_EDGE=http://127.0.0.1:9 ZERON_ZGX_NO_BROWSER=1 ZERON_ZGX_MOCK=1 ZERON_ZGX_MIGRATE=1 apps/zgx/target/debug/zeron-zgx main --inspect 2> $S/app.log`. Never sign in.
  4. Check: `grep migration $S/app.log` (count carried); read `"$S/home/Library/Application Support/zeron-zgx/migrated-from-zeron.json"`: `written`, `no_home`, and `unknown` must be `[]` (an unknown key is a key gpui writes that the table lacks: add its row). Open Settings General, Chat, Appearance, Files, Shortcuts, Appshots, Voice, and compare each value with gpui's Settings (Zeron.app); save `shots/u29-M1-<page>.png` with `zeron app snapshot --target "Zeron Beta Dev 61" --path <abs>`. Confirm `diff ~/.zeron/ui-settings.json $S/data/ui-settings.json` is empty (nothing written back). Quit, relaunch with the same command: no `migration:` line.
  5. With Reduce motion On in Reina's file: the rail shows (the fix above).
- **U29-M2: the cutover feature's identity, a debug build against a scratch engine.** `cargo build --features cutover` (debug). Start an engine by hand on a scratch port and data: `HOME=$S/home ZERON_DATA_DIR=$S/data2 ZERON_IPC_PORT=49862 ZERON_EDGE_URL=http://127.0.0.1:9 ZERON_WORKOS_CLIENT_ID= $S/zeron-engine &` (with a copy of the settings in `$S/data2`). Launch `env HOME=$S/home ZERON_DATA_DIR=$S/data2 ZERON_IPC_PORT=49862 apps/zgx/target/debug/zeron-zgx` (no inspect: the beta reads no arguments). Expect: it attaches (a debug cutover never starts an engine), migrates without the switch (log line, marker under `$S/home/Library/Application Support/zeron/`), About says "Zeron updates itself" only if packaged (here it is not: dev wording) and Version info's Copy says `App: Zeron 0.2.132`. Never sign in; quit both.
- **U29-M3: the packaged identity.** `apps/zgx/scripts/package-zgx-cutover.sh` (ad-hoc signed is enough; a release build: only with Reina's go). Check `plutil -p target/package-zgx/Zeron.app/Contents/Info.plist` (CFBundleIdentifier `sh.zeron.app`, name Zeron, URL scheme `zeron`, LSMinimumSystemVersion 13.0), Finder icon is Zeron's, `open zeron://…` reaches it, a second `open` focuses the one running (single instance), and it attaches to / starts the engine on 27654 with `~/.zeron`. Run it only with Zeron.app (gpui) quit, and only with Reina present: it is the real app and data.
- **U29-M4: a real update.** On the packaged cutover app with an older version in place, Check for Updates… offers the fork's newest release, downloads, Restart to update installs and reopens on it; with `autoUpdate` true in ui-settings.json it downloads by itself and installs on quit; Release notes opens `github.com/ReinaMacCredy/zeron/releases/tag/v<newest>`. Reina's call (it installs over Zeron.app).
- **U29-M5: shots and pixels.** Take U29-M1's Settings pages side by side with gpui's for the same file; sample accent and theme colours; idle `zeron app frames` 10 s on the Dev with a migrated file (expect 0 with nothing focused).

## After review

The fixes for the 11 findings in `u29-review.md`, following the Lead's rulings. Working tree only: nothing committed or pushed, no Dev launched, no full suite run (the Lead runs those), no release build, no version bump. Each fix has a test that went red with the fix broken and green with it restored (three rounds of breaks, listed under each finding). The section above is kept as it was, apart from the field count, which is now 125 fields plus `accentColor`. Where the two disagree, this section is the current one.

Checks run from `apps/zgx`, with `TMPDIR=/tmp/cloud/tmp`, the seven `ZERON_*` variables unset, and `-j2`:

- `cargo test --bin zeron-zgx -- migration identity about:: engine::manager engine_update dev:: carried_settings auth`: 47 passed.
- The same with `--features cutover`: 47 passed.
- `cargo check --bin zeron-zgx` with no feature, with `cutover` and with `beta`: OK, 16 warnings each, all pre-existing, none in a touched file. I used `check` instead of `build` so the `target/debug/zeron-zgx` binary that U28's Dev runs is never overwritten by a cutover binary.
- No Luau file changed, so no `zgx test ui` was run. My runs left nothing in `/tmp/cloud/tmp`. The `zgx-test-storage-10229-0` there was already present before my runs.

### 1. Quick capture and Appshot chords (medium)

**What changed.** `src/migration.rs`:

- `default_combo(field, mac)` now holds gpui's real defaults for each platform:
  - Quick capture: `option-option` on the Mac, `none` elsewhere (crates/ui `default_quick_capture`).
  - Appshot: `command-command` on the Mac, `mod-alt-space` elsewhere (`default_combo_on`).
  - The older listed spellings stay. The invented `cmd-cmd` and `both-cmd` are gone.
- `combo` returns none for a key that is only a modifier (as a double-tap chord is) and for `none`.
- `keymap(map, mac)` returns `Keys { bound, appshot, left }`. A chord zgx can't bind is never written. It goes into the marker's new `not_carried` map as `keymap.<id>` with its value and the reason.
- A Quick capture cleared to `none` (not the default on the Mac) is carried as zgx's `""`.
- An Appshot shortcut set to `none` is named instead, because zgx's Appshots always have a shortcut (`appshots.configure` ignores `""`).
- On the Mac, gpui reads a recorded pre-chord Appshot key as its default (crates/ui `migrated`), so the migration does the same.
- The runtime uses `cfg!(target_os = "macos")`.
- The fixture `v0.2.132.json` now carries the Mac's real defaults: `quickCapture: option-option` and `captureAppshot: command-command`.

**Tests.**

- `the_other_interface_s_defaults_on_each_platform_stay_defaults` (new): both platforms' defaults, the Mac's other chords, the pre-chord key, `none` for each, `saveFile` and `toggleTray`.
- `combinations_read_as_this_app_writes_them`: now also checks chords and `none`.
- `today_s_file_lands_whole`: no `shell.quick_capture` and no `appshots_shortcut` written.
- Falsified both ways:
  - With the old `combo`, `today_s_file_lands_whole` failed with `"shell.quick_capture": "alt+option"`, which is the reviewed bug, and the two other tests failed.
  - With `option-option` dropped from the Mac's defaults, the defaults test failed.

### 2. A debug cutover build migrates and updates itself (medium)

**What changed.**

- `src/identity.rs`: `updates_itself` and `migrates` follow `release`, as `starts` already did.
- `src/migration.rs`: `asked(identity, switch)` means a debug build migrates only with `ZERON_ZGX_MIGRATE=1` (it read `!= "0"` before).
- `src/about.rs`: `app_feed` gives a debug cutover build no app updater.
- About still shows `App: Zeron` and the fork's release notes for any cutover build, because it now follows `build`.
- `src/main.rs` (wiring): the beta's per-launch carry now runs only in the beta build. Before, `!migrates` would have made it run in a debug cutover build.

**Tests.**

- `identity::tests::each_build_is_the_app_it_says`: a debug cutover build neither updates itself nor migrates, and keeps the Zeron ids.
- `migration::tests::a_debug_zeron_app_migrates_only_when_asked` (new): covers both cases, plus `0`, the beta and dev.
- `about::update_tests::the_zeron_app_updates_itself_from_the_fork_s_releases`: a debug cutover build has no feed.
- Falsified: with `migrates: true`, the identity test and the asked test failed.

### 3. The updater could install gpui over itself (medium)

**What changed.** `src/about.rs`:

- `automatic` is now `updates_itself && ZERON_AUTO_UPDATE`. gpui's `autoUpdate` is not followed, because U27-M14 is still Reina's call, and `auto_update_setting` was removed.
- A released cutover build checks and offers. It downloads only when asked, and it installs only on Restart to update.
- The table row `autoUpdate` is now no-home with that reason, so the marker's no-home count is 40.

**Test.** `the_zeron_app_updates_itself_from_the_fork_s_releases`. Falsified: with `forced.unwrap_or(true)`, it failed.

**Left.** The cutover updater does not refuse an unmarked manifest. That needs a field in the release workflow's `manifest.json` or a distinct artifact name. Both are crates/update and release-script work outside this unit, so the requirement is on the Defaults list below.

### 4. The cutover build refused engine work it owns (medium)

**What changed.** `src/engine/manager.rs`:

- Two new predicates on `Config`:
  - `attach_only()`: the beta and a debug cutover build (`managed && !spawn`).
  - `owns_every_engine()`: a released cutover build (`managed && spawn`).
- `Config::judge`: in an owning build, a stale engine is always this app's to restart, whoever started it.
- `Config::restart_refusal`: the attach-only refusal ("This engine is the Zeron app's…"); otherwise the restart needs a startable engine and an engine that is this app's.
- `zeron_app` takes `starts` as a parameter, so tests can build both kinds.

Callers:

- `src/engine/mod.rs` `follow_session` returns early only when attach-only. A released cutover build restarts to sync after a sign-in on a local workspace, as gpui's `sync_flow_after_auth` switch does.
- `src/engine_update.rs`: the stale check skips only attach-only builds and uses `config.judge`. `engine.restart` uses `restart_refusal`.
- `about.rs`'s restart-to-update still stops the engine for any `follows_bundle` config, so the new bundle's engine starts.

**Test.** `engine::manager::tests::the_released_zeron_app_owns_its_engine_and_the_rest_attach` (new, runs in every build). It checks:

- the owner's predicates, its startable bundle engine, stale and ours (even for an engine with no build id), and a restart allowed for any build;
- attach-only: no start, not ours, refused with the Zeron app's words;
- a development config: only the build it started.

Falsified: with `owns_every_engine` returning false, it failed.

**Left.** The restart flows themselves (the sync restart, the idle stale restart, Restart engine) need a real production engine and a sign-in, so they are Mac proof U29-M7.

### 5. Migrated drafts lasted one run (medium)

**What changed.** `src/migration.rs`:

- `migrate` writes the carried drafts to `migrated-drafts.json` in the app folder (`PENDING`) before the marker.
- `at_launch` returns the drafts carried now, or at a later launch `pending(app)`.
- `seed_drafts(cx, host, app_id, drafts)` (the `main.rs` call gained `cx` and `APP_ID`) seeds only chats where the composer holds no draft. Nothing is duplicated:
  - The marker stops a second carry.
  - A draft zgx holds wins.
  - File copies are reused.
- It then keeps an effect on `chat.composer.{here,text,cargo,drafts}`.
- `held_in` reads screens/chat/shared.luau's shape. Once a carried chat's draft is empty or gone (sent or cleared), `prune` rewrites the file, and the file is removed when the last one goes.
- The effect does nothing once nothing is pending.

I built only the migrated-draft part, not zgx's general draft persistence. The limits:

- Edits made to a carried draft aren't saved: the carried text comes back at the next launch until the draft is sent or cleared.
- zgx's own new drafts still last the run.
- A carried draft for a chat that no longer exists stays pending and is seeded harmlessly each launch.
- Copied files in `migrated-drafts/` are never deleted.

**Test.** `a_carried_draft_comes_back_each_launch_till_it_s_sent_or_cleared` (new): carried, then kept at a launch after the marker, then sent, cleared and held cases, the file rewritten only on a change, and the file gone when empty. Falsified with `keep_pending` skipped, and with `prune` keeping all: it failed both times.

### 6. Code size 12.5 became 12 (low)

**What changed.** `at_or_above` takes the first zgx step at or above gpui's size, else the largest step. So 12.5 becomes 13 (zgx's default, left unwritten), and a size never comes out smaller unless it is past zgx's 16.

**Test.** `a_code_size_comes_out_no_smaller` (new). Falsified with `nearest`: it failed.

### 7. Carried values that don't fit (low), done

**What changed.**

- Pictures use the composer's own list (png, jpg, jpeg, webp), so a GIF or HEIC is a file chip.
- A chip with no mention of its own is numbered after the highest mention.
- The marker's `not_carried` names more values:
  - `uiFontFamily` and `codeFontFamily` this app doesn't offer (`system`);
  - an unknown `mathFont`;
  - `htmlOpenApp` set to another app;
  - rebinds of `saveFile` and `toggleTray`;
  - an unbindable dictation key.
- A dictation shortcut cleared to `""` is now carried as zgx's `""` (none). That is one line in the dictation carry, `more()`'s `toggleDictation` filter. U28's six table rows and defaults are untouched.

**Tests.**

- `drafts_come_across_with_the_files_still_there`: the picture list.
- `chips_are_numbered_past_their_mentions` (new): `[2, 1]`.
- `the_other_interface_s_defaults_on_each_platform_stay_defaults`: the named values.
- Falsified: with the old numbering the result was `[1, 1]`, and with the old extension list the picture assertion failed.

### 8. Dropped drafts named (low)

**What changed.** `drafts()` returns the drafts it left out, keyed by gpui's key:

- an older new chat's draft;
- another draft competing for the new chat's slot;
- a draft whose files are all gone;
- an unreadable `composer-drafts.json`.

The marker keeps them as `drafts_left`, and the log line counts them. The keying itself is unchanged: the newest draft session, or `""` first.

**Test.** `drafts_come_across_with_the_files_still_there` names `draft-old`. Falsified: it failed.

### 9. Marker write failure (low)

**What changed.**

- A new `Refused::Marker` covers a failure to write the app folder, the pending file or the marker. Its log line says the settings were carried, the marker couldn't be written, and the run happens again next launch.
- `keep_file` reuses an identical copy already in `migrated-drafts/`, so a retry makes no second copy.
- An unreadable `composer-drafts.json` is now named in `drafts_left`. It still does not hold the marker back, so its drafts are not tried again.

**Test.** `a_marker_that_can_t_be_written_says_so_and_copies_nothing_twice` (new). The marker is a dangling symlink, because root ignores permission bits. Falsified with `Broken` and with the reuse removed: it failed both times.

### 10. Tests that couldn't catch regressions (low)

**What changed.**

- `every_key_the_other_interface_writes_has_a_row` now parses `UiSettings` from `crates/ui/src/settings.rs` at test time: each field camelCased, or its `rename`, including the non-`pub` `legacy_accent_color` (`accentColor`). That gives 126 keys.
  - Every struct key needs a row.
  - Every row is a struct key or a legacy key (`filesEditorFontSize`, `pullRequestDestination`).
  - The fixture's keys are still checked as well.
- `about.rs` `offer_of` now uses the checker's real channel: `fetch_latest` reads the fork's one feed as Stable, and `current_offer` passes `manifest.channel`. The invented "beta chosen" case is gone, and so is its fixture, `tests/fixtures/updates/beta-newer.json`. The two leaving-beta cases, which are real, stay.

**Tests and falsifications.**

- Completeness: I removed the `homeWidgets` row and the key from the fixture, simulating a new gpui field that the fixture lacks. The old test would pass; the new one failed with "homeWidgets has no row".
- Updater: with `Channel::Beta`, it failed.

### 11. The package script built into the Dev's binary (low)

**What changed.** `scripts/package-zgx-cutover.sh` builds the interface in its own `--target-dir`, `apps/zgx/target/package-zgx-cutover`, by default. Its header says why.

**Test.** `identity::tests::this_build_is_the_one_its_features_name` checks the default. Falsified with the old `$ZGX/target`: it failed. `bash -n` is clean.

**Cost.** The first run is a full release build in a new target dir, which takes more time and disk.

### Files touched in this pass

- `apps/zgx/src/migration.rs`: outside U28's six table rows and defaults, plus the one `toggleDictation` filter line in `more()`.
- `src/identity.rs`, `src/about.rs`, `src/engine/manager.rs`, `src/engine/mod.rs`, `src/engine_update.rs`.
- `src/main.rs`: two wiring lines.
- `scripts/package-zgx-cutover.sh`.
- `tests/fixtures/migration/v0.2.132.json` (two keymap values).
- `tests/fixtures/updates/beta-newer.json`: deleted.
- `SURFACE-CHECKLIST.md`: the cells for Automatic updates switch (App updates), Check for Updates… (Updates) and Draft saved to disk.
- No v2 copies changed.

### Mac proof additions (after U29-M5)

- **U29-M2, amended.** A debug cutover build no longer migrates by itself. Run it once as written and expect no `migration:` line and no marker under `$S/home/Library/Application Support/zeron/`. Then add `ZERON_ZGX_MIGRATE=1`: the line and the marker appear. About shows the engine's updater (no app updater in a debug build), and Version info still says `App: Zeron 0.2.132`.
- **U29-M4, amended.** Run it only after U29-M6 shows the fork's feed marks zgx builds. Until then, Download would install gpui over the cutover app.
  1. With `ZERON_AUTO_UPDATE` unset, a found release is offered and downloads only on Download; with `autoUpdate: true` in ui-settings.json, nothing downloads by itself.
  2. With `ZERON_AUTO_UPDATE=1` set, it downloads by itself and installs on quit.
- **U29-M6: the updater on today's feed, no install.**
  1. Launch the packaged cutover app (U29-M3) with `ZERON_AUTO_UPDATE` unset and gpui's `autoUpdate: true`.
  2. Open About & updates and press Check for Updates….
  3. Note what is offered: today it is gpui's next release, which is why the feed must mark zgx builds.
  4. Do not press Download. Wait 2 min: the log has no `updates: … staged` line and About's flow stays idle.
  5. Quit: the log has no `installed … on quit` line.
  6. Reina present; never sign in.
- **U29-M7: the released cutover app owns its engine.** On the packaged app with Reina present (it is the real engine and account):
  - (a) Signed out on a local workspace, sign in. The log says `signed in on a local workspace; starting it again to sync`, and the engine comes back synced.
  - (b) With the app open and idle, replace `Zeron.app/Contents/MacOS/Zeron Engine` with a newer build. Within 60 s the log says `older than the one on disk`, and the idle engine restarts onto the new one. Compare `ps -o lstart -p $(cat ~/.zeron/engine.lock)` before and after.
  - (c) Restart engine from the rail, on an engine the gpui app started: it restarts and is not refused.
- **U29-M8: carried drafts across launches.**
  1. Set up U29-M1 with a real `composer-drafts.json` copy holding at least two chats' drafts.
  2. Launch with `ZERON_ZGX_MIGRATE=1`, then quit without sending. `migrated-drafts.json` lists them.
  3. Relaunch (no `migration:` line): the drafts are back, each once.
  4. Send one and clear another, then quit and relaunch: only the rest come back.
  5. When the last is sent, `migrated-drafts.json` is gone.
  6. Check the marker's `drafts_left` and `not_carried` against Reina's file.
- **U29-M9: the package script's own target dir.**
  1. Note the mtime of `apps/zgx/target/release/zeron-zgx`.
  2. Run U29-M3.
  3. The interface is built at `apps/zgx/target/package-zgx-cutover/release/zeron-zgx`, and `target/release/zeron-zgx`'s mtime is unchanged.
  4. Note the new target dir's size.

### Defaults Reina should see

- **Automatic install is off in every build unless `ZERON_AUTO_UPDATE` is set.** gpui's `autoUpdate` is not followed, so U27-M14 is still Reina's call.
- **The fork's release feed must mark zgx builds before cutover ships.** This can be a manifest field or a distinct artifact name, with the cutover updater refusing an unmarked manifest. Until then, a released cutover app's Check for Updates… offers gpui's release, and pressing Download would install gpui over it.
- **A debug cutover build** carries nothing over unless `ZERON_ZGX_MIGRATE=1` is set, has no app updater, and only attaches to its engine.
- **The released cutover app owns its engine** as Zeron.app does. It restarts it to sync after a sign-in, restarts a stale idle one by itself, and allows Restart engine whoever started the engine.
- **Code size rounds up** to zgx's next step: gpui's 12.5 becomes 13.
- **Shortcuts:** a gpui double-tap chord that is not the default, and an Appshot shortcut set to "none", are not carried and are named in the marker. A Quick capture or dictation shortcut cleared in gpui is cleared here too.
- **Carried drafts:**
  - Each comes back at every launch until it is sent or cleared.
  - Edits to one aren't kept.
  - One for a chat that no longer exists stays pending.
  - Copied files stay in `migrated-drafts/`.
  - Older new-chat drafts are dropped, as before, and are now named in the marker.
- **The package script builds in a target dir of its own**, so its first run is a full release build.
