# Brief: U29, cutover preparation: settings and draft migration, app identity, updater

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
SPEC: `.maestro/bundle/zgx-port/SPEC.md` "U29: Phase 7 cutover preparation" ("Settings and draft migration, app identity, updater. Stops before release, push and gpui removal. You will see: A migrated copy of real settings opens on Dev."). This unit stops before any release, any push of the real repo, and any gpui removal.
Memory: `memory/zeron-engine-outlives-app-update.md`, `zeron-update-all-auto-resume.md`, `zeron-public-repo-releases.md`, `zeron-release-v02131.md`, `zeron-zgx-beta-lab.md`, `zeron-dev-bundle-signin-leak.md`, `zeron-draft-nav-and-drafts-section.md`. zgx today: `apps/zgx/src/carried_settings.rs` (U14 onward: carried gpui settings, sets only), `src/updates.rs` and upstream's `screens/shell/updates.luau`, `src/engine_update.rs`, `src/relaunch.rs`, `scripts/package-zgx-beta.sh`, the `beta` feature in `Cargo.toml`. gpui: `crates/ui/src/settings/**` (`ui-settings.json` shape), drafts store (grep `drafts` in `crates/ui`), `crates/update`.
Rows: `SURFACE-CHECKLIST.md` `### App updates`, `### Updates`, and any migration/identity rows (grep "migrat", "bundle id", "identity"). Update verdict cells.

## Behavior to deliver

1. **Settings migration**: on first launch of zgx as *the* Zeron app (not the beta beside it), every `ui-settings.json` key gpui has that zgx has a home for is carried into zgx's store once, with a marker so it never runs twice, and never overwrites a value zgx already holds unless it is the default. Build on `carried_settings.rs` (today it carries some keys on demand); make the table complete: every gpui key, its zgx key, or "no home" with a reason. Clamp and validate as U27 did (conversation width 560 to 1200). Keys gpui writes in older shapes (renamed or nested keys across versions: read `crates/ui/src/settings` history for the shapes) are read too.
2. **Draft migration**: unsent composer drafts per chat (and side chat) from gpui's store carried into zgx's draft store once, with attachments where the files still exist; a draft zgx already holds wins.
3. **App identity**: what the zgx build needs to *be* Zeron: bundle id, app name, icon, URL scheme `zeron://`, data dirs (`~/.zeron` as the real engine's), single-instance, the engine it attaches to (the shipping rule in `src/engine/manager.rs`: production engine, port 27654, never started by a dev build). Make it a build switch (a Cargo feature, say `cutover`, beside `beta`) so today's dev and beta builds are unchanged. Package script changes go in `apps/zgx/scripts/` as a new script or a flag; do not run a release packaging here (macOS only); list the Mac run.
4. **Updater**: the zgx app as the one that updates itself (today "this app isn't what updates", About): with the cutover feature, Check for Updates… and the update stack drive `crates/update`'s channel for the app, and the engine's own update stays as `engine_update.rs` does it. Prove the decision logic with tests against fixture manifests (no network).

Fixtures: copies of `ui-settings.json` shapes, written by hand from gpui's code, in `apps/zgx/tests/fixtures/migration/` (several versions, an empty one, a broken one). Never read `~/.zeron` here (it does not exist in the cloud anyway). The run against a copy of Reina's real `ui-settings.json` on a Dev is a Mac proof: write its exact steps (copy to a scratch data dir, launch Dev with the cutover feature against it, check which keys landed), never `~/.zeron` itself.

## Keep

Dev and beta builds behave exactly as today without the feature. Never sign in. No push, no tag, no version bump (0.2.132 stays).

## Owned scope

`apps/zgx/src/carried_settings.rs`, new `src/migration.rs` (or split as you see fit), `src/updates.rs`, `src/engine/manager.rs` (feature-gated), `src/main.rs` (wiring only), `apps/zgx/Cargo.toml` (the feature), `apps/zgx/scripts/`, `ui/screens/settings/about*.luau` and the update stack as needed, fixtures, tests, locales. Excluded: `crates/**` except reading; `.maestro/bundle/**`; release scripts at the repo root.

## Proof

Rust tests: migration over each fixture (keys landed, defaults not overwriting, marker stops a second run, broken file leaves the store as it was and says so in the log), draft migration, identity values under the feature and without it, updater decision against fixture manifests. `cargo build` with and without the feature (debug only; never `--release`). Luau tests for any UI change (About's wording under the feature). Falsify two. Mock Dev launched with a migrated fixture copy as its data (the cloud version of "A migrated copy of real settings opens on Dev"): show the carried settings in Settings. Mac list: the real-copy run, the packaged identity, a real update.

Report: `.maestro/topic/zgx-port/u29-report.md`, `## Mac proof list` U29-M1... Working tree only, nothing committed.
