---
name: zeron-fork-worktree-and-dev-bundle
description: "In zeron-fork, peers edit the shared checkout live (their WIP may not compile and `git checkout -b` moves their branch too); since 2026-10-18 work in the main checkout by default whatever the size, and take a worktree (own CARGO_TARGET_DIR) only when another thread is already working there, and verify in an isolated Zeron Dev N.app bundle instead of killing the running app; when synthetic clicks fail, seed via rpc_probe, use ZERON_OPEN_DIALOG knobs, and capture with screencapture -l <winid>"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9fc1e09f-f5a5-4e6a-8549-3c0f02babad1
  modified: 2026-10-24T19:52:36.143Z
---

Learned 2026-09-17 while building the chat-background setting on `feat/chat-background`;
target-dir rule corrected the same day by the fork-rewind session; the input-free proof
path added the same day by the model-switch-warning session.

- The main checkout `~/Code/zeron-fork` is shared with live peer sessions. Mid-session,
  `composer.rs`/`state.rs` were modified by a peer and did not compile, and my
  `git checkout -b` had silently switched their branch as well.
- 2026-10-18 (Reina, SSD pressure: 11 worktrees, ~600 GB/day written by builds): the main
  checkout is the default again whatever the size of the change; a worktree only when another
  thread is already working there (`git status --short` shows changes you did not make, or
  Reina says so). AGENTS.md "Where to work" holds the rules (path-only commits, `cargo check`
  while iterating). The worktree recipe below applies only to that case.
- Worktree recipe: `git worktree add .maestro/worktree/<slug> -b <branch> main` and build there with
  `CARGO_TARGET_DIR=<worktree>/target` (a cold target dir takes ~10 min for `cargo build -p zeron`;
  start it in the background before editing). Pointing the worktree at the main
  `target/` reuses deps but collides: a build in the main checkout (a peer, or your own
  base-check `cargo test`) overwrites `zeron_proto` and the worktree's engine then
  compiles against the other tree's proto (details in [[zeron-fork-fmt-and-test-gotchas]]).
  Switch the main checkout back with `git checkout <branch>`
  (branch form is allowed; the dcg hook blocks `git checkout <ref> -- <path>`).
- Never kill the running Zeron app: the Claude session itself runs inside it. Peers already run
  `target/macos-dev` .. `macos-dev6` (ports 49777..49782; check `lsof -iTCP -sTCP:LISTEN`).
  Make a fresh bundle the way `scripts/run-macos-dev.sh` does but under `target/macos-devN`,
  bundle id `sh.zeron.app.devN`, its own `ZERON_DATA_DIR` and `ZERON_IPC_PORT` in the plist
  `LSEnvironment` (plutil-replace CFBundleIdentifier/Name/DisplayName too), `ZERON_HARNESS=mock`
  for free chats, seed `data/ui-settings.json` from `~/.zeron/ui-settings.json` (the background
  image path is absolute), ad-hoc codesign, then `open` the .app. `install` over the binary of a
  running bundle is fine; `pkill -f macos-devN` only ever kills your own bundle.
- `screencapture -x /tmp/shot.png` works from the Claude shell (Screen Recording is granted).
  `screencapture -x -o -l <CGWindowID>` captures ONE window even when a Little Snitch prompt or
  another app covers it; get the id with a 10-line swift `CGWindowListCopyWindowInfo` filter on
  the bundle's pid (`/tmp/winid <pid>` that day; 2026-09-19 rebuild at `/tmp/zeron-tools/winid`,
  the option is `.optionOnScreenOnly`, and `/tmp/zeron-tools/winat <x> <y>` lists the windows
  stacked under a point). `FetchToolBlob {blobRef:"<chat>/<part>.diff"}` over rpc_probe returns
  a tool's diff from the bundle's own run journal (write-diff session, 2026-09-19).
- `maestro work start <id>` on a parentless card is gated by policy-breakdown: pass
  `--atomic-reason "<why>"` for a one-card change, and `work done` needs `--claim/--proof`.
- Driving a dev bundle (learned 2026-09-17): every Zeron instance is process name `zeron` in
  System Events, so `tell process "Zeron Dev 4"` resolves to an arbitrary instance (keystrokes
  landed in a peer's Dev 3). Activate by `open <bundle>.app`, confirm the menubar app name in a
  capture, then drive with a CGEvent click helper (swiftc a 15-line `cgclick x y`); System
  Events `click at` does not register in GPUI. Points = capture px / 2. `ZERON_HARNESS=mock` only
  holds until a picker tab switch; picking the Claude tab spawns real Claude Code. Fresh bundles
  trigger Little Snitch prompts (npmjs for the pi-acp adapter, models.opencode.ai, chatgpt, gh);
  Cancel creates no rule, leave rule choices to Reina; a stale prompt keeps covering the screen
  after its process ends.
- Before any CGEvent click (2026-09-17, rewind session): run `/tmp/cgdisplays` (CGDisplayBounds
  helper) and check which display a capture came from. The built-in display is CG display 1 at
  origin (0,0), 1512x982 points; the 4K screen sits above it at (-81,-1080). `screencapture -D 2`
  captured the built-in display that day, and a click at (800,900) landed in Reina's live
  production Zeron composer while she was typing. If a capture shows her actively typing, stop
  driving and hand the dev bundle over instead. `/tmp/cgkey text|key` (CGEvent keyboard helper)
  exists for typing; osascript keystrokes and assistive access are both denied.
- CGEvent clicks are not guaranteed to arrive (model-switch session, 2026-09-17): five clicks on
  a Dev 6 button at verified coordinates never registered while one earlier click scrolled
  Reina's window; cause unconfirmed. Budget one attempt, then switch to the input-free path:
  1. Seed the bundle's engine over its IPC port with the generic probe
     (`cargo build -p zeron-rpc --example rpc_probe`, then
     `rpc_probe ws://127.0.0.1:<port> <Method> '<json>'`): `LocalDevice '{}'`, `Mutate`
     `{"op":"createSpace", spaceId, deviceId, path, name, gitDetected}` (the tag key is `op`,
     not `kind`; `missing field op` otherwise), `Mutate {"op":"createChat", chatId, spaceId,
     config:{harness:"mock",model:null,reasoning:null,modelOptions:{},sandbox:"workspace-write"}, cwd}`,
     `Mutate {"op":"renameChat", chatId, title}`, `QueueCommand {chatId, command:{kind:"run", messageId,
     request:{prompt, cwd, sandbox:"workspace-write", autoApprove:true, attachments:[], harness/model/
     reasoning/resume/worktree/branch: null, modelOptions:{}}}}` (mock answers in ~1s), and
     `WatchDocMessages {chatId} --stream 1` to read entries back (`reset` array).
  2. Relaunch with a capture knob: `open --env ZERON_OPEN_DIALOG=<model|model-switch|rename|delete|add-space> <app>`;
     `ZERON_OPEN_PICKER=model|traits|repo|branch` opens a picker at boot;
     `ZERON_OPEN_ROUTE=settings/<shortcuts|appearance|...>` boots straight into a settings page
     (follow-up-behavior session, 2026-09-17). Knobs are read in `Shell::new` and fired from
     `on_state_changed` or the Ready render.
  2b. `/tmp/cgkey text` only landed after re-activating the bundle with `open <app>` right before
     typing (confirm with `lsappinfo front`), and it still dropped characters ("font" arrived as
     "th"); a first attempt without the re-activate navigated the app away instead.
  3. Add `--env PATH=/usr/bin:/bin:/usr/sbin:/sbin` so the opencode/claude/codex CLIs are not
     discovered and no network prompt fires.
  4. A mutation sent seconds before `pkill` of the bundle can be lost (one setChatConfig plus its
     system entry did not survive a SIGTERM); send, wait, capture live, then restart.

- Fresh bundles have NO network (usage-mini session, 2026-09-17): Little Snitch flags the
  ad-hoc-signed binary as "no code signature" and auto-denies every connection after 10s
  (registry.npmjs.org, then the usage probes), so `ListAgentAccounts {forceUsage:true}` on the
  bundle's own engine returns `usageWindows: []` for every account. Do not answer the prompt;
  Reina owns the rules. For a UI-only proof that needs live engine data, launch the dev bundle
  with `ZERON_IPC_PORT=27654` (the production engine's IPC port; `lsof -nP -iTCP -sTCP:LISTEN |
  rg zeron` lists it): the UI attaches to that daemon instead of embedding one, gets real
  accounts/usage/chats read-only, and no adapter install fires. Quit it after the capture.
  Also: pick the IPC port with `lsof` first — 49783 and 49790 were already taken by peers' Dev 7/8
  bundles and my UI silently attached to Dev 8's engine.
- 2026-10-16 (html-visuals compare): the no-network note above is stale; an ad-hoc Dev 40 built
  from an older upstream base loaded github.com and began auto-downloading the latest release,
  which installs over that Dev bundle on quit. Put `ZERON_AUTO_UPDATE=0` in the plist
  LSEnvironment for any Dev bundle built from a branch, and `kill -9` (not quit) one that is
  already downloading. The updater targets the running bundle only, never /Applications.
- `ZERON_OPEN_DIALOG=user-menu` opens the bottom-of-sidebar account menu once the first usage
  probe lands (added on feat/usage-mini).

- Bundle numbers collide (pinned-summary session, 2026-09-17): `Zeron Dev 9` did not exist
  at session start but a peer created and launched it minutes later, and my `install` over
  its binary replaced THEIR binary on disk (the running process kept the old inode). Before
  assembling `macos-devN`, check `[ -e target/macos-devN ]` and `pgrep -f macos-devN` in the
  same command as the install; on a hit, take the next number. A knob that needs a selected
  chat plus a surface can do its own choreography from the Ready render (`=summary` adds a
  browser tab, closes the pane, opens the card) — the one CGEvent click attempt only
  activated the window.

- Guard every CGEvent click with the front app (tool-file-host-read session, 2026-09-19):
  `open <bundle>.app; sleep 1.5; case "$(lsappinfo info -only name $(lsappinfo front))" in
  *"Zeron Dev N"*) click;; *) skip;; esac` in ONE command. A Little Snitch prompt/popover or
  a peer's freshly launched Dev bundle took the front between capture and click twice that
  session; the guard kept the click off them. Little Snitch main app in front = Reina is at
  the machine, stop driving. `until [ "$(... | rg -c X)" = "0" ]` never exits on zero
  matches (`rg -c` prints nothing, exit 1); test with `rg -q` instead.
- `ZERON_MOCK_READ_FILE=<path>` (added 2026-09-19 on feat/tool-file-host-read) appends one
  Read chip to a mock run: the input-free way to put a file badge on screen. Mutate ops are
  tagged `"op":"createSpace"|"createChat"|...` (rpc.rs MutateParams), not nested keys.

- Split-on-canvas proof (2026-09-22): `ZERON_OPEN_ROUTE=new` pins the new-session canvas
  (sets `auto_selected`, no boot landing) and `ZERON_OPEN_DIALOG=split` drops the first
  sidebar session on the right of whatever is focused, canvas included; seed two chats via
  rpc_probe after launch. `/tmp/zeron-tools/mkdev21.sh` builds Dev 21 (port 49801) from the
  split-on-draft worktree binary. One guarded `cgdrag` row->zone attempt navigated the
  bundle to Settings instead of dropping; do not retry pointer drags, use the knob.
- Shell-level tests that reach `schedule_save` (any `on_state_changed` with chats synced)
  panic with "no state of type HistoryColumnPreferences" under split.rs's `init` fixture;
  put them in `shell/tabs.rs`'s `strip_regressions` whose `setup` inits settings,
  draft_store and history. tabs.rs is HEAD-dirty for rustfmt (394 lines): never pipe it
  through rustfmt, restore with `git show HEAD:` and re-insert the block.

- 2026-10-25: `open` on a freshly built `ZERON_DEV_BUILD_ONLY` bundle came up WITHOUT its plist
  LSEnvironment (data dir stayed empty, no port 498xx) and the UI attached to the production
  engine on 27654, showing Reina's real chats. Always confirm the bundle's own port is listening
  before driving; if not, kill it and run `<app>/Contents/MacOS/zeron` directly with
  ZERON_DATA_DIR/ZERON_IPC_PORT (plus knobs) in the environment. Kill its `Zeron Engine` and
  claude children by pid afterwards; `pkill` on the UI binary leaves them. It happened again
  after a rebuild later that day; `open --env ZERON_DATA_DIR=<root>/data --env
  ZERON_IPC_PORT=<port> --env ZERON_AUTO_UPDATE=0 <app>` (what run-macos-dev.sh does) came up
  isolated. Check with `zeron ui list` (dataDir/ipcPort per label) before any click. That day
  `screencapture -l <wid>` failed ("could not create image from window"); `zeron ui snapshot
  '{"path":"/abs.png"}' --target "Zeron Dev N"` (optional `rect`) works and needs no window id.

**Why:** a blanket build/test in the shared tree fails on peer WIP, and a branch switch there
moves every peer's next commit; a shared target dir cost a full rebuild mid-feature; an hour went
to clicks that never arrived before the RPC + knob path proved the model-switch dialog in the app.

**How to apply:** at session start in this repo run `git status --short` and `git worktree list`;
work in the main checkout; take a worktree only when another thread is already working
there. When the work is
verified, run the merge gate in the repo's `AGENTS.md` (added 2026-09-22, commit f73578fa):
no peer-dirty overlap + clean merge + touched-crate build green -> merge, then remove the
worktree, branch and Dev bundle in the same hand-off; otherwise report and leave the branch. For an in-app proof, seed
with rpc_probe and use knobs + `screencapture -l` before spending more than one try on pointer
input. See [[zeron-fork-fmt-and-test-gotchas]].
