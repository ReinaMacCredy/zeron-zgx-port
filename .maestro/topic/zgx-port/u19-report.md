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
- **U19-M11** (after review) Tab on the edit page with real macOS popups: the card from the profile half, Save current as profile, then Tab from Name through Agent, Model, Mode, Effort, the option fields, When to use and its expand button, Use current selection, More… and Save, and Shift-Tab back to Name. The card stays open throughout, never closes on Tab. With VoiceOver on, note what the card is read as (zgx now names its panel a group, not a listbox, so Tab can walk it) and whether its rows are still read as options; compare gpui `Zeron Dev 72`.
- **U19-M12** (after review) A model-null chat with history (a chat made on an agent the picker doesn't list, so the Model chip names no model): open the full picker's Profiles tab and pick a profile on another agent. Expect "Switch provider?" (gpui asks too), No: nothing changes and the card is back; Yes: the transcript's seam "[mark] From → [mark] To". Shoot `u19-model-null-switch.png`.
- **U19-M13** (after review) The profile half's mark after an agent drift: Planner (a Claude profile) applied, then pick a Codex model from the model half. The profile half should show Codex's mark (the chat's agent, gpui's chip icon), the name still Planner with the drift dot. Shoot both apps: `u19-chip-drift-agent-{zgx,gpui}.png`.
- **U19-M14** (after review, extends U19-M9) Focus after the Profiles tab, with real popups, 10 tries mixing a click on a row, Down then Enter, and a row picked within 100 ms of the tab press: the keys must be on the draft every time. On Linux (fixture and Dev) it never failed in 12 tries; if it fails on the Mac, note which press, and whether the Model chip shows the focus ring.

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

## After review

Cloud, 2026-11-07, Linux, by the reviewer. Findings in `u19-review.md` (written before this report was read). Working tree only, nothing committed. Every fix below has a Luau test that failed with the fix taken out and passes with it (falsified by putting the old line back, then restored).

### The report's open findings

1. **Tab does not walk the edit page's fields: fixed.** Cause: the card's panel root (`ds/dropdown.luau`, the `list_when` branch) had `role = "listbox"`, and zgx makes every listbox one Tab stop (zgx `crates/zgx/src/compose.rs:7235`, a ListBox is a vertical focus group; `input.rs` `next_focus` takes a group as one stop), so Tab came back to Name. With `tab_inside` the root is now a plain `group`; no zgx fork change. Test: `Tab walks the edit page's fields and keeps the card…` (was `Tab on the edit page keeps the card…`): Name → Agent → Model, Shift-Tab twice back to Name, the card open throughout. Falsified (role back to listbox: fails at the Agent chooser's focus). Linux Dev with real popups: Name → `#profile-edit-harness` → `#profile-edit-model`, Shift-Tab twice → Name. Screen-reader naming goes on the Mac list (U19-M11).
2. **Keys left on the Model chip after applying from the Profiles tab: not reproduced, pinned, left on the Mac list.** Tried in the fixture (a row clicked 1, 2, 4 and 8 frames after the tab press) and in the Linux Dev with real popups (click, three quick repeats, Down then Enter, Escape): the draft had the keys every time. A likely mechanism, from zgx's code: the card's focus scope opens over the model picker's closing one and, as that one is removed, inherits its return target, the Model chip (`input.rs` `remove_focus_scope`, the `next.previous = scope.previous` repair); the composer's deferred refocus normally lands after it. Without a failing case I changed nothing; `applying a profile on a chat with none…` now asserts the draft has the keys after the tab path, so a regression there shows. U19-M14 has the Mac steps.
3. **Settings says "Loading…" for good on a host without the actions: fixed.** `composer_profiles` now calls `profiles.load` bare inside `M.load`'s `pcall` and, when the host has no such action, sets `profiles_absent`; Settings then says "This version of Zeron can't keep agent profiles." (`settings.agent_profiles.unavailable_host`, en and zh-Hans) and hides New profile. The card still reads as no profiles. Test: `on a host without profiles the page says so, never Loading for good` (shell fixture command `profiles_old_host`: `profiles.load` raises as a missing action does). Falsified (absent never set: fails at `#agent-profiles-absent`).
4. **The switch divider after Yes: it shows; what hid it was the engine folding a switch.** Linux Dev, a mock chat with an answered turn: Reviewer from the chip → "Switch provider?" → 1 → the transcript's seam "Switched from mock-fable-5 to sonnet-5" (U18's `[mark] From → [mark] To` row). A switch made on top of a switch nobody has sent to yet folds into the first, and one that comes back to where it started leaves no seam at all (crates/engine/src/provider_switch.rs:40-66, `unanswered_switch_note` and `fold_switch_note`): the same engine gpui runs. Seen live too: Reviewer (Mock → Claude Code), then Fable 5 back on Mock without a send between, and the seam went. The first run's first apply also sent no note at all: that was review finding 1 below. Incidental, not this unit: the seam names model ids ("mock-fable-5"), not their labels (src/chat.rs `handoff_switch`, U18's seam).

### Review findings

| # | Finding | Fate |
|---|---|---|
| 1 | HIGH: on a chat with no model, another agent's profile landed with no dialog and no divider | **Fixed.** The profile's switch reads the chat's agent as `"<agent>/"` when its model is nil, so `model_switch.take` asks, as gpui's `apply_profile` does (pickers/profiles.rs:228-266); `model_switch.ask_for` names an agent-only `from` by the agent. Files: `screens/chat/composer_profiles.luau`, `screens/chat/model_switch.luau`. Test `on a chat with no model, another agent's profile asks first too, and Yes lands with its divider` (dialog shown, nothing applied before Yes, `apply_profile:s3:planner|note` after). Falsified. |
| 2 | MEDIUM: the profile half wore the profile's agent mark, not the chat's | **Fixed.** The binding's `agent()` (the chat's or the draft's agent from the catalog) gives the half its mark, as gpui's chip icon (`pickers.rs:5897`, `row_icon(effective_harness)`); the profile's mark only until the catalog lists that agent. Files: `ds/composer.luau`, `screens/chat/composer_profiles.luau`. Test `the profile half wears the mark of the agent the chat runs on, not the profile's` (Planner on a chat moved to Codex: Codex's mark). Falsified. |
| 3 | MEDIUM: Mode offered every mode to an agent whose catalog lists none | **Fixed.** `profile_look.modes` (gpui's `offered_access_modes`, pickers.rs:327-333): an agent not listed, all three; listed with none, Full access alone. Used by the card's chooser and Settings' select. Files: `ds/profile_look.luau`, `ds/profile_picker.luau`, `screens/settings/agent_profiles.luau`; fixture command `catalog_full_only`. Test `the edit page offers Full access alone to an agent whose catalog names no mode`. Falsified. |
| 4 | MEDIUM: Tab | Open finding 1 above. |
| 5 | MEDIUM: Settings "Loading…" on an older host | Open finding 3 above. |
| 6 | LOW: tests that could not fail | **Fixed.** The reorder test counts reorders (exactly one) instead of a `never` with a trailing comma; `applying a profile on a chat with none…` now checks the Profiles tab's dot (`#model-tab-profiles-dot`, id added) with a profile and without. The dot check falsified (the dot's `ui.show` forced false). The reorder count could not be made to fail: with the button's guard gone, `M.move`'s own guard (or the stub's concat on a hole) still stops a second call. |
| 7 | LOW: a new chat's profile with a model keeps the old effort | Left: zgx's composer refits efforts to the model's ladder; the remembered level gpui would pick is lost, nothing runs wrong. |
| 8 | LOW: a failed reload hides a ready list in Settings | Left (gpui keeps the list with an error strip, settings/agent_profiles.rs:172-178). |
| 9 | LOW: an unsent side chat's chip says no profile while it is made with its parent's config | Left, unverified against gpui's unsaved side chat. |

No finding was answered with "gpui disagrees".

### Linux mock Dev (Xvfb, software rendering, debug build)

Seed `u19-wip/catalog-profiles.json`, fresh data dir `/tmp/cloud/dev19r`, a mock chat with two answered turns (no real model, no credentials). Checked live: Tab on the edit page (above), the divider (above), the Profiles tab's focus (above), the chip at rest with a profile 10 s: **0 frames** (Linux). The Dev was quit; app and engine stopped.

### Suites (`/tmp/cloud/full.sh u19fix`, after the last edit)

- **UI `zgx test ui`: 1171 passed, 12 failed** (this unit's after-review tests among them: 1183 in all, 4 new). Eleven reds are on the baseline list; the five `appearance_frame` baseline reds passed this run, Linux-flaky as before.
  - One red not on the baseline: `an inner group with a session in a state, or the session open, shows past the first five` (sidebar_tree): "mount: shell_fixture.luau: script exceeded its time budget" under the full run's load. Rerun alone twice: passed both times. Nothing of this pass touches the sidebar; the time budget is the same flake as the `app_rail` ones in this report's first run.
- **Host `cargo test --no-fail-fast --tests`: 593 passed, 12 failed, no new red.** The 12 are the baseline list. `zeron_v2_is_in_step_with_the_default` now passes (U19's `.base.json` came with aca9ed1), and no v2 copy changed after review.

### Files changed after review

- UI: `ds/composer.luau`, `ds/dropdown.luau` (the panel's role with `tab_inside`), `ds/model_picker.luau` (the dot's id), `ds/profile_look.luau` (`modes`), `ds/profile_picker.luau`, `screens/chat/composer_profiles.luau`, `screens/chat/model_switch.luau`, `screens/settings/agent_profiles.luau`.
- Locales: `ui/locales/en.json`, `ui/locales/zh-Hans.json` (`settings.agent_profiles.unavailable_host`; a `settings.*` key, so `ds/locale_en.luau` is unchanged).
- Fixtures and tests: `ui/profiles_stub.luau` (`profiles_old_host`, `catalog_full_only`), `ui/tests/profiles.test.luau` (3 new, 2 extended), `ui/tests/settings_agent_profiles.test.luau` (1 new, 1 tightened).
- No host (`apps/zgx/src`) change, no `crates/**`, no zgx fork change.
- **v2 copies: none changed after review** (none of the files above has a copy in `ui/templates/zeron-v2/`). The two from U19 (`screens/chat/composer.luau`, `screens/chat/lane_tab.luau`) still wait for the Lead's bless.
- `.maestro/topic/zgx-port/u19-review.md` (new), two evidence cells in `SURFACE-CHECKLIST.md` (split chip's icon, Mode's choices).
- Folder left: `/tmp/cloud/dev19r` (the Dev's data dir, quit).
