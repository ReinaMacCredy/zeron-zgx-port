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
- `TABLE`: every key of crates/ui `UiSettings` (checked against `crates/ui/src/settings.rs:1794` struct, 132 fields plus the legacy `accentColor`) and the legacy keys it still reads, each with a `Persist` home, `InPlace` (zgx reads `ui-settings.json` itself: notifications, `autoUpdate`, `keepAwakeWhileWorking` per U27c, `onboardingCompleted`), `ThemeChoice` (engine's `theme-choice.json`), or `None(reason)`. 92 keys land from today's fixture; 39 have no home, each with a reason (e.g. `splitRatio`: a split's ratios are each tab's own here).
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
