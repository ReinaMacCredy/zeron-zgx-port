# Update review

Slice: `crates/update/src/lib.rs`, `crates/update/src/windows.rs`, `crates/cli/src/update_cli.rs` as merged in 225207d78 (none of the three changed after the merge: `git diff 225207d78 HEAD` is empty for them), and `apps/zgx/src/updates.rs` at HEAD. Main question: can any path download or install a build not meant for this app?

| ID | Severity | File:line | Claim |
|---|---|---|---|
| U-1 | high (known, tracked) | crates/update/src/lib.rs:180, :2091-2113; crates/cli/src/update_cli.rs:98-106 | The fork feed's macOS app artifact is the gpui app. A zgx cutover Zeron.app installs it through its own Check for Updates, through a remote `ApplyUpdate` (the merge newly allows that on a Mac), or through `zeron update`. |
| U-2 | medium | crates/update/src/lib.rs:1304 | A bundle already staged in `updates/<version>` is reused without the manifest checksum: any bundle whose `zeron --version` prints that version passes, including a gpui or upstream build. |
| U-3 | medium | crates/update/src/lib.rs:1107, :1138 | An existing `app_root/<version>/zeron` is reused with no check at all (not even `--version`), then made `current` or trialled. |
| U-4 | medium (merge) | apps/zgx/src/about.rs:346 (and :145/:219) with crates/update/src/lib.rs:522-533 | The merge changed `release_base`'s argument from an edge URL to the feed itself. Upstream's new zgx caller still passes `DEFAULT_EDGE_URL`, so the zgx Beta's Check for Updates reads `https://edge.zeron.sh/manifest.json`, not the fork's feed. |
| U-5 | low | crates/update/src/lib.rs:1308, :2122-2126, :651-655 | The desktop app and the engine stage and consume the same `updates/<version>` directory with no coordination. Each can delete what the other is downloading or about to install. |
| U-6 | low | crates/update/src/lib.rs:2077, :1830 | The engine's managed path compares the release with the running engine's version, not the installed `current`. A superseded engine can trial a downgrade when the feed moves back. |

## U-1: the fork feed's macOS artifact replaces a zgx cutover app

Already open as a cutover precondition in `CLOUD-SUMMARY-2.md:44` ("the fork's feed must mark zgx builds before cutover ships"). The UI side is handled: `about.rs` `automatic` (U27-M14) keeps automatic installs off. Reported again for what that note does not cover: two of the three install paths are outside `about.rs`, so a fix only in `about.rs` leaves them open.

Scenario: a released cutover Zeron.app (bundle id `sh.zeron.app`) at version N; the fork publishes N+1 through the current release workflow. `.github/workflows/release.yml:108` runs `scripts/package-macos.sh`, which builds `-p zeron` (gpui) into `zeron-<ver>-macos-<arch>-app.tar.gz` (package-macos.sh:23-26). `mac_app_artifact` (lib.rs:180) names exactly that file. Nothing between download and swap checks which interface the bundle carries: `stage_mac_app` checks only the digest and `Contents/MacOS/zeron --version`.

- Remote: another device's Updates row calls `ApplyUpdate` (apps/zgx/src/updates.rs:363). The engine runs `prepare_this_install` → `InstallKind::MacApp` (lib.rs:2091-2130), which stages and ditto-copies the gpui bundle, then commits by swapping bundles. Before the merge the fork's `apply_inner` refused anything but a managed install ("the desktop app updates from its UI", `git diff 225207d78^1 225207d78`, removed lines 726-732). Upstream's remote Mac apply came in with the merge, so this path is new in the fork, and neither `automatic` nor `app_feed` gates it. It is reachable: `apply_inner` needs `can_apply_remotely`, which for a Mac bundle needs a supervised engine. The cutover app starts production's engine through `zeron_launch::launch` (apps/zgx/src/engine/manager.rs:379-387), the same launcher gpui uses, and that engine's `run_managed` calls `set_managed_restart` (crates/engine/src/managed.rs:242-243). So `running_as_installed_service()` is true.
- Packaging that makes it real: `apps/zgx/scripts/package-zgx-cutover.sh:71` installs the zgx binary as `Contents/MacOS/zeron` under the same bundle id, so the installed app and the feed's artifact both pass every check the updater makes.
- CLI: `zeron update` run from the bundle (update_cli.rs:98-106) stages and `apply_mac_app`s the same artifact.
- Manual: zgx About "Check for Updates…" (about.rs:219 → `desktop::stage_offer`).

Fix: give the zgx app its own artifact identity (a distinct file name, or a manifest field naming the interface), and have `crates/update` refuse a bundle whose identity differs from the installed one. Check it in `stage_mac_app` and again in `prepare_this_install`, not in `about.rs`, so the remote and CLI paths are covered too.

## U-2: a staged macOS bundle is trusted on its `--version` alone

lib.rs:1304: `if staged_binary.exists() && verify_staged_binary(&staged_binary, version).await.is_ok() { return Ok(staged); }`. The manifest's sha256 is never consulted on this path. `apply_mac_app` (1445-1478) and `prepare_this_install` (2118) then ditto the bundle as-is.

Concrete scenarios:
1. The planned U-1 fix itself. If the fork re-publishes version N with the zgx artifact after a gpui N was already staged on a Mac (the desktop checker stages in the background whenever `automatic` is on, and gpui's auto-update is on by default), the gpui stage passes `zeron --version` = `zeron N` and is installed instead of the corrected artifact. The same applies to any re-uploaded asset fixing a bad build under the same version.
2. A shared data dir: the production engine's data dir is `ZERON_DATA_DIR` or `~/.zeron` (apps/zgx/src/identity.rs, `Engine::Production`), and the fork did not change that default from upstream's (not checked against upstream's engine source), so upstream's Zeron.app and the fork's share it. The fork also releases in upstream's version space. An update staged by upstream's app is still in `~/.zeron/updates/<v>` when the fork first stages that same `<v>`. `prune_stale_stages` keeps it because the version matches, and it is installed. The fork's own feed is then replaced by upstream's on the next launch.

Fix: write the verified sha256 (and the artifact file name) beside the stage when it is promoted. Reuse the stage only when they equal `expected_sha256(manifest, mac_app_artifact(version))`; otherwise delete it and download again.

## U-3: an existing headless version directory is reused unverified

lib.rs:1107: `if dest.join("zeron").exists() { return Ok(dest); }`. There is no checksum or version check, and `prepare_install` (2172) also skips the size check for it. The lost-race arm at 1138 accepts whatever another stager left, likewise unverified. The CLI then `apply_headless`es it (update_cli.rs:92-93), or requests a trial into it (55-70); the engine's `apply_inner` does the same through `prepare_install`.

Scenario: a Linux host whose `~/.zeron/app/0.2.140` came from upstream's `curl zeron.sh/install.sh | sh` (same path, `edge/src/install.sh:70`), or from an interrupted or hand-edited install. When the fork's feed offers 0.2.140, that binary becomes `current` without the fork artifact ever being downloaded. Unlike U-2, not even `--version` runs, so a truncated binary also passes until the trial fails.

Fix: the same as U-2. Record the verified digest in the version directory and reuse only on a match. At minimum, run `verify_staged_binary` before reusing.

## U-4: the zgx Beta's Check for Updates reads a URL the merge broke

The fork changed `release_base(edge_url)` from `format!("{edge}/releases")` to returning its argument as the feed (lib.rs:522-533; upstream at `225207d78^2` lib.rs:510-521). The fork's own callers were updated to pass `RELEASES_FEED` (engine lib.rs:1338, cli lib.rs:369, crates/ui lib.rs:296). Upstream's zgx app arrived in the same merge (d898f936e) and still passes an edge URL:

- about.rs:346, `fetch_latest_on(zeron_cli::DEFAULT_EDGE_URL, Channel::Stable)`, the branch every build without a desktop updater takes: the zgx Beta (the build in use today), a debug cutover, and Development. It now requests `https://edge.zeron.sh/manifest.json` (was `.../releases/manifest.json`, where upstream's edge serves its feed). The likely outcome is a 404, so Check for Updates always says it couldn't check. If that URL ever answers, it reports upstream's release, not the fork's.
- about.rs:145/219: a Development build inside a bundle passes `auth::endpoint().edge` to `Updater::spawn_desktop` and `stage_offer`, so it fetches `{staging edge}/manifest.json`.

No wrong install follows from this: Apply in these builds goes to the engine's `ApplyUpdate`, which uses `RELEASES_FEED`. The window's report is wrong, though: it may show upstream's version as available while the engine answers "already up to date".

Smallest fix, and a simplification: since every correct caller must pass `RELEASES_FEED`, drop the `edge_url` parameter from `release_base` and the public fetch/stage functions, and read the constant inside. Then no caller can pass an edge again.

## U-5: desktop and engine share the staging directory without coordination

Both the app process (about.rs:219 → `stage_mac_app`, and `apply_desktop`) and the engine (`prepare_this_install`) use `{data_dir}/updates/<version>`. The transaction guard (lib.rs:1997, :641-646) blocks only while a trial is in progress, not while either side is staging.

- The app holds `Flow::Ready { staged }` for N. Another device's `ApplyUpdate` makes the engine reuse the same stage (1304), ditto it, and delete the version directory (2122-2126). If that trial then rolls back, the app's Restart to update or install on quit runs `apply_mac_app` on a deleted source. The ditto fails and the update shows "failed" until the user restarts the download.
- Two fresh stages of N at once: the second's `remove_dir_all(&dir)` (1308) deletes the first's `.partial` or tarball mid-download or mid-extract, and the first fails.

Both sides verify against the same manifest, so I found no path where unverified bytes get installed; the outcome is a failed update, not a wrong one (lower than the earlier draft's claim). Fix: stage into a per-attempt directory and promote it with one rename, as `windows::stage` already does with `tempdir_in`. Have the consumer, not the stager, delete the stage after use.

## U-6: the engine's managed path compares with the running engine, not what is installed

lib.rs:2077 (`version_newer(&manifest.version, current_version())`) and 1830 (auto-apply) compare with the running engine's compiled version. Meanwhile `from` (2081) is the installed `current`. Scenario: a Linux engine runs 0.2.130 and has not restarted after `current` moved to 0.2.140 (`SupersededRestart` waits for quiescence). The fork's "latest" release then moves back to 0.2.135 (a pulled release). 0.2.135 is "newer" than the running 0.2.130, so a trial from 0.2.140 to 0.2.135 is requested. `transaction::request` (transaction.rs:746-777) only checks for an update in progress and for disk room; it does not compare `from` with `target`. That downgrade runs an older engine on data a newer one wrote, which `offer` refuses on the Mac path for the same reason. The CLI is not exposed in practice: it execs through `~/.local/bin/zeron` → `current` (package-linux.sh:72), so its own version is the installed one. Fix: compare with `installed_version(&kind)`, falling back to `current_version()`, in both places.

## Checked and not a defect

- Checksums: `expected_sha256` makes a well-formed sha256 mandatory for every download (macOS, headless, Windows), with a 1 GiB cap. The manifest and artifacts come from the same HTTPS origin, so the digest protects transport and truncation, not a compromised release. There is no code signature check; that is the design, not a regression.
- Feed: `fetch_latest` is pinned to Stable, so `update-channel.json` cannot select `{feed}/beta`. `ZERON_RELEASES_URL` must be HTTPS (or `127.0.0.1` in a debug build) with no credentials or query. The fork's Windows packages write the fork's own repo into `zeron-update.json` (release.yml:135).
- Downgrade via "leaving beta": `offer` returns `Switch` to an older stable only when the running app version is `-beta*`. The fork publishes no betas, the zgx Beta has no self-updater (`app_feed` → None) and starts no engine, and the remote Mac path reads Zeron.app's own `ZeronVersion`. Not reachable today; it would become reachable if a fork release were built with `ZERON_BETA_VERSION`.
- `apps/zgx/src/updates.rs`: `heard_zeron` hides held and switch offers. `apply_zeron` sends `ApplyUpdate` with no target version, so the engine installs whatever is latest when the call runs; that is upstream's intent ("lands on the newest"). A Retry shown after a failure is not re-gated on `available`, but the engine re-decides through `offer` and refuses Held.
- Windows: `stage` has a per-attempt temp dir, a digest check, a numeric-only version and a `--version` check. `apply` re-verifies the digest, copies then renames with a backup restore, and requires running from the installation. `commit_trial` gained `recover_from_backup`. `prepare_this_install` compares with the installed `zeron-version` file. No defect found.
- Merge sides: the 41 fork lines removed from lib.rs are superseded by upstream equivalents (`service_unit()`, `transaction`, role-aware `publish`, remote `apply_inner`). The only fork behaviour lost is the managed-only refusal in `apply_inner`, covered under U-1. update_cli.rs differs from upstream only in the manual-install message.

## Coverage

- `crates/update/src/lib.rs`: done for all non-test code (selection, offer, fetch, digest, headless and Mac stage and apply, remote prepare, Updater publish, check and auto-apply), plus both parent diffs. Tests at 2300+ were skimmed by name only.
- `crates/update/src/windows.rs`: done (lines 1-330 read, plus both parent diffs); the remaining test helpers were not read.
- `crates/cli/src/update_cli.rs`: done, plus both parent diffs.
- `apps/zgx/src/updates.rs`: done for 1-550 (all logic); tests 660-873 skimmed by name.
- Supporting reads: `crates/update/src/desktop.rs`, `channel.rs` (of_version, base, selected), `transaction.rs` 130-260 (Layout commit and tidy), `apps/zgx/src/about.rs` 120-560, `identity.rs`, `apps/zgx/build.rs`, release.yml, package-macos.sh, package-linux.sh, package-windows.ps1.
- Also read: `transaction::request` (746-777), `crates/engine/src/managed.rs` 36-62 and 215-250, `apps/zgx/src/engine/manager.rs` 195-212, 310-345 and `spawn_production`, and `apps/zgx/scripts/package-zgx-cutover.sh` (bundle layout lines).
- Not reached: the rest of `transaction.rs` (boot steps, trial start, rollback, deadlines). The CLI's Mac and Windows paths skip the in-progress transaction guard that `apply_desktop` has (update_cli.rs:98-115). I did not prove that an outcome goes wrong, because that needs the trial-start logic in `transaction.rs`, which I did not read.
- Static reading only; no app, test, build, network fetch or model was run.
