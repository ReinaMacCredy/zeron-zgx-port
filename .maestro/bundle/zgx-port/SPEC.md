# SPEC — zgx-port

## Problem

The fork's interface lives in gpui (`crates/ui`, +237K lines past v0.2.136), which makes each upstream integration expensive, while upstream builds its next app on zgx. zgx has 875 of the 3113 surface rows the fork has, 1676 missing.

## Solution

zgx replaces gpui. The approved plan is https://claude.ai/artifact/74S28TvxRBwEkw4XZi3hG9 and the row-level contract is `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, whose verdict column is updated per unit. Reina's habits in that plan are requirements. Authority: the `grant:` note on w454.

## Scope

Phases 0 to 6, plus phase 7 preparation. Plugin first, then template, then core, then engine or native host. Fork code in its own files. Native hosts move to a shared crate. Upstream catch-up repeats from the SHA in the last merge.

## Anti-goals

- No push, tag, version bump or release, and gpui stays in the tree. Those wait for Reina's word.
- Proofs never touch port 27654 or `~/.zeron`, Beta pid 38436 or `target/package-beta`.
- No splitting `shell.rs`, `transcript.rs`, `composer.rs`, `pickers.rs`.
- Mission Control is not ported as it is. zgx base animation fixes wait until after the port.
- Nothing zgx does better is lost: 6-pane split, Find in chat, private text, plugins, templates, themes, members, zh-Hans.

## Decisions

Recorded in the plan's Đã chốt table and memory zeron-zgx-port-decisions-1105.

## Units

The units run in sequence from one session, each written by a delegate and verified by the lead on a `zeron app` Dev zgx; a later phase's units may fan out with disjoint paths. Reina's decision of 2026-11-05 removes the stops at U14, U24 and U26: Reina accepts once after U29, and what a stop would have decided gets a recorded default on the acceptance list in NOTES.md. Line numbers in the checklist predate U1, so locate by symbol.

### U1: Merge upstream zeron/zgx into local main

Depends on: none
Files: edit apps/zgx/**, crates/plugin-guard, crates/theme
Build: Merge origin/zeron/zgx (fda3c8a61) keeping the fork's wire, identity and Usage page.
You will see: `zeron app launch --zgx --mock` opens, one mock chat runs end to end, Dev 66 and Beta 38436 untouched.

### U2: Stop chat.rs dropping system rows and reply parts

Depends on: U1
Files: edit apps/zgx/src/chat.rs, apps/zgx/ui/screens/chat/*
Build: `message()` passes compaction, classifier, divider, fork markers and Claude cards through as typed rows, drawn minimally.
You will see: A mock compaction shows a row in the transcript on Dev.

### U3: Withhold sensitive MCP input and name tool rows

Depends on: U1
Files: edit apps/zgx/src/chat.rs
Build: `call_text` withholds typed text of the computer tool as gpui does.
You will see: Opening a computer tool row shows no typed text.

### U4: Measure inspect under load, then enable App API on Beta

Depends on: U1
Files: edit apps/zgx/src/main.rs, crates/mcp/src/ui_driver.rs
Build: frames and CPU while streaming and scrolling with and without inspect; if within budget, a beta build serves inspect at the owner's switch.
You will see: Numbers in logs; `zeron app list` shows a beta build when its switch is on. Beta pid 38436 not rebuilt.

### U5: Prove Full access self drive on a real chat

Depends on: U1
Files: n/a
Build: Live test on Dev of the condition committed in 263a9bb18.
You will see: A Full chat names its Dev app and clicks; an Ask chat is refused.

### U6: Wallpaper as a plugin, spike with numbers

Depends on: U1
Files: create apps/zgx/plugins-builtin/zeron-wallpaper/**
Build: Fork wallpaper behaviour under `#new-chat-background`, measured with frames.
You will see: p95 frame numbers against the built-in wallpaper; decides whether plugin-first holds.

### U7: Template reach for the frame, spike

Depends on: U1
Files: topic folder only
Build: A preview template that adds a rail and tab strip, to learn what it reaches and what preview refuses.
You will see: A written verdict: template or core for Phase 1.

### U8: Debt that blocks the port

Depends on: U1
Files: edit crates/engine, crates/proto as needed
Build: Recheck listed failing tests, remeasure disk writes, engine tells a client why a command was rejected, fix shared-engine conflicts.
You will see: Each item has a run result, fixed or reported.

### U9: Phase 1 app rail

Depends on: U7
Files: edit apps/zgx/ui/screens/shell/**
Build: Rail per checklist App rail and Rail entries.
You will see: Rail beside the sidebar matches a gpui shot.

### U10: Phase 1 frame, glass, wallpaper surfaces

Depends on: U6, U9
Files: edit apps/zgx/ui/screens/shell/**, ds/**
Build: Window frame, Frame sidebar, Sidebar blend, Appearance rows.
You will see: Off, Dark and Glass match gpui shots.

### U11: Phase 1 title bar, chat tabs, navigation

Depends on: U9
Files: edit apps/zgx/ui/screens/shell/title_bar.luau, route
Build: Chat tab strip with status, close rules, drag, Ctrl+Tab, swipe.
You will see: Dia-style tabs work on Dev with frames recorded.

### U12: Phase 1 sidebar

Depends on: U9
Files: edit apps/zgx/ui/ds/sidebar.luau, screens/shell/sidebar.luau
Build: T3 grouping, row content, Drafts, hover actions and card, hover peek, badges.
You will see: 1,000 session list stays smooth; rows match gpui shots.

### U13: Phase 1 new project picker

Depends on: U12
Files: edit apps/zgx/ui/screens/**
Build: Pinned and Recent, New folder with git init, hidden folders, Finder drop.
You will see: Picker creates a folder on Dev.

### U14: Phase 1 Sidecar and split recheck

Depends on: U9
Files: edit apps/zgx/ui/screens/panel/**
Build: Sidecar column; split panes compared with gpui, zgx's 6-pane tree kept.
You will see: Sidecar sections match gpui shots.

### U15: 2a composer and controls

Depends on: U14
Files: edit apps/zgx/ui/screens/chat/composer*.luau
Build: Checklist 2a. Check #1150 first.
You will see: Rows ticked with shots.

### U16: 2b footer, tok/s, statistics

Depends on: U15
Files: edit composer, apps/zgx/src/*
Build: Checklist 2b.
You will see: Numbers match gpui on the same mock turn.

### U17: 2c pills and tray

Depends on: U15
Files: edit composer
Build: Checklist 2c. Check #1171, #1182, #1160, #1185 first.
You will see: Answer pill and roster work across threads.
Also: the agent fan on pill, tab, sidebar row and Sidecar heading, locked in `.maestro/topic/zgx-port/DECISIONS.md` (2026-11-06, Reina's "B + C + A"), mockup `.maestro/topic/zgx-port/mock/agent-fan.html`. Files add `ds/sidebar.luau`, `screens/shell/session_tabs.luau`, `screens/sidecar.luau`.

### U18: 2d model picker

Depends on: U15
Files: edit apps/zgx/ui/ds/model_picker.luau
Build: Checklist 2d.
You will see: Context card and keyboard match gpui.

### U19: 2e agent profiles

Depends on: U18
Files: edit picker, settings
Build: Checklist 2e.
You will see: Split chip, drift dot, edit page work.

### U20: 2f compaction and context

Depends on: U2, U18
Files: edit transcript, settings
Build: Checklist 2f.
You will see: Agent compact and resume card on Dev.

### U21: 2g threads and sub-agents

Depends on: U17
Files: edit transcript, composer menus
Build: Checklist 2g. Check #1171, #1186.
You will see: `@thread` and message rows work.

### U22: 2h annotations

Depends on: U15
Files: edit transcript, composer, panel
Build: Checklist 2h.
You will see: Comment reaches the agent; numbered badge shows.

### U23: 2i html_render and preview

Depends on: U2
Files: create shared host crate or plugin; edit apps/zgx/src
Build: Checklist 2i. Host moved out of crates/ui, not copied. Add `path` to `html_render`, as `html_preview` has, so the agent shows a page file it wrote without reading it back and resending it (Reina, 2026-11-06). The `url` route must work against the engine that serves it: a stale engine answered `bad params: missing field html`, so that reply names the skew instead. Option picks land in the composer's tray, locked in `.maestro/topic/zgx-port/DECISIONS.md` (2026-11-06), mockup `.maestro/topic/zgx-port/mock/html-pick.html`: attach only, a page never sends.
You will see: An html_render card runs inline on zgx, from `html`, `path` or `url`. Clicking an option in a card fills its slot in the tray above the composer, re-picking swaps it, and the sent message carries the picks with the note while the card keeps the record.

### U24: 2j rest of transcript

Depends on: U21
Files: edit transcript
Build: Checklist 2j. Check #1157. Real-engine day of work moves to the final acceptance.
You will see: File links and images match gpui.

### U25: Phase 3 tools

Depends on: U24
Files: edit panel, create shared crates
Build: Computer use, Review, Terminal, right panel, files, browser annotate, driver rest.
You will see: Each part proven on Dev.

### U26: Phase 4 Inbox, trimmed Tasks

Depends on: U24
Files: edit shell, create screens
Build: Mockup first, Reina approves. Mission Control not ported; Supervisor asks her.
You will see: Approved mockup matches the build.

### U27: Phase 5 remaining pages

Depends on: U24
Files: edit settings, plugins, screens
Build: PR and Git by extending the plugins, Home, Skills, Settings, updates, intros, palette and system.
You will see: Each part proven on Dev.

### U28: Phase 6 Device and Voice

Depends on: U27
Files: create shared crates
Build: Ask Reina before dropping. Check #1223.
You will see: Decision recorded, or proven on Dev.

### U29: Phase 7 cutover preparation

Depends on: U27
Files: edit apps/zgx, scripts
Build: Settings and draft migration, app identity, updater. Stops before release, push and gpui removal.
You will see: A migrated copy of real settings opens on Dev.

## Derived artifacts

A table, map, graph or measurement any decision above rests on ships in this bundle beside SPEC.md, named here with the command or script that produced it and what that method over- or under-approximates. The conclusion is not the evidence. Leave empty when no decision here rests on a derivation.

## Red tests

Apply Testing discipline in `~/maestro/WORKFLOW.md#testing-discipline`. List necessary new tests and the gaps they cover; reference existing checks in VERIFY.md. Leave empty when existing evidence suffices. This is not a quota or an exhaustive whitelist.
