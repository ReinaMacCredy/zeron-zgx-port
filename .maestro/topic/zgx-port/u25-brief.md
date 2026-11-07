# Brief: U25, Phase 3 tools

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U24 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`:
- `## Sidecar, right panel, files, terminal, browser, project actions`: `### Right panel (surface host)`, `### Files pane`, `### Terminal`, `### Browser`, `### Project Actions` (Sidecar was U14).
- `## Chat header and transcript`: `### Computer cards in the transcript`, `### Review` (if U24 left them).
- `## Text annotations and browser element annotations`: `### Browser annotate: entry and shortcut`, `### Browser annotate: macOS tools (T3 port, overlay.ts)`, `### Browser annotate: what is captured and delivered`, the rows U22 left.
- `## Native hosts`: `### Computer use`, `### UI driver`; `## Settings`: `### Computer use`, `### Code review`.
- `## Working row, pills, composer, footer`: `### Review chip`.
Order rows by the Usage column: A first, then B; C and D only if cheap, else left with the reason. Update the verdict cells of the rows you work on.

## Behavior to deliver

SPEC: "Computer use, Review, Terminal, right panel, files, browser annotate, driver rest", files "edit panel, create shared crates". Reina works in the right panel daily: files tree and viewer, terminal tabs, browser tabs, the review button and its outcomes, project actions; computer use is driven by agents on Reina's Mac. Reference: `crates/ui/src/panel*`, `crates/ui/src/files/**`, `crates/ui/src/terminal*`, `crates/ui/src/browser/**`, `crates/ui/src/review*`, `crates/ui/src/computer/**` (or where computer use's host lives), `crates/mcp/src/ui_driver*`. Memory notes in `.maestro/topic/zgx-port/memory/`: `zeron-computer-use-index` and the notes it links, `zeron-review-button`, `zeron-review-outcomes`, `zeron-agent-terminal`, `zeron-terminal-tabs`, `zeron-sidecar-terminal-dock`, `zeron-footer-terminal-button`, `zeron-browser-annotate`, `zeron-native-browser-control`, `zeron-agent-project-actions`, `zeron-canvas-right-pane`, `zeron-ui-driver`, `zeron-git-panel-ux`.

Native hosts: computer use and macOS browser annotate are native in gpui (`crates/ui`). "Create shared crates" means their gpui-free core moves to a crate both apps use, not a copy. In the cloud you cannot build `crates/ui` nor run macOS code: move only what is plainly gpui-free and compiles on Linux under `cargo test -p <new crate>`, wire zgx to it behind `cfg(target_os = "macos")` where the host is macOS-only, and leave `crates/ui`'s switch to the new crate as a minimal mechanical edit with `cargo check -p zeron-ui` on the Mac list. If a native host cannot be moved without compiling macOS code, leave its rows PARTIAL with a plan (files, functions, order) on the Mac list instead of guessing.

Habits, each proven by a Luau test where one can prove it:
- The panel opens and closes without moving the transcript; its tabs keep their state over a reload.
- Terminal: typing goes to the terminal while it has focus, Esc and Cmd shortcuts as gpui; a terminal tab's process survives switching chats.
- Files: open at a line from a link (U24's), search, Add to chat.
- Review: the button runs a mock review and the outcome rows show.
- Idle 0 frames with the panel open at rest, terminal idle included.

## Mock

Mock seed for review outcomes, computer cards, browser tabs on local files (no network), project actions. Never a real model; never drive Reina's real screen.

## Keep

U14's Sidecar and the panel's home as landed, U15 to U24. zgx's strengths: the 6-pane tree, Find in chat, private text, plugins and their panel slots, templates, themes, zh-Hans. Too many doors: name any second way and which you kept.

## Owned scope

`apps/zgx/ui/screens/panel/**`, `screens/files/**`, `screens/browser/**` or wherever the browser lives, `ds/*` for these surfaces, `apps/zgx/src/terminal.rs`, `apps/zgx/src/previews.rs` and other `apps/zgx/src/*` as needed, new crates under `crates/` for moved hosts, a minimal adapter edit in `crates/ui` for a move, v2 copies, fixtures, tests, locales. Excluded: `.maestro/bundle/**`, `ds/sidebar.luau`, the rest of `crates/**`.

## Proof

Luau tests per habit and per row family; Rust tests for host actions and any new crate. Falsify the terminal focus rule and the panel's reload memory. Visual parts and everything needing macOS (computer use on a real screen, overlay.ts annotate, WKWebView, Accessibility and Screen Recording permissions) go to the `## Mac proof list` with steps.

Report: `.maestro/topic/zgx-port/u25-report.md`. Working tree only, nothing committed. Name every `crates/**` file changed.
