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

Delegate pass (2026-11-08, Linux, main checkout from cf50b1a, not committed). Mock only, the seven variables unset, no Dev launched, no host build (the bin test binary `zeron_zgx-c4b9496a010cc8e3` already on disk reads `ui/` and `plugins-builtin/` at run time, so its Luau-backed tests ran against this tree without a rebuild). All 10 fixed; one low (9) has no new test, reason below. Every new test was seen red on the unfixed tree for the review's reason, then green.

1. **Fixed (high, Routing `roles: []`).** Engine type checked: `crates/proto/src/routing.rs` `RoutingSettings` is `#[serde(default)]` with `roles: BTreeMap<Role, RoleRoute>`, so a missing `roles` reads as empty and a list is refused.
   - Stub: `ui/settings_stub.luau` `SetRoutingSettings` now refuses a `roles` that is empty or array-like (what zgx sends as a JSON list) with "invalid type: sequence, expected a map", and stores `roles = {}` when it is left out, as the engine answers.
   - Page: `screens/settings/routing.luau` `save` keeps `roles` in its local state but sends a copy without it when it holds no role (emptiness tested with a loop, `next` being shadowed there).
   - Test: "Routing: when out of quota, the fallback list, …" (`tests/settings_routing.test.luau`) now also asserts no refusal after its first change. Red before the page fix: `nothing matches role:button "Remove Codex GPT-5.5"` (the out-of-quota pick and Add fallback were refused and put back). Green after.
   - U27-M11 still stands for the real engine.
2. **Fixed (medium, Try now and the task card's Start).**
   - `screens/chat/composer.luau` (and its v2 copy) publishes its `chat_new_defaults` as `store.new_defaults` (`screens/chat/store.luau` declares it), as it already publishes `store.dismiss_cards`. The persisted key stays the composer's, so nothing a user kept moves.
   - `screens/skills/init.luau` `try` and `screens/tasks/card.luau` (`new_chat_model`, Start's effort and access) read that state instead of a private `ui.persist` of the same name.
   - Tests: "Skills: Try now with no filter keeps the new chat's agent when it has the skill" (red: `expected "opus" to be "gpt-5.5"`), and "Start uses the new chat composer's last model, not the catalog's first" in `tests/tasks_page.test.luau` (red: the card's agent said "Opus"). Both green.
3. **Fixed (medium, Themes on an old host).**
   - `screens/themes/state.luau`: `analyze`, `add` and the five entry actions (`reload`, `unlink`, `duplicate`, `reveal`, `review`) go through a `pcall`ed `call` that turns "no host action" into a refused promise with `unsupported = true` and the translated `themes.page.host_too_old` ("Update Zeron to use this." / "更新 Zeron 以使用此功能。"), which the page shows where it shows any refusal (the dialog's error line, or the toast under "Couldn't …").
   - `screens/themes/page.luau`: when Analyze is unsupported, the dialog falls back to the old host's `themes.import` (a copy of all the source holds, as a dropped file is) and closes on success, so an old host can still import. Review mapping and Duplicate as editable show only for an entry with an `origin` (an old host sends none), as Reload, Reveal and Unlink already did; an empty library group is not added.
   - Test: "on a host from before the theme library, Import theme still brings a theme in, and the menu offers none of the library's actions" (`tests/themes_in_place.test.luau`; `themes_fixture.luau` gains `old_host`, which puts the real `ui.call` wrappers back). Red: `runtime error: no host action named themes.analyze`. Green. Falsified: the `origin` guard made `if true` fails it at the "Review mapping" check.
4. **Fixed (medium, the palette drag test that could not fail).**
   - zgx's test `app:drag` sends press, moves and release in one call with no frame between, so a real frame mid-drag cannot be given. A probe that closed the palette inside `on_drag` itself killed the drag (zgx asks `on_drag` for the payload before the drag exists, so the row went with no end), which confirms the `ui.after(0)` design and rules that out as a test.
   - `ds/command_palette.luau` gains two seams in `hooks` (returned with the module): `after_lift` (the next-frame close, `ui.after(0)` by default) and `on_land` (runs the end at once by default). `shell_fixture.luau`'s `fixture.hold_lift` holds both back, `fixture.lift_frame` runs the close, `fixture.lift_land` runs the end, as zgx delivers it to the orphaned row.
   - Test: "a lifted row closes the palette under the drag, and let go where nothing takes it reopens it as it was" (`tests/palette_habits.test.luau`): after the frame the palette is closed and hidden and `split.dragging` is true. After the end it is open again with "tidy", the field focused, the row first, and `split.dragging` false. Falsified twice: the reopen branch made `elseif false` fails it (`expected false to be true`, the palette stays closed), and dropping the `ended` call fails it (`split.dragging` stuck true). The old test is kept for the still-open path.
   - The further risk, read in zgx at the pinned rev: `input.rs` keeps a removed source's listeners as `drag_orphans` once the drag holds it, and `input_drag.rs` `to_source` sends them `End`; `route_pointer` delivers `End` and `Leave` even to a disabled node; `validate_drag` keeps the drag of a source hidden or removed. So the end reaches the row whose palette went. U27-M16 stays for the real pointer.
5. **Fixed (low, deep link to a side chat).** `screens/shell/route.luau`'s hold also looks in `now.children`. A side chat opens through `lanes.open_thread`, loaded with `boundary.load` from a `ui.after(0)`, never inside the effect's own run. That run lets the link go only from the timer: a write from the effect would rerun it and take the timer with it, which a first try did. A missing lanes falls back to the parent. Test: "a side chat's link opens it in its parent, as gpui finds it among every chat" (`tests/shell_relaunch.test.luau`). Red: route `/` and not found. Green: `/session/a1`, no toast.
6. **Fixed (low, Settings search tie order).** `screens/settings/search.luau` walks the indexed pages in the Settings list's order (`shell/settings`'s `pages`, required lazily as the module already does elsewhere; a top-level require loaded it ahead of fixtures' stand-ins and broke four suites), pages the list lacks after it in load order. This applies to both `find` and `rows` (⌘K). Test: "the search's ties keep the list's order, whichever page was opened first" (`tests/settings_in_place.test.luau`), red with the review's exact two orders, green.
7. **Fixed (low, update prompt loading in a build).**
   - `screens/engine/update.luau` resets `prompt_loaded` to false as the module loads, so the flag starts over with the script, as the module it says is loaded does.
   - `show_prompt(prompt)` (called by Check for Updates…'s timer in `screens/settings/init.luau`) keeps the loaded module, sets the flag, and bumps a per-load counter (`update_prompt_here`, also reset at load). Watch's presence keys on that counter and the kept module, builds only from that module, and never calls `boundary.load`. The now unused `boundary` require is gone.
   - Test: "a loaded flag left by a script reload builds nothing: …" (`tests/update_prompt.test.luau`) sets the flag as a reload leaves it. About's module must stay unloaded (`about_beta` not made) until the command runs, then the prompt must show "Checking for updates…".
   - Red on cf50b1a's code: line 88, the build had loaded About. Red on a first fix that keyed the presence on the flag alone: line 93, the prompt never showed after a reload, since the flag was already true. That is why the counter is there. Green now.
8. **Fixed (low, zh-Hans Settings names).** `TITLE_KEYS` gains `computer`, `usage`, `compaction`, `code_review` (their pages' own title keys: 电脑操控, 用量, 压缩, 代码审查). The test "choosing 简体中文 …" (`tests/language.test.luau`) now checks that the list has no English tab for those four, General or Routing, and has the four Chinese names. Red (`Usage` still a tab), green.
9. **Fixed, no new test (low, GitHub focus).**
   - `plugins-builtin/github/board.luau`: Refresh is one `IconButton` throughout. Its glyph is a presence of the ring or the refresh icon inside the button. Its name is "Loading pull requests" while it loads. Its tooltip is a `ds/tooltip` node whose words follow `fresh_tick` and the load, so a hover no longer rebuilds the button. A press while loading does nothing.
   - `viewer.luau`: Copy link is one `IconButton` whose icon, name and tooltip are functions of `link_copied`.
   - Proven by the plugin's existing Rust tests, run from the existing binary against this tree: `github_s_` 19/19, including the "Loaded just now · Refresh pull requests" tooltip and `role:button "Link copied"`. Checked that the binary reads this tree: a broken "loaded_now" made `github_s_board_lists…` fail, then the file was restored.
   - No focus-keeping test: the plugin's tests are Rust (`src/plugins/examples_tests.rs`), and a new one needs a host rebuild, about 600 MB of the 1.2 GB left. Keyboard focus across a press goes on the Mac list (U27-M40).
10. **Fixed (low, same-named skills' ids).** `screens/skills/init.luau`'s grid numbers same-named cards by their place in the whole list (`skills-card-pdf`, then `skills-card-pdf-2`), so a filter does not change an id and existing ids hold. `skills_fixture.luau` gains `skills.twin_pdf`. Test: "Skills: two skills of one name are two cards, each reached by its own id". Red: `expected 2 to be 1` (two `#skills-card-pdf`). Green.

Files: `ui/settings_stub.luau`, `ui/screens/settings/routing.luau`, `ui/screens/chat/{composer,store}.luau`, `ui/templates/zeron-v2/screens/chat/composer.luau`, `ui/screens/skills/init.luau`, `ui/screens/tasks/card.luau`, `ui/screens/themes/{state,page}.luau`, `ui/themes_fixture.luau`, `ui/ds/command_palette.luau`, `ui/shell_fixture.luau`, `ui/screens/shell/{route,settings}.luau`, `ui/screens/settings/{search,init}.luau`, `ui/screens/engine/update.luau`, `ui/skills_fixture.luau`, `plugins-builtin/github/{board,viewer}.luau`, `ui/locales/{en,zh-Hans}.json` (one key, `spend` reformat undone), and tests `settings_routing`, `skills_page`, `tasks_page`, `themes_in_place`, `palette_habits`, `shell_relaunch`, `settings_in_place`, `update_prompt`, `language`. No `src/`, no `crates/`.

v2: `ui/templates/zeron-v2/screens/chat/composer.luau` changed (one line, `store.new_defaults = defaults`): Lead blesses.

Suites (Linux): UI `/tmp/cloud/u27h-ui.log` 1379 passed, 21 failed, no new red (`/tmp/cloud/u27h-compare.txt`). The 10 time-budget reds each passed alone; the one non-budget red was the update-prompt test above, since fixed and green alone. The other 10 are baseline. Six baseline reds passed this run (five `appearance_frame`, "a model's name rolls"). Host bin tests, from the existing binary with no rebuild (`/tmp/cloud/u27h-hostbin.log`): 599 passed, 7 failed, the same 7 as `u27g-hostbin.log`, `zeron_v2_is_in_step_with_the_default` among them (the v2 bless). Integration tests in `apps/zgx/tests/` were not run (Lead's).

Lint: `zgx lint` on every changed module shows no new finding (only the `$zeron.*` token warnings and routing's pre-existing `untracked-get` at its old place). `tools/i18n.py check`: no new problem (its 33 are `demos/files_snapshot.luau`'s). `zgx check` was not run: luau-lsp is not on this machine (U27-M38 covers it).

### Mac proof list (added)

- **U27-M40: GitHub buttons keep the keys.** Dev 60 with the GitHub plugin on, a project with pull requests (mock `gh`). Board: Tab to Refresh, press Space. The ring shows inside the same button, and once it loads the focus ring is still on Refresh (`zeron app` tree: the button `focused` before and after). Rest the pointer on Refresh for over a minute: the tooltip changes "Loaded just now" to "Loaded 1 min ago" without flicker or missing a hover. Viewer: Tab to Copy link, press Space. It reads "Link copied" with a check, then "Copy link" again after 1.5 s, focused throughout. Shot the ring inside the button against the old 32-point ring, both themes.
- **U27-M41: Themes on an old host.** Hot-load this tree's `ui/` onto a host built before part 1b (Dev 60 or 61 as NOTES has them). Settings > Themes > Import theme > Browse… a VS Code theme `.json`: it comes in as a copy and the dialog closes. Its menu has Rename and Remove, and no Review mapping, Duplicate, Reload, Reveal or Unlink. No runtime error in the Dev's log.
- **U27-M42: a side chat's `zeron://` link.** Dev 60 with a mock chat that has a side chat: copy the side chat's link (its menu's Copy link), open it from another app. The parent opens with the side chat in its panel, and no "not found" toast. Compare gpui Dev 72.
