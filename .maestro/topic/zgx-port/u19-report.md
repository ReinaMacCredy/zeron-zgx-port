# U19 report: 2e agent profiles

Cloud, 2026-11-07, Linux. I committed nothing. Base: 8f5518d (U18 at HEAD). During the run a work-in-progress commit `d906c49` ("agent profiles, work in progress (U19, cloud)…") appeared on the branch; it was not mine. The working tree on top of it holds this unit's last edits: `ui/tests/profiles.test.luau`, `ui/tests/plugin_settings.test.luau`, and the checklist. No real model turn was run: the live checks were the mock harness on the Lead's engmini engine. No Haiku or Luna.

Proof layers:
- Luau test (`zgx test ui`).
- Rust test (`cargo test --bin zeron-zgx`).
- A Linux mock Dev under Xvfb with software rendering (debug build). Its numbers are Linux's and never stand in for the Mac's.

Colours, pixels, real macOS popups, feel and keystroke timing are in the `## Mac proof list`.

## Suites against the Linux baseline

Both suites ran with `/tmp/cloud/full.sh u19b` after the last edit, against the Linux baseline.

- **UI `zgx test ui`: 1168 passed, 11 failed. No new red.**
  - All 11 are on the baseline list. Five baseline reds passed this run, Linux-flaky as before: the five `appearance_frame` tests.
  - U18 left 1158 tests; this unit adds 21 (1179).
- **Host `cargo test --no-fail-fast --tests`: 592 passed, 13 failed.**
  - The one new red is `plugins::official::tests::zeron_v2_is_in_step_with_the_default`, expected until the Lead blesses the two v2 copies.
  - The other 12 are the baseline list. This unit adds 3 Rust tests.
- **The run before** (`u19`) had five more UI reds; each was answered and rerun:
  - `the edit page saves…` (mine): it clicked a field while a chooser page stood over it. Rewritten; it now also proves that another agent clears the model.
  - Two `plugin_settings` tests: the new nav row pushed the Snapper tab out of the nav's clip at 900 tall. Their `open()` now sizes the window 1000 tall.
  - Two `app_rail` tests: "script exceeded its time budget" mounting `shell_fixture.luau`, under load. Each passed alone, and in the final run.

## How it is built

The engine already keeps profiles (`ListAgentProfiles`, `UpsertAgentProfile`, `DeleteAgentProfile`, `ReorderAgentProfiles`, `GetSystemPrompt`, `SetSystemPrompt` in crates/engine/src/rpc.rs). zgx's host already links `zeron-proto`, so every rule is the shipping app's own code, not a port of it: `AgentProfile::apply_to`, `drift`, `drift_line`'s parts, `absorb`, `savable`, `detach_profile` (crates/proto/src/picker.rs) and the tool groups (crates/proto/src/tools.rs).

### Host: `apps/zgx/src/agent_profiles.rs` (new), `chat.rs`, `main.rs`

- Shared `profiles.list`: `{ state = "idle" | "loading" | "ready" | "error", error?, profiles }`, one value for every window, republished after each write.
- Actions, each named here and each under `pcall` in `screens/chat/composer_profiles.luau` (`M.host`):
  - `profiles.load` (invoke), `profiles.save { id?, draft }`, `profiles.absorb { id, current }` (Save on an edited row), `profiles.remove { id }`, `profiles.reorder { ids }`, `profiles.system_prompt`, `profiles.set_system_prompt { prompt }`, `profiles.tools { harness, tools_off }`.
  - `profiles.drift` and `profiles.current`: sync (`ui.call_sync`), for a new chat's picks.
  - `chat.apply_profile { id, profile?, note?, note_hint? }`: one `setChatConfig` with `apply_to` (or `detach_profile` for "No profile"), the rest of the config kept, the switch dialog's divider when it asked.
- Session field `profile`: the chat's profile and how it stands against it, `{ id, name, harness, mark, icon?, edited, savable, drift = { { kind, from?, to?, names? } } }`, nil with none.
- `chat.send` on a new chat takes `profile`: the profile's instructions, tools off and `profileId` go into the config (its model, effort, mode and options came as the composer's picks).
- **`profileId` on an agent change: kept, by gpui's rule.** `update_chat_config` preserves `profile_id`, instructions and tools (crates/ui/src/pickers.rs:4207); the chat then shows a Harness drift ("Claude Code → Codex"). `merged_config` no longer strips it; it still drops `instanceId`. The existing Rust test now asserts this.
- Brand marks: the U17 rule (`switch_mark`: the mock drawn as Claude), an ACP registry agent's own icon from the catalog.
- Effort words are zgx's own (`effort_label`: "Extra high"), as zgx's picker says them, not proto's "X-High".
- Mock seed: `ZERON_ZGX_MOCK_CATALOG`'s file may hold `profiles` (each saved once through the engine, `byAgent` honoured) and `profilesError` (the list fails with it). Files: `.maestro/topic/zgx-port/u19-wip/catalog-profiles.json` (U18's 203-model seed plus Planner on Mock, Reviewer on Claude Code, Scout by an agent, Fusion lead on Devin, the ACP-driven agent) and `catalog-profiles-error.json`.

What an older host reads: no `profiles.list` (the default, idle, empty), each action `nil`. The chip never splits; the card holds only "Save current as profile", whose Save says "This version of Zeron can't save profiles."; Settings → Agent profiles says "Loading…" (see Findings).

### UI

- `ds/profile_look.luau` (new): the brand badge (gpui's `brand_badge`: corner 28%, glyph 58%), the profile's line (`profile_line`), the drift line's words, the token count (`~N / M tokens`, the engine's 4 characters a token and proto's `format_tokens`), the search, a profile's draft.
- `ds/profile_picker.luau` (new): the profiles card and its edit page, a Dropdown underneath (its search, keys, scroll, popover, Escape and click outside).
- `ds/composer.luau`: the split chip. With a profile applied, the profile half (`#picker-model-profile`: brand mark, semibold name to 96, the 6-pt `$warning` dot) and a 1×12 hairline stand before the model half, which then hides its mark (`mark_when`). Both halves are one ProfilePicker trigger, so the card hangs where the model picker does. The chip's cap grows by gpui's 320/248.
- `ds/model_picker.luau`: the full layout's Profiles tab (`#model-tab-profiles`, user-rounded, after Starred) with its 5-pt dot.
- `ds/dropdown.luau` (three optional props, nothing else changes): `head_when`, `tab_inside`, `mark_when`.
- `screens/chat/composer_profiles.luau` (new): one binding per composer. The chat page's composer and a pane's or side chat's each bind their own (`screens/chat/composer.luau`, `lane_tab.luau`), so a pick lands on that chat.
- `screens/chat/model_switch.luau`: one line, a profile with no model of its own names its agent in the dialog.
- `screens/settings/agent_profiles.luau` (new), registered in `screens/settings/init.luau`; its nav title localized in `screens/shell/settings.luau` (one line, outside the owned list).
- Strings: 41 `ds.profiles.*` and 55 `settings.agent_profiles.*` keys in `en.json` and `zh-Hans.json` (translated), `ds/locale_en.luau` regenerated, the `spend` reformat undone.

## Per feature: what changed and how it was proven

| Feature | Proof (layer) |
|---|---|
| One click on the profile half opens the profiles-only card; the model half still opens the picker | `a profiled chat's chip is two…` (Luau) |
| Up, Down, Enter apply; Escape closes; the draft has the keys | `Up, Down and Enter walk the card and apply…` (Luau), falsified; Linux Dev |
| Click outside closes | Linux Dev (U18's Dropdown, unchanged) |
| Search over name and notes, "No profiles found", No profile | `search narrows by name and notes…` (Luau) |
| Applying lands at once and the chip says it; the composer does not move | `applying a profile on a chat with none…` (Luau: `#chat-composer` y and h unchanged as the chip grows); Linux Dev |
| Another agent's profile on a chat with history asks first; No reopens the card; Yes lands with its divider, keys to the draft | `another agent's profile on a chat with history asks first…` (Luau); Linux Dev ("Switch provider?", No, Yes) |
| The drift dot shows on a model, effort, mode, tool or instruction change; Revert and Save clear it | `the drift dot shows…`, `instructions alone drift with Revert and no Save` (Luau), dot falsified; Rust `a_chat_is_compared_only_on_what_its_profile_sets`, falsified; Linux Dev (access Supervised → Full access, dot, "Edited", the line, Revert, then Save) |
| apply_to semantics (agent change drops model and options; tools replaced; No profile drops instructions; the rest of the config kept) | Rust `a_profile_lands_as_the_shipping_app_applies_it_and_keeps_the_rest_of_the_config`, falsified |
| A draft reaches the engine as shown | Rust `a_draft_goes_to_the_engine_as_it_was_shown` |
| Edit page: Escape steps out (chooser, then field opened out, then page, then card) | `Escape steps out of the edit page…` (Luau) |
| Edit page fields, a name needed, the engine's error, Enter saves | `the edit page saves…`, `Enter in the name saves…` (Luau) |
| Save current as profile, Use current selection, More… to Settings | `Save current as profile opens the page…` (Luau); Linux Dev (current picks shown; More… opened "New agent profile" in Settings) |
| Tab on the edit page keeps the card | `Tab on the edit page keeps the card…` (Luau) |
| Profiles that don't list | `profiles that don't list say why…` (Luau); Linux Dev with the error seed |
| A new chat takes a profile's picks and sends with it, its drift asked of the host | `a new chat takes a profile's picks at once and sends with it` (Luau) |
| A side chat's chip changes that chat | `a side chat's profile chip changes that chat, not the page's` (lanes_in_place, Luau) |
| Settings: list, by agent, lines and notes, System prompt | `the profiles list in their order…` (Luau); Linux Dev |
| Settings: reorder | `the arrows move a profile…` (Luau); Linux Dev |
| Settings: editor, name needed, Save | `Edit opens the editor…` (Luau) |
| Settings: Remove asked once more | `Remove asks once more…` (Luau) |
| Settings: tools open over the rest, a group off, Escape folds first | `the tools open over the rest…` (Luau); Linux Dev (Zeron tools with the Settings → Tools ceiling, Claude built-in from ListHarnessTools; Escape folded the tools, then the instructions) |
| Settings: New profile; the picker's draft lands here | `New profile opens a blank editor…` (Luau) |

Falsifications (each broke the check, then restored and green again):
1. The drift dot's `ui.show` forced false: `the drift dot shows…` failed at its first `to_be(true)`.
2. `composer_profiles` `land` without `host.apply`: `Up, Down and Enter walk the card…` failed (no `apply_profile:s2:scout`).
3. Rust `apply` without `apply_to`: `a_profile_lands…` failed.
4. Rust drift forced empty: `a_chat_is_compared_only…` failed.

Two bugs the Linux Dev found and fixed (both after the tests were green on the fixtures):
- "Save current as profile" raised "attempt to modify a readonly table": the host's `profiles.current` answer is read-only. `current()` now builds a draft of its own.
- Escape in Settings' editor, with the tools just opened, closed the dialog instead of folding them: nothing in the dialog held the keys after the toggle went. The opened-out part now takes focus as it opens (gpui focuses the opened field). The settings test now presses Escape straight after opening the tools.

Two more fixes from the Dev: Revert now closes the card (gpui's `apply_profile` ends with `animate_close`), and the dialog's Yes gives the keys back to the draft after 350 ms (U18's rule).

## What the drift check reads, and when

- A chat: the host, as it publishes the session (`session_value`, src/chat.rs): the chat's config as zeron_proto's `ChatConfig`, its profile from the host's list (by id), and the catalog model's options (their defaults, as gpui's `applied_profile` fills them) and labels. It runs when the session is published: a config change, the transcript, the run state, the profile list. The draft never reaches the host until it is sent, so typing does not run it.
- A new chat: a Luau `ui.computed` calls `profiles.drift` when the composer's picks (model, effort, mode, options, Fast) or the list change.

## Linux mock Dev (Xvfb, software rendering, debug build with Luau asserts)

Seed `u19-wip/catalog-profiles.json`; the four profiles came through the engine's ListAgentProfiles after the seed's upserts.

| What | Linux | Brief's bar |
|---|---|---|
| Chip at rest (profile applied), card closed, field unfocused, 10 s | 0 frames | 0 |
| Opening the card | 5 frames; work median 4.24 ms, most 17.18 ms | Mac U19-M8 |
| Card open at rest, 10 s | 14 frames, every 400 to 800 ms: the search field's caret | the caret only |
| After Escape, field unfocused, 10 s | 0 frames | 0, no watch left |

Live steps that passed: Profiles tab → Planner (landed at once: the chat was model-null, so U18's rule asks nothing); Reviewer from the chip → "Switch provider?" → 2 (card back) → Reviewer → 1 (landed, chip "Reviewer", model Sonnet 5); Access → Full access (dot, "Edited", "Supervised → Full access", Revert, Save); Settings list, reorder, editor tools, Escape folding, the instructions' token count; error seed's "Profiles unavailable: engine offline". The Dev was quit; app and engine stopped.

## Decisions Reina should see at acceptance

1. **Two doors, kept as gpui's**: the picker's edit page (quick) and Settings' editor (everything, tools and instructions included), joined by More…. Nothing else opens an editor.
2. **The Profiles tab** (full layout) opens the profiles card in the picker's place: two cards on one anchor, where gpui switches the rail inside one card. The compact layout has no tab, as gpui's; a chat with no profile reaches the card through the full layout's tab only, as on gpui.
3. **Settings page**: "Agent profiles", under the Devices heading after Providers, icon `bot`. gpui calls it "Profiles" under an Agents heading; zgx has its own "Profile" (your account) under Personal, and keeps agents under Devices.
4. **`profileId` stays on an agent change** (gpui's rule), read as a Harness drift; U18's strip is gone.
5. **A new chat on a profile without a model of another agent** takes that agent's first catalog model; gpui takes the agent's default or remembered model.
6. **Effort words** are zgx's ("Extra high"), not gpui's "X-High".
7. **"Saving…"** is the button's word while a save is out, as gpui's. zgx's Button note says a spinner, never "Saving…"; gpui's words won here.
8. **Profiles are this device's engine's.** gpui asks the project's device (`space_target`).
9. **Settings rows** show the notes as a second line of the row's description, not in italics. The editor's Agent and Model selects have no brand marks (ds.Select takes icons only).
10. **Tints** use zgx's tone tokens: Active `$zeron.tone.accent.wash` (0.14), Edited `$zeron.tone.warning.wash` (0.12), where gpui uses 0.16; the applied row is `$zeron.popup.selected` with the 3-pt accent bar. No token was added (U19-M5 measures them).

## Rows left, with reasons

All verdict cells of the four sections and the four profile rows in other picker sections were updated. Not HAVE:
- Visual only (`PARTIAL (Mac proof …)`): the profile half's look and hairline, per-half wash, the drift dot's colour, the chip's cap, the tab's dot, the card's fit, the row badge, the applied row, the badges' tints, the drift line's tint.
- **Profile tab**: PARTIAL, the two-card swap above.
- **Wired, untested** (PARTIAL): the ACP grey on Save current; option fields in pairs; "Saving…" while pending; Settings' empty text; Settings' Agent, Model, Mode, Effort and option selects; the Not found tools group.

## Findings, not fixed

- **Tab does not walk the edit page's fields** inside the card (Luau test and Linux Dev: focus stays on Name). The card is a Dropdown whose panel holds the keys; Tab no longer closes it (`tab_inside`), but zgx's traversal does not move inside it either. The pointer and Escape work. Next step: find which part of zgx's popover takes Tab (zgx `crates/zgx/src/input.rs` `next_focus`, the popover's scope); a zgx fork change if it is there.
- **Focus after the Profiles tab path** (Linux real popups): applying from the card opened through the full picker's Profiles tab once left the keys on the Model chip, not the draft. Applying from the profile half returns them to the draft (fixture and Dev). On the Mac list (U19-M9).
- **Settings on a host without the actions** says "Loading…" for good (the list stays idle). Only a newer UI on an older host shows it.
- The switch divider ("Provider changed from …") was not seen in the Linux Dev's transcript after Yes. `chat.apply_profile` sends the same `note` as U18's `chat.configure`; whether the mock engine shows it was not settled.
- The first mock reply in a fresh Dev says "The selected model isn't available." (U17's note on a model-null mock chat), not this unit.

## Mac proof list

Against gpui `Zeron Dev 72` (`scripts/run-macos-dev.sh`, isolated, on a dead edge). zgx: `target/debug/zeron app launch --zgx --mock --n 60` with `ZERON_ZGX_MOCK_CATALOG=.maestro/topic/zgx-port/u19-wip/catalog-profiles.json`. gpui seed: the same four profiles through `rpc_probe` or the picker's Save current; `ZERON_OPEN_PICKER=profile-chip` opens gpui's card at boot. Shots to `.maestro/topic/zgx-port/shots/u19-*`.

- **U19-M1** Split chip, both themes, at 1440×900 and in a narrow pane (6-pane tree, one pane 420 wide): apply Planner to a mock chat. Shoot the chip at rest, with the pointer on each half, and with the card open. Compare: brand mark 16 and its gap, the name's weight and its 96 cap, the 1×12 hairline's ink (zgx `$border`, gpui hairline 0.18), that only the hovered half washes. Files `u19-chip-{dark,light}-{rest,hover-profile,hover-model,open}.png`.
- **U19-M2** Drift dot: change the effort on the Planner chat. Sample the dot's centre pixel in both themes against gpui's `theme.warning`; size 6×6.
- **U19-M3** Chip cap: a 737-wide pill, a long model name, with and without the profile. Measure the chip's width on both apps (gpui 248 / 320); confirm the composer's top edge does not move as the profile half appears (zeron app frames over the apply).
- **U19-M4** Full layout's Profiles tab: its icon, its 5-pt dot accent (Planner as applied) and warning (drifted). Then the swap: press the tab and record the card change (zgx closes one card and opens the other at the same anchor; gpui switches the rail in place). Note whether it reads as one card.
- **U19-M5** Profiles card rows, both themes: badge tile (zgx `$zeron.secondary.bg`, gpui ink 0.06), applied row wash (`$zeron.popup.selected` vs gpui accent_wash 0.5) and the 3-pt bar at the card's edge, Active and Edited tints (0.14 and 0.12 vs 0.16), the drift line's warning ink, "by agent", Revert and Save borders, the pencil on hover, "switch". Sample each tint; name each difference.
- **U19-M6** Edit page: open Planner's pencil, then a chooser, then When to use opened out. Compare header (40), field boxes (30, radius 8, hairline 0.12), the pairs, the folded summary row, the footer, the card's height (gpui uses the card's height; zgx is as tall as the form, scrolling past 420).
- **U19-M7** Settings → Agent profiles and its editor, both themes and zh-Hans: rows (badge 30, by agent, line, notes: zgx second line, gpui italics), arrows and Edit, New profile, the System prompt card, the editor dialog (gpui 460 wide), its selects (gpui with brand marks), Tools opened (groups, badges "off in Settings" and "N of M"), Remove's confirm in red.
- **U19-M8** Frames on the Mac: chip at rest 10 s (0), card open at rest 10 s (the caret only), after Escape 10 s (0); the card's open and the edit page's open timed with `zeron app frames`, against gpui's.
- **U19-M9** Focus with real popups: open the full picker, press Profiles, click Scout: the keys should be on the draft. Then open the card from the profile half, Enter on a row: draft. Then "Switch provider?" Yes: draft after the dialog. Note any path that leaves them on a chip.
- **U19-M10** Keystroke feel: Up/Down through the card's rows, typing in its search, Escape steps on the edit page.

## Files touched

- Host: `apps/zgx/src/agent_profiles.rs` (new), `apps/zgx/src/chat.rs`, `apps/zgx/src/main.rs`.
- UI, owned: `ds/profile_picker.luau` (new), `ds/profile_look.luau` (new), `ds/composer.luau`, `ds/model_picker.luau`, `screens/chat/composer_profiles.luau` (new), `screens/chat/composer.luau`, `screens/chat/lane_tab.luau`, `screens/settings/agent_profiles.luau` (new), `screens/settings/init.luau`.
- UI, outside the owned list, each small: `ds/dropdown.luau` (three optional props), `screens/chat/model_switch.luau` (one line), `screens/chat/store.luau` (the Request type's `profile`), `screens/shell/settings.luau` (the page's localized nav title).
- Locales: `ui/locales/en.json`, `ui/locales/zh-Hans.json`, `ui/ds/locale_en.luau`.
- Fixtures: `ui/profiles_stub.luau` (new), `ui/chat_fixture.luau`, `ui/shell_fixture.luau`, `ui/lanes_fixture.luau`.
- Tests: `ui/tests/profiles.test.luau` (new, 14), `ui/tests/settings_agent_profiles.test.luau` (new, 6), `ui/tests/lanes_in_place.test.luau` (1 new), `ui/tests/plugin_settings.test.luau` (its window 1000 tall, for the extra nav row); Rust: 3 new in `agent_profiles.rs`, `chat.rs`'s config test extended.
- v2 copies changed, for the Lead to bless: `ui/templates/zeron-v2/screens/chat/composer.luau`, `ui/templates/zeron-v2/screens/chat/lane_tab.luau`.
- Outside apps: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md` (verdict cells), `.maestro/topic/zgx-port/u19-wip/` (the two seeds).
- No `crates/**` change, no zgx fork change, no token added.

## Folders left

- `/tmp/cloud/dev19`, `/tmp/cloud/dev19e`: the two Linux Dev data dirs (quit).
