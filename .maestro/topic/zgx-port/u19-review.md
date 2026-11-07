# U19 review: agent profiles

Reviewer: cloud, 2026-11-07, Linux. Diff read: `git diff d3a531a..aca9ed1 -- apps/zgx`, against `u19-brief.md`, and gpui's `crates/ui/src/pickers.rs`, `pickers/profiles.rs`, `agent_profiles.rs`, `settings/agent_profiles.rs` and `crates/proto/src/picker.rs`. Written before reading `u19-report.md`. Probes were throwaway Luau tests on `chat_fixture.luau` (deleted afterwards); line numbers are at aca9ed1.

Ranked, most serious first.

## 1. HIGH: on a chat with no model, another agent's profile lands with no dialog and no divider

- Where: `ui/screens/chat/composer_profiles.luau:275-290` (`apply`) hands the switch to `model_switch.take`, and `ui/screens/chat/model_switch.luau:165` returns false whenever the chat's current model is nil.
- Scenario (probed): `model_less`, open `s3` (history "Hi"), patch its agent to Codex (`chat_model` is nil, as U18's `a session with no model on an agent not listed yet` sets it up), open the Profiles card, pick Planner (Claude). The calls read `apply_profile:s3:planner` straight away: no "Switch provider?", no `note`. The chat moves from Codex to Claude Code with history and the transcript gets no "Provider changed" divider. The next send does not add it either: `chat.send` only writes `provider_note` when the config it sends differs from the chat's, and the profile already moved it.
- gpui: `pickers/profiles.rs:228-266` asks whenever the harness is committed, the chat has history and the harness or the model changes. A nil current model does not skip it (`current_model.as_ref() != Some(model)` is true for None; a harness change asks regardless).
- Fix: give the profile's switch a current value even when the model is nil (the chat's agent, as `"<agent>/"`), and name an agent-only value by its agent in the dialog's words, as `to_label` already does. Test: the probe above, asserting the dialog, then Yes landing with `|note`.

## 2. MEDIUM: the profile half wears the profile's agent mark, not the chat's

- Where: `ui/ds/composer.luau:1573-1583` (`profile_half` builds `AgentMark` from `applied().harness/mark/icon`), while `mark_when` hides the model half's mark.
- Scenario: Planner (Claude) applied, then the chat's model is moved to Codex's GPT from the model half. The chip reads "[Claude mark] Planner • | GPT-5.5": no mark on the chip names Codex, the agent that will run. The drift line says "Claude → Codex" only inside the card.
- gpui: `pickers.rs:5897` puts `.children(icon)` in the profile half, and `icon` is the chip's harness icon, `row_icon(effective_harness)` (`pickers.rs:10268-10278`): the chat's own agent.
- Fix: the binding gives the chip the chat's (or the draft's) agent and its mark; the half shows that. Test: a profiled chat moved to another agent shows the other agent's mark in `#picker-model-profile`.

## 3. MEDIUM: the edit page's Mode offers every mode to an agent that lists none

- Where: `ui/ds/profile_picker.luau:553-556` (`modes`) and `ui/screens/settings/agent_profiles.luau:656`: an empty `access_modes` falls back to Supervised, Auto-accept edits and Full access.
- Scenario: the host sends `access_modes = {}` for an agent whose descriptor has no `accessModes` (`src/chat.rs:1439` says such a harness "offers full access alone"; Fx and Kilo in the U19 seed). The profile's Mode chooser offers Supervised there; saved and applied, the chat's config says supervised on an agent that cannot run it, and the composer's access chip (Full access only) disagrees with the profile line.
- gpui: `pickers.rs:327-333` `offered_access_modes`: a descriptor with an empty list offers `FullAccess` alone; only an unknown descriptor (catalog loading) offers all.
- Fix: nil (agent not listed) offers all three; an empty list offers Full access only; in both the card and Settings. Test: an agent with `access_modes = {}` in the fixture catalog, its Mode chooser lists Keep current and Full access only.

## 4. MEDIUM: Tab does not move between the edit page's fields

- Where: `ui/ds/dropdown.luau:949-952`: with `tab_inside`, `keys` returns false and nothing moves the focus; the card is a popover whose own traversal does not walk it.
- Scenario (probed): Save current as profile, focus on Name, Tab: Name keeps the focus, the Agent chooser never gets it. Shift-Tab the same. A keyboard user cannot reach Agent, Model, Mode, Effort, When to use or Save.
- gpui: the edit page's `ComposerInput`s and choosers sit in the window's focus order; Tab walks them.
- Fix: when `tab_inside`, the dropdown walks the panel's own focusable controls itself (next or previous, round), and says it handled the key. Test: Tab from Name lands on the Agent chooser, Shift-Tab goes back.

## 5. MEDIUM: Settings shows "Loading…" for good on a host without the actions

- Where: `ui/screens/chat/composer_profiles.luau:42-44` swallows `profiles.load`'s "no host action" and the list stays `idle`; `ui/screens/settings/agent_profiles.luau:1068-1078` reads idle with no profiles as loading.
- Scenario: this UI on an older host: Settings → Agent profiles says "Loading…" forever, New profile opens an editor whose Save can only fail.
- Fix: remember that the host has no `profiles.load`, read that as its own state, and have Settings say profiles are not available in this version instead of loading (New profile hidden). The card keeps reading as no profiles (absent). Test: a host whose `load` raises, Settings says so, no "Loading…".

## 6. LOW: a tested claim that cannot fail, and two tests that end on nothing

- `ui/tests/settings_agent_profiles.test.luau:53`: `never.to_contain("reorder_profiles:planner,reviewer,scout,quick,relay,")` (trailing comma) cannot fail: a wrong second reorder would be the last call, with no comma after it. Assert there was one reorder only.
- `ui/tests/profiles.test.luau:192-193` and `:353` say "The tab's dot while a profile is applied" and then only set a state; the dot is never checked. Assert `#model-tab-profiles` holds its dot with a profile applied and none without.

## 7. LOW: a new chat's profile with a model of its own keeps the old model's effort

- Where: `ui/screens/chat/composer_profiles.luau:215-236`.
- Scenario: a new chat on Opus at Max; apply Reviewer (Sonnet, no effort): the picks become Sonnet at Max, which Sonnet's ladder may not have; gpui (`pickers/profiles.rs:270-276`) clears the reasoning when the profile sets a model (the model's remembered level follows) and remembers the model as last used. zgx's composer refits efforts to the model's ladder elsewhere, so the effect is a remembered level lost. Left: no regression path beyond U18's own effort rules.

## 8. LOW: a failed reload hides a list that was there

- Where: `src/agent_profiles.rs:196-202`: any failed `ListAgentProfiles` sets `State::Error`; Settings (`agent_profiles.luau:1070`) then shows the error alone.
- gpui: `settings/agent_profiles.rs:172-178` keeps a ready list and shows the error in a strip. Every Settings visit and card open reloads, so one transient engine error blanks the page until the next visit. Left (not CRITICAL/HIGH/MEDIUM).

## 9. LOW: an unsent side chat's chip says no profile while it is made with its parent's

- Where: `src/sessions.rs:945-961` copies the parent's config (its `profileId`, instructions and tools with it) into a side chat; the unsent side chat's chip reads only `chat_lane_profile_{chat}`. Not verified against gpui's unsaved side chat (`side_chat_unsaved`); listed, not fixed.

## Checked and found right

- Each new host action is under `pcall` (`ui.call`, `ui.call_sync`, `ui.invoke` raise "no host action named" synchronously in zgx-script `calls.rs:1094`); the session's `profile` field and `chat.send`'s `profile` are ignored by an older UI or host.
- A pane's or side chat's chip applies to its own chat (`lane_tab.luau` binds `chat`, the switch dialog keyed by chat); the page's composer to `session_id`.
- `profileId` kept on an agent change matches gpui's `update_chat_config` (`pickers.rs:4204-4208`); `apply_to`, `drift`, `absorb`, `savable` and `detach_profile` are proto's own.
- The draft profile kept after a send matches gpui (its `DraftConfig.profile_id` is never cleared on send).
- Escape and the back button leave the edit page with the search focused; Up, Down and Enter work there (probed). After a save, the same.
- Locale keys: every `ds.profiles.*` and `settings.agent_profiles.*` key used is in both locales, translated, and in `ds/locale_en.luau`. The v2 copies' hunks are byte-for-byte the default's.
- No watch is opened by the card; the drift for a chat is computed host-side on session publish, for a new chat on picks or list change.

## Fate

Answered in `u19-report.md` `## After review`: 1, 2, 3, 4, 5 and 6 fixed with falsified tests; 7, 8 and 9 left (LOW).
