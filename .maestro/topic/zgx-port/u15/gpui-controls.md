# U15: gpui composer controls, read from main at 97f5474f5

Paths: `C` = crates/ui/src/composer.rs, `P` = crates/ui/src/pickers.rs, `S` = crates/ui/src/shell.rs. File:line are at that commit.

Where the brief differs from the code:
- Shape types mostly do not live in crates/proto. Method names are in crates/rpc/src/lib.rs; params in crates/engine/src/rpc.rs; `SessionCommandPayload` in crates/doc/src/commands.rs; `HarnessDescriptor` in crates/engine/src/registry.rs.
- There is no "+" in the composer. The control beside the plan chip is a paperclip, `composer-attach` (C:14072, icon C:14146).
- Side chat tooltip is longer than the brief: "Side chat (/btw): ask on the side, opens in the right pane" (C:10189).
- Worktree tooltip names the real base: "N commits not in {base}", not "base".
- Full access tint is `theme.warning`, not a danger token. Only the icon glyph is DANGER_TRIANGLE (P:66).

## 1. Predictions

Display
- Empty draft: the whole prediction replaces the placeholder. Non-empty draft the prediction starts with: the remainder is ghost text. Draft equal to the prediction, or not a prefix: nothing. crates/proto/src/prediction.rs:12-26; wrapper C:642.
- Placeholder colour while predicting is the normal placeholder colour, `theme.text_faint` (C:13428). No separate style.
- Ghost text: `theme.text_faint`, same font and size as the draft, shaped as one line with `shape_line` (no wrap), painted at the end of the draft, clipped by the content mask (C:6353-6375).
- Ghost shows only with a collapsed caret at the very end of real text: not placeholder, no IME marked range, empty selection (C:6174-6190).
- A long whole-prediction placeholder counts for the compact/expanded flip: text width is measured when predicting, else 0 for a placeholder (C:13435-13443). So a long prediction expands the composer.
- `sync_prediction` runs every composer render (C:13366, body C:7957-7983).

Hidden when (`active_prediction`, C:7939-7955): side chat composer; plan on; composer bound by `chat_override` and not `full_chat`; question wizard open; editing a queued row; `@` menu open; `/` menu open; no bound chat.

Tab accepts (C:13842-13846, `accept_prediction` C:7985-8001)
- Binding: `tab` -> `MentionTab` in the input context (C:2196).
- Order: the input handler runs first (C:4485-4491): mention row selected -> accept mention; else indent list item if the caret is on a list; else propagate. Then the composer container tries `accept_prediction`; if that returns false it propagates and the shell moves focus to the next control (S:16610-16625).
- Accept requires: no marked range, empty selection, caret at end of text, `prediction.starts_with(text) && prediction.len() != text.len()` (crates/proto/src/prediction.rs:28-30).
- Effect: `input.set_text(prediction)` replaces the whole draft, then `on_input_edited`. It does not send.

Sending consumes
- `send()` calls `state.consume_composer_prediction(chat_id)` before anything else (C:10832-10834; crates/ui/src/state.rs:2576-2580, sets it to None locally "before the engine says so").

RPCs
- `WatchComposerPrediction` (crates/rpc/src/lib.rs:146-148): "`{chatId}` -> stream of `{prediction}` (`null` while there is none)".
- Client params verbatim (crates/ui/src/state.rs:2528-2531): `{ "chatId": chat_id, "targetDeviceId": device_id }`, with device_id the chat's `device_id` (Option, may be null).
- Frame (crates/engine/src/rpc.rs:4891-4897): `{ "prediction": <Prediction | null> }`. First frame is the current value, then one per change (`watch_stream`, crates/engine/src/rpc.rs:4074-4088).
- Shape (crates/proto/src/prediction.rs:3-8, engine twin crates/engine/src/predictions.rs:24-29):
  ```rust
  #[serde(rename_all = "camelCase")]
  pub struct ComposerPrediction { pub entry_id: String, pub text: String }
  ```
- `GetPredictionSettings` no params -> `PredictionSettingsState`. `SetPredictionSettings` `PredictionSettingsUpdate` -> `PredictionSettingsState` (crates/rpc/src/lib.rs:84-87). Shapes crates/engine/src/predictions.rs:147-163, crates/engine/src/registry.rs:158-175:
  ```rust
  #[serde(default, rename_all = "camelCase")]
  pub struct PredictionSettings { enabled: bool, harness: Option<HarnessId>, model: Option<String>, custom: Option<CustomPredictionApi> }
  pub struct CustomPredictionApi { base_url: String, model: String }
  pub struct PredictionSettingsUpdate { #[serde(flatten)] settings: PredictionSettings, api_key: Option<String> } // write-only; empty string removes
  pub struct PredictionSettingsState { #[serde(flatten)] settings: PredictionSettings, has_api_key: bool }
  ```

Subscribe
- One watch, selected chat only: `start_chat_watches` (crates/ui/src/state.rs:4274-4284) and again on reconnect (crates/ui/src/state.rs:4643). Frames for a chat that is no longer selected are ignored (crates/ui/src/state.rs:2544).
- Stream end: re-subscribes after 2 s. A failed subscribe returns and stops (crates/ui/src/state.rs:2520, 2532-2537, 2554).
- Subscribing itself asks the engine to predict a reply that completed while nobody watched (crates/engine/src/sessions.rs:1589-1618).

Cleared
- Client: chat selection change and chat gone (crates/ui/src/state.rs:5178-5179, 1696-1697); on send.
- Engine `clear` when a turn starts and on send (crates/engine/src/sessions.rs:1341, 2228). `clear_all` when settings turn off (crates/engine/src/predictions.rs:234-236).

Generated (crates/engine/src/predictions.rs)
- Trigger: after a turn with `DoneStatus::Completed` (crates/engine/src/sessions.rs:9700-9717), and on subscribe.
- `refresh` gates: `settings.enabled` and at least one watcher (:288); last entry must be Assistant + Complete with a person prompt and non-empty reply (:41-45, :93); skipped if already generated or pending for that entry id (:298-305).
- Stale result dropped by generation counter (:332).
- Limits: 8 earlier messages at 500 chars, last message 2,000, reply tail 4,000, prediction 300 chars (:18-22). Custom API timeout 20 s (:17); agent one-shot 30 s (:404).
- Cleaning: text after the last `Message:`, first paragraph, trimmed of `" ' \` “ ”` (:122-132).

Settings gate
- Default off: `PredictionSettings` derives Default, `enabled: false` (crates/engine/src/registry.rs:158-160).
- Settings > General (per the comment at crates/ui/src/settings/shortcuts.rs:127; the card is built in that file), section "Predictions" (shortcuts.rs:1549). Row "Show predictions", meta "Suggest your next message in the composer. Tab accepts it." Second row when on: "Predict with", "A coding agent, or any OpenAI-compatible API." (crates/ui/src/settings/predictions.rs:429-475).
- The gate is engine-side. The client always subscribes.

## 2. Placeholders

Order, `sync_prediction` C:7963-7974, overridden by a whole prediction:
1. Plan on + harness asks (Claude Code or Mock, P:2618-2623): "Describe the goal. The agent writes a plan and waits for your OK." (C:115-116)
2. Plan on + other harness: "Describe the goal. The agent writes a plan and changes nothing." (C:117-118)
3. Not side chat, no bound chat, `state.no_project`: "What's on your mind?" (C:7971)
4. `idle_placeholder`, default "Do anything…" (C:7743; input built with it C:7493). `set_idle_placeholder` is used by task chat tabs (crates/ui/src/shell/task_actions.rs:1125).

Ask card input uses `ask_pill::PLACEHOLDER` (C:7627).

Cross-fade on plan flip
- 220 ms, `motion::EASE` = cubic-bezier(0.25, 0.1, 0.25, 1.0) (C:111; crates/ui/src/motion.rs:470).
- The outgoing text is captured at the flip (C:13360-13365). Progress `t`, reversed when turning off (C:13371-13377).
- Both painted in `text_faint`, wrapped to input width (C:6266-6300):
  - from: alpha `1 - t`, y offset `-4 * t`
  - to: alpha `t`, y offset `-4 * (1 - t)`
- Only painted while the input shows a placeholder (C:6270). Retarget is interruptible. Reduced motion settles at once.
- `plan_snap` jumps without animation (C:13357-13359).

## 3. Plan chip and Start plan

Placement: left group, after attach and the new-thread project chip, gap 4 (C:14195-14204). Shown when `plan_available`: main composer and descriptor `supports_plan`, true while the catalog loads (C:7437; P:2612-2616).

Chip, `render_plan_switch` C:13026-13088
- Height 28, padding x 9, gap 6, radius 8, text 12.5 rem-scaled.
- Track: 22 x 13, fully round. Knob: 9 x 9 at top 2, left `2 + 9 * t`, `surface_card`, `shadow_sm`.
- `t` = plan border tween: 300 ms `motion::EASE` (C:110).
- Colours by `t`: text/tone `mix(text_muted, accent, t)`; track `mix(wash(0.14), accent, t)`; chip bg `accent.opacity(0.12 * t)`; hover `wash(0.06)` only when off.
- Label "Plan" only when wide: `expanded || surface_width >= 720` (C:114, C:14187). `surface_width` = `last_available_width - 2 * 16` (C:14177-14186). The switch stays with no label.
- Tooltip (C:13075-13079), by `plan_asks`:
  - "Plan first: the agent plans and waits for your OK (⇧Tab)"
  - "Plan: the agent writes a plan and changes nothing (⇧Tab)"
- Click: `set_plan(!on)`, refocus input (C:13083-13086). Role switch, aria-label "Plan".
- State write: bound chat -> `update_chat_config` sets `config.plan`; draft -> `config.plan` local (P:2641-2649).

Shift+Tab, C:13847-13856, binding C:2197
- Input first: outdents a list line if it can (C:4493-4497). Otherwise propagates to the container.
- Container: if plan unavailable or `@`/`/` menu open, propagate (shell then does `focus_prev`, S:16618). Else toggles plan.

Plan on also changes the pill (C:14216-14247)
- Border `mix(pill_border, accent, t)`. Glow replaces `shadow_lg` (C:13245-13262): ring `accent * 0.14t`, spread 3, blur 0; soft `accent * 0.3t`, y 10, blur 40, spread -18.
- Forces expanded mode: `expanded = expanded_mode || plan` (C:13547). A flip while compact arms the height morph (C:13540).

Start plan button, `render_start_plan` C:13090-13170
- Only in mode Send and only when `plan_asks` (C:14051-14062). Other harnesses keep the send circle with plan on. Non-Send modes (Queue, Stop, Resume) keep their own button.
- Settled: height 28, full radius, bg `text`, fg `bg`, text 12.5 medium, padding x 12, gap 6, ARROW_UP 14, label "Start plan". Blocked: opacity 0.35, no click. Hover opacity 0.85. Click `on_submit`.
- Morph: 280 ms `EASE_BOUNCE` = cubic-bezier(0.3, 1.25, 0.5, 1.0), overshoots (C:112; crates/ui/src/motion.rs:605), read unclamped (C:14056).
  - width `28 + t * (label_width + 16)`, centred, clipped.
  - label `ml 6 * s`, `max_w label_width * s`, opacity `s`, with `s = clamp(t, 0, 1)`.
  - `label_width` measured from text at 12.5 medium.
  - aria id `composer-start-plan` on, `composer-send` off.

## 4. Access chip

Chip, `render_permission_chip` P:6934-7005. Sits in the right group, before the model picker (C:14362-14368, compact C:14436-14443). Absent on PR chat (C:14254).
- Height 24, padding x 6, gap 5, radius 6, text 11, `text_muted`. Open bg and hover bg `ink(0.05)`.
- Icon 12 by mode (P:62-68): Supervised CHECKLIST, Auto-accept edits BOT, Full access DANGER_TRIANGLE.
- Full access: icon only is `theme.warning` (P:6985). The label stays `text_muted`.
- Label when `chips_labelled` (same rule as Plan, C:14187); otherwise a tooltip with the same text (P:6990-6996). aria-label "Permissions: {label}".

Popover, `render_permission_popover` P:7008-7090, width 360 (P:6943), attached end-aligned (P:6998).
- Heading "Permissions". Row: icon 14, label, description 11 `text_muted`, CHECK 14 on selected.
- Full access row: icon and label `theme.warning` (P:7034, 7066).
- Labels and descriptions (crates/proto/src/agent.rs:603-617):
  - Supervised: "Ask before commands and file changes."
  - Auto-accept edits: "Apply edits, ask before other actions."
  - Full access: "Run commands and edits without asking."
- One offered mode adds a note: "{name} can't ask before acting, so it always runs with {label lowercase}." (P:7012-7024)
- Pick: `set_permission`, animated close (P:2562-2565).

Filter
- `offered_access_modes(descriptor)` P:328-334: field `HarnessDescriptor.access_modes: Vec<AccessMode>` (crates/engine/src/registry.rs:48).
  - Descriptor with non-empty list: that list.
  - Descriptor with empty list: `[FullAccess]`.
  - No descriptor (catalog loading): `AccessMode::ALL`.
- Shown mode `effective_access`: chat's `config.access`, else draft, passed through `resolve_access(wanted, &d.access_modes)` when a descriptor exists (P:2546-2559).
- `resolve_access` (crates/proto/src/agent.rs:626-639): empty offered -> FullAccess; offered contains wanted -> wanted; else highest offered `<= wanted`, else `offered[0]`.
- `AccessMode` wire kebab-case `supervised` / `auto-accept-edits` / `full-access`, aliases `ask` / `auto` / `full` (crates/proto/src/agent.rs:576-589). Order Supervised < AutoAcceptEdits < FullAccess.

## 5. Worktree badge (crates/ui/src/work_tree_badge.rs)

Tooltip, :7-18
- `Ahead{1}`: "1 commit not in {base}"; `Ahead{n}`: "{n} commits not in {base}"
- `Merged` dirty 1: "In {base}, 1 uncommitted file"; dirty n: "In {base}, {n} uncommitted files"; dirty 0: "In {base}"
- `Fresh`, `Detached`: no tooltip, so no badge at all (`?` at :44).
- `base` fallback "the base branch" (:44).

Look, :46-94
| | Composer | Sidebar surface |
|---|---|---|
| height | 20 | 16 |
| padding x | 6 | 4 |
| radius | 6 | 4 |
| text and glyph | 11 | 10 |

- Gap 3, medium weight, bg `color * 0.08`, text and glyph `color * 0.85`.
- Ahead: `text_muted`, ARROW_UP, count in mono font.
- Merged: `ChangeRequestBadgeTone::Merged.color`, CHECK, no count, plus a 5 px round `theme.warning` dot when dirty > 0.

Placement
- Session footer: after the branch chip, id `composer-work-tree`, Composer size, only when the chat has no change request (P:6357-6369). Cloud chats get none: `work_tree` filtered by `!cloud` (P:6313).
- Sidebar rows: expanded row after a spring (S:13922), compact row (S:13782), other chat row (S:14028); each hidden when a PR badge exists.
- Tabs (crates/ui/src/shell/tabs.rs:1855), after the title.
- Branch popover rows (P:6830), see item 7.

Data
- `Chat.work_tree: Option<ChatWorkTree>` (crates/proto/src/entities.rs:366), base = `Chat.branch` for chats (P:6362, S:9983). Arrives on the normal chats list. Shapes (entities.rs:369-398):
  ```rust
  #[serde(rename_all = "camelCase")]
  pub struct ChatWorkTree { path: String, branch: Option<String>, state: WorkTreeState, dirty_files: u32 /*default*/, removed: bool /*default*/ }
  #[serde(tag = "kind", rename_all = "camelCase")]
  pub enum WorkTreeState { Detached, Fresh, Ahead { commits: u32 }, Merged }
  ```
- Engine `observe` (crates/engine/src/work_trees.rs:529-560): base = main worktree's branch or head; `ahead` = commits in `{base}..refs/heads/{branch}` (:564); `classify` :76-103, first match: no branch -> Detached; branch == base -> Fresh; ahead > 0 -> Ahead; `made_commits` (ahead > 0 or the branch reflog shows own commits, :573-591), falling back to previous state being Ahead or Merged when unknown -> Merged; else Fresh.
- Refresh: `refresh_repo` after tool calls when the repo has linked worktrees or any chat is attributed (:370-382); a `notify` watch on the base `.git` and `refs/heads` with 300 ms debounce catches merges from outside (:14, :475-509). Worktree gone -> `removed: true` (:463).

## 6. Session footer label

`render_footer` P:6275. Only when the session's project has `git_detected`, else no footer (P:6308). Row gap 4, padding x 10 (P:118-126, P:6299), slot height 24 (C:159).

Left label, read-only (P:6312-6345), first match:
1. `is_cloud_device(chat.device_id, "")`: CLOUD, "Cloud"
2. `chat.work_tree` present: WORKTREE, "Worktree · {folder_name}", last path component of `work_tree.path` (entities.rs:383-388)
3. `chat.cwd` differs from `space.path`: WORKTREE, "Worktree"
4. else FOLDER, "Local checkout"

`work_tree.removed`: label max width grows to 240 and appends "· removed" in `text_faint`, nowrap (P:6333-6345).

Label look (P:6006-6048): height 20, gap 6, padding x 8, 12 medium, `text_muted * 0.6`, icon 12, max width 160, truncates.

Branch text (P:6346-6356):
- With work tree: `work_tree.branch` (live), else "Detached".
- Without: `chat.branch`, else "No ref".
- Cloud: read-only faded label (P:6370-6377). Everything else: chip that opens the popover.

Then in order: branch, badge, stats chip, copy chip, spring, PR badge (P:6403-6465).

## 7. Session branch chip and popover

Chip `footer_chip` P:5941-5985: height 20, max width 280, gap 6, padding x 8, radius 6, 12 medium, text hover-blends `text_muted * 0.7` -> `text * 0.8`, bg `element_hover` when open or hover-blended. Id `composer-session-branch`, GIT_BRANCH icon.

Popover `render_branch_popover` P:6741-6928, width 320 (P:6383)
- Search box on top, placeholder "Search refs…" (P:2848). List max height `clamp(menu_height - 144, 0, 224)` (P:5574, P:6791), row gap 2.
- States: no project "No project selected"; loading 4 skeleton rows; error retry row; ready empty "No refs found." (P:6778), 12 `text_faint`.
- Row cap `MAX_REF_ROWS = 300` (P:60). Over the cap, a footer: "Showing {shown} of {total} refs" (P:6923), 11 `text_faint`, padding 4.
- Sort for a session: rows with `worktree_path` first, stable (P:4605-4607). Filter on name.

Sections, session only (P:6794-6807)
- "Worktrees" above row 0 when it has a worktree. "Branches" above the first row with no worktree (and at row 0 if none have one).
- Header: 11 `text_faint`, padding x 8, top 2 first / 6 later, bottom 2.

Row, in order: name (truncate), badge, "switching…" while switching, tag (P:6843-6876)
- Tag session: worktree folder name when `worktree_path` is set; "main checkout" for the current row. Draft (not this popover's session mode): "current", "worktree". 10 `text_muted` (P:6816-6828).
- Badge: `row.work_tree_state` + `row.dirty_files`, Sidebar size, base = name of the row with `current` (P:6759-6762, P:6829-6838).
- Selected row: `session_ref_name` = live work tree's branch, else `chat.branch` (P:3427-3433).

Pick `pick_session_ref` P:3393-3425
- Row has `worktree_path`: move the chat there. Row is `current`: `path = null`, back to main checkout. Neither: stays open with note "No worktree for {name}" (P:3398), shown under a hairline, 11 `text_muted` (P:6902-6912). Sessions never switch branches.
- Moving to main when already there: closes, no RPC (P:3406).
- RPC `Mutate` (P:3412-3424), errors only logged:
  ```json
  { "op": "setChatWorkTree", "chatId": "<id>", "path": "<path|null>", "targetDeviceId": "<device, only when not local>" }
  ```
  Engine crates/engine/src/rpc.rs:1137-1141, 3345-3375. `select` rejects a path that is not a worktree of this project (crates/engine/src/work_trees.rs:206-236). On success the agent is owed a note: "This thread now works in {path} (branch {branch}).", "… (detached HEAD).", or "This thread now works in the main checkout {cwd}."

Refs RPC `ListRefs` (P:3322-3333; crates/engine/src/rpc.rs:6826-6840): `{ "repoPath": "<space.path>", "targetDeviceId"?: "<device>" }` (`repo` accepted as alias, rpc.rs:471-475) -> `Vec<RepoRef>`. Cloud branches use `ListCloudBranches { repo, defaultBranch }` (P:3310-3316). Shape entities.rs:1464-1476:
  ```rust
  pub struct RepoRef { name: String, current: bool, worktree_path: Option<String>, work_tree_state: Option<WorkTreeState>, dirty_files: u32 }
  ```

## 8. Side chat tab

`render_sidechat_tab` C:10150-10238, placed by C:13796, C:13812-13822.

Hidden when (C:10156-10162): composer bound by `chat_override` and not full chat; `side_chat`; `pr_chat`; no bound chat row (so New chat has none); the bound chat is itself a sidechat. The whole composer is also replaced when the chat is an expired sidechat.

Geometry
- Wrapper: `max_w 45%` of the row, `mr 16 * (trays + 1)` where trays = todo + queue present, `mb -(8 + 18)` so it tucks behind the pill (C:10222-10225; C:101, C:104).
- Row is `flex items_end gap 8`, corner content `flex_1`, then the tab (C:13813-13822). Right-aligned by that.
- Surface `queue_panel_surface` (crates/ui/src/queue.rs:288-310): border 1 `theme.border`; bg `composer_sidebar_tint` on dark frost else `input_glass_bg`; `shadow_lg` without frost; frosted radius 10, MENU_BLUR.
- Top corners radius 10, padding x 8, pt 0, pb 18 (overlap). Open: border `accent * 0.55`. Hover opacity 0.85.
- Content height 24, gap 5, text 11, colour `text` when open else `text_muted`:
  1. CHAT_ROUND_LINE 12
  2. status dot 6 px when the newest live sidechat is Working (`busy`), AwaitingInput (`warning`), Errored (`danger`); Idle none
  3. "Side chat" truncating
  4. shortcut hint, `kbd_hint`, 11, `text_muted * 0.5` (crates/ui/src/popover.rs:1147-1156)
- "open" = any live sidechat in `state.open_sidechat_tabs` (C:10164-10167).

Literal strings: aria-label "Side chat". Tooltip "Side chat (/btw): ask on the side, opens in the right pane" (C:10189).

Shortcut: `ShortcutId::ToggleBtw`, default `mod-;`, titled "Side chat" (crates/ui/src/settings.rs:2296, 2328). Hint from `badge_combo` of the current keymap. Action S:20453-20459: Chat route, no overlay owning the keyboard, selected chat not itself a sidechat.

Click: `request_sidechat(None, false)` (C:10193), event `OpenSidechat` -> `Shell::open_sidechat` (S:4198, S:7123-7155). Same path for the shortcut, `/btw`, `/sidechat`:
- Bare with nothing staged, and that side chat already showing: hides the right pane (S:7130-7137).
- Bare otherwise: reopen an open one, else the newest live one, else create.
- With a prompt: always a new one.

Create `CreateSidechat` (S:7332-7346, 30 s timeout; crates/rpc/src/lib.rs:149-152): `{ "sourceChatId", "chatId": <client uuid>, "targetDeviceId"?: <host device> }` -> `Chat`. A second create for the same source while one is out is ignored (S:7315-7321). Failure logged only.

`/btw [prompt]`, `/sidechat [prompt]` at send
- Names `btw` and `sidechat` (crates/proto/src/app_commands.rs:7-8). `sidechat_prompt` (:111-113) `Some(prompt)` for either; rest of the line is the first turn.
- Catalog: `/btw` inserted first in every harness's list unless already advertised, description "Side chat: ask about this chat without touching it", hint "prompt", BuiltIn; `/sidechat` runs when typed but is not listed (crates/proto/src/command_catalog.rs:62-75). Both are `zeron_owned_command`, inserted as plain `/name` (:115-123).
- `send` (C:10998-11005): clears the input, `request_sidechat(prompt, true)` carrying staged attachments and appshots, no turn on this chat. No chat bound: failure "Start a chat before opening a sidechat." (crates/proto/src/app_commands.rs:116, C:10110).
- First prompt goes through the sidechat's own composer: stage carried, `send_prompt` if non-blank, focus (S:7538-7551).

Expiry
- `SIDECHAT_LIFETIME_HOURS = 24` (crates/proto/src/sidechat.rs:3); `Chat::sidechat_expired`: is a sidechat and `now - created_at >= 24h` (crates/proto/src/entities.rs:593-597).
- Expired render replaces the composer entirely (C:13385-13407): padding 12, gap 8, text 12 `text_muted`, id `expired-sidechat`, "Expired after 24 hours. Create a new sidechat to continue.", flex 1, plus a Stop button only if a run is still live.
- Send guard in case it is reached: failure "Sidechat expired after 24 hours. Create a new sidechat to continue." keeps the draft (C:10962-10971).

## 9. Send button modes

`send_button_mode(run_live, has_text, stopped)` C:734-741:
- `!live && !text && stopped` -> Resume; `!live` otherwise -> Send; `live && text` -> Queue; `live && !text` -> Stop.
- `button_mode` C:10597-10608: editing a queued row is always Send. `has_text` = dictation active or text not blank or attachments/appshots/staged chips (C:657-659).
- `run_live` = `state.turn_in_flight(chat_id, now)` (C:10518-10525).

All are 28 px round, bg `text`, hover opacity 0.85. The mode swap has no transition: the element is replaced (C:14051-14062). Only Start plan morphs.

Stop (C:13181-13197)
- Id `composer-stop`, aria-label and tooltip "Stop", 11 px square radius 3 in `bg`.
- Click `interrupt_selected` -> `interrupt_chat` (C:11982-12015): one per chat while pending (`interrupting` set).
- RPC `QueueCommand`, params verbatim (C:843-848):
  ```json
  { "chatId": "<id>", "command": { "kind": "interrupt" } }
  ```
  Reply `{ "commandId": <id> }` (crates/engine/src/rpc.rs:5273). Failure: "Stop failed: {err}" in the composer's failure chip (C:12004).
- Param struct crates/engine/src/rpc.rs:370-380: `chat_id, command: SessionCommandPayload, transfers: Vec<AttachmentTransfer> (default), from_chat_id: Option<String> (default)`.
- Payload (crates/doc/src/commands.rs:37-59), `#[serde(tag = "kind", rename_all = "camelCase")]`: `Run { request, messageId }`, `Steer { prompt, messageId }`, `Interrupt { teardown /*default false, omitted when false*/ }`, `RespondInput { requestId, answers }`.
- What it stops: `teardown` absent means `sessions.stop_turn` (crates/engine/src/doc_host.rs:5245-5249). Doc comment crates/engine/src/sessions.rs:2658-2668.
  - Harness with `stops_turn_in_place` and started (claude, codex, opencode, acp, cursor, muse; crates/harness/src/*/mod.rs): only the turn stops. Subagents and background shells keep running, the runtime parks, parked questions are unblocked with empty answers. 15 s settle; if it does not settle, the runtime is torn down.
  - Other harnesses, or a run that has not started: `terminate`, background work dies with it (crates/engine/src/sessions.rs:2709-2712).
  - Also pauses the queue and cancels held sends and agent compact (crates/engine/src/doc_host.rs:5242-5244).
  - Returns false with no effect if no turn in flight (doc_host.rs:5236-5240).
- `teardown: true` is sent only by the supervisor path, not by Stop (crates/engine/src/doc_host_supervisor.rs:1493). A background task is stopped on its own: `StopBackgroundTask { chatId, taskId, targetDeviceId }` (crates/ui/src/composer/background.rs:1903-1915; crates/rpc/src/lib.rs:406).
- Enter never stops: Stop and Resume modes ignore Enter (C:10726-10732, issue #406).

Resume (C:13198-13218)
- Id `composer-resume`, aria-label "Resume", PLAY 12 in `bg`, ml 1. No tooltip.
- Shows when: `resume_offer` true (crates/ui/src/transcript.rs:3533-3541) and composer empty and no live run. `resume_offer`: indicator not Working/AwaitingInput, and `turn_stopped(last entry)` (crates/doc/src/schema.rs:1718-1723): last role User, or status Aborted, or not Streaming with a trailing Error part.
- Click `resume` (C:10764-10769): returns if `send_blocked`, else sends literal `"Resume without asking to continue."` (`RESUME_PROMPT`, crates/proto/src/agent.rs:377) as an ordinary turn via `send_prompt`, not queued unless the mode is Queue (C:10757-10760).
- Transcript shows that prompt as a divider "Resumed" with hint = the prompt, not a user bubble (crates/ui/src/transcript.rs:1760-1773).

Send / Queue (C:13219-13240, `send_circle` C:13267-13294)
- ARROW_UP 14 in `bg`. Blocked: opacity 0.35, aria-disabled, no hover, no pointer.
- Tooltip order: "Out of Cloud credits", else "Queue message" when Queue, else "Send message". aria-label "Queue message" or "Send message".
- Click handler when `!blocked || explains` (C:13229). So out-of-credits is dimmed but still clickable.
- Queue submit: the row joins the queue; steers per setting `follow_up_behavior`, inverted by the modifier chord when plain Enter is the send key (C:745-753, C:10745-10749). Busy turn-boundary harness with Steer shows a one-line notice, 11 `text_faint` (C:13747-13763).

Out of Cloud credits
- `out_of_cloud_credits` C:10552-10576: `cloud_status.credits <= 0` (crates/ui/src/cloud.rs:465-467) and (bound chat on a Cloud session or Cloud device) or (draft and `runs_on_cloud`, P:4676).
- Block `send_blocked` C:10579-10595: true when finishing queue edit, compacting, out of credits, review comment flush pending, or for a draft with no runnable agents (only once catalog loaded).
- Submit path C:10733-10740: error toast "You're out of Cloud credits. Add credits to send." with action "Add credits", opens Settings > Billing (crates/ui/src/cloud.rs:470-483). Blocks Send and Queue, including Resume via `send_blocked`.

## 10. Type to focus and paste to focus

Called from `Shell::on_key_down`, after Tab handling and PR shortcuts, before Esc handling (S:16642-16646). Consumes the key when handled (stop propagation).

`type_into_composer` S:16704-16727
- Not when: `event.is_held` (auto-repeat), Cmd, Ctrl, or Fn held. Shift and Alt are allowed (S:16711-16714).
- Printable = `keystroke.key_char` non-empty with no control characters (S:16715-16720). So Tab, Enter, Esc, arrows, Backspace do not count.
- Inserts: `window.focus(input)` then `input.replace_text_in_range(None, text)` (C:11969-11974). Inserted at the input's current selection, then focus stays. Same path as normal text, so the first character is not lost.

`paste_into_composer` S:16729-16748
- Key `v`, not held, exactly one of Cmd or Ctrl (`modifiers.platform == modifiers.control` rejects), no Shift, Alt, Fn.
- Focus input, then `input.paste(&Paste)` (C:11976-11980).

`typing_target` gate S:16752-16782. Returns a composer only when focus is on one of:
- Right pane or tabs navigation focus (`in_right`).
- Sidebar peek or rail contents (`on_sidebar_control`), and no chat rename, no spaces menu, no rail capture open.
- Sidebar view trigger.
- `shell_focus_parked`: nothing focused, `unfocused`, `shortcut_focus`, `navigation_focus.main`, or `sidebar_peek_focus` exactly (crates/ui/src/shell/pr_chat.rs:208-214).

A focused text input never qualifies (comment at the top of `typing_target`), it inserts through the platform path.

Target: main composer, unless the resolved right surface is a side chat and (focus in right pane/tabs, or right pane expanded and open); then that side chat's composer. Final check `shortcut_focus.contains(composer focus)`, so a composer outside the shortcut focus scope gets nothing. Route is not explicitly checked in these functions.

## 11. Esc order

Capture phase, `on_key_down_capture` S:16561-16598, first match stops:
1. Voice stage open: close.
2. Sidebar session transfer or lifted palette: cancel.
3. Command palette open: close.
4. Switcher open: close.
5. Settings route: return without handling.
6. `capture_escape_surface` (S:16479-): What's New, skill dialog, help menu, device rename; blocking confirms and chat/space menus swallow it; harness updates; chat rename; more.

Bubble, inside the composer first, stopping at the first handler:
- Dictation active: cancel (input C:4573-4579; pill block C:14603-14606).
- `@` or `/` menu open: `MentionDismiss` (C:4580-4583). `mention_open` is `mentions.is_open() || slash.is_open()` (C:9505-9516).
- Queue-row edit: cancel, row keeps old text (C:13857-13869), only if no `@`/`/` menu.
- Question wizard on own composer (C:12200-12212): input unfocused or empty -> back a page, or dismiss when on first page with no pick and empty input (`wizard_escape_dismisses`, C:858-861). Input focused with text: nothing, but stops propagation.
- Ask panel in the tray: Esc bubbles so the tray closes (C:12199). `close_ask` defers, keeps picks and typed text (composer/ask_pill.rs:279-287).
- Waiting card focused: `close_waiting` (composer/waiting.rs:512-514).
- Picker popover focused: profile edit steps back; setting submenu closes; compact model list steps to panel; else `animate_close` (P:5380-5447, P:5502-5506).

Then `Shell::on_key_down` S:16600-:
1. Sidebar peek dismiss (S:16606).
2. PR chat expanded: fold (S:16647).
3. PR page closes if parked and no overlay (S:16652).
4. Target composer = side chat whose composer has focus, else main (S:16658-16668).
5. `dismiss_corner_card` (composer/ask_pill.rs:289-302): config panel, then waiting, then roster; each returns on first close (S:16670-16675).
6. `resolve_shell_escape` S:3126-3147: if setting `escape_stops_active_agent`, route is Chat, not already interrupting, indicator Working or AwaitingInput: `interrupt_chat` (same `QueueCommand` as Stop). Otherwise ignored.

Setting `escape_stops_active_agent` defaults false (crates/ui/src/settings.rs:2109).

Blur: Esc does not blur the composer. There is no Esc path to `window.blur` (only C:6508, the mouse path below).

Click outside
- Any input: a left press outside a focused `ComposerInput` calls `window.blur()` during capture, so the clicked control can still take focus (C:6504-6509).
- Press inside the pill (padding, action row) refocuses the input, unless a picker, review menu or comments menu is open (C:14221-14233).
- `on_mouse_down_out` closes: `@` menu (composer/mentions.rs:419), `/` menu (composer/slash.rs:634), pickers (P:6563, P:6625, except during a model-switch dialog and on the setting submenu), setting child (P:8452), review menu (composer/review_chip.rs:1044, except its submenu), comments menu (composer/staged_comments.rs:174), waiting card (composer/waiting.rs:533), background roster and shells menu (composer/background.rs:893, 1049).
- `@` and `/` also close on any render where the input lost focus or a wizard is active (C:13409-13418).
- A press on an open picker's own trigger closes rather than reopens, and returns focus to the composer (P:2747-2760).

## 12. Grow rules

Two modes. Compact: one line, height 49, input between controls. Expanded: textarea above an actions row (C:96, C:14308-14380).

Heights (C:78-96, C:73, C:174, C:246-250)
- Line height 22.75, text 14. `TEXTAREA_PAD_V = 20`, `pt 16 pb 4`.
- `composer_total_height(content) = clamp(content + 20, 76, 260) + 42 + 2`: range 120 to 304.
- Actions row 42 (2 + 32 + 8). Past the cap, the input scrolls with 12 px edge fades (C:177).
- New chat is always expanded (C:13875). Session composer: `expanded_mode || plan` (C:13547).
- Attachment, appshot and comment strips add to the height in both modes (C:13921-13923).

Flip, `composer_flip` C:202-222
- Newline: expanded. Capacity < 200: expanded.
- Compact expands when text width > capacity. Expanded collapses when text width < capacity - 32, and not resizing.
- Capacity is measured compact width - 8, tracked by width deltas while expanded (C:13469, C:13491-13505). Collapse waits 150 ms after a width change (C:191, C:13472-13487). One flip per layout pass (C:13453).

Motion
- Height tween on any target change > 0.5 px: 180 ms `COLLAPSE` = `EASE_OUT` (C:13960-13968, C:467-473; crates/ui/src/motion.rs:596). Starts from the current rendered height, tracks the live target, reverses without a pop (C:501-503).
- Text padding top eases 12 -> 16 (C:545); action inset 8 -> 12 (C:533); actions row y delta `CLUSTER_Y_DELTA` = 0.5 px decays (C:518, C:561).
- Collapse: text glides down by `max(from - 53, 0) * (1 - p)` (C:554).
- Text wrap width does not tween. During a reveal the viewport stops on a whole row boundary (`input_reveal_height`, C:278).
- Snap, no tween: reduced motion, first paint, within 250 ms of a route change (C:565-572, C:583-599).
- Dock owns the height during route transitions: the local morph is disabled (C:13532-13537, C:13924-13956).

What moves
- The pill's bottom edge is stationary; growth moves its top edge (comment C:14248-14251, and the morph anchoring comment above C:518). Controls pin to the bottom: absolute row expanded, bottom-justified row compact (C:14337-14351, C:14396-14400).
- Above-composer content in flow (failure chip, notices, side chat row, todo, queue) rides up with the pill, as the composer is bottom-anchored in a column with gap 8 (C:13574-13581).
- Corner card and roster: absolutely positioned `bottom_full` on sessions, out of flow; in flow on New chat (C:13797-13811).
- Transcript: shell measures the stack each paint and reserves the destination height, not the animated one (S:17979-17990). The correction is `dock_layout.height(docked) - pill_height`, only when a dock frame is set, else 0 (C:13990-13992). So with a dock frame the transcript clearance does not follow the height tween frame by frame.

Dock (crates/ui/src/composer_dock.rs)
- `docked_composer` :544 wraps the composer; `shift_x` :563 moves it off its centred slot, applied at positioning.
- Docked y = bounds top. Hero (New chat) y = `max((viewport - height) * hero_anchor + 8, hero_floor)`, default anchor 0.5 (:375-377, :675-679). Comment: anchor by the top of the input surface.
- Position glides with `Glide`; settled within 0.1 px and 1.0 velocity (:306, :688-691). Terminal reservation never follows the animated limit (comment in `request_layout`).

Panel handoff, composer_dock/panel_handoff.rs
- 320 ms, geometry swap at 0.22 (:4-6).
- `opacity = from * (1 - smoothstep(p, 0, 0.18)) + smoothstep(p, 0.26, 1)` (:34-38); fully hidden between 0.18 and 0.26, so swap is unseen.
- Fires when dock state changed or navigation happened, and the column differs by > 0.5 px on either value, or one is running (:52-57). Reversal keeps current opacity. Disabled clears it. Same-column navigation and plain resize do not fade.
- After the switch, y travels 12 docked / 8 hero with `stage(p, 0.22, 1)` when the route changed (composer_dock.rs:318-330). Duration scaled by `motion::speed_scale()` (:419).

## 13. Fenced code highlighting in the draft

`syntax_spans` crates/ui/src/composer_markdown.rs:38-73
- Parser pulldown_cmark. Only fenced blocks with a language tag: first word of the info string (:50). Prose and fence markers stay neutral.
- Limits: draft > 128 KiB gives nothing (:39), 16,000 spans total (:62, :86).
- Nested fences: body stitched from text events so multiline state survives, spans mapped back to raw offsets (:53-58, :96-106).

Grammar: `zeron_syntax::highlight_with_limits { source, path: None, fence_tag: Some(language) }` (:81-92). tree-sitter 0.26.11 + tree-sitter-highlight (crates/syntax/Cargo.toml:10-11). Grammars in that Cargo.toml :12-37: rust, javascript, typescript, python, go, json, bash, toml, md, html, css, yaml, c, cpp, c-sharp, java, kotlin, swift, ruby, php, sql (sequel), lua, luau, nix, make, containerfile. Aliases `language_for_alias` crates/syntax/src/lib.rs:854. Unknown tag: no spans.

Run: background executor per edit, in `ComposerInput::render`, only when `mentions_enabled`. Result dropped unless input still equals source. Old spans clear at once on edit, so colours return after parse (C:6396-6421). Applied only when `syntax_source == content` (C:5171).

Colours (C:5248-5295)
- Any code face (fenced, inline): `background_color = theme.code_wash` (C:5278).
- Code run colour: `style.color` by default, else `theme.syntax.color(kind)` for the span at that run (C:5288-5296). Chips excluded.
- Inline code has no syntax spans (test crates/ui/src/composer_markdown.rs:576), so it is `code_wash` with default colour.
- `SyntaxPalette` crates/ui/src/theme.rs:381-, mapped from `HighlightKind` (crates/syntax/src/lib.rs:62-) in `color` theme.rs:415-447. Base palette theme.rs:493-573; a theme variant's `syntax` map overrides per key, camelCase (`stringSpecial`, `typeBuiltin`, `functionBuiltin`, `variableSpecial`, `markupHeading`, ...; `from_variant` theme.rs:450-491).
- Four hues, all with saturation x 0.72 (`git_graph_tone`, theme.rs:585-588):
  | hue | dark oklch | light oklch |
  |---|---|---|
  | indigo | 0.673 0.182 276.935 | 0.47 0.20 276.966 |
  | pink | 0.718 0.202 349.761 | 0.47 0.17 0.584 |
  | emerald | 0.765 0.177 163.223 | 0.46 0.11 163.225 |
  | amber | 0.828 0.189 84.429 | 0.47 0.12 48.998 |
- Mapping, same in dark and light:
  - indigo: keyword, function, markup_heading, markup_strong
  - emerald: string, type_builtin, constant, markup_raw
  - pink: string_special, escape, function_builtin, macro_name, variable_special, tag, markup_link, markup_emphasis
  - amber: number, boolean, type_name, constructor, property, attribute, label, markup_reference
  - text input: variable, parameter, operator, punctuation
  - comment input: comment
  - danger input x 0.72 saturation: invalid
- Default dark inputs: text `neutral(0.922)`, comment `neutral(0.60)`, danger `oklch(0.704, 0.191, 22.216)` (theme.rs:1259-1264).
