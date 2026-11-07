# Brief: U19, 2e agent profiles

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start (U18 committed).
Rows: `.maestro/topic/zgx-port/SURFACE-CHECKLIST.md`, `## Model picker and agent profiles`: `### Profile half of the split chip, active profile indicator`, `### Profiles card`, `### Saving or editing a profile from the picker`, and under `## Settings`, `### Agent profiles`. Profile rows U18 left in other picker sections are yours too. Update the verdict cells of the rows you work on.

## Behavior to deliver

Reina keeps a few agent profiles (model, effort, access, options, instructions, tools off) and switches them from the composer. On zgx the chip splits in two as gpui's does: the profile half opens the profiles-only card, the model half the picker U18 built. A drifted chat shows the 6 pt warning dot and the drift line, Revert re-applies, Save writes the drift back. The pencil opens the edit page inside the picker; "More…" hands the draft to Settings > Agent profiles, where the list, reorder, editor, tools and remove live. `crates/ui/src/pickers.rs`, `crates/ui/src/pickers/profiles.rs`, `crates/ui/src/agent_profiles.rs`, `crates/ui/src/settings/agent_profiles.rs` and `crates/proto/src/picker.rs` are the reference. Read the memory notes in `.maestro/topic/zgx-port/memory/`: `zeron-agent-profiles-design`, `zeron-profile-chip-split`, `zeron-active-profile-indicator`, `zeron-profile-switch-live`, `zeron-slp-profiles`, `zeron-create-thread-profile`.

The engine already speaks profiles (`ListAgentProfiles`, `UpsertAgentProfile` and friends in `crates/proto`, `crates/engine/src/agent_profiles.rs`); find them and reach them from `apps/zgx/src/chat.rs` (or a new host file) as host actions or catalog data. `apps/zgx/src/chat.rs` today strips `profileId` on an agent change: decide with gpui's rule.

Habits, each proven by a Luau test where one can prove it:
- One click on the profile half, Up/Down/Enter, Esc steps out (choosing, then expanded, then page), focus returns to the draft, click outside closes.
- Applying a profile lands on this chat at once and the chip says it; the composer does not jump as the chip grows from 248 to 320 cap.
- The drift dot appears when a model, effort, access, option, instruction or tool differs from the profile, and goes on Revert or Save.
- Tokens, not dollars. Zeron icons (brand badges from U17's `agent_brand_icon` rule).

## Keep

U15 to U18 as landed. zgx's strengths: private text, plugins, templates, themes, zh-Hans, the 6-pane tree (the chip in a pane's or side chat's composer changes that chat). Too many doors is a complaint: the picker's edit page and Settings' editor are gpui's two doors; keep both as gpui does and say so.

## Mock

If mock lacks profiles, extend the mock seed (`ZERON_ZGX_MOCK`, U18's `ZERON_ZGX_MOCK_CATALOG` knob, or the fixtures) with at least: three profiles on two agents, one made by an agent, one drifted, one on an ACP agent, and a profiles error. A new host action raises `no host action named ...` on an older host: guard each so an old host reads as absent; name each.

## Performance

Idle 0 frames with the chip and the card at rest; no watch left once the card closes. Say what the drift check reads and when (not on every keystroke of the draft).

## Owned scope

`apps/zgx/ui/ds/model_picker*.luau`, new `ds/profile*.luau`, `ds/composer*.luau` for the chip, `screens/chat/composer*.luau`, `screens/chat/lane_tab.luau`, `screens/settings/**` for the Agent profiles page, `apps/zgx/src/*` when Luau cannot reach data, v2 copies, fixtures, tests, locales. Excluded: `crates/**`, `.maestro/bundle/**`, `ds/sidebar.luau`.

## Proof

Luau tests for keys, focus, apply, drift, revert, save, edit page fields and errors, Settings editor; Rust tests for any new host action. Falsify the drift dot and the apply path. Everything visual (split chip hairline, washes, badge tints, drift line colour, both themes, narrow pane) goes to the `## Mac proof list` with steps against gpui `Zeron Dev 72`.

Report: `.maestro/topic/zgx-port/u19-report.md`. Working tree only, nothing committed.
