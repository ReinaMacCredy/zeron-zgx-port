---
name: zeron-type-to-focus
description: "Type-to-focus composer + Cmd/Ctrl+V paste-to-focus; cdce3363 then f360370c local main 2026-10-14, not pushed; gpui ordering facts behind it"
metadata:
  node_type: memory
  type: project
  originSessionId: c12a2ebc-9393-437b-96db-52f721a8c241
  modified: 2026-10-14T13:34:20.885Z
---

Shell::type_into_composer / paste_into_composer (bubble on_key_down at shell root) both go through Shell::typing_target, then Composer::type_into / paste_into. First merged cdce3363 2026-10-07; widened at f360370c 2026-10-14 (not pushed). The gate accepts the parking handles (unfocused, shortcut_focus, navigation_focus main/right/tabs), any focused sidebar control (sidebar_peek_focus.contains_focused, except while chat_rename or spaces_menu is open, since both hold text inputs), and sidebar_view_trigger_focus. The target is the side chat composer when right/tabs holds focus OR the right pane is expanded (takeover) on a side chat; otherwise the main composer. navigation_focus_fallback also prefers the right pane while it is expanded, so focus recovery never drops the caret into the hidden main composer.

**Why it works this way:** gpui runs keybindings before key listeners, and on macOS printable keys hit KeyDown first, then `insertText:` on the input handler bound at the LAST draw. So focusing the composer inside the listener does not deliver the char; it must be inserted by hand and propagation stopped. A focused input does not stop KeyDown, hence the gate. gpui has no public "is a text input focused" API. For Cmd+V: gpui-macos performKeyEquivalent reaches the view before the Edit menu's paste:, and a stopped event never reaches the menu.

**How to apply:** known gap: the first char bypasses IME (Telex "aa" typed from unfocused gives "aa"). Not proven in a live Dev bundle (CGEvent input does not reach Dev bundles, see [[zeron-draft-proof-knobs-and-timing]]); the gpui tests in shell/type_to_focus_tests.rs render the full Shell (shell_window helper). In that full-Shell test, a click at right-pane top+120px lands on navigation_focus.main, not the pane.
