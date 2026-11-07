## Model picker and agent profiles

### Trigger chip in the composer

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Chip: provider icon | crates/ui/src/pickers.rs:5760, 10276 | HAVE | apps/zgx/ui/ds/model_picker.luau:507 `mark = true`, drawn at apps/zgx/ui/ds/dropdown.luau:633 from the chosen item's mark or SVG; confirmed wired through ds/composer.luau:1232 | - | A |
| Chip: model name, rolling as it changes | crates/ui/src/pickers.rs:5770 | HAVE | apps/zgx/ui/ds/dropdown.luau:733 `RollText { chosen, ref = text`; fades past its width instead of an ellipsis | - | A |
| Chip: effort as a muted second tone | crates/ui/src/pickers.rs:10327, 5783 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:508 `detail = function()` shows the level; gpui says "X-High" (crates/proto/src/agent.rs:552), zgx "Extra high" (apps/zgx/src/chat.rs:980); an effort shaped as an option (Cursor) reads nothing | core? | A |
| Chip: Fast bolt with its 700 ms sheen (`FAST_TIER_BOLD`, accent) | crates/ui/src/pickers.rs:10365; crates/ui/src/motion.rs:2236 | MISSING | Searched `fast` and `bolt` in apps/zgx/ui/ds/composer.luau: only the state passed on (lines 120, 1235); Dropdown's trigger has no slot for it | template? | A |
| Chip: width glides when the label changes (RESIZE) | crates/ui/src/pickers.rs:5640 | UNSURE | apps/zgx/ui/ds/dropdown.luau:800 trigger has no width tween; RollText may ease its own width. A run changing the model settles it | template? | A |
| Chip: suffix gives way first under row pressure (`flex_shrink(1000.0)`) | crates/ui/src/pickers.rs:5789 | PARTIAL | Name held to `CHIP_LABEL` and fading (dropdown.luau:727); ModelPicker passes no `fold`, so the effort does not yield first | template? | A |
| Chip: hover and open wash | crates/ui/src/pickers.rs:5813 | HAVE | apps/zgx/ui/ds/dropdown.luau:630 `if open:get() then TRIGGER[tone].hover.bg`; zgx chip is 24 tall, gpui 32 | - | A |
| Chip: loading states, pixel-glyph spinner for the icon, ghost bar for the name | crates/ui/src/pickers.rs:5746, 5765 | MISSING | Searched `skeleton`, `looking`, `Loading models` in ds/model_picker.luau, ds/dropdown.luau, screens/chat/composer.luau: none; the icon falls back to `chosen_mark() or "claude"` (dropdown.luau:641) | template? | A |
| Chip: "No agents available" with the terminal icon | crates/ui/src/pickers.rs:10251, 10281 | MISSING | Searched `No agents` in apps/zgx/ui/ds and screens/chat: none | template? | A |
| Chip: instance name, "{instance} · {label}" | crates/ui/src/pickers.rs:10248 | MISSING | Searched `instance` in apps/zgx/ui/ds, screens/chat: none; apps/zgx/src/chat.rs:1919 only strips `instanceId` | core? | O |
| Chip placed at the trailing edge, panel aligned to it, above or below | crates/ui/src/pickers.rs:10104, 10381 | HAVE | apps/zgx/ui/ds/composer.luau:1239 `placement = { side = at, align = "end", offset = 6 }`, side from `menus_below` (line 1227) | - | A |

### Profile half of the split chip, active profile indicator

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Split chip: profile half with brand icon and bold name (held to `PROFILE_NAME_MAX`) | crates/ui/src/pickers.rs:5886 | MISSING | Searched `agent.?profile` and `profileId` across apps/zgx: only apps/zgx/src/chat.rs:1920, 4205 (strips `profileId` on an agent change) and plugins' account `profile_id`; `ListAgentProfiles` (crates/rpc/src/lib.rs:390) is never called | core? | A |
| Split chip: 1x12 hairline between the halves | crates/ui/src/pickers.rs:5917 | MISSING | Same search; no split in Dropdown's trigger (dropdown.luau:800) | core? | A |
| Active profile indicator: drift dot, 6 pt in `theme.warning` beside the name | crates/ui/src/pickers.rs:5903 | MISSING | Same search; no drift computed, no `ProfileDrift` equivalent | core? | A |
| Per-half hover: each half washes alone and is its own click target | crates/ui/src/pickers.rs:5871 | MISSING | Same search | core? | A |
| Profile half click opens the profiles-only card, tabs hidden, search "Search profiles…" | crates/ui/src/pickers.rs:2903, 2916, 7626 | MISSING | Same search; `Search profiles` appears nowhere in apps/zgx/ui | core? | A |
| Chip cap grows with a profile (248 to 320) | crates/ui/src/pickers.rs:9598 | MISSING | Follows the split chip | core? | A |
| Screen-reader name "{name} · Change profile" | crates/ui/src/pickers.rs:5890 | MISSING | Follows the split chip | core? | A |

### Opening, closing, motion

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Opening shortcut Cmd+/ ("Open model picker", default `mod-/`, rebindable) | crates/ui/src/settings.rs:2290; crates/ui/src/shell.rs:20447 | HAVE | apps/zgx/ui/screens/shell/keys.luau:37 `key = "cmd+/"`, runs shared.open_model_picker (screens/shell/init.luau:231) | - | A |
| `/model` slash command opens it | crates/ui/src/shell.rs:19968; crates/ui/src/shell/task_actions.rs:1187 | HAVE | apps/zgx/ui/screens/chat/zeron_commands.luau:76 `if name == "model"`, then open_model_picker | - | A |
| Click on the chip toggles; a press that found it open closes it | crates/ui/src/pickers.rs:2753 | HAVE | apps/zgx/ui/ds/dropdown.luau:792 `local function toggle()`, used at line 816 | - | A |
| Click outside dismisses, except with the switch dialog up or inside a nested list | crates/ui/src/pickers.rs:6624 | PARTIAL | apps/zgx/ui/ds/composer.luau:429 "zgx closes any popover on a press outside it"; no switch dialog to guard | - | A |
| Focus returns to the composer on close (`ReturnComposerFocus`) | crates/ui/src/pickers.rs:2673 | UNSURE | apps/zgx/ui/ds/dropdown.luau:868 Tab focuses the trigger; Escape and a click depend on `ui.popover`. A run settles it | template? | A |
| Open and close animation: 140 ms in, 100 ms out, 4 pt travel, frosted | crates/ui/src/motion.rs:572, 577; crates/ui/src/popover.rs:507 | UNSURE | Searched `anim`, `fade`, `duration`, `enter` on `popover` lines in apps/zgx/src: none; Menu.panel (ds/menu.luau:324) sets glass only. `ui.popover` lives in the zgx runtime; a run or its motion code settles it | template? | A |
| Page swap: card height resizes on RESIZE (200 ms) while the new page fades in | crates/ui/src/pickers/compact.rs:841, 873 | PARTIAL | Fold and open-out resize the list view (apps/zgx/ui/ds/dropdown.luau:526, `view_h`) but "at once" (line 114, 1093 `opacity` flips); no crossfade | template? | A |
| Picks do not close it: the panel stays open and returns to the options | crates/ui/src/pickers.rs:3678; crates/ui/src/pickers.rs:4562 | HAVE | apps/zgx/ui/ds/model_picker.luau:563 `keep_open = true`, line 564 folds on pick | - | A |

### Keyboard navigation

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Up and Down walk the model rows | crates/ui/src/pickers.rs:5506 | HAVE | apps/zgx/ui/ds/dropdown.luau:854 `if e.key == "ArrowDown"` | - | A |
| Enter picks the highlighted row | crates/ui/src/pickers.rs:5542 | HAVE | apps/zgx/ui/ds/dropdown.luau:860 `elseif e.key == "Enter"` | - | A |
| One moving highlight: hover moves the keyboard cursor | crates/ui/src/pickers.rs:7705 | HAVE | apps/zgx/ui/ds/dropdown.luau:382 "the highlight follows the keys too"; line 1010 `if hi:get() == item.value` | - | A |
| Panel: Up or Down opens the list on the model beside the selected one | crates/ui/src/pickers/compact.rs:894 | PARTIAL | apps/zgx/ui/ds/dropdown.luau:844 opens out, the highlight stays on the chosen row, one step short of gpui | template? | A |
| Panel: Enter or Space opens the list | crates/ui/src/pickers/compact.rs:905 | PARTIAL | apps/zgx/ui/ds/dropdown.luau:860 Enter runs `choose`; Space is not handled in `keys` (line 842) | template? | A |
| Panel: Tab and Shift+Tab cycle providers at their last-used model | crates/ui/src/pickers/compact.rs:906, 934 | MISSING | apps/zgx/ui/ds/dropdown.luau:868 Tab closes the panel instead | template? | A |
| Panel: F toggles Fast | crates/ui/src/pickers/compact.rs:888 | MISSING | `keys` (dropdown.luau:842) handles arrows, Enter, Escape, Tab only | template? | A |
| Panel: Left, Right, Home, End set the effort without focusing the slider | crates/ui/src/pickers/compact.rs:914 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:389 `on_key` works only once the groove has focus | template? | A |
| Escape steps back: list to panel, panel closes | crates/ui/src/pickers.rs:5441; crates/ui/src/pickers/compact.rs:887 | HAVE | apps/zgx/ui/ds/model_picker.luau:568 `on_escape` folds when opened out, else lets it close | - | A |
| Full picker: Up and Down continue past the rows into the tray's settings | crates/ui/src/pickers.rs:5512 | MISSING | apps/zgx/ui/ds/dropdown.luau:419 the keys stop at items and actions; foot rows are not in that list | template? | A |
| Full picker: Left and Right step effort or context in place, Right opens a row's choices | crates/ui/src/pickers.rs:5447 | MISSING | Same `keys`; no left or right handling | template? | A |
| Nested choices: Up, Down, Enter, Escape or Left closes | crates/ui/src/pickers.rs:5408 | PARTIAL | Each option row is a Dropdown with its own keys (model_picker.luau:374); Left does not close it | template? | A |
| Cmd+1..9 pick the Nth row, forwarded past the shell's session jumps | crates/ui/src/pickers.rs:5481, 2714; crates/ui/src/shell.rs:20433 | MISSING | Searched `cmd`, digits in dropdown.luau `keys` and model_picker.luau: none | template? | A |
| Cmd+Shift+F stars the highlighted model (compact list) | crates/ui/src/pickers.rs:5394 | MISSING | Same search; no such key | template? | A |
| Haptic tick at each effort stop | crates/ui/src/pickers/compact.rs:815 | HAVE | apps/zgx/ui/ds/effort_slider.luau:194 `pcall(ui.invoke, "haptic.step")` | - | A |

### Tabs, search, model rows

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Provider tab strip across the top, 32 pt brand tabs, 2 pt accent bar on the viewed one (full picker) | crates/ui/src/pickers.rs:7241, 7352, 9602 | HAVE | apps/zgx/ui/ds/model_picker.luau:231 `tab_of`, bar at line 256, agents at line 284 | - | A |
| Tab tooltip naming the provider | crates/ui/src/pickers.rs:7381 | MISSING | apps/zgx/ui/ds/model_picker.luau:235 `ui.button` with `label` only, no tooltip | template? | A |
| Strip scrolls, edges fade, viewed tab revealed on open | crates/ui/src/pickers.rs:7424 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:586 `ui.scroll_x` with `fade_x`; no scroll to the viewed tab | template? | A |
| Tab click on a new chat switches the draft's agent; on a chat only browses | crates/ui/src/pickers.rs:3570 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:252 `tab:set(id)` browses in both cases; a new chat changes only on a model pick | template? | O |
| Favorites tab "Starred", across providers | crates/ui/src/pickers.rs:7255, 9685 | HAVE | apps/zgx/ui/ds/model_picker.luau:273 `starred_tab`, filter at line 527; stars are `ui.persist("model_favorites")` (line 100), a separate store from gpui's defaults, so stars do not carry over | - | A |
| Opens on Starred on a new chat when stars exist (full picker) | crates/ui/src/pickers.rs:2924 | MISSING | apps/zgx/ui/ds/model_picker.luau:176 `viewed` starts on the chosen model's agent | template? | A |
| Empty Starred: "No starred models yet" plus a hint to hit a row's star | crates/ui/src/pickers.rs:7520 | HAVE | apps/zgx/ui/ds/model_picker.luau:540 title and hint; en.json "No starred models", "Star a model to keep it here" | - | A |
| Starred rows keep a provider subline with mark and name (Favorites, full picker) | crates/ui/src/pickers.rs:7771 | PARTIAL | Each row wears its agent's mark (dropdown.luau:213); no name line | template? | A |
| Profile tab in the strip (`LUCIDE_USER_ROUND`) | crates/ui/src/pickers.rs:7298 | MISSING | Same `agent.?profile` search; apps/zgx/ui/ds/model_picker.luau:601 strip holds `starred_tab`, `agent_tabs` only | core? | A |
| Profile tab's applied dot: 5 pt accent, warning when drifted | crates/ui/src/pickers.rs:7300, 7337 | MISSING | Same search | core? | A |
| Provider instance tabs: mark, expands to its label when viewed, accent dot | crates/ui/src/pickers.rs:1960, 7400, 7412 | MISSING | Searched `ListProviderInstances`, `instance` across apps/zgx/ui and apps/zgx/src: only `instanceId` stripped at chat.rs:1919. RPC exists, crates/rpc/src/lib.rs:394 | core? | O |
| Compact list header: back button, tooltip "Back · Esc" | crates/ui/src/pickers/compact.rs:628 | MISSING | zgx folds back through Escape or a pick; searched `Back` in model_picker.luau: none | template? | A |
| Compact provider strip: icons that jump the one list to a group, tooltip name, "Jump to {name}", lit by scroll position | crates/ui/src/pickers/compact.rs:493, 522, 583 | PARTIAL | zgx tabs filter instead of jumping (model_picker.luau:526 `filter`) | template? | A |
| Compact strip: viewed tab scrolled into sight as the list scrolls; instance accent dot | crates/ui/src/pickers/compact.rs:516, 595 | MISSING | No list-driven tab state in model_picker.luau | template? | A |
| One list of every provider, starred first (`ModelRail::All`) | crates/ui/src/pickers.rs:9685; crates/ui/src/pickers/compact.rs:392 | MISSING | apps/zgx/ui/ds/model_picker.luau:530 `m.harness == viewed()`; the list is always one tab | template? | A |
| Search field with icon, autofocused, scoped placeholder "Search models…" | crates/ui/src/pickers.rs:7458, 2866 | HAVE | apps/zgx/ui/ds/model_picker.luau:519 `search = function()`, "Search {agent} models…", "Search starred models…" | - | A |
| Search ranks label prefix, then substring, then description; stars break ties | crates/ui/src/pickers.rs:9657, 9674 | PARTIAL | apps/zgx/ui/ds/dropdown.luau:370 plain `string.find` on the label, catalog order | core? | A |
| Search empty: "No models found" | crates/ui/src/pickers.rs:7518 | HAVE | apps/zgx/ui/ds/model_picker.luau:551 `not_found` with "Nothing in {where} matches" | - | A |
| Model row: icon and name | crates/ui/src/pickers/compact.rs:240, 249 | HAVE | apps/zgx/ui/ds/model_picker.luau:216 items with `mark`, `svg`, `label`; drawn by dropdown.luau:213 | - | A |
| Row blurb: tooltip "{label} · {harness}" plus description, 500 ms delay (compact); gpui rows show no inline blurb otherwise | crates/ui/src/pickers/compact.rs:184, 211 | MISSING | apps/zgx/src/chat.rs:911 `model_value` drops `description`; the Item has no field for it | core? | A |
| Row attribution: description inline only when names collide or the row failed | crates/ui/src/pickers/compact.rs:176; crates/ui/src/pickers.rs:7671, 965 | MISSING | Same drop at chat.rs:911; searched `ambiguous` in zgx: none | core? | A |
| Shortcut hints on rows: `⌘{key}` chip, first nine rows, full picker only (owner's 1..6 is a six-row list; code is `if ix < 9`) | crates/ui/src/pickers.rs:7812 | MISSING | Searched `kbd`, `⌘` in dropdown.luau row build: none; Item `tag` unused for it | template? | A |
| Star toggle on a row: quiet until hover, fills when starred | crates/ui/src/pickers/compact.rs:268, 286; crates/ui/src/pickers.rs:7901 | HAVE | apps/zgx/ui/ds/model_picker.luau:294 `star`, `lit() or starred(item.value)` at line 317 | - | A |
| Star tooltip: "Add {label} to favorites", "Remove {label} from favorites", plus "⌘⇧F on the highlighted model" | crates/ui/src/pickers/compact.rs:193, 204 | MISSING | apps/zgx/ui/ds/model_picker.luau:301 `tooltip = false`; label only "Star" or "Unstar" | template? | A |
| Star tint: accent (compact), warning (full) | crates/ui/src/pickers/compact.rs:302; crates/ui/src/pickers.rs:7935 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:307 starred ink is `$text.primary` | template? | A |
| Starred rows float to the top of a provider's list | crates/ui/src/pickers.rs:9711 | MISSING | apps/zgx/ui/ds/model_picker.luau:214 catalog order; `filter` only hides | template? | A |
| Selected row: selected wash and ring | crates/ui/src/pickers.rs:7698 | HAVE | apps/zgx/ui/ds/dropdown.luau:1008 `$zeron.menu.selected` | - | A |
| Group or disabled rows: gpui has no header rows; groups are the compact strip's runs (`compact_groups`), and the non-pickable kinds are the next two rows | crates/ui/src/pickers/compact.rs:472 | PARTIAL | Tabs stand in for groups; Dropdown can dim an item (dropdown.luau:51) but ModelPicker sets none | template? | A |
| Selected-only row, description "Selected in this chat; absent from the current model list", does nothing on click | crates/ui/src/pickers.rs:4443, 4466, 4543 | MISSING | apps/zgx/ui/ds/model_picker.luau:132 `current()` is nil for a model off the catalog; no row is added | template? | A |
| Failed instance row: instance name with the error, a click retries | crates/ui/src/pickers.rs:4360, 4546 | MISSING | No instances in zgx | core? | O |
| "NEW" badge on a newly listed model (full picker) | crates/ui/src/pickers.rs:43, 7735 | MISSING | apps/zgx/src/chat.rs:815 `listed_models` takes `models`, ignores `newIds` | core? | A |
| Notice "New model available", "New models available" | crates/ui/src/pickers.rs:3032, 3054 | MISSING | apps/zgx/src/chat.rs:624 calls `ListModels` with `"announce": false` | core? | A |
| Loading skeleton rows, catalog and per tab | crates/ui/src/pickers.rs:7163, 7536 | MISSING | Searched `skeleton` in ds/dropdown.luau, ds/model_picker.luau: none; zgx omits an agent with no models yet (chat.rs:826) and shows `no_models` | template? | A |
| Retry row on a catalog or refresh error, "Retry" | crates/ui/src/pickers.rs:6655, 7172, 7528, 7546 | MISSING | apps/zgx/src/chat.rs:632 logs `didn't list` to stderr; searched `Retry` in ds/model_picker.luau: none | core? | A |
| No-agents state: "No agents available", "Enable an installed agent in Settings → Providers, or install an agent CLI." | crates/ui/src/pickers.rs:7204 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:543 "No models", no guidance | template? | A |
| Virtualized rows for very long catalogs (opencode) | crates/ui/src/pickers.rs:7492 | UNSURE | apps/zgx/ui/ds/dropdown.luau:990 `ui.each(shown` inside `ui.scroll` (line 1183); a thousand-model catalog in a run settles whether it lags | core? | A |
| Hover config card for a model with a `lead` option (Devin Fusion): title, setting rows, switches, 252 wide | crates/ui/src/pickers.rs:1052, 7816, 7982 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:9 "no card beside its row": same rows in the foot, only once chosen | template? | C |
| Card relabels Reasoning as "Effort", a two-choice option as a switch | crates/ui/src/pickers.rs:1068, 1078, 7988 | MISSING | Searched `Effort`, two-choice handling in model_picker.luau: `option_row` always a choice list | template? | C |

### Compact versus full, panel header, Fast

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Compact and full toggle: "Switch to full picker", "Switch to compact picker", kept as a setting (default compact) | crates/ui/src/pickers/compact.rs:319, 351; crates/ui/src/settings.rs:2086 | MISSING | Searched `compact_model_picker`, `full picker` in apps/zgx: none; zgx has one form | template? | A |
| Full picker as a layout: 304 wide, tabs, search, list, pinned tray | crates/ui/src/pickers.rs:7623, 10309 | PARTIAL | Opened out, apps/zgx/ui/ds/model_picker.luau:580 `width = 300` matches its tabs, search, list and foot; it is a state, not a choice | template? | A |
| Compact panel: 256 wide, opens on the chosen model and its settings, list on demand | crates/ui/src/pickers/compact.rs:4, 1103 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:172 `expanded` opens folded the same way; 300 wide, one row of the list rather than a title | template? | A |
| Panel title: effort level, 14 pt bold and rolling, over the model name with a chevron leaning 3 pt on hover | crates/ui/src/pickers/compact.rs:1138, 1161, 1196 | PARTIAL | Folded row shows name and a chevron (apps/zgx/ui/ds/dropdown.luau:1070); level sits in the slider's header instead; no lean | template? | A |
| Panel title without a ladder: the name alone, 36 tall | crates/ui/src/pickers/compact.rs:35, 1182 | HAVE | apps/zgx/ui/ds/model_picker.luau:474 slider hidden with no levels, row remains | - | A |
| Panel title states: "Loading models…", "No agents available", "Select model" | crates/ui/src/pickers/compact.rs:685 | MISSING | Searched those strings in apps/zgx/ui: none | template? | A |
| Speed or Fast control beside the title, bare bolt, fills on | crates/ui/src/pickers/compact.rs:1222, 1262 | HAVE | apps/zgx/ui/ds/model_picker.luau:325 `bolt`, crossfade at line 350 `opacity = ui.tween(on` | - | A |
| Fast tooltip: "Fast mode on · Turn off", "Fast mode off · Turn on" | crates/ui/src/pickers/compact.rs:1236 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:333 `tooltip` "Fast mode" only | template? | A |
| Fast on a model without a ladder | crates/ui/src/pickers/compact.rs:1210; crates/ui/src/pickers.rs:8065 | HAVE | apps/zgx/ui/ds/model_picker.luau:416 `fast_row`, a switch row | - | A |
| Fast alive on the fill: sheen, streaks, breathing glow, halo under the thumb | crates/ui/src/pickers/compact.rs:961, 1397, 1495 | MISSING | apps/zgx/ui/ds/effort_slider.luau takes no fast prop (searched `fast`, `shimmer`: only the field's speed comments) | template? | A |
| Full picker's effort card: bolt, level name centred in accent, reset | crates/ui/src/pickers.rs:8680, 8746 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:545 title and level at the left, accessory at the right | template? | A |
| Reset effort and speed to defaults, dimmed at default | crates/ui/src/pickers.rs:8731, 4036 | MISSING | Searched `reset`, `RESTART` in ds/effort_slider.luau, ds/model_picker.luau: none | template? | A |
| Glass or stepped look: "Effort slider", "Slider style in the model picker.", Glass and Stepped | crates/ui/src/settings/shortcuts.rs:1311; crates/ui/src/pickers.rs:8764, 9403 | MISSING | Searched `Stepped`, `Glass`, `effort_slider` in zgx settings: one look, the ASCII field. Rail 28 pt with 44x32 pill (compact.rs:22) against a 24 pt groove (effort_slider.luau:45) | template? | A |
| Tray or panel options scroll past six rows, scrollbar | crates/ui/src/pickers/compact.rs:61, 1346 | MISSING | apps/zgx/ui/ds/model_picker.luau:606 foot is a plain column | template? | A |

### Reasoning slider

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Effort slider with a stop per level | crates/ui/src/pickers/compact.rs:944, 1025 | HAVE | apps/zgx/ui/ds/model_picker.luau:483 `EffortSlider {`, levels from the catalog (apps/zgx/src/chat.rs:863); drawn as an ASCII field, gpui as accent glass | - | A |
| Slider dots: 4 pt dot at every stop including the ends, filled follow the front | crates/ui/src/pickers/compact.rs:1566 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:329 `A notch at each level between the ends`, 2x6, none at the ends | template? | A |
| Effort label, rolling | crates/ui/src/pickers/compact.rs:1167 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:563 `RollText` under a mono "REASONING" title gpui does not have; labels differ ("X-High" against "Extra high") | core? | A |
| Continuous drag, thumb under the pointer, retitles live | crates/ui/src/pickers/compact.rs:760, 998 | HAVE | apps/zgx/ui/ds/effort_slider.luau:258 `follow`; zgx commits on release (line 268), gpui at each stop | - | A |
| Thumb glide after a key or a model change | crates/ui/src/pickers/compact.rs:996; crates/ui/src/motion.rs:603 | HAVE | apps/zgx/ui/ds/effort_slider.luau:236 `anime.animate(pos, { value = x, duration = 140` | - | A |
| Press feedback: thumb lifts on a softer shadow, stepped disc swells | crates/ui/src/pickers/compact.rs:1420; crates/ui/src/pickers.rs:9452 | PARTIAL | apps/zgx/ui/ds/effort_slider.luau:213 `grow` sizes the thumb on hover and press; no lift | template? | A |
| Effort option shaped as a slider (Cursor's `effort`, `reasoning`) | crates/ui/src/pickers/compact.rs:70, 697 | PARTIAL | Such an option reaches zgx as a plain `option_row` (apps/zgx/src/chat.rs:872) | core? | A |
| Default level: High, else Medium, else first | crates/ui/src/pickers.rs:358 | HAVE | apps/zgx/src/chat.rs:867 `["high", "medium"]`; falls to the last level, gpui to the first | - | A |
| Effort follows the model: clamp, remembered per model | crates/ui/src/pickers.rs:387, 3718 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:195 keeps it or takes the model's start; no per-model memory in the picker | core? | A |

### Context row

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| A model's options as rows: name, value, chevron, nested list with "Default" and a check | crates/ui/src/pickers.rs:8361, 8585; crates/proto/src/model_catalog.rs:48, 69 | HAVE | apps/zgx/ui/ds/model_picker.luau:362 `option_row`, tag at line 372. On a Claude model these are the only context controls: "Context Window 1M" and "Auto-compact Auto" as two lists | - | A |
| Option row opens on hover with intent and a safe path to the list | crates/ui/src/pickers.rs:8218, 8622 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:395 `on_click = menu.toggle`, click only | template? | A |
| Context card: the two options merged, heading "Context" | crates/ui/src/pickers.rs:8780, 8902 | MISSING | Searched `contextWindow`, `autoCompact`, `Long context`, `compacts at` in apps/zgx/ui and apps/zgx/src: nothing but the generic rows above | template? | A |
| "Long context" toggle: pill switch, accent when on, flips between 200K and 1M | crates/ui/src/pickers.rs:8827, 4156 | MISSING | Same search | template? | A |
| Context row's 200K chip: zone button left of the track, warning fill when chosen | crates/ui/src/pickers.rs:8931, 9337 | MISSING | Same search | template? | A |
| Slider 300K to 1M: track with stops 300K, 400K, 600K, 800K, then Auto labelled 1M | crates/ui/src/pickers.rs:8949, 1193; crates/proto/src/model_catalog.rs:84; crates/proto/src/model_options.rs:94 | MISSING | Same search; Auto-compact is a list, with "Auto" first | template? | A |
| Stop labels under the track, current bold, each clickable | crates/ui/src/pickers.rs:9026 | MISSING | Same search | template? | A |
| Track dimmed to 50% on 200K | crates/ui/src/pickers.rs:8960, 9062 | MISSING | Same search | template? | A |
| Thumb glide between stops | crates/ui/src/pickers.rs:4110, 4150 | MISSING | Same search | template? | A |
| Readout "1M window · compacts at ~567K" (owner's comma is a middle dot; 600K less 33K headroom) | crates/ui/src/pickers.rs:9066, 9079; crates/proto/src/model_options.rs:7, 28 | MISSING | Same search; threshold maths lives in crates/proto, which zgx does not link (apps/zgx/src/chat.rs:2590) | core? | A |
| Readout's window name in warning tint on 200K | crates/ui/src/pickers.rs:9078 | MISSING | Same search | template? | A |
| Yellow warning "Switching to 200K compacts this chat (~202K in use)" | crates/ui/src/pickers.rs:9089; crates/proto/src/model_options.rs:86 | MISSING | Same search; tokens exist as `context_tokens` (apps/zgx/src/chat.rs:3472) but the picker gets none | core? | A |
| Warning, selected form "~{in_use} in use; the next message compacts it" | crates/proto/src/model_options.rs:83 | MISSING | Same search | core? | A |
| Warning line under a choice in the nested list | crates/ui/src/pickers.rs:8576 | MISSING | apps/zgx/src/chat.rs:889 a choice carries `id` and `label` only | core? | A |
| Card keys: Left and Right walk the stops, Enter flips long context | crates/ui/src/pickers.rs:5461, 4168, 4521 | MISSING | Same search | template? | A |
| Picks stay coherent: 200K clears the compact stop's effect, one write for both | crates/ui/src/pickers.rs:4121; crates/proto/src/model_options.rs:28 | PARTIAL | apps/zgx/ui/ds/model_picker.luau:152 sets each option alone; Auto-compact stays settable on 200K, where the engine ignores it | template? | A |

### Provider and model switch mid chat

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Dialog "Switch model?", "Your next response will be slower and use more tokens", harness-worded body | crates/ui/src/pickers.rs:3689, 10411; crates/proto/src/model_switch.rs:70 | MISSING | Searched `Switch model`, `model_switch` in apps/zgx: only a comment at ui/ds/command_palette.luau:7. A pick goes out silently with the next send | template? | O |
| Dialog "Switch provider?", "{model} starts from a text copy of this chat", body on what is not carried | crates/ui/src/pickers.rs:3741; crates/proto/src/model_switch.rs:89, 27 | MISSING | Same search | template? | O |
| Dialog answers: "Yes, switch to {to}", "No, go back", "No, keep {model}", numbered, details under each | crates/ui/src/pickers.rs:10457; crates/proto/src/model_switch.rs:73 | MISSING | Same search | template? | O |
| Dialog keys: 1 or Enter, 2 or Escape; hint "1 · 2 choose · ↵ confirm · esc cancel" | crates/ui/src/pickers.rs:5369, 10488 | MISSING | Same search | template? | O |
| Switch lands on confirm; zgx holds the pick until the next message | crates/ui/src/pickers.rs:3796 | PARTIAL | apps/zgx/ui/screens/chat/composer.luau:265 "nothing of the session changes until a message goes with them" | core? | O |
| Other tab only browses on an existing chat | crates/ui/src/pickers.rs:3571 | HAVE | apps/zgx/ui/ds/model_picker.luau:252 `tab:set(id)`, nothing written | - | O |
| Carry-over: new agent gets the chat as a text packet | crates/engine/src/provider_switch.rs:20; crates/engine/src/sessions.rs:4158 | HAVE | apps/zgx/src/chat.rs:1382 sends `setChatConfig` with `note` when the agent changes, so the engine builds the packet | - | O |
| Divider wording "Provider changed from {from} to {to}." with its hover hint | crates/proto/src/model_switch.rs:96, 34 | PARTIAL | apps/zgx/src/chat.rs:1385 `format!("Switched to {}"`, raw harness id, no hint | core? | O |
| Divider "Model changed from {from} to {to}." on a model change | crates/ui/src/pickers.rs:3801; crates/proto/src/model_switch.rs:77 | MISSING | apps/zgx/src/chat.rs:1442 writes `setChatConfig` with no `note` | core? | O |
| Transcript seam drawn "[mark] From → [mark] To" (transcript region) | crates/proto/src/model_switch.rs:34 | HAVE | apps/zgx/src/chat.rs:2558 `"system" =>`, role `switch`, with `from_mark`, `to_mark` | - | O |
| Previous-harness mark: overlapping stack of past agents on a chat | crates/ui/src/pickers.rs:9824, 9868; crates/proto/src/entities.rs:661; crates/ui/src/shell/spaces.rs:7471; crates/ui/src/composer/mentions.rs:178 | MISSING | Searched `previousHarness`, `previous_harness`, `harness_marks` in apps/zgx: none; apps/zgx/src/sessions.rs:434 reads `config.harness` only | core? | O |
| Profile applied across agents goes through the same dialog | crates/ui/src/pickers/profiles.rs:219 | MISSING | No profiles, no dialog | core? | A |
| Add provider entry point: not in the picker; the picker's empty state names Settings → Providers, the button is on that page | crates/ui/src/settings/harnesses.rs:305; crates/ui/src/pickers.rs:7228 | PARTIAL | Settings has apps/zgx/ui/screens/settings/add_agent.luau, an ACP registry flow; no `ProviderInstance` wizard (settings region) | core? | O |

### Every place the picker opens

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Composer, chat and new chat | crates/ui/src/composer.rs:7500 | HAVE | apps/zgx/ui/screens/chat/composer.luau:943 passes `effort`, `fast`, `options`; apps/zgx/ui/ds/composer.luau:1232 is the only `ModelPicker {` caller | - | A |
| Side chat and split pane composer | crates/ui/src/shell/side_chats.rs:917 | PARTIAL | apps/zgx/ui/screens/chat/lane_tab.luau:347 passes `model`, `effort`, no `fast` or `options`, so no bolt and no option rows; side chats behind `chat_lanes_enabled` false (screens/chat/lanes.luau:45), split pane via screens/shell/page.luau:1287 | template? | B |
| Task card's agent chip | crates/ui/src/tasks/card.rs:184, 1412 | MISSING | No task card in zgx: searched `TaskCard`, `Mission` routes in screens/shell/route.luau, init.luau: none | core? | C |
| Supervisor: holds a Pickers but never draws it, only `resolved` for its run config | crates/ui/src/supervisor.rs:1021, 1718 | MISSING | zgx `supervisor` is engine connection code; no such page | core? | C |
| Profile editor: its own choosers, not this picker (settings page and the picker's edit page) | crates/ui/src/pickers/profiles.rs:1141; crates/ui/src/settings/agent_profiles.rs:21 | MISSING | No profile editor in zgx | core? | A |
| Plan card: the code has no picker there; the plan flow sets plan mode through the permission picker | crates/ui/src/pickers.rs:2641 | HAVE | apps/zgx/ui/ds/composer.luau:365 `plan_row`, a switch in the access panel | - | A |
| Task completions: a picker never drawn, feeding the composer's slash list | crates/ui/src/composer/task_completions.rs:209 | MISSING | No Tasks in zgx; same search as the task card | core? | C |
| Title mode: Thread naming | crates/ui/src/pickers.rs:1413, 10228; crates/ui/src/settings/thread_naming.rs:29 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:142 a plain list with "Session agent"; no tabs or stars (settings region) | template? | B |
| Title mode: Predictions, Compaction classifier | crates/ui/src/settings/predictions.rs:31; crates/ui/src/settings/compaction.rs:42 | MISSING | Searched `compaction`, `classifier`, `predictions` in apps/zgx/ui/screens/settings: none (settings region) | core? | B |
| Commit-message mode: Source control, PR Git tab, label "Automatic" | crates/ui/src/pickers.rs:1421, 10228; crates/ui/src/settings/source_control.rs:84; crates/ui/src/pull_requests/git.rs:432 | MISSING | Searched `commit.?message` in apps/zgx/ui/screens/settings: none (settings and pr-git regions) | core? | C |
| Limit notice's button opens the model menu | crates/ui/src/composer/limit_notice.rs:164 | MISSING | Searched `open_model_picker` callers: only screens/shell/init.luau:234 and screens/chat/zeron_commands.luau:77 | template? | B |
| Reused slider: `LevelSlider` for "Thinking" in the Review chip and Code review settings | crates/ui/src/pickers/level_slider.rs:66; crates/ui/src/composer/review_chip.rs:1322; crates/ui/src/settings/code_review.rs:245 | MISSING | apps/zgx/ui/ds/effort_slider.luau has only the one caller (model_picker.luau:483); Review absent from zgx | core? | B |

### Profiles card

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Profiles card (`pickers/profiles.rs`): the list inside the picker, fits its content | crates/ui/src/pickers/profiles.rs:450; crates/ui/src/pickers.rs:6601 | MISSING | Same `agent.?profile` search across apps/zgx | core? | A |
| Search over name and notes, "No profiles found" | crates/ui/src/pickers/profiles.rs:32, 476 | MISSING | Same search | core? | A |
| "Profiles unavailable: {error}" | crates/ui/src/pickers/profiles.rs:473 | MISSING | Same search | core? | A |
| Row "No profile", "Keeps the model, drops instructions", dashed icon, check when none applied | crates/ui/src/pickers/profiles.rs:744; crates/proto/src/picker.rs:6 | MISSING | Same search; apps/zgx/src/chat.rs:1920 only ever drops it | core? | A |
| Profile row: brand badge 24 pt (`brand_badge`), name, summary line "Codex · GPT-5.6 · Supervised · X-High", "N tools off" | crates/ui/src/pickers/profiles.rs:541, 630; crates/ui/src/agent_profiles.rs:11, 28; crates/proto/src/entities.rs:2706 | MISSING | Same search | core? | A |
| Applied row: accent wash, 3 pt left bar, check | crates/ui/src/pickers/profiles.rs:519, 641 | MISSING | Same search | core? | A |
| Badge "Active", badge "Edited" in warning tint | crates/ui/src/pickers/profiles.rs:565; crates/proto/src/picker.rs:8 | MISSING | Same search | core? | A |
| Badge "by agent" (made by an agent through the MCP tool) | crates/ui/src/pickers/profiles.rs:582 | MISSING | Same search | core? | A |
| Drift line in warning tint: "{a} → {b}", "effort {a} → {b}", "{names} changed", "tools changed", "instructions changed" | crates/ui/src/pickers/profiles.rs:632, 155; crates/proto/src/picker.rs:143 | MISSING | Same search | core? | A |
| "Revert" re-applies the profile | crates/ui/src/pickers/profiles.rs:597 | MISSING | Same search | core? | A |
| "Save" writes the drift back into the profile | crates/ui/src/pickers/profiles.rs:607, 129 | MISSING | Same search; `UpsertAgentProfile` uncalled | core? | A |
| "switch" tag on a profile of another agent | crates/ui/src/pickers/profiles.rs:649 | MISSING | Same search | core? | A |
| Pencil on row hover opens the edit page | crates/ui/src/pickers/profiles.rs:658 | MISSING | Same search | core? | A |
| Footer row "Save current as profile", greys to "A profile can't hold an ACP agent yet" | crates/ui/src/pickers/profiles.rs:696, 734 | MISSING | Same search | core? | A |
| Keys: Up, Down, Enter on profile rows | crates/ui/src/pickers.rs:4508, 5515 | MISSING | Same search | core? | A |
| Applying a profile sets model, effort, access, options, instructions, disabled tools | crates/ui/src/pickers/profiles.rs:205; crates/proto/src/picker.rs:24 | MISSING | Same search; apps/zgx/src/chat.rs:1889 `merged_config` writes no instructions or tools | core? | A |

### Saving or editing a profile from the picker

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Edit page header: back, brand badge, "New profile" or "Edit {name}" | crates/ui/src/pickers/profiles.rs:1000, 1033 | MISSING | Same `agent.?profile` search across apps/zgx | core? | A |
| Field Name, "Profile name", Enter saves | crates/ui/src/pickers/profiles.rs:336, 342, 1330 | MISSING | Same search | core? | A |
| Fields Agent and Model, each a chooser page; picking an agent clears the model | crates/ui/src/pickers/profiles.rs:1193, 1333, 930 | MISSING | Same search | core? | A |
| Fields Mode and Effort, "Keep current" first | crates/ui/src/pickers/profiles.rs:838, 845, 1343 | MISSING | Same search | core? | A |
| Model option fields in pairs (Context Window, Auto-compact), "Keep current" | crates/ui/src/pickers/profiles.rs:1221, 1353; crates/ui/src/agent_profiles.rs:69 | MISSING | Same search | core? | A |
| Field "When to use", "When to use this profile" | crates/ui/src/pickers/profiles.rs:339, 1256 | MISSING | Same search | core? | A |
| Notes expand toggle, others fold to a summary row, count "~N / M tokens" | crates/ui/src/pickers/profiles.rs:1282, 1303, 1260; crates/ui/src/agent_profiles.rs:80, 90, 115 | MISSING | Same search | core? | A |
| Error "Give the profile a name.", engine error in red | crates/ui/src/pickers/profiles.rs:402, 1360 | MISSING | Same search | core? | A |
| "Use current selection" | crates/ui/src/pickers/profiles.rs:1396 | MISSING | Same search | core? | A |
| "More…" hands the draft to Settings > Agent profiles | crates/ui/src/pickers/profiles.rs:1409, 434; crates/ui/src/agent_profiles.rs:160 | MISSING | Same search | core? | A |
| "Save", "Saving…" | crates/ui/src/pickers/profiles.rs:1412 | MISSING | Same search | core? | A |
| Escape steps out: choosing, then expanded, then page | crates/ui/src/pickers.rs:5378 | MISSING | Same search | core? | A |

### Other pickers living in pickers.rs (composer footer, may overlap composer-pills)

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Access chip and panel: heading "Permissions", modes with description and check, full access in warning | crates/ui/src/pickers.rs:6933, 7007 | HAVE | apps/zgx/ui/ds/composer.luau:347 `value = "supervised"` and the others, hints in en.json:584 | - | A |
| Access note "{name} can't ask before acting, so it always runs with {mode}."; modes per harness | crates/ui/src/pickers.rs:7011, 328 | MISSING | Searched `can't ask`, `accessModes` in apps/zgx: none; fixed three modes at ds/composer.luau:347 | core? | A |
| Project chip, tooltip "Where the agent works", "No project" | crates/ui/src/pickers.rs:6048 | PARTIAL | apps/zgx/ui/ds/composer.luau:568 `work_in` rows, en.json "No project"; no tooltip | template? | A |
| Project list: "No projects yet.", "No projects match.", "Don't work in a project", "New project" | crates/ui/src/pickers.rs:5185, 5232, 5294, 5314 | HAVE | en.json:606 `none_action`, `new`; ds/composer.luau:610 `on_click = on_new_project` | - | A |
| Device chip "This device", offline in warning; list "No devices match.", "You", "Out of credits" | crates/ui/src/pickers.rs:6127, 5028, 5093, 5139 | PARTIAL | apps/zgx/ui/screens/chat/where.luau:205 `you`, `offline`; searched "Out of credits" on the device list: only Cloud billing (en.json:1858) | core? | A |
| Checkout chip: "Current checkout", "Current worktree", "New worktree", "Cloud" | crates/ui/src/pickers.rs:4691, 4739, 7092 | PARTIAL | en.json:597 "Local checkout", "Worktree" with hints; other wording, no "Current worktree" | template? | A |
| Branch list: "Search refs…", "Worktrees" and "Branches" headers, "No refs found.", "Showing {shown} of {total} refs", "No project selected" | crates/ui/src/pickers.rs:6740, 6795, 6777, 6922, 6747 | PARTIAL | apps/zgx/ui/screens/chat/where.luau:491 rows tagged current or worktree, `branches_empty` line 506; no headers, no cap line | template? | A |
| Branch chip on a draft: "From {name}", "Select ref" | crates/ui/src/pickers.rs:4755 | PARTIAL | apps/zgx/ui/ds/composer.luau:2028 branch dropdown; wording differs | template? | A |
| Session footer: "Local checkout", "Worktree · {folder}", "· removed", "Detached", "No ref" | crates/ui/src/pickers.rs:6314, 6340, 6349 | PARTIAL | apps/zgx/ui/screens/chat/composer.luau:902 `branch_fixed`, en.json:640 "No ref"; no folder name, removed or detached state | core? | A |
| Session branch chip opens the list and switches refs (`pick_session_ref`) | crates/ui/src/pickers.rs:6378, 3392 | MISSING | apps/zgx/ui/ds/composer.luau:2068 `static` when `branch_fixed`; read-only | core? | A |
| Copy chip: "Compacting a copy · m:ss", "Copy ready · swaps when the turn ends", "Copy ready · waits for background work" | crates/ui/src/pickers.rs:74, 93, 6419 | MISSING | Searched those strings and `compactPlan` in apps/zgx: none | core? | A |
| Terminal toggle button, tooltip "Terminal" | crates/ui/src/pickers.rs:128 | PARTIAL | apps/zgx/ui/screens/shell/init.luau:228 `shell.toggle_terminal`; no button in the composer footer (searched `terminal` in ds/composer.luau) | template? | C |

### Coverage notes
- zgx picker as drawn today, folded (how it opens): (1) the chosen model's row, agent mark, name, chevron, on the selected wash; (2) a rule; (3) one row per option of that model, Lead first: on a Claude model "Context Window" with "1M" and a chevron, then "Auto-compact" with "Auto" and a chevron, each opening a list beside the panel with a "Default" tag; (4) the EffortSlider: mono "REASONING", the level's name rolling under it, Fast's bolt at the right when the model has Fast, a 24 pt groove filled with drifting ASCII glyphs tinted per level, notches between the ends, a pill thumb; (5) a model with Fast and no ladder gets a "Fast mode" switch row instead. Nothing else: no profile, no compact toggle, no context card, no warning.
- zgx picker opened out (a press on the model, an arrow, or typing): (1) the strip: star tab, then one 32 pt tab per agent that has models, accent bar under the shown one; (2) a rule, search "Search {agent} models…"; (3) rows for that tab only, in catalog order: mark, name, star on hover or when starred, chosen row washed; (4) the same foot as folded. Width 300. A pick folds it back and it stays open. Source: apps/zgx/ui/ds/model_picker.luau, apps/zgx/ui/ds/dropdown.luau:882, 1300; apps/zgx/src/chat.rs:855.
- Files with no user-visible surface of their own: crates/ui/src/pickers/level_slider.rs draws only inside the Review chip and Code review ("Thinking", row above). crates/ui/src/agent_profiles.rs: `brand_badge`, `summary`, `draft_summary`, `in_pairs`, `token_count`, `expand_toggle`, `folded_row` appear in rows above; `list`, `write`, `blank_draft`, `PendingProfileEdit`, `bump_agent_profiles` are RPC and plumbing. crates/ui/src/pickers.rs lines 337 to 900 are path and default helpers; `fixture_compact_*` (9226) is test only; `handoff_targets`, `new_thread_picks`, `hand_off_in_place` (10505 on) serve the handoff menu of another region.
- Earlier inventory mapped: rows 47, 222, 223 (picker, effort, Fast, compact toggle) to "Compact versus full" and "Reasoning slider"; 150 (Cmd+/) to "Opening"; 224 (provider switch) to "Provider and model switch": carry-over now confirmed through `provider_switch::apply`; 198 and 225 (profiles, split chip) to "Profile half", "Profiles card", "Saving or editing"; 287 (Add provider) to the Add provider row.
- Owner's wording against the code: "1M window, compacts at ~567K" renders with a middle dot; "Cmd+1..6" is Cmd+1..9 and only on the full picker, compact rows have no hints; "Add provider" has no button in the picker; "Supervisor" holds a picker but never draws it; "plan card" has no picker; "profile tabs in the strip" exist only on the full picker, the default compact panel reaches profiles through the chip's profile half, which needs a profile already applied.
- Could not fully check without running (brief forbids it): popover entrance and exit motion, chip width glide, focus return, large-catalog scrolling, each marked UNSURE. Line numbers in apps/zgx/ui/locales/en.json may shift with a peer's edits.
- Landing guesses: plugins cannot reach inside the picker's panel (`#chat-composer` is the nearest selector, apps/zgx/docs/plugins.md:85), so none is `plugin?`. `template?` assumes data the Luau already holds; rows needing catalog fields, `ListAgentProfiles`, instances or a config field say `core?`.
- Belongs to other regions: Settings > Agent profiles page crates/ui/src/settings/agent_profiles.rs and Settings > Compaction crates/ui/src/settings/compaction.rs:321 (settings); sidebar mark stack crates/ui/src/shell.rs:13706, 14680 (sidebar); `@` mention mark stack crates/ui/src/composer/mentions.rs:519 (composer-pills); computer effort hint "Desktop actions are faster at Medium effort", "Use Medium" crates/ui/src/composer.rs:13689 (composer-pills); stats chip and PR badge in the footer crates/ui/src/pickers.rs:6436, 6443 (composer-pills, pr-git); provider divider's packet view crates/ui/src/transcript.rs:18208 (transcript); shortcut rebinding crates/ui/src/settings/shortcuts.rs:893 (settings).
