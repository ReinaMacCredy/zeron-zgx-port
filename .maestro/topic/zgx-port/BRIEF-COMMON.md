# Rules for every zgx port unit

Repo: `/Users/reinamaccredy/Code/zeron-fork`, branch `main`. We port the gpui Zeron app (`crates/ui`) to zgx (`apps/zgx`, its own workspace). A person who uses gpui daily must find the same thing on zgx. The bundle is `.maestro/bundle/zgx-port`; the row list is `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (legend on top, Usage A is daily, C rare; line numbers predate merges, locate by symbol). Before starting, check the open upstream PRs your brief names with `gh pr view <n> --repo zeronsh/zeron`; read only, never comment.

## What Reina expects
Habits are requirements, in every unit:
- Type to focus, paste at once, the composer doesn't jump. Steer doesn't interrupt. Stop doesn't kill sub-agents.
- Click outside closes. Actions show on hover. Long paste becomes an attachment. Tokens, not dollars.
- No hard-to-read transparency, Zeron icons, text readable in both themes.
- Reina complains about too many doors, clunky or missing animation, CPU and SSD use, unclear thread state. Idle stays at 0 frames.
- Keep zgx's strengths: 6-pane tree split, Find in chat, private text, plugins, templates, themes, members, zh-Hans.
- Compare with what the real app does. Read `crates/ui` for the numbers and the behaviour, and take a reference shot from an isolated gpui Dev.

Measured color differences matter: on U10 a card 8 levels lighter than gpui's read as "milky" to Reina at once. Sample pixels from your shots and from gpui's, name the difference, and fix it when the cause is ours. Also check several window sizes: a fractional height drew a bright line at one height and not at another.

## Landing order
Luau template or core first, a host action in `apps/zgx/src` when Luau cannot reach it, and the fork of zgx when neither can. Do not split `shell.rs`, `transcript.rs`, `composer.rs`, `pickers.rs`. Do not refactor unrelated code. No Chat/Work toggle, no Mission Control, no Supervisor.

## zgx fork
zgx is forked and developed by us: `github.com/ReinaMacCredy/zgx`, clone `~/Code/zgx`, branch `zeron-fork`, pinned by rev in `apps/zgx/Cargo.toml` and `Cargo.lock`. A row that needs a zgx change is not a dead end:
- Make the change on `zeron-fork` with a test (`crates/zgx/Cargo.toml` has `autotests = false`, register a new test with `[[test]]`). Run the library's `zgx` tests in a clean environment (the seven variables below unset).
- Commit it there, `git push origin zeron-fork`, and change the rev in both `apps/zgx` files (all occurrences). This one push is authorized. Never push anywhere else, never send anything to `zeronsh/zgx`, never change the base of the branch.
- If it is optional polish rather than needed for a row, list it in the report instead.

## Rules for running things
- The shell may inherit `ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID`, pointing at the owner's real store. Prefix every test and app launch with `env -u` for all seven, or `unset` them in a bash script.
- Never use port 27654 or `~/.zeron` by hand, except reading `~/.zeron/ui-settings.json` if the brief says. Never touch Zeron Beta, `target/package-beta`, `target/zgx-lab`, `target/macos-dev66` or Dev 66. Dev bundles stay on a dead edge and skip onboarding: never sign in. Don't touch `.omo/`, `.openidea/`, `skills/`, held branches `feat/desktop-pet`, `feat/typography-scale`, `feat/wait-checkin`, `feat/companion`, `feat/mc-b`, worktrees `app-build`, `ios-build`.
- A Dev engine resumes queued runs on restart with whatever harness the chat is configured for, so a seed that queues a prompt on a real harness (`claude-code`, Codex) spends Reina's quota. Seed and drive with mock config only. Reina's rule (2026-11-07): tests never run a real expensive model. When mock truly cannot produce a row, use a cheap model only (Haiku on Claude, Luna on Codex), named in the report with its turns and tokens. A mock script may carry a model name such as `gpt-5.5` as label data; that is not a real run.
- `git status --short` before edits. A change you did not make means stop and report.
- Build needs `ZIG=/opt/homebrew/opt/zig@0.16/bin/zig`. Luau saves hot-reload on a running Dev. Rust tests from `apps/zgx`: `ZIG=... cargo test --bin zeron-zgx -- <filter>`, full `cargo test --no-fail-fast --tests`. Luau: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli/bin/zgx test ui [test-name]` (filters by test name, not file; 0 passed means the filter matched nothing).
- Strings go in `ui/locales/en.json` and `zh-Hans.json`; `tools/i18n.py merge` regenerates `ui/ds/locale_en.luau` for `ds.*` keys and reformats `"spend": { "title": ... }` in the JSONs: undo that side effect.
- Files v2 keeps a copy of (`ui/templates/zeron-v2/`, among them `ds/sidebar.luau`, `ds/tokens.luau`, `screens/chat/composer.luau`, `screens/shell/init.luau`, `screens/shell/page.luau`) get the same change if it applies, then `ZERON_V2_BLESS=1 cargo test --bin zeron-zgx zeron_v2_is_in_step`.
- Drive: `target/debug/zeron app launch --zgx --mock --n 60`, then `zeron app tree|node|find|click|type|key|scroll|set|command|snapshot|frames|errors|mark|quit --target "Beta Dev 60"` (`docs/app-api.md`). `key` strokes are written `cmd-k`. On zgx, `node` selects: `#id`, `"Name"`, `role:button "Name"`, `a >> b`. `quit` can leave the engine running; if the next launch says "not free", stop `target/zgx-dev60/zeron-engine` only. For gpui reference shots, an isolated `Zeron Dev 72` per `scripts/run-macos-dev.sh`.
- Screenshots: `zeron app snapshot --path <abs>` of your own app only, never `screencapture`. Save under `.maestro/topic/zgx-port/shots/<unit>-*`.
- Real popups: on a Dev, a menu stands in a popup window of its own, so a window `snapshot` does not show it and a node `snapshot` of it shows it on no backdrop. `ZGX_POPUP_WINDOWS=0` draws it inside the window with another tone, so it proves layout and never colour (U15's shots read 14 where Reina sees 35). For pixels of a real popup: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u15lead/popcap <your Dev's pid> <out prefix>` captures each on-screen window of that pid to `<prefix>-<window>.png`. The pid is in `~/.zeron/run/ui-*.json`, by `label`.
- A seeded chat may have a real harness: many-sessions seeds are Codex and Claude. Read a chat's harness before pressing Enter on it; sending is for `mock` chats.
- Pictures and fixtures: generate them or use a file in the repo.
- zsh does not word-split variables; use literal paths or bash scripts. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>` and moving folders to the Trash: don't work around it, list such folders in the report.
- Do not rustfmt `apps/zgx` files. Repo rule on comments: none, except a one-line why a reader could not recover. Add a test only for behaviour with a plausible regression, never for pixel layout; layout is proven with shots.

## Mutation
Working tree only in this repo, nothing committed; no version bump, no push of this repo, no edits to `.maestro/bundle/**` or `crates/**` unless the brief says. You may update verdict cells of the checklist sections you worked on.

## Stop condition
Every in-scope row has a result: done with evidence, or left with the reason. Three failed attempts at one approach: stop that row and report it. Effort is no reason to leave a row.

## Evidence required
Write the report to `.maestro/topic/zgx-port/<unit>-report.md`, plainly:
- Per feature: what changed, how it was proven, at which layer (running Dev, Luau test, Rust test).
- Side-by-side shots gpui versus zgx where it is visual, with sampled colors, and differences named honestly.
- `zeron app frames` over 10 s idle (must be 0) and during the animations of the unit, with the baseline at the previous commit.
- Falsify the important behaviours: break it, see the check fail, restore.
- Full `zgx test ui` and `cargo test --no-fail-fast --tests` against the known red list: host `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`, `fit_tests::a_window_resize_moves_everything_one_way`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`; UI `a settings link (About's rows)`, `About says which Zeron this is`.
- zgx commits made, with their tests. A settings table (gpui `ui-settings.json` key, zgx store key) for any new setting.
- What was not run, rows left, assumptions not verified, folders left behind, incidental findings not fixed.
