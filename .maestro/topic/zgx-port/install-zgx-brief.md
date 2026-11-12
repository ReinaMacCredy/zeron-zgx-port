# Brief: package the zgx app as Zeron.app for Reina's local use

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/install-zgx-report.md`, written as you go.

## Why

Reina wants to use the zgx app day to day now, in place of the gpui `/Applications/Zeron.app` (0.2.132, bundle `sh.zeron.app`, engine pid 11743 on port 27654, data `~/.zeron`, 5.6 GB). Build from local `main` (HEAD 77b1805b0 or later: What's New, first-launch handoff, T3 predictions). No version bump: it stays 0.2.132. No push, no GitHub release.

Our fork only has `scripts/package-zgx-beta.sh`, which makes `Zeron Beta.app` beside the Zeron app (own bundle id, attaches to the Zeron app's engine, never starts it). That is not what Reina asked for. Upstream's branch `origin/zeron/stable-zgx` packages zgx as the stable Zeron.app (`.github/workflows/release.yml`, `zgx-build.yml`, and whatever scripts they call). Read those and bring over the minimum to package locally: a `Zeron.app` with bundle id `sh.zeron.app`, the `zeron://` scheme, the zgx interface as the app, the `Zeron Engine` helper built from our main in release, `zeron` CLI, resources (ui, plugins-builtin, icon, licenses), the engine started/attached the way the stable app does. Commit the script on main (only your paths, `git status --short` first; another background gate may be running cargo, cargo's lock handles it).

## Signing

Check `codesign -dv --verbose=2 /Applications/Zeron.app` and the identities available (`security find-identity -v -p codesigning`). Sign with the same identity as the installed app if present, so Keychain items stay readable; if only ad-hoc is possible, say so in the report (Reina may see Keychain prompts).

## Verify (never on Reina's data)

- Never port 27654, never write under `~/.zeron`, never touch pid 11702/11743 or `/Applications`. Never drive Dev 60-63, 66, 68, 69, 72. Mock only, never signed in.
- Launch the packaged app against a scratch data dir and port (e.g. `ZERON_DATA_DIR` under `target/zgx-install-lab`, its own port, `open -n --env ...`), seeded with a gpui-style data dir copied from a small fixture (not Reina's data), and prove: it starts its engine on that port only (`lsof`), migration runs once and shows the handoff pill, a mock chat sends and replies, predictions setting row shows. Screenshot to `.maestro/topic/zgx-port/shots/install-zgx/`. Quit it by pid.

## Deliver (do not run)

Write `/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/swap-to-zgx.sh` and `rollback-to-gpui.sh`, both not executed by you:
- swap: APFS-clone backup `cp -cR ~/.zeron ~/.zeron-backup-pre-zgx-<stamp>`; quit the Zeron app (11702) and engine (11743) by pid (TERM, wait, KILL after 15 s), also any `Zeron Engine` from `/Applications/Zeron.app`; `mv /Applications/Zeron.app "/Applications/Zeron gpui 0.2.132.app"`; `ditto` the new bundle to `/Applications/Zeron.app`; `open /Applications/Zeron.app`; log every step to `~/Library/Logs/zeron-swap-<stamp>.log`. Must work run detached (`nohup ... &`), since the chat that runs it lives under that engine and dies with it.
- rollback: the reverse (quit zgx app and its engine, move the zgx bundle aside, put the gpui one back, open it). Data backup is not restored automatically; say how in a comment-free echo line.
- `bash -n` both.

## Rules

Do not rustfmt `apps/zgx`. No comments except a one-line why. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. Keep disk above 10 GB.
