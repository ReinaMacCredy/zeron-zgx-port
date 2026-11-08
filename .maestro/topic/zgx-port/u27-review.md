# U27 review (independent)

Scope: `git diff e44a2d7..54b3216 -- apps/zgx` (commits 9e196f6, 96624b4, 66f7b3b, 75813d4, 2e08c58, eae48e8, 27fcfcc, e8e7811, 3ff163c, and the blesses). I read it against:
- the brief, CLOUD-RULES, every part of `u27-report.md`, and NOTES' acceptance list;
- zgx at the pinned rev (`~/.cargo/git/checkouts/zgx-*/50ef451`): `zgx-script/src/value.rs` (how a Luau table crosses to JSON), `calls.rs` (`ui.call` on an unknown action), `docs/reference/state.md` (what owns what, module-scoped keys), `docs/scripting.md` (`ui.after(0)`);
- the engine and proto: `crates/proto/src/routing.rs`, `crates/engine/src/rpc.rs` (`SET_ROUTING_SETTINGS`), `crates/rpc/src/lib.rs` `parse_params`, `crates/engine/src/workspace_files.rs` (outside reads), `crates/engine/src/registry.rs`, `crates/update/src/lib.rs`;
- gpui: `shell/command_palette.rs` (Escape, drag, `recent_threads`), `state.rs` `apply_pending_deep_link`, `shell/skills.rs` `move_skill_to_trash`, `notice.rs` (notice copy), `usage.rs` `nice_scale`.

What I ran:
- From `apps/zgx`, the new suites, all green: Skills 7/7, Routing 2/2, palette 15/15, Experimental 3/3, Tools 3/3, "outside the chat's folder" 1/1, "lifted row" 1/1.
- Probes in a copy of `apps/zgx/ui` in my scratchpad (`exp/`), with a throwaway `tests/zz_review.test.luau` and two fixture edits there. Afterwards the test was deleted and the edited copies restored. The copy now matches the repo, and `git status` is clean.
- No cargo, no host build, no Dev, no network. The seven variables were unset.

Findings by severity: 1 high, 3 medium, 6 low (10 in all).

## Must fix

1. **high**: Settings → Routing: every change except a role pick is refused by a real engine that has no role set. Place: `apps/zgx/ui/screens/settings/routing.luau:107-123` (`save`, line 113 `next.roles = next.roles or {}`).
   - **What is wrong:**
     - zgx sends an empty Luau table as a JSON array. `Value::map` gives `List([])` for no fields (zgx-script `value.rs:548`, "an empty map is `{}`, as Luau gives it"), and `to_json` writes a list as `[]`.
     - So on an engine with no routed role (`roles: {}`, the default), the page sends `"roles": []`.
     - The engine parses it with `serde_json::from_value::<RoutingSettings>` (`rpc.rs:4641`, `rpc/lib.rs:1133`). `roles` is a `BTreeMap<Role, RoleRoute>` (`proto/src/routing.rs:153`), and a map cannot be read from a sequence: BadParams, "invalid type: sequence, expected a map".
     - The page then puts the old value back and shows the engine's words under its line.
     - This hits When out of quota, Add fallback, Remove, Mid-run and Native sub-agents. These are 5 of the page's controls, and the page's first use on a fresh engine.
     - A role pick works, because it fills `roles`, and a role is never removed again. That is why the first test passes.
   - **Why the test passes:** `ui/settings_stub.luau:152` starts with `roles = {}`, and `:401` stores whatever comes. The second Routing test's first step is exactly this case (`settings_routing.test.luau:70-73`).
   - **How confirmed:** by reading the conversion code on both sides (no host build allowed here).
   - **Fix:**
     - In `save`, drop an empty `roles` before the call. `RoutingSettings` is `#[serde(default)]`, so a missing `roles` reads as empty. Note that `save` shadows Luau's `next` with a local, so test emptiness some other way, not with `next(t)`.
     - Or have `settings.engine` turn `"roles": []` into `{}` for SetRoutingSettings.
     - Make the stub refuse a `roles` that is a list, so the test can fail.
     - Rerun on the Mac against a Dev engine with no roles (U27-M11).

2. **medium**: Skills → Try now never keeps the new chat's agent. Place: `apps/zgx/ui/screens/skills/init.luau:99`.
   - **What is wrong:**
     - `ui.persist("chat_new_defaults", {})` here is the state `screens/skills/init.luau::chat_new_defaults`. Module keys are their own (zgx `docs/reference/state.md:603`), so this is not the composer's `screens/chat/composer.luau::chat_new_defaults`.
     - It is always `{}`, so `now` is nil and the middle rule ("else keeps the new chat's agent if it has it") never applies. With the All filter, Try now always takes `e.harnesses[1]` and switches the new chat's agent and model.
   - **Repro (probe):**
     - Set the composer's defaults to `{ model = "gpt-5.5" }` (Codex), open `code-review` (both agents have it) with the All filter, press Try now.
     - Result: `chat_model = opus`, and Skills' own `chat_new_defaults.model = nil`. Expected: the chat stays on Codex.
     - The page's test only covers the filter rule (`skills_page.test.luau:159-170`).
   - **Fix:**
     - Read the composer's defaults from the module that owns them: export `defaults` from `screens/chat/composer.luau`, or share it with `ui.shared`.
     - Add a test case with no filter.
   - **Related, pre-existing (U26):** `screens/tasks/card.luau:239` has the same line. The task card's Start therefore always starts on the catalog's first model, which goes against U26's recorded default "Start on the card uses the new-chat composer's last model".

3. **medium**: the Themes library's seven new host actions are not guarded for an older host. Places: `apps/zgx/ui/screens/themes/state.luau:70-78`, and `page.luau:162-183`, `:547`, `:556`.
   - **What is wrong:**
     - The actions are `themes.analyze`, `add`, `reload`, `unlink`, `duplicate`, `reveal` and `review`.
     - `ui.call` raises on a name the host lacks (zgx-script `calls.rs:1094`, "no host action named …"), and nothing here catches it. The brief asks for each new host action to be guarded.
     - On a host built before 1b, such as the hot-reloaded Dev 60 and 61 in NOTES, Import theme can no longer import.
   - **Repro (probe, fixture's `analyze` stub removed so the real `ui.call` runs):**
     - Import theme, then Browse…: `runtime error: no host action named 'themes.analyze'` from `page.luau:170`.
     - The dialog shows its source and nothing else: no themes found, no error line, and `analyzing` stays set (it is set at `:169`, before the call raises).
     - Review mapping and Duplicate as editable are offered for every imported theme and raise the same way.
   - **Fix:**
     - Wrap the wrappers in `pcall` and turn a failure into a rejected promise, or say "This Zeron is too old for …" in `add_error` or a toast.
     - Hide Review and Duplicate when an entry has no `origin` (an old host never sends one), as Reload, Reveal and Unlink already are hidden.

4. **medium**: the palette drag's "brings it back" test cannot fail. Places: `apps/zgx/ui/tests/palette_habits.test.luau:227-239`, and `ds/command_palette.luau:2250-2295`.
   - **What is wrong:**
     - `app:drag` gives no frame mid-drag (the report says so), so the `ui.after(0)` that closes the palette never runs before the drop.
     - The drop therefore takes the "still open" branch (the field refocused). It never takes the branch the row claims: closed under the drag, then reopened with its search, scope and focus.
     - Nothing asserts that `split.dragging` goes back to false.
   - **How confirmed:** in the scratch copy I replaced `elseif not open:peek() then open:set(true)` with `elseif false then`. The test still passed.
   - **Further risk, unproven:** this path depends on zgx delivering `on_drag_end` to a row whose palette was unmounted mid-drag. If zgx does not, an unaccepted drop leaves the palette gone and `split.dragging` stuck true (split drop zones showing).
   - **Fix:**
     - Drive the test in steps that let the close happen (a press, then `frames(2)`, then the release, if the harness has it).
     - Or test `on_drag_end` with the palette already closed: call the handler after `shell_palette_open` is false and assert it reopens with the query and that `split.dragging` is false.
     - Keep U27-M16 for the real pointer.

## Low

5. **low**: a deep link to a side chat says "The linked conversation was not found". Place: `apps/zgx/ui/screens/shell/route.luau:666`.
   - **What is wrong:**
     - The hold looks only in `now.chats` and `now.archived`. gpui's `apply_pending_deep_link` (`state.rs:4824`) searches `self.chats`, which holds every chat, children included (the palette's thread search relies on that).
   - **Repro (probe):** run `side_chats`, then `app.link = { seq = 1, chat = "s1", linked = true }`. Result: route `/`, and the not-found toast.
   - **Fix:** also search `now.children`, and open a child with `lanes.open_thread` (as the palette's side-chat rows do).

6. **low**: Settings search's tie order now depends on which pages were opened first. Place: `apps/zgx/ui/screens/settings/search.luau:60` (`page_order` in load order).
   - **What is wrong:**
     - Since 2b, a page indexes itself as it loads, so `page_order`, which breaks ties in `find` (`score*10000 - n`), is the load order, not the list's order.
     - This also orders ⌘K's In Settings rows (`rows()`).
   - **Repro (probe), query "model":**
     - General first: `… Thread naming | Breakdown | Agent profiles | Code review | Routing | Roles`.
     - Routing opened first: `… Routing | Roles | Thread naming | Breakdown | Agent profiles | Code review`.
   - **Fix:** in `index`, place a new page by its position in `settings.pages` (or a rank `init` passes), not at the end.

7. **low**: after a script reload, the update prompt's module (and `about.luau`) can load inside a build. Places: `apps/zgx/ui/screens/engine/update.luau:44` and `:113`.
   - **What is wrong:**
     - `prompt_loaded` is a `ui.state`, which outlives a reload. A plugin turned on reloads the scripts.
     - After the prompt has been used once, the next `Watch` build therefore calls `boundary.load(PROMPT)` inside its presence content. That requires `about.luau` for the first time in the new VM, so About's top-level `beta` effect (`about.luau:158`) belongs to that build. This is the case part 2b's rule forbids.
     - If that build is replaced (`boundary.rebuild` of `@app/screens/engine/update`, or a template swap), the "Get beta updates" switch stops following `about.now.channel` until the next reload.
   - **How confirmed:** by reading; not reproduced.
   - **Fix:** make `prompt_loaded` a plain local flag, set by the command's timer. Or have the presence key read a state that the command's timer sets after loading, and have `Watch` never load the module itself.

8. **low**: in zh-Hans, the Settings list shows four page names in English. Place: `apps/zgx/ui/screens/shell/settings.luau:242` (`TITLE_KEYS`).
   - **Repro (probe), zh-Hans nav:** `… Appshots | Computer use | 账户 | Usage | 浏览 | 历史记录 | 提供方 | 智能体配置 | Compaction | Code review | 工具 | 路由 …`.
   - **What is wrong:** `TITLE_KEYS` has no `usage`, `computer`, `compaction` or `code_review`. These are pre-existing (U20, U25 and older), not new U27 keys. Part 1 edited this table and part 4 reworked Usage.
   - **Fix:** four lines (`settings.usage.title`, `settings.computer.title`, `settings.compaction.title`, `settings.code_review.title`, or the keys those pages use).

9. **low**: two buttons in the GitHub plugin drop keyboard focus when pressed. Places: `apps/zgx/plugins-builtin/github/board.luau:449-482` (Refresh), and `viewer.luau:2071-2090` (Copy link).
   - **What is wrong:**
     - Both live in a `ui.presence` keyed by their state, so a press builds a new node: Refresh becomes a ring, Copy link becomes "Link copied". A keyboard user's focus goes with the old node.
     - Refresh's key also includes its tooltip text, worked out again on each `on_hover` (`fresh_tick`). When the minutes have moved on, the button is rebuilt under a resting pointer, and its tooltip can miss the hover.
   - **How confirmed:** by reading.
   - **Fix:** keep one button and swap its icon, label and tooltip through functions. Show the ring inside the same button.

10. **low**: two different skills with the same name get the same node id. Place: `apps/zgx/ui/screens/skills/init.luau:225` (`skills-card-{e.name}`).
    - **What is wrong:** `group` keeps same-named skills apart when their bytes differ (a Claude `review` and a Codex `review`), so the grid has two `#skills-card-review`. Tests, `zgx inspect` and the app API cannot reach the second.
    - **Fix:** key the id by the entry's path (or its index).

## Checked and fine

- **Lazy Settings pages (2b):**
  - No page module declares a `ui.command` or `toast.action`.
  - Every top-level `ui.effect` or `ui.computed` in `screens/settings/*.luau` serves its own page only (about, appearance, general, members, profile, tools).
  - Loads run from the route effect's `ui.after(0)` or `load_all`'s timer chain. zgx documents `ui.after(0)` as firing before the next frame, and a timer callback's makings belong to the script (`state.md:439-444`).
  - General's build requiring `shortcuts` is harmless: shortcuts has no effects, only states and its index.
  - Archived as a module page is fine.
  - A failed module shows `boundary.Failed` alone, instead of breaking Settings.
  - Search and ⌘K both call `load_all`. In the probe every page was indexed by the first read after typing.
  - `Page.view` made optional is cast where it is called.
  - The `settings_motion` guard tests the right thing.
- **Lazy `ds/init.luau` (part 5):**
  - The index has the same 112 keys as at e44a2d7, each to the same expression (89 lazy, 23 eager).
  - No lazy ds module has a top-level effect, computed, command or `ui.theme.tokens`. They have only `ui.shader` and `ui.layer_shader` handles; `annotation_layer` is not in the index.
  - Nothing iterates `ds`.
  - The warm-up is a top-level timer.
  - Types stay `typeof(all())`. Running luau-lsp is U27-M38's.
- **Skills page:**
  - It loads in `boundary.screen`. The skills modules hold only states; the store's `disabled` is invocations' own persist, as carried.
- **`src/skills.rs`:**
  - Only paths the last list named are read, opened, revealed or moved.
  - Trash moves SKILL.md's folder (a symlinked folder moves as the link, never followed), matching gpui's `move_skill_to_trash`.
  - `open` and `trash` are refused in a preview.
  - Each call from the page is `pcall`ed.
- **Outside-folder links:**
  - Read only holds twice: the editor's `readonly`, and `workspace.save` refusing any `meta.readonly`, which the engine sets to `outsideWorkspace` (`workspace_files.rs:1740`). Binary, symlink and too-large files keep their own reason, so they stay read only too.
  - Task boxes are off.
  - A deep link can only open a chat or a Settings page, or toast. No file path is reachable through `zeron://`.
- **`uncompose_comment`:**
  - It needs "compose", is added to `OWN_ACTIONS`, removes only comments whose `plugin` is the caller, and is `pcall`ed in the SDK.
  - All 13 SDK copies are byte-identical.
- **`ENGINE_METHODS`:**
  - Each of the 7 additions has a page that needs it. PreviewRoutes, UpdateHarnesses and WatchLimitResumes stay out.
  - Pasted keys (`jevApiKey`, `apiKey`) are write-only and never kept in state.
- **Usage polling (`agents.rs`, `sessions.rs`):**
  - No request storm: of two scheduled looks the sooner stands, and the 30 s and 60 s floors hold.
  - Superseded timers exit, and `turns` is pruned to live chats.
  - A first sighting and another device's turn are not counted.
- **`menu_bar.rs` Edit menu:** no app command binds ⌘Z, ⌘⇧Z, ⌘X, ⌘C, ⌘V or ⌘A, so holding those keys takes nothing.
- **`themes.rs`:** compiling runs off the main thread. Its exposure to a template preview is the same as the existing `themes.import`.
- **`links.rs`:** the workspace wait is bounded (30 s), and the notices map to gpui's words.
- **Ported logic:**
  - `about.version_newer` matches crates/update's ordering: core numbers, then pre-release, numbers below words.
  - `usage.nice_scale` matches gpui's.
- **Carried settings:** every target is a real `ui.persist` key in the named module, with values the app takes (switcher ids, Appshots destinations, send keys).
- **Locales:**
  - 279 new or changed app keys, 10 for Git and 29 for GitHub, all present in zh-Hans.
  - None is left in English, except three that are product names (Appshots, Jev · TypeSafe, Jev · OpenRouter).
  - Every literal key the diff uses exists, and the dynamic families (routing roles and policies, Devices statuses, theme bylines) are complete.
- **v2:** the four changed files that have v2 copies (composer, lane_tab, shell init, page) all carry the change. v2's shell mounts the update Watch.
- **Palette:**
  - Escape at the root, the open chat left out until searched for, side chats and ⌘1–⌘5 match gpui's `close_command_palette`, `recent_threads` and thread search.
- **Smaller pieces:**
  - The Git commit box's `on_submit` is ⌘↵ only (`ds/text_area.luau:146`).
  - The Delete-for-untracked question and the merge confirm read as gpui's.

## After review
