# U29 review: cutover preparation (migration, identity, updater)

Independent correctness review of U29's code in `cad2f88` (U29 parts only) and `6696576`, on `zgx-port-cloud-138`. Findings were formed from the code first; `u29-report.md` was read afterwards to check its claims. Nothing in the repo was edited except this file. No Dev was launched, no full suite was run, nothing was committed or pushed.

Checks run (from `apps/zgx`, `TMPDIR=/tmp/cloud/tmp`, the seven `ZERON_*` variables unset, `-j2`):

- `cargo test --bin zeron-zgx -- migration identity update_tests carried_settings`: 22 passed.
- `cargo test --features cutover --bin zeron-zgx -- migration identity about:: carried_settings engine::manager dev::`: 32 passed.
- The logic behind findings 1 and 6 was checked with line-for-line Python ports of `combo`, `keymap`'s quickCapture branch, `nearest` and `drafts`' keying. Those ports were in the scratchpad and have been deleted.

No high-severity finding. A dev build (no feature) and the beta behave as before (see "Claims checked").

## Findings

### 1. Medium: gpui's default Quick capture shortcut becomes a binding that can't work, for every Mac user

`apps/zgx/src/migration.rs:548` (`default_combo("quickCapture")`), `:559` (`combo`), `:613` (Appshot filter).

- **Failure scenario.** gpui writes every keymap field. Today's default `quickCapture` on macOS is `"option-option"` (crates/ui `settings.rs:2361` `default_quick_capture` → `appshots/shortcut.rs:23`), and `"none"` elsewhere (`NO_HOTKEY`). The migration's list of defaults for that key is `["mod-alt-n", "mod-shift-space", "alt-space"]`, so it reads the real default as a rebind. `combo("option-option")` returns `"alt+option"`, which is written as `shell_keymap["shell.quick_capture"]`. That replaces zgx's default `cmd+alt+n` with a binding no keystroke can produce. A gpui user who never touched the shortcut loses it in zgx.
  - `"none"` becomes the binding `"none"`. zgx spells "no shortcut" as `""`.
  - The same applies to Appshots. `captureAppshot` `"option-option"` or `"shift-shift"` (gpui's Option and Shift chord picks) pass the `!c.ends_with("cmd")` filter and become `appshots_shortcut` `"alt+option"` or `"shift+shift"`. gpui's real Command chord is `"command-command"`; it escapes only because `combo` rejects the word `command`. The listed defaults `"cmd-cmd"` and `"both-cmd"` aren't spellings gpui writes.
- **How verified.** By reading both sides, then porting `combo` and the quickCapture branch: `option-option` → `alt+option`, `none` → `none`, `shift-shift` → `shift+shift`. The fixture `v0.2.132.json` uses `"quickCapture": "mod-alt-n"` and `"captureAppshot": "mod-shift-2"`, not today's defaults, so `today_s_file_lands_whole` stays green.
- **Suggested fix.** In `keymap()`, skip any combination whose key is a modifier word (`command`, `cmd`, `option`, `alt`, `shift`, `ctrl`) or is `none`. Add `"option-option"` and `"none"` to quickCapture's defaults and `"command-command"` and `"none"` to captureAppshot's. A gpui `"none"` could map to zgx's `""` if "cleared" should carry. Put today's real defaults in the fixture's keymap so the test covers them.

### 2. Medium: a debug cutover build does everything the Zeron app does except start the engine, including the one-time migration and self-updating

`apps/zgx/src/identity.rs:86-88` (`updates_itself: true`, `migrates: true` whatever `release` is), `src/migration.rs:841-852` (`at_launch`), `src/about.rs:126,154`.

- **Failure scenario.** Only the engine start follows `release`. Take `cargo build --features cutover`, launched without both `HOME` and `ZERON_DATA_DIR` isolated. The memory notes record three such leaks from hand launches: `zeron-dev-bundle-signin-leak`.
  1. It reads Reina's real `~/.zeron/ui-settings.json` and `composer-drafts.json`.
  2. If no theme is chosen yet, it writes `~/.zeron/theme-choice.json` (`carry_theme`).
  3. It copies the wallpaper into `~/.zeron/new-chat-backgrounds/` (`carried_picture`).
  4. It writes the ui.persist files and the marker into the real `~/Library/Application Support/zeron/`. That is the released Zeron app's own folder (`app_id` `zeron`), so the real cutover later finds the marker and never migrates, and it inherits whatever the debug run wrote.
  5. Run inside a `.app` bundle, the same debug build turns on the app updater against the fork's production feed (`Desktop::start`). Its automatic download follows the real `autoUpdate`, and its restart-to-update stops the engine it is attached to (`about.rs:390`).

  The documented proof U29-M2 isolates `HOME` and `ZERON_DATA_DIR`, so it is safe as written. Nothing in the code stops an unisolated run. The debug beta's attach to port 27654 is older than U29; the writes are new.
- **How verified.** By reading. `of(Build::Cutover, false)` keeps `updates_itself` and `migrates` true. `at_launch` asks only `CURRENT.migrates`. `zgx_script::app_data_dir` (`/opt/zgxsrc/crates/zgx-script/src/persist.rs:31-51`) depends only on `HOME`.
- **Suggested fix.** Make `migrates` and `updates_itself` follow `release` as `starts` does, and let a debug build migrate only through `ZERON_ZGX_MIGRATE=1`. Or have a debug cutover build refuse the default `~/.zeron` unless `ZERON_DATA_DIR` is set explicitly.

### 3. Medium: the cutover updater takes whatever the fork's feed publishes, which today is the gpui app

`apps/zgx/src/about.rs:484-500` (`app_feed`, `automatic`).

- **Failure scenario.** `RELEASES_FEED` (`crates/update/src/lib.rs:520`) carries `zeron-<v>-macos-<arch>-app.tar.gz` of Zeron.app. Nothing in the manifest or the offer tells the gpui app from the zgx one. Until the release workflow publishes the zgx bundle, a cutover app at 0.2.132 offers and installs the next gpui release over itself. With gpui's `autoUpdate: true` it does so on quit, unasked (`automatic` reads it in place).
  - The checklist's U27 note gave exactly this reason ("would install the wrong app") for keeping `automatic: false`, and called it Reina's call (U27-M14, still open). U29 turns it on under cutover without that call being recorded.
  - U29-M4 ("a real update") would install gpui over the cutover app if run before the feed changes.
- **How verified.** Read `Desktop::start`, `Updater::spawn_desktop` → `fetch_latest` (always Stable, the fork's feed) → `offer`. Read the checklist diff in `cad2f88` for U27's reasoning.
- **Suggested fix.** Keep `automatic` false under cutover until Reina decides U27-M14. Also make the cutover updater refuse a manifest that doesn't name the zgx interface (a manifest field or a distinct artifact name), or block the feed until the release workflow publishes the zgx bundle. Put the order (feed first, then a real update) on U29-M4.

### 4. Medium: in the cutover build, the Zeron app refuses the engine work only "the Zeron app" may do

`apps/zgx/src/engine/manager.rs:91-93` (`follows_bundle` = `managed`, true for cutover), `src/engine/mod.rs:190`, `src/engine_update.rs:172,215`.

- **Failure scenario.** `follows_bundle()` was the beta's way of saying "Zeron.app beside me owns this engine". Under cutover, this app is Zeron.app, and three things change:
  - **No sync switch after sign-in.** `follow_session` returns early, so signing in on a local workspace never restarts the engine to sync. gpui offers that switch (`crates/ui/src/shell.rs:3327` `sync_flow_after_auth`).
  - **No stale-engine check.** `engine_update` skips the check entirely.
  - **Wrong refusal.** `engine.restart` answers "This engine is the Zeron app's: restart it from there."

  None of this touches dev or beta builds.
- **How verified.** By reading the three sites. Cutover's config is `zeron_app()` with `managed: true` (`manager.rs:175`).
- **Suggested fix.** Split `managed` into two flags: one for "attach only" (the beta) and one for "this app owns its engine" (a released cutover). Let the second restart to follow a session and restart a stale engine it started. A debug cutover keeps attach-only.

### 5. Medium: migrated drafts live for one run only, and the marker keeps them from coming back

`apps/zgx/src/migration.rs:668,691` (drafts gathered, marker written), `:875-891` (`seed_drafts` into `ui.shared`); `ui/screens/chat/shared.luau:1-6` ("kept for the run, not saved across launches").

- **Failure scenario.** On the first cutover launch, gpui's unsent drafts are put into the composer's in-memory drafts and the marker is written. Quit before sending or opening every chat, and each draft is gone from zgx for good: the next launch is `Refused::Done`.
  - gpui kept them across launches. They survive only in gpui's untouched `composer-drafts.json`, and getting them back means deleting the marker by hand.
  - Older pre-session drafts are also dropped silently, as is the newest one when a `""` draft exists too (finding 8).

  The checklist row says "one not sent then is gone on the next launch". The report's hand-off presents draft migration as done ("a draft zgx already holds wins holds trivially") and doesn't list this as a risk.
- **How verified.** By reading. The behaviour follows from the store being per run.
- **Suggested fix.** Until zgx persists its own drafts, keep migrated drafts in a file of their own in the app folder, read at launch for keys zgx lacks and removed when a draft is sent or cleared. Or leave drafts out of the marker and carry them each launch, minus the ones sent since. At least say it in the log line and on the acceptance list.

### 6. Low: gpui's default code size 12.5 becomes 12 for every migrated user

`apps/zgx/src/migration.rs:379` with `nearest` at `:491`.

- **Failure scenario.** gpui's `CODE_FONT_SIZE_DEFAULT` is 12.5, and gpui writes it into every file. 12.5 is exactly halfway between 12 and 13, and `min_by` keeps the first of equal minima, so the result is 12. zgx's own port of that default is 13, so everyone who never changed it gets code one point smaller than a fresh zgx. The fixtures have only 14 and 15.
- **How verified.** Ported `nearest`: `nearest(12.5, [11..16])` gives 12. Rust's `Iterator::min_by` documents that it returns the first of several equal minima.
- **Suggested fix.** Treat gpui's default as a default: skip 12.5, or break ties upward.

### 7. Low: some carried values don't fit what zgx draws

- **Pictures zgx can't decode.** `migration.rs:816` (`is_picture`) counts `.gif`, `.heic`, `.bmp` and `.tiff` as images. zgx's composer shows only png, jpg, jpeg and webp as pictures ("zgx decodes no GIF or HEIC yet: those are file chips, so a thumbnail never fails", `shared.luau:154-160`). A migrated GIF or HEIC chip is therefore an `image` with a `src` zgx can't decode.
- **Duplicate mention numbers.** `:791-793` and `:770-774`: an attachment without `mention` gets `number = i+1`, which can repeat a sibling's `mention` number.
- **Values dropped without a word.** These go neither to a home nor into the marker's `no_home`:
  - `uiFontFamily: "system"` (gpui's System UI font): `font()` returns none, so zgx stays on Geist.
  - Rebinds of `saveFile` and `toggleTray`: not in `SHORTCUTS`.
  - A dictation shortcut cleared to `""`: `:621` turns it back into the default.

  How verified: by reading.
- **Suggested fix.** Use zgx's own extension list. Number unnumbered items after the highest mention. Name the dropped values in the marker.

### 8. Low: two draft-keying edge cases drop a draft without saying so

`apps/zgx/src/migration.rs:729-747`.

- **Failure scenario.** Every draft session except the newest is dropped. If gpui's file holds both a `""` (canvas) draft and a draft session, `""` sorts first and takes the new chat's slot, and the newest draft session is skipped as a duplicate. `Outcome.drafts` counts only what was kept, so the log reads as if everything came over.
- **How verified.** Ported the keying with `{"": …, "d-new": …, "d-old": …, "chat-a": …}`: `d-new` and `d-old` are both dropped.
- **Suggested fix.** Join the texts that compete for the new chat's slot (or keep the newest by `createdAt`). Count and name the drafts left out in the marker.

### 9. Low: a failure while writing the marker logs the wrong cause and duplicates the copied draft files on the retry

`apps/zgx/src/migration.rs:690-691`, `said` at `:857-869`.

- **Failure scenario.** A full disk or an unwritable folder at the marker step returns `Refused::Broken`. By then the settings files, the theme and the draft copies are already written. The log then says "`ui-settings.json` can't be read (…): nothing carried", which is false. The next launch runs again and `keep_file` makes `2-<name>` copies of every draft file.
  - Related: a broken `composer-drafts.json` doesn't hold the marker back, so its drafts are never tried again, unlike a broken `ui-settings.json`.
- **How verified.** By reading.
- **Suggested fix.** Give the marker-write failure a refusal and a log line of its own. Write the marker before the draft copies, or make the copies idempotent (name each by its gpui id).

### 10. Low: tests that can't catch the regressions they name

- **The completeness check compares against a hand-written fixture.** `migration.rs` `every_key_the_other_interface_writes_has_a_row` compares the table with `v0.2.132.json`, not with gpui's struct, so a new `UiSettings` field leaves it green. Only the marker's runtime `unknown` list would show it. The table does match the struct today: checked by extracting all 125 fields plus the legacy `accentColor` from `crates/ui/src/settings.rs:1794-2057`, with no row missing. The test could read that struct's source, as `each_home_is_read_by_a_script_at_the_default_kept_here` reads the Luau.
- **The updater test exercises crates/update, not zgx.** `about.rs` `a_release_is_offered_as_the_checker_decides` runs only `zeron_update::offer` (outside U29's scope), so no change to zgx's own updater code can fail it.
  - It also sets `manifest.channel = chosen`, a state the fork's checker never produces: `fetch_latest` is always Stable (`crates/update/src/lib.rs:338-341`). The "beta chosen" cases describe a path that doesn't exist.
  - zgx's actual decisions are `app_feed` and `automatic`, which `the_zeron_app_updates_itself_from_the_fork_s_releases` covers.
- **Suggested fix.** As described for each test above.

### 11. Low: the package script builds into the same release binary the Dev launcher runs

`apps/zgx/scripts/package-zgx-cutover.sh:55-58` (default `ZGX_TARGET_DIR=$ZGX/target`).

- **Failure scenario.** The script writes a release cutover build to `apps/zgx/target/release/zeron-zgx`, the binary `scripts/run-zgx-dev.sh:23,46` builds (without features) and then runs. If a packaging run lands between that script's build and its exec, the Dev starts a release cutover binary. Such a binary uses the production edge and sign-in client. run-zgx-dev unsets `ZERON_IPC_PORT` and `ZERON_DATA_DIR`, so it would use port 27654 with `$DEV/home/.zeron`, and it may start an engine there. It needs a race, but the outcome is the one the brief cares most about.

  The script itself is otherwise sound:
  - It does nothing off macOS: it exits before its first write (`:28`).
  - It pushes, tags and uploads nothing.
  - It checks the version, staging marks and the `zeron://` scheme.
- **Suggested fix.** Have the script copy its binary out at once (`ZGX_CUTOVER_ZGX_BIN` to a copy under `target/package-zgx`) and say in its header not to run it while a Dev is building. Or have run-zgx-dev check `--version` and the build kind before it execs.

## Claims in `u29-report.md` checked

Found true:

- Dev and beta builds keep their old values:
  - `app_id` `zeron-zgx` / `zeron-beta`; `application_id` none / `sh.zeron.app.zgx`.
  - The engine rule: the beta's production config has `spawn` false, since `of(Beta, _)` starts nothing.
  - The beta has no app updater (`app_feed` gives none); dev keeps its edge with `automatic` false.
  - The beta's per-launch carry still runs (`main.rs:515`).
  - `carry_with` with `held` = file exists and `worth` = always behaves exactly as the old `carry_into` (dedup included).
- A debug cutover build never starts the production engine. `spawn` comes from `Engine::Production { starts: release }`, `start_if_due` checks `config.spawn`, and `zeron_cli::run` starts nothing.
- No dev build can reach port 27654 or `~/.zeron` through U29. `ZERON_ZGX_MIGRATE` is read only in debug (`dev::switch`), and a dev build's data dir is staging's, which refuses `~/.zeron`.
- Every `UiSettings` key has a row, and 39 have no home. The report says "132 fields"; the struct has 125 plus the legacy `accentColor` (128 rows with `pullRequestDestination` and `filesEditorFontSize`).
- Every `DEFAULTS` value matches its script's `ui.persist` default, including the ones the test skips: `shell_files_width` is `FILES_W` = 660, and `surface`'s default depends on `frosted` (immaterial here).
- The older shapes listed (`filesEditorFontSize`, `pullRequestDestination`, `soundEnabled` → Appshot sound, `accentColor` aliases, pre-Save File keymaps, `mathSize`, `skillsInSlashMenu`) are read as crates/ui `load`/`migrated` read them. The enum spellings carried match gpui's serde names. (Git history isn't in this shallow clone, so shapes older than what `load` handles weren't checked.)
- The two marker claims hold: a broken or non-object file writes nothing, writes no marker and logs it; the marker stops a second run.
- `ui-settings.json` is never written by the migration.
- The updater tests use only fixtures (no network).
- About's Release notes go to `RELEASES_PAGE` under cutover, and `M.RELEASES` otherwise.
- `settings.about.updates_self_description` predates U29 (present at `0eb388e`).
- The rail fix (`math.max(motion.ms(150), 1)`) is correct and harmless for dev builds.
- The package script refuses to run off macOS and publishes nothing.
- The tests pass with and without `--features cutover` (22 and 32 for my filters).

Partly true:

- "as the checker decides it" (finding 10).
- "a draft zgx already holds wins holds trivially": true, but finding 5 is the cost.
- U29-M1's and U29-M2's steps isolate `HOME` and the data dir as they should. Finding 2 is about runs that don't.

Not checked:

- The full suites and the Linux Dev runs.
- The falsifications.
- Mac-only identity behaviour: single instance, `zeron://`, the icon.
