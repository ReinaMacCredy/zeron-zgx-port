# Surface checklist: shared brief for every region

Goal: a complete, evidence-backed checklist of every user-visible surface in the gpui Zeron app (`crates/ui/src`) and whether the zgx app (`apps/zgx`) already has it, so the port plan stops missing things. The owner has twice had to point out omissions (rail, sidecar, title bar tabs, then the model picker, agent pill, tok/s count, session statistics popover). Small surfaces count: she notices them. Feature lists from memory are what failed; walk the code.

Repo: `/Users/reinamaccredy/Code/zeron-fork`, branch main, working tree as it is now (a peer has uncommitted edits, read them as they are). Paths in your output are repo-relative.

## Hard limits

Read only. Do not edit source, do not build, do not run the app, do not touch git state. The only file you write is your region's part file. No em dashes, no emoji. English.

## Method

1. Your assigned gpui files are in `.maestro/topic/zgx-port/checklist-parts/_files-<region>.txt`. Every file gets accounted for.
2. Enumerate mechanically, from the gpui code outward. `rg -n 'fn render|-> impl IntoElement|-> AnyElement|-> Div|impl Render for' <file>` gives candidate surfaces: every one is a candidate until placed in a row or excluded as an internal helper of a surface that has a row. Then walk closed sets: enums, `match` arms over kinds, tables of labels, action lists, string literals that are button labels, tooltips, menu entries. `rg -n '"[A-Z][a-z]+[^"]*"'` on a file is a fast way to see every visible string.
3. Grain: one row per thing a person can see or do. A button, a chip, a hover action, a tooltip with data, a keyboard path, an empty state, a warning line, a menu item group, an animation she would notice. Not one row per feature. Expect dozens of rows for a region, a hundred is fine. Do not group small surfaces into one row unless they truly share one verdict and one location, and then name each inside the row.
4. Your region usually needs code in the huge shared files too (`shell.rs`, `transcript.rs`, `composer.rs`, `pickers.rs`). Do not read them end to end: grep for your region's names and read those ranges.
5. For each surface, go find the zgx equivalent. Search scope: `apps/zgx/ui/screens`, `apps/zgx/ui/ds`, `apps/zgx/ui/account`, `apps/zgx/src`, `apps/zgx/plugins-builtin`. Not evidence on their own: `ui/templates/`, `ui/demos/`, `ui/gallery.luau`, `*_fixture.luau`, `*_stub.luau`, `ui/tests/`, `plugins-dev/`, `*_tests.rs`.
6. Open the zgx file and confirm it does the same job before saying HAVE.

## Verdicts

- HAVE: same function, wired into the real app. Requires zgx `file:line` plus a short quoted code fragment that proves it, and one clause on what you confirmed.
- PARTIAL: some of it exists. Say exactly what differs (what is there, what is not).
- MISSING: nothing does this job. State what you searched for and where. A search that came back empty is the evidence, so name the terms.
- UNSURE: you read the code and cannot tell without running it. Say what would settle it. Do not use UNSURE to avoid reading.

Traps. A word match is not a HAVE:

- `ui/ds/rail.luau` is a scrollbar, not a nav rail.
- zgx `supervisor` is engine connection code, not the Supervisor.
- `tasks` in `ds/composer_dock.luau` are background shells, not Tasks.
- `Devices` in zgx settings are machines, not simulators.
- `Mission` matches macOS Mission Control.
- A `ds/` component that no screen uses is not HAVE. Check something in `ui/screens` or `plugins-builtin` actually calls it and passes real data. If it is drawn in `ds/` but unwired, the verdict is PARTIAL ("ds only, not wired") or MISSING. `rg` the prop or module name across `ui/screens`.
- Code behind a disabled flag (e.g. `view.rail`, `chat_lanes_enabled`) is PARTIAL with the flag named.
- A plugin feature (`plugins-builtin/git`, `github`) counts, but say it comes from a plugin.

Engine reachability: Luau cannot call engine RPC directly. It calls `ui.call("...")` to the Rust host in `apps/zgx/src`, which calls RPC. So a HAVE needs the whole path to exist. Engine methods are in `crates/rpc/src/lib.rs`. Mention an engine or MCP dependency only when it changes the verdict or the landing.

An earlier inventory exists at `.maestro/topic/integrate-v02136/zgx-inventory.md` (Vietnamese, measured at tag v0.2.136). It is a coverage net only: every row of it that falls in your region must map to one of your rows, but do not trust its verdicts. It is stale: since then zgx gained Settings > Usage (`8f270d149`), wire support for secrets, agent switches, side chats and undelivered sends (`2b543aa53`), and Beta identity (`7d8f233e3`). Rows it marked "not compared in detail" need a real comparison now.

## Landing column (a guess, always)

- `plugin`: reachable with what `apps/zgx/docs/plugins.md` allows: `zeron.place` at a selector or slot, `ui.change`, `pages.add`, `panel.tabs`, menus, `commands`, `service`, using data the plugin SDK exposes (`sessions.read`, `messages.read`, ...). Plugins cannot replace `@app/screens/plugins` or `@app/screens/shell/settings`, and plugins cannot replace the shell screen.
- `template`: only a redraw of existing `ui/screens` or `ui/ds` files with existing host calls (`apps/zgx/docs/templates.md`). A template can overlay `screens/shell/*`, `screens/chat/*`, `screens/panel/*`, `ds/`; never `screens/plugins/`, `screens/templates/`, `account/`.
- `core`: Luau plus a new or changed host call in `apps/zgx/src`, on engine RPC that already exists.
- `engine`: needs a new RPC, engine change, or native host that today lives only in `crates/ui`.

Write it as `plugin?`, `template?`, `core?`, `engine?`, or two with a slash. Leave it `-` for HAVE.

## Usage column

From `.maestro/topic/zgx-port/thread-usage-report.md` (Vietnamese). Tag each row with the group of the feature it belongs to, or `-`:

- A (daily): threads and @thread, HTML mockups and html_render, attaching images and quoted selections, compaction and context controls, sidebar, title bar tabs, pills and tray (Working, Answer, sub-agent), agent profiles, sub-agents, wallpaper/glass/frame/look, composer controls (effort, model picker, slash commands, steer, type to focus, long paste).
- B (real, not daily): computer use, Review button, composer predictions, sidechat and /btw, limits and Usage, swipe nav, Skills.
- C (mostly built, little use): Tasks, Task Center and Mission Control, Supervisor, Inbox and Needs you, PR page and Git panel, Home widgets, Sidecar (read silently, likely undercounted), Terminal, browser annotate, Split.
- D (release ritual or unused): What's New, Docs, Voice and dictation, Device panel.
- O: other named: build and install from head, Dev bundle, provider switch and Add provider.

## Output

Write to `.maestro/topic/zgx-port/checklist-parts/<region>.md`, incrementally as you go so nothing is lost. Exactly this shape, no other tables:

```
## <Region title>

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Short name | crates/ui/src/x.rs:123 | PARTIAL | apps/zgx/ui/ds/y.luau:45 `quoted` has A; lacks B and C | core? | A |
```

Use sub-headings (`### Name`) with their own table of that shape where your region splits naturally. Do not put `|` inside a cell (write "or"). Keep each cell to one or two lines. Verdict cell holds only the one word.

Then:

```
### Coverage notes
- Files with no user-visible surface, each with a one-clause reason (tests, helpers).
- Anything you could not fully check, and why.
- Other surfaces you found that belong to another region (one line each, with file:line) so they do not fall between regions.
```

Every assigned file must appear in a row's gpui cell or in the coverage notes.

Final message: three lines at most: the path, row counts per verdict, and anything surprising. The table is the deliverable, not the message.
