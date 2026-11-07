# Mac proofs from the cloud units (U18 to U27)

Everything the cloud could not run: shots, colour samples, live frame counts, keystroke timing, feel, real popups, hand checks, and tests that are red only on Linux. One Mac session runs them all, in unit order. Each unit's own list is in its report under `## Mac proof list`; this file collects them. Rules for the run: BRIEF-COMMON (Dev numbers, gpui `Zeron Dev 72` reference, popcap, mock only).

## Baseline: tests red only on Linux

Confirm each is green on the Mac at the final tree (they were red on Linux at 627d3da before any cloud work, so they say nothing about the units):

- UI `A chat shows the art only with Chat background on, by its placement (ui/tests/appearance_frame.test.luau)`
- UI `About says which Zeron this is, and that this app isn't what updates (ui/tests/settings_in_place.test.luau)`
- UI `Advanced look: shut at first, and a search landing past it opens it (ui/tests/appearance_frame.test.luau)`
- UI `Appearance: Chat background's tuning shows with it on, its preview among it (ui/tests/appearance_frame.test.luau)`
- UI `Appearance: the frame's rows come and go as Zeron's (ui/tests/appearance_frame.test.luau)`
- UI `Settings → Appshots records a new shortcut, and Escape keeps the old one (ui/tests/appshots.test.luau)`
- UI `Settings → Appshots says what each permission needs, and nothing once granted (ui/tests/appshots.test.luau)`
- UI `Shortcuts shows the Appshot hotkey while Appshots are on, as set, and sends you to change it (ui/tests/settings_in_place.test.luau)`
- UI `The art's hero is the window's 72%, 760 at most, from the window's top; a plugin's stays in its place (ui/tests/appearance_frame.test.luau)`
- UI `a model's name rolls into place: the chip eases once, and nothing moves as the roll lets go (ui/tests/chat_actions.test.luau)`
- UI `a plugin's page is listed under Plugins while it's on, and goes when it's off (ui/tests/plugin_settings.test.luau)`
- UI `a settings link (About's rows): Open, as its click, and Copy link (ui/tests/link_menus.test.luau)`
- UI `editor menu: a secondary click in an editor opens the design system's menu (ui/tests/editor_menu.test.luau)`
- UI `the pages are one tab list: the open one selected, the arrows between them; the search's hint reads as one (ui/tests/settings_in_place.test.luau)`
- UI `thousands archived: only the rows the page shows are built, to the very last (ui/tests/settings_archived.test.luau)`
- UI `with nothing holding the keys a letter or Cmd+V goes to the composer; an arrow or another chord doesn't (ui/tests/shell_keyboard.test.luau)`
- Host `a_thought_being_written_fades_its_words_in`
- Host `editor_menu::tests::each_item_acts_on_the_selection_the_menu_opened_on_the_first_time`
- Host `editor_scroll_tests::a_sideways_swipe_brings_back_what_the_caret_scrolled_away`
- Host `menu_bar_tests::two_plugins_with_one_key_the_first_keeps_it`
- Host `shortcut_tests::a_rebound_shortcut_takes_effect_at_once`
- Host `shortcut_tests::the_shortcuts_reach_their_commands_from_any_focus`
- Host `the_engine_s_subcommands_run_in_the_helper_beside_the_app`
