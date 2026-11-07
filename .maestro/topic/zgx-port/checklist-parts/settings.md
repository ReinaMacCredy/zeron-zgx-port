## Settings

### Settings shell

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Settings container: floating panel over a frosted, dimmed backdrop; clicking the backdrop closes | crates/ui/src/shell.rs:12376-12400 | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:200 `function M.View()` is a full window page; no scrim, no click-out | template? | - |
| Close X at the top right of the page | crates/ui/src/shell.rs:12259 `settings-close` | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:273 `settings.shell.back` Back to chats instead; no X | template? | - |
| Tree nav: 11 groups with icon, nested pages under the open group | crates/ui/src/shell.rs:12685 render_settings_tree | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:274 `items = function()` flat list with `{ heading = ... }`; no groups to open or close, other group names (Personal, Browser, Devices, Organization, Workspace, Cloud, Zeron) | template? | - |
| Group chevron that turns and page list that collapses with animation | crates/ui/src/shell.rs:12723,12780 | MISSING | searched `collapse`, `chevron` in apps/zgx/ui/ds/settings.luau nav and screens/shell/settings.luau; flat list has neither | template? | - |
| Guide line down the nested pages | crates/ui/src/shell.rs:12826 `border_l_1` | MISSING | no nesting in apps/zgx/ui/ds/settings.luau Nav, so no guide; searched `guide` | template? | - |
| Open group lands on the page last open in it | crates/ui/src/shell.rs:12879 open_settings_group | MISSING | no groups; apps/zgx/ui/screens/shell/settings.luau:259 `on_choose` opens the row's page | template? | - |
| Arrow, Home and End keys move between groups | crates/ui/src/shell.rs:12738 | MISSING | apps/zgx/ui/ds/settings.luau:668 `role = "tablist"` with rows `role = "tab"`, but no `on_key`, `Arrow` or `key ==` in M.Nav (:577 on); other ds parts that do this have ArrowDown handlers | template? | - |
| BETA badge on the Lab group | crates/ui/src/shell.rs:12758 beta_badge | MISSING | no Lab group or page in apps/zgx/ui/screens/settings/init.luau:63-77 | core? | - |
| Page title | crates/ui/src/shell.rs:12460 section.label() | HAVE | apps/zgx/ui/ds/settings.luau:84 `function M.Page` titles every page; each page passes `title = ui.t(...)` | - | - |
| One-line page summary under the title (25 summaries) | crates/ui/src/shell.rs:1060 summary(), 12469 | PARTIAL | apps/zgx/ui/ds/settings.luau:154 `props.description` shown only where passed; General and Notifications pass none (general.luau:217, notifications.luau:94) | template? | - |
| Header action slot beside the title (per page) | crates/ui/src/shell.rs:12435 settings_header_action | PARTIAL | apps/zgx/ui/ds/settings.luau Page has trail props (Archived uses Delete all at title's end, archived.luau:7); no generic per page parity | template? | - |
| Crossfade with rise on page change (leaving layer and incoming layer) | crates/ui/src/shell.rs:12243-12258, 12496-12502 | PARTIAL | apps/zgx/ui/screens/shell/settings.luau:379 `ui.presence(...)` swaps the page with no `enter` or `exit` here; no rise, no cross layer | template? | A |
| Search field atop the nav, magnifier, `/` hint glyph that fades, clear X | crates/ui/src/shell.rs:12511-12594 | PARTIAL | apps/zgx/ui/screens/settings/search.luau:312 `ds.SearchField { ... shortcut = "cmd+f"` has clear and shortcut hint; no `/` glyph | template? | - |
| Cmd+F focuses search | crates/ui/src/shell.rs:12305 | HAVE | apps/zgx/ui/screens/settings/search.luau:443 `function M.focus()`, called by the shell's Find command | - | - |
| Bare `/` focuses search | crates/ui/src/shell.rs:12316 | MISSING | searched `"/"` in ui/ds/settings.luau, screens/settings/search.luau, screens/shell/settings.luau: no hit | template? | - |
| Escape clears the query first, then closes Settings | crates/ui/src/shell.rs:12295-12303 | HAVE | apps/zgx/ui/ds/search_field.luau:71 `escape_clears = true`; shell/settings.luau:198 comment and shell/init.luau:625 Escape leaves | - | - |
| Search hits replace the nav only; page stays open | crates/ui/src/shell.rs:12608-12662 | HAVE | apps/zgx/ui/screens/settings/init.luau:129 `settings.head(search.Field, { replaces = ...})`; shell/settings.luau:320 `hide_rows`; the page column is untouched | - | - |
| Tree and hits swap with fade and small rise | crates/ui/src/shell.rs:12608-12624 NAV_FADE NAV_RISE | MISSING | apps/zgx/ui/screens/settings/search.luau:434 `ui.show(...)` plain show and hide; no fade | template? | - |
| Hit row with path: title over "Group › Page" | crates/ui/src/shell.rs:1100 search_path, 12979 | HAVE | apps/zgx/ui/screens/settings/search.luau:155 `where = ... {page_title} · {section}` and :392 draws it | - | - |
| Hit row page icon and match tint | crates/ui/src/shell.rs:12979 | HAVE | apps/zgx/ui/screens/settings/search.luau:387 `Icon { name = icon_of(...)`, :281 `$zeron.match.wash`; zgx has more than gpui here | - | - |
| Results head "N results" and "No settings match" with swap fade | crates/ui/src/shell.rs:12933-12966 | PARTIAL | apps/zgx/ui/screens/settings/search.luau:418 `settings.search.empty` line on none; no count, no fade | template? | - |
| Hits arrive and leave with their own animation | crates/ui/src/shell.rs:12916-12927 | MISSING | apps/zgx/ui/screens/settings/search.luau:411 `ui.each` with key only, no enter or exit | template? | - |
| Beta tag on a Lab hit | crates/ui/src/shell.rs:12977 `beta` | MISSING | no Lab pages indexed in zgx | core? | - |
| Keyword search on list pages and rows | crates/ui/src/shell.rs:1110 keywords | HAVE | apps/zgx/ui/screens/settings/search.luau:46 `M.index` with `terms`; same weights idea as settings/search.rs | - | - |
| Pick a hit: page glides to the row (crates/ui/src/settings/search/reveal.rs) | crates/ui/src/settings/search/reveal.rs:239 place_at | PARTIAL | apps/zgx/ui/screens/settings/search.luau:217 `scroll:set(...)` jumps; no glide | template? | - |
| Pick a hit: row washes and fades (flash) | crates/ui/src/settings/search/reveal.rs:312 wash | PARTIAL | apps/zgx/ui/screens/settings/search.luau:234 `opacity = ... M.lit` for 1600 ms; on and off, no eased fade in this call | template? | - |
| Pick a hit in a hidden row opens its parent first (delay, sub rows, Advanced look) | crates/ui/src/settings/search.rs:108-134 | PARTIAL | zgx rows like `autosave_delay` sit under `ui.show`; a hit on one while its parent is off has no anchor to land on (files.luau:43); no parent mapping | core? | - |
| Keyboard through hits | crates/ui/src/shell.rs:12985 tab_index | HAVE | apps/zgx/ui/screens/settings/search.luau:320 ArrowDown, ArrowUp, Enter; zgx has more than gpui | - | - |
| Cloud and Billing shown only when offered | crates/ui/src/shell.rs:943 shown_in_nav | HAVE | apps/zgx/ui/screens/settings/init.luau:91 `if not cloud.offered() then return {}` and :101 search index follows | - | - |
| Settings reopen on the page left | crates/ui/src/shell.rs:26813 test, reopenable | HAVE | apps/zgx/ui/screens/shell/route.luau:90 `ui.persist("shell_last_route"` | - | - |
| Old slugs still resolve (`harnesses`, `agents`, `conversations`, `triage`) | crates/ui/src/shell.rs:996 from_slug | PARTIAL | apps/zgx/ui/screens/settings/init.luau:137 maps only `account` to `profile` | core? | - |
| Tab wraps inside Settings without entering the workspace | crates/ui/src/shell.rs:12322 move_settings_focus | UNSURE | whole window page in zgx, so no workspace behind it; needs a keyboard run to settle | template? | - |

### Appearance

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Color scheme cards with live miniature preview (System, Light, Dark) | crates/ui/src/settings/appearance.rs:4471,2497 | PARTIAL | apps/zgx/ui/screens/settings/appearance.luau:287 `ds.Segmented { value = appearance.scheme`; works, no preview cards | template? | A |
| Light theme select | crates/ui/src/settings/appearance.rs:4505,3052 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:221 `themes.use_for(kind, id)`, zgx's own theme store, not gpui's | - | A |
| Dark theme select | crates/ui/src/settings/appearance.rs:4508,3052 | HAVE | same row, apps/zgx/ui/screens/settings/appearance.luau:255 `theme_row("dark")`; hidden when the scheme is Light | - | A |
| Accent color swatches | crates/ui/src/settings/appearance.rs:4525-4590 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:305 `ds.AppearancePicker.Accents { value = ds.look.accent }`, persisted in ui/ds/look.luau:39 | - | A |
| Accent helper line, including "Wallpaper colors are enabled" | crates/ui/src/settings/appearance.rs:4572 | PARTIAL | apps/zgx/ui/screens/settings/appearance.luau:302 shows the accent's label only | template? | A |
| Match wallpaper colors switch | crates/ui/src/settings/appearance.rs:4595, wallpaper_colors.rs:80 | MISSING | searched `wallpaper_theme`, `Match wallpaper`, `wallpaper.colors` across screens, ds, src: empty | core? | A |
| Reduce motion, three way select System, On, Off, with helper | crates/ui/src/settings/appearance.rs:4945,2015 | PARTIAL | apps/zgx/ui/screens/settings/appearance.luau:326 `ds.Switch { value = motion.reduce`; ui/ds/prefers follows system; no explicit Off when system reduces | template? | A |
| Fonts and layout section | crates/ui/src/settings/appearance.rs:5148 | PARTIAL | apps/zgx/ui/screens/settings/appearance.luau:331 section exists with sizes, width and math; no families | template? | A |
| Interface font family picker with search and "No matching fonts" | crates/ui/src/settings/appearance.rs:157,2867 | MISSING | searched `font_family`, `Interface font` in ui/screens and ui/ds: only src/plugins/host_bar.rs internal | core? | A |
| Interface font size | crates/ui/src/settings/appearance.rs:5104,3025 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:338 `ds.look.text_size`, applied at ui/ds/look.luau:90; 12 to 16 | - | A |
| Terminal font family | crates/ui/src/settings/appearance.rs:158,2867 | MISSING | searched `Terminal font`, `terminal_font`; apps/zgx/ui/screens/settings/prefs.luau:20 says code size is "not terminals" | core? | C |
| Terminal font size | crates/ui/src/settings/appearance.rs:5105 | MISSING | same search as above: empty | core? | C |
| Code and diff font family | crates/ui/src/settings/appearance.rs:159,2867 | MISSING | searched `code_font_family`, `Code font`: empty | core? | A |
| Code and diff font size | crates/ui/src/settings/appearance.rs:5106 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:358 `prefs.code_font_size`, read at screens/files/init.luau:508; defaults differ, 13 against 12.5 | - | A |
| Warning strip when a chosen font is not on this device | crates/ui/src/settings/appearance.rs:5149-5165 | MISSING | no family choice exists in zgx, so nothing to warn; searched `isn't available` | core? | A |
| Conversation width slider | crates/ui/src/settings/appearance.rs:569 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:373 `prefs.conversation_width`, read by chat/session.luau:77, composer.luau:1276, dock.luau:68 | - | A |
| Conversation width Reset button | crates/ui/src/settings/appearance.rs:714 | MISSING | apps/zgx/ui/screens/settings/appearance.luau:370-385 row has only the slider | template? | A |
| Advanced look disclosure, opened by a search hit | crates/ui/src/settings/appearance.rs:404, 5168 | MISSING | zgx page is flat; searched `advanced`, `Advanced look` in screens/settings: empty | template? | A |
| Glass select: Theme default, Frosted, Opaque | crates/ui/src/settings/appearance.rs:4542,4622 | PARTIAL | apps/zgx/ui/screens/settings/appearance.luau:310 `ds.Switch { value = material.frosted`; on or off only, no Theme default; applied at shell/init.luau:390 | template? | A |
| Glass tint slider (dark frosted only) | crates/ui/src/settings/appearance.rs:1293 | MISSING | searched `Glass tint`, `frost_tint`: empty | core? | A |
| Dim bright backdrops switch | crates/ui/src/settings/appearance.rs:1311 | MISSING | searched `dim_backdrop`, `Dim bright`: empty | core? | A |
| Backdrop brightness slider | crates/ui/src/settings/appearance.rs:1346 | MISSING | searched `backdrop_brightness`: empty | core? | A |
| Inset card switch | crates/ui/src/settings/appearance.rs:4652 | MISSING | searched `inset_shell`, `Inset card`: only a comment in src/plugins/official.rs:383 about v2 layouts | core? | A |
| Window frame: Off, Dark, Glass | crates/ui/src/settings/appearance.rs:1431, settings.rs:277 | MISSING | searched `Window frame`, `shell_frame`, `frame_style`: empty | core? | A |
| Frame sidebar: Plain, Darker, Glass | crates/ui/src/settings/appearance.rs:1454, settings.rs:308 | MISSING | same search: empty | core? | A |
| Sidebar blend: Whole frame, Fade | crates/ui/src/settings/appearance.rs:1475, settings.rs:336 | MISSING | searched `Sidebar blend`: empty | core? | A |
| Frame shade slider | crates/ui/src/settings/appearance.rs:1481 | MISSING | searched `Frame shade`: empty | core? | A |
| Frame blur slider (Glass frame only) | crates/ui/src/settings/appearance.rs:1496 | MISSING | searched `Frame blur`: empty | core? | A |
| Reveal sidebar on hover switch | crates/ui/src/settings/appearance.rs:4691 | MISSING | searched `sidebar_hover`, `Reveal sidebar`, `sidebar_peek`, and hover near edge or collapsed in screens/shell/sidebar.luau and init.luau: nothing | core? | A |
| New thread background row: tile, name, Choose image, Replace image, Remove | crates/ui/src/settings/appearance.rs:4749-4838 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:503-543; wallpaper.luau:64 `host.call("wallpaper.keep"`, same managed copy idea, zgx's own persisted image | - | A |
| Background image gone: "Image unavailable" state | crates/ui/src/settings/appearance.rs:4741 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:514 `wallpaper.missing()` | - | A |
| Adjust dialog: drag to place, zoom | crates/ui/src/settings/appearance.rs:3655 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:85 `adjust_dialog`, press drag at :134, slider at :180, wheel at :155 | - | A |
| Adjust dialog: Reset, Zoom in and Zoom out buttons | crates/ui/src/settings/appearance.rs:3946,3961,3988 | MISSING | apps/zgx/ui/screens/settings/appearance.luau:117 only `confirm` Done and the slider | template? | A |
| Adjust dialog: "Background changed" and "Preparing preview" states | crates/ui/src/settings/appearance.rs:3800-3804 | MISSING | searched `Preparing`, `changed` in settings/appearance.luau: none | template? | A |
| Wallpaper folder: path, Choose folder | crates/ui/src/settings/appearance.rs:4853-4877, wallpaper.rs:27 | MISSING | searched `wallpaper_folder`, `Wallpaper folder`: empty | core? | A |
| Wallpaper Shuffle button and its shortcut | crates/ui/src/settings/appearance.rs:4880, wallpaper.rs:248 randomize | MISSING | searched `random_wallpaper`; only the unrelated parallax-scenes plugin "shuffle" setting, plugins-builtin/parallax-scenes/zeron-plugin.json:33 | core? | A |
| Background effect select with description (None, Dither, ASCII, Halftone, Scanlines) | crates/ui/src/settings/appearance.rs:4895, settings.rs:166 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:554 `wallpaper.EffectSelect(appearance.effect)`; ui/ds/wallpaper.luau:56 same five | - | A |
| Chat background switch | crates/ui/src/settings/appearance.rs:1528 | MISSING | searched `chat_background`, `Chat background`: only the placement name `new_chat_background` in screens/plugins/words.luau:43 | core? | A |
| Chat background live preview | crates/ui/src/settings/appearance.rs:1559 | MISSING | same search: empty | core? | A |
| Background Placement: Hero, Full | crates/ui/src/settings/appearance.rs:2254, settings.rs:203 | MISSING | searched `Placement` in screens/settings: empty | core? | A |
| Background Opacity slider (this is the "tab opacity" in the brief; no gpui label by that name) | crates/ui/src/settings/appearance.rs:2280 | MISSING | searched `tab_opacity`, `Opacity` in screens/settings: empty | core? | A |
| Background Blur slider | crates/ui/src/settings/appearance.rs:2310 | MISSING | searched in screens/settings: empty | core? | A |
| Background Scrim slider | crates/ui/src/settings/appearance.rs:2337 | MISSING | searched `Scrim`: empty | core? | A |
| Tab bar shade slider | crates/ui/src/settings/appearance.rs:2368 | MISSING | searched `Tab bar shade`, `tab_shade`: empty | core? | A |
| Terminal background: Same as chat, Custom, Off | crates/ui/src/settings/appearance.rs:1616, settings.rs:396 | MISSING | searched `terminal_background`: empty | core? | C |
| Terminal background preview and custom tuning rows | crates/ui/src/settings/appearance.rs:1645-1663 | MISSING | same search: empty | core? | C |
| Pause animations in background | crates/ui/src/settings/appearance.rs:4995 | MISSING | searched `Pause animations`, `pause.*background`: empty | core? | A |
| Smooth scrolling | crates/ui/src/settings/appearance.rs:5036 | MISSING | searched `smooth_scroll`, `Smooth scrolling`: empty | core? | A |
| Theme library: Add theme and Imported list | crates/ui/src/settings/appearance.rs:4400-4423 | HAVE | apps/zgx/ui/screens/themes/page.luau:433 `themes.page.import`, state.luau:49 `ui.call("themes.import", path)`; a page of its own, not a row group | - | A |
| Theme library: Linked list, Link to source, Reload | crates/ui/src/settings/appearance.rs:3266,4287,4442 | MISSING | searched `Link`, `Reload`, `linked` in screens/themes: no live link, imports only | core? | A |
| Library entry: Reveal, Review, Duplicate as editable, Unlink | crates/ui/src/settings/appearance.rs:4303-4351 | MISSING | apps/zgx/ui/screens/themes/page.luau offers use, rename, remove, show template only (:197-240) | core? | A |
| Library entry: Remove | crates/ui/src/settings/appearance.rs:4369 | HAVE | apps/zgx/ui/screens/themes/page.luau:240 `themes.page.remove`, state.luau:204 `function M.remove` | - | A |
| Last known good warning on a broken linked theme | crates/ui/src/settings/appearance.rs:4256, 5071 | PARTIAL | apps/zgx/ui/screens/themes/page.luau:56 `needs_fixing`; no last known good because no link | core? | A |
| Add a theme dialog: Source, Browse, Detected themes, Details, Analyze, Import selected | crates/ui/src/settings/appearance.rs:3113-3580 | PARTIAL | apps/zgx/ui/screens/themes/page.luau:132 file chooser and :454 drop; no variant picking, no detail view | core? | A |
| Theme mapping review dialog and report panel | crates/ui/src/settings/appearance.rs:2722,4176 | MISSING | searched `mapping`, `Validation`, `Fallback` in screens/themes: empty | core? | A |
| Render math switch | crates/ui/src/settings/appearance.rs:502 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:391 `ds.Switch { value = math_.render` (ui/ds/math.luau) | - | - |
| Math font select | crates/ui/src/settings/appearance.rs:457,539 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:396 `value = math_.face`, disabled while math is off | - | - |
| Math size select | crates/ui/src/settings/appearance.rs:476,553 | HAVE | apps/zgx/ui/screens/settings/appearance.luau:415 `value = math_.size` | - | - |

### General

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Session switcher shows: All or this window | crates/ui/src/settings/shortcuts.rs:1139 | MISSING | searched `switcher`, `Ctrl.Tab` in ui/screens: only key `shell.next_session` at apps/zgx/ui/screens/shell/keys.luau:49, no setting, no switcher | core? | A |
| Session switcher shows at most, stepper | crates/ui/src/settings/shortcuts.rs:1203 | MISSING | same search: empty | core? | A |
| Ctrl+Tab cycles tabs | crates/ui/src/settings/shortcuts.rs:1244 | MISSING | same search: empty | core? | A |
| Thinking level shortcut, modifier select (macOS) | crates/ui/src/settings/shortcuts.rs:1072 | MISSING | searched `reasoning_shortcut`, `Thinking level`: empty | core? | A |
| Compact model picker switch | crates/ui/src/settings/shortcuts.rs:1277 | MISSING | no setting in screens/settings; ui/ds/model_picker.luau has one fixed form; zgx picker layout toggle belongs to the model-picker region | core? | A |
| Effort slider style: Glass, Stepped | crates/ui/src/settings/shortcuts.rs:1316 | MISSING | apps/zgx/ui/ds/model_picker.luau:483 `EffortSlider {` one style; no choice anywhere in screens/settings | core? | A |
| Keep this Mac awake while agents work | crates/ui/src/settings/shortcuts.rs:1431 | MISSING | searched `keep_awake`, `caffeinate`, `Keep this Mac`: empty | core? | - |
| Open pull requests in: Pull request view, In-app browser, Default browser | crates/ui/src/settings/shortcuts.rs:1385, settings.rs:814 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:285 select writes `prefs.pull_requests`; rg of that key outside settings finds no reader, so it changes nothing | core? | C |
| Predictions: Show predictions switch | crates/ui/src/settings/predictions.rs:462 | MISSING | searched `predict`, `SetPredictionSettings`: empty; not in ENGINE_METHODS, apps/zgx/src/settings.rs:88 | core? | B |
| Predictions: Predict with, Agent or Custom API | crates/ui/src/settings/predictions.rs:190,435 | MISSING | same search: empty | core? | B |
| Predictions: Agent model select with Reset | crates/ui/src/settings/predictions.rs:258,273 | MISSING | same search: empty | core? | B |
| Predictions: Custom API, Base URL, Model fields | crates/ui/src/settings/predictions.rs:326 | MISSING | same search: empty | core? | B |
| Predictions: Paste key, Remove key, Save, Keychain status | crates/ui/src/settings/predictions.rs:312-372 | MISSING | same search: empty | engine? | B |
| Worktrees: device select | crates/ui/src/settings/worktrees.rs:117 | MISSING | apps/zgx/ui/screens/settings/general.luau:331 this Mac only, no target device | core? | - |
| Custom worktree location switch | crates/ui/src/settings/worktrees.rs:695,732 | HAVE | apps/zgx/ui/screens/settings/general.luau:196 `change(... "SetWorktreeSettings", settings)` through `settings.engine`, same RPC | - | - |
| Worktree folder typed | crates/ui/src/settings/worktrees.rs:612 | HAVE | apps/zgx/ui/screens/settings/general.luau:347 `ds.TextField { value = folder`, on_commit calls SetWorktreeSettings | - | - |
| Worktree folder Browse dialog: Home, Up, subfolders, Use this folder, more folders note | crates/ui/src/settings/worktrees.rs:388,474-570,680 | MISSING | apps/zgx/ui/screens/settings/general.luau typed path only; searched `Use this folder`, `browse`: empty | core? | - |
| Worktree Reset to default | crates/ui/src/settings/worktrees.rs:643 | MISSING | switch off keeps folder; no reset action in general.luau | template? | - |
| Set by ZERON_WORKTREES_DIR line, switch held | crates/ui/src/settings/worktrees.rs:620 | HAVE | apps/zgx/ui/screens/settings/general.luau:323 `w.environmentOverride` | - | - |
| Worktree load error with Retry | crates/ui/src/settings/worktrees.rs:615,659 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:317 says the failure; no Retry button | template? | - |
| Credit Zeron in commits | crates/ui/src/settings/worktrees.rs:222 | HAVE | apps/zgx/ui/screens/settings/general.luau:380 `"SetCommitCredit"`, same RPC; held on for Cloud at :383 | - | - |

### Chat

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Page exists on its own, split from General | crates/ui/src/settings/shortcuts.rs:1566, shell.rs:1050 | PARTIAL | zgx folds these rows into General, apps/zgx/ui/screens/settings/general.luau:234-247 | template? | A |
| Send messages with: Enter or Cmd Enter | crates/ui/src/settings/shortcuts.rs:936,959 | HAVE | apps/zgx/ui/screens/settings/general.luau:241 `value = prefs.send_with`, read at chat/composer.luau:1019; zgx own store | - | A |
| Follow-up behavior: Queue, Steer | crates/ui/src/settings/shortcuts.rs:1004,1029 | MISSING | no row in screens/settings; apps/zgx/ui/screens/chat/composer.luau:1023 `can_steer` is per send, not a default | core? | A |
| Follow-up helper line explaining the modifier | crates/ui/src/settings/shortcuts.rs:849-857 | MISSING | no follow-up row, so no helper | template? | A |
| Stop active agent with Escape | crates/ui/src/settings/shortcuts.rs:1348 | HAVE | apps/zgx/ui/screens/settings/general.luau:251 `prefs.escape_stops`, read at chat/store.luau:266 | - | A |
| Compact mode | crates/ui/src/settings/shortcuts.rs:968 | HAVE | apps/zgx/ui/screens/settings/general.luau:246 `prefs.compact_transcript`, read at chat/session.luau:262 | - | A |
| Thread naming select: session agent or a model | crates/ui/src/settings/thread_naming.rs:155 | HAVE | apps/zgx/ui/screens/settings/general.luau:164 `SetTitleSettings`, same RPC | - | - |
| Thread naming Reset button | crates/ui/src/settings/thread_naming.rs:120 | PARTIAL | apps/zgx/ui/screens/settings/general.luau:142 `session_agent` option does the job; no Reset button | template? | - |
| Thread naming helper and Loading line | crates/ui/src/settings/thread_naming.rs:139-145 | HAVE | apps/zgx/ui/screens/settings/general.luau:298 `ui.t("settings.general.thread_naming.auto")`, :295 failure stated | - | - |

### Files

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Autosave switch | crates/ui/src/settings/files.rs:125 | HAVE | apps/zgx/ui/screens/settings/files.luau:41 `prefs.autosave`, read at screens/files/init.luau:393 | - | - |
| Autosave delay select, shown while on | crates/ui/src/settings/files.rs:91,157 | HAVE | apps/zgx/ui/screens/settings/files.luau:52 `prefs.autosave_delay`, same reader | - | - |
| Word wrap | crates/ui/src/settings/files.rs:171 | HAVE | apps/zgx/ui/screens/settings/files.luau:63 `prefs.word_wrap`, read at screens/files/init.luau:390 | - | - |
| Show hidden and ignored files | crates/ui/src/settings/files.rs:202 | HAVE | apps/zgx/ui/screens/settings/files.luau:73 `prefs.show_all_files`, read at screens/files/workspace.luau:28 | - | - |

### Notifications

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Desktop notifications | crates/ui/src/settings/notifications.rs:293 | HAVE | apps/zgx/src/settings.rs:445 `"notificationsEnabled"` in the same `ui-settings.json` that crates/engine/src/desktop_notify.rs:202 reads | - | - |
| Agent updates banner | crates/ui/src/settings/notifications.rs:318 | HAVE | apps/zgx/src/settings.rs:447 `"agentUpdateNotifications"`, same file | - | - |
| Only when in the background | crates/ui/src/settings/notifications.rs:354 | HAVE | apps/zgx/src/settings.rs:446 `"notificationsBackgroundOnly"`, same file; apps/zgx/src/settings.rs:99 SetViewportFocus | - | - |
| Session sounds | crates/ui/src/settings/notifications.rs:191 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:134 `prefs.sounds`, played by chimes.luau:50; zgx own store | - | - |
| Task completed sound | crates/ui/src/settings/notifications.rs:210 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:138 `prefs.sound("done")` | - | - |
| Input required sound | crates/ui/src/settings/notifications.rs:239 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:142 `prefs.sound("request")` | - | - |
| Errors and disconnections sound | crates/ui/src/settings/notifications.rs:263 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:146 `prefs.sound("attention")` | - | - |
| Child row dimmed while parent is off | crates/ui/src/settings/notifications.rs:177 | HAVE | apps/zgx/ui/screens/settings/notifications.luau:72 `under(parent, ...)` opacity and disabled | - | - |

### Shortcuts

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| List of bindings in named groups | crates/ui/src/settings/shortcuts.rs:868 GROUP_ORDER, 1625 | PARTIAL | apps/zgx/ui/screens/settings/shortcuts.luau:69 `ORDER` Sessions, Panels, Go, App against gpui Appearance, Files, Browser, Panels, Sessions, Projects, Jump | template? | - |
| Click a binding, press keys, Escape cancels | crates/ui/src/settings/shortcuts.rs:664,721 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:193 `Shortcut.Recorder {`, :208 on_change | - | - |
| Conflict refused, "Shortcuts must be unique" | crates/ui/src/settings/shortcuts.rs:1647 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:209 `local owner = s.owner(combo, id)` then `settings.shortcuts.taken`, names whose it is; keys.luau:124 `ui.shortcut_owner` | - | - |
| Key rule hint, "Use Control, Option or Command" | crates/ui/src/settings/shortcuts.rs:805 | MISSING | searched `modifier`, `hint` in apps/zgx/ui/ds/shortcut_recorder.luau: only `press` and `press_waiting` words | template? | - |
| Reset on a rebound row | crates/ui/src/settings/shortcuts.rs:735-744 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:180 `ui.t("settings.shortcuts.reset")`, :188 `s.reset(id)`, shown while `s.customized(id)` | - | - |
| Restore defaults | crates/ui/src/settings/shortcuts.rs:266 | HAVE | apps/zgx/ui/screens/settings/shortcuts.luau:234 `ui.t("settings.shortcuts.restore")`, `s.reset_all()` | - | - |
| Bindings: Random wallpaper | crates/ui/src/settings.rs ShortcutId::RandomWallpaper | MISSING | apps/zgx/ui/screens/shell/keys.luau LIST has none | core? | A |
| Bindings: Hold to dictate | crates/ui/src/settings.rs ShortcutId::ToggleDictation | MISSING | apps/zgx/ui/screens/shell/keys.luau LIST has none; no dictation | engine? | D |
| Bindings: Side chat | crates/ui/src/settings.rs ShortcutId::ToggleBtw | MISSING | apps/zgx/ui/screens/shell/keys.luau LIST has none | core? | B |
| Bindings: Needs you and running | crates/ui/src/settings.rs ShortcutId::ToggleTray | MISSING | apps/zgx/ui/screens/shell/keys.luau LIST has none | core? | A |
| Bindings: Reload browser page | crates/ui/src/settings.rs ShortcutId::BrowserReload | HAVE | apps/zgx/ui/screens/panel/browser.luau:178 `command("panel.reload_page", ...` bound there; not in the shell's LIST, so whether Settings shows it needs a run | - | - |
| Bindings: Save file | crates/ui/src/settings.rs ShortcutId::SaveFile | PARTIAL | apps/zgx/ui/ds/file_viewer.luau:1146 `local function save()`, :1437 Save button, used by screens/files/init.luau:385; not in keys.luau LIST, so not rebindable in Settings | core? | - |
| Bindings: Jump to session 1 to N | crates/ui/src/settings.rs ShortcutId::JumpSession | HAVE | apps/zgx/ui/screens/shell/keys.luau:54 `id = shell.session_{i}, key = cmd+{i}` built into LIST | - | - |
| Bindings: New session, New project, Archive session, Open model picker, Toggle sidebar, right sidebar, files, terminal, Next and Previous session | crates/ui/src/settings.rs ShortcutId | HAVE | apps/zgx/ui/screens/shell/keys.luau:34-50 titles New chat, New project, Archive session, Choose model, Toggle sidebar, panel, files, terminal, Next and Previous session | - | - |
| Note under Next and Previous, "Navigate within the focused pane" | crates/ui/src/settings/shortcuts.rs:442 | MISSING | searched `focused pane` in screens/settings/shortcuts.luau: empty | template? | - |
| Notice text for bindings owned by Appshots or Voice | crates/ui/src/settings/shortcuts.rs:821 | MISSING | same file: no such notice | template? | - |

### Appshots

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Overview: "Take an Appshot" hero and desktop only line | crates/ui/src/settings/appshots.rs:548-565 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:174 page description only | template? | A |
| Enable Appshots | crates/ui/src/settings/appshots.rs:572,694 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:181 `value = Appshots.enabled`, chat/appshots.luau:47 `invoke("appshots.configure"` | - | A |
| Hotkey: chord of two modifier keys, select | crates/ui/src/settings/appshots.rs:53-57,707 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:100 `Recorder` takes a combination; no double modifier chord | core? | A |
| Hotkey status line, Listening | crates/ui/src/settings/appshots.rs:147-169 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:191 ready or unavailable only | template? | A |
| Destination | crates/ui/src/settings/appshots.rs:630-636,720 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:209 `value = Appshots.destination` automatic, last, new | - | A |
| Capture sound | crates/ui/src/settings/appshots.rs:652,739 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:186 `value = Appshots.sound` | - | A |
| Capture sound Preview | crates/ui/src/settings/appshots.rs:668-675 | MISSING | searched `Preview` in screens/settings/appshots.luau: empty | template? | A |
| Reset glyph per row, Restore defaults | crates/ui/src/settings/appshots.rs:255,500,581 | MISSING | no reset in screens/settings/appshots.luau | template? | A |
| Quick capture chord | crates/ui/src/settings/appshots.rs:85,763 | MISSING | searched `quick_capture`, `Quick capture`: empty | core? | C |
| Input Monitoring permission | crates/ui/src/settings/appshots.rs:17 | MISSING | apps/zgx/ui/screens/settings/appshots.luau rows `capture` and `text` only; a plain combo may need none | core? | A |
| Screen Recording permission | crates/ui/src/settings/appshots.rs:21 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:228 `row("capture"`, Appshots.request at :151 | - | A |
| Accessibility permission | crates/ui/src/settings/appshots.rs:25 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:240 `row("text"` | - | A |
| Permission walkthrough, Grant, Hide steps, Open pane, watching, Restart app | crates/ui/src/settings/permission_guide.rs:375-570 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:145 `grant` asks then opens System Settings; no steps, no watching, no Restart | core? | B |
| Permission states: Granted, Denied, Not requested yet, Set up, Checking, Unavailable | crates/ui/src/settings/permission_guide.rs:183-188 | PARTIAL | apps/zgx/ui/screens/settings/appshots.luau:36 badge Ready or Required only | template? | B |
| Recheck permissions with Rechecking state | crates/ui/src/settings/appshots.rs:820-836 | HAVE | apps/zgx/ui/screens/settings/appshots.luau:259 `on_click = Appshots.refresh` | - | A |

### Providers

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Device select at the top (with Cloud) | crates/ui/src/settings/harnesses.rs:1356-1405 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:730 `devices_page.picker`, `agents.target`; computers only, no Cloud entry | core? | O |
| Check for agents and updates button | crates/ui/src/settings/harnesses.rs:386 | MISSING | apps/zgx/ui/screens/settings/providers.luau:754 loads once a visit; no refresh button | template? | O |
| Moved note, "Settings › Updates" link | crates/ui/src/settings/harnesses.rs:348,360 | PARTIAL | zgx keeps policy on the card dialog, providers.luau:664; no link | template? | O |
| Harness rows with mark, name, version | crates/ui/src/settings/harnesses.rs:1503-1600 | HAVE | apps/zgx/ui/screens/settings/providers.luau:241 `ds.ProviderCard.Card {` on `agents.load` | - | O |
| Enable or disable an agent | crates/ui/src/settings/harnesses.rs:1600 | HAVE | apps/zgx/ui/screens/settings/providers.luau:238 `agents.set_enabled(id, flipped)`, same engine path by host `agents.set_enabled` | - | O |
| Row badge No account or account count | crates/ui/src/settings/harnesses.rs:1550 | PARTIAL | ui/ds/provider_card.luau accounts listed on the card; no compact count badge in providers.luau | template? | O |
| Update, Retry update, Cancel on a row | crates/ui/src/settings/harnesses.rs:1586-1596 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:307 `host.call("agents.update", id)`; toast on failure; no Retry or Cancel labelled | core? | O |
| Install, Installing, Cancel install, install hint | crates/ui/src/settings/harnesses.rs:83-114,1709,1722 | HAVE | apps/zgx/ui/screens/settings/providers.luau:424 `ds.ProviderCard.InstallRow(... agents.install(a.id)`; host has `agents.cancel_install` | - | O |
| Auto-resume after usage limits | crates/ui/src/settings/harnesses.rs:1259 | MISSING | searched `auto_resume`, `Auto-resume`: empty | core? | B |
| fx hint "Configure your model provider with fx login" | crates/ui/src/settings/harnesses.rs:1503 | MISSING | searched `fx login`: empty | template? | O |
| Instances on a row: Uses default login, Sign in, Edit, Delete with confirm | crates/ui/src/settings/harnesses.rs:583-713 | MISSING | searched `ProviderInstance`, `provider_instance` in ui and src: empty | core? | O |
| Provider instances error strip with Retry | crates/ui/src/settings/harnesses.rs:1839,1872 | MISSING | same search: empty | core? | O |
| Agent updates error strip with Retry updates | crates/ui/src/settings/harnesses.rs:1924,1934 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:457 `ds.ProviderCard.Unavailable` covers the load; no updates only strip | template? | O |
| Completion: Use $ for skills | crates/ui/src/settings/completion.rs:40 | HAVE | apps/zgx/ui/screens/settings/providers.luau:654 `completion("dollar")`, read at chat/composer.luau:1101; zgx own store; in a dialog | - | B |
| Completion: Separate / commands | crates/ui/src/settings/completion.rs:46 | HAVE | apps/zgx/ui/screens/settings/providers.luau:659 `completion("separate")`, read at chat/composer.luau:539 | - | B |
| Accounts section with usage per account | crates/ui/src/settings/accounts.rs:1778 | HAVE | apps/zgx/ui/ds/provider_card.luau:106 `meter(`, providers.luau:317 `accounts`; host `agents.load` | - | B |
| Active mark "In use" | crates/ui/src/settings/accounts.rs:1165 | HAVE | apps/zgx/ui/screens/settings/providers.luau:324 `active` | - | B |
| Switch to this account | crates/ui/src/settings/accounts.rs:1292,1342 | HAVE | apps/zgx/ui/screens/settings/providers.luau:355 `agents.switch(id, acc.id)` | - | O |
| Remove account | crates/ui/src/settings/accounts.rs:1308 | HAVE | apps/zgx/ui/screens/settings/providers.luau:360 `agents.remove(id, acc.id)` | - | O |
| Account actions menu | crates/ui/src/settings/accounts.rs:1246 | HAVE | apps/zgx/ui/ds/provider_card.luau:285 `ui.menu(Menu.panel {` with switch :296, remove :319, used by providers.luau:241 | - | O |
| Usage meters: Session and Week, resets tooltip | crates/ui/src/settings/accounts.rs:126,1951 | HAVE | apps/zgx/ui/ds/provider_card.luau:83 `resets_at`, :106 meter | - | B |
| Usage states: Checking usage, Usage unavailable, Credentials unavailable | crates/ui/src/settings/accounts.rs:1089-1100 | PARTIAL | apps/zgx/ui/ds/provider_card.luau:353-379 limit reached and reset lines; searched `usage_unavailable`, `checking` per account: only page level `unavailable` at :1044 | template? | B |
| Refresh usage button | crates/ui/src/settings/accounts.rs:1796 | MISSING | searched `refresh` in ui/ds/provider_card.luau and screens/settings/providers.luau: empty | template? | B |
| Sign-in dialog: waiting, Reopen sign-in page, paste code, Add account, Verifying, Retry, Close | crates/ui/src/settings/accounts.rs:309-323,1453-1575 | HAVE | apps/zgx/ui/screens/settings/providers.luau:264 `on_open_page`, :340 `on_code`, :343 `settle`; inline on the card, not a dialog | - | O |
| Add an API key, Paste a key, Save key | crates/ui/src/settings/accounts.rs:159,950,1039 | HAVE | apps/zgx/ui/screens/settings/providers.luau:291 `agents.set_key(id, var, value)` | - | O |
| Sign in or Signed in or Not signed in line | crates/ui/src/settings/accounts.rs:1616-1625 | HAVE | apps/zgx/ui/screens/settings/providers.luau:270 `signed_in`, :273 `signed_in_as`, :282 sign out | - | O |
| Retry loading accounts | crates/ui/src/settings/accounts.rs:1673 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:457 Unavailable retry reloads all, no per card retry | template? | O |
| Native sub-agents per agent | crates/ui/src/settings/routing.rs:1147 policy in Routing | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:639 `SetNativeSubagents` a per agent switch; gpui has a three way policy on Routing, and no caller of that RPC in crates/ui | core? | - |
| Add provider button | crates/ui/src/settings/harnesses.rs:317 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:435 `settings.providers.add.row_label` opens a registry page, not the wizard | core? | O |
| Wizard: step bar Provider, Identity, Config, Sign in | crates/ui/src/settings/add_provider.rs:54-57 | MISSING | searched `Identity`, `Instance ID` in screens/settings/add_agent.luau: empty | core? | O |
| Wizard: choose harness, Not installed, search agents | crates/ui/src/settings/add_provider.rs:168,848,877 | PARTIAL | apps/zgx/ui/screens/settings/add_agent.luau:264 search over registry only; built in harnesses are not instance targets | core? | O |
| Wizard Identity: Label, Instance ID, Accent color | crates/ui/src/settings/add_provider.rs:963-980 | MISSING | no ProviderInstance in zgx (search above) | core? | O |
| Wizard Config: Binary path, separate home, Launch arguments, Environment | crates/ui/src/settings/add_provider.rs:1011-1036,1102 | MISSING | same search: empty; env exists only for registry agents, providers.luau:685 | core? | O |
| Wizard Sign in step: Done, Skip for now | crates/ui/src/settings/add_provider.rs:1147 | MISSING | same search: empty; sign in happens on the card after adding | core? | O |
| Wizard Edit provider | crates/ui/src/settings/add_provider.rs:1249 | MISSING | same search: empty | core? | O |
| Add provider footer pointer text | crates/ui/src/settings/add_provider.rs:1279 | MISSING | none in screens/settings/add_agent.luau | template? | O |
| ACP: search registry, rows, install states | crates/ui/src/settings/add_provider/acp.rs:743,931-941 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:97 `registry_page`, :165 `add.added`, host `acp_registry.load`, `acp_registry.add` calling ListAcpRegistry, AddAcpAgent | - | O |
| ACP: agent detail, Docs, Source, Version, Distribution | crates/ui/src/settings/add_provider/acp.rs:1007,1149-1195 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:309-334 facts by, version, license, source, runs, checked | - | O |
| ACP: no checksum warning | crates/ui/src/settings/add_provider/acp.rs:993 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:295 `add.checked.none` | - | O |
| ACP: Local ACP command, Executable, Arguments, env | crates/ui/src/settings/add_provider/acp.rs:773-797 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:544 `own_page`, name, command, env, through `acp_registry.add_own` (AddOwnAgent) | - | O |
| ACP: Enter manually by registry ID | crates/ui/src/settings/add_provider/acp.rs:754-761 | MISSING | no ID field in screens/settings/add_agent.luau | template? | O |
| ACP: sign-in methods step, Retry sign-in, Cancel | crates/ui/src/settings/add_provider/acp.rs:1235-1267 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:285 `login_methods`, :288 `on_sign_in_with` on the card; not a wizard step | template? | O |
| ACP: empty result, No compatible agents found | crates/ui/src/settings/add_provider/acp.rs:883 | HAVE | apps/zgx/ui/screens/settings/add_agent.luau:216 `add.no_match_title` | - | O |

### Tools

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Hero art, wires that light up | crates/ui/src/settings/tools/art.rs:85 | MISSING | searched `GetToolSettings`, `SetToolSettings` in ui and src: empty; not in ENGINE_METHODS | core? | - |
| Status headline: Saving, Every tool is live, No Zeron tools | crates/ui/src/settings/tools.rs:271-290 | MISSING | same search: empty | core? | - |
| Turn all on, Turn all off | crates/ui/src/settings/tools.rs:343,349 | MISSING | same search: empty | core? | - |
| Group row: switch, count, opens | crates/ui/src/settings/tools.rs:572,712 | MISSING | same search: empty | core? | - |
| Group state tag: SAVING, ALL LIVE, PARTIAL, OFF | crates/ui/src/settings/tools.rs:682-688 | MISSING | same search: empty | core? | - |
| Single tool switch | crates/ui/src/settings/tools.rs:526 | MISSING | same search: empty | core? | - |
| Note: whole group off, your choices kept | crates/ui/src/settings/tools.rs:496 | MISSING | same search: empty | core? | - |
| Note: Off while X is off | crates/ui/src/settings/tools.rs:526 | MISSING | same search: empty | core? | - |
| Linked groups: Same switch as Settings > Computer or Device hub | crates/ui/src/settings/tools.rs:376-386 | MISSING | same search: empty | core? | - |
| Applies to every chat line, Loading, error strip | crates/ui/src/settings/tools.rs:100,731-737 | MISSING | same search: empty | core? | - |

### Agent profiles

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| New profile header button | crates/ui/src/settings/agent_profiles.rs:96 | MISSING | searched `AgentProfile`, `agent_profile` in ui and src: empty | core? | A |
| Profile list, empty text, intro line | crates/ui/src/settings/agent_profiles.rs:1353,1486 | MISSING | same search: empty | core? | A |
| Reorder profiles | crates/ui/src/settings/agent_profiles.rs:559 | MISSING | same search: empty | core? | A |
| Edit a row | crates/ui/src/settings/agent_profiles.rs:1447 | MISSING | same search: empty | core? | A |
| Global System prompt with Save | crates/ui/src/settings/agent_profiles.rs:279-301 | MISSING | same search: empty | core? | A |
| Editor: Name | crates/ui/src/settings/agent_profiles.rs:961 | MISSING | same search: empty | core? | A |
| Editor: Agent select | crates/ui/src/settings/agent_profiles.rs:617,968 | MISSING | same search: empty | core? | A |
| Editor: Model select, Keep current | crates/ui/src/settings/agent_profiles.rs:644-651 | MISSING | same search: empty | core? | A |
| Editor: Mode select | crates/ui/src/settings/agent_profiles.rs:679 | MISSING | same search: empty | core? | A |
| Editor: Effort select | crates/ui/src/settings/agent_profiles.rs:704 | MISSING | same search: empty | core? | A |
| Editor: harness option selects | crates/ui/src/settings/agent_profiles.rs:738-750 | MISSING | same search: empty | core? | A |
| Editor: Instructions | crates/ui/src/settings/agent_profiles.rs:843 | MISSING | same search: empty | core? | A |
| Editor: When to use | crates/ui/src/settings/agent_profiles.rs:850 | MISSING | same search: empty | core? | A |
| Editor: folded rows, Tools summary | crates/ui/src/settings/agent_profiles.rs:906-934 | MISSING | same search: empty | core? | A |
| Profile tools: Zeron tools list | crates/ui/src/settings/agent_profiles.rs:1042 | MISSING | same search: empty | core? | A |
| Profile tools: Claude built-in, asked from Claude Code | crates/ui/src/settings/agent_profiles.rs:1141-1149 | MISSING | same search: empty | core? | A |
| Profile tools: MCP servers, none in config | crates/ui/src/settings/agent_profiles.rs:1180-1183 | MISSING | same search: empty | core? | A |
| Profile tools: Not found group | crates/ui/src/settings/agent_profiles.rs:1224 | MISSING | same search: empty | core? | A |
| Editor: Remove with confirm, Cancel, Save, name required | crates/ui/src/settings/agent_profiles.rs:520,798-824 | MISSING | same search: empty | core? | A |

### Routing

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Roles table header: Role, Harness, Model, Reasoning, Quota | crates/ui/src/settings/routing.rs:498-511 | MISSING | searched `GetRoutingSettings`, `routing_settings` in ui and src: empty | core? | - |
| Role row: harness select with Off, Same as parent | crates/ui/src/settings/routing.rs:710-711 | MISSING | same search: empty | core? | - |
| Role row: model select | crates/ui/src/settings/routing.rs:758 | MISSING | same search: empty | core? | - |
| Role row: reasoning select | crates/ui/src/settings/routing.rs:825-831 | MISSING | same search: empty | core? | - |
| Role row: quota cell, no data note | crates/ui/src/settings/routing.rs:528,561 | MISSING | same search: empty | core? | B |
| Off row: agent picks harness and model, Parent's model | crates/ui/src/settings/routing.rs:606-615 | MISSING | same search: empty | core? | - |
| When out of quota select, Recommended badge | crates/ui/src/settings/routing.rs:876-927 | MISSING | same search: empty | core? | - |
| Fallback list, Add, Remove | crates/ui/src/settings/routing.rs:937,1002,1068 | MISSING | same search: empty | core? | - |
| Mid-run limit | crates/ui/src/settings/routing.rs:946 | MISSING | same search: empty | core? | - |
| Claude Code native sub-agents policy | crates/ui/src/settings/routing.rs:1124-1172 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:639 only an on or off per agent, not this policy | core? | - |
| What agents are told preview | crates/ui/src/settings/routing.rs:1182-1189 | MISSING | same search: empty | core? | - |
| Delegation depth stepper | crates/ui/src/settings/mission_delegation.rs:146,167 | MISSING | searched `GetDelegationSettings`, `Delegation`: only a chat.rs and sessions.rs reading of delegated chats | core? | - |
| Delegated tasks per chat stepper | crates/ui/src/settings/mission_delegation.rs:155,174 | MISSING | same search | core? | - |

### Code review

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Reviewer select (Default, profiles) | crates/ui/src/settings/code_review.rs:189-205 | MISSING | searched `GetReviewSettings` in ui and src: empty | core? | B |
| Reviewer thinking select | crates/ui/src/settings/code_review.rs:247-271 | MISSING | same search: empty | core? | B |
| Reviewer model select | crates/ui/src/settings/code_review.rs:297-329 | MISSING | same search: empty | core? | B |
| Review instructions with Save | crates/ui/src/settings/code_review.rs:359-383 | MISSING | same search: empty | core? | B |

### Source control

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Commit message presets: Default, Conventional, Match repo style | crates/ui/src/settings/source_control.rs:21-32 | MISSING | searched `commit_instruction`, `Write with AI`, `commit_model` in ui/screens, src, plugins-builtin: empty | core? | C |
| Instruction text | crates/ui/src/settings/source_control.rs:288 | MISSING | same search: empty | core? | C |
| Default model, Reset | crates/ui/src/settings/source_control.rs:270,298 | MISSING | same search: empty | core? | C |
| PR chat history: Keep per PR, Fresh every time | crates/ui/src/settings/source_control.rs:311-358 | MISSING | no PR chat setting in screens/settings or plugins-builtin/github by `Keep per`, `history` | core? | C |
| New chat when idle | crates/ui/src/settings/source_control.rs:368 | MISSING | same search: empty | core? | C |
| While an agent is running: Safe actions only, Read-only, Allow everything | crates/ui/src/settings/source_control.rs:40-53,380 | MISSING | searched `Safe actions`, `Read-only` in plugins-builtin/git and screens/settings: empty | core? | C |

### Compaction

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Compact idle chats before the cache expires | crates/ui/src/settings/compaction.rs:18,408 | MISSING | searched `GetCompactionSettings`, `SetCompactionSettings`, `compaction_settings`: empty; not in ENGINE_METHODS | core? | A |
| Idle threshold | crates/ui/src/settings/compaction.rs:421 | MISSING | same search: empty | core? | A |
| Let agents compact themselves | crates/ui/src/settings/compaction.rs:19,473 | MISSING | same search: empty | core? | A |
| In tasks | crates/ui/src/settings/compaction.rs:20,485 | MISSING | same search: empty | core? | A |
| Remind at or Check from: Off, 100K, 150K, 200K | crates/ui/src/settings/compaction.rs:504-514 | MISSING | same search: empty | core? | A |
| Load and save error lines | crates/ui/src/settings/compaction.rs:326 | MISSING | same search: empty | core? | A |

### Lab

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Lab page, summary, BETA | crates/ui/src/shell.rs:1053 label Experimental, 9574 | MISSING | no such page in apps/zgx/ui/screens/settings/init.luau:63-77 | core? | - |
| Compact ahead of time | crates/ui/src/settings/compaction.rs:21,531 | MISSING | searched compaction settings as above: empty | core? | A |
| Compact new tasks: Reminder, Classifier | crates/ui/src/settings/compaction.rs:545-557 | MISSING | same search: empty | core? | A |
| Classifier: Agent model, Jev TypeSafe, Jev OpenRouter | crates/ui/src/settings/compaction.rs:438-447 | MISSING | same search: empty | core? | A |
| Classifier model | crates/ui/src/settings/compaction.rs:458 | MISSING | same search: empty | core? | A |
| Jev key: Paste key, Remove key, Keychain status | crates/ui/src/settings/compaction.rs:137,270-299 | MISSING | same search: empty | engine? | A |
| Agents use the full token | crates/ui/src/settings/compaction.rs:579 | MISSING | searched `full_token`, `Agents use the full token` in ui/screens and src: empty | core? | - |
| App API switch | crates/ui/src/settings/compaction.rs:597 | MISSING | searched `App API` in ui/screens/settings: empty; peer's apps/zgx/src/app_api.rs is host side, no switch | core? | - |
| Zeron Beta row, Open | crates/ui/src/settings/compaction.rs:616-634 | MISSING | dropped on purpose (guess): zgx is the Beta itself, so nothing here opens it | - | - |

### Computer use

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Status hero: available, needs permission, reconnecting, unavailable | crates/ui/src/settings/computer.rs:160-217 | MISSING | searched `GetComputerSettings`, `computer_settings` in ui and src: empty | engine? | B |
| Computer control toggle, any chat | crates/ui/src/settings/computer.rs:1201,1732,1756 | MISSING | same search: empty | engine? | B |
| Set up button, permission setup notice | crates/ui/src/settings/computer.rs:1275-1280 | MISSING | same search: empty | engine? | B |
| Permissions: Accessibility, Screen Recording, Input Monitoring rows and guide | crates/ui/src/settings/computer.rs:37-45, permission_guide.rs:375 | MISSING | same search: empty | engine? | B |
| Reconnected count line | crates/ui/src/settings/computer.rs:1292 | MISSING | same search: empty | engine? | B |
| Developer access for Zeron browser | crates/ui/src/settings/computer.rs:1228,1767 | MISSING | same search: empty; apps/zgx/ui/screens/settings/browser.luau:201 inspectable is another setting | engine? | B |
| Always-allowed apps list, Remove, empty | crates/ui/src/settings/computer.rs:1001,1061,1769 | MISSING | same search: empty | engine? | B |
| Getting started, three steps, Got it, Show and Hide guide | crates/ui/src/settings/computer.rs:1551-1617 | MISSING | same search: empty | engine? | B |
| Recent Computer actions: effects, Refresh, Load older, Show and Hide history | crates/ui/src/settings/computer.rs:93-97,851-983,1628 | MISSING | same search: empty | engine? | B |
| Advanced: Desktop driver, revision, host | crates/ui/src/settings/computer.rs:261-272,1677-1694 | MISSING | same search: empty | engine? | B |
| Advanced: Desktop abilities | crates/ui/src/settings/computer.rs:1705-1715 | MISSING | same search: empty | engine? | B |
| Cursor colors: Stock, Custom, Fill, Rim, Reset | crates/ui/src/settings/computer.rs:1150-1155,1332-1371 | MISSING | same search: empty | engine? | B |
| Preview: auto show, Compact, Large | crates/ui/src/settings/computer.rs:1399-1445 | MISSING | same search: empty | engine? | B |
| Placement: Floating card, Rail plus thumbnail | crates/ui/src/settings/computer.rs:1466-1487 | MISSING | same search: empty | engine? | B |
| Click sounds: Foreground, Foreground and background, Off | crates/ui/src/settings/computer.rs:1518-1538 | MISSING | same search: empty | engine? | B |

### Voice

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Codex voice device select, local and remote hosts | crates/ui/src/dictation/model.rs:373,399, shell.rs:9490 | MISSING | searched `Codex voice`, `VoiceConfig` in ui and src: only src/sessions.rs:81 hiding a call's orchestrator chat | engine? | D |
| Codex voice style select | crates/ui/src/dictation/model.rs:340,423 | MISSING | same search | engine? | D |
| Dictation switch, model download progress | crates/ui/src/dictation/model.rs:438-494 | MISSING | searched `dictat`, `Hold to dictate`, `Microphone`, `speech_model`: empty | engine? | D |
| Microphone select, Disconnected microphone | crates/ui/src/dictation/model.rs:286-300,516 | MISSING | same search: empty | engine? | D |
| Dictation shortcut row | crates/ui/src/dictation/model.rs:561 | MISSING | same search: empty | engine? | D |
| Speech model, Parakeet v3, Remove | crates/ui/src/dictation/model.rs:580-595 | MISSING | same search: empty | engine? | D |

### Device hub

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Device hub switch | crates/ui/src/settings/device_hub.rs:622 | MISSING | searched `HubDevice`, `device_hub`, `DeviceHost`: empty | engine? | D |
| Tool rows: Running, Required, Installed | crates/ui/src/settings/device_hub.rs:575-579 | MISSING | same search: empty | engine? | D |
| Check versions, Update to vN, update failed | crates/ui/src/settings/device_hub.rs:22,664-693 | MISSING | same search: empty | engine? | D |
| Platform support, Refresh | crates/ui/src/settings/device_hub.rs:748-759 | MISSING | same search: empty | engine? | D |
| Agent device access | crates/ui/src/settings/device_hub.rs:791-807 | MISSING | same search: empty | engine? | D |
| Auto-show floating preview | crates/ui/src/settings/device_hub.rs:21,818 | MISSING | same search: empty | engine? | D |
| Device hosts list, status, Test connection, Remove | crates/ui/src/settings/device_hub.rs:357-451,846 | MISSING | same search: empty | engine? | D |
| Add host form: Name, SSH target, Identity file, Port, Save host, checks | crates/ui/src/settings/device_hub.rs:141-164,485-537,851 | MISSING | same search: empty | engine? | D |

### Devices

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Sections: This device, Other devices | crates/ui/src/settings/devices.rs:442,447 | PARTIAL | apps/zgx/ui/screens/settings/devices.luau:170 `ds.Settings.Each(list` one list, this device by badge | template? | - |
| Device row: name, platform, Online or Offline, last seen | crates/ui/src/settings/devices.rs:271,361 | HAVE | apps/zgx/ui/screens/settings/devices.luau:176 `M.describe(d:get(), clock:get())`, ticks each minute | - | - |
| This device badge | crates/ui/src/settings/devices.rs:2 | HAVE | apps/zgx/ui/screens/settings/devices.luau:179 `ds.Badge { ui.t("settings.devices.this_device")` | - | - |
| Cloud device reads Cloud or Asleep | crates/ui/src/settings/devices.rs:3 | MISSING | apps/zgx/ui/account/sessions.luau:186 `if not d.cloud and d.platform ~= "cloud"` leaves Cloud machines out; searched `asleep`: empty | core? | - |
| Copy ID, Copied | crates/ui/src/settings/devices.rs:386,391 | MISSING | searched `copy`, `clipboard` in apps/zgx/ui/screens/settings/devices.luau: empty | template? | - |
| Rename dialog | crates/ui/src/settings/devices.rs:205-238 | HAVE | apps/zgx/ui/screens/settings/devices.luau:189 `renaming_open:set(true)`, :69 `local function rename()` | - | - |
| Empty text and scope line | crates/ui/src/settings/devices.rs:53-55,427 | HAVE | apps/zgx/ui/screens/settings/devices.luau:164 `ds.EmptyState {`; scope wording differs | - | - |

### Updates

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Version row with status | crates/ui/src/shell/settings_updates.rs:607,632-718 | HAVE | apps/zgx/ui/screens/settings/about.luau:34 `version`, :131 `host.call("about.check"` | - | O |
| Check for Updates, Download, Retry, Restart to update, Open download page | crates/ui/src/shell/settings_updates.rs:251-278,686 | HAVE | apps/zgx/ui/screens/settings/about.luau:143 `host.call("about.apply"`, comment :7 Restart to update | - | O |
| Automatic updates switch, ZERON_AUTO_UPDATE note | crates/ui/src/shell/settings_updates.rs:174-193 | MISSING | searched `automatic`, `auto_update` in about.luau: empty; beta channel at :367 is a different choice | core? | O |
| Update everything header button | crates/ui/src/shell/settings_updates.rs:49-63 | MISSING | searched `Update all`, `update_all` in screens/settings: empty | core? | O |
| Agent CLIs list, Update all | crates/ui/src/shell/settings_updates.rs:304-346 | MISSING | per card only, providers.luau:307; no list | core? | O |
| Agent row Update policy | crates/ui/src/shell/settings_updates.rs:369 | HAVE | apps/zgx/ui/screens/settings/providers.luau:678 `host.call("agents.set_update_policy"` notify, auto, off, same three (harnesses.rs:61-72) | - | O |
| Agent update errors | crates/ui/src/shell/settings_updates.rs:474,508 | PARTIAL | apps/zgx/ui/screens/settings/providers.luau:308 toast on Update failure; policy failure toast at :679 | template? | O |
| Devices list: Updated above, Update on that device, Up to date, Version unknown, No paired devices | crates/ui/src/shell/settings_updates.rs:535-561 | MISSING | searched in about.luau and devices.luau: no version per device | core? | O |
| Updates are off in this build | crates/ui/src/shell/settings_updates.rs:111 | PARTIAL | apps/zgx/ui/screens/settings/about.luau:301 `app.not_packaged` says it cannot self update, different wording | template? | O |

### Cloud

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Cloud row: turn on, Retry, Turning off, Sandbox state, needs sync note | crates/ui/src/settings/cloud.rs:590-591,742-810 | PARTIAL | apps/zgx/ui/screens/settings/cloud.luau:3 "there's no switch"; :490 Callout with retry on error; no turn off | core? | - |
| Usage with range select, bars, credits left, Out of credits | crates/ui/src/settings/cloud.rs:1183,1246,1297 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:34-38 ranges, :154 `cloud.usage(from, to)`, :219 `usage.out` | - | B |
| GitHub row: Connect, Reconnect, Disconnect, Try again, Cancel, needs reconnect | crates/ui/src/settings/cloud.rs:876-956 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:325 `ds.GitHubBlock {` on account/github; same device flow | - | - |
| GitHub code: copy, Open GitHub, approval wait | crates/ui/src/settings/cloud.rs:1133-1165 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:308 `ui.clipboard.write(code)`, GitHubBlock `code` | - | - |
| Repositories: count line, Choose on GitHub, refresh, Private badge | crates/ui/src/settings/cloud.rs:1008-1088 | HAVE | apps/zgx/ui/screens/settings/cloud.luau:386-431 `repos.title`, `repos.choose`, `repos.refresh`, `repos.private` | - | - |
| Presence words: Online, Available, Asleep, Starting, Offline | crates/ui/src/cloud.rs:87-91 | PARTIAL | apps/zgx/ui/screens/settings/devices.luau:37 `M.describe` online or offline for computers only; searched `asleep` in screens, account, ds: empty | core? | - |

### Billing

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Credits card: Plan credits, Extra credits, resets | crates/ui/src/settings/billing.rs:471-497 | HAVE | apps/zgx/ui/screens/settings/billing.luau:284-307 `credits.title`, `plan_label`, `extra_label` on ui/account/billing.luau | - | - |
| Plan cards: Current, Switch, Choose | crates/ui/src/settings/billing.rs:521-552,833 | HAVE | apps/zgx/ui/screens/settings/billing.luau:330-356 | - | - |
| Plan line: past due, Ends, Renews | crates/ui/src/settings/billing.rs:574-588 | HAVE | apps/zgx/ui/screens/settings/billing.luau:95-99 | - | - |
| Manage subscription | crates/ui/src/settings/billing.rs:619-621 | HAVE | apps/zgx/ui/screens/settings/billing.luau:452 `plan.manage` | - | - |
| Extra credits packs stepper, Buy | crates/ui/src/settings/billing.rs:656-756 | HAVE | apps/zgx/ui/screens/settings/billing.luau:490-505 `extra.packs`, `extra.buy` | - | - |
| Change notices: Added N, You're on, won't renew | crates/ui/src/settings/billing.rs:269-284 | HAVE | apps/zgx/ui/screens/settings/billing.luau:78-87 `changed.plan`, `ended`, `will_renew`, `added` | - | - |
| Finish in your browser notice, Dismiss | crates/ui/src/settings/billing.rs:787-794 | PARTIAL | apps/zgx/ui/screens/settings/billing.luau:125 `settings_billing_pending` follows the Stripe page and :78-87 reports the change; no notice or Dismiss found at :150-170 | template? | - |
| Billing isn't set up, load error | crates/ui/src/settings/billing.rs:869,884 | HAVE | apps/zgx/ui/screens/settings/billing.luau:536 `load_failed`, :547 `unavailable.title` | - | - |

### Archived

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Archived list with title, time, device and location meta | crates/ui/src/settings/archived.rs:282,301 | HAVE | apps/zgx/ui/screens/settings/archived.luau:145 row; zgx adds a search box the gpui page lacks | - | - |
| Unarchive | crates/ui/src/settings/archived.rs:414-416 | HAVE | apps/zgx/ui/screens/settings/archived.luau:207 `settings.archived.restore` hover button and menu at :225 | - | - |
| Delete all with confirm | crates/ui/src/settings/archived.rs:192-215,528 | HAVE | apps/zgx/ui/screens/settings/archived.luau:289 `delete_all`, :279 body; deletes only those confirmed | - | - |
| Partial failure message | crates/ui/src/settings/archived.rs:607-608 | HAVE | apps/zgx/ui/screens/settings/archived.luau:313 `settings.archived.couldnt_delete", { n = failed }` | - | - |
| Pages: Previous, Next | crates/ui/src/settings/archived.rs:475-509 | PARTIAL | apps/zgx/ui/screens/settings/archived.luau:447 `settings.archived.show_more` Show more instead; same job | template? | - |
| Empty state, Nothing archived | crates/ui/src/settings/archived.rs:443-451 | HAVE | apps/zgx/ui/screens/settings/archived.luau:393 `empty_title`, :394 `empty_body` | - | - |

### Playbooks

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| New playbook | crates/ui/src/shell/playbooks.rs:115-124 | MISSING | searched `playbook` case insensitive in ui/screens, ui/account, src, plugins-builtin: empty | plugin? | - |
| Intro line, Reveal folder | crates/ui/src/shell/playbooks.rs:152-155 | MISSING | same search: empty | plugin? | - |
| Playbook row: Start, Edit, Delete with confirm | crates/ui/src/shell/playbooks.rs:233-269 | MISSING | same search: empty | plugin? | - |

### Account

| Surface | gpui | Verdict | zgx evidence | Landing (guess) | Usage |
|---|---|---|---|---|---|
| Sync row: Enable sync, Setting up, Finish sync setup | crates/ui/src/shell/settings_account.rs:55-77 | PARTIAL | apps/zgx/ui/screens/settings/profile.luau:649 `signed_out.sign_in` opens onboarding; no setting up or finish states; sync noted at :836 as a line | core? | - |
| Sign out, Removes credentials | crates/ui/src/shell/settings_account.rs:86-88 | HAVE | apps/zgx/ui/screens/settings/profile.luau:58 `local function sign_out()`, `auth.sign_out` | - | - |

### Coverage notes
- crates/ui/src/settings.rs: store for `ui-settings.json`, enums read in rows above (settings.rs:166-398 effects, frame, terminal modes, 542-568 math faces, 814 PR destinations, 1477 switcher window, 1653 harness names); no surface of its own.
- crates/ui/src/appearance.rs: applies scheme, accent, surface, writing `ui-settings.json`; no surface of its own. zgx keeps these in `ui.persist` keys (look.luau:39, material.luau:7, shell/appearance.luau:54), not shared with gpui.
- crates/ui/src/cloud.rs: Cloud presence helpers, row under Cloud.
- crates/ui/src/provider_instances.rs: engine client for instances and ACP login (LIST_PROVIDER_INSTANCES, UPSERT_PROVIDER_INSTANCE, SEARCH_ACP_REGISTRY, PREPARE_ACP_AGENT); no surface; note zgx calls a different engine path (ListAcpRegistry, AddAcpAgent).
- crates/ui/src/settings/composer.rs: remembered composer defaults per harness, no visible surface, only tests and state.
- crates/ui/src/settings/widgets.rs: shared parts for all pages (select, section, card_row, toggle, collapse, beta_badge); no own surface. zgx counterpart is apps/zgx/ui/ds/settings.luau.
- crates/ui/src/settings/search.rs: SettingId closed set; every id maps to a row above.
- crates/ui/src/settings/wallpaper.rs: folder scan and random pick, rows Wallpaper folder and Shuffle. wallpaper_colors.rs: row Match wallpaper colors.
- crates/ui/src/settings/tools/art.rs: drawing for the Tools hero row.
- crates/ui/src/shell/settings_account.rs: rows under Account. Other files read: crates/ui/src/shell/settings_updates.rs, crates/ui/src/shell/playbooks.rs, crates/ui/src/dictation/model.rs, not on my file list but they draw pages I was asked for.
- zgx only pages, not gaps: Members (screens/settings/members.luau), Plugins (screens/plugins/page.luau), Templates (screens/templates/page.luau), Themes (screens/themes/page.luau, overlaps Theme library above), Browser and History (screens/settings/browser.luau, browser_history.luau), Usage as a Settings page (screens/settings/usage.luau on `GetUsageSummary`; gpui has it as a nav page in another region), About links and Get beta updates (about.luau:367-397), Account extras (photo, name, title, member card, username, signing keys, delete account in profile.luau and signing_keys.luau), Codex banked resets (ds.ProviderCard.ResetsDialog, providers.luau:205), per-plugin settings pages drawn from a plugin's manifest (screens/plugins/settings.luau, src/plugins/settings.rs).
- zgx only rows: Wallpaper select None or Your picture with plugin wallpapers (appearance.luau:482); on General: Language (general.luau:221), Hide emails (general.luau:263), Close panel with last tab (general.luau:253, read by screens/panel/init.luau:684). rg of `close.*last tab` in crates/ui/src/settings found no gpui row. No gpui row for language or hide emails either.
- Store note for HAVE rows: engine or shared file: worktree folder, commit credit, thread naming (same RPC through `settings.engine`, ENGINE_METHODS at apps/zgx/src/settings.rs:88), desktop banners (same `ui-settings.json` keys), agent actions and accounts (host in apps/zgx/src/agents.rs), update policy. Same behaviour on zgx's own `ui.persist`, so not shared with gpui: send key, Escape stops, compact mode, files prefs, sounds, sizes, math, accent, scheme, wallpaper. A person switching apps does not carry these over.
- ENGINE_METHODS allows only commit credit, worktrees, titles, native subagents and viewport focus. GetToolSettings, GetRoutingSettings, GetReviewSettings, GetDelegationSettings, GetPredictionSettings, GetCompactionSettings, GetComputerSettings and ListAgentProfiles are all in crates/rpc/src/lib.rs, so those pages land `core?` once allowed. crates/ui/src/settings/source_control.rs calls no engine method (its choices live in gpui's settings), so a port also needs them read where the engine or Git plugin acts.
- The Lab's Agents use the full token and App API rows go through tool settings (crates/ui/src/settings/compaction.rs uses GET_TOOL_SETTINGS and SET_TOOL_SETTINGS).
- Not run: nothing was launched per the brief. Rows marked UNSURE say what run would settle them. ui/ds/provider_card.luau and ui/ds/shortcut_recorder.luau were read by grep, not line by line. plugins-builtin/github was searched by word, not read, for PR chat settings.
- Inventory rows mapped: Settings tree nav and Lab, Providers and accounts, Add provider wizard, Tools toggle, Routing, Code review, Source control, Appshots, Notifications, Archived, Cloud and Billing, Devices, Computer use, Device panel settings, Agent profiles, delegate_task settings, Compaction settings, composer predictions settings, CLI update card (Update all row), and the wallpaper row all have rows above. Inventory verdict "Appshots Có" is too generous: chord, Preview, Quick capture and walkthrough are gaps. Inventory "Source control Một phần" is really only worktree and commit credit, which sit under General here; the Source control page itself is all MISSING.
- Belongs elsewhere: Zeron-wide search `crates/ui/src/shell.rs:1868 settings_hits` covered here; `settings` slash command and Cmd+, in frame-nav or composer; `apps/zgx/ui/screens/settings/usage.luau` compared in the newchat-pages or pills region against crates/ui/src/usage.rs; PR destination effect in pr-git; Sidebar hover peek feature behaviour (crates/ui/src/shell.rs sidebar) in sidebar; profile chip and model picker tools in model-picker; Harness Update all island on Home (crates/ui/src/shell/harness_updates.rs) in newchat-pages.
- Surprise worth a look: `prefs.pull_requests` in zgx is saved but nothing reads it.
