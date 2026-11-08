# Brief: U13, Phase 1 new project picker

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`.
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, section `### New project picker` under `## Sidebar`, and any row elsewhere that points to it. Update the verdict cells of the rows you work on.

## Behavior to deliver

A person who adds projects in gpui daily finds the same picker on zgx (`crates/ui/src/shell/spaces.rs` is the reference):
- The 720 px two-pane card on the Folders step, with the rail beside the browser: Pinned, Recent (parent folders of this device's projects), Locations (current one selected, tooltip path).
- Row hover buttons: New folder inside, Pin or Unpin, Add, Open. The "Added" tag on a folder that is already a project.
- New folder: button with its shortcut, the inline row that behaves like a rename, animating in and out, the error fading under it, the git init toggle, the query offering "Create folder X in Y", and "Update Zeron on this device to create folders" for older hosts. It calls the engine's existing `CREATE_FOLDER` with `gitInit`; add a host action in `apps/zgx/src` for it, and read how older hosts are detected.
- Show hidden folders with Cmd+Shift+.
- Drop a folder from Finder, with the "Drop to add project" overlay. `ds/drop_overlay.luau` exists; whether zgx delivers external paths to a palette is for you to find out. A real Finder drag cannot be driven: prove what can be, name the rest for Reina's hand.
- A single device skips straight to Home. Open and close motion as gpui's. Index status "Indexing..." or "Searching...".

The remaining rows of the section, HAVE ones included: compare them and correct any wrong verdict.

## Keep

- Everything in the section already HAVE: Cmd+Shift+N, a page of Cmd+K with Back, devices, locations, descend, "This folder", clone, path entry, search under Home, index warm and release.
- `new_project.test.luau` and the sidebar's New project entry from U12.
- Pin settings carried: a pinned folder set in gpui (`project_folder_pins` in `ui-settings.json`) arrives through `carried_settings.rs`. Add it to the report's settings table.
- zgx's strengths: private text, plugins, templates, themes, members, zh-Hans. Strings go in both locales.

## Performance

A folder with thousands of entries scrolls without a hitch, and typing a query does not stall (measure both with `zeron app frames`, base at HEAD). Idle stays 0 frames with the picker closed, and with it open and the caret parked say what it reads. No index or folder work while closed.

## Upstream PRs to read first, read only

Look for open PRs touching `add_project.luau` or the picker. Name overlaps in the report.

## Owned scope

`apps/zgx/ui/screens/shell/add_project.luau`, the pieces of `ds/command_palette.luau` it needs (other palettes must not change), `apps/zgx/ui/account/projects.luau`, a host action in `apps/zgx/src`, `ui/locales/*`, `carried_settings.rs`, the v2 copies where one applies, and tests that assert old behavior. A zgx fork change under the common rules if needed.
Excluded: `screens/shell/{frame,art,page,folder_tab,rail}.luau`, `ds/sidebar.luau` unless a row cannot land without it (then say why), `crates/**`, `.maestro/bundle/**`.

## Proof

Base is HEAD at start. Your Dev is n 62 (`zeron app launch --zgx --mock --n 62`, label `"Zeron Beta Dev 62"`). Dev 60 and Dev 61 are Reina's windows: never drive them, and each of your saves hot-reloads them, so take baselines before your first edit. gpui reference shots from an isolated `Zeron Dev 72`; start from a fresh data folder, since its current one came from the incident in `u12-report.md`.

The SPEC's check: the picker creates a folder on Dev. Prove on disk inside your Dev's own folder that the directory exists, with `.git` when the toggle is on and without when off, and that the error shows on a name that already exists or cannot be made. All folder creation stays inside `target/zgx-dev62`: point the browser there.

Set zgx beside gpui for: each step, rail with and without pins, hover buttons, New folder open and with error, hidden on and off, Added tag, drop overlay, both themes, with art under it and without. List each difference by name, with sampled colors.
Falsify the behaviors that could regress: break it, see the check fail, restore.
Tests: full `zgx test ui` alone, then `cargo test --no-fail-fast --tests`, against the known red list. `ZERON_V2_BLESS=1` for v2 copies.

Report: `.maestro/topic/zgx-port/u13-report.md`, shots `.maestro/topic/zgx-port/shots/u13-*`. Working tree only, nothing committed. Quit your Dev at the end and name folders left behind. Refer to Reina by name or they/them.
