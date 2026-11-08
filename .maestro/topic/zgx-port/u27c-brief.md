# Brief: U27c, built-in plugins list (nine, all on)

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
Spec: `DECISIONS.md` "2026-11-08" (Built-in plugins, all on by default; Reina: "bật full") and after-merge item 3; mockup `mock/after-merge.html` section 3: Settings > Plugins lists nine built-ins, each with a one-line description and a "Built-in" tag: **Review** (header button, findings in chat), **Usage** (Usage page and the limit ring on the rail), **Home widgets** (widget grid under New thread), **Keep awake** (the machine does not sleep while an agent runs), **Appshots** (app capture shortcut into chat), **Predictions** (ghost text in the composer), **Browser annotate** (notes on a web page for the agent), **Device** (simulator / emulator panel, U28), **Voice** (mic instead of typing, U28). All on by default; turning one off hides its buttons and pages.
Memory: `memory/zeron-keep-awake.md`, `zeron-home-widgets.md`, `zeron-composer-predictions.md`, `zeron-browser-annotate.md`, `zeron-appshots-synara-clone.md`, `zeron-usage-page.md`, `zeron-device-panel.md`.
Rows: `SURFACE-CHECKLIST.md` the Plugins settings rows (grep "Plugins" under `## Settings`), and each of the nine features' own on/off rows. Update verdict cells.

## Behavior to deliver

- Settings > Plugins shows a **Built-in** group with the nine, in the mockup's order and words (both locales), each with its switch, all on by default. A built-in cannot be uninstalled.
- Each switch gates its feature's doors: off removes its buttons, rail entries, pages, menu and palette entries, shortcuts, and settings pages (the feature's own Settings page hides, or shows only "Turned off in Plugins" with a link: pick one and say which). On brings them back at once, no reload. The setting survives a reload and lives in one store key per built-in; if gpui has a matching `ui-settings.json` key (for example Keep awake, Predictions, Appshots enabled), carry it in `src/carried_settings.rs` and give the table.
- Review: U27b makes it the plugin; here it is listed and its switch gates it (coordinate through the same key U27b reads; if U27b has not landed, read its report).
- Device and Voice are listed with their switches; their bodies are U28. Their switch gates whatever doors exist today (if none, the switch is stored and inert, say so).
- How built-ins are made: read `src/plugins/mod.rs` (`builtin_dir`, `SetBuiltinPlugins`), `plugins-builtin/{git,github}` and `ui/screens/plugins/` (its `builtin` flag). Prefer one mechanism for all nine (a built-in manifest per feature whose enabled state core reads, or a core list shown in the same group); say which and why. Keep the cost of the list off the shell's mount path (CLOUD-SUMMARY: the mount sits near the 500 ms script budget on this Linux build; load lazily).

## Keep

Existing plugins' page and Templates; git and github built-ins as they are (they may join the Built-in group if they already show as built-in; do not add switches that break them). Idle 0 frames. Habits.

## Owned scope

`ui/screens/plugins/**`, `ui/screens/settings/**` (gating only), each feature's door sites (rail, composer predictions, appshots, keep awake, home widgets, browser annotate, usage), `src/plugins/*`, `src/settings.rs`, `src/carried_settings.rs`, `plugins-builtin/` (new manifests), fixtures, tests, locales, v2 copies. Excluded: `crates/**` (name engine needs), `.maestro/bundle/**`.

## Proof

Luau tests: nine listed in order, all on in a fresh store; each switch off hides at least its main door (one assertion per built-in) and on brings it back without a reload; a reload keeps an off switch. Rust tests for carried keys and any host change. Falsify two. Mock Dev: turn Usage off and see the rail entry go; idle frames. Shots to the Mac list.

Report: `.maestro/topic/zgx-port/u27c-report.md`, `## Mac proof list` U27c-M1... Working tree only, nothing committed.
